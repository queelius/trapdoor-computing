# Original decoding-hardness source: gap closed

The complete original Berlekamp–McEliece–van Tilborg correspondence was
recovered from [CaltechAUTHORS](https://authors.library.caltech.edu/records/aw9vs-ann16)
on 15 October 2026. All of the article, pp. 384–386, was read in extracted text
and checked against all three rendered pages. Adjacent articles on the first
and last scan pages are outside this reading claim. The web fetch still failed
on a redirected file URL; a normal local HTTP download of the same advertised
public file succeeded. No authentication or access restriction was bypassed.

## Exact prior result and transfer

Section III.A, p. 385, defines **COSET WEIGHTS**: given a binary matrix A,
syndrome y, and nonnegative integer w, decide whether xA=y has a solution with
Hamming weight at most w. Its reduction from three-dimensional matching uses
the triple-incidence matrix, the all-one syndrome, and w equal to the size of
one matching part. Every row has three ones. An all-one sum using at most w
rows must cover all 3w coordinates exactly once; conversely a perfect matching
supplies such a sum. Membership in NP is immediate from the candidate vector.

Section IV.2, p. 386, explicitly states that generator-matrix formulations
remain NP-complete through polynomial linear-algebra conversion. To spell out
the conversion needed by our paper: solve bA=y and choose rows of G as a basis
for the kernel of right multiplication by A. Then every solution is b+hG,
and its weight is d_H(hG,b). An inconsistent syndrome gives a fixed no-instance.
The converse takes a parity-check matrix for the row space of G and syndrome
bA. Thus our source problem is precisely a standard decoding problem, not an
unverified change in input representation.

The new paper's biased trie then maps this objective to TV through

    TV(q, q_Uh) = 2^(-k) [N/2 - M/(2W) + d_H(hG,b)/W].

That affine identity is the local, model-specific step. BMT neither formulates
the stopped decoder-law problem nor supplies this embedding. This observation
does not make the embedding historically new: it is a straightforward transfer
of known hardness to the declared graph family. The known projection structure
and ordinary linear consistency still account for the exact algorithm.

## What this source does not prove

Section III.B concerns a codeword of **exactly** a specified weight. Section
IV.3 explicitly leaves the minimum nonzero codeword-weight problem open in
that paper. Do not use the abstract's broad description of code weights to
claim that BMT proved minimum-distance hardness. The present paper requires
only III.A; its existing reduction is unaffected.

No average-case hardness, cryptographic security, unrestricted-rank TV
hardness, or approximation-factor hardness is imported. The saved full-space
counterexample to unrestricted transfer remains decisive. The 2007
Xu–Hassibi proof remains valid corroborating evidence, but is no longer needed
as a substitute for access to the original proof.

## Revision consequence

Replace the broad hardness citation with precise references to BMT Sections
III.A and IV.2. Keep the explicit syndrome-to-generator conversion for readers.
No theorem, algorithm, experiment, or corpus-provenance claim changes. No new
experiment is justified by this source recovery.
