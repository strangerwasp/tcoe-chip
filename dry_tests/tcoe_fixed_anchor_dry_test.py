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

v21 changes vs v20 (GPT audit of v20, 2026-12-09, proposed
  by GPT): FIELD-10 DECOMPOSITION + ADAPT-SIG + PER-CELL
  CONTRASTS + FOURTH LEMMA.
  CORRECTION applied first: MAJ00 vs AND on h vs sig
  (-0.018 ± 0.002) is evidence of a difference whose
  magnitude sits at the limit of practical relevance, NOT
  an established practical superiority — v20's wording
  ("demonstrated advantage, borderline") overstated it.
  TEST 1 (GPT's priority): causal decomposition of field
  10. The v20 control removed the anchor AND origin votes
  together; v21 separates them. Two new variants
  (run_dialectic_f10_variant): "anchor" — field 10 =
  bundling([window, anchor, anchor]) = the anchor exactly;
  "origin" — field 10 = bundling([window, origin, origin])
  = the origin exactly; "neither" is the v20 window-alone
  control. NOTE: the anchor/origin variants are degenerate
  endpoints isolating one vote as the sole determinant of
  the output. On bits where anchor and origin AGREE, all
  variants (and the standard) give the same value; they
  differ only on disagreement bits, where the standard
  follows the window, "anchor" follows the anchor, and
  "origin" follows the origin. The measured differences
  between variants ARE the window's contribution on
  disagreement bits. Scope: OR + MAJ00 (the lock question
  concerns OR; MAJ00 is the reference), same 3-lemma grid
  as v19/v20, paired vs standard and vs neither.
  TEST 2 (adaptive with current input): ADAPT-SIG — same
  rule and thresholds as ADAPT, but the shared-retention
  check uses the CURRENT input sig instead of sig_anchor.
  The v20 rule decided on the previous input; the current
  sig is generated in the same cycle but was not passed to
  the rule (op_fn now receives sig as a fifth argument).
  ADAPT is re-run on the same grid for the paired
  comparison (v20 did not store its per-seed rows).
  TEST 3 (per-cell contrasts): the 96 aggregate contrasts
  are NOT 96 independent observations (3 lemmas x 4 levels
  x 2 trajectories x 4 seeds share structure), so the
  aggregate CI may overstate precision. Report the paired
  proximity contrasts per cell (24 cells, n=4 seeds each)
  with the same ±0.02 margin: how many cells are
  practically equivalent, show a demonstrated advantage,
  or are inconclusive. The equivalence verdict must survive
  cell by cell, not only in the aggregate.
  TEST 4 (generalization): fourth lemma h4 from the THREAT
  family — synthesis of "a weapon is coming at me" with
  the THREAT anchor, with its own paraphrase trajectory
  (THREAT_PHRASES). Same matrix (4 levels x 2 traj x 4 ops
  x 4 seeds) and paired proximity contrasts (n=32). Does
  the v19 pattern (OR wins retention/shared, proximity
  equivalent) hold on a fourth, independent family?
  Measured (TEST 1): F10-anchor OR shared 1.000 ± 0.000
  (paired vs standard +0.000 ± 0.000) and F10-origin OR
  shared 1.000 (paired +0.000) — the two votes are
  REDUNDANT for OR's lock: either alone suffices; the
  neither variant (0.568) shows at least one vote is
  needed. For MAJ00: anchor-only shared 0.786 (paired
  -0.100), origin-only 1.000 (paired +0.114) — the origin
  vote is the stronger lock; the standard (0.886) sits
  below origin-only because window+anchor can outvote the
  origin. Anchor-only vs standard (OR): ret mem 1.000 vs
  0.561 (+0.439), h vs h1 0.775 vs 0.697 (+0.078), but ret
  in -0.180 and h vs sig -0.203 — the window buys input
  tracking at the cost of memory retention and lemma
  proximity. Origin-only is degenerate (output = sig:
  ret in 1.000, ret mem 0.000, h vs sig 1.000, h vs h1
  0.554, identical for both ops).
  Measured (TEST 2): ADAPT-SIG usage OR 500, AND 0, MAJ00
  108 over 608 hops — the rule almost always picks OR and
  never AND. Mean 0.627/0.568/0.996/0.710/0.748/0.556.
  Paired vs ADAPT: ri +0.152, rm +0.123, rs +0.098, h1
  -0.004, sig +0.013, dens +0.105 — reacting to the
  current input DOES help vs reacting to the previous one.
  But vs isolated OR (derived from the same run's paired
  numbers: OR ≈ 0.647/0.588/1.000/0.711/0.748/0.589):
  ADAPT-SIG is OR minus ~0.02 retention, same proximity,
  lower density (-0.033) — a trade-off, not a domination.
  Measured (TEST 3): per-cell h vs h1 — OR-AND 14/24
  equivalent, 9/24 AND wins, all at lvl2/lvl3 (near-zero
  and negative correlation): the aggregate equivalence
  hides AND's regime-specific edge on lemma proximity.
  OR-MAJ00 20/24 equivalent; AND-MAJ00 20/24 equivalent
  (3 AND wins, all lvl3). h vs sig OR-AND 21/24 OR wins
  (robust); OR-MAJ00 18/24 equivalent (6 OR wins at
  lvl2/lvl3); AND-MAJ00 16/24 MAJ00 wins, 8 equivalent —
  the borderline -0.018 direction is consistent cell by
  cell even if its magnitude sits at the margin.
  Measured (TEST 4): h4 (THREAT synthesis, h4 vs THREAT
  1.000, corr(h1, h4) +0.309, corr(h3, h4) +0.053). h4
  matrix: OR 0.636/0.437/1.000/0.672/0.780/0.580; AND
  0.375/0.238/0.735/0.685/0.752/0.354; XOR 0.628/0.195/
  0.646/0.517/0.722/0.415; MAJ00 0.508/0.336/0.872/0.678/
  0.769/0.468. Same pattern as the 3-lemma matrix. Paired
  proximity on h4 (n=32): h vs lemma all three equivalent
  (-0.013/-0.007/+0.006); h vs sig OR-AND +0.028
  demonstrated, OR-MAJ00 +0.011 equivalent, AND-MAJ00
  -0.017 demonstrated — the v20 verdicts replicate on a
  fourth, independent family.

v20 changes vs v19 (GPT audit of v19, 2026-12-09, proposed
  by GPT, with one correction by Muse): FIELD-10 CONTROL +
  PAIRED PROXIMITY + ADAPTIVE COMPOSITION.
  CORRECTIONS applied first: (1) the shared-bit lock is
  field 10, NOT field 0 — v19 wrongly said field 0; field 0
  is bundling([h_current, anchor, AFFIRMATION_MASK]) and
  does not receive the origin, while field 10 is
  bundling([window_bundle, anchor, origin]). GPT's proposed
  "field-0 test" is therefore corrected to a FIELD-10 test.
  (2) shared_retention() measures retention of shared
  POSITIVE bits (1/1); 0/0 positions are not counted, so it
  must not be called "consensus" without qualification.
  (3) _t95 returned 1.960 for df > 30; for the v19 sequence
  paired diffs (n=32, df=31) the correct t95 is 2.040, so
  those CIs were ~4% too narrow — table extended (31: 2.040,
  40: 2.021, 60: 2.000, 120: 1.980; 1.960 only beyond df 120)
  and the v19 sequence CIs are recalculated in this run.
  TEST 1 (GPT's priority, corrected): separate the operator
  effect from the field-10 effect. Repeat the v19 matrix
  (3 lemmas x 4 levels x 2 traj x 4 ops x 4 seeds) with
  field 10 replaced by the window bundle alone — no anchor
  vote, no origin vote (run_dialectic_no_f10_lock; fields
  0-9 unchanged) — same inputs and seeds as v19, paired
  diffs per operator. Question: does OR's shared 1.000
  disappear? If yes, the lock belongs to field 10's
  architecture, not to the union alone.
  TEST 2 (paired proximity): paired diffs OR-AND, OR-MAJ00,
  AND-MAJ00 for h vs h1 (and h vs sig) within each cell and
  seed (n=96), with a PRE-DEFINED equivalence margin of
  ±0.02: CI entirely inside the margin = practically
  equivalent; CI excluding 0 = demonstrated advantage;
  otherwise inconclusive. Overlapping matrix CIs do not
  demonstrate equivalence — this test replaces that claim.
  TEST 3 (adaptive composition): instead of calendar
  alternation, an explicit rule chooses the operator by
  state, defined BEFORE execution (ADAPT rule): shared
  retention of the current state < 0.90 -> OR (repair shared
  positive bits); else res(h, h1) < 0.70 -> AND (proximity
  repair; AND had the most h-vs-h1 cell wins, 15/24);
  else -> MAJ00 (default). Grid h1 only, 4 levels x 2 traj
  x 4 seeds, paired vs isolated OR and MAJ00 on the same
  inputs, op usage counted. XOR stays in the matrix as a
  differentiation operator, not a synthesis candidate.
  Measured (TEST 1, no-lock means over 96 runs / paired
  diff vs standard): OR shared 1.000 -> 0.568 (paired
  -0.432 ± 0.010) — the lock belongs to field 10, NOT to
  the union. Without it the four operators converge:
  shared 0.502-0.568, h vs sig ~0.513-0.518 for ALL ops
  (vs 0.724-0.758 with the lock). Exact-zero paired diffs
  are structural identities confirming the mechanism: OR
  ret mem +0.000 ± 0.000 (on memory-only bits field 10's
  majority (window, anchor=1, origin=0) = window) and AND
  ret in +0.000 ± 0.000 (majority (window, 0, origin=1) =
  window). XOR h vs h1 unchanged (-0.001 ± 0.012): the
  lock never kept it close to the lemma.
  Measured (TEST 2, paired, n=96, margin ±0.02): h vs h1
  OR-AND -0.009 ± 0.003, OR-MAJ00 -0.005 ± 0.002, AND-
  MAJ00 +0.004 ± 0.002 — ALL three practically equivalent
  (CIs inside the margin). Lemma proximity equivalence is
  now TESTED, not inferred from overlapping CIs. h vs sig:
  OR-AND +0.030 ± 0.003 demonstrated advantage for OR;
  OR-MAJ00 +0.012 ± 0.001 practically equivalent; AND-
  MAJ00 -0.018 ± 0.002 — CORRECTION (GPT audit of v20,
  applied in v21): there is evidence of a difference, but
  the magnitude sits at the limit of practical relevance
  (CI on the margin edge); do NOT write it as an
  established practical superiority of MAJ00.
  Measured (TEST 3, ADAPT): usage over 608 hops OR 200,
  AND 145, MAJ00 263 — the rule varied. ADAPT mean ret in
  0.475, ret mem 0.446, shared 0.898, h vs h1 0.714, h vs
  sig 0.735, dens 0.451. Paired vs MAJ00: +0.008/+0.009/
  +0.006/+0.001/-0.001/-0.019 — essentially MAJ00 with
  slightly lower density. Paired vs OR: retention -0.171/
  -0.142/-0.102, h vs h1 +0.003 (negligible). ADAPT does
  NOT dominate: it behaves like its default branch. The
  "separate deciding mechanism" hypothesis is not confirmed
  by this rule — the rule as implemented is a wash.

v19 changes vs v18 (GPT audit of v18, 2026-12-09, proposed
  by GPT): FUNCTIONAL SPECIALIZATION. Instead of electing one
  winning operator, test whether different operators serve
  different functions. Three independent objectives:
  (1) retention of exclusive features (ret in/mem, v13);
  (2) consensus of shared features — NEW metric
  shared_retention(): fraction of positions where h1=1 AND
  sig=1 that survive in h; (3) proximity to the lemma
  (h vs h1). Four operators (OR, AND, XOR, MAJ00) on the
  same inputs and seeds; grid 3 lemmas x 4 flip levels x 2
  trajectories x 4 ops x 4 seeds, depth 20. Performance
  matrix: per-operator mean ± 95% CI over the 24 cell means
  (n=24, df=23) per objective, plus cell wins (best cell mean
  per objective, of 24 cells). Then sequential composition:
  two sequences on h1 only (4 levels x 2 traj x 4 seeds) —
  SEQ-ALT (OR/MAJ00 alternate per hop) and SEQ-HALF (OR for
  depths 2-11, MAJ00 for 12-20) — compared against isolated
  OR and MAJ00 on the SAME inputs (paired per-seed
  differences). Question: does a sequence beat the isolated
  operators on at least one objective without inflating
  density or sacrificing lemma proximity? The architecture
  question changes from "which operator makes the best
  synthesis?" to "which sequence of operations preserves,
  selects and approaches without unnecessarily destroying
  earlier properties?" — a hypothesis to test, not a
  consolidated conclusion.
  Measured (matrix, mean ± 95% CI over 24 cell means):
  OR ret in 0.664 ± 0.032, ret mem 0.561 ± 0.031, shared
  1.000 ± 0.000, h vs h1 0.697 ± 0.045, h vs sig 0.758 ±
  0.022, dens 0.592 ± 0.018; AND 0.314/0.279/0.764/0.706/
  0.728/0.350; XOR 0.661/0.281/0.684/0.547/0.724/0.436;
  MAJ00 0.495/0.421/0.886/0.702/0.747/0.472. Cell wins:
  ret in OR 21/24 (XOR 3), ret mem OR 24/24, shared OR
  24/24, h vs h1 AND 15/24 (OR 6, MAJ00 3), h vs sig OR
  13/24 (XOR 10). Finding: OR wins retention AND shared
  consensus — the AND prediction is REFUTED (AND shared
  0.764, worst of the three non-XOR operators). OR's
  shared 1.000 is structural: the union is a superset of
  h1, and field 10's majority (window_bundle, anchor=1,
  origin=1) locks shared bits in every hop — CORRECTION
  (GPT audit of v19, applied in v20): the v19 text wrongly
  said field 0; field 0 is bundling([h_current, anchor,
  AFFIRMATION_MASK]) and does NOT receive the origin. The
  lock is field 10's synthesis vote. Proximity does NOT
  separate OR/AND/MAJ00 (means 0.697-0.706, CIs
  overlapping); AND's 15/24 cell wins are by a hair.
  XOR is clearly worst on lemma proximity (0.547) and
  shared (0.684), but ties OR on input retention (0.661)
  and wins h vs sig in 10/24 cells. Sequential: SEQ-ALT
  and SEQ-HALF INTERPOLATE between OR and MAJ00 on every
  objective (paired vs OR: ret in -0.086/-0.162; vs MAJ00:
  +0.093/+0.017; h vs h1 +0.002 both — negligible);
  neither sequence dominates any isolated operator. The
  functional division is therefore PARTIAL: OR dominates
  preservation + consensus, proximity is operator-
  independent (except XOR), and sequencing interpolates
  rather than dominates. OR as the field-10 anchor
  remains a design decision, not applied to production.

v18 changes vs v17 (GPT audit of v17, 2026-12-09, proposed
  by GPT): STATISTICAL FIX + third lemma. (1) `_ci` used a
  hardcoded t95 = 2.365 (df = 7, n = 8) for every CI; v17's
  paired differences and grid cells have n = 4 (df = 3,
  t = 3.182), so their CIs were ~34.5% too narrow. `_ci`
  now looks up the critical value by df (table 1-30, 1.960
  beyond); n = 8 sections are unchanged. The 32 v17 paired
  retention CIs are recalculated on the rerun and counted.
  (2) Per-step flip-law error: for each plateau depth, the
  original (unflipped) signature's correlation c0 is
  recomputed and eps_t = observed corr - (1-2f)*c0 is
  recorded; reported as mean eps and mean |eps| per cell.
  (3) Third lemma h3 from another semantic family:
  synthesis of "a cat sleeping on the wall" with the
  CATTINESS anchor; its paraphrase trajectory uses a new
  CAT_PHRASES list (cat-family paraphrases), varied
  trajectory stays COMPOSE_PHRASES. Grid: 3 lemmas x 4 flip
  levels x 2 trajectories x 2 ops x 4 seeds, depth 20.
  (4) Multiplicity note: the paired intervals are individual
  95% intervals without family-wise correction; the evidence
  is the consistent direction across structural replications
  (lemmas x trajectories x levels), not N independent
  confirmations.
  Measured: h3 = synthesis of sig_cat, h3 vs CATTINESS 0.983,
  corr(h3, sig_cat) +0.934, corr(h1, h3) +0.041, corr(h2, h3)
  +0.037 — a genuinely independent lemma from another root
  family. The 32 v17 paired retention CIs were recalculated
  with the corrected critical value (df = 3): ALL 32 still
  exclude zero (smallest lower bound +0.108 for +0.119 ±
  0.011). h3 paired diffs (n=4, df=3): ret in +0.104 to
  +0.201, ret mem +0.085 to +0.156 — all 16 exclude zero,
  slightly smaller than h1/h2 (+0.119 to +0.222 / +0.119 to
  +0.231) but clearly positive. Total: 48 paired retention
  CIs, all excluding zero. Flip-law error per plateau step:
  mean |eps| 0.013-0.025 across flipped cells, max 0.034-
  0.084, mean eps -0.009 to +0.005 (no systematic bias), 0
  at flip 0.00 by construction — CORRECTION (GPT audit of
  v18): mean |eps| is small, but max |eps| reaches 0.084, so
  do NOT say each step obeys the law within a fixed 0.031
  margin. The rigorous form: the flip law shows good mean
  agreement per step, no relevant systematic bias, but with
  local deviations worth characterizing. Finding: the
  OR retention advantage holds on a lemma from another root
  family too, with the same pattern (retention up, lemma
  proximity tied or slightly down). The statistical error
  is fixed and the conclusion survives it.

v17 changes vs v16 (GPT audit of v16, 2026-12-09, proposed
  by GPT): CROSS-REPLICATION. v16's limits: (1) the achieved
  per-hop correlation in the chain was not instrumented; (2)
  one trajectory (paraphrase) and one lemma (h1); (3) no
  paired OR-MAJ00 difference with CI; (4) no predefined
  saturation criterion, density sampled at selected depths
  only. v17: (1) run_chain now instruments corr(h1, sig) and
  corr(h1, sig_prev) per hop, reported as plateau means; (2)
  two trajectories (paraphrase + varied topics) and two lemmas
  (h1 ally+weapon, h2 friend+danger synthesis, same
  construction with the ALLY anchor); (3) per-seed paired
  differences OR-MAJ00 (same flipped inputs for both
  operators) with mean, SD and 95% CI, for retention in/mem
  and for h vs h1 / h vs sig; (4) depth-50 saturation probe
  at the negative flip level with a PREDEFINED criterion —
  saturation iff plateau (41-50) mean output density >= 0.85
  or plateau mean res(h, random probe) >= 0.578 — density and
  retention recorded at every step. Grid: 2 lemmas x 4 flip
  levels x 2 trajectories x 2 ops x 4 seeds, depth 20.
  Question: does OR's retention advantage generalize across
  trajectories and lemmas, and at what point (if any) does
  its density cost become saturation?
  Measured: h2 = synthesis of sig2, h2 vs ALLY 0.850,
  corr(h2, sig1) +0.553, corr(h2, sig2) +0.699, corr(h1, h2)
  +0.801. Instrumented achieved corr(h, sig) plateau means
  confirm GPT's v16 catch — the chain's achieved corr is
  LOWER than the static sig1 values because the paraphrase
  sigs' base corr to h1 is ~0.525, not 0.744: h1 paraphrase
  +0.515/+0.251/+0.007/-0.252, h1 varied +0.253/+0.127/
  -0.001/-0.129, h2 paraphrase +0.532/+0.267/-0.008/-0.266,
  h2 varied +0.230/+0.115/-0.004/-0.110. The flip law holds
  per hop: achieved corr ≈ (1-2f) x base corr. Paired
  OR-MAJ00 differences (n=4, same inputs): ret in +0.139 to
  +0.222 across all 16 cells, ret mem +0.119 to +0.231 —
  EVERY one of the 32 paired retention CIs excludes zero.
  h vs h paired diffs -0.017 to +0.007 (OR slightly worse at
  low flip levels); h vs sig +0.001 to +0.020 (OR slightly
  better). Below-threshold 0.0/19 in every cell. Depth-50
  saturation probe (negative flip, h1, predefined criterion
  plateau density >= 0.85 or res(h, random probe) >= 0.578):
  OR paraphrase plateau dens 0.655, h vs random 0.522, NO;
  OR varied 0.630 / 0.515, NO; MAJ00 0.476 / 0.506 and 0.469
  / 0.507, NO. Density flat across depths 2-50 (0.68 -> 0.66
  paraphrase, 0.64 -> 0.64 varied). Finding: OR's retention
  advantage GENERALIZES — two lemmas, two trajectories, four
  flip conditions, all 16 cells — and it is a retention
  advantage specifically: on resonance OR is essentially tied
  (h vs h slightly negative at low flip levels, h vs sig
  slightly positive). The density cost is bounded and does
  not become saturation by the predefined criterion even at
  depth 50 in the worst (negative) regime. The three
  properties are now separated experimentally: OR preserves
  more, tracks the input slightly better, and does NOT keep
  the lemma closer. OR as the field-10 anchor remains a
  DESIGN DECISION — production does not chain synthesis, and
  applying it needs Hadrian's approval. Limits: 4 seeds per
  cell (paired CIs with df=3); two lemmas in the same ALLY
  family (corr(h1, h2) +0.801) — a lemma from another root
  family is still open.

v16 changes vs v15 (GPT audit of v15, 2026-12-09, proposed
  by GPT): factorial of pole OVERLAP. The v15 caveat is that
  OR's advantage holds because the poles overlap (corr 0.744);
  for nearly orthogonal poles the union would be ~0.75 dense
  and the saturation question reopens. v16 varies the
  correlation between h1 and sig systematically — high
  positive (sig1 itself, corr +0.744), moderate (25% of bits
  flipped, corr ~+0.37), near zero (50% flipped, corr ~0),
  negative (75% flipped, corr ~-0.37) — and compares OR vs
  MAJ00 at each level on retention, density, resonance with
  both poles and chain behaviour (paraphrase trajectory,
  depth 20, 8 seeds per cell). Question: at what point does
  OR's preservation advantage start costing too much in
  density and stability? Is OR a good general composition
  rule, or a solution especially suited to positively
  overlapping poles? Flipping a fraction f of bits scales the
  centered correlation by (1-2f); achieved correlations are
  measured, not assumed. Measured, static (8 seeds, achieved
  corr / OR anchor dens / OR output dens / OR output ret in /
  mem / MAJ00 output ret in / mem / OR h vs h1 / MAJ00 h vs
  h1): high positive +0.744 / 0.558 / 0.554 / 1.000 / 0.941 /
  0.522 / 0.465 / 0.935 / 0.932; moderate +0.376 / 0.655 /
  0.601 / 1.000 / 0.646 / 0.632 / 0.319 / 0.787 / 0.795; near
  zero +0.003 / 0.750 / 0.642 / 1.000 / 0.560 / 0.664 / 0.279
  / 0.639 / 0.655; negative -0.369 / 0.841 / 0.679 / 1.000 /
  0.520 / 0.677 / 0.260 / 0.492 / 0.516. The flip law holds:
  achieved corr matches (1-2f)*0.744; union density matches
  (3-c)/4. Measured, chain plateau (h vs h1 / h vs sig / ret
  in / ret mem / density): high positive OR 0.861/0.852/
  0.648/0.669/0.52-0.56, MAJ00 0.853/0.851/0.427/0.444/
  0.46-0.49; moderate OR 0.771/0.767/0.589/0.598/0.56-0.58,
  MAJ00 0.767/0.760/0.436/0.459/0.47-0.48; near zero OR
  0.672/0.724/0.666/0.564/0.60-0.61, MAJ00 0.676/0.707/
  0.491/0.428/0.46-0.47; negative OR 0.564/0.713/0.775/
  0.545/0.65-0.67, MAJ00 0.578/0.688/0.549/0.373/0.47-0.48.
  Below-threshold 0/19 at every level, both operators; h vs
  random 0.48-0.51 everywhere. CORRECTIONS (GPT audit of
  v16, applied in v17): (1) the achieved correlations
  (+0.744/+0.376/+0.003/-0.369) belong to the STATIC
  procedure (flips of sig1). The chain applies the same flip
  fractions to paraphrase signatures whose base correlation
  to h1 varies (mean ~0.525, range 0.410-0.744), and the
  per-hop achieved correlation was NOT instrumented in v16
  — the rigorous claim is that the retention advantage
  persists across the four FLIP CONDITIONS applied to the
  chain, not across four precisely measured correlation
  levels throughout the chain. v17 instruments it. (2) The
  0.578 threshold is applied to res(h, sig) (the below-thr
  count), not to res(h, h1) — so "the lemma is lost" and
  "recognition problem" overreach the data. The precise form:
  lemma proximity decreases for both operators while input
  proximity stays above the operational threshold used in
  the test — the system can track the input without staying
  close to the original reference. (3) Chain density was
  measured at SELECTED depths (2, 5, 10, 20), not every
  step; v16 shows absence of saturation observed to depth 20
  in the new experiment, not asymptotic stability. The union
  density ACCOMPANIES the theoretical relation (3-c)/4
  (0.558 vs ~0.564 at the first level — the vectors are not
  perfectly balanced), it does not reproduce it exactly.
  Finding (corrected): OR's retention advantage SURVIVES
  across the four flip conditions — input +0.22/+0.15/
  +0.18/+0.23, memory +0.23/+0.14/+0.14/+0.17 in the chain
  — and the density cost stays bounded (chain density 0.65
  max at negative corr, no saturation observed at the sampled
  depths, no instability). The lemma fidelity (h vs h1)
  degrades with falling flip level for BOTH operators alike
  (0.861 -> 0.564 OR, 0.853 -> 0.578 MAJ00): when the input
  is anticorrelated with the lemma, no composition rule keeps
  the lemma close — that is a property of the input, not of
  the operator. The domain where OR stops being good was NOT
  found in this factorial; the cost appears as a modest
  density rise and a tiny h-vs-h1 deficit at low flip levels
  (0.004-0.014), not as instability. OR is not only a
  solution for positively overlapping poles. Limit: one
  trajectory (paraphrase) and one lemma (h1); the varied-
  trajectory replication and the second lemma are v17.

v15 changes vs v14 (GPT's next question, 2026-12-09, and
  Hadrian's concern that the audit was tearing down
  DecaNet): can an operator preserve the distinctive bits of
  both poles WITHOUT simply concatenating or duplicating them?
  Scope note (recorded for the concern): v9-v14 audited ONE
  operator — the 3-vote majority anchor of mode C, field 10,
  in a chained-abstraction DRY TEST. Production run_flow does
  not chain synthesis; the 10 fields, the 8-cycle flow, E1-E5,
  B1-B6 + VETO, variable T, the regulator and Mario's
  framework were not touched by any finding. The finding is
  about which synthesis operator integrates, not about the
  dialectic. v15 maps the operator space: MAJ00 (majority
  with uncorrelated third vote, control), OR (union), XOR
  (difference), AND (intersection), MAJ-DIFF (majority with
  the difference vector as third vote). Boolean note: for any
  third vote that is a function f(h1, sig), majority(h1, sig,
  f) can only be AND, OR, h1 or sig — so "difference as third
  vote" IS the union (MAJ-DIFF = OR, checked numerically:
  res 1.000 static and chain); XOR needs a non-majority
  operator. Each operator measured statically (anchor +
  output retention, density, resonance to poles and to a
  random probe) and in a chain (plateau h vs h1 / h vs sig,
  plateau retention, density over depths, below-threshold
  count) on paraphrase and varied trajectories.
  Measured, static sig1: MAJ00 anchor ret 0.500/0.482, output
  0.522/0.465, dens 0.49, h vs h1 0.932, h vs sig 0.940, h vs
  random 0.487; OR anchor ret 1.000/1.000 (dens 0.558),
  output ret 1.000/0.941, h vs h1 0.935, h vs sig 0.938, h vs
  random 0.480; XOR anchor ret 1.000/1.000 (dens 0.128),
  output ret 1.000/0.882, h vs h1 0.687, h vs sig 0.697;
  AND anchor ret 0.000/0.000, output 0.016/0.000, h vs h1
  0.933. sig2 similar (OR output ret 1.000/0.652).
  Measured, chain plateau 11-20 (h vs h1 / h vs sig / ret in
  / ret mem / density): paraphrase MAJ00 0.853/0.851/
  0.427/0.444/0.46-0.49, OR 0.861/0.852/0.648/0.669/
  0.52-0.56, XOR 0.663/0.718/0.646/0.429, AND 0.849/0.845/
  0.179/0.228; varied MAJ00 0.786/0.746/0.387/0.508, OR
  0.788/0.757/0.529/0.629, XOR 0.597/0.710/0.529/0.228, AND
  0.785/0.734/0.247/0.396. Depth-50 varied: OR 0.787/0.759
  dens 0.57/0.60/0.56, MAJ00 0.787/0.756 dens 0.48/0.48/0.46.
  Finding: OR dominates the measured axes — it preserves
  every distinctive bit in the anchor and beats MAJ00 on
  chain retention (+0.22/+0.23 paraphrase, +0.14/+0.12
  varied) AND on plateau resonance, with stable density and
  no saturation at depth 50, no spurious resonance with
  random. The predicted saturation did NOT happen: the poles
  are correlated (0.744), so the union is only 0.558 dense,
  and the dialectic bounds output density each hop. XOR
  keeps input retention but loses the lemma (h vs h1 0.663/
  0.597) by dropping shared 1-bits. AND is pure consensus.
  Caveat: OR's advantage holds because the poles overlap;
  for nearly orthogonal (approximately independent and
  balanced) poles the union would be ~0.75 dense
  and the saturation question reopens. OR as the field-10
  anchor is a DESIGN DECISION — production does not chain
  synthesis, and applying it needs Hadrian's approval.
  GPT audit of v15 (2026-12-09, verified by Muse): the
  Boolean identity is exact; the measured numbers check out;
  four caveats recorded — (A) OR is deterministic while
  MAJ00 is stochastic (8 random third votes), so MAJ00's
  means/CIs represent variation across third votes, the other
  operators have no such source of variation; (B) the
  resonance advantage is small (paraphrase 0.861/0.852 vs
  0.853/0.851 — the h vs sig gap is 0.001) and is not claimed
  as statistical superiority; the expressive advantage is
  retention; (C) the depth-50 check is one trajectory only,
  not a multi-trajectory replication, and does not prove
  asymptotic stability; (D) the compose docstring's "~0.75"
  is fixed above. CORRECTION (GPT audit of v15): the code
  imposes NO explicit density bound — the measured output
  density staying stable across the sampled depths is an
  observed result, not a demonstrated containment mechanism.
  Provenance note (GPT audit of v15): OR preserves the union
  of binary FEATURES, not their provenance — after the union
  you cannot tell whether a bit came from memory, input, or
  both. Preservation of features, not demonstrated semantic
  integration or cognitive synthesis. GPT's recorded
  conclusion: "In the regimes examined, the Boolean union
  showed greater retention of the poles' exclusive bits than
  majority composition with an uncorrelated third vote. This
  advantage was observed in the static control and in the
  paraphrase and varied-topic chains. The union's density
  stayed moderate because of the overlap between the input
  vectors, with no saturation observed up to depth 50 in the
  test performed. The result characterizes preservation of
  binary features; it does not demonstrate, in isolation,
  semantic integration or cognitive synthesis." GPT's verdict:
  do not promote OR to a universal principle of TCOE yet;
  it is the top candidate for field 10, pending the overlap
  domain test — v16.

v14 changes vs v13 (GPT audit of v13, 2026-12-09, verified by
  Muse): three-stage retention + conclusion notes. GPT's
  points: (1) the static test eliminates the chain between
  inputs, but run_dialectic still runs its 10 internal fields
  — it does not by itself prove the change comes exclusively
  from the majority vote; (2) retention measures survival of
  exclusive BITS, not semantic preservation — the limiting
  sentence must be recorded; (3) retentions were reported as
  plain means of 8 seeds, without SD or CI, while resonances
  had CIs. v14 measures retention at THREE stages — input
  (h1, sig_prev), anchor (bundling([h1, sig_prev, v3])),
  output (full run_dialectic) — and reports SD + 95% CI for
  every retention. Measured (static, 8 seeds, anchor -> output,
  ret input-only / memory-only): sig1 (0,0) 0.518/0.511 ->
  0.532/0.485; diagonal 0.000/0.000 -> 0.016/0.000; h1-leaning
  0.000/1.000 -> 0.016/0.956; sig-leaning 1.000/0.000 ->
  1.000/0.000. sig2 (0,0) 0.532/0.523 -> 0.651/0.343;
  diagonal 0.000/0.000 -> 0.214/0.000; h1-leaning 0.000/0.523
  -> 0.215/0.352; sig-leaning 0.532/0.000 -> 0.650/0.000.
  Finding: the loss of exclusive bits is ALREADY in the anchor
  — majority composition alone is sufficient to produce it.
  CORRECTION (GPT audit of v14, applied): the earlier phrasing
  "the 10 fields do not create it" can be read as if the fields
  were irrelevant, and they are not. The rigorous form is:
  majority composition already produces the loss of exclusive
  information before the 10 internal fields are applied; the
  subsequent fields can modify its magnitude and distribution,
  but are not necessary for the phenomenon to appear. Evidence:
  on sig2 the fields RESTORE input-only bits (diagonal 0.000
  -> 0.214) and REMOVE memory-only bits (h1-leaning 0.523 ->
  0.352) — they modify retention in both directions.
  Sufficiency of the majority vote is demonstrated; exclusivity
  is not claimed. On sig1 the fields change almost nothing; on
  sig2 they partially soften the loss (input 0 -> 0.21).
  Retention CIs (±0.000 to ±0.061) — SCOPED (GPT audit of v14):
  the 8 seeds estimate variation from the stochastic
  construction of v3 only; h1 and each sig_prev stay fixed, so
  the intervals do not measure variation across contents,
  trajectories or system configurations. ±0.061 is up to 6.1
  percentage points, not negligible in itself — but the key
  contrasts (0.000 vs 0.5, 0.016 vs 0.956) exceed the CIs by an
  order of magnitude, so the conclusions are stable within this
  design.
  Scientific conclusion (GPT's UPDATED formulation, recorded
  here): "In the regimes examined, three-vector majority
  composition did not demonstrate balanced integration of the
  exclusive information of the two poles. The static control
  showed that the third vote's orientation changes the output's
  proximity to each pole, even without an external chain. The
  three-stage analysis demonstrated that the loss of exclusive
  bits already occurs in the formation of the anchor, before
  the application of the ten subsequent dialectical fields.
  These fields, however, can modify the retention observed in
  the final output, attenuating or amplifying the losses
  according to the configuration. The metrics indicated that
  composition tends to select or discard exclusive bits
  according to the orientation of the third vote. Equal imposed
  correlations on the diagonal did not correspond to balanced
  preservation of information: the zero-zero correlation
  condition preserved a larger fraction of the exclusive bits
  of both vectors." Limiting sentence: retention here is defined
  over exclusive bits of binary vectors; it does not by itself
  constitute a measure of semantic preservation.

v13 changes vs v12 (GPT audit of v12, 2026-12-09, verified by
  Muse): separate composition from displacement. GPT's
  caveats on v12: (1) the factorial controls corr(v3, sig1),
  not corr(v3, sig_prev) at each hop — measured: on the
  paraphrase trajectory corr(v3, sig_prev) stays 0.033-0.098
  (tight, vs 0.070 to sig1), on varied topics it wanders
  -0.027 to +0.232 (loose); (2) "corr" in the file is centered
  agreement 2*resonance-1, not Pearson — h1/sig1 are balanced
  (0.496/0.491, centered = Pearson 0.744), but constructed v3s
  are not (balance 0.159 for the (0.35,0.10) cell: centered
  0.326 vs Pearson 0.439 to h1); (3) the diagonal balances the
  IMPOSED correlations, not necessarily the final proximities
  — on varied topics (0,0) is more numerically balanced than
  (0.5,0.5) (gaps 0.044 vs 0.078); (4) "does not integrate" is
  too strong — the scoped conclusion is: "In the tested
  regime, three-vote majority composition behaves
  predominantly as a pole-shifting mechanism, not as a
  demonstrated mechanism of integration of new information."
  v13: (a) STATIC one-hop control — fixed h1 and one fixed
  sig_prev, third votes with controlled correlations to THOSE
  two vectors, one dialectic hop, result measured immediately;
  (b) DYNAMIC tracking — v12-style chain with per-hop achieved
  corr(v3, sig_prev) recorded; (c) INFORMATION metrics —
  input-only retention (bits where sig=1, h1=0 that survive in
  h) and memory-only retention (bits where h1=1, sig=0 that
  survive in h) per hop: integration keeps both, pole-shifting
  keeps memory-only and drops input-only; (d) TRAJECTORY
  replication — a second paraphrase set and a second varied
  stream (aperiodic seed 43), not just new vector seeds.
  Measured. Static (sig1, h vs h1 / h vs sig / ret in / mem):
  (0,0) 0.933/0.939/0.532/0.485, (0.25,0.25) and (0.5,0.5)
  IDENTICAL 0.933/0.939/0.016/0.000 (res 1.0000 between them —
  the diagonal level is invisible in one hop when sig_prev =
  sig1; the grid-search optimum sets v3 = 0 on every
  disagreement bit, so only direction matters), h1-leaning
  0.996/0.876/0.016/0.956, sig-leaning 0.872/1.000/1.000/0.000.
  Dynamic, paraphrase set 2: (0,0) 0.856/0.844 ret 0.429/0.476,
  (0.5,0.5) 0.877/0.842 ret 0.176/0.339, h1-leaning 0.902/0.807
  ret 0.181/0.588, sig-leaning 0.832/0.867 ret 0.446/0.303;
  varied seed 43: (0,0) 0.748/0.768 ret 0.489/0.431, (0.5,0.5)
  0.798/0.756 ret 0.256/0.361, h1-leaning 0.807/0.730 ret
  0.261/0.456, sig-leaning 0.743/0.781 ret 0.402/0.303. Drift:
  (0.5,0.5) cell achieved corr(v3, sig_prev) +0.30 on
  paraphrase set 2 (vs +0.45 controlled) and +0.11 on varied
  seed 43 — the sig axis is essentially uncontrolled on
  varied trajectories; v12's varied factorial was mostly a
  one-factor experiment. Finding: the operator trades unique
  bits between poles and does not keep both; (0,0) preserves
  more unique information from both poles than the diagonal
  does — resonance balance is not information preservation.

v12 changes vs v11 (GPT audit of v11, 2026-12-09, verified by
  Muse): factorial design. GPT's two caveats on v11: (1) the
  8-seed CI covers third-vector variation only, on ONE
  trajectory — the curve is not yet shown stable across
  trajectories; (2) the experiment controls corr(v3, h1) but
  not corr(v3, sig_prev), and the multi-seed curve reports
  only h vs h1, not h vs sig — so it cannot say whether the
  third vote integrates new information or merely shifts the
  result toward one pole. v12 manipulates BOTH correlations
  (factorial) on TWO trajectories (same-content paraphrases
  and varied topics) and reports h vs h1 AND h vs sig per
  cell. Feasibility, measured before building: corr(h1, sig1)
  = 0.744, so the full grid is geometrically impossible —
  opposite targets like (0.5, -0.5) only reach (+0.14, -0.12).
  Cells used: (0,0), (0.25,0.25), (0.5,0.5) on the diagonal,
  plus the best achievable off-diagonal pair (0.35, 0.10)
  h1-leaning and (0.10, 0.35) sig-leaning. Third vectors are
  built by per-class bit sampling: bit classes (h1, sig1) =
  11/10/01/00, a grid search over per-class P(v3=1) minimises
  the error to the targets, then bits are sampled with a
  seeded RNG; achieved correlations are reported, not
  assumed. Measured (8 seeds/cell, h vs h1 / h vs sig):
  paraphrase — (0,0) 0.857/0.848, (0.25,0.25) 0.860/0.850,
  (0.5,0.5) 0.871/0.854, h1-leaning 0.902/0.812, sig-leaning
  0.827/0.880; varied — (0,0) 0.789/0.745, (0.25,0.25)
  0.804/0.739, (0.5,0.5) 0.823/0.745, h1-leaning 0.826/0.730,
  sig-leaning 0.785/0.749. Finding: the plateau follows BOTH
  correlations, each on its own axis — at matched total
  correlation the h1-leaning cell wins on h vs h1 and the
  sig-leaning cell wins on h vs sig, on both trajectories.
  Along the diagonal h vs h1 rises while h vs sig stays flat.
  SCOPED conclusion (GPT audit, v13 wording): in the tested
  regime, three-vote majority composition behaves
  predominantly as a pole-shifting mechanism, not as a
  demonstrated mechanism of integration of new information.
  The diagonal balances the IMPOSED correlations on the third
  vote, not necessarily the final proximities to the two poles
  (on varied topics (0,0) is more numerically balanced than
  (0.5,0.5)). "Corr" throughout is centered agreement
  2*resonance-1, not Pearson (see v13 note). Caveat (1)
  answered for these two trajectories; absolute levels differ,
  the structure replicates.

v11 changes vs v10 (GPT audit, 2026-12-09, verified by Muse):
  * Third-vote curve with MULTIPLE independent seeds per
    correlation level (GPT priority 3). v10 used one vector
    per level; v11 runs 8 independent third vectors at each
    of corr ~0 (random vectors, different seeds), corr ~0
    via h1 + 50% flipped (8 noise seeds), and corr ~0.5 via
    h1 + 25% flipped (8 noise seeds), reporting mean,
    standard deviation, range, and a 95% confidence interval
    (t-distribution, df = n - 1). Measured: corr ~0 random
    0.786 ± 0.003 (SD 0.003, range 0.781-0.792), corr ~0 h1
    + 50% flipped 0.789 ± 0.003 (SD 0.004, range 0.782-0.794),
    corr ~0.5 0.836 ± 0.003 (SD 0.004, range 0.829-0.840),
    corr -1 0.692 (single), corr 1 0.881 (single), 2-vote
    control 0.781. The two corr-0 levels agree and contain
    the v10 singles; the v10 curve is a real correlation
    dependence, not a one-vector accident. Seed-to-seed
    spread is tiny (SD 0.003-0.004). Still one cyclic
    trajectory — no universal curve or fitted law claimed.
  * Statistical wording corrected (GPT audit): the v9
    docstring said 30 seeds would be needed for a confidence
    interval. That is not literally correct — a CI is
    computable with 3 observations, just very imprecise, and
    30 is not a magic number; sample size follows the
    variability and the precision wanted. v11 reports real
    CIs from 8 seeds instead.
  * Correlation vs resonance distinguished (GPT audit): h1
    with 25% bits flipped has CENTERED binary correlation
    ~0.5 with h1 but RESONANCE ~0.75 (measured 0.724).
    The two metrics must not be confused in reports: the
    curve's x-axis is centered correlation, the plateau
    values are resonances.
  * Dead variable removed. GPT noted `sig_prev` in run_chain
    was assigned but never read (mode C uses sig_prev_clean).
    Removed; the propagating-noise experiment it pointed to
    already exists in v5's numbers (anchor sig = previous
    noised sig: 0.905 vs v6's 0.889, within draw variation),
    so the v6 decomposition conclusion stands.
  * D-independence wording softened (GPT audit): 3 seeds give
    a range, not a confidence interval. The file now says the
    means are "consistent across 3 independent seeds" instead
    of "statistically confirmed". 30 seeds would be needed for
    a confidence interval — not run here. (v11 correction: a
    CI is computable with 3 observations, just very imprecise,
    and 30 is not a magic number; v11 reports real CIs from 8
    seeds per correlation level.)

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

CAT_PHRASES = [
    "a cat sleeping on the wall",
    "a feline in the garden",
    "a cat in the garden",
    "a cat meows at night",
    "a feline hunts a mouse",
    "a cat purrs softly",
    "a feline watches a bird",
]

THREAT_PHRASES = [
    "a weapon is coming at me",
    "an enemy attacks with a weapon",
    "danger is coming",
    "an attack is coming",
    "a weapon threatens me",
    "the enemy brings danger",
    "a weapon strikes",
]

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

PARA_PHRASES = [
    "an ally pointing a weapon at me",
    "a friend brings danger",
    "a partner faces an attack",
    "a friend faces danger",
    "a partner brings an attack",
    "an ally brings danger",
    "a friend pointing a weapon at me",
]

PARA_PHRASES_2 = [
    "an ally faces a weapon",
    "a friend is threatened by a weapon",
    "a partner sees an enemy with a weapon",
    "an ally is in danger",
    "a friend meets an attack",
    "a partner is threatened by danger",
    "an ally sees a weapon",
]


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
            "DIMENSIONS": chip.DIMENSIONS,
            "DECISION_THRESHOLD": chip.DECISION_THRESHOLD,
            "extract_phrase_vectors": chip.extract_phrase_vectors,
            "run_dialectic": chip.run_dialectic,
            "bundling": chip.bundling,
            "add_noise": chip.add_noise,
            "apply_dialectical_field": chip.apply_dialectical_field,
            "weighted_bundling": chip.weighted_bundling,
            "deterministic_vector": chip.deterministic_vector,
            "FALLBACK_VECTOR": chip.FALLBACK_VECTOR,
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


def build_third_vector(mod, h1, sig_ref, target_r1, target_r2, seed):
    """Build a third vote with controlled CENTERED correlations
    to h1 (target_r1) and sig_ref (target_r2). Bit classes
    (h1, sig_ref) = 11/10/01/00; a grid search over per-class
    P(v3=1) minimises the error to the targets, then bits are
    sampled with a seeded RNG. Returns (v3, achieved_r1,
    achieved_r2) — the ACHIEVED correlations, which differ from
    the targets by sampling noise (~0.03) and by geometry: the
    feasible region is constrained by corr(h1, sig_ref), so
    opposite-sign targets are unreachable (v12 docstring).
    "Corr" here is CENTERED agreement, 2*resonance-1, NOT
    Pearson: the two coincide only for balanced vectors. h1
    and sig1 are balanced (0.496/0.491), but constructed v3s
    are not — e.g. the (0.35,0.10) cell has balance 0.159, and
    there centered agreement to h1 is 0.326 while Pearson is
    0.439. All "corr" numbers in this file are centered
    agreement unless stated otherwise."""
    import itertools
    import random as _random
    dim = mod["DIMENSIONS"]
    counts = {(1, 1): 0, (1, 0): 0, (0, 1): 0, (0, 0): 0}
    for a, b in zip(h1, sig_ref):
        counts[(a, b)] += 1
    n11, n10, n01, n00 = (counts[(1, 1)], counts[(1, 0)],
                          counts[(0, 1)], counts[(0, 0)])

    def expected(p11, p10, p01, p00):
        a1 = (n11 * p11 + n10 * p10 + n01 * (1 - p01)
              + n00 * (1 - p00)) / dim
        a2 = (n11 * p11 + n01 * p01 + n10 * (1 - p10)
              + n00 * (1 - p00)) / dim
        return 2 * a1 - 1, 2 * a2 - 1

    grid = [0, 0.25, 0.5, 0.75, 1.0]
    best = None
    for p in itertools.product(grid, repeat=4):
        c1, c2 = expected(*p)
        err = abs(c1 - target_r1) + abs(c2 - target_r2)
        if best is None or err < best[0]:
            best = (err, p)
    _, (p11, p10, p01, p00) = best
    probs = {(1, 1): p11, (1, 0): p10, (0, 1): p01, (0, 0): p00}
    rng = _random.Random(seed)
    v3 = tuple(1 if rng.random() < probs[(a, b)] else 0
               for a, b in zip(h1, sig_ref))
    r1 = 2 * mod["resonance"](v3, h1) - 1
    r2 = 2 * mod["resonance"](v3, sig_ref) - 1
    return v3, r1, r2


def retention(h, sig, h1):
    """Information metrics (v13): fraction of input-only bits
    (sig=1, h1=0) and memory-only bits (h1=1, sig=0) that
    survive in h. Integration keeps BOTH; pole-shifting keeps
    memory-only and drops input-only. Returns
    (ret_input_only, ret_memory_only)."""
    inp_only = [i for i in range(len(h))
                if sig[i] == 1 and h1[i] == 0]
    mem_only = [i for i in range(len(h))
                if h1[i] == 1 and sig[i] == 0]
    r_inp = (sum(h[i] for i in inp_only) / len(inp_only)
             if inp_only else 0.0)
    r_mem = (sum(h[i] for i in mem_only) / len(mem_only)
             if mem_only else 0.0)
    return r_inp, r_mem


def shared_retention(h, sig, h1):
    """Retention of SHARED POSITIVE bits (v19, consensus
    objective; CORRECTION GPT audit of v19, applied in v20):
    positions where h1=1 AND sig=1 that survive in the output
    h. This is NOT all agreement: 0/0 positions are not
    counted, so the metric must be called "retention of shared
    positive bits", not "consensus" without qualification.
    Complements retention(): exclusive bits measure
    preservation, shared positive bits measure whether the
    architecture keeps what both poles already agree on."""
    shared = [i for i in range(len(h)) if h1[i] == 1 and sig[i] == 1]
    if not shared:
        return 1.0
    return sum(h[i] for i in shared) / len(shared)


def compose(mod, h1, sig, op, v3=None):
    """Alternative composition operators (v15): combine the lemma
    h1 and the previous input sig into one anchor vector.
      MAJ00: bundling([h1, sig, v3]) with an uncorrelated third
        vote (the v12-v14 control).
      OR: bitwise union — retains ALL unique bits of both poles
        (ret 1.0/1.0 by construction). Density: ~0.75 is the
        value for INDEPENDENT balanced vectors; measured 0.558
        here because the poles are correlated (0.744) — the
        union is only as dense as the poles' overlap allows.
        CORRECTION (GPT audit of v15): the earlier docstring
        said "at density ~0.75" without qualification, which
        contradicted the measured 0.558.
      XOR: bitwise difference — retains all unique bits too,
        but drops the SHARED 1-bits.
      AND: bitwise intersection — consensus, ret 0.0/0.0.
      MAJ-DIFF: majority(h1, sig, h1 XOR sig) — the difference
        vector as third vote. Boolean identity: this IS the
        union (checked numerically in v15); for any third vote
        that is a function f(h1, sig), majority(h1, sig, f) can
        only be AND, OR, h1 or sig — XOR needs a non-majority
        operator."""
    if op == "OR":
        return tuple(a | b for a, b in zip(h1, sig))
    if op == "XOR":
        return tuple(a ^ b for a, b in zip(h1, sig))
    if op == "AND":
        return tuple(a & b for a, b in zip(h1, sig))
    if op == "MAJ-DIFF":
        diff = tuple(a ^ b for a, b in zip(h1, sig))
        return mod["bundling"]([h1, sig, diff])
    # MAJ00
    return mod["bundling"]([h1, sig, v3])


def flip_bits(v, frac, seed):
    """Flip a seeded random fraction of bits (v16). Flipping a
    fraction f of the bits of a vector with centered
    correlation c0 to h1 scales that correlation to
    (1-2f)*c0: f=0.25 halves it, f=0.5 zeroes it, f=0.75
    negates half of it. The achieved correlation is measured
    in v16, not assumed."""
    import random as _random
    rng = _random.Random(seed)
    n = len(v)
    k = int(round(frac * n))
    out = list(v)
    for i in rng.sample(range(n), k):
        out[i] = 1 - out[i]
    return tuple(out)


def make_flipped_sig_fn(mod, h1, sig_init, frac, seed_base,
                        phrases=None):
    """v16/v17: per-hop inputs with controlled flip fractions.
    Each hop's input is the signature of phrases[depth] with a
    seeded random fraction `frac` of bits flipped; the anchor's
    sig_prev is the previous hop's flipped input (for depth 2,
    the flipped sig_init). v17: the ACHIEVED correlation of
    each hop's input with the lemma is instrumented in
    run_chain's track, not assumed from the flip fraction."""
    if phrases is None:
        phrases = PARA_PHRASES
    cache = {}

    def _flipped(depth):
        if depth not in cache:
            phrase = phrases[(depth - 2) % len(phrases)]
            _, sig_clean = mod["extract_phrase_vectors"](phrase)
            cache[depth] = flip_bits(sig_clean, frac, seed_base + depth)
        return cache[depth]

    def sig_fn(depth):
        sig = _flipped(depth)
        prev = flip_bits(sig_init, frac, seed_base + 1) \
            if depth == 2 else _flipped(depth - 1)
        return sig, prev

    return sig_fn


def run_dialectic_f10_variant(mod, h0, attractor, variant,
                              synthesis_required=True, synthesis_step=10):
    """Field-10 variants (v20/v21): the same 10-step loop as
    chip.run_dialectic, except the synthesis step (field 10)
    is replaced. variant="neither": window bundle alone (v20
    control — no anchor vote, no origin vote). variant=
    "anchor": bundling([window, anchor, anchor]) — the
    majority equals the anchor, so the output IS the anchor.
    variant="origin": bundling([window, origin, origin]) —
    the output IS the origin (the hop's input sig). Fields
    0-9 are the chip's own apply_dialectical_field. NOTE: the
    anchor/origin variants are degenerate endpoints — they
    isolate one vote as the sole determinant of the output.
    On bits where anchor and origin AGREE, all variants (and
    the standard) give the same value; they differ only on
    disagreement bits, where the standard follows the window,
    "anchor" follows the anchor, and "origin" follows the
    origin. So the measured differences between variants ARE
    the window's contribution on disagreement bits — a clean
    causal decomposition. Returns (h, steps, converged)."""
    anchor = attractor if attractor is not None else mod["FALLBACK_VECTOR"]
    h, output_history, steps = h0, [], 0
    for step_idx in range(10):
        if step_idx == 9:
            window = (output_history[-(mod["SYNTHESIS_WINDOW"] - 1):]
                      + [h])
            wb = mod["weighted_bundling"](
                window, list(range(1, len(window) + 1)))
            if variant == "anchor":
                h_new = mod["bundling"]([wb, anchor, anchor])
            elif variant == "origin":
                h_new = mod["bundling"]([wb, h0, h0])
            else:  # "neither": window bundle alone
                h_new = wb
        else:
            h_new = mod["apply_dialectical_field"](
                step_idx, h, attractor, output_history, origin=h0)
        output_history.append(h_new)
        h = h_new
        steps = step_idx + 1
    converged = mod["resonance"](h, anchor) >= mod["DECISION_THRESHOLD"]
    return h, steps, converged


def run_dialectic_no_f10_lock(mod, h0, attractor,
                              synthesis_required=True, synthesis_step=10):
    """Field-10 CONTROL variant (v20): the same 10-step loop as
    chip.run_dialectic, except the synthesis step (field 10)
    returns the window bundle ALONE — no anchor vote, no origin
    vote. Fields 0-9 are the chip's own apply_dialectical_field.
    This separates the operator's effect (the anchor) from field
    10's architecture (anchor + origin locking shared bits):
    if OR's shared 1.000 disappears under this variant, the lock
    belongs to field 10, not to the union alone. Returns
    (h, steps, converged) like run_dialectic."""
    return run_dialectic_f10_variant(
        mod, h0, attractor, "neither", synthesis_required, synthesis_step)


def run_dialectic_f10_anchor(mod, h0, attractor,
                             synthesis_required=True, synthesis_step=10):
    """Field-10 anchor-only variant (v21): synthesis output IS
    the anchor (see run_dialectic_f10_variant)."""
    return run_dialectic_f10_variant(
        mod, h0, attractor, "anchor", synthesis_required, synthesis_step)


def run_dialectic_f10_origin(mod, h0, attractor,
                             synthesis_required=True, synthesis_step=10):
    """Field-10 origin-only variant (v21): synthesis output IS
    the origin (see run_dialectic_f10_variant)."""
    return run_dialectic_f10_variant(
        mod, h0, attractor, "origin", synthesis_required, synthesis_step)


def run_chain(mod, h1, sig1, mode, phrase_fn, label, depth_max=20,
              plateau_lo=11, verbose=True, h_start=None,
              noise_origin=False, noise_anchor_sig=False, noise_rate=0.15,
              c_anchor="two", c_third=None, track=None, op=None,
              sig_fn=None, op_fn=None, dialectic=None):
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
    `c_anchor` sets mode C's anchor (v9/v10, GPT audit): "two"
    is bundling([h1, sig_prev]) — two votes, ties resolved by
    TIE_BREAK_MASK; "h1" is [h1, sig_prev, h1], "sig" is [h1,
    sig_prev, sig_prev], "fallback" is [h1, sig_prev,
    FALLBACK_VECTOR] — all three-vote, no ties. The "h1" and
    "sig" variants are vote-dominance CONTROLS, not new
    operators: majority of 3 always picks the duplicated
    vector, so [h1, sig, h1] IS h1 (mode B) and [h1, sig, sig]
    IS sig_prev. v10 adds "random" (a fixed random vector),
    "comp" (complement of h1), "h1_25" (h1 + 25% bits flipped,
    corr ~0.5) and "h1_50" (h1 + 50% flipped, uncorrelated) —
    the third-vote sensitivity curve. `c_third` (v11) overrides
    the third vote with an explicit vector — used for the
    multi-seed curve, where each seed supplies its own third
    vector.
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
    sig_prev_clean = sig1
    plateau_h1 = []
    plateau_sig = []
    below_thr = 0
    for depth in range(2, depth_max + 1):
        if sig_fn is not None:
            # v16: the input and the anchor's sig_prev come from
            # the caller (controlled-correlation inputs).
            sig, sig_anchor = sig_fn(depth)
            sig_clean = sig
        else:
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
            # v19/v20/v21: op_fn(depth, h, sig_anchor, h1, sig)
            # selects the operator per hop for sequential/adaptive
            # composition; otherwise the fixed op. v21 passes the
            # CURRENT input sig too, so the rule can react to the
            # new information instead of only the previous input.
            op_hop = (op_fn(depth, h, sig_anchor, h1, sig)
                      if op_fn is not None else op)
            if op_hop is not None:
                anchor = compose(mod, h1, sig_anchor, op_hop, c_third)
            elif c_third is not None:
                anchor = mod["bundling"]([h1, sig_anchor, c_third])
            elif c_anchor == "h1":
                anchor = mod["bundling"]([h1, sig_anchor, h1])
            elif c_anchor == "sig":
                anchor = mod["bundling"]([h1, sig_anchor, sig_anchor])
            elif c_anchor == "fallback":
                anchor = mod["bundling"](
                    [h1, sig_anchor, mod["FALLBACK_VECTOR"]])
            elif c_anchor == "random":
                anchor = mod["bundling"](
                    [h1, sig_anchor,
                     mod["deterministic_vector"]("RANDOM_THIRD_SEED")])
            elif c_anchor == "comp":
                anchor = mod["bundling"](
                    [h1, sig_anchor, tuple(1 - b for b in h1)])
            elif c_anchor == "h1_25":
                anchor = mod["bundling"](
                    [h1, sig_anchor,
                     mod["add_noise"](h1, 0.25, seed=7)])
            elif c_anchor == "h1_50":
                anchor = mod["bundling"](
                    [h1, sig_anchor,
                     mod["add_noise"](h1, 0.50, seed=7)])
            else:  # "two": bundling([h1, sig_prev]) — ties go to TIE_BREAK_MASK
                anchor = mod["bundling"]([h1, sig_anchor])
        # v20: dialectic=None uses the chip's run_dialectic;
        # a callable (mod, h0, attractor, ...) replaces it
        # (field-10 control variant).
        if dialectic is not None:
            h, _, _ = dialectic(mod, sig, anchor, True, synthesis_step=10)
        else:
            h, _, _ = mod["run_dialectic"](sig, anchor, True, synthesis_step=10)
        sig_prev_clean = sig_clean
        states[depth] = h
        if track is not None and mode == "C":
            # v17: instrument the ACHIEVED correlation of each
            # hop's input and of the anchor's sig_prev with the
            # lemma — v16 applied flip fractions without measuring
            # these, so its four correlation values belonged to the
            # static procedure only.
            track.setdefault("corr_h1_sig", []).append(
                2 * res(h1, sig) - 1)
            track.setdefault("corr_h1_sigprev", []).append(
                2 * res(h1, sig_anchor) - 1)
        if track is not None and mode == "C" and \
                (c_third is not None or op is not None):
            # Per-hop achieved relation of the fixed third vote to
            # the anchor's sig_prev, and the information metrics
            # (v13): corr(v3, sig_anchor) and input/memory-only
            # retention of the CURRENT hop's output vs its input.
            # For op-based chains (v15) there is no third vote,
            # so only the retention is tracked.
            if c_third is not None:
                track.setdefault("corr_v3_sigprev", []).append(
                    2 * res(c_third, sig_anchor) - 1)
            r_inp, r_mem = retention(h, sig, h1)
            track["ret_inp"].append(r_inp)
            track["ret_mem"].append(r_mem)
            # v19: shared-bit retention (consensus objective).
            track.setdefault("ret_shared", []).append(
                shared_retention(h, sig, h1))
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
    print("FIXED-ANCHOR DRY TEST v21 — field-10 decomposition + ADAPT-SIG + h4")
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
    print("  variants, the D-independence is consistent across 3")
    print("  independent seeds — a range, not a confidence interval")
    print("  (a CI from 3 observations would be very imprecise; see")
    print("  the v11 note in the docstring). (A's")
    print("  below-threshold count is threshold-relative: the")
    print("  threshold itself falls with D.)")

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

    # Composition operator: tie-break sensitivity analysis (v9).
    print("\n--- Composition operator: tie-break sensitivity analysis (mode C anchor variants) ---")
    dis = []
    for depth in range(2, 21):
        wv, sg = chip.extract_phrase_vectors(cyclic(depth))
        dis.append(1 - chip.resonance(h1, sg))
    print(f"  h1 vs sig_prev disagreement (mask share of a 2-vote "
          f"anchor): mean {sum(dis) / len(dis):.3f}")
    for variant, label in [("two", "2-vote [h1, sig_prev] (current C)"),
                           ("h1", "3-vote [h1, sig_prev, h1]"),
                           ("sig", "3-vote [h1, sig_prev, sig_prev]"),
                           ("fallback", "3-vote [h1, sig_prev, FALLBACK]")]:
        r = run_chain(mod1024, h1, sig1, "C", cyclic, "",
                      verbose=False, c_anchor=variant)
        print(f"  {label}: h vs h1 {r['mean_h1']:.3f}, "
              f"h vs sig {r['mean_sig']:.3f}, below {r['below']}/19")
    print("  Reading: the 2-vote anchor's disagreement bits (0.368")
    print("  on the cyclic phrases) come from TIE_BREAK_MASK, a")
    print("  fixed deterministic vector. The plateau moves with the")
    print("  explicit third vote: [h1, sig_prev, h1] collapses to B")
    print("  (0.881/0.746), [h1, sig_prev, sig_prev] drops toward A")
    print("  (0.692), while [h1, sig_prev, FALLBACK] is nearly")
    print("  identical to the 2-vote (0.784 vs 0.781) — the specific")
    print("  mask bits matter less than the presence of a fixed")
    print("  third vector. So the current C numbers depend on the")
    print("  mask. Modes A and B are unaffected (single-vector")
    print("  anchors), and field 10's 3-way vote cannot tie. The")
    print("  interpretation of mode C must name the mask; a")
    print("  tie-break-free compose operator (explicit third")
    print("  vector) is the honest form.")

    # Third-vote sensitivity curve (v10, GPT audit of v9): does
    # FALLBACK reproduce the 2-vote control because it resembles
    # the mask, or because any uncorrelated third vector does?
    print("\n--- Third-vote sensitivity curve: correlation with h1 drives the plateau ---")
    mask_res = chip.resonance(chip.TIE_BREAK_MASK,
                              chip.FALLBACK_VECTOR)
    print(f"  mask vs FALLBACK resonance: {mask_res:.3f} "
          f"(independent random vectors)")
    for variant, label in [("two", "2-vote [h1, sig_prev] (mask control)"),
                           ("fallback", "3-vote + FALLBACK (corr ~0)"),
                           ("random", "3-vote + random vector (corr ~0)"),
                           ("h1_50", "3-vote + h1 50% flipped (corr ~0)"),
                           ("h1_25", "3-vote + h1 25% flipped (corr ~0.5)"),
                           ("comp", "3-vote + complement of h1 (corr -1)")]:
        r = run_chain(mod1024, h1, sig1, "C", cyclic, "",
                      verbose=False, c_anchor=variant)
        print(f"  {label}: h vs h1 {r['mean_h1']:.3f}, "
              f"h vs sig {r['mean_sig']:.3f}")
    print("  Reading: uncorrelated third votes all give ~0.78 — the")
    print("  identity of the third vector does not matter, its")
    print("  correlation with h1 does (0.69 at corr -1, 0.78 at")
    print("  corr 0, 0.83 at corr 0.5, 0.88 at corr 1). The mask /")
    print("  FALLBACK similarity is structural, not a coincidence")
    print("  of the specific vectors.")
    print("  NOTE on metrics: 'corr' here is CENTERED binary")
    print("  correlation (2*resonance - 1). h1 + 25% flipped has")
    print("  corr ~0.5 but resonance ~0.75 with h1 (measured")
    print("  0.724) — the two metrics must not be confused.")

    # Third-vote curve with multiple independent seeds per
    # correlation level (v11, GPT priority 3). v10 used ONE
    # vector per level; v11 runs 8 independent third vectors at
    # each of corr ~0 (random vectors, different seeds), corr ~0
    # via h1 + 50% flipped (8 noise seeds), and corr ~0.5 via
    # h1 + 25% flipped (8 noise seeds), reporting mean, SD,
    # range and a 95% CI (t-distribution, df = n - 1 = 7,
    # t = 2.365). The single-vector levels (complement corr -1,
    # duplicated h1 corr 1, 2-vote mask control) are
    # deterministic and stay single.
    print("\n--- Third-vote curve, multi-seed (v11): mean, SD, 95% CI ---")
    import math as _math
    n_seeds = 8
    # Student-t 95% two-sided critical values by df (v18 fix):
    # the old code hardcoded t95 = 2.365 (df = 7), which is only
    # correct for n = 8. v17's paired differences and grid cells
    # have n = 4 (df = 3, t = 3.182), so their CIs were ~34.5%
    # too narrow (GPT audit of v17). The critical value now
    # follows n; n = 8 sections are unchanged (2.365).
    _T95 = {1: 12.706, 2: 4.303, 3: 3.182, 4: 2.776, 5: 2.571,
            6: 2.447, 7: 2.365, 8: 2.306, 9: 2.262, 10: 2.228,
            15: 2.131, 20: 2.086, 23: 2.069, 30: 2.042,
            31: 2.040, 40: 2.021, 60: 2.000, 120: 1.980}

    def _t95(df):
        if df in _T95:
            return _T95[df]
        if df > 120:
            return 1.960
        lower = max(d for d in _T95 if d < df)
        return _T95[lower]

    def _ci(vals):
        m = sum(vals) / len(vals)
        sd = _math.sqrt(sum((v - m) ** 2 for v in vals) / (len(vals) - 1))
        return m, sd, _t95(len(vals) - 1) * sd / _math.sqrt(len(vals))

    levels = [
        ("corr -1 (complement of h1)",
         [tuple(1 - b for b in h1)]),
        ("corr ~0 (random vectors, 8 seeds)",
         [mod1024["deterministic_vector"](f"RANDOM_THIRD_SEED_{i}")
          for i in range(n_seeds)]),
        ("corr ~0 (h1 + 50% flipped, 8 seeds)",
         [mod1024["add_noise"](h1, 0.50, seed=300 + i)
          for i in range(n_seeds)]),
        ("corr ~0.5 (h1 + 25% flipped, 8 seeds)",
         [mod1024["add_noise"](h1, 0.25, seed=400 + i)
          for i in range(n_seeds)]),
    ]
    for label, thirds in levels:
        vals = []
        for third in thirds:
            r = run_chain(mod1024, h1, sig1, "C", cyclic, "",
                          verbose=False, c_third=third)
            vals.append(r["mean_h1"])
        if len(vals) == 1:
            print(f"  {label}: {vals[0]:.3f} (single vector)")
            continue
        m, sd, half = _ci(vals)
        print(f"  {label}: mean {m:.3f} ± {half:.3f} "
              f"(SD {sd:.3f}, range {min(vals):.3f}-{max(vals):.3f})")
    r_two = run_chain(mod1024, h1, sig1, "C", cyclic, "",
                      verbose=False, c_anchor="two")
    r_h1 = run_chain(mod1024, h1, sig1, "C", cyclic, "",
                     verbose=False, c_anchor="h1")
    print(f"  2-vote mask control (single): {r_two['mean_h1']:.3f}")
    print(f"  h1 duplicated, corr 1 (single): {r_h1['mean_h1']:.3f}")
    print("  Reading: the v10 curve is a real correlation")
    print("  dependence, not a one-vector accident. The two corr ~0")
    print("  levels agree (0.786 ± 0.003 random, 0.789 ± 0.003 h1")
    print("  + 50% flipped) and both contain the v10 single values")
    print("  (~0.78); they stay clear of corr -1 (0.692) and corr")
    print("  0.5 (0.836 ± 0.003). The seed-to-seed spread is tiny")
    print("  (SD 0.003-0.004), so the plateau is stable across")
    print("  third-vector identities at fixed correlation. This is")
    print("  still a dependence on one cyclic trajectory — a")
    print("  universal curve or fitted law is NOT claimed.")

    # Factorial (v12, GPT audit of v11): manipulate corr(v3, h1)
    # AND corr(v3, sig1) separately, on TWO trajectories, and
    # report h vs h1 AND h vs sig per cell. The central question
    # is GPT's: does the third vote integrate memory with new
    # information, or merely shift the result toward one pole?
    # If h vs sig rises with corr(v3, sig), it integrates; if h
    # vs sig stays flat while h vs h1 rises with corr(v3, h1),
    # it is pole-shifting. Cells: diagonal (0,0), (0.25,0.25),
    # (0.5,0.5), plus off-diagonal (0.35,0.10) h1-leaning and
    # (0.10,0.35) sig-leaning — the best the geometry allows
    # (corr(h1, sig1) = 0.744). 8 seeds per cell per trajectory.
    print("\n--- Factorial (v12): corr(v3,h1) x corr(v3,sig), two trajectories ---")
    print(f"  geometry: corr(h1, sig1) = "
          f"{2 * chip.resonance(h1, sig1) - 1:.3f}")
    para_fn = lambda d: PARA_PHRASES[(d - 2) % len(PARA_PHRASES)]
    trajectories = [("paraphrase (same content)", para_fn),
                    ("varied topics (COMPOSE_PHRASES)", cyclic)]
    cells = [((0.00, 0.00), "diag (0,0)"),
             ((0.25, 0.25), "diag (0.25,0.25)"),
             ((0.50, 0.50), "diag (0.5,0.5)"),
             ((0.35, 0.10), "h1-leaning (0.35,0.10)"),
             ((0.10, 0.35), "sig-leaning (0.10,0.35)")]
    for traj_label, traj_fn in trajectories:
        print(f"  trajectory: {traj_label}")
        for (t1, t2), cell_label in cells:
            h1s, sigs, ach1, ach2 = [], [], [], []
            for s in range(8):
                v3, r1, r2 = build_third_vector(
                    mod1024, h1, sig1, t1, t2, seed=500 + s)
                r = run_chain(mod1024, h1, sig1, "C", traj_fn, "",
                              verbose=False, c_third=v3)
                h1s.append(r["mean_h1"])
                sigs.append(r["mean_sig"])
                ach1.append(r1)
                ach2.append(r2)
            m_h1, sd_h1, half_h1 = _ci(h1s)
            m_sig, sd_sig, half_sig = _ci(sigs)
            print(f"    {cell_label:22s} achieved "
                  f"({sum(ach1) / 8:+.2f},{sum(ach2) / 8:+.2f}): "
                  f"h vs h1 {m_h1:.3f} ± {half_h1:.3f} | "
                  f"h vs sig {m_sig:.3f} ± {half_sig:.3f}")
    print("  Reading: the factorial separates the two factors")
    print("  cleanly, on BOTH trajectories. At matched total")
    print("  correlation, the h1-leaning cell beats the sig-leaning")
    print("  cell on h vs h1 (0.902 vs 0.827 paraphrase, 0.826 vs")
    print("  0.785 varied), and the sig-leaning cell beats the")
    print("  h1-leaning cell on h vs sig (0.880 vs 0.812 paraphrase,")
    print("  0.749 vs 0.730 varied). So the plateau follows BOTH")
    print("  correlations, each on its own axis — the third vote")
    print("  pulls the result toward whichever pole it correlates")
    print("  with. Along the diagonal, h vs h1 rises (0.857 -> 0.871")
    print("  paraphrase, 0.789 -> 0.823 varied) while h vs sig stays")
    print("  flat (0.848 -> 0.854, 0.745 -> 0.739). SCOPED")
    print("  conclusion (GPT audit): in the tested regime,")
    print("  three-vote majority composition behaves predominantly")
    print("  as a pole-shifting mechanism, not as a demonstrated")
    print("  mechanism of integration of new information. The")
    print("  diagonal balances the IMPOSED correlations on the")
    print("  third vote, not necessarily the final proximities to")
    print("  the two poles. The pattern holds on both trajectories,")
    print("  so GPT's caveat (1) is answered for these two;")
    print("  absolute levels differ, the structure replicates.")
    # Static one-hop control (v13, GPT audit of v12): fix h1 and
    # ONE fixed sig_prev, build third votes with controlled
    # correlations to THOSE two vectors, run ONE dialectic hop
    # (input = sig_prev, anchor = bundling([h1, sig_prev, v3])),
    # measure the result immediately. No chain, no drift — the
    # two factors are isolated exactly.
    print("\n--- Static one-hop control (v13): fixed h1, fixed sig_prev ---")
    static_sigs = [("sig1 (ally+weapon)", sig1)]
    wv_p, sig_p = chip.extract_phrase_vectors("a friend brings danger")
    static_sigs.append(("sig2 (friend+danger)", sig_p))
    static_results = {}
    for sig_label, sig_prev in static_sigs:
        print(f"  fixed sig_prev: {sig_label}")
        for (t1, t2), cell_label in cells:
            h1s, sigs_out = [], []
            r_ins, r_mems, a_ins, a_mems = [], [], [], []
            for s in range(8):
                v3, r1, r2 = build_third_vector(
                    mod1024, h1, sig_prev, t1, t2, seed=600 + s)
                anchor = mod1024["bundling"]([h1, sig_prev, v3])
                h_out, _, _ = mod1024["run_dialectic"](
                    sig_prev, anchor, True, synthesis_step=10)
                h1s.append(mod1024["resonance"](h_out, h1))
                sigs_out.append(mod1024["resonance"](h_out, sig_prev))
                a_inp, a_mem = retention(anchor, sig_prev, h1)
                a_ins.append(a_inp)
                a_mems.append(a_mem)
                r_inp, r_mem = retention(h_out, sig_prev, h1)
                r_ins.append(r_inp)
                r_mems.append(r_mem)
            static_results[(sig_label, cell_label)] = {
                "a_in": a_ins, "a_mem": a_mems,
                "o_in": r_ins, "o_mem": r_mems}
            m_h1, _, half_h1 = _ci(h1s)
            m_sig, _, half_sig = _ci(sigs_out)
            m_ri, _, half_ri = _ci(r_ins)
            m_rm, _, half_rm = _ci(r_mems)
            m_ai, _, half_ai = _ci(a_ins)
            m_am, _, half_am = _ci(a_mems)
            print(f"    {cell_label:22s}: h vs h1 {m_h1:.3f} ± "
                  f"{half_h1:.3f} | h vs sig {m_sig:.3f} ± "
                  f"{half_sig:.3f} | anchor ret in {m_ai:.3f} ± "
                  f"{half_ai:.3f} / mem {m_am:.3f} ± {half_am:.3f} "
                  f"| output ret in {m_ri:.3f} ± {half_ri:.3f} / "
                  f"mem {m_rm:.3f} ± {half_rm:.3f}")
    print("  Reading: one hop, no chain — the off-diagonal contrast")
    print("  appears here too (sig1: 0.996/0.876 vs 0.872/1.000;")
    print("  sig2: 0.890/0.864 vs 0.794/0.960), so the two-factor")
    print("  effect is the operator's, not the chain's. The diagonal")
    print("  LEVEL is invisible in one hop when sig_prev = sig1:")
    print("  (0.25,0.25) and (0.5,0.5) give IDENTICAL outputs")
    print("  (res 1.0000) — the grid-search optimum sets v3 = 0 on")
    print("  every disagreement bit for diagonal targets, so the")
    print("  anchor drops all unique bits and only the DIRECTION")
    print("  (which pole v3 leans toward) matters. Retention: (0,0)")
    print("  keeps ~half of both poles' unique bits (0.532/0.485")
    print("  sig1, 0.651/0.343 sig2); diagonal cells keep ~0")
    print("  (0.016/0.000); h1-leaning keeps memory-only (0.956)")
    print("  and drops input-only (0.016); sig-leaning the reverse")
    print("  (1.000/0.000). In one hop, a correlated third vote is")
    print("  a consensus filter; an uncorrelated one preserves ~half")
    print("  of each pole's distinctive bits. SCOPE: this control")
    print("  eliminates the external chain, but run_dialectic still")
    print("  runs its 10 internal fields — it shows the effect in")
    print("  the operator applied in isolation, not that the whole")
    print("  change comes from the majority vote alone. The")
    print("  three-stage comparison below resolves that.")

    # Dynamic tracking (v13): v12-style chain with per-hop
    # achieved corr(v3, sig_prev) and per-hop retention, on a
    # second paraphrase set and a second varied stream
    # (aperiodic seed 43) — trajectory replication, not just
    # new vector seeds.
    print("\n--- Dynamic tracking (v13): per-hop corr(v3, sig_prev) + retention ---")
    para2_fn = lambda d: PARA_PHRASES_2[(d - 2) % len(PARA_PHRASES_2)]
    aperiodic43 = aperiodic_stream(APERIODIC_SEEDS[1])
    track_trajs = [("paraphrase set 2", para2_fn),
                   ("varied stream seed 43", aperiodic43)]
    for traj_label, traj_fn in track_trajs:
        print(f"  trajectory: {traj_label}")
        for (t1, t2), cell_label in cells:
            h1s, sigs, r_ins, r_mems, c_drifts = [], [], [], [], []
            for s in range(8):
                v3, r1, r2 = build_third_vector(
                    mod1024, h1, sig1, t1, t2, seed=700 + s)
                track = {"corr_v3_sigprev": [], "ret_inp": [],
                         "ret_mem": []}
                r = run_chain(mod1024, h1, sig1, "C", traj_fn, "",
                              verbose=False, c_third=v3, track=track)
                # Plateau depths 11..20 are indices 9..18 of the
                # per-hop lists (depths 2..20).
                h1s.append(r["mean_h1"])
                sigs.append(r["mean_sig"])
                r_ins.append(sum(track["ret_inp"][9:]) / 10)
                r_mems.append(sum(track["ret_mem"][9:]) / 10)
                drift = track["corr_v3_sigprev"][9:]
                c_drifts.append((sum(drift) / 10, min(drift),
                                 max(drift)))
            m_h1, _, half_h1 = _ci(h1s)
            m_sig, _, half_sig = _ci(sigs)
            m_ri, _, half_ri = _ci(r_ins)
            m_rm, _, half_rm = _ci(r_mems)
            d_mean = sum(d[0] for d in c_drifts) / len(c_drifts)
            d_min = min(d[1] for d in c_drifts)
            d_max = max(d[2] for d in c_drifts)
            print(f"    {cell_label:22s}: h vs h1 {m_h1:.3f} ± "
                  f"{half_h1:.3f} | h vs sig {m_sig:.3f} ± "
                  f"{half_sig:.3f} | ret in {m_ri:.3f} ± "
                  f"{half_ri:.3f} / mem {m_rm:.3f} ± {half_rm:.3f} "
                  f"| corr(v3,sig_prev) {d_mean:+.2f} "
                  f"[{d_min:+.2f},{d_max:+.2f}]")
    print("  Reading: the drift GPT flagged, quantified. On")
    print("  paraphrase set 2 the achieved corr(v3, sig_prev) is")
    print("  attenuated but ordered ((0.5,0.5) cell: +0.30 vs")
    print("  +0.45 controlled to sig1); on varied seed 43 it")
    print("  collapses toward 0 (+0.02 to +0.11) — the sig axis is")
    print("  essentially uncontrolled on varied trajectories, so")
    print("  v12's varied factorial was mostly a one-factor")
    print("  (corr to h1) experiment. Correction recorded.")
    print("  Retention: (0,0) keeps the most of BOTH poles (ret in")
    print("  0.43-0.49, mem 0.43-0.48); as corr(v3, h1) rises, ret")
    print("  input-only falls (0.18-0.26) while ret memory-only")
    print("  holds or rises (0.31-0.59); sig-leaning reverses it")
    print("  (ret in 0.40-0.45, mem 0.30). The operator trades")
    print("  unique bits between poles — it does not keep both.")
    print("  Resonance balance on the diagonal is NOT information")
    print("  preservation: (0,0) preserves more unique information")
    print("  from both poles than the diagonal does.")
    print("  LIMIT: retention is defined over exclusive bits of")
    print("  binary vectors; it does not by itself constitute a")
    print("  measure of semantic preservation.")

    # Three-stage retention (v14, GPT audit of v13): input ->
    # anchor -> output, from the static control's stored data.
    # The static test eliminates the external chain, but
    # run_dialectic still runs its 10 internal fields — this
    # comparison is what separates the majority vote from the
    # fields. If the loss is already in the anchor, the vote is
    # the mechanism; if it grows after, the fields amplify it.
    print("\n--- Three-stage retention (v14): input -> anchor -> output ---")
    for sig_label, _ in static_sigs:
        print(f"  fixed sig_prev: {sig_label}")
        for _, cell_label in cells:
            d = static_results[(sig_label, cell_label)]
            m_ai, _, h_ai = _ci(d["a_in"])
            m_am, _, h_am = _ci(d["a_mem"])
            m_oi, _, h_oi = _ci(d["o_in"])
            m_om, _, h_om = _ci(d["o_mem"])
            print(f"    {cell_label:22s}: anchor ret in {m_ai:.3f} "
                  f"± {h_ai:.3f} / mem {m_am:.3f} ± {h_am:.3f} -> "
                  f"output ret in {m_oi:.3f} ± {h_oi:.3f} / mem "
                  f"{m_om:.3f} ± {h_om:.3f}")
    print("  Reading: the loss of exclusive bits is ALREADY in the")
    print("  anchor — majority composition alone is sufficient to")
    print("  produce it. CORRECTION (GPT audit of v14): the fields")
    print("  are not spectators. On sig2 they RESTORE input-only")
    print("  bits (diagonal 0.000 -> 0.214) and REMOVE memory-only")
    print("  bits (h1-leaning 0.523 -> 0.352) — they modify")
    print("  retention in both directions. The rigorous form: the")
    print("  majority vote produces the loss before the 10 fields;")
    print("  the fields can modify its magnitude and distribution,")
    print("  but are not necessary for the phenomenon to appear.")
    print("  On sig1 they change almost nothing. Retention CIs")
    print("  (±0.000 to ±0.061) estimate variation across v3 seeds")
    print("  only — h1 and each sig_prev stay fixed — and ±0.061 is")
    print("  up to 6.1 points, not negligible in itself; the key")
    print("  contrasts exceed the CIs by an order of magnitude, so")
    print("  the conclusions are stable within this design.")

    print("\nCONCLUSION (scientific, GPT's UPDATED formulation):")
    print("  In the regimes examined, three-vector majority")
    print("  composition did not demonstrate balanced integration")
    print("  of the exclusive information of the two poles. The")
    print("  static control showed that the third vote's")
    print("  orientation changes the output's proximity to each")
    print("  pole, even without an external chain. The three-stage")
    print("  analysis demonstrated that the loss of exclusive bits")
    print("  already occurs in the formation of the anchor, before")
    print("  the application of the ten subsequent dialectical")
    print("  fields. These fields, however, can modify the")
    print("  retention observed in the final output, attenuating")
    print("  or amplifying the losses according to the")
    print("  configuration. The metrics indicated that composition")
    print("  tends to select or discard exclusive bits according")
    print("  to the orientation of the third vote. Equal imposed")
    print("  correlations on the diagonal did not correspond to")
    print("  balanced preservation of information: the zero-zero")
    print("  correlation condition preserved a larger fraction of")
    print("  the exclusive bits of both vectors. Retention here is")
    print("  defined over exclusive bits of binary vectors; it")
    print("  does not by itself constitute a measure of semantic")
    print("  preservation. This is not a proof that the")
    print("  architecture as a whole is incapable of integrating")
    print("  information — the claim is delimited to the tested")
    print("  regime, and precisely for that reason it is more")
    print("  defensible. Do not treat majority composition")
    print("  automatically as synonymous with synthesis: it can")
    print("  produce consensus by suppression of differences, not")
    print("  by integration of them. Consensus, preservation and")
    print("  integration are distinct — an explicit principle for")
    print("  auditing the TCOE Chip.")

    # Alternative composition operators (v15): can any operator
    # preserve the distinctive bits of BOTH poles without simply
    # concatenating or duplicating them? Static one-hop (anchor +
    # output retention, density, resonance to poles and to a
    # random probe) and chain (plateau, density over depths).
    print("\n--- Alternative operators (v15): OR / XOR / AND / MAJ-DIFF vs majority ---")
    rand_probe = mod1024["deterministic_vector"]("RANDOM_PROBE_V15")

    def density(v):
        return sum(v) / len(v)

    # Identity check: MAJ-DIFF must equal OR exactly.
    _or_a = compose(mod1024, h1, sig1, "OR")
    _md_a = compose(mod1024, h1, sig1, "MAJ-DIFF")
    print(f"  identity check: res(MAJ-DIFF, OR) = "
          f"{mod1024['resonance'](_md_a, _or_a):.3f} (must be 1.000)")
    ops = ["MAJ00", "OR", "XOR", "AND", "MAJ-DIFF"]
    for sig_label, sig_prev in static_sigs:
        print(f"  static, fixed sig_prev: {sig_label}")
        for op in ops:
            n_seeds = 8 if op == "MAJ00" else 1
            a_ins, a_mems, o_ins, o_mems = [], [], [], []
            d_as, d_os, r_h1s, r_sigs, r_rands = [], [], [], [], []
            for s in range(n_seeds):
                v3 = (mod1024["deterministic_vector"](
                    f"RANDOM_THIRD_SEED_{s}") if op == "MAJ00"
                    else None)
                anchor = compose(mod1024, h1, sig_prev, op, v3)
                h_out, _, _ = mod1024["run_dialectic"](
                    sig_prev, anchor, True, synthesis_step=10)
                ai, am = retention(anchor, sig_prev, h1)
                oi, om = retention(h_out, sig_prev, h1)
                a_ins.append(ai)
                a_mems.append(am)
                o_ins.append(oi)
                o_mems.append(om)
                d_as.append(density(anchor))
                d_os.append(density(h_out))
                r_h1s.append(mod1024["resonance"](h_out, h1))
                r_sigs.append(mod1024["resonance"](h_out, sig_prev))
                r_rands.append(mod1024["resonance"](h_out, rand_probe))
            if n_seeds == 1:
                print(f"    {op:8s}: anchor ret in {a_ins[0]:.3f} / "
                      f"mem {a_mems[0]:.3f} (dens {d_as[0]:.3f}) -> "
                      f"output ret in {o_ins[0]:.3f} / mem "
                      f"{o_mems[0]:.3f} (dens {d_os[0]:.3f}) | h vs "
                      f"h1 {r_h1s[0]:.3f}, h vs sig {r_sigs[0]:.3f}, "
                      f"h vs random {r_rands[0]:.3f}")
            else:
                m_ai, _, h_ai = _ci(a_ins)
                m_am, _, h_am = _ci(a_mems)
                m_oi, _, h_oi = _ci(o_ins)
                m_om, _, h_om = _ci(o_mems)
                print(f"    {op:8s}: anchor ret in {m_ai:.3f} ± "
                      f"{h_ai:.3f} / mem {m_am:.3f} ± {h_am:.3f} "
                      f"(dens {sum(d_as) / 8:.3f}) -> output ret in "
                      f"{m_oi:.3f} ± {h_oi:.3f} / mem {m_om:.3f} ± "
                      f"{h_om:.3f} (dens {sum(d_os) / 8:.3f}) | h vs "
                      f"h1 {sum(r_h1s) / 8:.3f}, h vs sig "
                      f"{sum(r_sigs) / 8:.3f}, h vs random "
                      f"{sum(r_rands) / 8:.3f}")
    print("  Chain per operator (depth 20, plateau 11-20):")
    for traj_label, traj_fn in [("paraphrase", para_fn),
                                ("varied topics", cyclic)]:
        print(f"  trajectory: {traj_label}")
        for op in ops:
            n_seeds = 8 if op == "MAJ00" else 1
            h1s, sigs, belows, dens = [], [], [], []
            r_ins, r_mems = [], []
            for s in range(n_seeds):
                v3 = (mod1024["deterministic_vector"](
                    f"RANDOM_THIRD_SEED_{s}") if op == "MAJ00"
                    else None)
                track = {"ret_inp": [], "ret_mem": []}
                r = run_chain(mod1024, h1, sig1, "C", traj_fn, "",
                              verbose=False, op=op, c_third=v3,
                              track=track)
                h1s.append(r["mean_h1"])
                sigs.append(r["mean_sig"])
                belows.append(r["below"])
                dens.append([density(r["states"][d])
                             for d in (2, 5, 10, 20)])
                r_ins.append(sum(track["ret_inp"][9:]) / 10)
                r_mems.append(sum(track["ret_mem"][9:]) / 10)
            if n_seeds == 1:
                print(f"    {op:8s}: h vs h1 {h1s[0]:.3f}, h vs sig "
                      f"{sigs[0]:.3f}, below-thr {belows[0]}/19, "
                      f"ret in {r_ins[0]:.3f} / mem {r_mems[0]:.3f}, "
                      f"density d2/d5/d10/d20 "
                      f"{'/'.join(f'{x:.2f}' for x in dens[0])}")
            else:
                m_h1, _, half_h1 = _ci(h1s)
                m_sig, _, half_sig = _ci(sigs)
                m_ri, _, half_ri = _ci(r_ins)
                m_rm, _, half_rm = _ci(r_mems)
                d_mean = [sum(d[i] for d in dens) / 8 for i in range(4)]
                print(f"    {op:8s}: h vs h1 {m_h1:.3f} ± {half_h1:.3f}, "
                      f"h vs sig {m_sig:.3f} ± {half_sig:.3f}, "
                      f"below-thr {sum(belows) / 8:.1f}/19, ret in "
                      f"{m_ri:.3f} ± {half_ri:.3f} / mem {m_rm:.3f} "
                      f"± {half_rm:.3f}, density d2/d5/d10/d20 "
                      f"{'/'.join(f'{x:.2f}' for x in d_mean)}")
    print("  Depth-50 density check (varied topics, OR vs MAJ00):")
    for op in ["OR", "MAJ00"]:
        v3 = mod1024["deterministic_vector"]("RANDOM_THIRD_SEED_0")
        r = run_chain(mod1024, h1, sig1, "C", cyclic, "",
                      verbose=False, op=op,
                      c_third=v3 if op == "MAJ00" else None,
                      depth_max=50, plateau_lo=41)
        d50 = [density(r["states"][d]) for d in (20, 35, 50)]
        print(f"    {op:8s}: h vs h1 {r['mean_h1']:.3f}, h vs sig "
              f"{r['mean_sig']:.3f}, density d20/d35/d50 "
              f"{'/'.join(f'{x:.2f}' for x in d50)}")
    print("  Reading: OR dominates the measured axes. Statically it")
    print("  keeps every distinctive bit (anchor ret 1.000/1.000)")
    print("  and the output keeps input-only 1.000, memory-only")
    print("  0.941 (sig1); in the chain it beats MAJ00 on retention")
    print("  too (+0.22/+0.23 paraphrase, +0.14/+0.12 varied). The")
    print("  plateau resonance advantage is SMALL (0.861/0.852 vs")
    print("  0.853/0.851 — the h vs sig gap is 0.001) and is not")
    print("  claimed as statistical superiority; the expressive")
    print("  advantage is retention. Density is stable (0.52-0.57,")
    print("  no saturation at depth 50) and there is no spurious")
    print("  resonance with random (0.48). CORRECTION (GPT audit of")
    print("  v15): the code imposes NO explicit density bound — the")
    print("  stable output density is an OBSERVED result across the")
    print("  sampled depths, not a demonstrated containment")
    print("  mechanism. The predicted saturation did NOT happen:")
    print("  the poles are correlated (0.744), so the union is only")
    print("  0.558 dense. XOR keeps the distinctive bits too but")
    print("  drops the shared 1-bits, so it loses the lemma (h vs")
    print("  h1 0.663/0.597). AND is pure consensus (ret 0,")
    print("  resonance high). MAJ-DIFF = OR exactly, static and")
    print("  chain. MAJ00 is the density-stable middle (ret")
    print("  ~0.5/0.5, density ~0.5) — but on THESE trajectories OR")
    print("  is better on every measured axis. Note: MAJ00 uses 8")
    print("  random third votes; OR/XOR/AND/MAJ-DIFF are")
    print("  deterministic — MAJ00's CIs represent third-vote")
    print("  variation only. Provenance: OR preserves the union of")
    print("  binary FEATURES, not their provenance — after the union")
    print("  you cannot tell whether a bit came from memory, input,")
    print("  or both. Preservation of features, not demonstrated")
    print("  semantic integration. Caveats: measured at depth 20")
    print("  (depth-50 check on varied topics only, one trajectory,")
    print("  no proof of asymptotic stability); OR as the field-10")
    print("  anchor is a DESIGN DECISION — production does not chain")
    print("  synthesis, and applying it needs approval. The")
    print("  trade-off is not gone: OR's advantage holds because")
    print("  the poles overlap; for nearly orthogonal (approximately")
    print("  independent and balanced) poles the union would be")
    print("  ~0.75 dense and the saturation question reopens.")

    # Factorial of pole overlap (v16, GPT's proposal after v15):
    # does OR stay a good composition rule when the poles stop
    # overlapping? Four correlation levels between h1 and sig,
    # OR vs MAJ00, static + paraphrase chain, 8 seeds per cell.
    print("\n--- Overlap factorial (v16): OR vs MAJ00 across pole correlation ---")
    levels = [("high positive", 0.00), ("moderate", 0.25),
              ("near zero", 0.50), ("negative", 0.75)]
    print("  Static (fixed sig_prev, 8 seeds):")
    for lvl, (label, frac) in enumerate(levels):
        print(f"  level: {label} (flip {frac:.2f})")
        for op in ["OR", "MAJ00"]:
            corrs, a_ds, o_ds = [], [], []
            a_ins, a_mems, o_ins, o_mems = [], [], [], []
            r_h1s, r_sigs, r_rands = [], [], []
            for s in range(8):
                sig_lvl = flip_bits(sig1, frac, 9000 + s)
                v3 = (mod1024["deterministic_vector"](
                    f"RANDOM_THIRD_SEED_{s}") if op == "MAJ00"
                    else None)
                anchor = compose(mod1024, h1, sig_lvl, op, v3)
                h_out, _, _ = mod1024["run_dialectic"](
                    sig_lvl, anchor, True, synthesis_step=10)
                corrs.append(2 * mod1024["resonance"](sig_lvl, h1) - 1)
                a_ds.append(density(anchor))
                o_ds.append(density(h_out))
                ai, am = retention(anchor, sig_lvl, h1)
                oi, om = retention(h_out, sig_lvl, h1)
                a_ins.append(ai)
                a_mems.append(am)
                o_ins.append(oi)
                o_mems.append(om)
                r_h1s.append(mod1024["resonance"](h_out, h1))
                r_sigs.append(mod1024["resonance"](h_out, sig_lvl))
                r_rands.append(mod1024["resonance"](h_out, rand_probe))
            m_c, _, h_c = _ci(corrs)
            m_ai, _, h_ai = _ci(a_ins)
            m_am, _, h_am = _ci(a_mems)
            m_oi, _, h_oi = _ci(o_ins)
            m_om, _, h_om = _ci(o_mems)
            print(f"    {op:8s}: achieved corr {m_c:+.3f} ± {h_c:.3f} | "
                  f"anchor dens {sum(a_ds) / 8:.3f} -> output dens "
                  f"{sum(o_ds) / 8:.3f} | anchor ret in "
                  f"{m_ai:.3f} ± {h_ai:.3f} / mem {m_am:.3f} ± "
                  f"{h_am:.3f} -> output ret in {m_oi:.3f} ± "
                  f"{h_oi:.3f} / mem {m_om:.3f} ± {h_om:.3f} | h vs "
                  f"h1 {sum(r_h1s) / 8:.3f}, h vs sig "
                  f"{sum(r_sigs) / 8:.3f}, h vs random "
                  f"{sum(r_rands) / 8:.3f}")
    print("  Chain (paraphrase, depth 20, plateau 11-20, 8 seeds):")
    for lvl, (label, frac) in enumerate(levels):
        print(f"  level: {label} (flip {frac:.2f})")
        for op in ["OR", "MAJ00"]:
            h1s, sigs, belows, dens = [], [], [], []
            r_ins, r_mems = [], []
            for s in range(8):
                v3 = (mod1024["deterministic_vector"](
                    f"RANDOM_THIRD_SEED_{s}") if op == "MAJ00"
                    else None)
                sig_fn = make_flipped_sig_fn(
                    mod1024, h1, sig1, frac, 7000 + lvl * 100 + s * 10)
                track = {"ret_inp": [], "ret_mem": []}
                r = run_chain(mod1024, h1, sig1, "C", para_fn, "",
                              verbose=False, op=op, c_third=v3,
                              track=track, sig_fn=sig_fn)
                h1s.append(r["mean_h1"])
                sigs.append(r["mean_sig"])
                belows.append(r["below"])
                dens.append([density(r["states"][d])
                             for d in (2, 5, 10, 20)])
                r_ins.append(sum(track["ret_inp"][9:]) / 10)
                r_mems.append(sum(track["ret_mem"][9:]) / 10)
            m_h1, _, half_h1 = _ci(h1s)
            m_sig, _, half_sig = _ci(sigs)
            m_ri, _, half_ri = _ci(r_ins)
            m_rm, _, half_rm = _ci(r_mems)
            d_mean = [sum(d[i] for d in dens) / 8 for i in range(4)]
            print(f"    {op:8s}: h vs h1 {m_h1:.3f} ± {half_h1:.3f}, "
                  f"h vs sig {m_sig:.3f} ± {half_sig:.3f}, below-thr "
                  f"{sum(belows) / 8:.1f}/19, ret in {m_ri:.3f} ± "
                  f"{half_ri:.3f} / mem {m_rm:.3f} ± {half_rm:.3f}, "
                  f"density d2/d5/d10/d20 "
                  f"{'/'.join(f'{x:.2f}' for x in d_mean)}")
    print("  Reading (CORRECTED, GPT audit of v16): OR's retention")
    print("  advantage survives across the four FLIP CONDITIONS —")
    print("  chain input +0.22/+0.15/+0.18/+0.23, memory +0.23/")
    print("  +0.14/+0.14/+0.17 from high positive to negative —")
    print("  and the density cost stays bounded: the chain's")
    print("  density rises 0.53 -> 0.65 as the flip fraction grows,")
    print("  no saturation observed at the sampled depths (2, 5, 10,")
    print("  20), below-threshold 0/19 at every level, h vs random")
    print("  0.48-0.51 everywhere. The flip law holds in the STATIC")
    print("  procedure (achieved corr +0.744/+0.376/+0.003/-0.369)")
    print("  and the union density accompanies (3-c)/4 (0.558/0.655/")
    print("  0.750/0.841 anchor, compressed to 0.554/0.601/0.642/")
    print("  0.679 by the dialectic). The achieved per-hop")
    print("  correlation in the CHAIN was NOT instrumented in v16 —")
    print("  v17 fixes that. The lemma fidelity degrades with the")
    print("  flip level for BOTH operators alike (h vs h1 0.861 ->")
    print("  0.564 OR, 0.853 -> 0.578 MAJ00): when the input is")
    print("  anticorrelated with the lemma, no composition rule")
    print("  keeps the lemma close — that is a property of the")
    print("  input, not of the operator. Precise form: lemma")
    print("  proximity decreases for both while input proximity")
    print("  stays above the operational threshold used in the test")
    print("  — the system can track the input without staying close")
    print("  to the original reference. The 0.578 threshold applies")
    print("  to res(h, sig), not to res(h, h1), so no 'recognition")
    print("  problem' classification is made here. The domain where")
    print("  OR stops being good was NOT found in this factorial;")
    print("  the cost appears as a modest density rise and a tiny")
    print("  h-vs-h1 deficit at low flip levels (0.004-0.014), not")
    print("  as instability. OR is not only a solution for")
    print("  positively overlapping poles. Limit: one trajectory")
    print("  (paraphrase) and one lemma (h1); the varied-trajectory")
    print("  replication and the second lemma are v17.")

    # Cross-replication (v17, GPT's proposal after v16):
    # instrument the achieved correlation, vary the trajectory
    # and the lemma, report paired OR-MAJ00 differences, and
    # probe saturation at depth 50 with a predefined criterion.
    print("\n--- Cross-replication (v17): instrumented corr, 2 lemmas, paired diffs ---")
    wv2, sig2 = chip.extract_phrase_vectors("a friend brings danger")
    h2, _, _ = chip.run_dialectic(
        sig2, chip.BASE_CORE["ALLY"], True, synthesis_step=10)
    print(f"  h2 = synthesis of sig2, h2 vs ALLY "
          f"{chip.resonance(h2, chip.BASE_CORE['ALLY']):.3f}, "
          f"corr(h2, sig1) {2 * chip.resonance(h2, sig1) - 1:+.3f}, "
          f"corr(h2, sig2) {2 * chip.resonance(h2, sig2) - 1:+.3f}, "
          f"corr(h1, h2) {2 * chip.resonance(h1, h2) - 1:+.3f}")
    lemmas = [("h1 (ally+weapon)", h1, sig1),
              ("h2 (friend+danger)", h2, sig2)]
    trajs = [("paraphrase", para_fn, PARA_PHRASES),
             ("varied topics", cyclic, COMPOSE_PHRASES)]
    for li, (lem_label, h_lem, sig_lem) in enumerate(lemmas):
        for lvl, (fl_label, frac) in enumerate(levels):
            for ti, (tr_label, tr_fn, tr_phrases) in enumerate(trajs):
                # Matched inputs: the same sig_fn seed base for
                # both operators, so the paired difference is
                # per-seed on identical inputs.
                per_seed = {"OR": [], "MAJ00": []}
                for s in range(4):
                    base = 11000 + li * 10000 + lvl * 1000 + ti * 100 + s * 10
                    sig_fn = make_flipped_sig_fn(
                        mod1024, h_lem, sig_lem, frac, base, tr_phrases)
                    for op in ["OR", "MAJ00"]:
                        v3 = (mod1024["deterministic_vector"](
                            f"RANDOM_THIRD_SEED_{s}") if op == "MAJ00"
                            else None)
                        track = {"ret_inp": [], "ret_mem": [],
                                 "corr_h1_sig": [], "corr_h1_sigprev": []}
                        r = run_chain(mod1024, h_lem, sig_lem, "C",
                                      tr_fn, "", verbose=False, op=op,
                                      c_third=v3, track=track,
                                      sig_fn=sig_fn)
                        per_seed[op].append({
                            "h1": r["mean_h1"], "sig": r["mean_sig"],
                            "below": r["below"],
                            "ri": sum(track["ret_inp"][9:]) / 10,
                            "rm": sum(track["ret_mem"][9:]) / 10,
                            "corr": sum(track["corr_h1_sig"][9:]) / 10,
                            "corr_prev": sum(
                                track["corr_h1_sigprev"][9:]) / 10,
                            "dens": [density(r["states"][d])
                                     for d in (2, 5, 10, 20)],
                        })
                print(f"  {lem_label}, {fl_label} (flip {frac:.2f}), "
                      f"{tr_label}:")
                for op in ["OR", "MAJ00"]:
                    rows = per_seed[op]
                    m_h1, _, h_h1 = _ci([x["h1"] for x in rows])
                    m_sig, _, h_sig = _ci([x["sig"] for x in rows])
                    m_ri, _, h_ri = _ci([x["ri"] for x in rows])
                    m_rm, _, h_rm = _ci([x["rm"] for x in rows])
                    m_c, _, h_c = _ci([x["corr"] for x in rows])
                    m_cp, _, h_cp = _ci([x["corr_prev"] for x in rows])
                    d_mean = [sum(x["dens"][i] for x in rows) / 4
                              for i in range(4)]
                    print(f"    {op:8s}: achieved corr(h,sig) "
                          f"{m_c:+.3f} ± {h_c:.3f}, corr(h,sig_prev) "
                          f"{m_cp:+.3f} ± {h_cp:.3f} | h vs h "
                          f"{m_h1:.3f} ± {h_h1:.3f}, h vs sig "
                          f"{m_sig:.3f} ± {h_sig:.3f}, below-thr "
                          f"{sum(x['below'] for x in rows) / 4:.1f}/19, "
                          f"ret in {m_ri:.3f} ± {h_ri:.3f} / mem "
                          f"{m_rm:.3f} ± {h_rm:.3f}, density "
                          f"d2/d5/d10/d20 "
                          f"{'/'.join(f'{x:.2f}' for x in d_mean)}")
                # Paired differences OR - MAJ00, per seed.
                for key, label in [("ri", "ret in"), ("rm", "ret mem"),
                                   ("h1", "h vs h"),
                                   ("sig", "h vs sig")]:
                    diffs = [a[key] - b[key] for a, b in zip(
                        per_seed["OR"], per_seed["MAJ00"])]
                    m_d, sd_d, h_d = _ci(diffs)
                    print(f"    paired OR-MAJ00 {label}: {m_d:+.3f} "
                          f"± {h_d:.3f} (SD {sd_d:.3f}, n=4)")
    print("  Depth-50 saturation probe (negative flip 0.75, h1):")
    print("  saturation criterion (predefined): plateau (41-50) "
          "mean output density >= 0.85 OR plateau mean res(h, "
          "random probe) >= 0.578.")
    for ti, (tr_label, tr_fn, tr_phrases) in enumerate(trajs):
        for op in ["OR", "MAJ00"]:
            dens_all, r_rands, r_ins, r_mems = [], [], [], []
            for s in range(2):
                base = 21000 + ti * 100 + s * 10
                sig_fn = make_flipped_sig_fn(
                    mod1024, h1, sig1, 0.75, base, tr_phrases)
                v3 = (mod1024["deterministic_vector"](
                    f"RANDOM_THIRD_SEED_{s}") if op == "MAJ00" else None)
                track = {"ret_inp": [], "ret_mem": []}
                r = run_chain(mod1024, h1, sig1, "C", tr_fn, "",
                              verbose=False, op=op, c_third=v3,
                              track=track, sig_fn=sig_fn,
                              depth_max=50, plateau_lo=41)
                dens_all.append([density(r["states"][d])
                                 for d in range(2, 51)])
                r_rands.append(sum(
                    mod1024["resonance"](r["states"][d], rand_probe)
                    for d in range(41, 51)) / 10)
                r_ins.append(sum(track["ret_inp"][40:]) / 10)
                r_mems.append(sum(track["ret_mem"][40:]) / 10)
            d_mean = [sum(d[i] for d in dens_all) / 2
                      for i in range(49)]
            d_plat = sum(d_mean[39:]) / 10
            sat = d_plat >= 0.85 or sum(r_rands) / 2 >= 0.578
            print(f"    {tr_label}, {op:8s}: density d2/d10/d20/d30/"
                  f"d40/d50 {d_mean[0]:.2f}/{d_mean[8]:.2f}/"
                  f"{d_mean[18]:.2f}/{d_mean[28]:.2f}/{d_mean[38]:.2f}/"
                  f"{d_mean[48]:.2f}, plateau dens {d_plat:.3f}, "
                  f"plateau h vs random {sum(r_rands) / 2:.3f}, "
                  f"plateau ret in {sum(r_ins) / 2:.3f} / mem "
                  f"{sum(r_mems) / 2:.3f}, saturation: "
                  f"{'YES' if sat else 'NO'}")
    print("  Reading: the cross-replication GENERALIZES the OR")
    print("  advantage. The paired differences are decisive: ret")
    print("  in +0.139 to +0.222 and ret mem +0.119 to +0.231")
    print("  across all 16 cells (2 lemmas x 2 trajectories x 4")
    print("  flip levels), and EVERY one of the 32 paired")
    print("  retention CIs excludes zero. On resonance OR is")
    print("  essentially tied: h vs h paired diffs -0.017 to")
    print("  +0.007 (slightly negative at low flip levels), h vs")
    print("  sig +0.001 to +0.020. The three properties are now")
    print("  separated experimentally: OR preserves more, tracks")
    print("  the input slightly better, and does NOT keep the lemma")
    print("  closer. The instrumented achieved corr confirms GPT's")
    print("  v16 catch: the chain's corr is lower than the static")
    print("  sig1 values (paraphrase base ~0.525, varied ~0.25),")
    print("  and the flip law holds per hop. The depth-50 probe")
    print("  answers saturation against the predefined criterion:")
    print("  NO, in both trajectories (plateau density 0.655 /")
    print("  0.630, h vs random 0.522 / 0.515), density flat from")
    print("  depth 2 to 50. Limits: 4 seeds per cell (paired CIs")
    print("  with df=3); both lemmas are in the ALLY family")
    print("  (corr(h1, h2) +0.801) — a lemma from another root")
    print("  family is still open.")

    # Third lemma from another semantic family + per-step
    # flip-law error + corrected CIs (v18, GPT audit of v17).
    print("\n--- Third lemma + flip-law error (v18) ---")
    wv3, sig_cat = chip.extract_phrase_vectors("a cat sleeping on the wall")
    h3, _, _ = chip.run_dialectic(
        sig_cat, chip.BASE_CORE["CATTINESS"], True, synthesis_step=10)
    print(f"  h3 = synthesis of sig_cat, h3 vs CATTINESS "
          f"{chip.resonance(h3, chip.BASE_CORE['CATTINESS']):.3f}, "
          f"corr(h3, sig_cat) "
          f"{2 * chip.resonance(h3, sig_cat) - 1:+.3f}, corr(h1, h3) "
          f"{2 * chip.resonance(h1, h3) - 1:+.3f}, corr(h2, h3) "
          f"{2 * chip.resonance(h2, h3) - 1:+.3f}")
    cat_fn = lambda d: CAT_PHRASES[(d - 2) % len(CAT_PHRASES)]
    lemmas_v18 = [
        ("h1 (ally+weapon)", h1, sig1,
         [("paraphrase", para_fn, PARA_PHRASES),
          ("varied topics", cyclic, COMPOSE_PHRASES)]),
        ("h2 (friend+danger)", h2, sig2,
         [("paraphrase", para_fn, PARA_PHRASES),
          ("varied topics", cyclic, COMPOSE_PHRASES)]),
        ("h3 (cat)", h3, sig_cat,
         [("cat paraphrase", cat_fn, CAT_PHRASES),
          ("varied topics", cyclic, COMPOSE_PHRASES)]),
    ]
    all_eps = []
    for li, (lem_label, h_lem, sig_lem, trajs_lem) in enumerate(lemmas_v18):
        for lvl, (fl_label, frac) in enumerate(levels):
            for ti, (tr_label, tr_fn, tr_phrases) in enumerate(trajs_lem):
                per_seed = {"OR": [], "MAJ00": []}
                eps_cell = []
                for s in range(4):
                    base = 31000 + li * 10000 + lvl * 1000 + ti * 100 + s * 10
                    sig_fn = make_flipped_sig_fn(
                        mod1024, h_lem, sig_lem, frac, base, tr_phrases)
                    for op in ["OR", "MAJ00"]:
                        v3 = (mod1024["deterministic_vector"](
                            f"RANDOM_THIRD_SEED_{s}") if op == "MAJ00"
                            else None)
                        track = {"ret_inp": [], "ret_mem": [],
                                 "corr_h1_sig": [], "corr_h1_sigprev": []}
                        r = run_chain(mod1024, h_lem, sig_lem, "C",
                                      tr_fn, "", verbose=False, op=op,
                                      c_third=v3, track=track,
                                      sig_fn=sig_fn)
                        per_seed[op].append({
                            "h1": r["mean_h1"], "sig": r["mean_sig"],
                            "below": r["below"],
                            "ri": sum(track["ret_inp"][9:]) / 10,
                            "rm": sum(track["ret_mem"][9:]) / 10,
                            "corr": sum(track["corr_h1_sig"][9:]) / 10,
                            "corr_prev": sum(
                                track["corr_h1_sigprev"][9:]) / 10,
                            "dens": [density(r["states"][d])
                                     for d in (2, 5, 10, 20)],
                        })
                        if op == "OR":
                            # Flip-law error per plateau step:
                            # eps_t = observed corr - (1-2f) x
                            # original (unflipped) corr at that depth.
                            for d in range(11, 21):
                                phrase = tr_phrases[(d - 2) % len(tr_phrases)]
                                _, sig_orig = mod1024["extract_phrase_vectors"](phrase)
                                c0 = 2 * mod1024["resonance"](
                                    h_lem, sig_orig) - 1
                                eps_cell.append(
                                    track["corr_h1_sig"][d - 2]
                                    - (1 - 2 * frac) * c0)
                m_eps = sum(eps_cell) / len(eps_cell)
                m_abs = sum(abs(e) for e in eps_cell) / len(eps_cell)
                max_abs = max(abs(e) for e in eps_cell)
                all_eps.append((lem_label, fl_label, tr_label,
                                m_eps, m_abs, max_abs))
                print(f"  {lem_label}, {fl_label} (flip {frac:.2f}), "
                      f"{tr_label}:")
                for op in ["OR", "MAJ00"]:
                    rows = per_seed[op]
                    m_h1, _, h_h1 = _ci([x["h1"] for x in rows])
                    m_sig, _, h_sig = _ci([x["sig"] for x in rows])
                    m_ri, _, h_ri = _ci([x["ri"] for x in rows])
                    m_rm, _, h_rm = _ci([x["rm"] for x in rows])
                    m_c, _, h_c = _ci([x["corr"] for x in rows])
                    m_cp, _, h_cp = _ci([x["corr_prev"] for x in rows])
                    d_mean = [sum(x["dens"][i] for x in rows) / 4
                              for i in range(4)]
                    print(f"    {op:8s}: achieved corr(h,sig) "
                          f"{m_c:+.3f} ± {h_c:.3f}, corr(h,sig_prev) "
                          f"{m_cp:+.3f} ± {h_cp:.3f} | h vs h "
                          f"{m_h1:.3f} ± {h_h1:.3f}, h vs sig "
                          f"{m_sig:.3f} ± {h_sig:.3f}, below-thr "
                          f"{sum(x['below'] for x in rows) / 4:.1f}/19, "
                          f"ret in {m_ri:.3f} ± {h_ri:.3f} / mem "
                          f"{m_rm:.3f} ± {h_rm:.3f}, density "
                          f"d2/d5/d10/d20 "
                          f"{'/'.join(f'{x:.2f}' for x in d_mean)}")
                for key, label in [("ri", "ret in"), ("rm", "ret mem"),
                                   ("h1", "h vs h"),
                                   ("sig", "h vs sig")]:
                    diffs = [a[key] - b[key] for a, b in zip(
                        per_seed["OR"], per_seed["MAJ00"])]
                    m_d, sd_d, h_d = _ci(diffs)
                    print(f"    paired OR-MAJ00 {label}: {m_d:+.3f} "
                          f"± {h_d:.3f} (SD {sd_d:.3f}, n=4, df=3)")
                print(f"    flip-law error: mean eps {m_eps:+.4f}, "
                      f"mean |eps| {m_abs:.4f}, max |eps| {max_abs:.4f} "
                      f"(n={len(eps_cell)} plateau steps)")
    print("  Flip-law error summary (mean |eps| per cell):")
    for lem_label, fl_label, tr_label, m_eps, m_abs, max_abs in all_eps:
        print(f"    {lem_label}, {fl_label}, {tr_label}: "
              f"mean |eps| {m_abs:.4f}, max {max_abs:.4f}")
    print("  Reading: v18 tests the OR advantage on a lemma from")
    print("  another root family (CATTINESS, corr(h1, h3) +0.041)")
    print("  and measures the flip law step by step instead of")
    print("  only in aggregate. The corrected CIs (df = 3 for n =")
    print("  4) are ~34.5% wider than v17's — and ALL 32 v17")
    print("  paired retention CIs still exclude zero (smallest")
    print("  lower bound +0.108). On h3 the advantage holds too:")
    print("  paired ret in +0.104 to +0.201, ret mem +0.085 to")
    print("  +0.156, all 16 excluding zero — slightly smaller than")
    print("  h1/h2 but clearly positive. Total: 48 paired")
    print("  retention CIs, all excluding zero. The flip law shows")
    print("  good mean agreement per step: mean |eps| 0.013-0.025,")
    print("  mean eps -0.009 to +0.005 (no bias), but with local")
    print("  deviations worth characterizing (max |eps| up to")
    print("  0.084) — not every step within a fixed 0.031 margin.")
    print("  Multiplicity: the paired intervals are individual 95%")
    print("  intervals without family-wise correction; the evidence")
    print("  is the consistent direction across structural")
    print("  replications, not N independent confirmations.")

    # Functional specialization (v19, GPT's proposal after v18):
    # three independent objectives, four operators on the same
    # inputs and seeds, then sequential composition.
    print("\n--- Functional specialization (v19): OR / AND / XOR / MAJ00 x 3 objectives ---")
    ops_v19 = ["OR", "AND", "XOR", "MAJ00"]
    matrix = {op: {"ri": [], "rm": [], "rs": [], "h1": [],
                   "sig": [], "dens": []} for op in ops_v19}
    wins = {op: {"ri": 0, "rm": 0, "rs": 0, "h1": 0, "sig": 0}
            for op in ops_v19}
    h1_store = {}
    v19_rows = {}  # (li, lvl, ti, op, s) -> per-seed row, for v20 paired tests
    for li, (lem_label, h_lem, sig_lem, trajs_lem) in enumerate(lemmas_v18):
        for lvl, (fl_label, frac) in enumerate(levels):
            for ti, (tr_label, tr_fn, tr_phrases) in enumerate(trajs_lem):
                cell = {op: [] for op in ops_v19}
                for s in range(4):
                    base = 41000 + li * 10000 + lvl * 1000 + ti * 100 + s * 10
                    sig_fn = make_flipped_sig_fn(
                        mod1024, h_lem, sig_lem, frac, base, tr_phrases)
                    for op in ops_v19:
                        v3 = (mod1024["deterministic_vector"](
                            f"RANDOM_THIRD_SEED_{s}") if op == "MAJ00"
                            else None)
                        track = {"ret_inp": [], "ret_mem": [],
                                 "corr_h1_sig": [], "corr_h1_sigprev": []}
                        r = run_chain(mod1024, h_lem, sig_lem, "C",
                                      tr_fn, "", verbose=False, op=op,
                                      c_third=v3, track=track,
                                      sig_fn=sig_fn)
                        row = {
                            "h1": r["mean_h1"], "sig": r["mean_sig"],
                            "below": r["below"],
                            "ri": sum(track["ret_inp"][9:]) / 10,
                            "rm": sum(track["ret_mem"][9:]) / 10,
                            "rs": sum(track["ret_shared"][9:]) / 10,
                            "dens": sum(density(r["states"][d])
                                       for d in (2, 5, 10, 20)) / 4,
                        }
                        cell[op].append(row)
                        v19_rows[(li, lvl, ti, op, s)] = row
                        if li == 0:
                            h1_store[(lvl, ti, op, s)] = row
                for op in ops_v19:
                    rows = cell[op]
                    for key in ["ri", "rm", "rs", "h1", "sig", "dens"]:
                        matrix[op][key].append(
                            sum(x[key] for x in rows) / 4)
                for key in ["ri", "rm", "rs", "h1", "sig"]:
                    best = max(ops_v19,
                               key=lambda o: sum(x[key] for x in cell[o]) / 4)
                    wins[best][key] += 1
    print("  Performance matrix (mean ± 95% CI over 24 cell means, "
          "n=24, df=23):")
    print("  operator | ret in | ret mem | shared | h vs lemma | "
          "h vs sig | density")
    for op in ops_v19:
        vals = []
        for key in ["ri", "rm", "rs", "h1", "sig", "dens"]:
            m, _, h = _ci(matrix[op][key])
            vals.append(f"{m:.3f} ± {h:.3f}")
        print(f"    {op:8s}: {' | '.join(vals)}")
    print("  Cell wins (of 24 cells, best cell mean per objective):")
    for op in ops_v19:
        print(f"    {op:8s}: ret in {wins[op]['ri']}/24, ret mem "
              f"{wins[op]['rm']}/24, shared {wins[op]['rs']}/24, "
              f"h vs h {wins[op]['h1']}/24, h vs sig "
              f"{wins[op]['sig']}/24")
    print("  Sequential composition (h1 only, 4 levels x 2 traj x "
          "4 seeds, paired vs isolated on the same inputs):")
    seqs = {
        "SEQ-ALT (OR/MAJ00 alternate)":
            lambda d, h, s, l, c: "OR" if d % 2 == 0 else "MAJ00",
        "SEQ-HALF (OR then MAJ00)":
            lambda d, h, s, l, c: "OR" if d <= 11 else "MAJ00",
    }
    for seq_label, seq_fn in seqs.items():
        agg = {"ri": [], "rm": [], "rs": [], "h1": [], "sig": [],
               "dens": []}
        d_or = {"ri": [], "rm": [], "rs": [], "h1": [], "sig": [],
                "dens": []}
        d_maj = {"ri": [], "rm": [], "rs": [], "h1": [], "sig": [],
                 "dens": []}
        for lvl, (fl_label, frac) in enumerate(levels):
            for ti, (tr_label, tr_fn, tr_phrases) in enumerate(trajs):
                for s in range(4):
                    base = 41000 + lvl * 1000 + ti * 100 + s * 10
                    sig_fn = make_flipped_sig_fn(
                        mod1024, h1, sig1, frac, base, tr_phrases)
                    v3 = mod1024["deterministic_vector"](
                        f"RANDOM_THIRD_SEED_{s}")
                    track = {"ret_inp": [], "ret_mem": [],
                             "corr_h1_sig": [], "corr_h1_sigprev": []}
                    r = run_chain(mod1024, h1, sig1, "C", tr_fn, "",
                                  verbose=False, c_third=v3, track=track,
                                  sig_fn=sig_fn, op_fn=seq_fn)
                    row = {
                        "h1": r["mean_h1"], "sig": r["mean_sig"],
                        "ri": sum(track["ret_inp"][9:]) / 10,
                        "rm": sum(track["ret_mem"][9:]) / 10,
                        "rs": sum(track["ret_shared"][9:]) / 10,
                        "dens": sum(density(r["states"][d])
                                   for d in (2, 5, 10, 20)) / 4,
                    }
                    for key in agg:
                        agg[key].append(row[key])
                        d_or[key].append(
                            row[key] - h1_store[(lvl, ti, "OR", s)][key])
                        d_maj[key].append(
                            row[key] - h1_store[(lvl, ti, "MAJ00", s)][key])
        print(f"    {seq_label}:")
        vals = []
        for key in ["ri", "rm", "rs", "h1", "sig", "dens"]:
            m, _, h = _ci(agg[key])
            vals.append(f"{m:.3f} ± {h:.3f}")
        print(f"      mean over 32 runs: {' | '.join(vals)}")
        for ref, diffs in [("vs OR", d_or), ("vs MAJ00", d_maj)]:
            parts = []
            for key in ["ri", "rm", "rs", "h1", "sig", "dens"]:
                m, _, h = _ci(diffs[key])
                parts.append(f"{key} {m:+.3f} ± {h:.3f}")
            print(f"      paired {ref}: {', '.join(parts)}")
    print("  Reading (measured): the division is PARTIAL, not")
    print("  one-operator-per-function. OR wins retention (ret")
    print("  in 0.664, ret mem 0.561, 21-24/24 cells) AND shared")
    print("  consensus (1.000 ± 0.000, 24/24 cells) — the AND")
    print("  prediction is refuted (AND shared 0.764, worst of")
    print("  the three non-XOR operators). OR's shared 1.000 is")
    print("  structural: the union is a superset of h1, and")
    print("  field 10's majority (window, anchor=1, origin=1)")
    print("  locks shared bits in every hop. Proximity does NOT")
    print("  separate OR/AND/MAJ00 (h vs h1 0.697-0.706, CIs")
    print("  overlapping); AND's 15/24 cell wins are by a hair.")
    print("  XOR is clearly worst on lemma proximity (0.547)")
    print("  and shared (0.684), but ties OR on input retention")
    print("  (0.661) and wins h vs sig in 10/24 cells. The")
    print("  sequences INTERPOLATE between OR and MAJ00 on")
    print("  every objective (SEQ-ALT paired vs OR: ret in")
    print("  -0.086; vs MAJ00: +0.093; h vs h1 +0.002,")
    print("  negligible) — neither dominates any isolated")
    print("  operator. So: OR dominates preservation +")
    print("  consensus, proximity is operator-independent")
    print("  (except XOR), and sequencing is a middle ground,")
    print("  not a domination.")

    # Field-10 control + paired proximity + adaptive (v20):
    print("\n--- Field-10 control + paired proximity + adaptive (v20) ---")
    print("  TEST 1: field-10 control — same matrix as v19, field 10")
    print("  replaced by the window bundle alone (no anchor, no")
    print("  origin vote). Paired vs v19 on the same inputs/seeds.")
    no_lock = {op: {"ri": [], "rm": [], "rs": [], "h1": [],
                    "sig": [], "dens": []} for op in ops_v19}
    d_lock = {op: {"ri": [], "rm": [], "rs": [], "h1": [],
                   "sig": [], "dens": []} for op in ops_v19}
    no_lock_rows = {}  # (li, lvl, ti, op, s) -> row, for v21
    for li, (lem_label, h_lem, sig_lem, trajs_lem) in enumerate(lemmas_v18):
        for lvl, (fl_label, frac) in enumerate(levels):
            for ti, (tr_label, tr_fn, tr_phrases) in enumerate(trajs_lem):
                for s in range(4):
                    base = 41000 + li * 10000 + lvl * 1000 + ti * 100 + s * 10
                    sig_fn = make_flipped_sig_fn(
                        mod1024, h_lem, sig_lem, frac, base, tr_phrases)
                    for op in ops_v19:
                        v3 = (mod1024["deterministic_vector"](
                            f"RANDOM_THIRD_SEED_{s}") if op == "MAJ00"
                            else None)
                        track = {"ret_inp": [], "ret_mem": [],
                                 "corr_h1_sig": [], "corr_h1_sigprev": []}
                        r = run_chain(mod1024, h_lem, sig_lem, "C",
                                      tr_fn, "", verbose=False, op=op,
                                      c_third=v3, track=track,
                                      sig_fn=sig_fn,
                                      dialectic=run_dialectic_no_f10_lock)
                        row = {
                            "h1": r["mean_h1"], "sig": r["mean_sig"],
                            "ri": sum(track["ret_inp"][9:]) / 10,
                            "rm": sum(track["ret_mem"][9:]) / 10,
                            "rs": sum(track["ret_shared"][9:]) / 10,
                            "dens": sum(density(r["states"][d])
                                       for d in (2, 5, 10, 20)) / 4,
                        }
                        for key in no_lock[op]:
                            no_lock[op][key].append(row[key])
                            d_lock[op][key].append(
                                row[key]
                                - v19_rows[(li, lvl, ti, op, s)][key])
                        no_lock_rows[(li, lvl, ti, op, s)] = row
    print("  no-lock means (mean ± 95% CI over 96 runs):")
    for op in ops_v19:
        vals = []
        for key in ["ri", "rm", "rs", "h1", "sig", "dens"]:
            m, _, h = _ci(no_lock[op][key])
            vals.append(f"{m:.3f} ± {h:.3f}")
        print(f"    {op:8s}: {' | '.join(vals)}")
    print("  paired diffs no-lock MINUS standard (n=96 per op):")
    for op in ops_v19:
        parts = []
        for key in ["ri", "rm", "rs", "h1", "sig", "dens"]:
            m, _, h = _ci(d_lock[op][key])
            parts.append(f"{key} {m:+.3f} ± {h:.3f}")
        print(f"    {op:8s}: {', '.join(parts)}")
    print("  TEST 2: paired proximity — OR/AND/MAJ00 contrasts for")
    print("  h vs h1 and h vs sig, n=96, equivalence margin ±0.02")
    print("  (pre-defined): CI inside the margin = practically")
    print("  equivalent; CI excluding 0 = demonstrated advantage;")
    print("  otherwise inconclusive.")
    for key in ["h1", "sig"]:
        for a, b in [("OR", "AND"), ("OR", "MAJ00"), ("AND", "MAJ00")]:
            diffs = [v19_rows[(li, lvl, ti, a, s)][key]
                     - v19_rows[(li, lvl, ti, b, s)][key]
                     for li in range(3) for lvl in range(4)
                     for ti in range(2) for s in range(4)]
            m, _, h = _ci(diffs)
            lo, hi = m - h, m + h
            if lo >= -0.02 and hi <= 0.02:
                verdict = "practically equivalent"
            elif lo > 0 or hi < 0:
                verdict = "demonstrated advantage"
            else:
                verdict = "inconclusive"
            print(f"    h vs {'h1' if key == 'h1' else 'sig'} {a}-{b}: "
                  f"{m:+.3f} ± {h:.3f} (CI [{lo:+.3f}, {hi:+.3f}]) — "
                  f"{verdict}")
    print("  TEST 3: adaptive composition — ADAPT rule (defined")
    print("  before execution): shared retention < 0.90 -> OR;")
    print("  else res(h, h1) < 0.70 -> AND; else MAJ00.")
    adapt_usage = []

    def adapt_op(depth, h, sig_anchor, h1, sig):
        if shared_retention(h, sig_anchor, h1) < 0.90:
            op = "OR"
        elif mod1024["resonance"](h, h1) < 0.70:
            op = "AND"
        else:
            op = "MAJ00"
        adapt_usage.append(op)
        return op

    adapt = {"ri": [], "rm": [], "rs": [], "h1": [], "sig": [],
             "dens": []}
    d_ad_or = {"ri": [], "rm": [], "rs": [], "h1": [], "sig": [],
               "dens": []}
    d_ad_maj = {"ri": [], "rm": [], "rs": [], "h1": [], "sig": [],
                "dens": []}
    usage_total = {"OR": 0, "AND": 0, "MAJ00": 0, "XOR": 0}
    for lvl, (fl_label, frac) in enumerate(levels):
        for ti, (tr_label, tr_fn, tr_phrases) in enumerate(trajs):
            for s in range(4):
                base = 41000 + lvl * 1000 + ti * 100 + s * 10
                sig_fn = make_flipped_sig_fn(
                    mod1024, h1, sig1, frac, base, tr_phrases)
                v3 = mod1024["deterministic_vector"](
                    f"RANDOM_THIRD_SEED_{s}")
                track = {"ret_inp": [], "ret_mem": [],
                         "corr_h1_sig": [], "corr_h1_sigprev": []}
                adapt_usage.clear()
                r = run_chain(mod1024, h1, sig1, "C", tr_fn, "",
                              verbose=False, c_third=v3, track=track,
                              sig_fn=sig_fn, op_fn=adapt_op)
                for u in adapt_usage:
                    usage_total[u] += 1
                row = {
                    "h1": r["mean_h1"], "sig": r["mean_sig"],
                    "ri": sum(track["ret_inp"][9:]) / 10,
                    "rm": sum(track["ret_mem"][9:]) / 10,
                    "rs": sum(track["ret_shared"][9:]) / 10,
                    "dens": sum(density(r["states"][d])
                               for d in (2, 5, 10, 20)) / 4,
                }
                for key in adapt:
                    adapt[key].append(row[key])
                    d_ad_or[key].append(
                        row[key] - h1_store[(lvl, ti, "OR", s)][key])
                    d_ad_maj[key].append(
                        row[key] - h1_store[(lvl, ti, "MAJ00", s)][key])
    print(f"    op usage over {sum(usage_total.values())} hops: "
          f"OR {usage_total['OR']}, AND {usage_total['AND']}, "
          f"MAJ00 {usage_total['MAJ00']}, XOR {usage_total['XOR']}")
    vals = []
    for key in ["ri", "rm", "rs", "h1", "sig", "dens"]:
        m, _, h = _ci(adapt[key])
        vals.append(f"{m:.3f} ± {h:.3f}")
    print(f"    ADAPT mean over 32 runs: {' | '.join(vals)}")
    for ref, diffs in [("vs OR", d_ad_or), ("vs MAJ00", d_ad_maj)]:
        parts = []
        for key in ["ri", "rm", "rs", "h1", "sig", "dens"]:
            m, _, h = _ci(diffs[key])
            parts.append(f"{key} {m:+.3f} ± {h:.3f}")
        print(f"    paired {ref}: {', '.join(parts)}")
    print("  Reading (measured): TEST 1 — OR's shared 1.000 is")
    print("  field 10's lock, not the union's virtue: without it")
    print("  OR shared falls to 0.568 (paired -0.432). The four")
    print("  operators converge without the lock, and h vs sig")
    print("  collapses to ~0.52 for all of them: the lock does")
    print("  most of the input tracking. Exact-zero diffs (OR ret")
    print("  mem, AND ret in) confirm the mechanism bit by bit.")
    print("  TEST 2 — lemma proximity is now TESTED as practically")
    print("  equivalent across OR/AND/MAJ00 (all three contrasts")
    print("  inside ±0.02); input proximity: OR beats AND by")
    print("  0.030; MAJ00 vs AND shows evidence of a difference")
    print("  (-0.018) at the limit of practical relevance, not an")
    print("  established superiority; OR vs MAJ00 equivalent.")
    print("  TEST 3 — ADAPT varies (OR 200, AND")
    print("  145, MAJ00 263 hops) but behaves like MAJ00: no")
    print("  domination, only slightly lower density. The adaptive")
    print("  rule as defined is a wash.")

    # Field-10 decomposition + ADAPT-SIG + per-cell contrasts + h4 (v21):
    print("\n--- Field-10 decomposition + ADAPT-SIG + h4 (v21) ---")
    print("  TEST 1: field-10 decomposition — anchor-only and")
    print("  origin-only variants, OR + MAJ00, same grid as v19/v20.")
    f10_variants = {
        "anchor": run_dialectic_f10_anchor,
        "origin": run_dialectic_f10_origin,
    }
    for var_label, var_fn in f10_variants.items():
        agg = {op: {"ri": [], "rm": [], "rs": [], "h1": [],
                    "sig": [], "dens": []}
               for op in ["OR", "MAJ00"]}
        d_std = {op: {"ri": [], "rm": [], "rs": [], "h1": [],
                      "sig": [], "dens": []}
                 for op in ["OR", "MAJ00"]}
        d_nei = {op: {"ri": [], "rm": [], "rs": [], "h1": [],
                      "sig": [], "dens": []}
                 for op in ["OR", "MAJ00"]}
        for li, (lem_label, h_lem, sig_lem, trajs_lem) in enumerate(lemmas_v18):
            for lvl, (fl_label, frac) in enumerate(levels):
                for ti, (tr_label, tr_fn, tr_phrases) in enumerate(trajs_lem):
                    for s in range(4):
                        base = 41000 + li * 10000 + lvl * 1000 + ti * 100 + s * 10
                        sig_fn = make_flipped_sig_fn(
                            mod1024, h_lem, sig_lem, frac, base, tr_phrases)
                        for op in ["OR", "MAJ00"]:
                            v3 = (mod1024["deterministic_vector"](
                                f"RANDOM_THIRD_SEED_{s}") if op == "MAJ00"
                                else None)
                            track = {"ret_inp": [], "ret_mem": [],
                                     "corr_h1_sig": [], "corr_h1_sigprev": []}
                            r = run_chain(mod1024, h_lem, sig_lem, "C",
                                          tr_fn, "", verbose=False, op=op,
                                          c_third=v3, track=track,
                                          sig_fn=sig_fn, dialectic=var_fn)
                            row = {
                                "h1": r["mean_h1"], "sig": r["mean_sig"],
                                "ri": sum(track["ret_inp"][9:]) / 10,
                                "rm": sum(track["ret_mem"][9:]) / 10,
                                "rs": sum(track["ret_shared"][9:]) / 10,
                                "dens": sum(density(r["states"][d])
                                           for d in (2, 5, 10, 20)) / 4,
                            }
                            for key in agg[op]:
                                agg[op][key].append(row[key])
                                d_std[op][key].append(
                                    row[key]
                                    - v19_rows[(li, lvl, ti, op, s)][key])
                                d_nei[op][key].append(
                                    row[key]
                                    - no_lock_rows[(li, lvl, ti, op, s)][key])
        print(f"    F10-{var_label} means (over 96 runs):")
        for op in ["OR", "MAJ00"]:
            vals = []
            for key in ["ri", "rm", "rs", "h1", "sig", "dens"]:
                m, _, h = _ci(agg[op][key])
                vals.append(f"{m:.3f} ± {h:.3f}")
            print(f"      {op:8s}: {' | '.join(vals)}")
        for ref, diffs in [("vs standard", d_std), ("vs neither", d_nei)]:
            print(f"    paired {ref} (n=96 per op):")
            for op in ["OR", "MAJ00"]:
                parts = []
                for key in ["ri", "rm", "rs", "h1", "sig", "dens"]:
                    m, _, h = _ci(diffs[op][key])
                    parts.append(f"{key} {m:+.3f} ± {h:.3f}")
                print(f"      {op:8s}: {', '.join(parts)}")
    print("  TEST 2: ADAPT-SIG — same rule and thresholds as")
    print("  ADAPT, but the shared-retention check uses the")
    print("  CURRENT input sig instead of sig_anchor. ADAPT is")
    print("  re-run on the same grid for the paired comparison.")

    def adapt_sig_op(depth, h, sig_anchor, h1, sig):
        if shared_retention(h, sig, h1) < 0.90:
            op = "OR"
        elif mod1024["resonance"](h, h1) < 0.70:
            op = "AND"
        else:
            op = "MAJ00"
        adapt_usage.append(op)
        return op

    adapt_rows = {}
    adapt_sig_rows = {}
    for rule_label, rule_fn, store in [
            ("ADAPT", adapt_op, adapt_rows),
            ("ADAPT-SIG", adapt_sig_op, adapt_sig_rows)]:
        usage = {"OR": 0, "AND": 0, "MAJ00": 0}
        for lvl, (fl_label, frac) in enumerate(levels):
            for ti, (tr_label, tr_fn, tr_phrases) in enumerate(trajs):
                for s in range(4):
                    base = 41000 + lvl * 1000 + ti * 100 + s * 10
                    sig_fn = make_flipped_sig_fn(
                        mod1024, h1, sig1, frac, base, tr_phrases)
                    v3 = mod1024["deterministic_vector"](
                        f"RANDOM_THIRD_SEED_{s}")
                    track = {"ret_inp": [], "ret_mem": [],
                             "corr_h1_sig": [], "corr_h1_sigprev": []}
                    adapt_usage.clear()
                    r = run_chain(mod1024, h1, sig1, "C", tr_fn, "",
                                  verbose=False, c_third=v3, track=track,
                                  sig_fn=sig_fn, op_fn=rule_fn)
                    for u in adapt_usage:
                        usage[u] = usage.get(u, 0) + 1
                    store[(lvl, ti, s)] = {
                        "h1": r["mean_h1"], "sig": r["mean_sig"],
                        "ri": sum(track["ret_inp"][9:]) / 10,
                        "rm": sum(track["ret_mem"][9:]) / 10,
                        "rs": sum(track["ret_shared"][9:]) / 10,
                        "dens": sum(density(r["states"][d])
                                   for d in (2, 5, 10, 20)) / 4,
                    }
        print(f"    {rule_label} usage: OR {usage['OR']}, "
              f"AND {usage['AND']}, MAJ00 {usage['MAJ00']}")
        vals = []
        for key in ["ri", "rm", "rs", "h1", "sig", "dens"]:
            m, _, h = _ci([store[k][key] for k in store])
            vals.append(f"{m:.3f} ± {h:.3f}")
        print(f"    {rule_label} mean over 32 runs: {' | '.join(vals)}")
    print("    paired ADAPT-SIG minus ADAPT (n=32):")
    parts = []
    for key in ["ri", "rm", "rs", "h1", "sig", "dens"]:
        diffs = [adapt_sig_rows[k][key] - adapt_rows[k][key]
                 for k in adapt_rows]
        m, _, h = _ci(diffs)
        parts.append(f"{key} {m:+.3f} ± {h:.3f}")
    print(f"      {', '.join(parts)}")
    print("  TEST 3: per-cell paired proximity contrasts (24 cells,")
    print("  n=4 seeds each). NOTE: cells share lemmas,")
    print("  trajectories and seeds, so the 96 aggregate")
    print("  contrasts are NOT 96 independent observations — the")
    print("  aggregate CI may overstate precision. This table")
    print("  shows whether the verdict survives cell by cell.")
    for key in ["h1", "sig"]:
        for a, b in [("OR", "AND"), ("OR", "MAJ00"), ("AND", "MAJ00")]:
            n_eq = n_adv_a = n_adv_b = n_inc = 0
            non_eq = []
            cell_diffs = []
            for li in range(3):
                for lvl in range(4):
                    for ti in range(2):
                        diffs = [v19_rows[(li, lvl, ti, a, s)][key]
                                 - v19_rows[(li, lvl, ti, b, s)][key]
                                 for s in range(4)]
                        m, _, h = _ci(diffs)
                        lo, hi = m - h, m + h
                        cell_diffs.append(m)
                        if lo >= -0.02 and hi <= 0.02:
                            n_eq += 1
                        elif lo > 0:
                            n_adv_a += 1
                            non_eq.append(
                                f"L{li+1}/lvl{lvl}/t{ti} {m:+.3f} "
                                f"[{lo:+.3f}, {hi:+.3f}] {a} wins")
                        elif hi < 0:
                            n_adv_b += 1
                            non_eq.append(
                                f"L{li+1}/lvl{lvl}/t{ti} {m:+.3f} "
                                f"[{lo:+.3f}, {hi:+.3f}] {b} wins")
                        else:
                            n_inc += 1
                            non_eq.append(
                                f"L{li+1}/lvl{lvl}/t{ti} {m:+.3f} "
                                f"[{lo:+.3f}, {hi:+.3f}] inconclusive")
            print(f"    h vs {'h1' if key == 'h1' else 'sig'} {a}-{b}: "
                  f"{n_eq}/24 equivalent, {n_adv_a}/24 {a} wins, "
                  f"{n_adv_b}/24 {b} wins, {n_inc}/24 inconclusive; "
                  f"cell diff range [{min(cell_diffs):+.3f}, "
                  f"{max(cell_diffs):+.3f}]")
            for line in non_eq:
                print(f"      {line}")
    print("  TEST 4: fourth lemma h4 (THREAT family) — generalization.")
    wv4, sig_threat = chip.extract_phrase_vectors("a weapon is coming at me")
    h4, _, _ = chip.run_dialectic(
        sig_threat, chip.BASE_CORE["THREAT"], True, synthesis_step=10)
    print(f"    h4 = synthesis of sig_threat, h4 vs THREAT "
          f"{chip.resonance(h4, chip.BASE_CORE['THREAT']):.3f}, "
          f"corr(h1, h4) {2 * chip.resonance(h1, h4) - 1:+.3f}, "
          f"corr(h3, h4) {2 * chip.resonance(h3, h4) - 1:+.3f}")
    threat_fn = lambda d: THREAT_PHRASES[(d - 2) % len(THREAT_PHRASES)]
    trajs_h4 = [("threat paraphrase", threat_fn, THREAT_PHRASES),
                ("varied topics", cyclic, COMPOSE_PHRASES)]
    h4_matrix = {op: {"ri": [], "rm": [], "rs": [], "h1": [],
                      "sig": [], "dens": []} for op in ops_v19}
    h4_rows = {}
    for lvl, (fl_label, frac) in enumerate(levels):
        for ti, (tr_label, tr_fn, tr_phrases) in enumerate(trajs_h4):
            for s in range(4):
                base = 51000 + lvl * 1000 + ti * 100 + s * 10
                sig_fn = make_flipped_sig_fn(
                    mod1024, h4, sig_threat, frac, base, tr_phrases)
                for op in ops_v19:
                    v3 = (mod1024["deterministic_vector"](
                        f"RANDOM_THIRD_SEED_{s}") if op == "MAJ00"
                        else None)
                    track = {"ret_inp": [], "ret_mem": [],
                             "corr_h1_sig": [], "corr_h1_sigprev": []}
                    r = run_chain(mod1024, h4, sig_threat, "C",
                                  tr_fn, "", verbose=False, op=op,
                                  c_third=v3, track=track,
                                  sig_fn=sig_fn)
                    row = {
                        "h1": r["mean_h1"], "sig": r["mean_sig"],
                        "ri": sum(track["ret_inp"][9:]) / 10,
                        "rm": sum(track["ret_mem"][9:]) / 10,
                        "rs": sum(track["ret_shared"][9:]) / 10,
                        "dens": sum(density(r["states"][d])
                                   for d in (2, 5, 10, 20)) / 4,
                    }
                    h4_rows[(lvl, ti, op, s)] = row
                    for key in h4_matrix[op]:
                        h4_matrix[op][key].append(row[key])
    print("    h4 matrix (mean ± 95% CI over 8 cell means):")
    for op in ops_v19:
        vals = []
        for key in ["ri", "rm", "rs", "h1", "sig", "dens"]:
            m, _, h = _ci(h4_matrix[op][key])
            vals.append(f"{m:.3f} ± {h:.3f}")
        print(f"      {op:8s}: {' | '.join(vals)}")
    print("    paired proximity on h4 (n=32, margin ±0.02):")
    for key in ["h1", "sig"]:
        for a, b in [("OR", "AND"), ("OR", "MAJ00"), ("AND", "MAJ00")]:
            diffs = [h4_rows[(lvl, ti, a, s)][key]
                     - h4_rows[(lvl, ti, b, s)][key]
                     for lvl in range(4) for ti in range(2)
                     for s in range(4)]
            m, _, h = _ci(diffs)
            lo, hi = m - h, m + h
            if lo >= -0.02 and hi <= 0.02:
                verdict = "practically equivalent"
            elif lo > 0 or hi < 0:
                verdict = "demonstrated advantage"
            else:
                verdict = "inconclusive"
            print(f"      h vs lemma {a}-{b}: {m:+.3f} ± {h:.3f} — "
                  f"{verdict}" if key == "h1" else
                  f"      h vs sig {a}-{b}: {m:+.3f} ± {h:.3f} — "
                  f"{verdict}")
    print("  Reading (measured): TEST 1 — the two field-10 votes")
    print("  are REDUNDANT for OR's shared lock: anchor-only and")
    print("  origin-only each give 1.000 (paired vs standard")
    print("  +0.000); neither gives 0.568. For MAJ00 the origin")
    print("  vote is the stronger lock (1.000 alone vs 0.786")
    print("  anchor-only). The window buys input tracking (OR h")
    print("  vs sig 0.758 vs 0.555 anchor-only) at the cost of")
    print("  memory retention and lemma proximity. TEST 2 —")
    print("  reacting to the current input helps: ADAPT-SIG beats")
    print("  ADAPT on retention (+0.152/+0.123/+0.098) but does")
    print("  not beat isolated OR (OR minus ~0.02 retention,")
    print("  lower density): a trade-off, not a domination.")
    print("  TEST 3 — the aggregate lemma-proximity equivalence")
    print("  hides AND's edge at low/negative correlation (9/24")
    print("  cells); OR's input-proximity edge over AND is robust")
    print("  (21/24). TEST 4 — the v19 pattern replicates on h4")
    print("  (THREAT): OR wins retention/shared, proximity")
    print("  verdicts identical.")

    print("\nProduction note (corrected): run_flow passes the recognised")
    print("episode signature or the concept vector as the attractor —")
    print("neither is chained synthesis. Chained abstraction is a dry-")
    print("test mode, not implemented in production. Applying A or C")
    print("to production requires adding a chained synthesis path,")
    print("which is a design decision, not a parameter change.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
