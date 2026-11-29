# Proposed canonical amendments, not applied

Prepared 2026-11-15 for scoped application by the integrating editor. These passages state elementary correctness conditions. They do not alter the framework's privacy model or certify the other properties. The proof and exact counterexamples are in README.md.

## Property 4 replacement

#### Property 4: Compatible composition

Total token maps with matching token widths compose as total functions. Correctness of the composite requires a semantic interface and error bounds under the actual execution law.

Let `f_i : X_(i-1) -> X_i` be latent functions, let `T_i` be the token after evaluating stage i, and put `x_i=f_i(x_(i-1))`. At each boundary specify disjoint classes `C_i(x)` of tokens representing x. These classes must be included in the input classes covered by the next stage's correctness contract; at the final boundary, membership in `C_m(x)` must imply that trusted decoding returns x. Require `T_0 in C_0(x_0)` almost surely. An exact codec adapter can establish this interface; an approximate adapter needs its own error budget.

For a declared joint law of input, encoding randomness and any build/runtime randomness, define `G_i` to mean that every stage through i has produced a token in the correct class, with `G_0` the sure event. For budgets `eta_i in [0,1]`, if, whenever `P(G_(i-1))>0`,

$$\Pr[T_i\notin C_i(x_i)\mid G_{i-1}]\leq\eta_i,$$

then

$$\Pr[\text{final decoded result is wrong}]
\leq 1-\prod_{i=1}^{m}(1-\eta_i).$$

The eta_i here are conditional execution budgets. Property 3's standalone uniform-average rates may be used only after proving that they bound these conditional probabilities. Equal bit width, independent seed names, or fresh representations alone do not establish that fact. The result bounds correctness; it makes no assertion about preservation of representation uniformity, native noise-output laws, or confidentiality.

## Section 3 replacement

## 3. Composition correctness

The error of a chain can be bounded from stage-wise guarantees when each guarantee applies to the input law that actually reaches that stage. This is an application of the conditional-probability chain rule, not a consequence of totality alone. Use the compatible semantic classes and the joint probability experiment specified in Property 4.

### 3.1 Conditional stage bound

**Proposition.** Suppose the chain has compatible semantic token classes, a correct initial encoding, and budgets `eta_i in [0,1]` satisfying conditional stage failure bounds

$$\Pr[T_i\notin C_i(x_i)\mid G_{i-1}]\leq\eta_i\qquad
\text{whenever }\Pr[G_{i-1}]>0.$$

Then its final decoding error is at most `1-product_i(1-eta_i)`.

**Proof.** The probability of a correct prefix obeys

$$\Pr[G_i]\geq(1-\eta_i)\Pr[G_{i-1}].$$

This also holds when the prefix probability is zero. Inducting from `P(G_0)=1` gives `P(G_m)>=product_i(1-eta_i)`. Final decoding is correct on `G_m`, so taking complements proves the result.

Mutual independence of the relevant stage-success events with the stated marginal bounds is a sufficient special case. Independence across different input elements is a different condition and does not establish the stage bounds for a chain. No independence assumption is needed once the conditional bounds are proved.

### 3.2 Why standalone average rates do not suffice

For a fixed downstream map, the reference law in its standalone correctness experiment can differ from the law delivered by its predecessor. For example, take identity token codecs on `{0,1,2,3}`. Let the first map compute the constant zero exactly. Let the second approximate identity by sending 0 to 1 and fixing the other values. Its error under a uniform standalone input is 1/4, but the composition fails on every input. The product bound with those standalone rates would incorrectly predict error at most 1/4.

A fresh uniform representation conditional on a latent value does not make that latent value uniform. Conditioning on upstream correctness can also change the incoming law even when the ideal unconditioned intermediate law matches the standalone reference. The contract must therefore cover latent values, representation choices, relevant build state, and the conditioning used by the proof.

One sufficient transfer rule is explicit distributional control. If the same bounded failure function has mean at most eta_i under reference law mu_i, and the actual incoming law conditional on a correct prefix is nu_i with `TV(nu_i,mu_i)<=delta_i`, then its conditional mean is at most `min(1,eta_i+delta_i)`. Insert these corrected budgets in the proposition. The laws must contain all state affecting the evaluation kernel; a token marginal alone may omit important correlations.

Semantic compatibility is separate. Two identity tables on one-bit tokens can each be exact under their own codecs while their composition is always wrong: use `enc_1(x)=dec_1(x)=x`, but `enc_2(x)=dec_2(x)=1-x`. Correct composition needs agreement on what the shared tokens mean, or a verified adapter.

### 3.3 Masking, equality, and a worked chain

Every stage being correct is sufficient for final correctness, but need not be necessary. For actual conditional rates q_i, positive prefix probabilities give

$$\Pr[\text{final error}]
=1-\prod_i(1-q_i)-M,$$

where `M` is the probability of final correctness after some earlier stage was incorrect. The product bound with advertised budgets is an equality only when its prefix-success bound is saturated and `M=0`. Two independent bit flips, each of probability 1/4, have any-error probability 7/16 but final error 3/8 because double flips cancel.

For a fully specified instructional example, encode a latent bit v as `(v,r_1,r_2,r_3,b)`, with independent uniform `r_i in {0,...,99}` and initial `b=0`. Each latent stage is identity. Stage i preserves v and the r's and sets b to one if it was already one or `r_i<a_i`, for `(a_1,a_2,a_3)=(1,2,1)`. The decoder returns v when b=0 and bottom otherwise. Extend unused fixed-width bit strings to a chosen bad token, making the tables total. Earlier success constrains only earlier r's, so each next r remains uniform. The stage budgets are `(0.01,0.02,0.01)` under the required conditional law, and the absorbing bad flag prevents masking. Thus

$$\Pr[\text{final error}]
=1-(0.99)(0.98)(0.99)=0.039502.$$

This example exposes v and its bad flag and is used solely to explain correctness accounting. It is not a confidentiality construction. A chain with these budgets in general has error **at most** 0.039502. Tables using `1-(1-eta)^m` should be labeled as error upper bounds unless equality assumptions are established.

**Prior art.** The chain rule and union bound are elementary probability. See the MIT 6.S060 *Probability Review* (2021), sections 1.3-1.4, and Barthe et al., *A Program Logic for Union Bounds* (ICALP 2016), DOI `10.4230/LIPIcs.ICALP.2016.107`, for compositional correctness with explicit preconditions. Barthe et al., *A Program Logic for Probabilistic Programs* (ESOP 2018), also treats intermediate distributional assertions. These comparisons concern correctness reasoning; they do not introduce a different privacy definition into this framework.

## Mandatory dependent cleanup

In section 1A.1 replace the paragraph beginning **Consequence for cipher maps** by:

> Element-wise factorization controls the stated joint model across elements. It does not alone establish correctness of a chain evaluated on intermediate tokens. The finite-chain bound in section 3 instead uses stage-wise failure bounds conditional on every earlier stage being correct, together with compatible semantic token classes. Mutual independence of the relevant stage-success events is one sufficient special case. Downstream masking can make final error smaller than the probability of any stage error.

In the section 1A.2 parameter table, replace the equality-based composition row by the conditional bound `P(final error)<=1-product_i(1-eta_i)`, explicitly referring to section 3's hypotheses. In book Appendix A remove the claim that the inequality is the book's own refinement, and replace its cross-element-to-cross-stage inference by the same distinction. This cleanup prevents the earlier unconditional inference from silently overriding the corrected proposition.
