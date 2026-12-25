# Coordination certificates under incomplete constraints

Review candidate · mathematical application and synthetic experiment

## Established result

For a finite simple undirected graph, give each edge a bit `b(u,v)`. Seek vertex bits satisfying `x(u) XOR x(v) = b(u,v)`. A solution exists exactly when the XOR around every cycle is zero. This is the balance criterion for signed graphs, with negative edges corresponding to bit one. It is established mathematics.

Necessity follows by cancelling each vertex bit twice around a cycle. For sufficiency, set a root in each component to zero and assign other vertices the XOR along a root path. The cycle condition makes the assignment path independent. A contradictory edge yields an odd closed walk, which contains a negative cycle.

## Application

When each participant can choose a local binary response from its observation, vertices can represent observation states and edges can represent pairwise parity requirements. The graph must accurately encode the task. This model does not cover arbitrary agents, intentions or communication protocols. A contradictory cycle is a checkable explanation of impossibility for the encoded constraints.

We enumerated 59,809 labeled graphs on one to five vertices, checking the constructive solver against brute force. At five vertices, 13,729 were feasible and 45,320 infeasible. Across 320,120 single-edge omissions from infeasible five-vertex graphs, 53,960 reduced graphs appeared feasible. This conditional enumeration does not estimate a real missing-data rate.

## Repair is a separate problem

The minimum cost of violated edges is a weighted frustration problem. An exact solution can be expensive. A local heuristic repeatedly removes the cheapest edge in a witnessed negative cycle. We compared it with exact enumeration on 600 synthetic eight-vertex graphs with positive integer weights. At edge densities 0.25, 0.60 and 0.90, the heuristic's final assignment had greater cost than optimal in 11, 99 and 145 of 200 cases respectively. Mean excess costs were 0.15, 1.83 and 4.76. The random graph distribution and weights are illustrative.

With 20% of edges hidden from planning, a plan violated an unremoved full-graph constraint in 103, 177 and 188 cases respectively. This tests one arbitrary component assignment policy. Hidden constraints can invalidate a certificate based on the observed graph. Removing a constraint is a modeling intervention, and requires separate justification when constraints represent legitimate obligations.

## Questions for independent work

Compare repair heuristics with exact solvers on structured observation graphs. Measure certificate size, cost of obtaining missing observations, and harm from relaxing protected constraints. A good test would distinguish a genuinely incompatible task from a missing communication channel. Ask whether alternative channels change the graph more cheaply than abandoning a constraint.

Prior art includes [Harary's balance theorem](https://doi.org/10.1307/MMJ/1028989917), [Zaslavsky's signed-graph glossary](https://people.math.binghamton.edu/zaslav/Bsg/glossary.html) and work on [frustration in signed graphs](https://pmc.ncbi.nlm.nih.gov/articles/PMC11079570/). The contribution is the proposed application and bounded comparison. We make no novelty claim for balance, frustration or XOR satisfiability.

The accompanying scripts provide the enumeration and repair comparisons. We invite independent verification, counterexamples and alternative observation models.
