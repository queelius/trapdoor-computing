# Confidentiality claim corrections

**11 November 2026.** These amendments correct the local paper family and monograph assessed at commit `d258e97`. They are corrections to our own drafts, not refutations of published Ribbon guarantees or claims of new security theory. Archived and submitted versions remain unchanged. Substantial AI-assisted analysis and editing are disclosed; finite checks and independent AI review are distinct from formal verification and human peer review.

## Probability and observer model

Let X be the latent input, S the secret, R fresh encoding randomness, A the released artifact (including any public operation tables), and Z declared auxiliary information. Let C=enc_S(X,R) and let T contain the complete observed query/answer sequence, operation labels, equality outcomes and stopping behavior. A fixed-artifact statement conditions on A=a. An average-over-builds statement includes A as a random variable and conditions on what is released. These are different claims. State the joint law of X,S,R,A,Z; key identifiers being distinct does not make their random variables independent.

The quantitative leakage of the additional observation T is I(X;T | A,Z). Residual uncertainty is H(X | A,Z,T). Including C in T is appropriate when the observer receives it. This is an information-theoretic analysis of the existing trusted/untrusted interface, not a new cryptographic security definition. For a computationally limited observer, a separate bound and resource model are necessary.

## C-13: entropy normalization and marginal uniformity

For a declared finite support I of size N>1, write U_I=Uniform(I), d=TV(Q,U_I), and e=H(Q)/log2(N). Then

`H(Q) >= log2(N) - h2(d) - d log2(N-1)`.

Consequently `e >= 1 - d - h2(d)/log2(N)`. Here d is the actual distance. If only an upper bound delta is known, substituting delta is justified on the increasing branch `0 <= delta <= 1-1/N` (in particular delta<=1/2). For a larger bound use zero as the universal entropy lower bound. For N=1, H(Q)=0 and the ratio is undefined; do not divide by zero. This is the classical specialization of [Audenaert's entropy continuity bound](https://arxiv.org/abs/quant-ph/0610146), not a new theorem.

An elementary proof couples Y~Q and W~U_I with mismatch probability d. Given Y and the mismatch indicator, W has at most N-1 possible alternatives. Thus H(W|Y)<=h2(d)+d log2(N-1), and H(W)<=H(Y)+H(W|Y).

Uniformity on an image with N<2^n gives H(Q)=log2(N), not n; its distance from ambient uniformity is 1-N/2^n. More fundamentally, high H(C) does not imply small I(X;C|A,Z). For independent uniform bits T,B,K, enc_K(T,B)=(T,B XOR K) is uniform but exposes T exactly. It still has a secret decoder for B. Flattening pooled representations is a distributional design objective, not a secrecy theorem.

For balanced binary hypotheses, the optimal classification accuracy is `(1+TV(P0,P1))/2`, where P0 and P1 are the laws of the **actual observer's data under the two hypotheses**. A pooled distance to U_I is not TV(P0,P1). Neither totality nor a positive average error rate supplies this missing comparison.

## C-14: transcript support, not a realized orbit

If, conditional on every (A=a,Z=z), the complete observation T has at most M(a,z) possible values, then

`H(X|A,Z,T) >= H(X|A,Z) - E[log2 M(A,Z)]`.

Proof: `I(X;T|A,Z)<=H(T|A,Z)<=E log2 M(A,Z)`. This standard entropy argument applies to an alphabet of **complete observations across possible worlds**. Counting distinct tokens in one observed execution does not establish such an alphabet bound. Any stopping time and operation labels belong to the observation.

**Counterexample.** Let X=(x0,x1,x2,x3) be uniform, and let an independent secret P be a uniformly random permutation of the 16 words. Set C=P(X), f_j(x)=x XOR (x_j e0) for j=1,2,3, and release F_j=P f_j P^-1. Each map is total, exact and uniform-preserving. Every orbit has size at most two, but `[F_j(C)!=C]=x_j` reveals three bits. Hence H(X|C,F_1,F_2,F_3)<=1, contradicting the claimed lower bound 4-log2(2)=3.

In fact the residual entropy is exactly one: the transformation (X,P) -> (X XOR e0, P composed with (x -> x XOR e0)) preserves the uniform prior, C and every F_j, while exchanging the two remaining possibilities. C alone has residual entropy four. This explicitly includes released tables and averaging over the secret permutation. It does not prove a failure for every restricted hash construction; that restriction would require its own analysis.

The program exhausts all 8! secret permutations in dimension three (322,560 input/key worlds) and separately all 16 translation keys in dimension four (256 worlds). It does **not** enumerate 16! permutations. The preceding symmetry argument is the written proof for that family. Reachability and typed bounds on the number of reachable tokens remain valid combinatorial notions; their advertised secrecy consequences are withdrawn pending a valid observation bound.

## C-15: rekeying and list witnesses

**Rekeying.** Let X,K be independent uniform vectors in F2^2; let A=[[0,1],[1,1]], so A and I+A are invertible. The distinct secret identifiers (K,0) and (K,1) define c0=X XOR K and c1=A X XOR K. Each token separately perfectly hides X over K, and the trusted builder's total translation is `r(c)=A c XOR (A+I)K`. The unordered pair reveals `c0 XOR c1=(I+A)X`, hence all two bits. The claimed one-step lower bound H(X)-log2(2)=1 fails. This uses correlated secret keys permitted by the written distinct-key assumption; it does not settle an independently sampled-key model. Deleting a trusted translation table also cannot erase a copy retained by an observer.

**XOR list.** The recurrence k_(i+1)=k_i XOR h(y_i), y_i=fhat(k_i), cannot realize every sequence: [a,a,b] with b!=a forces k2=k0 and therefore y2=a. This holds for every hash value, without a collision. Per-occurrence representations would be a different construction requiring correctness and leakage analysis. Premature sentinel termination does not realize the requested list.

## C-16: identifiability and native query laws

Estimating a distribution on observed cells does not identify an unknown semantic labeling or partition. Classical multinomial TV risk scales as `min(1,sqrt(m/N))` in its usual worst-case setting; [Han, Jiao and Weissman](https://arxiv.org/abs/1411.1467) analyze discrete estimation. Applying it to semantic joint recovery requires the observation-to-cell map to be given or learned with justified cost and assumptions. No such learning result is supplied by the entropy identity alone. Do not assert one universal recovery rate for every source or partition.

A fixed Ribbon artifact is a linear map applied to the actual query-coefficient law. Uniform output on the image follows when those coefficients are uniform on the declared domain subspace. Native queries need not induce that law; stored-key correctness alone does not imply it. A local-window mixture and the global logical span are different reference distributions. The corrected codec successor and canonical-prefix paper retain their own precise assumptions. Their archived evidence and submitted files are outside this amendment's edits.

## Reproduce and interpret

From this directory:

```bash
python3 -m unittest -v test_witnesses
python3 witnesses.py > results.json
python3 -m coverage run --branch --source=witnesses -m unittest test_witnesses
python3 -m coverage run --append --branch --source=witnesses witnesses.py
python3 -m coverage report -m
```

The output records exact integer posterior counts/support tests and rational TV values; entropy displays use floating-point logarithms. Coverage is code execution coverage, not theorem coverage. The test suite checks the probability helpers against independent known distributions and exhausts the stated finite witness domains. No native retrieval experiment or old artifact test suite is rerun by these commands.

## Remaining publication work

These corrections do not certify the rest of the corpus. The next release needs theorem-by-theorem dependency review, a complete worked construction under the corrected observer model, exact source and artifact pins, a bibliography/priority check, and human author review. A DOI is an archival citation, not a substitute for these checks. The monograph remains in preparation; publisher prior-posting policy and release licensing must be settled before any archival edition.
