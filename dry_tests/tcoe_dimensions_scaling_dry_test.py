"""
DRY TEST — DIMENSIONS scaling law (DeepSeek proposal, 2026-12-08)
Base untouched: loads tcoe_chip_en.py from source with DIMENSIONS
replaced (512 / 1024 / 2048 / 4096) and execs it in a fresh
namespace. No project file is modified.

Question: does the chain plateau (and the other limits) scale with
DIMENSIONS? DeepSeek's hypothesis: the working-memory depth limit
scales with sqrt(D). The noise floor does scale that way:
sigma = 0.5 / sqrt(D) is 0.0221 / 0.0156 / 0.0110 / 0.0078 for
D = 512 / 1024 / 2048 / 4096. But the plateau value itself may
NOT scale — it may be set by the field-10 anchor (structural),
with sqrt(D) governing only the noise around it. This experiment
distinguishes the two.

Measures, fixed BEFORE running, per D:
  M1  Chain plateau: run the depth chain (same 9 paraphrases,
      cycled) to depth 20. Report h vs h1 at depth 10, at depth
      20, and the mean over depths 11-20 (the plateau value).
      Prediction if the plateau is structural: ~0.80 at all D.
      Prediction if it scales with sqrt(D): it rises with D.
  M2  Bundling capacity: bundle K random vectors, K = 5, 10, 20,
      50, 100. Report mean AND min member resonance. The mean is
      expected to be roughly D-independent; the min should improve
      with D (tighter variance), so the largest K with min >=
      threshold should grow with D.
  M3  False-positive pressure: max spurious resonance of a clean
      CAT probe vs N=1000 random roots (10 trials). Expected max
      ~0.5 + 3.2*sigma: 0.571 / 0.550 / 0.535 / 0.525.
  M4  Lemma fidelity: create the lemma (ally+weapon synthesis
      T=10) and report h1 vs ALLY and h1 vs episode sig per D.
      Prediction: roughly D-independent (dialectic, not noise).

Honest limits, stated BEFORE running: the D-variants share bit
prefixes (deterministic_vector draws from the same seeded stream,
so a 512D vector is the prefix of the 1024D one). Within-D
measurements are still valid — every vector in a variant is a
fresh random draw — but cross-D comparisons are not independent
samples. Also, runtime is pure Python lists: D=4096 is slow, so
trial counts are kept small.

Run:  python3 tcoe_dimensions_scaling_dry_test.py
"""

import importlib.util
import os
import statistics
import sys
import time

_HERE = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(_HERE, "tcoe_chip_en.py")) as _f:
    _SOURCE = _f.read()

CHAIN_PHRASES = [
    "a friend brings danger", "a partner faces an attack",
    "a friend is threatened", "an ally is armed",
    "danger follows the partner", "a friend faces a weapon",
    "an ally brings danger", "a partner is threatened",
    "danger is coming",
]


def load_chip(dimensions):
    src = _SOURCE.replace("DIMENSIONS = 1024",
                           f"DIMENSIONS = {dimensions}", 1)
    assert f"DIMENSIONS = {dimensions}" in src
    namespace = {"__name__": f"tcoe_chip_en_d{dimensions}"}
    exec(compile(src, f"tcoe_chip_en_d{dimensions}.py", "exec"), namespace)
    return namespace


def main():
    print("DIMENSIONS SCALING DRY TEST — does the plateau scale with sqrt(D)?")
    print("sigma = 0.5/sqrt(D): 512->0.0221, 1024->0.0156, "
          "2048->0.0110, 4096->0.0078\n")
    for dim in [512, 1024, 2048, 4096]:
        t0 = time.time()
        chip = load_chip(dim)
        res = chip["resonance"]
        thr = chip["DECISION_THRESHOLD"]
        print(f"--- D={dim} (sigma {chip['RESONANCE_SIGMA']:.4f}, "
              f"threshold {thr:.3f}) ---")

        # M4: lemma fidelity.
        wv1, sig1 = chip["extract_phrase_vectors"](
            "an ally pointing a weapon at me")
        h1, _, _ = chip["run_dialectic"](
            sig1, chip["BASE_CORE"]["ALLY"], True, synthesis_step=10)
        print(f"  M4 lemma: h1 vs ALLY "
              f"{res(h1, chip['BASE_CORE']['ALLY']):.3f}, h1 vs sig "
              f"{res(h1, sig1):.3f}")

        # M1: chain plateau to depth 20.
        h = h1
        plateau = []
        d10 = d20 = None
        for depth in range(2, 21):
            p = CHAIN_PHRASES[(depth - 2) % len(CHAIN_PHRASES)]
            wv, sig = chip["extract_phrase_vectors"](p)
            h, _, _ = chip["run_dialectic"](sig, h, True, synthesis_step=10)
            if depth == 10:
                d10 = res(h, h1)
            if depth == 20:
                d20 = res(h, h1)
            if depth >= 11:
                plateau.append(res(h, h1))
        print(f"  M1 chain: h vs h1 depth 10 {d10:.3f}, depth 20 "
              f"{d20:.3f}, plateau mean (11-20) "
              f"{statistics.mean(plateau):.3f} "
              f"(min {min(plateau):.3f}, max {max(plateau):.3f})")

        # M2: bundling capacity, mean and min.
        for k in [5, 10, 20, 50, 100]:
            members = [chip["deterministic_vector"](f"BUNDLE_D{dim}_{i}")
                       for i in range(k)]
            bundle = chip["bundling"](members)
            rs = [res(bundle, m) for m in members]
            print(f"  M2 K={k:>3}: mean member res "
                  f"{statistics.mean(rs):.3f}, min {min(rs):.3f} "
                  f"{'ABOVE' if min(rs) >= thr else 'BELOW'} threshold (min)")

        # M3: false-positive pressure, N=1000.
        maxima = []
        for seed in range(10):
            distractors = [
                chip["deterministic_vector"](f"DIST_D{dim}_{seed}_{i}")
                for i in range(1000)]
            probe = chip["ROOTS"]["CAT"]
            maxima.append(max(res(probe, v) for v in distractors))
        print(f"  M3 max spurious res vs N=1000: mean "
              f"{statistics.mean(maxima):.3f} (worst {max(maxima):.3f})")
        print(f"  ({time.time() - t0:.1f}s for D={dim})\n")

    print("VERDICT (dry test, no project file touched)")
    print("  Compare M1 across D: a flat ~0.80 plateau means the")
    print("  chain limit is structural (field-10 anchor), and sqrt(D)")
    print("  governs only the noise (M2 min, M3 max). A rising")
    print("  plateau would mean the depth limit itself scales.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
