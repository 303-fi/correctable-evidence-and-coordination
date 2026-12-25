"""Measure RDF transport effects on synthetic scoped grant records."""
import json
import unicodedata
from collections import Counter
import rdflib
from rdflib import Graph, Namespace, Literal, RDF, XSD

E = Namespace("urn:representation-study:")

def fixture():
    g = Graph()
    # Distinct resource identifiers are intentionally preserved as strings.
    for i, resource in enumerate(("A", "Ａ", "é", "e\u0301", "Case", "case")):
        s = E["grant"+str(i)]
        for p, o in ((RDF.type, E.Grant), (E.principal, Literal("reader")),
                     (E.action, Literal("read")), (E.resource, Literal(resource)),
                     (E.end, Literal("0"+str(i+5), datatype=XSD.integer, normalize=False))):
            g.add((s,p,o))
    return g

def decision(g, resource, time, normalize=False):
    norm = (lambda s: unicodedata.normalize("NFKC",s).casefold()) if normalize else (lambda s:s)
    for s in g.subjects(RDF.type, E.Grant):
        if (str(g.value(s,E.principal)) == "reader" and
            str(g.value(s,E.action)) == "read" and
            norm(str(g.value(s,E.resource))) == norm(resource) and
            time < int(g.value(s,E.end))):
            return True
    return False

def run():
    original = fixture()
    resources = ["A","Ａ","é","e\u0301","Case","case","missing"]
    result = {}
    for fmt in ("nt","turtle","json-ld"):
        for normalize in (True, False):
            rdflib.NORMALIZE_LITERALS = normalize
            parsed = Graph().parse(data=original.serialize(format=fmt),format=fmt)
            changed_terms = len(set(original) - set(parsed))
            counts = Counter()
            for resource in resources:
                for time in range(4, 12):
                    target = decision(original, resource, time)
                    for mode in (False, True):
                        got = decision(parsed, resource, time, mode)
                        counts[("normalized" if mode else "exact") +
                               ("_false_allow" if got and not target else
                                "_false_deny" if target and not got else "_correct")] += 1
            result[f"{fmt},parse_normalization={normalize}"] = {
                "original_terms_missing":changed_terms, **dict(counts)}
    rdflib.NORMALIZE_LITERALS = True
    return result

if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
