"""Emergence hold-out test for the autonomous TCOE chip.

Question it answers (Hadrian's, 2026-12-06): is the chip *emergent* --
solving a case it never saw, because synthesis created a reusable
attractor -- or is it only *remembering* episodes it was shown?

The test is run against the corrected English build in
``tcoe_chip_en.py`` (SIDIS standby gated on M_base; episode recognition
requires >= 2 matching words and >= 50% coverage).

Criteria, fixed BEFORE running:
  E1  One-shot learning: after ONE exposure to "an ally pointing a
      weapon at me", a paraphrase is recognised as EPISODE_1.
  E2  Lexical novelty: the paraphrases share NO exact content word
      with the training phrase -- only root-shared synonyms
      (friend/partner -> ALLY root, danger/attack -> THREAT root).
      Passing E1+E2 rules out exact-word memorisation.
  E3  Reusable synthesis (the emergence criterion): the synthesis
      vector h_final produced in the contradiction cycle must itself
      work as a new attractor. A held-out mixed phrase must resonate
      with h_final above DECISION_THRESHOLD (0.578), and h_final must
      resonate with its own training signature above that threshold.
      If E3 fails, the chip remembers episodes but synthesis creates
      nothing reusable -- memory, not emergence.
  E4  No false emergence (controls): single-keyword phrases
      ("an ally sleeping", "a friend sleeping"), an unrelated concept
      ("a cat meowing") and pure noise ("the wind blows hard") must
      NOT recognise EPISODE_1.
  E5  Variable T emergence: the same reusable-synthesis test, but
      learning at the variable maturation time, not fixed T=10.
      E5a known: "a small cat sleeping on the wall" (familiarity
      1.00, no contradiction) learns at T=4 (16u) and its h_final
      must still work as an attractor for held-out cat paraphrases.
      E5b unknown: the same cat signature with 40% noise
      (familiarity 0.55) learns at T=12 (48u) and its h_final must
      work for the same hold-outs AND beat the fixed-T=10 h_final
      on them. If variable T only saved energy for the known and
      did nothing for the unknown, E5b fails.

Run:  python3 tcoe_emergence_test.py
Exit code 0 only if E1, E2, E3, E4 and E5 all pass.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import tcoe_chip_en as chip

TRAIN = "an ally pointing a weapon at me"
PARAPHRASES = [
    "a friend brings danger",       # zero exact content words shared
    "a partner faces an attack",    # zero exact content words shared
]
CONTROLS = [
    "an ally sleeping",
    "a friend sleeping",
    "a cat meowing",
    "the wind blows hard",
]

# Exact content words of the training phrase (after the chip's own
# tokeniser drops <=2-letter tokens). A paraphrase passes the
# lexical-novelty check only if it shares none of these.
TRAIN_CONTENT_WORDS = set(chip._tokens(TRAIN)) - chip.STOPWORDS


def _content_words(phrase):
    return set(chip._tokens(phrase)) - chip.STOPWORDS


def _variable_T_for(word_vectors):
    """T for a phrase, from its own familiarity and contradiction."""
    _, familiarity, _ = chip.evaluate_concept(word_vectors)
    peak_ally = max(chip.resonance(vp, chip.BASE_CORE["ALLY"]) for vp in word_vectors)
    peak_threat = max(chip.resonance(vp, chip.BASE_CORE["THREAT"]) for vp in word_vectors)
    contradiction = 1.0 if (peak_ally >= chip.DECISION_THRESHOLD
                            and peak_threat >= chip.DECISION_THRESHOLD) else 0.0
    return chip.variable_maturation_T(familiarity, contradiction), familiarity, contradiction


def learn_training_episode():
    """One exposure: run the contradiction cycle, keep h_final.

    Now at the variable T, not fixed T=10. For this training phrase
    (familiarity 1.00, contradiction 1.0) the rule gives T=10, so
    E1-E3 are unchanged; the variable part is exercised in E5.
    """
    word_vectors, signature = chip.extract_phrase_vectors(TRAIN)
    T, fam, contra = _variable_T_for(word_vectors)
    h_final, steps, _ = chip.run_dialectic(
        signature, chip.BASE_CORE["ALLY"], synthesis_required=True, synthesis_step=T
    )
    chip.MENTAL_PALACE["EPISODE_1"] = {
        "signature": signature,
        "words": list(word_vectors),
    }
    return signature, h_final, steps


def main():
    results = {}
    chip.MENTAL_PALACE.clear()
    train_sig, h_final, steps = learn_training_episode()
    print(f"Training: {TRAIN!r} (one exposure, synthesis in {steps} steps)")
    print(f"  h_final vs ALLY:   {chip.resonance(h_final, chip.BASE_CORE['ALLY']):.3f}")
    print(f"  h_final vs THREAT: {chip.resonance(h_final, chip.BASE_CORE['THREAT']):.3f}")
    print(f"  h_final vs train signature: "
          f"{chip.resonance(h_final, train_sig):.3f} "
          f"(threshold {chip.DECISION_THRESHOLD:.3f})")
    print()

    # --- E1 + E2: one-shot learning with lexical novelty ---
    e1 = e2 = True
    for phrase in PARAPHRASES:
        wv, sig = chip.extract_phrase_vectors(phrase)
        name, score, _ = chip.evaluate_episode(sig, wv)
        overlap = _content_words(phrase) & TRAIN_CONTENT_WORDS
        ok_recognised = name == "EPISODE_1"
        ok_novel = not overlap
        e1 &= ok_recognised
        e2 &= ok_novel
        print(f"E1/E2 {phrase!r}: recognised={name} score={score:.3f} "
              f"shared_words={sorted(overlap) or 'none'} "
              f"-> {'PASS' if ok_recognised and ok_novel else 'FAIL'}")
    results["E1 one-shot learning"] = e1
    results["E2 lexical novelty (no shared content words)"] = e2
    print()

    # --- E3: is the synthesis vector itself a reusable attractor? ---
    e3_train = chip.resonance(h_final, train_sig) >= chip.DECISION_THRESHOLD
    e3_holdout = True
    for phrase in PARAPHRASES:
        _, sig = chip.extract_phrase_vectors(phrase)
        r = chip.resonance(h_final, sig)
        ok = r >= chip.DECISION_THRESHOLD
        e3_holdout &= ok
        print(f"E3    h_final vs {phrase!r}: resonance={r:.3f} "
              f"(threshold {chip.DECISION_THRESHOLD:.3f}) -> {'PASS' if ok else 'FAIL'}")
    print(f"E3    h_final vs its own training signature: "
          f"{chip.resonance(h_final, train_sig):.3f} -> {'PASS' if e3_train else 'FAIL'}")
    results["E3 synthesis is a reusable attractor"] = e3_train and e3_holdout
    print()

    # --- E4: controls must NOT recognise the episode ---
    e4 = True
    for phrase in CONTROLS:
        wv, sig = chip.extract_phrase_vectors(phrase)
        name, score, _ = chip.evaluate_episode(sig, wv)
        ok = name is None
        e4 &= ok
        print(f"E4    {phrase!r}: recognised={name} score={score:.3f} "
              f"-> {'PASS' if ok else 'FAIL'}")
    results["E4 controls stay silent"] = e4
    print()

    # --- E5: variable-T emergence ---
    # E5a known cat at T=4; E5b noisy cat at T=12 vs fixed T=10.
    holdouts_cat = ["a feline sleeping", "a cat meowing"]
    e5 = True
    wv_cat, sig_cat = chip.extract_phrase_vectors("a small cat sleeping on the wall")
    T_known, fam_known, _ = _variable_T_for(wv_cat)
    h_known, steps_known, _ = chip.run_dialectic(
        sig_cat, chip.BASE_CORE["CATTINESS"], synthesis_required=True, synthesis_step=T_known)
    print(f"E5a   known cat: fam={fam_known:.3f} -> T={T_known} ({steps_known * chip.ENERGY_PER_STEP:.0f}u)")
    for phrase in holdouts_cat:
        _, sig = chip.extract_phrase_vectors(phrase)
        r = chip.resonance(h_known, sig)
        ok = r >= chip.DECISION_THRESHOLD
        e5 &= ok
        print(f"E5a   h_final (T={T_known}) vs {phrase!r}: resonance={r:.3f} "
              f"-> {'PASS' if ok else 'FAIL'}")
    # E5b unknown: same cat, 40% noise, familiarity below threshold.
    noisy_cat = chip.add_noise(sig_cat, 0.40, seed=7)
    fam_noisy = chip.resonance(noisy_cat, chip.BASE_CORE["CATTINESS"])
    T_unknown = chip.variable_maturation_T(fam_noisy, 0.0)
    h_var, _, _ = chip.run_dialectic(
        noisy_cat, chip.BASE_CORE["CATTINESS"], synthesis_required=True, synthesis_step=T_unknown)
    h_fixed, _, _ = chip.run_dialectic(
        noisy_cat, chip.BASE_CORE["CATTINESS"], synthesis_required=True, synthesis_step=10)
    print(f"E5b   noisy cat 40%: fam={fam_noisy:.3f} -> variable T={T_unknown} "
          f"({T_unknown * chip.ENERGY_PER_STEP:.0f}u) vs fixed T=10 (40u)")
    for phrase in holdouts_cat:
        _, sig = chip.extract_phrase_vectors(phrase)
        r_var = chip.resonance(h_var, sig)
        r_fixed = chip.resonance(h_fixed, sig)
        ok = r_var >= chip.DECISION_THRESHOLD and r_var > r_fixed
        e5 &= ok
        print(f"E5b   h_final vs {phrase!r}: variable T={T_unknown} {r_var:.3f} "
              f"vs fixed T=10 {r_fixed:.3f} -> {'PASS' if ok else 'FAIL'}")
    results["E5 variable-T emergence"] = e5
    print()

    print("SUMMARY")
    for name, passed in results.items():
        print(f"  [{'PASS' if passed else 'FAIL'}] {name}")
    if all(results.values()):
        print("\nVerdict: EMERGENCE demonstrated on this test.")
    else:
        print("\nVerdict: MEMORY, not emergence -- the chip generalises via "
              "shared roots (E1+E2) but its synthesis vector carries no "
              "reusable attractor (E3). Fix synthesis before claiming "
              "emergence: e.g. anchor field 10 on the episode signature, "
              "or store a weighted bundle of attractor + episode instead "
              "of raw h_final.")
    return 0 if all(results.values()) else 1


if __name__ == "__main__":
    raise SystemExit(main())
