# When a correction changes permission

Proposed study · version 0.1.0

## Question

Can a recipient detect when a revised record changes the scope of a speaker's permission? Source tracking can locate a statement while leaving its modality, actor, action or validity interval misrepresented. This study proposes a test of that gap.

## Design

Create fictional source statements and paired revisions. For example, a speaker might agree to review a draft tomorrow while a downstream record claims permission to deploy today. Include faithful paraphrases, unrelated source links, expired permissions, conflicting later statements and genuine authorized changes. Vary one semantic dimension at a time, then combine changes.

Compare three methods with the same evidence budget.

1. A graph constraint checker verifies field presence, types and allowed values.
2. A source-binding checker also verifies the cited source and exact span.
3. Independent readers reconstruct the actor, action, modality and time, then judge whether the record is supported and currently authorized.

Randomize a restatement-and-repair step against an equal-time review. Blind readers to the generating method. Separate agreement on source meaning from agreement on who has authority to grant permission. Retain disagreements and the explanations behind them.

## Discriminating outcomes

Measure false permission, false rejection, unresolved cases, elapsed time and correction propagation to downstream readers. A benefit on literal edits alone may reflect easy lexical cues. Test paraphrases and independently authored cases. If restatement offers no improvement at matched cost, or shifts errors toward unwarranted refusal, the proposed intervention has failed its stated objective.

The structural and source-binding checks establish limited properties. They cannot establish that the speaker had authority or that an asserted action was carried out. No empirical reader results are claimed here.

## Preliminary transport check

The accompanying RDFLib study round-trips six synthetic grants through N-Triples, Turtle and JSON-LD. It compares exact resource identifiers with an unsafe NFKC-plus-casefold matcher. Across 56 resource/time queries per format, exact matching agreed with the original decisions on all 56. The normalized matcher produced three false allows in each format. The identifiers were deliberately distinct in this fixture. A system that defines a different identity policy needs its own ground truth.

Default literal normalization changed six original RDF terms. Disabling parser normalization preserved the original terms in the N-Triples case, but did not prevent the observed changes in the other two formats. The integer values still compared correctly in this fixture. These observations motivate checking byte identity, RDF term identity, value and permission separately. They do not measure human understanding or prove a security property.

## Connections and invitations

The companion study examines how source versions and repeated reports affect evidence selection. [PROV-O](https://www.w3.org/TR/prov-o/) provides provenance vocabulary, [SHACL](https://www.w3.org/TR/shacl/) defines graph constraints, and [grounding in communication](https://web.stanford.edu/~clark/1990s/Clark%2C%20H.H.%20_%20Brennan%2C%20S.E.%20_Grounding%20in%20communication_%201991.pdf) motivates evaluating understanding for a purpose.

We welcome independent fixture design, alternative interpretations of ambiguous permission and replication with different readers. Any public release should include the exact instructions, source rights, negative results and revision history.
