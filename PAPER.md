# Field 10 as a Parameterized Consolidation Operator

## Anchor choice, composition, and the shared-bit lock in a binary hyperdimensional dialectic

**Hadrian** (strangerwasp) · 2026-12-09 · v21 (final)

> **Status.** Research note, not a peer-reviewed paper. This document consolidates
> the dry-test series `tcoe_fixed_anchor_dry_test.py` (v3–v21), run against the
> TCOE chip (`tcoe_chip_en.py`). The TCOE theory itself is unpublished; the chip
> is a derived conceptual product, not published work. Nothing here changes the
> production flow: `run_flow` does not chain synthesis, and the operators
> characterized below are design decisions, not applied changes. Every number
> in this paper was measured by running the script
> (`python3 tcoe_fixed_anchor_dry_test.py`, ~6 minutes). Each version was
> checked by an external audit (GPT or DeepSeek) that proposed the next
> experiment and corrected overstatements; the author directed the
> investigation and verified every claim against the code. The audits checked
> code and logic, not the numbers independently — the chip file was not
> attached to their audits. Where an audit corrected the author, the correction
> is recorded in the text, with the version that applied it.

> **TL;DR.** I characterized the tenth field of a binary hyperdimensional dialectic empirically. The same mechanism produces three distinct regimes depending on the attractor it receives; its perfect retention of shared bits is architectural, not specific to any operator; the Boolean union preserves more exclusive bits than majority composition but does not keep the lemma closer. Two of my own models were refuted; four overstatements were corrected after audit. Every number reproduces by running the attached script.

## Abstract

This note characterizes field 10 of the DecaNet dialectic — a binary
hyperdimensional consolidation operator — empirically, by varying only the
attractor it receives. The same mechanism produces three distinct regimes:
self-referential consolidation, lemma perseverance, and explicit
composition, with dimension-invariant signatures from D = 512 to 4096.
All three modes are contractive under state and input perturbation, but
they differ in noise response: the self-referential mode saturates near a
0.10 noise ceiling, explicit composition grows linearly. Causal
decomposition of field 10 reveals that its perfect retention of shared
bits is architectural, not specific to any composition operator — either
the anchor vote or the origin vote alone suffices to lock shared bits,
but removing both drops retention from 1.000 to 0.568. Retention,
tracking, and recognition are three distinct properties: the Boolean union
preserves more exclusive bits than majority composition across four
lemmas and two trajectories (48 paired retention CIs, all excluding zero),
but does not keep the lemma closer — lemma proximity is
operator-independent, tested as practically equivalent within a
pre-defined ±0.02 margin. Two models were refuted (a disagreement-fraction
noise model; spread scaling as 1/√D) and four overstatements were corrected
after audit. Every number is reproducible by running the attached script.
## 1. Introduction

### 1.1 Background

The TCOE theory (unpublished, philosophical) proposes a
paraconsistent-evolutionary framework; this paper does not depend on the
theory's philosophical claims, only on the chip's implementation. The
chip's 10-field dialectic is inspired by Mário Ferreira dos Santos's
Deca-dialectics; the operationalization (binary vectors, XOR binding,
majority bundling) is the author's. The TCOE manuscript also makes
cosmological and consciousness claims that no experiment in this paper
tests; they are not part of the evidence. The mathematical thread shared
across the author's work is the SIDIS equation — exponential tension
growth modulated by oscillation — used here as an attention gate between
standby and deliberation. An earlier neural-network formulation, DecaNet,
was an experiment that did not produce the expected emergence and is on
standby; it shares the philosophical inspiration but not the
implementation, and it is not part of this repository. The TCOE
manuscript is kept in the repository's `context/` folder for readers
interested in the broader framework. The code is the primary artifact;
the theory is context, not evidence.

Consolidation and composition are different operations, and a mechanism that
does one well may not do the other. The question this paper answers is
narrow: in a binary hyperdimensional dialectic with ten fields, what does
the tenth field — synthesis — actually do, and what determines its
behaviour?

The system under test is the TCOE chip, a compact, low-energy, binary
hyperdimensional design (1024 dimensions, XOR binding and majority
bundling, SIDIS selective attention, a ten-field DecaNet dialectic, and a
Mental Palace for episodes). Its tenth field is Mário Ferreira dos Santos's
Invariant/Variant synthesis: `bundling([window_bundle, anchor, origin])`,
where `window_bundle` is a weighted bundle of the dialectic's recent
outputs, `anchor` is the attractor passed by the caller, and `origin` is
the episode signature that started the dialectic. The anchor also appears
in fields 0, 2, and 5.

An earlier composition test showed that chaining synthesis over varied
topics converges to a muddy fixed point (h20 vs h10 0.968, plateau
resonance to the lemma 0.698, to the input 0.579, 7 of 19 depths below the
0.578 decision threshold). DeepSeek's explanation was the field-10 gravity
well: the anchor appears in four fields, so each hop pulls toward the
previous hop and the chain is self-referential. This paper tests whether
that behaviour comes from the anchor choice or from a deeper property of
the mechanism — and then follows the consequences through thirteen further
versions of the test, each one checked by an external audit (GPT or
DeepSeek) that proposed the next experiment; the author directed the
investigation, fixed the predictions before running, and verified every
claim against the code before its conclusions were accepted.

The central claim, reached only at v21, is that anchor choice is design,
not destiny: field 10 is one mechanism with (at least) three modes of use,
and its most striking property — the perfect retention of shared bits — is
architectural, not specific to any composition operator.

## 2. Method

### 2.1 The base chip

The chip (`tcoe_chip_en.py`) is a binary hyperdimensional system in 1024
dimensions: XOR binding, majority bundling (ties resolved by a fixed
deterministic `TIE_BREAK_MASK`), SIDIS selective attention, ten DecaNet
fields, and a Mental Palace storing episode signatures. The vocabulary is
closed and hand-built: ten words (cat, feline, meow, ally, friend, partner,
weapon, danger, attack, enemy) on three roots (CATTINESS, ALLY, THREAT).
The decision threshold is 0.578; energy is 4u per dialectic step. The
production flow (`run_flow`) runs eight cycles, totals 160u, and stores
three episodes; it passes the recognised episode signature or the concept
vector as the attractor and never performs chained synthesis. Chained
abstraction is a dry-test mode only.

### 2.2 Field 10

Field 10 is Invariant/Variant synthesis (Mário's original field 10,
restored in place of a window-only synthesis that had failed the emergence
test E3). Its rule: bits where the origin and the attractor agree are
invariant — those two votes win in the three-way bundle whatever the
history says; bits where they disagree are variant — resolved by the
window bundle. Formally, `synthesis = bundling([window_bundle, anchor,
origin])`, with window weights 1–8 privileging the most recent state.

### 2.3 The three modes

The dry test varies only the anchor passed to field 10:

- **A — self-referential consolidation.** Anchor = `h_prev`, the previous
  hop's output.
- **B — lemma perseverance.** Anchor = `h1`, the original lemma, fixed at
  every hop.
- **C — explicit composition.** Anchor = `bundling([h1, sig_prev])`, the
  lemma composed with the previous input.

Mode B's lemma fidelity is partly definitional — a fixed anchor keeps every
hop close to `h1` by construction — so the input-fidelity number is the
real test for B. Production does not chain synthesis; applying B or C to
production requires adding a chained-synthesis path, a design decision,
not a parameter change.

### 2.4 Metrics

- **Resonance** `res(a, b)`: agreement between two binary vectors
  (fraction of equal bits). **Centered correlation** ("corr" throughout):
  `2·resonance − 1`, not Pearson correlation unless stated otherwise.
- **Plateau**: mean over depths 11–20 of a depth-20 chain.
- **Retention** (v13): fraction of exclusive bits that survive in the
  output — input-only bits (`sig = 1, h1 = 0`) and memory-only bits
  (`h1 = 1, sig = 0`). Retention is defined over exclusive bits of binary
  vectors; it does not by itself constitute a measure of semantic
  preservation, and the union preserves the union of binary *features*,
  not their provenance.
- **Shared-positive retention** (v19): fraction of positions where
  `h1 = 1` AND `sig = 1` that survive in the output. This counts positive
  agreement only; `0/0` positions are not counted, so it must not be
  called "consensus" without qualification.
- **Density**: fraction of 1-bits in a vector. **Below-threshold count**:
  depths with `res(h, sig)` below 0.578.

### 2.5 Trajectories, lemmas, and statistics

Two trajectories: same-content paraphrases (9 phrases per family) and
varied topics (9 varied phrases, cyclic, plus aperiodic streams with
seeds 42/43/44). Four lemmas from three semantic families: h1
(ally+weapon synthesis, vs ALLY 0.865), h2 (friend+danger synthesis, vs
ALLY 0.850, corr(h1, h2) +0.801), h3 (cat synthesis, vs CATTINESS 0.983,
corr(h1, h3) +0.041), h4 (weapon synthesis, vs THREAT 1.000, corr(h1, h4)
+0.309, corr(h3, h4) +0.053). Pole overlap is varied by flipping a
fraction *f* of the input's bits, which scales centered correlation by
(1−2*f*): high positive (f = 0), moderate (0.25), near zero (0.50),
negative (0.75).

Statistics: 95% confidence intervals use the Student-t critical value for
the actual degrees of freedom (a hardcoded t = 2.365 for every interval
was a real error in v17, corrected in v18; paired differences at n = 4
use t = 3.182). Paired differences compare operators on the same inputs
and seeds. For proximity, an equivalence margin of ±0.02 was pre-defined
in v20: a confidence interval entirely inside the margin means practically
equivalent; excluding zero means a demonstrated difference; otherwise
inconclusive. Intervals are individual 95% intervals without family-wise
correction; the evidence is the consistent direction across structural
replications, not N independent confirmations. The 96 aggregate contrasts
are structured combinations (3 lemmas × 4 levels × 2 trajectories × 4
seeds), not 96 independent observations, so aggregate precision may be
overstated — v21 checks the verdicts cell by cell.

## 3. Results

### 3.1 The three modes (v3–v8)

The anchor choice changes the chain's behaviour in both directions
predicted by DeepSeek's gravity-well hypothesis, confirming the behaviour
comes from the anchor, not from a deeper property.

**Table 1 — Mode signatures (depth-20 chain, varied topics).**

| Mode | Anchor | h20 vs h10 | Plateau h vs h1 | Plateau h vs sig | Depths below 0.578 |
|------|--------|-----------|-----------------|------------------|--------------------|
| A | h_prev | 0.968 | 0.698 | 0.579 | 7/19 |
| B | h1 fixed | 0.831 | 0.881 | 0.746 | 0/19 |
| C | bundling([h1, sig_prev]) | 0.769 | 0.781 | 0.747 | 0/19 |
![Bar chart of mode signatures: mode B preserves the lemma most (0.881), mode C tracks the input as well as B (0.747), mode A sits at the decision threshold on input fidelity (0.579)](paper/figures/fig1_mode_signatures.png)

*Figure 1. Mode B preserves the lemma most; mode C tracks the input as
well as B; mode A sits at the threshold on input fidelity.*


Mode A converges to one fixed point for paraphrases of the same content
(plateau h vs h1 0.802, h vs sig 0.695, h20 vs h10 0.990) and to a muddier
fixed point for varied topics — it does not compose distinct lemmas. Modes
B and C never fall below threshold; B's input fidelity (0.746) is the real
test and it passes.

**Table 2 — Contraction under state and input perturbation (15%).**

| Mode | State perturbation (final res.) | Input perturbation (final res.) |
|------|--------------------------------|---------------------------------|
| A | 0.963 | 0.929 |
| B | 1.000 | 0.929 |
| C | 1.000 | ~0.90 ± 0.01 |

All three modes are contractive: a 15% perturbation of the initial state
converges back to resonance 0.963–1.000. Mode C's extra sensitivity comes
entirely from the noisy `sig_prev` inside its anchor (clean vs
origin-only-noised 0.933; clean vs both-noised 0.889; origin-only vs
both-noised 0.950). Contraction evidence is local, not a global Lipschitz
proof.

**Table 3 — Noise curve (final diff = 1 − resonance clean vs noised).**

| Noise | A | C | C/A |
|-------|-----|-----|-----|
| 5% | 0.052 | 0.042 | 0.81 |
| 15% | 0.071 | 0.111 | 1.56 |
| 30% | 0.094 | 0.185 | 1.97 |
| 45% | 0.099 | 0.255 | 2.58 |
![Line chart of the noise response: mode A saturates near a 0.10 ceiling while mode C grows roughly linearly with noise](paper/figures/fig2_noise_curve.png)

*Figure 2. Mode A saturates near a 0.10 ceiling; mode C grows roughly
linearly with noise.*


Mode A has a noise ceiling near 0.10; mode C grows roughly linearly in the
measured range. The √2 ratio at 15% noise is only local. No functional
form (exponential vs floor) is claimed.

**Table 4 — D-scaling (D = 512 / 1024 / 2048 / 4096).**

| Quantity | 512 | 1024 | 2048 | 4096 |
|----------|-----|------|------|------|
| Chain plateau h vs h1 | 0.805 | 0.802 | 0.789 | 0.789 |
| Lemma fidelity h1 vs ALLY | 0.883 | 0.865 | 0.866 | 0.868 |
| Max spurious resonance (measured / predicted) | 0.570 / 0.571 | 0.550 / 0.550 | 0.534 / 0.535 | 0.524 / 0.525 |

The plateau is structural, set by the field-10 anchor, not a √D law.
√D governs the noise floor and bundling capacity (maximum spurious
resonance matches prediction almost exactly; per-episode bundling capacity
by the minimum-member threshold grows roughly K = 5, 10, 20, 50 across D),
not the chain plateau. Depth is not the limit; per-episode capacity and
noise margin are.

### 3.2 The majority anchor (v9–v14)

Mode C's anchor, `bundling([h1, sig_prev])`, is a two-vote bundle: every
bit where h1 and `sig_prev` disagree ties and is resolved by
`TIE_BREAK_MASK`. On cyclic phrases the two vectors disagree on 36.8% of
bits, so about 37% of the anchor is the mask. Current C numbers therefore
depend on the mask; modes A and B are unaffected (single-vector anchors),
and field 10's three-way vote cannot tie.

The third-vote sensitivity curve (8 independent seeds per level, v11)
shows the plateau is driven by the third vote's correlation with h1, not
its identity: uncorrelated third votes all give plateau h vs h1 ~0.78
(FALLBACK 0.784, random vector 0.784, h1 with 50% bits flipped 0.777,
two-vote mask control 0.781); h1 with 25% bits flipped (centered
correlation ~0.5, resonance 0.724) gives 0.829; the complement of h1
(correlation −1) gives 0.692; duplicated h1 (correlation 1) gives 0.881.
Seed-to-seed spread is tiny (SD 0.003–0.004). One cyclic trajectory only
— no universal curve or fitted law is claimed.

The same mask decides bits in three places, and the full mask swap moves
the final pipeline output by ~5–7% (cross-variant resonance 0.925–0.937):
field 2 (Graduation, four votes, anchor counted twice — tie fraction mean
0.284 across 12 phrases) is where the mask decides the most bits; field
10's weighted window can also tie (weight sum 36, even) but only on
0.6–0.7% of bits (field 2 alone 0.952, field 10 alone 0.998, both 0.951);
and the encoder, where word weights (3 for known, 1 for unknown words)
can tie inside `extract_phrase_vectors` — phrase signatures differ across
masks by up to ~20%, and 3 of 12 signature-based recognition decisions
flip between ALLY and THREAT. Production concept decisions are
mask-independent (classification uses word vectors, not signatures) and
episode recognition does not flip across masks. Replacing the mask
everywhere is a design decision; v9's explicit third vote fixes only mode
C.

#### The factorial, the static control, and the three-stage test (v12–v14)

A full factorial over corr(v3, h1) × corr(v3, sig) is geometrically
impossible (opposite targets like (+0.5, −0.5) only reach about ±0.14, an
error of 0.744). The feasible band was tested on two trajectories. The
plateau follows both correlations, each on its own axis: at matched total
correlation the h1-leaning cell wins on h vs h1 and the sig-leaning cell
wins on h vs sig, on both trajectories. Along the diagonal h vs h1 rises
while h vs sig stays flat. The diagonal balances the *imposed*
correlations on the third vote, not necessarily the final proximities:
on varied topics (0,0) is more numerically balanced than (0.5,0.5)
(gaps 0.044 vs 0.078).

The static one-hop control (fixed h1, one fixed sig_prev, no external
chain) shows the third vote's orientation changes output proximity to each
pole even without a chain. The diagonal cells (0.25,0.25) and (0.5,0.5)
are *identical* in one hop when sig_prev = sig1 (resonance 1.0000 between
outputs) — the grid-search optimum sets v3 = 0 on every disagreement bit,
so the anchor drops all unique bits and only direction matters. The
diagonal level is invisible in one hop; in the chain the cells differ
because sig_prev varies per hop.

Retention metrics separate what resonance cannot. The (0,0) condition
preserves more unique information from both poles (retention in 0.43–0.49,
memory 0.43–0.48) than the diagonal does (input 0.18–0.26); as
corr(v3, h1) rises, input-only retention falls while memory-only holds or
rises; sig-leaning reverses it. The operator trades unique bits between
poles and does not keep both. Resonance balance on the diagonal is not
information preservation. Scoped conclusion, in GPT's formulation: in the
tested regime, three-vote majority composition behaves predominantly as a
pole-shifting mechanism, not as a demonstrated mechanism of integration of
new information.

The three-stage test (input → anchor → output) locates the loss: it is
already in the anchor. On sig1 the (0,0) anchor retains 0.518/0.511
(input/memory) and the output 0.532/0.485; the diagonal anchor retains
0.000/0.000 and the output 0.016/0.000. Majority composition alone is
sufficient to produce the loss — but the ten fields are not irrelevant:
on sig2 they *restore* input-only bits (diagonal 0.000 → 0.214) and
*remove* memory-only bits (h1-leaning 0.523 → 0.352). Sufficiency is
demonstrated; exclusivity is not claimed. Final scientific conclusion,
in GPT's updated formulation: "In the regimes examined, three-vector
majority composition did not demonstrate balanced integration of the
exclusive information of the two poles. The static control showed that the
third vote's orientation changes the output's proximity to each pole, even
without an external chain. The three-stage analysis demonstrated that the
loss of exclusive bits already occurs in the formation of the anchor,
before the application of the ten subsequent dialectical fields. These
fields, however, can modify the retention observed in the final output,
attenuating or amplifying the losses according to the configuration."

### 3.3 The operator map (v15–v18)

Can an operator preserve the distinctive bits of both poles without
simply concatenating or duplicating them? A Boolean fact first: for any
third vote that is a function f(h1, sig), majority(h1, sig, f) can only be
AND, OR, h1, or sig — so "difference as third vote" *is* the union
(MAJ-DIFF = OR, checked numerically, resonance 1.000). XOR needs a
non-majority operator.

Static control (sig1): OR preserves every distinctive bit in the anchor
(retention 1.000/1.000, density 0.558) and in the output (1.000/0.941);
MAJ00 0.522/0.465; XOR 1.000/0.882 but drops shared 1-bits, losing the
lemma (h vs h1 0.687); AND 0.016/0.000 — pure consensus. In the chain,
OR beats MAJ00 on retention (+0.22/+0.23 paraphrase, +0.14/+0.12 varied)
with stable density and no saturation at depth 50. The predicted
saturation did not happen because the poles overlap (corr 0.744), so the
union is only 0.558 dense. OR is deterministic while MAJ00 is stochastic
(8 random third votes); the resonance advantage is small (paraphrase
0.861/0.852 vs 0.853/0.851 — the h vs sig gap is 0.001) and is not claimed
as statistical superiority; the expressive advantage is retention. The
code imposes no explicit density bound — stable output density is an
observed result, not a demonstrated containment mechanism.

The overlap factorial (v16) varies pole correlation by bit-flipping:
OR's retention advantage survives across all four flip conditions (chain
input +0.22/+0.15/+0.18/+0.23, memory +0.23/+0.14/+0.14/+0.17) and the
density cost stays bounded (chain density 0.65 max at negative
correlation, no saturation at the sampled depths). Lemma fidelity degrades
with falling correlation for *both* operators alike (0.861 → 0.564 OR,
0.853 → 0.578 MAJ00): when the input is anticorrelated with the lemma, no
composition rule keeps the lemma close — that is a property of the input,
not of the operator. The domain where OR stops being good was not found.
Two corrections from GPT's v16 audit: the achieved correlations belong to
the static procedure — the chain's per-hop achieved correlation was not
instrumented in v16 (v17 instruments it); and the 0.578 threshold applies
to res(h, sig), not res(h, h1), so "the lemma is lost" overreaches the
data — the precise form is that lemma proximity decreases while input
proximity stays above the operational threshold.

Cross-replication (v17) instruments the achieved per-hop correlation
(confirmed lower than the static values, because paraphrase signatures'
base correlation to h1 is ~0.525, not 0.744; the flip law holds per hop:
achieved corr ≈ (1−2f) × base corr) and adds a second lemma (h2) and a
second trajectory. Paired OR−MAJ00 differences (n = 4, same inputs):
retention in +0.139 to +0.222, memory +0.119 to +0.231 across all 16
cells — every one of the 32 paired retention CIs excludes zero. On
resonance OR is essentially tied (h vs h1 −0.017 to +0.007, h vs sig
+0.001 to +0.020). The depth-50 saturation probe at the negative flip
level, with a pre-defined criterion (plateau density ≥ 0.85 or resonance
to a random probe ≥ 0.578), finds no saturation for either operator
(OR paraphrase density 0.655, h vs random 0.522). The three properties are
now separated experimentally: OR preserves more, tracks the input
slightly better, and does *not* keep the lemma closer. Limits: 4 seeds
per cell; both lemmas in the ALLY family.

The v17 audit found a real statistical error (the t = 2.365 hardcode,
corrected in v18), and v18 adds a third lemma from another root family
(h3, CATTINESS): its paired retention differences (+0.104 to +0.201 in,
+0.085 to +0.156 memory) are slightly smaller than h1/h2 but clearly
positive — all 16 exclude zero, for 48 paired retention CIs in total,
all excluding zero. The flip law shows good mean agreement per step
(mean |ε| 0.013–0.025, mean ε −0.009 to +0.005, no systematic bias), but
max |ε| reaches 0.084, so no fixed per-step margin is claimed.

### 3.4 Functional specialization (v19)

Instead of electing one winning operator, v19 tests whether different
operators serve different functions, on three objectives: retention of
exclusive features, retention of shared positive bits, and proximity to
the lemma.

**Table 5 — Performance matrix (mean ± 95% CI over 24 cell means).**

| Operator | Ret. in | Ret. mem. | Shared | h vs h1 | h vs sig | Density |
|----------|---------|-----------|--------|---------|----------|---------|
| OR | 0.664 ± 0.032 | 0.561 ± 0.031 | 1.000 ± 0.000 | 0.697 ± 0.045 | 0.758 ± 0.022 | 0.592 ± 0.018 |
| AND | 0.314 ± 0.030 | 0.279 ± 0.026 | 0.764 ± 0.037 | 0.706 ± 0.040 | 0.728 ± 0.027 | 0.350 ± 0.020 |
| XOR | 0.661 ± 0.032 | 0.281 ± 0.029 | 0.684 ± 0.040 | 0.547 ± 0.029 | 0.724 ± 0.004 | 0.436 ± 0.039 |
| MAJ00 | 0.495 ± 0.027 | 0.421 ± 0.025 | 0.886 ± 0.018 | 0.702 ± 0.043 | 0.747 ± 0.024 | 0.472 ± 0.003 |

Cell wins: retention-in OR 21/24 (XOR 3); retention-memory OR 24/24;
shared OR 24/24; h vs h1 AND 15/24 (OR 6, MAJ00 3); h vs sig OR 13/24
(XOR 10). The functional division is *partial*, not one-operator-per-
function. OR wins retention *and* shared retention — the AND-consensus
prediction is refuted (AND shared 0.764, worst of the three non-XOR
operators). Proximity does not separate OR/AND/MAJ00 (means 0.697–0.706,
CIs overlapping); AND's 15/24 cell wins are by a hair. XOR is clearly
worst on lemma proximity (0.547) and shared retention (0.684), but ties
OR on input retention (0.661) and wins h vs sig in 10/24 cells — it
separates preserving input-exclusive features from preserving agreement
with the lemma, and stays in the matrix as a differentiation operator,
not a synthesis candidate.

Sequential composition (SEQ-ALT: OR/MAJ00 alternating per hop; SEQ-HALF:
OR for depths 2–11, MAJ00 for 12–20) *interpolates* between OR and MAJ00
on every objective (paired vs OR: retention-in −0.086/−0.162; vs MAJ00:
+0.093/+0.017; h vs h1 +0.002 both — negligible). Neither sequence
dominates any isolated operator.

### 3.5 The field-10 decomposition (v20–v21)

OR's shared retention of 1.000 was first explained as structural — the
union is a superset of h1, and a field majority locks shared bits. The
v19 text attributed the lock to field 0; that was wrong. Field 0 is
`bundling([h_current, anchor, AFFIRMATION_MASK])` and does not receive
the origin. The lock is field 10's synthesis vote, `bundling(
[window_bundle, anchor, origin])`. v20 replaces field 10 by the window
bundle alone (no anchor vote, no origin vote). OR's shared retention falls
1.000 → 0.568 (paired −0.432 ± 0.010); without the lock the four operators
converge (shared 0.502–0.568) and input proximity collapses to ~0.513–
0.518 for all operators (vs 0.724–0.758 with the lock). The lock belongs
to field 10's architecture, not to the union alone. Two exact-zero paired
differences confirm the mechanism bit by bit: OR retention-memory +0.000
± 0.000 (on memory-only bits field 10's majority (window, anchor = 1,
origin = 0) = window) and AND retention-in +0.000 ± 0.000 (majority
(window, 0, origin = 1) = window). XOR's lemma proximity is essentially
unchanged (−0.001 ± 0.012): the lock never kept it close to the lemma.

v21 separates the two votes the v20 control removed together.

**Table 6 — Field-10 decomposition (OR / MAJ00, means over 96 runs).**

| Variant | OR shared | MAJ00 shared | OR ret. mem. | OR ret. in | OR h vs h1 | OR h vs sig |
|---------|-----------|--------------|--------------|------------|------------|-------------|
| Standard (window + anchor + origin) | 1.000 | 0.886 | 0.561 | 0.664 | 0.697 | 0.758 |
| Anchor only (window + anchor + anchor) | 1.000 | 0.786 | 1.000 | 0.484 | 0.775 | 0.555 |
| Origin only (window + origin + origin) | 1.000 | 1.000 | 0.000 | 1.000 | 0.554 | 1.000 |
| Neither (window alone) | 0.568 | 0.550 | 0.561 | 0.401 | 0.574 | 0.518 |
![Bar chart of the field-10 decomposition: either the anchor vote or the origin vote alone locks shared bits at 1.000, but with neither vote the lock falls to 0.568 for OR and 0.550 for MAJ00](paper/figures/fig3_field10_decomposition.png)

*Figure 3. Either vote alone locks shared bits (1.000); with neither
vote the lock falls to ~0.55 for both operators.*


The two votes are *redundant* for OR's lock: anchor-only and origin-only
each give shared 1.000 (paired vs standard +0.000 ± 0.000); neither gives
0.568, so at least one vote is needed, but either alone suffices. For
MAJ00 the origin vote is the stronger lock (origin-only 1.000 vs
anchor-only 0.786, standard 0.886 in between, because window+anchor can
outvote the origin). Anchor-only vs standard (OR) trades input tracking
for memory and lemma fidelity: retention-memory 1.000 vs 0.561 (+0.439),
h vs h1 0.775 vs 0.697 (+0.078), but retention-in −0.180 and h vs sig
−0.203. The window buys input tracking at the cost of memory retention
and lemma proximity. Origin-only is degenerate (output = sig: retention-in
1.000, retention-memory 0.000, h vs sig 1.000, h vs h1 0.554, identical
for both operators).

#### Paired proximity (v20–v21)

Overlapping matrix CIs do not demonstrate equivalence, so v20 replaces
that claim with paired differences within cell and seed (n = 96), against
the pre-defined ±0.02 margin.

**Table 7 — Paired proximity differences (mean ± 95% CI).**

| Contrast | h vs h1 | Verdict | h vs sig | Verdict |
|----------|---------|---------|----------|---------|
| OR − AND | −0.009 ± 0.003 | practically equivalent | +0.030 ± 0.003 | demonstrated advantage, OR |
| OR − MAJ00 | −0.005 ± 0.002 | practically equivalent | +0.012 ± 0.001 | practically equivalent |
| AND − MAJ00 | +0.004 ± 0.002 | practically equivalent | −0.018 ± 0.002 | evidence of a difference, magnitude at the limit of practical relevance |

Lemma-proximity equivalence is now *tested*, not inferred — within the
aggregate procedure. The AND−MAJ00 wording matters: v20 first wrote
"demonstrated advantage, borderline" for MAJ00; the v21 correction
downgrades it, because −0.018 sits on the margin edge the author himself
defined. This is operational proximity equivalence, not semantic
equivalence, and the 96 contrasts are structured combinations, not
independent observations.

Per-cell contrasts (v21, 24 cells, n = 4 each) refine the aggregate:
h vs h1 OR−AND is equivalent in 14/24 cells, AND wins in 9/24 — all at
the near-zero and negative flip levels, so the aggregate equivalence hides
AND's regime-specific edge on lemma proximity at low/negative
correlation. OR−MAJ00 is equivalent in 20/24; AND−MAJ00 in 20/24 (3 AND
wins, all at the negative level). h vs sig OR−AND: OR wins in 21/24 cells
— robust. OR−MAJ00: equivalent in 18/24 (6 OR wins at low/negative
levels). AND−MAJ00: MAJ00 wins in 16/24, equivalent in 8 — the borderline
−0.018 direction is consistent cell by cell even if its magnitude sits at
the margin.

#### The fourth lemma (v21)

h4 (THREAT family, synthesis of "a weapon is coming at me") replicates
the v19/v20 pattern on an independent family: matrix OR 0.636/0.437/
1.000/0.672/0.780/0.580 (retention-in / retention-memory / shared /
h vs lemma / h vs sig / density); AND 0.375/0.238/0.735/0.685/0.752/
0.354; XOR 0.628/0.195/0.646/0.517/0.722/0.415; MAJ00 0.508/0.336/0.872/
0.678/0.769/0.468. Paired proximity on h4 (n = 32): h vs lemma all three
contrasts practically equivalent (−0.013/−0.007/+0.006); h vs sig OR−AND
+0.028 demonstrated, OR−MAJ00 +0.011 equivalent, AND−MAJ00 −0.017
demonstrated by the code's rule, same borderline-magnitude caution as
v20. Four lemmas, three semantic families (ALLY, CAT, THREAT), two
trajectories.

### 3.6 Adaptive composition (v20–v21)

An explicit state-based rule, defined before execution — shared retention
of the current state < 0.90 → OR; else res(h, h1) < 0.70 → AND; else
MAJ00 — varied genuinely (OR 200, AND 145, MAJ00 263 over 608 hops) but
behaved essentially like its default branch: paired vs MAJ00 +0.008/
+0.009/+0.006/+0.001/−0.001/−0.019 (retention-in / retention-memory /
shared / h vs h1 / h vs sig / density); vs OR, retention −0.171/−0.142/
−0.102. ADAPT does not dominate; the rule as implemented is a wash.

ADAPT-SIG applies the same rule to the *current* input instead of the
previous one (the v20 rule decided on `sig_anchor`; the current `sig`
was generated in the same cycle but not passed to the rule). It uses OR
500 times, MAJ00 108, AND 0 over 608 hops — the rule almost always picks
OR and never AND — and it does beat ADAPT (paired retention-in +0.152,
memory +0.123, shared +0.098). Reacting to the current input helps
versus reacting to the previous one. But ADAPT-SIG does not beat isolated
OR: against the derived OR reference on the same grid (≈ 0.647/0.588/
1.000/0.711/0.748/0.589), ADAPT-SIG is OR minus ~0.02 retention, same
proximity, lower density (−0.033) — a trade-off, not a domination. The
adaptive-composition line is closed as a viable path by this negative
result, reported as a result.

## 4. Refuted models

Two models were refuted as findings, not hidden as failures:

1. **The disagreement-fraction noise model (v8).** The linear model
   predicted mode C's noise sensitivity from the fraction of bits where
   the window bundle and the anchor disagree inside field 10. The real
   fractions are A 0.139 and B 0.346, not the assumed 0.50; with real
   fractions the model predicts A at 15% noise a final diff of 0.021
   versus the measured 0.071. The 15% fit was a coincidence of the assumed
   50%. Noise enters as h0 and propagates through 10 fields and 50 hops;
   the final diff is an emergent trajectory property, not a one-step vote.

2. **Spread scaling as 1/√D (v4).** DeepSeek predicted the mode spread
   would scale as 1/√D. The spread is flat across D = 512–4096 (A sd ~0.007,
   B/C sd ~0.05–0.07 at every D): the spread is the orbit's amplitude — a
   structural property set by the correlation between phrases — not
   statistical noise. Each mode has a D-invariant spread constant.

Four further claims were corrected after audit, and the corrections are
part of the record:

- **"Field 0 locks the shared bits" (v19 → v20).** Field 0 does not
  receive the origin; the lock is field 10's.
- **"OR's lock belongs to the operator" (v19 → v20).** The lock belongs to
  field 10's architecture; removing field 10's two votes drops OR's shared
  retention from 1.000 to 0.568.
- **"MAJ00 has a demonstrated practical advantage over AND" (v20 →
  v21).** The difference (−0.018) sits on the margin edge; the rigorous
  form is evidence of a difference at the limit of practical relevance.
- **"The diagonal integrates" (v12 → v13/v14).** Equal imposed
  correlations do not correspond to balanced preservation of information;
  the (0,0) condition preserves more exclusive bits from both poles than
  the diagonal does.

Three more overstatements were scoped, not refuted: "the lemma is lost /
recognition problem" at negative correlation (the threshold applies to
input proximity, not lemma proximity); "each step obeys the flip law
within a fixed 0.031 margin" (max |ε| reaches 0.084); "the 10 fields do
not create the loss" (they can modify it in both directions — on sig2
they restore input-only bits and remove memory-only bits).

## 5. Discussion

Field 10 is one mechanism with (at least) three modes of use, and the
mode is a design choice, not a property of the mechanism. Self-referential
consolidation (A) is stable and contractive but drifts from the input;
lemma perseverance (B) keeps the lemma and the input but is definitional
in its lemma fidelity; explicit composition (C) tracks the input as well
as B but carries the mask's third vote and the previous input's noise.
Perseverance and composition are a trade-off choice, and the paper's
frame is deliberately weaker than "OR wins" and stronger than "field 10
works": it is an honest characterization of an operator, with the
corrections the audit forced.

The functional-division hypothesis (GPT, v18) — OR for preservation, AND
for intersection/consensus, and an open proximity operator — did not
appear as a clean division. OR dominates two preservation metrics, lemma
proximity has no demonstrated winner, XOR has competitive input-proximity
results, and sequential composition interpolates without demonstrated
superiority. GPT's revised hypothesis stands as the open question: perhaps
the architecture needs a preserving operator plus a *separate mechanism*
deciding when to select, discard, or reorganize features. The first
candidate for that mechanism — an adaptive rule reacting to state, then
to the current input — varied genuinely but did not dominate fixed rules.
Dynamic selection remains open; simply alternating criteria over state
was not enough.

Three distinctions the series now separates experimentally: preserving
information, tracking information, and recognizing information are three
different properties. OR preserves more, tracks the input slightly better,
and does not keep the lemma closer. Consensus, preservation, and
integration are distinct; majority composition must not be treated
automatically as synonymous with synthesis, since it can produce consensus
by suppression of differences.

What is missing: a real semantic encoder (the hand-built encoder is the
bottleneck — distinct lemmas need content the vocabulary cannot express);
production implementation of mode B or of OR as the field-10 anchor (both
are design decisions, not applied changes); and a shared-offset geometry
for cross-modal roots (compartment and thermal tests show one XOR key
works across senses only if all spaces share the same offsets — the
current base roots are independent).

### 5.1 Implications

For anyone building a consolidation operator in binary hyperdimensional
computing, the practical consequences are direct. If you use majority
composition, you will lose exclusive information from one of the poles —
not because your implementation is bad, but because majority composition
loses it structurally: the loss is already in the anchor, before the ten
fields run. If you want to preserve both poles' distinctive bits, use the
union; if you want to preserve the lemma, use a fixed anchor; if you want
to track the input, use explicit composition with a bias toward the current
input. The choice is design, not destiny — and it should be made
deliberately, because the same mechanism produces all three regimes.

The same decomposition is a warning for anyone auditing HDC work: at
least one property that looks like an operator's virtue — the shared-bit
lock — turned out to be architectural. Any claim that a specific operator
"wins" should decompose the mechanism before making that claim.

## 6. Limitations

- **Closed vocabulary.** Ten words on three roots, plus four benchmark
  roots. Random roots scale cleanly to 5000 concepts (vocabulary geometry
  is not the bottleneck), but real words share structure and would
  interfere more; the encoder, not the geometry, is the limit.
- **Hand-built text encoder.** Word vectors are hand-assigned; unknown
  words receive name-derived vectors. The mask decides encoder bits where
  word weights tie.
- **Mode B and OR are not implemented in production.** Production
  `run_flow` does not chain synthesis; the eight-cycle, 160u, three-episode
  flow is untouched by every finding here.
- **Small samples.** Paired cells use 4 seeds (df = 3); the matrix uses 24
  cell means; the depth-50 probe uses 2 seeds per operator/trajectory —
  an exploratory depth test, not a robust variability estimate. No
  family-wise multiplicity correction; the 96 aggregate contrasts are
  structured combinations, not independent observations.
- **Retention is not semantics.** Retention measures survival of exclusive
  bits of binary vectors; it does not by itself demonstrate preservation
  of meaning or provenance, and proximity equivalence is operational, not
  semantic equivalence.
- **No independent reproduction.** The audits checked code and logic
  against the declared results; the numbers were not independently
  reproduced, because the chip file was not attached to the auditors'
  execution. The script is the reproduction: it runs in ~6 minutes and
  prints every number in this paper.
- **Scope.** This paper characterizes field 10 of a chained-abstraction
  dry test. It does not establish that the architecture as a whole is
  incapable of integrating information; the claims are delimited to the
  tested regime.

## 7. Reproducibility

Files (in this repository):

- `tcoe_chip_en.py` — the base chip (1024D binary HDC, 10-field DecaNet,
  SIDIS, Mental Palace, emotional regulator, negation VETO).
- `tcoe_fixed_anchor_dry_test.py` — v3–v21, the complete series: modes
  A/B/C, D-scaling, noise curves, tie-break, factorial, retention,
  operator map, field-10 decomposition, adaptive composition, fourth
  lemma. The docstring is the version-by-version changelog; this paper
  is its prose form.
- `tcoe_chained_abstraction_dry_test.py`, `tcoe_composition_dry_test.py`
  — the composition tests that motivated the series.
- `tcoe_emergence_test.py`, `tcoe_benchmark_outside_vocab.py` — the
  emergence test (E1–E5) and the outside-vocabulary benchmark (B1–B6
  plus Negation VETO 4/4), which the production flow still passes.

Run: `python3 tcoe_fixed_anchor_dry_test.py` (full run ~6 minutes,
exit 0). The script prints the measured numbers for every version; the
docstring records the predictions fixed before each run, the measured
results, and the corrections applied after each audit. The three figures
are generated from the table numbers by `paper/figures/make_figures.py`
(matplotlib).

## 8. References

- Ferreira dos Santos, M. *Sabedoria das Leis Eternas* / decadialética
  (the ten-step dialectic adapted here as DecaNet; field 10 restored to
  the original Invariant/Variant synthesis). The attached volume consulted
  was *Sociologia Fundamental e Ética Fundamental* (1957/1959), consulted
  for the framing of decadialética, not as an empirical source.
- Langer, S. The symbol as a matrix of intellections — the compact-symbol
  framing behind the chip's one-shot, silhouette-based recognition.
- Tsallis, C. Non-extensive statistics — used here as a tracker of
  emergence as complexity grows, not as a fitted model.
- Gianni et al., *Science* (2026), QT45 ribozyme — a small motif with
  complex emergent activity and slow maturation; cited as the motivating
  analogy for maturation control.
- The audit trail: GPT audits of v9–v20 and DeepSeek's v21 closing
  verdict are recorded in the script's docstring; the verdict quoted in
  the Abstract's framing — that v21 closes the empirical investigation
  of field 10 — is DeepSeek's, verified against the code and the measured
  numbers by the author.
