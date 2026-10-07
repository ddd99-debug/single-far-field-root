"""Re-execute supplied verifier, independently checking interval primitive
endpoints against exact Fraction arithmetic during every encountered operation.
Sources remain unchanged; monkeypatches only add assertions and counters.
Taylor validity is analytical (see INTERVAL_AUDIT.md).
"""
from pathlib import Path
from fractions import Fraction as Q
from collections import Counter
import json,os,shutil,sys,time
ROOT=Path(__file__).resolve().parent
work=ROOT/'instrumented_replay';work.mkdir()
base=work/'results'/'relay001'/'continuation_013';base.mkdir(parents=True)
for name in ['interval_core_v1.py','certify_vortex_v1.py','multipoles_v1.json']:
    shutil.copyfile(ROOT/'supplied'/name,base/name)
sys.path.insert(0,str(base));os.chdir(work)
import interval_core_v1 as k
count=Counter()
def ends(x):return Q(x.a),Q(x.b)
def binary(name):
    orig=getattr(k.I,name)
    def checked(self,y):
        y=k.I(y);a,b=ends(self);c,d=ends(y);out=orig(self,y);lo,hi=ends(out)
        if name=='__add__':left,right=a+c,b+d
        else:
            vals=[x*z if name=='__mul__' else x/z for x in (a,b) for z in (c,d)]
            left,right=min(vals),max(vals)
        assert lo<=left<=right<=hi,(name,self.aslist(),y.aslist(),out.aslist())
        count[name]+=1;return out
    return checked
k.I.__add__=binary('__add__');k.I.__radd__=k.I.__add__
k.I.__mul__=binary('__mul__');k.I.__rmul__=k.I.__mul__
k.I.__truediv__=binary('__truediv__')
old_sq=k.I.sq
def sq(self):
    a,b=ends(self);out=old_sq(self);lo,hi=ends(out)
    assert lo<=(0 if a<=0<=b else min(a*a,b*b)) and hi>=max(a*a,b*b)
    count['sq']+=1;return out
k.I.sq=sq
old_sqrt=k.I.sqrt
def sqrt(self):
    out=old_sqrt(self);a,b=ends(self);lo,hi=ends(out)
    assert 0<=lo and lo*lo<=a<=b<=hi*hi
    count['sqrt']+=1;return out
k.I.sqrt=sqrt
old_trig=k.sincos
def sincos(x):
    x=k.I(x);mid=k.LO.divide(k.LO.add(x.a,x.b),k.Decimal(2))
    rad=max(k.HI.subtract(mid,x.a).copy_abs(),k.HI.subtract(x.b,mid).copy_abs())
    a,b=ends(x);assert Q(mid)-Q(rad)<=a<=b<=Q(mid)+Q(rad)
    count['sincos_midpoint_radius']+=1
    return old_trig(x)
k.sincos=sincos
old_l1=k.C.l1mag
def l1(self):
    result=old_l1(self)
    assert Q(result)>=max(abs(x) for x in ends(self.re))+max(abs(x) for x in ends(self.im))
    count['complex_l1_upper']+=1;return result
k.C.l1mag=l1
start=time.time()
import certify_vortex_v1 as cv
cv.main()
assert json.loads((base/'vortex_certificate_v1.json').read_text())==json.loads((ROOT/'supplied'/'vortex_certificate_v1.json').read_text())
flags={str(sig):value for sig,value in k.LO.flags.items() if value}
flags_hi={str(sig):value for sig,value in k.HI.flags.items() if value}
for ctx in [k.LO,k.HI]:
    for signal in ['Underflow','Overflow','Subnormal','InvalidOperation','DivisionByZero','Clamped']:
        import decimal
        assert not ctx.flags[getattr(decimal,signal)],signal
report={'status':'ALL_ENCOUNTERED_ENCLOSURES_PASS','checks':dict(count),'total_checks':sum(count.values()),'seconds':time.time()-start,'fresh_output_exactly_equal':True,'lo_flags':flags,'hi_flags':flags_hi,'semantic_scope':'Exact Fraction verification of every encountered patched interval operation and midpoint radius; the Taylor remainder proof is separately audited. No change to source bytes or arithmetic result.'}
with (ROOT/'RUNTIME_ENCLOSURE_CHECKS.json').open('x') as out:json.dump(report,out,indent=2)
print(json.dumps(report,indent=2),flush=True)
