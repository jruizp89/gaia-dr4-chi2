"""Arithmetic checks for the Gaia DR4 K2A0 census, Python 3.9+."""
import collections
import csv
import gzip
import hashlib
import math
from pathlib import Path


def require(condition, detail):
    if not condition:
        raise ValueError(detail)


def pearson(xs, ys):
    def centered(values):
        mean = math.fsum(values) / len(values)
        return [v - mean for v in values]

    x, y = centered(xs), centered(ys)
    return math.fsum(a*b for a, b in zip(x, y)) / math.sqrt(
        math.fsum(a*a for a in x) * math.fsum(b*b for b in y))


def check():
    archive = Path(__file__).with_name("k2a0.csv.gz")
    with gzip.open(archive, "rt", encoding="ascii", newline="") as f:
        reader = csv.reader(f)
        require(next(reader) == ("source_id mask good_ccd jitter bic with_jitter "
                                 "without_jitter transit_id ccd error_mas residual_mas").split(), "header")
        sources, epochs = {}, collections.defaultdict(dict)
        for sid, mask, good, jitter, bic, cj, c0, tid, ccd, err, res in reader:
            meta = mask, int(good), float(jitter), float(bic), float(cj), float(c0)
            require(sources.setdefault(sid, meta) == meta, sid)
            require(tid not in epochs[sid] and float(err) > 0 and 1 <= int(ccd) <= 9, (sid, tid))
            epochs[sid][tid] = int(ccd), float(err), float(res)

    ids = "".join(s + "\n" for s in sorted(sources, key=int))
    require(hashlib.sha256(ids.encode("ascii")).hexdigest() ==
            "d63c0bb99f78ef35ac878cb50a4f986b1b897c37e4e80386a78d28bce85a0f71", "source list")
    counts = collections.Counter()
    detectors, archived, normalized = [], [], []
    for sid, (mask, good, j, bic, cj, c0) in sources.items():
        v = epochs[sid].values()
        n = len(v)
        require(n > 21 and j >= 0 and sum(c for c, _, _ in v) == good, sid)
        qj = math.fsum(r*r/(e*e+j*j) for _, e, r in v)
        q0 = math.fsum((r/e)**2 for _, e, r in v)
        qb = bic - 20*math.log(n) - math.fsum(math.log(2*math.pi*(e*e+j*j)) for _, e, _ in v)
        for value, q, tolerance in [(cj, qj, 0.02), (c0, q0, 0.02), (cj, qb, 0.0001)]:
            def distance(x):
                return abs(value-x)/max(1.0, abs(x), abs(value))
            require(distance(q) <= tolerance and distance(q/(n-20)) > 0.1, (sid, value, q))
        counts[mask] += 1
        detectors.append(good)
        archived.append(cj)
        normalized.append(cj/(n-20))

    require(counts == {"public": 1051, "filter": 36, "conditional": 1}, counts)
    require(sum(map(len, epochs.values())) == 88836, "transit count")
    r, reduced = pearson(detectors, archived), pearson(detectors, normalized)
    require(abs(r-0.950599111538) < 1e-10 and abs(reduced+0.291503481822) < 1e-10, (r, reduced))
    print("K2A0:", len(sources), "sources,", sum(map(len, epochs.values())), "transits")
    print("Both fields match sums. Mask counts:", dict(counts))
    print(f"Pearson r with good CCD count: archived {r:+.9f}, divided by n-20 {reduced:+.9f}")


if __name__ == "__main__":
    check()
