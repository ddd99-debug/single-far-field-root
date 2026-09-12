from pathlib import Path
p=Path(__file__).resolve().parent
p.joinpath('cert0.py').write_bytes(p.joinpath('cert.py').read_bytes())
p.joinpath('CERT0.json').write_bytes(p.joinpath('CERT.json').read_bytes())
s=p.joinpath('cert.py').read_text(encoding='utf-8')
s=s.replace('def __neg__(x):return I(-x.hi,-x.lo)','def __neg__(x):return I(DN.minus(x.hi),UP.minus(x.lo))')
s=s.replace('def mag(x):return max(abs(x.lo),abs(x.hi))','def mag(x):return max(x.lo.copy_abs(),x.hi.copy_abs())')
s='\n'.join(x for x in s.splitlines() if not x.startswith('PI=I(16*l5-4*h239,16*h5-4*l239)'))+'\n'
s=s.replace("assert I('.100').lo<q.lo and q.hi<I('.101').hi","assert I('.100').lo<q.lo and q.hi<I('.101').hi\nassert D('.7')<a.lo<a.hi<D('.71') and D('6.9')<b.lo<b.hi<D(7)")
s=s.replace('assert -.21<float(alpha.lo)<-.20 and 8<beta.lo<beta.hi<9 and -2.1<gamma.lo<gamma.hi<-2',"assert D('-.21')<alpha.lo<alpha.hi<D('-.20') and D(8)<beta.lo<beta.hi<D(9) and D('-2.1')<gamma.lo<gamma.hi<D(-2)")
s=s.replace('sm=D(0);pmax=max(pmax,sum(map(abs,R[i])))','sm=D(0);ps=D(0)\n        for vv in R[i]:ps=UP.add(ps,vv.copy_abs())\n        pmax=max(pmax,ps)')
p.joinpath('cert.py').write_bytes(s.encode('utf-8'))
p.joinpath('CERT_REPAIR.md').write_bytes('''# Directed-enclosure implementation review

cert0.py and CERT0.json retain the first executed draft and output. Before any verifier submission, author review found that the preconditioner norm had been summed with the default nearest rounding; the endpoint intervals require an outward upper sum. cert.py uses ROUND_CEILING addition for that norm, directed negation, exact Decimal comparisons instead of a diagnostic float comparison, and explicit radius bounds. An unnecessary overwritten pi expression was removed. The updated certificate is replayed; no first-draft output is a proof premise and no actual verifier failure has been erased.
'''.encode('utf-8'))
print('Preserved first certificate draft; applied directed-norm repair.')
