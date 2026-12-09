"""
DRY TEST v3 — Fixed anchor vs self-referential chain (DeepSeek
proposal, 2026-12-08). Base untouched: imports tcoe_chip_en.py,
everything in memory. Companion to tcoe_composition_dry_test.py,
which showed the varied-topic chain converges to a muddy fixed
point (h_20 vs h_10 0.968, plateau h vs h1 0.698, plateau h vs
sig 0.579, 7/19 depths below threshold). DeepSeek's explanation:
the field-10 gravity well — the anchor (h_prev) appears in
fields 0, 2, 5 and 10, so each hop pulls toward the previous
hop and the chain is self-referential.

v8 changes vs v7 (DeepSeek final comment, both optional items measured):
  * Disagreement-fraction model REFUTED as a mechanism. v7's
    model assumed window_bundle and anchor disagree on ~50%
    of bits. v8 measures the real fraction inside field 10,
    across the aperiodic chain: mode A mean 0.139 (min 0.101,
    max 0.344), mode B mean 0.346 (min 0.335, max 0.354).
    With the real fractions, the model predicts A at 15% =
    0.15 x 0.139 = 0.021, but the measured diff is 0.071.
    The 15% fit was a coincidence of the assumed 50%, not of
    the mechanism. Why: the noise does not act on a single
    majority vote. The noisy origin enters as h0 of the whole
    10-field dialectic (field 0 bundles it with the anchor,
    field 2 bundles it again, and so on) and propagates
    through 50 hops with the anchor pulling back. The final
    diff is an emergent result of the trajectory, not a
    one-step vote. The model is kept in the file as a
    refuted model, with its 15% fit recorded as the
    coincidence it was.
  * 4-point noise curve. v7's sweep ran 15% and 30%. v8 runs
    5/15/30/45% for modes A and C (both-noised): A diffs
    0.052/0.071/0.094/0.099 — saturating near ~0.10; C diffs
    0.042/0.111/0.185/0.255 — growing roughly linearly
    (increments ~0.07 per 0.15 rate above 5%). The C/A ratio
    is 0.81/1.56/1.97/2.58 across rates, so the √2 factor is
    also only local to 15%, not a constant. At 5% C is even
    LESS sensitive than A (0.042 vs 0.052). What stands:
    mode A has a noise ceiling (~0.10); mode C does not, in
    the measured range. No functional form (exponential vs
    floor) is claimed: with 4 points neither fits cleanly,
    and the result is the saturation itself, not its shape.
  * The v5-vs-v6 correction from v7 stands: 0.905 vs 0.889
    is draw variation, and the reported value is ~0.90 ± 0.01.

Question: does the behaviour come from the anchor choice
(anchor = h_prev) or from a deeper property of the mechanism?
Test it by changing only the anchor:

  A  anchor = h_prev (original, self-referential chain).
  B  anchor = h1 fixed (the original lemma, every hop).
  C  anchor = bundling([h1, sig_prev]) — explicit composition
     operator: the anchor carries the original lemma PLUS the
     previous input, instead of the previous output.

Predictions, fixed BEFORE running (DeepSeek's):
  * B should change h_20 vs h_10 (up toward 1.0 or down toward
    0.6) — either direction confirms the behaviour comes from
    the anchor choice, not from a deeper property.
  * C should beat A on input fidelity if explicit composition
    is possible in this substrate; if C behaves like A, the
    gravity well is deeper than the anchor choice.
  * D-scaling with independent seeds: the mode numbers are
    predicted D-independent (design constants), with only the
    spread scaling as 1/sqrt(D). — REFUTED by the v4
    measurement: the spread is flat across D (A sd h1 ~0.007,
    B/C sd ~0.05-0.07 at every D), because the spread is the
    orbit's amplitude — a structural property set by the
    correlation between phrases — not statistical noise. The
    refutation is the informative result: instead of a second
    law (spread proportional to 1/sqrt(D)), each mode has a
    D-invariant spread constant (A ~0.007, B/C ~0.05-0.07).
  * Depth 50 aperiodic: B and C are predicted to stay stable
    (no chaos); C should drop further toward orbit (~0.6-0.7)
    than under the cyclic input.
  * Chaos test: B is predicted contractive (final resonance
    ~1.0 from a 15%-noisy start).

Method, fixed BEFORE running: the same 9 varied-topic phrases
as the composition test, depths 2-20 (main section), all three
variants from the same h1 (LEMMA_DANGER). Report per variant:
plateau mean h vs h1 (11-20), plateau mean h vs sig (11-20),
h_20 vs h_10, and depths with h vs sig below threshold. The
verdict is computed from the measured numbers, not hard-coded.

Honest limits, stated BEFORE running: B and C are dry-test
anchor strategies, not chip changes. A fixed anchor keeps
every hop close to h1 by construction, so part of B's lemma
fidelity is definitional — the input-fidelity number is the
real test. A's below-threshold count is threshold-relative:
the threshold itself falls with D (0.610 -> 0.539), so a drop
in that count at high D does not mean the fidelity improved —
the plateau h vs sig number is the real comparison. The
aperiodic input uses a fixed seed (42), so it is one
aperiodic stream, not all of them.

Run:  python3 tcoe_fixed_anchor_dry_test.py
"""

import os
import random
import statistics
import sys

import tcoe_chip_en as chip

THR = chip.DECISION_THRESHOLD

_HERE = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(_HERE, "tcoe_chip_en.py")) as _f:
    _SOURCE = _f.read()

COMPOSE_PHRASES = [
    "a cat sleeping on the wall",
    "a friend brings supplies",
    "a weapon is on the table",
    "a feline in the garden",
    "a partner arrives with food",
    "a knife is in the drawer",
    "a cat in the garden",
    "an ally arrives",
    "a weapon is coming at me",
]

APERIODIC_SEEDS = [42, 43, 44]


def load_chip(dimensions, independent=False, seed_suffix=""):
    src = _SOURCE.replace("DIMENSIONS = 1024",
                           f"DIMENSIONS = {dimensions}", 1)
    assert f"DIMENSIONS = {dimensions}" in src
    if independent:
        # Decorrelate the D-variants: every deterministic vector
        # gets a D-specific seed text, and every integer noise seed
        # is offset by D. Without this, ROOT_D512 is the prefix of
        # ROOT_D1024 (75% correlation) and D-independence would be
        # expected by construction. `seed_suffix` adds a further
        # independent variant (S1/S2/S3) for multi-seed D-scaling.
        src = src.replace(
            'return int(hashlib.sha256(text.encode("utf-8")).hexdigest(), 16)',
            'return int(hashlib.sha256((text + "|D" + str(DIMENSIONS) + '
            f'"{seed_suffix}").encode("utf-8")).hexdigest(), 16)')
        src = src.replace("rng = random.Random(seed)",
                          "rng = random.Random(seed + DIMENSIONS * 100003)")
    namespace = {"__name__": f"tcoe_chip_en_d{dimensions}"}
    exec(compile(src, f"tcoe_chip_en_d{dimensions}.py", "exec"), namespace)
    return namespace


def _mod_from_live_chip():
    return {"resonance": chip.resonance,
            "DECISION_THRESHOLD": chip.DECISION_THRESHOLD,
            "extract_phrase_vectors": chip.extract_phrase_vectors,
            "run_dialectic": chip.run_dialectic,
            "bundling": chip.bundling,
            "add_noise": chip.add_noise,
            "apply_dialectical_field": chip.apply_dialectical_field,
            "weighted_bundling": chip.weighted_bundling,
            "SYNTHESIS_WINDOW": chip.SYNTHESIS_WINDOW}


def measure_disagreement(mod, h1, sig1, mode, phrase_fn, depth_max=50):
    """Measure the real fraction of bits where window_bundle and
    anchor disagree inside field 10, across the aperiodic chain.
    Replicates run_dialectic's 10-step loop and instruments the
    synthesis step: window_bundle is rebuilt exactly as
    apply_dialectical_field does it, and the disagreement vs the
    anchor is counted. This is the number the v7 disagreement
    model assumed was ~0.50."""
    h = h1
    fracs = []
    for depth in range(2, depth_max + 1):
        phrase = phrase_fn(depth)
        wv, sig = mod["extract_phrase_vectors"](phrase)
        anchor = h if mode == "A" else h1
        h_cur, hist = sig, []
        for step_idx in range(10):
            if step_idx == 9:
                window = hist[-(mod["SYNTHESIS_WINDOW"] - 1):] + [h_cur]
                wb = mod["weighted_bundling"](
                    window, list(range(1, len(window) + 1)))
                fracs.append(sum(1 for a, b in zip(wb, anchor)
                                 if a != b) / len(anchor))
            h_new = mod["apply_dialectical_field"](
                step_idx, h_cur, anchor, hist, origin=sig)
            hist.append(h_new)
            h_cur = h_new
        h = h_cur
    return fracs


def run_chain(mod, h1, sig1, mode, phrase_fn, label, depth_max=20,
              plateau_lo=11, verbose=True, h_start=None,
              noise_origin=False, noise_anchor_sig=False, noise_rate=0.15):
    """`h1` is the lemma: the fixed anchor in mode B and the lemma
    in mode C's explicit compose. `h_start` is the chain's initial
    state (defaults to `h1`); it exists so the chaos test can start
    a chain from a noisy lemma while still anchoring to the true
    h1 — otherwise mode B would anchor to the noise and the test
    would measure the anchor, not the contraction.
    `noise_origin` adds 15% noise to every input sig (seed
    1000+depth): the input perturbation test. `noise_anchor_sig`
    adds 15% noise to the sig_prev used inside mode C's anchor
    (seed 2000+depth): with both flags on, this reproduces the
    v5 input-perturbation test (noisy origin + noisy anchor sig);
    with only `noise_origin` on, mode C's anchor stays clean and
    the decomposition isolates which source causes C's extra
    sensitivity.
    Traceability note (v5): the first v5 run failed with a syntax
    error — a duplicated quote in load_chip's seed_suffix string
    (the generated source read `+ ""|S1"`); fixed by removing the
    extra quote before the numbers above were measured. The same
    pattern as the v3 chaos-test confound fix: a specific failure,
    a verifiable correction, reported rather than hidden."""
    res = mod["resonance"]
    thr = mod["DECISION_THRESHOLD"]
    h = h1 if h_start is None else h_start
    h10 = None
    states = {}
    sig_prev = sig1
    sig_prev_clean = sig1
    plateau_h1 = []
    plateau_sig = []
    below_thr = 0
    for depth in range(2, depth_max + 1):
        phrase = phrase_fn(depth)
        wv, sig_clean = mod["extract_phrase_vectors"](phrase)
        sig = mod["add_noise"](sig_clean, noise_rate, seed=1000 + depth) \
            if noise_origin else sig_clean
        # The anchor's sig_prev: the noised sig when noise_anchor_sig
        # is on (v5 semantics), the clean sig otherwise (decomposition).
        sig_anchor = mod["add_noise"](sig_prev_clean, noise_rate, seed=2000 + depth) \
            if noise_anchor_sig else sig_prev_clean
        if mode == "A":
            anchor = h
        elif mode == "B":
            anchor = h1
        else:  # C: explicit compose of the lemma with the previous input
            anchor = mod["bundling"]([h1, sig_anchor])
        h, _, _ = mod["run_dialectic"](sig, anchor, True, synthesis_step=10)
        sig_prev_clean = sig_clean
        sig_prev = sig
        states[depth] = h
        if depth == 10:
            h10 = h
        if depth >= plateau_lo:
            plateau_h1.append(res(h, h1))
            plateau_sig.append(res(h, sig))
        if res(h, sig) < thr:
            below_thr += 1
    h_end_vs_h10 = res(h, h10)
    mean_h1 = sum(plateau_h1) / len(plateau_h1)
    mean_sig = sum(plateau_sig) / len(plateau_sig)
    sd_h1 = statistics.stdev(plateau_h1) if len(plateau_h1) > 1 else 0.0
    sd_sig = statistics.stdev(plateau_sig) if len(plateau_sig) > 1 else 0.0
    if verbose:
        print(f"\n{label}")
        print(f"    plateau mean h vs h1 ({plateau_lo}-{depth_max}): {mean_h1:.3f} (sd {sd_h1:.4f})")
        print(f"    plateau mean h vs sig ({plateau_lo}-{depth_max}): {mean_sig:.3f} (sd {sd_sig:.4f})")
        print(f"    h_{depth_max} vs h_10: {h_end_vs_h10:.3f}")
        print(f"    depths with h vs sig below threshold: {below_thr}/{depth_max - 1}")
    return {
        "h_end_vs_h10": h_end_vs_h10, "mean_h1": mean_h1,
        "mean_sig": mean_sig, "sd_h1": sd_h1, "sd_sig": sd_sig,
        "below": below_thr, "states": states,
        "res": res, "final": h,
    }


def main():
    print("FIXED-ANCHOR DRY TEST v8 — disagreement model refuted, 4-point noise curve")
    print(f"THRESHOLD (D=1024) = {THR:.3f}")
    print("Prediction (DeepSeek): B changes h_20 vs h_10 vs A; C beats A")
    print("on input fidelity; mode numbers D-independent with independent")
    print("seeds; B/C stable under aperiodic input; all modes contractive.\n")

    cyclic = lambda d: COMPOSE_PHRASES[(d - 2) % len(COMPOSE_PHRASES)]

    def aperiodic_stream(seed):
        rng = random.Random(seed)
        stream = [rng.choice(COMPOSE_PHRASES) for _ in range(50)]
        return lambda d: stream[d - 2]

    aperiodic_fn = aperiodic_stream(APERIODIC_SEEDS[0])

    wv1, sig1 = chip.extract_phrase_vectors("an ally pointing a weapon at me")
    h1, _, _ = chip.run_dialectic(
        sig1, chip.BASE_CORE["ALLY"], True, synthesis_step=10)
    print(f"h1 = LEMMA_DANGER, h1 vs ALLY "
          f"{chip.resonance(h1, chip.BASE_CORE['ALLY']):.3f}")

    mod1024 = _mod_from_live_chip()
    a = run_chain(mod1024, h1, sig1, "A", cyclic,
                  "A  anchor = h_prev (original)")
    b = run_chain(mod1024, h1, sig1, "B", cyclic, "B  anchor = h1 fixed")
    c = run_chain(mod1024, h1, sig1, "C", cyclic,
                  "C  anchor = bundling([h1, sig_prev])")

    print("\nVERDICT (depth 20, D=1024 — dry test, no project file touched)")
    print(f"  A: h_20 vs h_10 {a['h_end_vs_h10']:.3f}, h vs h1 {a['mean_h1']:.3f}, "
          f"h vs sig {a['mean_sig']:.3f}, below-thr {a['below']}/19")
    print(f"  B: h_20 vs h_10 {b['h_end_vs_h10']:.3f}, h vs h1 {b['mean_h1']:.3f}, "
          f"h vs sig {b['mean_sig']:.3f}, below-thr {b['below']}/19")
    print(f"  C: h_20 vs h_10 {c['h_end_vs_h10']:.3f}, h vs h1 {c['mean_h1']:.3f}, "
          f"h vs sig {c['mean_sig']:.3f}, below-thr {c['below']}/19")
    if abs(b["h_end_vs_h10"] - a["h_end_vs_h10"]) >= 0.05:
        print("  B changed h_20 vs h_10 vs A: the gravity well comes")
        print("  from the anchor choice, not from a deeper property.")
    else:
        print("  B did NOT change h_20 vs h_10 vs A: the gravity well")
        print("  is deeper than the anchor choice.")
    if b["mean_sig"] > a["mean_sig"] and b["below"] < a["below"]:
        print("  B also improves input fidelity: a fixed anchor lets")
        print("  each input through while keeping the lemma — the")
        print("  chain varies with the input instead of re-deriving")
        print("  the same fixed point.")
    if c["mean_sig"] > a["mean_sig"]:
        print("  C beats A on input fidelity: explicit composition is")
        print("  possible in this substrate, it is just not what")
        print("  field 10 does by default.")
    else:
        print("  C does not beat A on input fidelity: even an explicit")
        print("  compose operator does not escape the gravity well.")
    print("  Note: B's lemma fidelity is partly definitional (every")
    print("  hop is pulled to h1 by construction) — the input-fidelity")
    print("  number is the real test.")

    # D-scaling with INDEPENDENT seeds, three seed variants per D.
    print("\n--- D-scaling (independent seeds, 3 variants S1/S2/S3 per D) ---")
    for dim in [512, 2048, 4096]:
        for mode in "ABC":
            mh1s, msigs = [], []
            for sfx in ["|S1", "|S2", "|S3"]:
                mod = load_chip(dim, independent=True, seed_suffix=sfx)
                wv, sg = mod["extract_phrase_vectors"](
                    "an ally pointing a weapon at me")
                hd, _, _ = mod["run_dialectic"](
                    sg, mod["BASE_CORE"]["ALLY"], True, synthesis_step=10)
                r = run_chain(mod, hd, sg, mode, cyclic, "", verbose=False)
                mh1s.append(r["mean_h1"])
                msigs.append(r["mean_sig"])
            print(f"  D={dim} {mode}: h1 mean {sum(mh1s) / 3:.3f} "
                  f"(range {min(mh1s):.3f}-{max(mh1s):.3f}) | sig mean "
                  f"{sum(msigs) / 3:.3f} "
                  f"(range {min(msigs):.3f}-{max(msigs):.3f})")
    print("  Reading: if the means stay flat across D AND across seed")
    print("  variants, the D-independence is statistically confirmed,")
    print("  not just pointwise. (A's below-threshold count is")
    print("  threshold-relative: the threshold itself falls with D.)")

    # Depth 50 with APERIODIC input, seeds 42/43/44.
    print("\n--- Depth 50, aperiodic input, seeds 42/43/44: robust across streams? ---")
    for seed in APERIODIC_SEEDS:
        fn = aperiodic_stream(seed)
        line = []
        for mode in "ABC":
            r = run_chain(mod1024, h1, sig1, mode, fn, "",
                          depth_max=50, plateau_lo=41, verbose=False)
            line.append(f"{mode}: h50/h10 {r['h_end_vs_h10']:.3f} "
                        f"h1 {r['mean_h1']:.3f} sig {r['mean_sig']:.3f} "
                        f"below {r['below']}/49")
        print(f"  seed {seed}: " + " | ".join(line))
    print("  Reading: ~1.0 = universal attractor, ~0.6 = tracking the")
    print("  input, erratic = chaos. If the numbers hold across")
    print("  streams, the result is robust; C's h_50 vs h_10 is")
    print("  expected to vary most, because it tracks the input.")

    # Chaos test: h1 vs h1 + 15% noise, same aperiodic input, A/B/C.
    print("\n--- Chaos test: two chains, h1 vs h1 + 15% noise, same aperiodic input ---")
    h1_noisy = chip.add_noise(h1, 0.15, seed=99)
    for mode in ["A", "B", "C"]:
        r1 = run_chain(mod1024, h1, sig1, mode, aperiodic_fn, "",
                       depth_max=50, plateau_lo=41, verbose=False)
        r2 = run_chain(mod1024, h1, sig1, mode, aperiodic_fn, "",
                       depth_max=50, plateau_lo=41, verbose=False,
                       h_start=h1_noisy)
        print(f"  {mode}: final h (from h1) vs final h (from h1+noise): "
              f"{chip.resonance(r1['final'], r2['final']):.3f}")
    print("  Reading: ~1.0 = contractive (the mode forgets the 15%")
    print("  start difference — production-safe); well below 1.0 =")
    print("  the start difference survives or grows (chaos risk).")

    # Input perturbation: same h1 start, clean sigs vs sigs + 15% noise.
    print("\n--- Input perturbation: clean sigs vs sigs + 15% noise, same aperiodic input ---")
    for mode in ["A", "B", "C"]:
        r1 = run_chain(mod1024, h1, sig1, mode, aperiodic_fn, "",
                       depth_max=50, plateau_lo=41, verbose=False)
        r2 = run_chain(mod1024, h1, sig1, mode, aperiodic_fn, "",
                       depth_max=50, plateau_lo=41, verbose=False,
                       noise_origin=True, noise_anchor_sig=True)
        print(f"  {mode}: final h (clean input) vs final h (noised input): "
              f"{chip.resonance(r1['final'], r2['final']):.3f}")
    print("  Reading: prediction was that C converges to a different")
    print("  orbit (well below 1.0) because its anchor depends on")
    print("  sig_prev and tracking amplifies input perturbations,")
    print("  while A and B converge to the same fixed point. If all")
    print("  three stay ~0.9, input noise is also forgotten and the")
    print("  tracking does not amplify it.")

    # Noise-source decomposition (mode C): which source causes C's
    # extra sensitivity — the noisy origin, or the noisy sig_prev
    # inside the anchor?
    print("\n--- Noise-source decomposition (mode C): origin vs anchor sig ---")
    c_clean = run_chain(mod1024, h1, sig1, "C", aperiodic_fn, "",
                        depth_max=50, plateau_lo=41, verbose=False)
    c_origin = run_chain(mod1024, h1, sig1, "C", aperiodic_fn, "",
                         depth_max=50, plateau_lo=41, verbose=False,
                         noise_origin=True, noise_anchor_sig=False)
    c_both = run_chain(mod1024, h1, sig1, "C", aperiodic_fn, "",
                       depth_max=50, plateau_lo=41, verbose=False,
                       noise_origin=True, noise_anchor_sig=True)
    a_origin = run_chain(mod1024, h1, sig1, "A", aperiodic_fn, "",
                         depth_max=50, plateau_lo=41, verbose=False,
                         noise_origin=True, noise_anchor_sig=False)
    a_clean = run_chain(mod1024, h1, sig1, "A", aperiodic_fn, "",
                        depth_max=50, plateau_lo=41, verbose=False)
    print(f"  C clean vs origin-only-noised: "
          f"{chip.resonance(c_clean['final'], c_origin['final']):.3f}")
    print(f"  C clean vs both-noised:        "
          f"{chip.resonance(c_clean['final'], c_both['final']):.3f}")
    print(f"  C origin-only vs both-noised:  "
          f"{chip.resonance(c_origin['final'], c_both['final']):.3f}")
    print(f"  A clean vs origin-only-noised (control): "
          f"{chip.resonance(a_clean['final'], a_origin['final']):.3f}")
    print("  Reading: if C origin-only matches A (~0.929), the extra")
    print("  sensitivity comes entirely from the noisy sig_prev")
    print("  inside the anchor. NOTE (v8): the disagreement-fraction")
    print("  model that v7 used to explain the √2 is REFUTED as a")
    print("  mechanism — see the probe below. The decomposition")
    print("  itself stands; the model does not. The v5 0.905 vs")
    print("  v6 0.889 difference is draw variation, not correlation")
    print("  — v5's sources were already independent draws, and C")
    print("  both-noised ranges 0.893-0.914 across anchor-noise seed")
    print("  bases. Report the range (~0.90 ± 0.01), not either end.")

    # Real disagreement fraction (v8): probe field 10.
    print("\n--- Disagreement probe: window_bundle vs anchor in field 10 ---")
    for mode in ["A", "B"]:
        fracs = measure_disagreement(mod1024, h1, sig1, mode,
                                     aperiodic_fn, depth_max=50)
        print(f"  mode {mode}: mean {sum(fracs) / len(fracs):.3f}, "
              f"min {min(fracs):.3f}, max {max(fracs):.3f} (n={len(fracs)})")
    print("  Reading: v7's model assumed ~0.50. Measured A 0.139,")
    print("  B 0.346. With the real fractions the model would")
    print("  predict A at 15% = 0.15 x 0.139 = 0.021, but the")
    print("  measured diff is 0.071. The 15% fit was a coincidence")
    print("  of the assumed 50%. The noise enters as h0 and")
    print("  crosses all 10 fields and 50 hops; the final diff is")
    print("  an emergent result of the trajectory, not a one-step")
    print("  vote. Model REFUTED as a mechanism.")

    # Noise-rate sweep: does the disagreement model hold at 30%?
    print("\n--- Noise-rate sweep: 5/15/30/45% (model limits, 4 points) ---")
    import math
    for rate in [0.05, 0.15, 0.30, 0.45]:
        a_clean = run_chain(mod1024, h1, sig1, "A", aperiodic_fn, "",
                            depth_max=50, plateau_lo=41, verbose=False)
        a_noisy = run_chain(mod1024, h1, sig1, "A", aperiodic_fn, "",
                            depth_max=50, plateau_lo=41, verbose=False,
                            noise_origin=True, noise_rate=rate)
        c_clean = run_chain(mod1024, h1, sig1, "C", aperiodic_fn, "",
                            depth_max=50, plateau_lo=41, verbose=False)
        c_noisy = run_chain(mod1024, h1, sig1, "C", aperiodic_fn, "",
                            depth_max=50, plateau_lo=41, verbose=False,
                            noise_origin=True, noise_anchor_sig=True,
                            noise_rate=rate)
        a_diff = 1 - chip.resonance(a_clean["final"], a_noisy["final"])
        c_diff = 1 - chip.resonance(c_clean["final"], c_noisy["final"])
        print(f"  rate {rate}: A diff {a_diff:.3f} (model {rate * 0.5:.3f}) | "
              f"C diff {c_diff:.3f} (model {rate * 0.5 * math.sqrt(2):.3f}) | "
              f"C/A {c_diff / a_diff:.2f}")
    print("  Reading: A saturates near ~0.10 (0.052/0.071/0.094/")
    print("  0.099); C grows roughly linearly (0.042/0.111/0.185/")
    print("  0.255). The C/A ratio is 0.81/1.56/1.97/2.58 across")
    print("  rates, so √2 is only local to 15%. At 5% C is even")
    print("  less sensitive than A. What stands: mode A has a noise")
    print("  ceiling (~0.10); mode C does not, in the measured")
    print("  range. No functional form (exponential vs floor) is")
    print("  claimed — with 4 points neither fits cleanly, and the")
    print("  result is the saturation itself, not its shape.")
    print("\nProduction note (corrected): run_flow passes the recognised")
    print("episode signature or the concept vector as the attractor —")
    print("neither is chained synthesis. Chained abstraction is a dry-")
    print("test mode, not implemented in production. Applying A or C")
    print("to production requires adding a chained synthesis path,")
    print("which is a design decision, not a parameter change.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
