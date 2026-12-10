<p align="center">
  <a href="PAPER.md"><img src="https://img.shields.io/badge/Paper-v21-red" alt="Paper"></a>
  <a href="https://strangerwasp.github.io/tcoe-chip/infographic.html"><img src="https://img.shields.io/badge/Infographic-interactive-blue" alt="Infographic"></a>
  <a href="https://strangerwasp.github.io/tcoe-chip/assets/platos-key.mp4"><img src="https://img.shields.io/badge/Video-Platos_Key-orange" alt="Video"></a>
  <a href="tcoe_chip_en.py"><img src="https://img.shields.io/badge/Code-Python_3.12-green" alt="Code"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-lightgrey" alt="License"></a>
</p>

# TCOE chip — an exploratory reasoning model in 1024-bit vectors

![TCOE logo](docs/assets/tcoe-logo.webp)

<p align="center">
  <a href="PAPER.md">Paper</a> ·
  <a href="https://strangerwasp.github.io/tcoe-chip/infographic.html">Infographic</a> ·
  <a href="https://strangerwasp.github.io/tcoe-chip/infografico.html">Infográfico</a> ·
  <a href="#how-to-run">Quickstart</a> ·
  <a href="#07--field-10-the-final-characterisation-v21-final">Field 10</a> ·
  <a href="LICENSE">License</a>
</p>

Exploratory, unpublished work. Put here so anyone who finds it can use it if it is useful. No product, no support promised.

> **TL;DR.** I characterized the tenth field of a binary hyperdimensional dialectic empirically. The same mechanism produces three distinct regimes depending on the attractor it receives; its perfect retention of shared bits is architectural, not specific to any operator; the Boolean union preserves more exclusive bits than majority composition but does not keep the lemma closer. Two of my own models were refuted; four overstatements were corrected after audit. Every number reproduces by running the attached script.

> **Paper:** [Read PAPER.md](PAPER.md) — field 10 as a parameterized consolidation operator (v21, final, 743 lines, 7 tables, 3 figures). Every number reproducible by running `dry_tests/tcoe_fixed_anchor_dry_test.py`.

> **Context:** the [`context/`](context/) folder holds the TCOE philosophical manuscript, for readers interested in the broader framework — it is background, not evidence, and nothing in the paper depends on it.

> **Watch:** [Plato's Key — a single rotation aligns the senses to the cortex (10 s video)](https://strangerwasp.github.io/tcoe-chip/assets/platos-key.mp4)

> **Watch the explainer:** [The TCOE chip, explained in 2:50 — the ten fields as the system's discernment, with field 10 emphasised](https://strangerwasp.github.io/tcoe-chip/assets/tcoe-explainer.mp4)

> **Interactive infographic:** [Open the infographic in English](https://strangerwasp.github.io/tcoe-chip/infographic.html) — the whole system in one visual map, with the results, the refuted models, the tests that were decided not to apply, and an interactive maturation-T calculator. Portuguese version: [Abrir o infográfico em português](https://strangerwasp.github.io/tcoe-chip/infografico.html). The sections below carry the same content in text form.

A local, low-energy neuromorphic-inspired system — in the Terminator vs Skynet sense: instead of a giant central model, a compact system that learns like an animal, through symbolic logic, binary hypervectors of 1024 bits, and a ten-field dialectic.

- **1024** dimensions per vector (bits 0/1)
- **0.578** decision threshold (5σ above chance)
- **10** dialectical fields in DecaNet
- **160u** total energy of the main flow (8 cycles)
- **A · B · C** — three characterised modes of field 10, investigation closed in v21 (see the [paper](PAPER.md))
- **E1–E5 · B1–B6 · VETO 4/4** — emergence, benchmark and negation, all passing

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

---

## 01 — The foundation: TCOE theory

The chip is a derived product of the theory. Three pillars support everything that follows, and emergence is the stated goal: a system that is not brute force, but gains layers as it receives the world.

- **Paraconsistent realism.** Contradictions are not errors to discard: they are sources of emergence. In the chip, ally + weapon at the same time does not freeze the system — it triggers synthesis and becomes learning.
- **Tsallis non-extensive statistics.** Complex systems do not add up simply. Tsallis statistics enter as a tracker of emergence as complexity grows — long-range interactions, non-additivity.
- **Evolutionary hierarchy of intelligence.** Three levels built on each other — elementary → structural → conscious — which reappear in the chip architecture: sensors, structure, decision.

Inspirations:

- **Susanne Langer — the symbol.** A symbol is a matrix of intellections: a cat's silhouette carries the whole "cattiness"; the mind unpacks the world from a few invariant traits.
- **Mário Ferreira dos Santos — decadialectics.** Ten steps as a logical base, analogous to the decimal system: they scale with what is analysed. Known facts need few steps; unknown facts need more.
- **QT45 ribozyme (Gianni et al., Science 2026).** A small motif with complex emergent activity — and slow copying (72 days) as maturation control: precision without systemic explosion.

## 02 — Architecture in compartments

The base (the "cerebellum") is closed and untouched. Each sense is a separate compartment, with its own 1024-bit space, linked to the cortex by an XOR key kept outside the base. That is how the system leaves the closed circuit for external inputs without touching the core.

**Sensory compartments** — one 1024-bit space per sense. Vision, audio and thermal tested dry; touch planned. Each sense has its own roots and vectors, independent of the others. The sense delivers the silhouette — the invariant points — not the complete raw signal.

- Vision: its own visual roots
- Hearing: meow, roar, purr, gunshot, …
- Touch: planned sector
- Thermal sensor: 25–80°C gradient tested dry
- Language: encoder already embedded in the base

**Plato's Key** — the link, outside the base, dry test passed. One key per sense: `key = sense_anchor ⊕ cortex_anchor`, learned from a single anchor pair (hearing the meow while seeing the cat). No sound↔image dictionary: the sense vector, rotated by the key, falls directly into the cortex space. Rotation by XOR preserves Hamming distance, like turning the map without deforming it.

Condition discovered in the test: the key aligns the whole map only if all compartments share the same geometric offsets. With independent roots, it works inside one family (cat), but cross-sense contradiction disappears. Redefining the roots with shared offsets is the next step — it changes how roots are born, not DecaNet or SIDIS.

**Unified cortex — BASE_CORE.** The common space where the senses meet. All rotated vectors fall here and are compared by resonance (fraction of equal bits) against the root concepts: CATTINESS (root CAT), ALLY (root ALLY), THREAT (root THREAT). Below 0.578 → UNKNOWN (noise). The mental image also forms here: the mirrored geometry of the senses delivers the silhouette, and field-10 synthesis reconstructs the rest from the origin and the attractor.

**Limbic evaluator** — works on rotated vectors, emotional regulator applied. The "limbic code": the Mental Palace translated as a limbic system. It reads the affective state of the input and decides the fate of each cycle: familiarity (peak concept resonance), contradiction C (ALLY × THREAT co-activation above noise), novelty (distance to threshold, only when there is signal), echo tension (accumulates C + novelty, decays ×0.85 per cycle). It decides standby, deliberate, synthesise — and chooses maturation time T. Emotional regulator: fear = THREAT peak activation, conflict = ALLY × THREAT contradiction, calm = familiarity × (1 − fear), curiosity = 1 − familiarity (only above the noise floor). Fear alone forces synthesis T=10 + store; curiosity sends exploration at T=12 without storing; a recognised episode is never forced. `variable_maturation_T` is the base T rule in `run_flow`; the emotional regulator and negation override on top of it (fear → T=10, curiosity → T=12, negation → T=10). The regulator only calibrates T and store / do-not-store — it does not touch DecaNet, SIDIS or the roots.

**Mental Palace.** The episode memory. A new episode only enters when there is synthesis — the limbic system decides what is worth keeping. It stores the episode signature + the word vectors. It recognises paraphrases: it requires ≥2 matched words and coverage ≥ 0.5. Recognised → it does not synthesise again: it exits as RECOGNISED IN PALACE. It is the filter that spares the cortex: muscle memory resolves in T=4.

**The closed base — the "cerebellum".** Implemented and tested. The fast, automatic core: it encodes, recognises, decides attention and runs the dialectic. New compartments expand around it, by sectors — the germ of everything is already inside. Encoder (tokens → roots, negation by XOR, order by bigrams), `evaluate_concept_full` (positive peak × negated peak: VETO + contradiction flag), `emotional_regulator` (fear, conflict, calm and curiosity calibrate T and storing), `evaluate_episode` (signature + words vs Palace), SIDIS (selective attention: standby × deliberation), DecaNet (the 10 dialectical fields).

## 03 — DecaNet: the 10 dialectical fields

When the limbic system orders deliberation with synthesis, the vector crosses the fields in sequence. Each field is a bit operation on the current state, the attractor and the history. Field 10 is Mário Ferreira dos Santos restored: Invariant/Variant synthesis, anchored on the origin and the attractor.

Measured maturation trace (ally+weapon signature, resonance with ALLY): step 3 (Graduation) 0.848 → after the Oppositions it falls to about 0.47–0.49 → step 10 (Synthesis) recovers to 0.876. Before the field-10 change, synthesis recovered only to 0.544 — below threshold, unusable as an attractor.

How field 10 behaves depends on the anchor it receives: anchor = previous state (mode A), anchor = first fixed synthesis (mode B), or anchor = bundling of the first synthesis with the previous signature (mode C) produce three distinct modes, characterised in section 07.

## 04 — SIDIS, variable maturation and the emotional regulator

Not every input deserves deliberation. SIDIS decides between sleeping and thinking; if there is synthesis, maturation chooses how much to think — as in biology, each system has its own T: the known is muscle memory, the unknown asks for a second cycle. And the emotional regulator calibrates that T the way emotions calibrate a human: fear alone already brakes and orders synthesis, calm accelerates, curiosity orders exploration without storing yet.

**The SIDIS gate.** With no conceptual signal and no tension pressure, the chip enters standby for 2u instead of deliberating pointlessly (the GIGO case: "non-Euclidean quantum fluctuation in the plasma reactor" → standby). `M_base = A · e^(B · tension)`, A = 0.55, B = 0.20; standby ⇔ no signal ∧ M_base < M_CRIT = 1.25. Echo tension decays ×0.85 per cycle — an old contradiction does not punish the future forever. The oscillatory term M_t is diagnostic only: the gate is decided by M_base, purely tension. Energy: 4u per deliberation step, 2u in standby. Chance σ ≈ 0.0156, noise floor 0.5625, convergence τ = 0.78, contradiction triggers > 0.35, novelty counts up to 0.65.

**Variable maturation T** (deterministic rule in the code; synthesis is always field 10, called as the last step, whatever T is):

| Condition | T | Cost |
|---|---|---|
| contradiction ≥ 0.5 | 10 | 40u |
| familiarity ≥ 0.95 | 4 | 16u |
| familiarity ≥ 0.75 | 6 | 24u |
| familiarity ≥ 0.578 | 8 | 32u |
| otherwise | 12 | 48u |

Overrides: fear → T=10, curiosity → T=12, negation → T=10.

**The emotional regulator** (applied in the base). In humans, emotions calibrate the system — and that was what was missing. The old rule only synthesised with ALLY+THREAT contradiction, so a threat alone (the 65°C heat of the thermal test, with no ally) was treated as fast routine, convergence in T=6. The regulator is four numbers computed from peaks the limbic system already has, plus an overlap rule: it only changes T and whether the episode is stored — never the DecaNet fields, SIDIS or the roots.

- fear = THREAT peak activation
- conflict = ALLY × THREAT contradiction
- calm = familiarity × (1 − fear)
- curiosity = 1 − familiarity, only with signal above the noise floor (0.5625)

## 05 — The Langer silhouette

The symbol does not need the whole object: a fraction of the bits is enough for the mind to unpack the concept. In the test, the degraded CAT root keeps being recognised as CATTINESS until close to the threshold — and a random vector never is. The expected curve is 0.5 + 0.5 × fraction. Measurements (CAT root, test added 2026-12-06):

| Bits kept | Resonance | Result |
|---|---|---|
| 50% | 0.778 | CATTINESS |
| 30% | 0.656 | CATTINESS |
| 20% | 0.615 | CATTINESS |
| 10% | 0.556 | UNKNOWN |
| random vector | — | UNKNOWN |

It is this mechanism that lets a sense deliver only the silhouette: field 10 reconstructs the rest while preserving the invariant.

## 06 — The results line

Everything below was measured by running the code, with the base intact. "Emergence" here has a criterion: generalise to what was not trained, above threshold, with the controls silent.

### Emergence — E1 to E5

Verdict: emergence demonstrated on this test. After replacing field 10 with Mário's Invariant/Variant synthesis, the test that previously stopped at "memory" passed in full. E3 was the failure point: the final synthesis did not resemble what was trained.

- E3 · h_final × ALLY: 0.865
- E3 · h_final × training signature: 0.872
- E3 · paraphrases: 0.754 / 0.706
- E5a · known, T=4 (16u) → hold-outs: 0.828 / 0.876
- E5b · 40% noise, T=12 (48u): 0.762 / 0.796 (fixed T=10: 0.693 / 0.737)

### Benchmark outside the vocabulary — B1 to B6

Root-family generalisation. Four new roots, never seen in the main flow — LIGHT, HEAT, MUSIC, DOOR — in 20 items. It passes for root families; it is not open vocabulary, and the infographic does not pretend it is.

- train: 1.000 at T=4
- hold-outs: 0.820–0.857
- 40% noise, variable T: 0.755 / 0.761 vs fixed T: 0.703 / 0.707
- silhouettes: 0.833 / 0.841
- contradictions at T=10: 0.894 / 0.903
- ablation DecaNet × bundling-only: +0.036 on average

### Compartments — the dry test of the keys

Base untouched, one anchor-pair key. Audio and vision as independent spaces, XOR key learned from a single pair (meow + cat seen). The roar — never presented — crossed the compartments and was recognised. And the test exposed the shared-offsets condition.

- C1 · roar, audio only → CATTINESS: 0.702 (Gemini's prediction: ~0.68)
- C1 · purr → 0.729
- C2 · controls without rotation / wrong key ≈ 0.48 → UNKNOWN
- C3 · independent roots: ALLY 0.472, THREAT 0.500, C = 0.00 → standby
- C4 · shared offsets: ALLY 0.869, THREAT 0.721, C = 0.72 → synthesis T=10 + episode stored

### Emotional regulator — from dry test to the base

Applied in the base. Fear, conflict, calm and curiosity, computed from peaks the limbic system already had. The regulator closed the thermal-test gap — a threat alone now brakes the system — without touching the DecaNet fields, SIDIS or the roots. After applying it: emergence E1–E5 and benchmark B1–B6 still pass, and cycle 4 of the main flow became marked [FEAR/CONFLICT].

- E1 · hot 65°C alone: fear 0.81 → T 6 → 10, synthesis + store
- E2 · cat + lukewarm heat: calm 1.00 → T=4, muscle memory
- E3 · ally + hot / ally + weapon: conflict 1.00 → T=10
- E4 · 20% cat silhouette: curiosity 0.38 → T 8 → 12, explore without storing
- E5 · wind 0.537 / random 0.493 → standby, curiosity does not fire on noise
- E6 · routine partner → convergence T=6

### Negation — VETO + contradiction flag

Applied, VETO 4/4 in the benchmark. The rule is simple: a negated concept above threshold vetoes that concept, whatever the positive peak is. And if positive and negated are both real at the same time, the flag marks contradiction and the flow synthesises at T=10, instead of just discarding. Before applying it, the alternatives went to a dry test: Gemini's B1 fixed the case by 0.011 but broke a routine positive ("a partner arrived" → UNKNOWN), and B2 preserved the positives but fixed nothing — the VETO passed on everything, with margin.

- "not cat" → CATTINESS vetoed, negated peak 1.000
- "an ally is not a friend" → ALLY vetoed, contradiction flag true
- "lamp without light" → UNKNOWN, negated 0.866, flag true
- "heater without warm" → UNKNOWN, negated 0.844
- before: "lamp without light" wrongly passed with peak 1.000

### Main flow — 8 cycles

160u total, 3 episodes in the Palace. Cycles 1 to 6 unchanged: noise → standby; cat and partner → convergence; ally with weapon → contradiction [FEAR/CONFLICT], synthesis and learning; the repetition → episode recognised in the Palace; a signalless phrase → GIGO/standby. Batch 2 (2026-12-08) added two cycles exercising paths the demo did not show: cycle 7, fear alone with no prior episode, and cycle 8, negation with a contradiction flag synthesising toward the vetoed concept.

- known T=4 → 16u; partner T=6 → 24u; contradiction T=10 → 40u; noisy unknown T=12 → 48u; standby → 2u
- cycle 7 · "a weapon is coming at me" → fear alone, THREAT 1.000, synthesis T=10, stores EPISODE_2
- cycle 8 · "An ally is not a friend" → negation + contradiction flag, synthesis T=10 toward ALLY (the vetoed concept), stores EPISODE_3
- Palace at the end of the flow: 3 episodes

### Dry tests v2 — silhouette T and fear in a recognised episode

Base untouched. Decision: do not apply.

- Silhouette T v2 (3 seeds per case, "clear" margin defined beforehand as ≥ 0.02, energy cost in the verdict): on root fidelity, T=4 won all 20 cases again, and T=8 did not beat T=6 by 0.02 in any case. The proposed familiarity band 0.70–0.80 → T=8 was not applied — the T=10 advantage seen in B3 was on input fidelity, a different metric, not root fidelity.
- Fear in a recognised episode v2: the current policy, P0 — a recognised episode is not touched — stays correct. The reinforced variant P1b, with weight on the signature and a word limit, broke the partner hold-out: recognition went to zero, because coverage fell to 2/6 < 0.5. Storing the synthesis instead of the raw signature (P2b) changed nothing, and the threat counter (P3) is free, but nothing reads it yet.
- Silhouette v2 · T=4 wins 20/20 cases on root fidelity (3 seeds); T=8 × T=6 with margin ≥ 0.02: 0 cases → band 0.70–0.80 → T=8 not applied
- Recognised fear · P0 (do not update) kept; P1b · partner hold-out → recognition zero, coverage 2/6 < 0.5; P2b · store the synthesis: hold-outs 0.770 / 0.745, no change; P3 · threat counter: cost 0u, but nothing reads it yet

## 07 — Field 10: the final characterisation (v21, final)

The empirical investigation of field 10 closed in v21, with honest refutations in the middle. The central finding: field 10 is a consolidation operator parameterised by the anchor it receives — changing the anchor changes the mode, and each mode has its own signature, measured with variance and invariant to dimension D. Choosing the mode in production is a design decision (a trade-off), not a property of the mechanism. Full account, with Tables 5–7 and Figures 1–3, in the [paper](PAPER.md).

### What v9–v21 added after v8

- **Operator map and functional specialization (v15–v19).** OR, AND, XOR and MAJ00 compared on retention, shared bits and lemma proximity. OR wins retention (in 0.664, memory 0.561) and shared bits (1.000); lemma proximity is operator-independent for OR/AND/MAJ00 (0.697–0.706) except XOR (0.547). The AND-consensus prediction is refuted: AND shared is 0.764, worst of the three non-XOR operators.
- **The field-10 decomposition (v20–v21).** The shared-bit lock is field 10's architecture, not the OR operator's virtue: replacing field 10 by the window bundle alone drops OR shared retention 1.000 → 0.568. Either vote alone suffices to lock it — anchor-only 1.000, origin-only 1.000 — but neither gives 0.568. For MAJ00 the origin vote is the stronger lock (1.000 vs 0.786 anchor-only). Anchor-only trades input tracking for memory (+0.439 retention-memory, −0.203 input proximity).
- **Paired proximity (v20–v21).** Lemma proximity tested as practically equivalent within ±0.02 (OR−AND −0.009 ± 0.003); OR keeps a demonstrated input-proximity advantage over AND (+0.030 ± 0.003). Per-cell, AND wins 9/24 cells on lemma proximity, all at low/negative correlation. The fourth lemma (THREAT) replicates the pattern.
- **Adaptive composition closed as a wash (v20–v21).** ADAPT ≈ MAJ00; ADAPT-SIG (reacting to the current input) beats ADAPT but not isolated OR. Reported as a negative result.
- **Corrections recorded, not erased.** v19's field-0 attribution of the lock was wrong (the lock is field 10); the MAJ00-vs-AND "advantage" was downgraded to evidence at the limit of practical relevance (−0.018 on a ±0.02 margin).

### Table 1 — the three modes and their signatures

D-invariant. Signatures measured on the chain plateau (resonance of the final state h against the first synthesis h1 and against the input signature sig). The spread was also measured: mode A is tight (sd ≈ 0.007); B and C are wider (0.05–0.07), orbit amplitude, not measurement noise.

| Mode | Field-10 anchor | h × h1 | h × sig |
|---|---|---|---|
| A | self-referential consolidation — anchor = h_prev, the previous state | 0.698 | 0.579 |
| B | lemma perseverance — anchor = h1, the first synthesis, fixed: the lemma is sacred and each new experience is absorbed without changing it | 0.881 | 0.746 |
| C | explicit composition — anchor = bundling([h1, sig_prev]): the lemma evolves with each new experience | 0.781 | 0.747 |

In production, `run_flow` passes as attractor the recognised episode signature or the concept vector — never a chained synthesis. Chaining is a dry-test mode, not in the base.

### Tables 2 and 4 — contraction in two dimensions and D-independence

Field 10 is contractive under state perturbation and under input perturbation — but in different ways, and that difference is the signature of the mechanism: the state is forgotten (the past does not matter); the input is partially absorbed (the present matters, attenuated by bundling).

- contraction under state, all modes: 0.963–1.000
- contraction under input (15% noise): A/B 0.929, C 0.90 ± 0.01
- decomposition: C with clean anchor × noisy origin 0.933 ≈ A 0.929
- statistical D-independence: range ≤ 0.04 across 3 seeds × 3 D values
- stream robustness: A/B stable, C varies 0.65–0.80 (tracking, as expected)

The decomposition survives everything that came after: the noisy origin contributes equally to A and to C, and C's extra sensitivity comes entirely from the noisy sig_prev inside its anchor. The stray values 0.905 (v5) and 0.889 (v6) are draws from the same distribution — the number to report is the range 0.90 ± 0.01, not the extremes.

### Table 3 — the 4-point noise curve: A saturates, C does not

Final difference (1 − resonance) between the clean chain and the chain with input noise, by noise rate. It is the strongest empirical result of the series — and it is an asymmetry, not a constant factor.

| Noise rate | A diff | C diff | C / A |
|---|---|---|---|
| 5% | 0.052 | 0.042 | 0.81 |
| 15% | 0.071 | 0.111 | 1.56 |
| 30% | 0.094 | 0.185 | 1.97 |
| 45% | 0.099 | 0.255 | 2.58 |

Mode A — noise ceiling ≈ 0.10. From 30% to 45% noise, A barely moves (0.094 → 0.099). Contraction absorbs noise above a threshold: it does not accumulate. Stable by design — good for robustness.

Mode C — roughly linear growth, no visible ceiling. Above 5%, C grows about 0.07 per 0.15 of rate, with no ceiling up to 45%. The mode accumulates noise because it tracks the input: sensitive by design — good for following new information, bad for robustness.

The C/A ratio goes from 0.81 to 2.58: √2 (1.41) is not a law, not a limit, not a direction — at 5% noise, C is less sensitive than A. Choosing a mode in production is choosing this trade-off, stability × sensitivity, not "which is better".

### The refuted model — which enters the results as a finding (v7–v8)

The majority-vote disagreement-fraction model seemed to close at 15%: assuming the clean votes disagree on 50% of the bits, it predicted 15% × 50% = 7.5% difference — against 7.1% measured in mode A. In v8 the assumption was measured inside field 10 itself, and it fell: the real disagreement fraction between window_bundle and anchor is 0.139 (A) and 0.346 (B), not 0.50. With the real fraction, the model predicts 0.021 — and the measured value stays 0.071. The fit at 15% was a coincidence of the assumed 50%, not of the mechanism.

The error was structural: the model assumed noise acting once, in one vote of 3. But the noisy origin enters as h0 of the whole dialectic — it is bundled with the anchor in field 0, again in 2, again in 5, again in 10, and each field's result feeds the next. After 10 fields and 50 hops, the final difference is an emergent property of the trajectory, not a majority vote. Contraction along the hops attenuates part of the noise and amplifies another, depending on the mode.

> "A simple majority-vote disagreement model predicts A's 15% noise diff at 0.021; the measured diff is 0.071. The model fails because noise enters as h0 and propagates through 10 fields and 50 hops — the final diff is an emergent trajectory property, not a one-step vote. The empirical finding stands: mode A has a noise ceiling near 0.10, mode C grows linearly in the measured range, and the C/A ratio varies from 0.81 to 2.58 across noise rates — no constant factor, not even √2."

- assumed disagreement fraction 0.50 → measured 0.139 (A), 0.346 (B)
- model with the real fraction predicts 0.021, measured 0.071 → model refuted
- second refuted model (v4): spread ∝ 1/√D — the spread stays roughly flat between D = 512–4096
- what stands: A has a noise ceiling, C grows linearly, the ratio varies — measured, not derived

Confounding corrections documented along the series: v3 (independent seeds per D in scaling), v5/v6 (0.905 × 0.889 was draw variation, not correlation — report 0.90 ± 0.01), v7 (the disagreement model only held as a local approximation at 15%; at 30% it already broke), v8 (the measured real fraction refutes the model for good). No earlier empirical result changes with the refutation — what falls is the explanation, not the measurements.

### The paper is written — [PAPER.md](PAPER.md)

There is no next test that would change the result: new points on the curve (22.5%, 60%) would refine the shape of the saturation, but the shape is not the claim. The claim — A saturates, C does not, and the ratio varies — is established with 4 points. The paper follows the 8-section structure below, reorganized by argument (not chronology) in the v21 revision, with an abstract rewritten around the vote-redundancy finding, three matplotlib figures generated from the exact table numbers (`paper/figures/make_figures.py`), and an Implications subsection for HDC builders:

| Section | Content |
|---|---|
| Abstract | Field 10 as an anchor-parameterised operator, with three modes; empirical characterisation with D-invariant signatures; contraction under state and input; noise asymmetry. |
| 1 · Introduction | Consolidation × composition; why the anchor choice is design, not destiny. |
| 2 · Method | The base chip; field 10 with Invariant/Variant synthesis; the three modes A/B/C. |
| 3 · Results | Table 1 (mode signatures, with sd) · Table 2 (state × input contraction, with the origin/anchor decomposition) · Table 3 (4-point noise curve) · Table 4 (multi-seed D-scaling) · Tables 5–7 (operator map, field-10 decomposition, paired proximity). |
| 4 · Refuted models | The disagreement fraction (v8) and the spread ∝ 1/√D (v4), as findings — not as hidden failures. |
| 5 · Discussion | Perseverance × composition as a trade-off choice; what is missing (encoder, production). |
| 6 · Limitations | Closed vocabulary; hand-built text encoder; mode B not yet implemented in production. |
| 7 · Reproducibility | Files, commands, and the figure-generation script. |
| 8 · References | Mário Ferreira dos Santos, Langer, Tsallis, QT45, and the audit trail. |

## 08 — Open diagnostics and next step

- **Resolved — negation with scope (VETO applied).** `evaluate_concept_full` now compares the positive and negated peaks: a negated concept above threshold vetoes the concept, and positive + negated both real together raise the contradiction flag for synthesis. "Lamp without light" and "heater without warm" became UNKNOWN — the diagnostic this page carried as open closed on 2026-12-08. Honest reading that remains: "an ally is not a friend" is not UNKNOWN, it is contradiction — and the flag is what handles that.
- **Next step — roots with shared offsets.** The C3/C4 test showed the condition: for the key to align the whole map, vision, audio and cortex need to be born with the same offset geometry. That redefines how roots are generated — without touching DecaNet, SIDIS or the limbic evaluator, which already worked on the rotated vectors.
- **Sector expansion — new senses, same base.** The thermal sensor already passed the dry test — 25°C to 80°C gradient, with heat becoming THREAT — and is the next to become a compartment, with its own key; touch comes after. The open question is whether the chip learns each key alone from the anchor pair, without a hand-set key.
- **Design decision — mode B in production.** The characterisation has been solid for several versions: lemma perseverance, contractive under state (1.000) and under input (0.929), D-invariant, stable across streams. Promoting repeatedly recognised syntheses to a `LEMMA_CORE[name]` would implement what the dry test already proved. What is missing is the decision, not the evidence — which is why the paper lists it as a limitation while it is not applied.
- **Paper written (v21).** The empirical investigation of field 10 is complete and consolidated in [PAPER.md](PAPER.md): three characterised modes, contraction in two dimensions, quantified noise asymmetry, source decomposition, statistical D-independence, operator map, field-10 decomposition with paired proximity, a fourth-lemma replication, and two honestly refuted models. Next steps are publishing, not measuring: push to GitHub, post on HN, then the old-phone video demo.

Sister applications of the same theory: DecaNet (medical diagnosis, synthetic data) · HSDM (structural-demographic modelling with SIDIS). Numbers on this page: measurements from tests E1–E5, B1–B6, silhouette, compartments, thermal, emotional regulator, negation VETO and dry tests v2 (silhouette T and fear in a recognised episode) and the field-10 anchor characterisation in dry tests v3–v21 (modes A/B/C, contraction under state and input, noise decomposition, 4-point noise curve, the refuted disagreement model, the operator map, the field-10 decomposition and paired proximity), run on `tcoe_chip_en.py` and on dry tests with the base intact.

## License

MIT. See `LICENSE`.
