# Graph-coloring hardness premise

The original Garey–Johnson–Stockmeyer article, *Some Simplified NP-Complete
Graph Problems*, TCS 1 (1976), 237–267, Theorem 2.1 and its complete proof
on pp. 248–249 were visually inspected in the
[primary article scan](https://www.math.ucdavis.edu/~deloera/MISC/LA-BIBLIO/trunk/JohnsonDavid2.pdf).
It reduces 3-SAT to graph 3-colorability using the clause gadget in Figure 1.
We use only that ordinary graph-coloring hardness result, not its later
planarity or bounded-degree refinements. The structured record gives reading
coverage, the downloaded hash and the unavailable Karp route.

The following elementary bridge is supplied here: adjoin one vertex adjacent
to every vertex of a graph G. The resulting graph is 4-colorable if and only
if G is 3-colorable. One direction assigns the new vertex a fourth color; in
the other direction its color is forbidden on all original vertices. This
is a polynomial transformation, so graph 4-colorability is NP-complete.
The bridge is not presented as a theorem proved by GJS in the inspected pages.

For any later prefix-tree reduction, the resulting graph can be assumed to
have at least three vertices by adding isolated vertices. This preserves
4-colorability and ensures the proposed denominator exponent D−2 is positive.
No planar-graph promise is imposed: all planar graphs are 4-colorable, so
carrying that promise into the next reduction would invalidate the argument.
