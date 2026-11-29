---
title: "Cipher Rekeying via Closures"
stage: draft
format: latex
authors:
  - name: "Alexander Towell"
    email: "lex@metafunctor.com"
    orcid: "0000-0001-6443-9897"
    affiliation: "Southern Illinois University Edwardsville"

metrics:
  pages: 13
  tex_lines: ~1075
  sections: 9
  citations: 14
  last_built: 2026-06-03

thesis:
  claim: "Cipher closures (closures over a secret) unify cipher values, cipher maps, and cipher data structures under a single SICP-style abstraction. Cipher rekeying is a natural transformation between cipher closures with different secrets, implementable as a cipher map (constructed by the trusted machine, applied by the untrusted machine), with information-theoretic leakage bounded by the orbit-closure framework."
  novelty: "(1) The cipher-closure abstraction unifies three previously-disparate primitives. (2) The rekeying functor: a typed transformation between cipher spaces with explicit soundness condition. (3) Cipher-map-mediated rekeying: a concrete construction with O(|X|) space and O(1) per-rekeying time. (4) Naturality: rekeying commutes with arbitrary cipher operations. (5) Information-theoretic chain bound H(X|view) >= H(X) - log_2 (n+1) for an n-step rekeying chain."
  refined: 2026-04-12

prior_art:
  last_survey: 2026-04-12
  key_references:
    - "abelson1996sicp: SICP closures-as-data construction"
    - "ateniese2006improved: Proxy re-encryption (computational analogue)"
    - "boneh2011functional: Functional encryption (related primitive)"
    - "boneh2017key: Key-homomorphic PRFs (related construction)"
    - "smith2009foundations: Quantitative information flow (entropy framing)"
  gaps: "No existing paper in the trapdoor-computing ecosystem treats the secret as data. Public-key proxy re-encryption literature is the closest classical analogue, but it is computational rather than information-theoretic and does not connect to cipher-map composition."

experiments: []

venue:
  target: null
  candidates:
    - "PLAS (Programming Languages and Analysis for Security, at CCS)"
    - "TCC (Theory of Cryptography Conference)"
    - "IACR ePrint (technical report)"
    - "POPL (Principles of Programming Languages, for the closure framing)"

review_history:
  - date: 2026-05-12
    type: multi-agent
    recommendation: minor-revision
    findings:
      critical: 0
      major: 7
      minor: 13
      suggestions: 5
    location: .papermill/reviews/2026-05-12/review.md

related_papers:
  - path: ~/github/trapdoor-computing/papers/cipher-maps
    rel: foundation
    label: "Cipher map abstraction, four properties, batch construction"
  - path: ~/github/trapdoor-computing/papers/algebraic-cipher-types
    rel: foundation
    label: "Orbit-closure confidentiality bound, sum-type impossibility, typed composition chains"
  - path: ~/github/trapdoor-computing/papers/maximizing-confidentiality
    rel: companion
    label: "Encoding granularity and entropy-ratio confidentiality framework"
  - path: ~/github/trapdoor-computing/.archive/algebraic_cipher_types-legacy
    rel: origin
    label: "2019-2022 C++ notebook with the original cipher-rekeying functor commentary (cipher_value_older.hpp); archived 2026-04-29"
---

## Notes

Paper started 2026-04-12 from idea 5 ("cipher rekeying") in the
`FUTURE-RESEARCH.md` document at
`~/github/trapdoor-computing/FUTURE-RESEARCH.md`,
itself derived from a 2026-04-12 audit of the C++ legacy notebook now
archived at `~/github/trapdoor-computing/.archive/algebraic_cipher_types-legacy/`.

The paper develops cipher rekeying as a natural transformation between
cipher closures with different secrets. The closures-as-data-structures
framing is from SICP (Abelson & Sussman 1996) and is more than
rhetorical: it unifies cipher values, cipher maps, and cipher data
structures under one abstraction, makes mutability expressible
(captured cell), and connects to the dispatch pattern visible in the
reference cipher-maps Python library.

### Revision 2026-06-02 (cross-paper correctness + placement pass)

Reviewed against cipher-maps (authoritative), algebraic-cipher-types,
and maximizing-confidentiality using each sibling's `.aux` as ground
truth. Build verified clean (16 pp, 13 cites resolve, no `??`).
Applied 14 edits in three groups:

- **Cross-reference fixes** (verified against sibling `.aux`):
  `[Def.~1.1]`→`[Def.~3.1]` (cipher-maps tuple is 3.1, no 1.x exists);
  `[Sec.~9]`→`[Sec.~8.1]` (granularity); `[Sec.~6.1]{algebraic}`→
  `[Sec.~3.3]{cipher}` (table-vs-on-the-fly is a cipher-maps strategy);
  `[Theorem~7.1]`→`[Thm.~7.2]` (7.1 is the AND-gate *Proposition*; the
  composition theorem is 7.2); `[Sec.~6.2]`→`[Sec.~4.2]`/`[Sec.~8.3]`
  (multiple representations, not acceptance predicates). The
  `[Rem.~6.2]`→`[Rem.~6.1]` fix and the `towell2026actypes`→
  `towell2026algebraic` rename had already landed (consistency-report
  C-7, C-2).
- **Statement fixes.** thm:chain-bound proof rewritten to derive
  `|orbit|<=n+1` from algebraic **Prop 5.4** (typed composition chain,
  single-value-start m=1), NOT "Prop 5.5", which does not exist (5.5
  is the *subsection*); the typed framing also closes a real gap (the
  old proof leaned on prop:rekeying-orbit, which does not bound orbit
  size and admits noise images). thm:naturality restated "modulo
  correctness"→"up to representation equivalence" (different cipher-map
  parameters: eta vs K(x)); equivalence relation defined, eta>0 clause
  added. prop:randomized sharpened from a qualitative "smaller residual"
  to `I(k;k'|x)=0`, plus rem:randomized-scale noting unlinkability is a
  *different* lever from the orbit-size bound (can enlarge the orbit);
  aligns with the two-scale doctrine now in formalism §4A.
- **Placement / orphans.** §7.4 now cites cipher-maps §9.4 (bounded
  composition as a feature, the foundational version of this paper's
  sub-Turing argument). §3 dispatch pattern cross-referenced to
  algebraic §6 (expression-tree cut points). Activated 3 orphan
  citations: maclane1978categories (the functor/naturality framing was
  uncited), smith2009foundations (chain bound is a QIF equivalence-class
  bound; Thm 7.2 now framed as application, not novel inequality),
  gentry2009fully (FHE, mentioned in §7.4 prose).

Confirmed placement is correct: the paper operates entirely at the
compositional/active confidentiality scale (Measure C1, orbit closure),
correctly avoiding the marginal entropy ratio `e`/`delta`. Spine
§4A.4 explicitly names rekeying as a C1-scale design rationale.
Disjoint from maximizing-confidentiality (no rekeying/closure/rotation
content there; verified by full-text search).

Still open (not addressed this pass): worked numerical example of the
rekeying construction (Next Action #3); updatable-encryption related
work (prior review M4); canonical self-key `towell2026rekeying` per
spine Paper Map.

### Revision 2026-06-03 (notation convention)

Settled the cipher-map notation so the paper uses one clean system.
The convention is stated once in the Preliminaries (sec:prelim, cipher
maps subsection): `C_s(.)` is the cipher functor; on a type it returns
the cipher space `C_s(X)` (object), on a function it returns the cipher
map `C_s(f) = hat f` (morphism). The two faces are tied by the cipher
exponential identity `C_s(X->Y) = {cipher maps C_s(X)->C_s(Y)}`
(algebraic-cipher-types Prop 4.3), so `hat f : {0,1}^n -> {0,1}^n` is
at once the functor value `C_s(f)` and a point of the type `C_s(X->Y)`.
Default: hat for cipher maps, `C_s(X)` for cipher spaces; the functor
form `C_s(f)` only appears in the convention note that defines it.
Mechanical follow-through: the one stray morphism-as-`C_s(f)` site
(sec:sub-turing composition chain) converted to hats; bare `K` in the
cipher-map recap corrected to `K(x)` (matches cipher-maps Def 3.1); the
four stray secret-subscript encoder/decoder uses standardized to the
dominant numeric form `enc_i, dec_i` (with `enc_i := enc_{s_i}` glossed
in the same convention note). Post-pass audit: 0 morphism-`C(f)` in the
body, 0 bare `K`, 0 stray `enc_{s_i}`; build clean (16 pp, 13 cites,
no unresolved refs).

Follow-on (same day): wrote `formalism/notation.md`, the ecosystem
notation conventions guide (three levels value/function/type, the
cipher functor `C_s`, the hat-marks-approximation principle, the
exponential coherence `C(A->B) = {cipher maps}`, and a do-not-write
list), cross-linked from `cipher-map-formalism.md` Section 8. The doc
settles the subscript rule: a hat subscript is a FUNCTION index, while
a varying SECRET rides on the functor as `C_{s_i}(f)`. Applied that to
the naturality theorem (Thm 6.1), its proof, its diagram, and intro
contribution 4, which had written `f-hat_1, f-hat_2` (and `f-hat'`)
for "f under secret s_i", colliding with the function-index `f-hat_i`
used in the composition chains (sec 3.3, the anytime corollary, the
sub-Turing chain). Now the secret rides on the functor and the hat
subscript is unambiguously a function index. Build clean, 16 pp.

### Revision 2026-06-03b (notebook scrub + simplification)

Scrubbed every reference to the unpublishable artifacts a published
paper cannot cite: the "C++ notebook", the `cipher_map_list` class, the
`.hpp` file and line numbers, the archive path, and the local
filesystem pointer `~/github/cipher-maps/`. Reframed the dispatch
pattern as a self-contained construction ("A cipher list can be
realized as a single cipher map augmented with a query-type input"),
the conclusion's library pointer as an internal `\Cref{sec:dispatch}`,
and the acknowledgments as a generic provenance line (earlier
unpublished work on algebraic cipher types), keeping the two paper
citations. Exhaustive re-grep: 0 notebook/path/library hits.

Simplification (levers A and C of the 2026-06-03 review; B and D
declined). A: de-duplicated the closure material. The three examples
(cipher Bool, cipher pair, cipher counter) already instantiate the
three subclasses, so the redundant "Three subclasses" subsection
collapsed into a compact back-referencing description list, and the two
verbose examples were tightened (every prior-review correction kept:
the decode framing, the operationally-free-not-leakage-free pair point,
the counter orbit leak). C: condensed the sub-Turing subsection
(sec:sub-turing) from four essayistic paragraphs to two plus the
cross-paper connection. Net: 16 pp to 15 pp, ~61 source lines removed,
no theorem/proof touched, build clean (0 undefined refs, no `??`).

Then levers B and D applied too. B: removed the "Cipher closures, in
the language of categories" subsection (the `Cipher_s` category was
defined but used in no proof); folded a self-contained "functor"
justification into Def 4.1 (def:rekeying) that cites maclane (so it
does not re-orphan) and notes the categorical reading is not needed for
the results. 0 dangling `rem:category` / `\mathbf{Cipher}` refs remain.
D: tightened the four application sketches, keeping every prior-review
caveat verbatim in substance (multi-tenant: secret isolation, not
plaintext confidentiality, B can decode rekeyed values; forward
secrecy: archived values only, not rekeyed-and-live). Another ~40
source lines removed. Paper now 1182 lines; still 15 pp (the B+D cuts
trimmed within the last page rather than dropping it). Build clean.

### Revision 2026-06-03c (extract cipher data structures to a new paper)

Recognized that the closure / dispatch-pattern / cipher-data-structure
material was a separable contribution, not used by any rekeying result,
and in fact the thesis of an already-planned paper (FUTURE-RESEARCH
idea 2, "Designed Orbits"). Scaffolded a new sibling paper at
`papers/cipher-closures/` ("Cipher Closures: Cipher Data Structures and
the Code-Data Duality in Trapdoor Computing"): the cipher map is a
universal carrier for both code and data (data is code via dispatch and
designed orbits; code is data via the cipher exponential), and cipher
rekeying is the secret-as-data instance. The scaffold builds (4 pp
skeleton) with the dispatch schematic and the XOR-orbit construction
seeded so nothing is lost.

Then slimmed rekeying: removed the entire standalone "Cipher Closures"
section (the three-subclass taxonomy, the dispatch pattern, and the
mutability subsection); kept only the lightweight closures-over-a-secret
framing in the Preliminaries (cipher objects are parameterized by the
captured secret, which rekeying re-parameterizes), with a pointer to
the new paper. Demoted contribution 1 from "we unify three primitives"
to "rekeying treats the secret as captured state, one instance of the
code-data duality of `towell2026closures`", and reframed the conclusion
likewise. Added the `towell2026closures` bibkey; fixed the two now-dead
cross-references (intro contribution 1 and conclusion both pointed at
the removed sections). Net: 15 pp to 13 pp (the extraction cut two full
pages), 1182 to 1075 source lines, 9 sections, 14 cites, 0 dangling
refs, build clean. Every rekeying theorem, proof, and prior-review
caveat is untouched; only the closure scaffolding moved out.

## Structure

1. Introduction (SICP framing, what's missing, contributions list)
2. Preliminaries (cipher map recap, cipher closure definition, category
   sketch)
3. Cipher Closures (three subclasses, dispatch pattern, mutability)
4. The Rekeying Functor (definition, three regimes)
5. Cipher-Map-Mediated Rekeying (construction, soundness, cost)
6. Naturality (the commuting square, chains, composition)
7. Information-Theoretic Cost (orbit expansion, chain bound,
   randomized rekeying mitigation)
8. Applications (key rotation, multi-tenant, forward secrecy, chains)
9. Related Work (PRE, FE, KH-PRFs, IFC, ORAM)
10. Conclusion

## Theoretical Results (by label)

- def:cipher-closure (Section 2.2)
- def:rekeying (Section 4.1)
- def:rekeying-cipher-map (Section 5.1)
- def:randomized-rekeying (Section 7.3)
- prop:rekeying-sound (Section 5.1)
- prop:rekeying-cost (Section 5.2)
- prop:rekeying-orbit (Section 7.1)
- prop:randomized (Section 7.3)
- prop:rekeying-compose (Section 6.2)
- thm:naturality (Section 6.1, the headline theorem)
- thm:chain-bound (Section 7.2)
- cor:rekeying-anytime (Section 6.1)
- rem:counter-leaks (Section 2.2): explicit acknowledgement that the
  cipher-counter example leaks its orbit when an active adversary
  has read+increment access from a known initial state. Cites
  algebraic-cipher-types Ex 5.2 (successor on bounded type) and
  Thm 5.3 (orbit-closure bound). Added 2026-04-12 in response to
  reviewer feedback that the original prose ("without the secret it
  cannot determine the counter's plaintext value") overstated the
  closure's confidentiality. Mitigations sketched: randomized
  initial cipher value, multi-representation successor, typed
  composition chains.
- rem:mutability-orbit (Section 3.3): refined to cite the orbit-closure
  bound directly (was previously gesturing at thm:naturality, which
  is about rekeying not leakage). Now explicit that cipher closures
  inherit orbit-closure leakage of their exposed operations.
- ex:cipher-bool-closure (Section 2.2): the decode operation's
  framing was corrected. The original text said decode "returns a
  fresh noise value" when invoked on the untrusted machine, which is
  wrong: the cipher bit string is fixed, and the untrusted machine
  simply does not have access to a working decode at all (no $\dec_s$).
  Also added an explicit cross-reference to the Boolean orbit-closure
  leakage of algebraic-cipher-types Ex 5.1: an adversary computing
  AND(b, NOT(b)) obtains a known-False cipher value usable for
  partitioning the cipher-Boolean space.
- ex:cipher-pair (Section 2.2): the phrase "with both projections
  free" was operationally accurate but dangerously close to "free of
  leakage." Disambiguated: projections are free in the operational
  sense (no cipher map invoked), not in the leakage sense
  (componentwise correlation is preserved per
  algebraic-cipher-types Prop 4.1, now cited explicitly).
- Multi-tenant application (Section 8.2): the original claim that
  parties "share cipher values without revealing the underlying
  plaintext to each other" was wrong, since the destination party
  holds its own secret and can decode rekeyed values. Reframed as
  "secret isolation and operational independence": A and B do not
  share secrets, the intermediary's role is finite (one-time r-hat
  construction), and rekeying runs on untrusted infrastructure.
  Plaintext exposure to the destination is acknowledged as inherent.
- Forward secrecy application (Section 8.3): the original statement
  "$s_{\text{new}}$ is no help for decoding values that were rekeyed
  off of $s_{\text{old}}$ before deletion" was incorrect: rekeyed
  values are exactly what $s_{\text{new}}$ decodes. Reframed as
  forward secrecy for *archived* cipher values that exist only in
  the retired space (offline backups, external archives). Made
  explicit that rekeyed-and-still-live values offer no forward
  secrecy under the new secret.

## Key Argument

The cipher-rekeying problem is information-theoretically impossible
for a third party (no decoder under either secret). It is trivial for
the trusted machine (decode then re-encode). The interesting case is
the middle ground: a cipher map constructed by the trusted machine
(who knows both secrets) and applied by the untrusted machine (who
knows neither). This sits in the existing trapdoor-computing
framework with no new primitives required, and the resulting leakage
is just orbit-closure expansion.

## Next Actions

1. **Internal review**: run `/papermill:review` on the draft after a
   few days of letting the writing settle.
2. **Tighten Section 7's analysis**: the bound H(X|view) >= H(X) -
   log_2(n+1) is loose for small n. Investigate when it's tight (e.g.,
   under random-oracle assumptions on the rekeying maps).
3. **Concrete construction example**: walk through a small worked
   example (e.g., 4-element latent type, two secrets, the explicit
   rekeying cipher map) to demonstrate the construction. Currently
   the construction is abstract.
4. **Connection to typed-composition chains**: make explicit that the
   rekeying chain in Section 7.2 is a special case of the typed
   composition chains of algebraic-cipher-types Section 5.5. The
   bound 1+k from there is the same as the n+1 here.
5. **Implementation in the Python cipher-maps library**: a
   `cipher_maps.rekey` module exposing `RekeyingMap` constructor and
   `rekey` operation. This is the natural follow-up artifact.
6. **Venue commitment**: PLAS or TCC depending on whether the
   contribution is positioned as PL-flavored (closures, naturality,
   composition) or crypto-flavored (rekeying primitive, leakage
   analysis). Both are viable.

## Provenance

Per CLAUDE.md at the trapdoor-computing root: this is *not* derived
from ORAM, FHE, or simulation-based crypto definitions. The
information-theoretic bounds come from cipher-map representation
uniformity and orbit closure, both already established in the
ecosystem. The closure framing is from SICP, not from any operational
semantics tradition. The category-theoretic language (functor,
naturality) is standard mathematical machinery applied to an
information-theoretic setting; it is not load-bearing in the proofs.


## Correction amendment: 15 November 2026

Earlier readiness claims and orbit/tag/chain/universal semantic-recovery implications are superseded by [CORRECTIONS-2026-11-15.md](../CORRECTIONS-2026-11-15.md). Read that notice and the shared correction dossier before resuming. The manuscript is not publication-ready; the dated amendment is a bounded repair, not a complete correctness certification.
