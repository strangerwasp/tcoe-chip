# TCOE chip — an exploratory reasoning model in 1024-bit vectors

Exploratory, unpublished work. Put here so anyone who finds it can use it if it is useful. No paper, no product, no support promised.

## What this is

A small Python model derived from the Teoria da Correlação Ontológica Evolutiva (TCOE), an unpublished philosophical theory by Hadrian.

It combines:

- binary hyperdimensional vectors, 1024D
- DecaNet, a 10-field dialectic (affirmation, negation, graduation, neutrality, potentiality, intensity, extensity, rational/intuitive opposition, synthesis, with field 10 restored to invariant/variant)
- SIDIS selective attention
- a Mental Palace for episodes
- variable maturation time `T`, depending on familiarity and contradiction
- an emotional regulator (fear, curiosity, and related signals)
- a negation VETO

The code is a software simulation. It is not hardware, not a neuromorphic chip, and not a product.

## What it is not

- No sensor encoder. Input is still hand-built text tokens.
- Tiny vocabulary: 3 original concepts (CAT, ALLY, THREAT) plus 4 new roots in the benchmark (LIGHT, HEAT, MUSIC, DOOR).
- Energy is reported in internal units (`u`), not watts.
- No external baseline against standard HDC, a neural network, or a language model, except a bundling-only ablation inside the benchmark.
- Results are for this toy setup. They do not prove open-vocabulary understanding.

## How to run

Python 3.12, no external dependencies.

```bash
python3 tcoe_chip_en.py
python3 tcoe_emergence_test.py
python3 tcoe_benchmark_outside_vocab.py
```

All three exit 0 on the checked run (2026-12-09).

The `dry_tests/` folder contains small experiments that were used to decide what **not** to change in the main code. They are not part of the main flow.

## Measured results, with limits

- Emergence test E1–E5: all pass on this test, verdict EMERGENCE on this test only.
- Benchmark outside the 3-concept vocabulary B1–B6: all pass, plus Negation VETO 4/4. This is root-family generalisation, not open vocabulary.
- Field 10, final characterisation (v8): three modes from the same mechanism, differing only by the attractor passed to it. Mode A (anchor = previous state) 0.698/0.579, mode B (anchor = first lemma) 0.881/0.746, mode C (anchor = bundling of lemma and previous signature) 0.781/0.747. Mode A has a noise ceiling near 0.10 in the measured range; mode C does not.
- A disagreement-fraction model for noise propagation was tested and refuted. The measured disagreement fractions inside field 10 were A 0.139 and B 0.346, not 0.50, and the model with the real fractions predicts 0.021 against 0.071 measured for mode A at 15% noise.

Open limits are stated in the code and in the infographic, including the small vocabulary, the hand-built encoder, and shared offsets in the dry tests.

## Infographic

`docs/infografico.html` is a self-contained visual summary of the whole system, in Portuguese, with the results, the refuted models, the tests that were decided not to apply, and an interactive maturation-T calculator. Open it in a browser. It is documentation, not proof.

## License

MIT. See `LICENSE`.
