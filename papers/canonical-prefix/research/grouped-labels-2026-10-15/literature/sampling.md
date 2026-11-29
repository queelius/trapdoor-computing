**Grouped-label sampling comparison, 15 October 2026.** Baseline
`9186ad62a7f867768451c733d980cfb08d6d6623`, branch
`codex/finite-trapdoor-framework`. This pass reads six primary texts, including
reused captures read afresh for the grouped-label question. The
[catalog](sampling-sources.json) records queries, versions, inspected locations,
local files, hashes, and gaps. No experiment or structural-family investigation
was performed.

**Gate assessment: continue only with the fixed-tree synthesis question.**
Repeated labels, reciprocal-power refinements of their masses, and optimizing
such refinements are already explicit in classical homophonic coding and DDG
sampling. None of the six inspected texts supplies an equivalent solution with
all of the present constraints. That is a bounded model comparison, not a
historical novelty finding. A useful new result would need to solve or delimit
the choice of a realizable refinement under the fixed physical prefixes and
homogeneous linear source, with minimum dimension as its objective. Merely
applying binary expansions to the two semantic probabilities is insufficient.

The input here is an explicit complete finite binary prefix tree `T`, fixed
leaf grouping `g: leaves(T) -> {0,1}`, maximum depth `D <= L`, and exact rational
`p`. The unknown is `U <= F_2^L`; `X` is uniform on `U`; the requirement is
`Pr[g(d(X))=1]=p`; rank zero is allowed and affine translates are excluded.
The denominator and explicit-tree encoding lengths are part of the input.
Neither a freely synthesized DDG tree nor an exponentially expanded truth
table is the stated input.

**Primary passages and their actual scope.**

| Text | Passages read for this question | Input, freedom, and objective |
| --- | --- | --- |
| [Jendal–Kuhn–Massey, EUROCRYPT'89 proceedings (1990)](https://www.isiweb.ee.ethz.ch/archive/massey_pub/pdf/BI316.pdf) | Author PDF §§3–5, pp. 4–11; Proposition 2 and proof, pp. 7–8; Proposition 3 and preceding proof, pp. 8–9; Proposition 5 and construction, pp. 10–11. | Given a message law, choose homophones and prefix codewords; minimize expected codeword length. No prescribed physical tree or binary-subspace fitting condition. |
| [da Rocha–Massey (1997)](https://www.isiweb.ee.ethz.ch/archive/massey_pub/pdf/BI635.pdf) | Complete one-page paper, especially Theorem 1 and proof; Theorem 2 and derivation. | Corrects the entropy-overhead proof for optimum homophonic coding; same free-codeword model. |
| [Devroye, *Non-Uniform Random Variate Generation* (1986), XV](https://luc.devroye.org/chapter_fifteen_1.pdf) | §2.1, p. 771; Theorem 2.1 and proof, pp. 772–773; Theorem 3.1 and proof, pp. 778–779. | Given output probabilities, construct a DDG tree driven by independent fair bits; optimize expected bit count and all stopping-time tails. |
| [Saad–Freer–Rinard–Mansinghka, FLDR (2020)](https://proceedings.mlr.press/v108/saad20a/saad20a.pdf) | §2, PDF pp. 2–3, model, Theorem 2.1, Examples 2.2–2.3, Definition 2.4; §4 dyadic proposal and Algorithm 2, PDF p. 4. | Integer weights specify the law; sampling structure is designed, with unbounded fresh-bit access and possible rejection. Expected bit count and storage are separate costs. |
| [Mihaljević–Oggier–Imai, arXiv:1012.5895v1](https://arxiv.org/pdf/1012.5895v1) | §2.1, pp. 2–3, equations (1)–(3); §4–4.2, pp. 10–11. | Choose a linear encoder for messages plus random padding, alongside error correction; design criteria concern security and sparse implementation. No target stopped-tree law. |
| [Towell, *Entropy Maps*, pinned 2024 Git source](https://github.com/queelius/bernoulli_data_type/blob/7fb8d42f84f8c513a55ac20a53f3fc9d964b3bfa/entropy-maps-paper/entropy-map.Rmd) | Rmd lines 19–42, 44–95, 258–285; metadata lines 1–16. | Given a function and input constraints, choose multiple acceptance prefixes and search hash seeds; aims concern storage and asymmetric error. No source-subspace optimizer. |

JKM's Proposition 2 identifies the homophone entropy and its conditional
overhead. Proposition 3 chooses the binary-expansion refinement: two equal
homophone masses for one message can be replaced by their sum, lowering
entropy. The proof can do this because codewords are then chosen freely.
Its §5 implementation may restart a fair-bit traversal to realize conditional
probabilities such as `8/13`; it is not a finite fixed-seed construction.
The downloaded author copy has a 16 July 1996 fallacy annotation on p. 9;
its final p. 14 is blank, so the promised appended correction is unavailable
in those bytes. The separate 1997 text supplies the corrected proof using
successive conditional-mass ratios at most `1/2`. This audit relies on neither
the annotated false inequality nor the papers' cryptographic claims.

Devroye's proof is especially decisive about tree freedom. Binary digits set
the number `t_i(j)` of leaves bearing label `i` at fair-bit depth `j`.
Existence follows by checking nonnegative remaining internal-node counts
`b(j)+t(j)=2b(j-1)`. This establishes some appropriate labeled tree; it never
places leaves at prescribed physical words. Theorem 3.1 is Devroye's authored
exposition of Knuth–Yao results, not a newly recovered original Knuth–Yao text.

FLDR writes a semantic probability as the sum of `2^{-depth}` over all leaves
with that label. Its Definition 2.4 also allows a finite encoding with back
edges for an infinite execution tree. Consequently its finite encoded depth
must not be equated with a bounded number of independent seed bits. The
rejection algorithm and experimental claims beyond the specified passages
were not audited.

The linear-homophonic near match needs separate treatment. In
Mihaljević–Oggier–Imai, equation (2) is `[a || u]G_H`, with random padding `u`
and invertible `G_H`. For fixed `a`, this is a uniform affine coset of the
padding-row span; for `a=0` it is linear. This last observation is a direct
algebraic deduction, not their claimed solution to the present task. Their
decoder recovers the message, and §§4–4.2 optimize different matrix criteria.
No LPN reduction or rank-design assertion is transferred here. The arXiv
version is v1, submitted 29 December 2010; the PDF title page displays
13 November 2018, which is recorded as a distinct internal date rather than
silently replacing the version date.

**What survives, and what remains to solve.** The following deductions use
the current distinct-leaf theorem and elementary counting; they are not
attributed as new theorems to the literature above.

Let `V=d(X)` be the leaf identity and `Y=g(V)`. Every candidate source supplies
a leaf law `q` refining `(1-p,p)`. Contracting its deterministic physical
transitions gives a fair-bit DDG tree whose repeated semantic labels have law
`Y`. Its expected fair-bit consumption is `H(V)=H(Y)+H(V|Y)`, whereas the
fixed seed cost is its source dimension. Homophonic refinement exposes the
same conditional-entropy overhead, but optimizing that overhead over freely
chosen words does not optimize dimension over allowed `U`.

For a concrete separation, take the full depth-two tree and label
`00,01,10` by `1`, and `11` by `0`; set `p=3/4`. The full plane realizes it,
with all four leaf masses `1/4` and rank two. The unrestricted optimum DDG
refinement instead uses masses `1/2,1/4` for label `1` and `1/4` for label
`0`, with expected cost `3/2` instead of `2`. That refinement cannot occur
on these four fixed length-two leaves: a uniform linear source gives equal
positive masses to length-two words. Nevertheless the grouped instance is
feasible. Thus rejecting the classical optimum refinement does not reject
the grouped instance, and choosing that single refinement before running the
distinct-leaf recognizer is invalid. This is an analytical example, not an
enumeration or experiment.

More exactly, let `C_T(q)` denote the existing distinct-leaf feasibility
criterion. Then the grouped optimum is the reformulation

`min { -log2(min_{q(v)>0} q(v)) : C_T(q), sum_{g(v)=1} q(v)=p }`,

with value `+infinity` if the feasible set is empty. The theorem supplies a
polynomial checker and sharp rank once `q` is supplied. It does not supply a
polynomial method to choose `q`; the displayed minimization is not such an
algorithm. In particular, choices of zero-mass leaves, shared fair levels,
and homogeneous parity continuations are coupled across the tree.

Equivalently, define the fixed set
`A={z in F_2^D : g(d(z))=1}`, represented by the input prefix cylinders.
Projecting `U` onto its first `D` coordinates preserves the output law and
cannot increase dimension; conversely append zeros to a subspace of
`F_2^D`. Hence the task is minimum-dimensional `W <= F_2^D` with
`|W intersect A|=p*2^{dim W}`. This equivalence does not authorize expansion
of `A` into its possibly exponential truth table.

If `p=a/2^k` in lowest terms with `0<p<1`, counting gives `dim W >= k`;
non-dyadic `p` is impossible. These familiar necessary conditions do not
establish fixed-tree feasibility. In dimension zero, the only source is
`{0}`, with output `g(d(0))`. In particular a target point mass at the other
label is impossible at *every* rank, because every linear subspace contains
zero with positive probability. Allowing an affine point would change this
conclusion and the problem.

**Connection to the author's earlier work.** The pinned Entropy Maps text
already assigns multiple acceptance prefixes to one semantic value and
sums their uniform-hash mass to the prescribed semantic probability
(lines 19–42). Its Bernoulli set example already uses two semantic labels
and asymmetric error (44–95); global and bucketed seed search appear in
258–285. These are direct precursors to grouped acceptance regions. Its
asserted exact Shannon cost is not established for general finite prefix
decoding: the identity above includes `H(V|Y)`. The old seed search selects a
hash satisfying input/output constraints; the present task selects a uniform
linear source for a fixed decoder. Neither can be credited with the other's
algorithm. Provenance establishes a pinned commit dated 19 February 2024,
not first public disclosure; frontmatter says 2021-06-17 and the blog says
2024-02-18. The [earlier provenance audit](../../exploration/provenance.md)
documents this discrepancy.

**Bounded next candidate and limits.** One plausible family for a separate
investigation is trees with a bounded number of live internal nodes per
physical depth, beginning with comb trees. The DDG proof suggests counting
remaining branches while the current theorem identifies which additional
linear consistency information must be retained. No tractability claim,
algorithm, family theorem, or experiment is supplied here. General fixed-tree
complexity and possible equivalent formulations outside the inspected texts
remain open in this audit. The original 1976 Knuth–Yao chapter remains unread;
the previous access gap was not silently converted into a completed reading.
No manuscript, existing catalog, historical source, or repository guidance was
edited; no commit or external message was made.
