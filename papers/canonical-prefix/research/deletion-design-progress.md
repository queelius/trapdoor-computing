# Decoder-aware deletion design progress

Goal activated October 13, 2026, from `a0d6ee3` in the existing
`codex/finite-trapdoor-framework` worktree. Status: **complete, independently
reviewed and reproduced**; the broader doctoral program remains open.

## Question and boundaries

Choose one legal affine representative per prescribed indexed row so the rows
span a required binary subspace U, minimizing worst total-variation change under
at most t row deletions. Laws are conditional on uniform sampling from the
logical span and distinguish prefix leaves. Preserve all archived/original
sources. Native failure semantics require an independently checked mapping.

## Initial investigations

- Primary-source comparison: recent fault-tolerant bases, rank/basis interdiction,
  generalized weights and decoder-sensitive loss. General-matroid or rational-
  field hardness must not be transferred silently to binary affine inputs.
- Mathematical reduction: the candidate worst-loss formula searches subspaces W
  containing all but at most t chosen rows. Threshold constraints need only
  inclusion-maximal bad subspaces. An exact capped-multiplicity DP is proposed.
- Three selected families: equal-depth control; a repeated coarse-label family
  whose positive severity appears to reduce exactly to generalized weights;
  asymmetric comb decoders where leaf hits retain information absent from ranks.
- Native mapping: logical training deletion/rebuild, physical zeroing and physical
  compaction have different semantics. A code-backed mapping or counterexample
  is required before applying the abstract optimization to Ribbon behavior.

The [implementation plan](deletion-design-plan.md) records tests, finite oracles,
review boundaries and acceptance criteria. Independent investigations own their
derivation/source/probe files; the parent owns integration and final validation.

## Checkpoint 1: distinguish objectives before expanding experiments

Fresh primary-source inspection compared Bentert's oracle/cardinality problem,
its references and one verified 2026 forward citation with binary affine-slot
design. Rank/basis interdiction, generalized weights, unequal protection,
decoder-sensitive expected loss and complement-of-flat sparsification were
checked under their actual representations and constraints. Fourteen new works
were added; two repeat inspections attach to existing catalog entries. Proof
access gaps and a textual inconsistency in one inspected preprint are recorded,
without implying an erratum or contacting authors.

Decision: ordinary distance onset and full-rank survival are known reductions.
Investigate positive loss, preserving affine-leaf identities and actual choices.

## Checkpoint 2: prove the reformulation and test its limits

Indexed deletion, realized flats and arbitrary subspaces with at most t rows
outside have equal worst loss. Maximal strict bad-space cuts and a cap-at-t+1
DP give exact finite design. Independent review accepted the proofs and the
FPT(d,t) bound for explicit affine slots. A polynomial-size comb transfers
binary minimum-distance hardness to zero-loss verification; it does not prove
hardness of selecting the unique legal tuple or of full-fiber positive design.

Decision: test three families only. Equal-depth and repeated-coarse families
reduce exactly to generalized weights and serve as controls. The asymmetric
comb tests information discarded by rank profiles and distance objectives.
Submodular-coverage and hyperplane-only shortcuts fail on retained small cases.

## Checkpoint 3: exact design and competing baselines

The full pilot covers 124 declared cases, 8,625 spanning stores and 1,548,192
indexed deletion subsets, with zero disagreements among independent enumeration,
DP and loss evaluators. Nineteen cases have identical rank-loss profiles but
unequal TV profiles. Forty-six case/budget pairs have ambiguous distance-optimal
ties; no case beats the best TV among all maximum-distance stores.

Decision: retain tie ambiguity as a counterexample to rank-only scoring, not
as a claimed strict optimizer advantage. Do not enlarge exhaustive bounds
without a new discriminating question. Priority for the elementary formulation
and algorithm remains unresolved.

## Checkpoint 4: map the abstract model to the repository

Successful nonempty logical deletion/rebuild has an exact span mapping, but
uniformity remains the M1 assumption. A native-builder-derived physical
compaction changes window geometry while preserving span; its post-state law
is at TV 1/2 from the uniform-span reference. This is not a supported erase API.
The probe separately checks invalid omission, zeroing and logical rebuild.

Decision: native-law validation under logical deletion/rebuild is the next
bounded goal. The elementary TV transfer bound needs deviations uniformly
bounded over relevant failures; span equality supplies no such bound.

## Checkpoint 5: independent review and acceptance

Mathematical review clarified hardness of optimum-value evaluation versus
returning a tuple. Code review found ambient affine enumeration that broke
small-required-rank scaling. A guarded failing regression led to enumerating
only U and testing affine membership; independent exhaustive membership checks
and 225 randomized cases accepted the correction. All owned source files were
then frozen and the full results regenerated.

Both separately written mathematical probes, both additional code-review probes
and the native probe reproduced byte identically. The final suite passed
**400 tests with zero skips**; the covered full CLI also reproduced its retained
JSON byte for byte. New-study coverage is 344/357 statements and 117/132 branches.
All 1,344 source hashes, original AGENTS.md and original Git status match the
preservation baseline. Structured records, source references and local links
were checked. Changes are saved as a local research checkpoint; no publishing,
pushing, contact or spending occurred.

The [validation record](DELETION-DESIGN-VALIDATION.md),
[dossier](dossiers/deletion-design.md) and updated
[prospectus](doctoral-prospectus.md) record the bounded unresolved novelty outcome.
No required work remains for this goal. The next bounded goal is native-law
validity under logical deletion/rebuild, with a useful transfer bound or an
explicitly preserved mismatch as its completion condition.
