# Fixed grouped-label realization

## Exact input and observer

The input is a finite **explicit**, complete binary prefix tree T with maximum
depth D, a fixed leaf map g: leaves(T) -> {0,1}, and an exact rational target
p in [0,1]. Words have width L >= D. A source is a binary linear subspace
U <= F_2^L, including zero, sampled uniformly on its distinct elements.
The observer sees only f(X) = g(d_T(X)); different leaves with the same label
are indistinguishable. There are no prescribed training representatives or
native-query assumptions in this problem. Rank zero is permitted.

Projection to the first D coordinates preserves the law and cannot increase
rank. Conversely, zero extension embeds any source in F_2^D into F_2^L.
Thus both feasibility and minimum rank can be studied at width D. An explicit
width-L witness costs O(Lr) bits; a width-D basis with implicit zero tails
avoids silently claiming that cost is polynomial in a binary encoding of L.

Every realizable p is dyadic. If its reduced denominator is 2^k, any witness
has rank at least k. This is only a lower bound for grouped observations.
For p=0 or 1, rank zero realizes precisely the label of the all-zero path;
the other constant law is impossible because zero always has positive mass.

## Two exact formulations

For each leaf v, let C_v be its prefix cylinder. A candidate basis for U
gives leaf mass

    q_U(v) = 0                         if U intersect C_v is empty,
             2^(-rank(pi_depth(v) U)) otherwise.

The word "empty" is decisive here: an intersection consisting of the zero
word is nonempty and contributes mass. Compute consistency and projection
rank by binary elimination, then sum q_U(v) over g(v)=1. Each mass has at
most D+1 ordinary binary denominator bits; exact rational arithmetic stays polynomial
in tree size, D and the input rational bit length. In particular, a basis is
a polynomial-size, polynomial-time-verifiable certificate of feasibility.
The same verifier handles a supplied upper bound on dimension.

Equivalently choose a leaf refinement q with grouped sum p, then apply the
existing distinct-leaf inverse theorem. Each q(v) must be zero or 2^(-j),
0 <= j <= depth(v), and the active-prefix fair/deterministic conditions and
homogeneous interpolation equations must hold. For each feasible refinement
its minimum rank is the largest j used. Minimizing that quantity **over
refinements** is the new optimization; the old theorem does not perform it.

The existing pointwise canonicalization still preserves grouped labels,
because it preserves every leaf. Therefore some minimum grouped witness is
spanned by canonical leaf words. Enumerating all such spans is an exact finite
alternative, not a polynomial-time algorithm in the general explicit input.

## What changes from sampling and from the author's precursor

Homophonic coding and repeated-label DDG trees already split semantic masses
among several codewords. They ordinarily choose the code/tree and optimize
expected length or entropy, whereas this problem fixes the physical tree
and its grouping and restricts the source to a homogeneous linear image.
The cost here is fixed seed dimension; expected stopping length and physical
decoder reads are different costs.

The pinned 2024 entropy-map draft supplies the multiple-prefix construction
motivation. Its hash-seed search with training constraints does not supply a
uniform-linear-source theorem. Conversely, the present problem has no proved
native retrieval correspondence or security conclusion. New derivations in
this dossier are dated to this investigation, not to the older draft.
