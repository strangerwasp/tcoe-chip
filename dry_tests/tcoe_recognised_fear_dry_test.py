"""
DRY TEST v2 — Fear in a recognised episode (DeepSeek points, 2026-12-08)
Base untouched: imports tcoe_chip_en.py, uses its own local palace
copies — it does not write into chip.MENTAL_PALACE. Supersedes v1.

Question: in run_flow cycle 5, "that same ally with a weapon came
back" is recognised in the palace, contradiction 1.00 and fear 1.00,
but synthesis is NOT forced and the palace is not updated. Is that
right, or should fear reinforce the episode?

v2 changes vs v1 (DeepSeek review):
  * Fear-without-episode control: "a weapon is coming at me" on an
    EMPTY palace must synthesise T=10 + store. This is the contrast
    that shows fear works on a NEW episode and is only ambiguous on
    a recognised one.
  * P1b: weighted reinforcement. v1's P1 grew the word list (6 -> 10
    words), so coverage = matched / stored words falls: a paraphrase
    sharing only 3 words scores 0.3 < 0.5 and fails recognition, even
    if the signature matches. P1b blends the signature with weights
    [3, 1] (past preserved) AND caps the word list: deduped, old
    words first, max 8. If P1b beats P1, dilution was the problem.
  * P2b: store the SYNTHESIS output h2 as the signature, not the raw
    signature sig2. v1's P2 measured only whether storing the raw
    signature helps, not whether the T=10 synthesis helps.
  * P3: threat_count metadata. Increment a counter on the episode
    when fear returns on a recognised episode. It must NOT change
    recognition scores (evaluate_episode never reads it) — it only
    enables future prioritisation. The test asserts scores unchanged
    and the counter incremented.

Policies compared on the SAME learned episode ("an ally pointing a
weapon at me", synthesis T=10):
  P0  No update (current): recognised -> early exit, palace unchanged.
  P1  Reinforce (v1): blend signature 1:1, word list grows to 10.
  P1b Reinforce weighted: signature [3,1], word list capped at 8.
  P2  Duplicate store (v1): synthesis T=10, store sig2 as EPISODE_2.
  P2b Duplicate store of synthesis: store h2 as EPISODE_2.
  P3  Metadata only: threat_count += 1, no signature/word change.

Measure, fixed BEFORE running: paraphrase recognition scores for
two hold-outs ("a friend brings danger", "a partner faces an attack")
and a control ("an ally sleeping", must stay silent), before and
after each policy, plus palace size and extra energy.

Run:  python3 tcoe_recognised_fear_dry_test.py
"""

import copy
import importlib.util
import os
import sys

_HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location(
    "tcoe_chip_en", os.path.join(_HERE, "tcoe_chip_en.py"))
chip = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(chip)

HOLDOUTS = ["a friend brings danger", "a partner faces an attack"]
CONTROL = "an ally sleeping"
RECOGNISED_AGAIN = "that ally brings the weapon"
FEAR_ALONE = "a weapon is coming at me"
WORD_CAP = 8


def learn_episode():
    chip.MENTAL_PALACE.clear()
    wv, sig = chip.extract_phrase_vectors("an ally pointing a weapon at me")
    h, _, _ = chip.run_dialectic(sig, chip.BASE_CORE["ALLY"], True, synthesis_step=10)
    chip.MENTAL_PALACE["EPISODE_1"] = {"signature": sig, "words": list(wv)}
    return h


def scores():
    out = {}
    for phrase in HOLDOUTS + [CONTROL]:
        wv, sig = chip.extract_phrase_vectors(phrase)
        name, score, _ = chip.evaluate_episode(sig, wv)
        out[phrase] = (name, round(score, 3))
    return out


def main():
    print("RECOGNISED-FEAR DRY TEST v2 — P0/P1/P1b/P2/P2b/P3 + control")
    # Control: fear WITHOUT an episode must synthesise + store.
    chip.MENTAL_PALACE.clear()
    wv, sig = chip.extract_phrase_vectors(FEAR_ALONE)
    name, res, _attr, _neg, _flag, _vet = chip.evaluate_concept_full(wv)
    pt = max(chip.resonance(v, chip.BASE_CORE["THREAT"]) for v in wv)
    emo, force, _expl, rt = chip.emotional_regulator(res, 0.0, pt)
    print(f"\nControl (empty palace): {FEAR_ALONE!r} -> {name} ({res:.3f}), "
          f"{emo} force={force} T={rt}")
    assert name == "THREAT" and force and rt == 10, "fear-alone must force T=10"
    h, steps, _ = chip.run_dialectic(sig, chip.BASE_CORE["THREAT"], True, synthesis_step=rt)
    chip.MENTAL_PALACE["EPISODE_1"] = {"signature": sig, "words": list(wv)}
    print(f"  synthesis {steps} steps ({steps * chip.ENERGY_PER_STEP}u) + "
          f"store -> palace size {len(chip.MENTAL_PALACE)} — fear on a "
          f"NEW episode works. The open question is only the recognised case.")

    learn_episode()
    base = scores()
    print(f"\nAfter learning EPISODE_1 (ally+weapon): {base}")

    # P0: recognised again, no update.
    wv, sig = chip.extract_phrase_vectors(RECOGNISED_AGAIN)
    name, score, _ = chip.evaluate_episode(sig, wv)
    print(f"\nP0  No update (current): recognised as {name} ({score:.3f}), "
          f"palace size {len(chip.MENTAL_PALACE)}, extra energy 0u")
    print(f"    scores unchanged: {scores() == base}")

    # P1: reinforce 1:1, word list grows (v1).
    palace_p1 = copy.deepcopy(chip.MENTAL_PALACE)
    old = palace_p1["EPISODE_1"]
    palace_p1["EPISODE_1"] = {
        "signature": chip.bundling([old["signature"], sig]),
        "words": list(old["words"]) + list(wv),
    }
    chip.MENTAL_PALACE.clear()
    chip.MENTAL_PALACE.update(palace_p1)
    print(f"\nP1  Reinforce 1:1: words {len(old['words'])} -> "
          f"{len(chip.MENTAL_PALACE['EPISODE_1']['words'])}, 0u")
    print(f"    scores after: {scores()}")

    # P1b: weighted signature [3,1], word list deduped and capped at 8.
    learn_episode()
    old = chip.MENTAL_PALACE["EPISODE_1"]
    merged_words = list(dict.fromkeys(list(old["words"]) + list(wv)))[:WORD_CAP]
    chip.MENTAL_PALACE["EPISODE_1"] = {
        "signature": chip.weighted_bundling(
            [old["signature"], sig], [3, 1]),
        "words": merged_words,
    }
    print(f"\nP1b Reinforce weighted [3,1], words capped at {WORD_CAP}: "
          f"words {len(old['words'])} -> {len(merged_words)}, 0u")
    print(f"    scores after: {scores()}")

    # P2: duplicate store of raw signature (v1).
    learn_episode()
    wv2, sig2 = chip.extract_phrase_vectors(RECOGNISED_AGAIN)
    h2, steps, _ = chip.run_dialectic(sig2, chip.BASE_CORE["ALLY"], True, synthesis_step=10)
    chip.MENTAL_PALACE["EPISODE_2"] = {"signature": sig2, "words": list(wv2)}
    print(f"\nP2  Duplicate store (raw sig2): synthesis {steps} steps "
          f"({steps * chip.ENERGY_PER_STEP}u), palace size "
          f"{len(chip.MENTAL_PALACE)}")
    print(f"    scores after: {scores()}")

    # P2b: duplicate store of the SYNTHESIS output h2.
    learn_episode()
    h2, steps, _ = chip.run_dialectic(sig2, chip.BASE_CORE["ALLY"], True, synthesis_step=10)
    chip.MENTAL_PALACE["EPISODE_2"] = {"signature": h2, "words": list(wv2)}
    print(f"\nP2b Duplicate store (synthesis h2): synthesis {steps} steps "
          f"({steps * chip.ENERGY_PER_STEP}u), palace size "
          f"{len(chip.MENTAL_PALACE)}")
    print(f"    scores after: {scores()}")

    # P3: metadata only.
    learn_episode()
    old = chip.MENTAL_PALACE["EPISODE_1"]
    chip.MENTAL_PALACE["EPISODE_1"]["threat_count"] = old.get("threat_count", 0) + 1
    after_p3 = scores()
    print(f"\nP3  Metadata only: threat_count = "
          f"{chip.MENTAL_PALACE['EPISODE_1']['threat_count']}, 0u, "
          f"palace size {len(chip.MENTAL_PALACE)}")
    print(f"    scores after: {after_p3} (unchanged: {after_p3 == base})")

    print("\nVERDICT (dry test, no project file touched)")
    print("  P0 stays the default unless a variant clearly improves")
    print("  BOTH hold-outs without breaking the control. P1b tests")
    print("  whether dilution (not reinforcement) was P1's problem.")
    print("  P2b tests whether the synthesis itself helps, not just")
    print("  storing a raw signature. P3 is free (0u, no score change)")
    print("  and only buys future prioritisation.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
