# Preserving alternative support during revocation

Technical note · bounded experimental result

## Question

When one source is withdrawn, which conclusions still have a grounded derivation? A dependency index can locate potentially affected claims, but a claim can have several independent derivations. Cycles can also appear to support themselves after their last external premise disappears.

## Method

The study uses finite positive Horn rules and a set of active base facts. The reference result is the least fixed point computed from the surviving base. A DRed-style procedure overdeletes the affected region and rederives it. RDFLib supplies graph traversal for the dependency index. Compare this with deleting every descendant and with pruning only locally unsupported facts.

Across 400 seeded synthetic cases, full-index rederivation matched the reference in all 400. Deleting descendants falsely retracted 2,367 facts. Local support pruning falsely retained 381 facts, including circular support. With 20% of dependency incidences omitted, rederivation matched 369 cases and falsely retained 84 facts. These counts aggregate facts across cases.

In matched topology controls with 200 cases per topology, omitting 20% of incidences yielded 131, 22, 79 and 56 falsely retained facts for sparse acyclic, dense acyclic, sparse recursive and dense recursive rules respectively. The corresponding exact case counts were 137, 181, 168 and 182. Index completeness matters, and topology changes sensitivity. These are synthetic results, not estimates of real-world rates.

## Boundaries

The model has no negation, probabilities, temporal inference or semantic interpretation. The deletion is known, rules are fixed and the reference has complete inputs. No performance advantage over a production engine has been measured. A permission requires an independently valid grant for the exact principal, action, resource and time. A scientific derivation cannot create a grant. The permission controls are illustrative checks, not a security certification.

The method draws on [assumption-based truth maintenance](https://www.dekleer.org/Publications/An%20Assumption-Based%20TMS.pdf), [AGM belief revision](https://plato.stanford.edu/archives/spr2024/entries/logic-belief-revision/), [provenance semirings](https://www.cs.ucdavis.edu/~green/papers/pods07.pdf) and [delete-and-rederive view maintenance](https://www.cs.columbia.edu/~gravano/Qual/Papers/13%20-%20Maintaining%20Views%20Incrementally.pdf). [ProvSQL](https://provsql.org/) offers a PostgreSQL implementation of provenance tracking. This study did not run ProvSQL.

## Next test

Use an existing provenance engine on independently authored cases with alternative support, hidden dependencies, ambiguous source identity and expiring grants. Compare full recomputation and incremental repair under matched cost. Record false retention, false retraction, affected consumers and unresolved authorization. Ask independent researchers to challenge the rule and source assumptions.

## Bounded provenance refresh

A follow-up simulation queried the complete outgoing dependencies of selected nodes, starting with the withdrawn source. On 300 sparse and 300 dense networks with 25% of observed edges omitted, a budget of six queries gave exact results in 282 sparse cases for random frontier selection and 279 for reach prioritization. The corresponding dense counts were 290 and 294. False retained facts were 36 and 47 in sparse networks, and 55 and 41 in dense networks. The priority heuristic can underperform random selection.

A fully queried reachable frontier is sufficient under the assumed complete lookup contract. Only 52 sparse and 4 dense cases met that condition with the budget. The experiment assumes fixed positive rules and authoritative lookups. It does not measure real lookup costs or establish performance on natural provenance. The two policies were run by the same research team.
