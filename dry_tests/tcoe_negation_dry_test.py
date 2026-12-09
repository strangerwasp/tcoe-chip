"""
DRY TEST — Negation: Gemini excitation/inhibition vs N2 (2026-12-08)
Base untouched: imports tcoe_chip_en.py, installs the 4 benchmark
roots (LIGHT/HEAT/MUSIC/DOOR) in memory only, exactly as
tcoe_benchmark_outside_vocab.py does.

The bug (benchmark diagnostic): evaluate_concept uses max-only, so
"lamp without light" gives peak 1.000 — "lamp" (LIGHT, intact) wins,
the negated "light" is ignored. The negation IS encoded (xor with
NEGATION_VECTOR, ~0.50 to the original), but the decision never reads it.

Three candidate fixes, all tested on the SAME phrases:
  A  Baseline (current): concept = argmax pos_peak, if >= 0.578.
  B  Gemini: for each concept compute pos_peak AND neg_peak, where
     neg_peak = max resonance(vp, xor(concept, NEGATION_VECTOR)).
     B1 net = pos - 0.5 * neg_peak        (Gemini's predicted numbers:
                                           "not lamp" 0.5-0.5=0.0,
                                           "lamp without light" 1-0.5=0.5)
     B2 net = pos - (neg_peak - 0.5)      (inhibition is only the
                                           excess over the noise floor;
                                           normal positives keep net=pos)
     Decision: concept if net >= 0.578 else UNKNOWN.
     Extra flag: pos >= 0.578 AND neg >= 0.578 -> contradiction
     (Gemini's "ally is not a friend" case: feed contradiction_C).
  C  N2 (earlier dry validation): register NOT_X = xor(X, NEGATION)
     as a competing concept. If the best peak is a NOT_X, return
     UNKNOWN (the negated concept). If pos wins, return the concept.

Phrases, fixed BEFORE running:
  Positives (must stay recognised): lamp light, glow shine,
    heater warm, song melody, door gate, a small cat sleeping,
    a partner arrived bringing supplies.
  Negations (must become UNKNOWN): not lamp, lamp without light,
    not glow, not heater, heater without warm, not cat, not ally.
  Contradiction-flag cases: an ally is not a friend,
    ally without trust (trust is unknown — expect no flag, honest).

Run:  python3 tcoe_negation_dry_test.py
"""

import importlib.util
import os
import sys

_HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location(
    "tcoe_chip_en", os.path.join(_HERE, "tcoe_chip_en.py"))
chip = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(chip)

THRESHOLD = chip.DECISION_THRESHOLD  # 0.578

NEW_ROOTS_SPEC = {
    "LIGHT": ("lamp", [("light", 0.15, 41), ("glow", 0.16, 42), ("shine", 0.18, 43)]),
    "HEAT": ("heater", [("warm", 0.15, 51), ("stove", 0.16, 52), ("fire", 0.18, 53)]),
    "MUSIC": ("song", [("melody", 0.15, 61), ("tune", 0.16, 62), ("rhythm", 0.18, 63)]),
    "DOOR": ("door", [("gate", 0.15, 71), ("entrance", 0.16, 72), ("portal", 0.18, 73)]),
}

CORE = {}
for name, (root_word, family) in NEW_ROOTS_SPEC.items():
    root = chip.deterministic_vector(f"ROOT_{name}")
    CORE[name] = root
    chip.BASE_VOCABULARY[root_word] = root
    for word, noise, seed in family:
        chip.BASE_VOCABULARY[word] = chip.add_noise(root, noise, seed=seed)
chip.STEM_VOCABULARY.update(
    {chip._stem(k): k for k in list(chip.BASE_VOCABULARY)})
CORE.update(dict(chip.BASE_CORE))  # CATTINESS / ALLY / THREAT

NOT_CORE = {f"NOT_{k}": chip.xor_op(v, chip.NEGATION_VECTOR)
            for k, v in CORE.items()}


def _vectors(phrase):
    return chip.extract_phrase_vectors(phrase)[0]


def baseline(phrase):
    wv = _vectors(phrase)
    best, best_res = "UNKNOWN", 0.0
    for name, v in CORE.items():
        p = max(chip.resonance(x, v) for x in wv)
        if p > best_res:
            best, best_res = name, p
    return (best if best_res >= THRESHOLD else "UNKNOWN"), best_res


def gemini(phrase, formula):
    wv = _vectors(phrase)
    best, best_net, best_pos, best_neg = "UNKNOWN", 0.0, 0.0, 0.0
    contradiction = False
    for name, v in CORE.items():
        pos = max(chip.resonance(x, v) for x in wv)
        neg = max(chip.resonance(x, chip.xor_op(v, chip.NEGATION_VECTOR)) for x in wv)
        if pos >= THRESHOLD and neg >= THRESHOLD:
            contradiction = True
        net = (pos - 0.5 * neg) if formula == "B1" else (pos - (neg - 0.5))
        net = max(0.0, min(1.0, net))
        if net > best_net:
            best, best_net, best_pos, best_neg = name, net, pos, neg
    return ((best if best_net >= THRESHOLD else "UNKNOWN"),
            best_pos, best_neg, best_net, contradiction)


def n2(phrase):
    wv = _vectors(phrase)
    best, best_res, best_is_neg = "UNKNOWN", 0.0, False
    for name, v in CORE.items():
        p = max(chip.resonance(x, v) for x in wv)
        if p > best_res:
            best, best_res, best_is_neg = name, p, False
    for name, v in NOT_CORE.items():
        p = max(chip.resonance(x, v) for x in wv)
        if p > best_res:
            best, best_res, best_is_neg = name, p, True
    if best_is_neg:
        return "UNKNOWN (NOT_*)", best_res
    return (best if best_res >= THRESHOLD else "UNKNOWN"), best_res


def gemini_b3_and_veto(phrase):
    """Two stronger variants, added after the first run showed
    B1 breaks a positive and B2/N2 do not fix 'lamp without light':
      B3   net = pos - 2 * (neg - 0.5)   (inhibition weighted x2)
      VETO concept if neg_peak >= THRESHOLD (a negated concept
           present at full strength vetoes that concept, whatever
           pos is); otherwise the baseline concept.
    """
    wv = _vectors(phrase)
    best_b3, best_net3 = "UNKNOWN", 0.0
    vetoed, best_veto = set(), "UNKNOWN"
    best_pos, best_pos_res = "UNKNOWN", 0.0
    for name, v in CORE.items():
        pos = max(chip.resonance(x, v) for x in wv)
        neg = max(chip.resonance(x, chip.xor_op(v, chip.NEGATION_VECTOR)) for x in wv)
        net3 = max(0.0, min(1.0, pos - 2 * (neg - 0.5)))
        if net3 > best_net3:
            best_b3, best_net3 = name, net3
        if pos > best_pos_res:
            best_pos, best_pos_res = name, pos
        if neg >= THRESHOLD:
            vetoed.add(name)
    if best_pos not in vetoed and best_pos_res >= THRESHOLD:
        best_veto = best_pos
    return ((best_b3 if best_net3 >= THRESHOLD else "UNKNOWN"), best_net3,
            best_veto, sorted(vetoed))


POSITIVES = [
    ("lamp light", "LIGHT"), ("glow shine", "LIGHT"),
    ("heater warm", "HEAT"), ("song melody", "MUSIC"),
    ("door gate", "DOOR"), ("a small cat sleeping", "CATTINESS"),
    ("a partner arrived bringing supplies", "ALLY"),
]
NEGATIONS = [
    "not lamp", "lamp without light", "not glow", "not heater",
    "heater without warm", "not cat", "not ally",
]
CONTRA_FLAG = ["an ally is not a friend", "ally without trust"]


def main():
    print("NEGATION DRY TEST — baseline vs Gemini B1/B2 vs N2")
    print(f"THRESHOLD = {THRESHOLD:.3f}\n")

    print("Positives (must stay recognised)")
    for phrase, want in POSITIVES:
        b, br = baseline(phrase)
        g1, p1, n1, net1, _ = gemini(phrase, "B1")
        g2, p2, n2v, net2, _ = gemini(phrase, "B2")
        n, nr = n2(phrase)
        print(f"  {phrase!r:<38} want {want:<9} base {b} ({br:.3f}) | "
              f"B1 {g1} ({net1:.3f}) | B2 {g2} ({net2:.3f}) | N2 {n} ({nr:.3f})")

    print("\nNegations (must become UNKNOWN)")
    for phrase in NEGATIONS:
        b, br = baseline(phrase)
        g1, p1, n1, net1, c1 = gemini(phrase, "B1")
        g2, p2, n2v, net2, c2 = gemini(phrase, "B2")
        n, nr = n2(phrase)
        print(f"  {phrase!r:<26} base {b} ({br:.3f}) | "
              f"B1 {g1} pos {p1:.3f} neg {n1:.3f} net {net1:.3f} | "
              f"B2 {g2} pos {p2:.3f} neg {n2v:.3f} net {net2:.3f} | "
              f"N2 {n} ({nr:.3f})")

    print("\nContradiction-flag cases (Gemini: pos+neg both >= threshold)")
    for phrase in CONTRA_FLAG:
        b, br = baseline(phrase)
        _, p, n, net, flag = gemini(phrase, "B2")
        print(f"  {phrase!r:<30} base {b} ({br:.3f}) | "
              f"pos {p:.3f} neg {n:.3f} net {net:.3f} | flag={flag}")

    print("\nDouble negation (known limitation, all approaches)")
    for phrase in ["not not lamp"]:
        b, br = baseline(phrase)
        _, p, n, net, _ = gemini(phrase, "B2")
        nn, nr = n2(phrase)
        print(f"  {phrase!r} base {b} ({br:.3f}) | "
              f"B2 UNKNOWN? net {net:.3f} (pos {p:.3f} neg {n:.3f}) | N2 {nn} ({nr:.3f})")

    print("\nStronger variants (added after first run: B1 breaks a")
    print("positive, B2/N2 do not fix 'lamp without light')")
    for phrase, want in POSITIVES:
        b3, net3, veto, _ = gemini_b3_and_veto(phrase)
        print(f"  positive {phrase!r:<38} want {want:<9} B3 {b3} ({net3:.3f}) | VETO {veto}")
    for phrase in NEGATIONS:
        b3, net3, veto, vetoed = gemini_b3_and_veto(phrase)
        print(f"  negation {phrase!r:<26} B3 {b3} ({net3:.3f}) | VETO {veto} vetoed={vetoed}")

    print("\nVERDICT (dry test, no project file touched)")
    print("  Corrected verdict — read the tables, not the first draft:")
    print("  * Single negations ('not lamp') were NEVER the bug:")
    print("    baseline already returns UNKNOWN (0.52); N2 just")
    print("    makes it explicit, NOT_LIGHT peak 1.000.")
    print("  * Gemini B1 fixes 'lamp without light' (net 0.567) by")
    print("    0.011, but breaks a routine positive: 'a partner")
    print("    arrived' drops to 0.570 -> UNKNOWN. It taxes every")
    print("    positive by ~0.25. Not safe.")
    print("  * Gemini B2 preserves positives (partner 0.803, glow")
    print("    0.840) but does NOT fix 'lamp without light' (0.634)")
    print("    or 'heater without warm' (0.656). Gemini's predicted")
    print("    neg_peak 1.00 was wrong: 'light' is a 15% noisy")
    print("    family member, so neg_peak is 0.866, not 1.00.")
    print("  * N2 (max-wins) also does not fix 'lamp without light':")
    print("    pos 1.000 beats neg 0.866.")
    print("  * The stronger variants (see table) are the candidates")
    print("    to choose from: B3 (inhibition x2) and VETO (a negated")
    print("    concept at >= threshold vetoes that concept).")
    print("  * 'an ally is not a friend' is not an UNKNOWN case:")
    print("    pos 1.000 and neg 0.869 are both real — the honest")
    print("    reading is contradiction, which the flag catches,")
    print("    and the emotional regulator can then synthesise on it.")


if __name__ == "__main__":
    sys.exit(main())
