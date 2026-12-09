"""
DRY TEST — Composition vs consolidation (DeepSeek proposal, 2026-12-08)
Base untouched: imports tcoe_chip_en.py, keeps everything in memory.
Companion to tcoe_chained_abstraction_dry_test.py (v4), which proved
consolidation: paraphrases of the SAME content converge to one fixed
point (h_20 vs h_10 = 0.990, plateau h vs h1 ~0.80, plateau h vs
sig ~0.70).

Question: does chaining COMPOSE distinct lemmas when the content
varies? DeepSeek's distinction:
  * Consolidation (same content, repetition) -> contractive ->
    one fixed point (h_20 vs h_10 ~ 1.0).
  * Composition (different topics) -> non-contractive -> orbit
    (h_20 vs h_10 ~ 0.6), each hop a distinct lemma.

Prediction, fixed BEFORE running (DeepSeek's): the varied-topic
chain should give h_20 vs h_10 ~ 0.6, clearly below the
consolidation control's ~0.99.

Method, fixed BEFORE running:
  C1  Control: the same 9 paraphrases of "danger" as the v4 L3
      chain, depths 2-20, attractor = previous h.
  C2  Composition: 9 phrases cycling three topics (CATTINESS /
      ALLY / THREAT), depths 2-20, attractor = previous h.
      Both chains start from the same h1 (LEMMA_DANGER, ally +
      weapon synthesis T=10).
  Both report: plateau mean h vs h1 (11-20), plateau mean h vs
  sig (11-20), h_20 vs h_10, and how many depths have h vs sig
  below threshold (input lost at that step).

Vocabulary note: the chip has 10 words (cat/feline/meow,
ally/friend/partner, weapon/danger/attack/enemy). Unknown words
(knife, supplies, wall, garden...) each map to their own
deterministic random vector, so the varied phrases genuinely
differ in vector space — they are not the same sig relabelled.
Even so, every sig is built from the same 3 roots plus unknown
noise, so "different topics" here still live in one small space.
That is itself a finding about what this vocabulary can express.

Honest limits, stated BEFORE running: if C2 also converges to a
fixed point, the consolidation/composition distinction does not
hold in this vocabulary — the field-10 mechanism is contractive
under any inputs here, and distinct lemmas would need content
the vocabulary cannot express (the encoder bottleneck again).
The verdict below is computed from the measured numbers, not
hard-coded, so re-running the file cannot fake the outcome.

Run:  python3 tcoe_composition_dry_test.py
"""

import sys

import tcoe_chip_en as chip

THR = chip.DECISION_THRESHOLD

CONSOLIDATE_PHRASES = [
    "a friend brings danger", "a partner faces an attack",
    "a friend is threatened", "an ally is armed",
    "danger follows the partner", "a friend faces a weapon",
    "an ally brings danger", "a partner is threatened",
    "danger is coming",
]

COMPOSE_PHRASES = [
    "a cat sleeping on the wall",       # CATTINESS
    "a friend brings supplies",         # ALLY
    "a weapon is on the table",         # THREAT
    "a feline in the garden",           # CATTINESS
    "a partner arrives with food",      # ALLY
    "a knife is in the drawer",         # THREAT (knife is unknown word)
    "a cat in the garden",              # CATTINESS
    "an ally arrives",                  # ALLY
    "a weapon is coming at me",         # THREAT
]


def run_chain(h1, phrases, label):
    print(f"\n{label}")
    h = h1
    h10 = None
    plateau_h1 = []
    plateau_sig = []
    below_thr = 0
    for depth in range(2, 21):
        phrase = phrases[(depth - 2) % len(phrases)]
        wv, sig = chip.extract_phrase_vectors(phrase)
        h, _, _ = chip.run_dialectic(sig, h, True, synthesis_step=10)
        if depth == 10:
            h10 = h
        if depth >= 11:
            plateau_h1.append(chip.resonance(h, h1))
            plateau_sig.append(chip.resonance(h, sig))
        if chip.resonance(h, sig) < THR:
            below_thr += 1
        print(f"    depth {depth:>2}: {phrase!r:<32} h vs h1 "
              f"{chip.resonance(h, h1):.3f} | h vs sig "
              f"{chip.resonance(h, sig):.3f}")
    h20_vs_h10 = chip.resonance(h, h10)
    print(f"    plateau mean h vs h1 (11-20): "
          f"{sum(plateau_h1) / len(plateau_h1):.3f}")
    print(f"    plateau mean h vs sig (11-20): "
          f"{sum(plateau_sig) / len(plateau_sig):.3f}")
    print(f"    h_20 vs h_10: {h20_vs_h10:.3f}")
    print(f"    depths with h vs sig below threshold: {below_thr}/19")
    return h20_vs_h10, sum(plateau_h1) / len(plateau_h1), \
        sum(plateau_sig) / len(plateau_sig), below_thr


def main():
    print("COMPOSITION vs CONSOLIDATION DRY TEST — distinct lemmas or one fixed point?")
    print(f"THRESHOLD = {THR:.3f}")
    print("Prediction (DeepSeek): composition h_20 vs h_10 ~ 0.6 (orbit),")
    print("consolidation ~ 1.0 (fixed point).\n")

    wv1, sig1 = chip.extract_phrase_vectors("an ally pointing a weapon at me")
    h1, _, _ = chip.run_dialectic(
        sig1, chip.BASE_CORE["ALLY"], True, synthesis_step=10)
    print(f"h1 = LEMMA_DANGER, h1 vs ALLY "
          f"{chip.resonance(h1, chip.BASE_CORE['ALLY']):.3f}")

    c1 = run_chain(h1, CONSOLIDATE_PHRASES, "C1  Consolidation (same content)")
    c2 = run_chain(h1, COMPOSE_PHRASES, "C2  Composition (varied topics)")

    print("\nVERDICT (dry test, no project file touched)")
    if c2[0] >= 0.9:
        print("  C2 also converges to a fixed point (h_20 vs h_10 "
              f"{c2[0]:.3f}). The consolidation/composition distinction")
        print("  does NOT hold in this vocabulary: field 10 is")
        print("  contractive under any inputs here, because every sig")
        print("  is built from the same 3 roots plus unknown-word")
        print("  noise. Distinct lemmas need content the vocabulary")
        print("  cannot express — the encoder bottleneck again.")
        print(f"  The real difference is the level: plateau h vs h1 "
              f"{c1[1]:.3f} (C1) vs {c2[1]:.3f} (C2), plateau h vs sig "
              f"{c1[2]:.3f} vs {c2[2]:.3f}, with {c2[3]} depths below "
              f"threshold in C2 vs {c1[3]} in C1. Varied content gives "
              f"a muddier fixed point that barely carries each input.")
    elif c2[0] <= 0.7:
        print("  C2 is an orbit (h_20 vs h_10 "
              f"{c2[0]:.3f}): varied content produces distinct lemmas,")
        print("  as predicted. Consolidation and composition are two")
        print("  modes of the same mechanism, selected by the input.")
    else:
        print(f"  C2 is in between (h_20 vs h_10 {c2[0]:.3f}): neither "
              f"a clean fixed point nor a clean orbit. The distinction")
        print("  is partial and needs more topics to decide.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
