"""Run with Python 3.9+ from any directory. No network or third-party packages."""
import csv, math, collections, pathlib
def rows(name):
    with pathlib.Path(__file__).with_name(name+'.csv').open() as f:
        yield from csv.DictReader(f)
visits=collections.defaultdict(dict)
for v in rows('transits'):
    group=visits[v['source_id']]
    if v['transit'] in group:
        raise ValueError('duplicate visit')
    group[v['transit']]=(float(v['res_mas']),float(v['error_mas']))
counts=collections.Counter()
for s in rows('sources'):
    sid=s['source_id']
    v=list(visits[sid].values())
    n,k=int(s['n']),int(s['k'])
    if len(v)!=n or n<=k:
        raise ValueError(sid)
    def classify(c,q):
        matches=[label for label,x in [('sum',q),('reduced',q/(n-k))]
                 if math.isclose(x,c,rel_tol=0.01)]
        return matches[0] if len(matches)==1 else 'inconclusive'
    fields=[]
    for key,j in [('cj',float(s['j'])),('c0',0.0)]:
        q=math.fsum(r*r/(e*e+j*j) for r,e in v)
        fields.append(classify(float(s[key]),q))
        if key=='cj':
            qb=float(s['bic'])-k*math.log(n)-math.fsum(math.log(2*math.pi*(e*e+j*j)) for _,e in v)
            fields.append(classify(float(s[key]),qb))
            if sid=='2421123474787861120':
                print('Gaia-14: archive %.6f, Q %.6f, Q/(n-k) %.6f, Q from BIC %.6f'%(float(s[key]),q,q/(n-k),qb))
    counts[s['model'],tuple(fields)]+=1
print('model, (with jitter, BIC, without jitter), sources')
for key,num in sorted(counts.items()):
    print(*key,num)
print(sum(counts.values()),'sources,',sum(map(len,visits.values())),'transits')
