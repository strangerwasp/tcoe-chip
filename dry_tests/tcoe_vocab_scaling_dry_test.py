"""
DRY TEST — Vocabulary scaling (reviewer question, 2026-12-08)
Base untouched: imports tcoe_chip_en.py, builds random roots in
memory only. No project file is modified.

Question: a reviewer will ask "does this scale to 10,000 words?"
The current vocabulary is 10 words + 4 benchmark roots. Two
different scalings must not be confused:
  (a) depth scaling — chaining DecaNet cycles like decimal places
      (Mário: ten is the base, not the limit; T=12 already runs a
      second cycle). That is NOT what this test measures.
  (b) vocabulary scaling — adding many concepts. That is what this
      test measures, in the geometry where it can be measured without
      an encoder: random roots in 1024D.

What the geometry predicts, fixed BEFORE running: random 1024-bit
vectors are near-orthogonal (resonance ~0.5, std ~0.0156), so the
mean spurious resonance does not grow with N — but the MAX over N
draws does (extreme values). Recognition breaks when the max
spurious resonance approaches the true signal (~0.85 for a 15%
noisy family member, 1.0 for a clean root).

Measures, fixed BEFORE running:
  S1  False-positive pressure: for a probe vector (clean CAT root),
      max resonance to N random distractor roots, N = 10, 100, 500,
      1000, 5000. Report mean over 20 probes.
  S2  Argmax recognition: core = 7 real concepts (CAT/ALLY/THREAT/
      LIGHT/HEAT/MUSIC/DOOR) + N random roots. Probe = clean root or
      15%-noisy family member of a real concept; the answer is
      correct iff argmax is the true concept. Report accuracy over
      70 probes (7 concepts x 10 seeds), clean and noisy.
  S3  Bundling capacity: bundle K random vectors (majority vote),
      measure mean resonance of the bundle to each member. Report
      the largest K whose mean member resonance stays >= threshold.
      This is the classic HDC capacity limit: it bounds how many
      items one episode signature can hold, not how many concepts
      the vocabulary can hold.
  S4  Episode recognition under distractors: learn one episode
      ("an ally pointing a weapon at me"), then check its paraphrase
      ("that ally brings the weapon") still recognises it when the
      palace also holds N distractor episodes (random signatures).
      Report score and recognised name.

Honest limits, stated BEFORE running: random roots are the easy
case — real words would share structure (synonyms, hyponyms) and
interfere more. This test measures the GEOMETRY ceiling, not the
encoder: it answers "can 1024D hold N concepts apart?", not "can
the chip learn 10,000 real words?" The encoder is still hand-built;
that bottleneck is not tested here.

Run:  python3 tcoe_vocab_scaling_dry_test.py
"""

import importlib.util
import os
import statistics
import sys

_HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location(
    "tcoe_chip_en", os.path.join(_HERE, "tcoe_chip_en.py"))
chip = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(chip)

REAL_CORE = {
    "CATTINESS": chip.ROOTS["CAT"],
    "ALLY": chip.BASE_CORE["ALLY"],
    "THREAT": chip.BASE_CORE["THREAT"],
    "LIGHT": chip.deterministic_vector("ROOT_LIGHT"),
    "HEAT": chip.deterministic_vector("ROOT_HEAT"),
    "MUSIC": chip.deterministic_vector("ROOT_MUSIC"),
    "DOOR": chip.deterministic_vector("ROOT_DOOR"),
}
NS = [10, 100, 500, 1000, 5000]


def random_roots(n, seed0=9000):
    return {
        f"RAND_{i}": chip.deterministic_vector(f"DISTRACTOR_{seed0}_{i}")
        for i in range(n)
    }


def main():
    print("VOCABULARY SCALING DRY TEST — can 1024D hold N concepts apart?")
    print(f"THRESHOLD = {chip.DECISION_THRESHOLD:.3f}, "
          f"std of random resonance ~0.0156\n")

    # S1: false-positive pressure.
    print("S1  Max spurious resonance of a clean CAT probe vs N random roots")
    for n in NS:
        maxima = []
        for seed in range(20):
            distractors = random_roots(n, seed0=9000 + seed * 10000)
            probe = chip.ROOTS["CAT"]
            maxima.append(max(
                chip.resonance(probe, v) for v in distractors.values()))
        print(f"  N={n:>5}: max spurious res mean "
              f"{statistics.mean(maxima):.3f} (worst {max(maxima):.3f})")
    print("  Reading: the max grows slowly (extreme values); it must")
    print("  stay well below 0.85 (noisy family member) to be safe.\n")

    # S2: argmax recognition accuracy.
    print("S2  Argmax recognition accuracy, 7 real concepts + N random roots")
    for n in [0, 100, 1000, 5000]:
        big = dict(REAL_CORE)
        big.update(random_roots(n))
        for label, noisy in [("clean", False), ("15% noisy", True)]:
            correct = total = 0
            for name, root in REAL_CORE.items():
                for seed in range(10):
                    probe = (chip.add_noise(root, 0.15, seed=500 + seed)
                             if noisy else root)
                    best = max(big, key=lambda k: chip.resonance(probe, big[k]))
                    total += 1
                    correct += best == name
            print(f"  N={n:>5} {label:<10}: {correct}/{total} correct "
                  f"({correct / total:.0%})")
    print()

    # S3: bundling capacity.
    print("S3  Bundling capacity: mean member resonance of a K-bundle")
    for k in [5, 10, 20, 50, 100]:
        members = [chip.deterministic_vector(f"BUNDLE_{i}") for i in range(k)]
        bundle = chip.bundling(members)
        res = [chip.resonance(bundle, m) for m in members]
        print(f"  K={k:>3}: mean member res {statistics.mean(res):.3f} "
              f"(min {min(res):.3f}) "
              f"{'ABOVE' if statistics.mean(res) >= chip.DECISION_THRESHOLD else 'BELOW'} threshold")
    print("  Reading: this bounds items per episode signature, not")
    print("  vocabulary size. S1/S2 bound the vocabulary.\n")

    # S4: episode recognition under distractor episodes.
    print("S4  Episode recognition with N distractor episodes in the palace")
    wv, sig = chip.extract_phrase_vectors("an ally pointing a weapon at me")
    wv2, sig2 = chip.extract_phrase_vectors("that ally brings the weapon")
    for n in [0, 100, 1000]:
        chip.MENTAL_PALACE.clear()
        chip.MENTAL_PALACE["EPISODE_1"] = {"signature": sig, "words": list(wv)}
        for i in range(n):
            chip.MENTAL_PALACE[f"DIST_{i}"] = {
                "signature": chip.deterministic_vector(f"EP_DIST_{i}"),
                "words": [chip.deterministic_vector(f"EP_DIST_W_{i}")],
            }
        name, score, _ = chip.evaluate_episode(sig2, wv2)
        print(f"  N={n:>5}: paraphrase recognised as {name} ({score:.3f})")
    chip.MENTAL_PALACE.clear()
    print("\nVERDICT (dry test, no project file touched)")
    print("  Read S1/S2 for the vocabulary ceiling and S3 for the")
    print("  per-episode ceiling. Random roots are the easy case:")
    print("  real words with shared structure would interfere more,")
    print("  so these numbers are an upper bound on scaling, and the")
    print("  hand-built encoder remains the real bottleneck.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
