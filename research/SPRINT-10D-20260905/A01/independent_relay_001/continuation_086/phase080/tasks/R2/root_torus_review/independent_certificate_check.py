"""Independent 91-term rational check of every source-certificate interval."""
from fractions import Fraction as Q
from math import factorial
from pathlib import Path
import json, hashlib

base=Path(__file__).parent
source=json.loads((base/"source_certificate.json").read_text(encoding="utf-8"))
rerun=json.loads((base/"copied_certificate.json").read_text(encoding="utf-8"))
assert {k:v for k,v in source.items() if k!="observed_utc"} == {
    k:v for k,v in rerun.items() if k!="observed_utc"
}
def bessel_interval(n,x):
    N=90
    terms=[Q((-1)**m,factorial(m)*factorial(m+n))*(x/2)**(2*m+n)
           for m in range(N+2)]
    partial=sum(terms[:N+1],Q(0))
    assert x*x < 4*(N+1)*(N+1+n)
    return sorted((partial,partial+terms[N+1]))

points={}
for x,sgn in [("3.83",1),("3.84",-1),("7.01",-1),("7.02",1)]:
    a,b=bessel_interval(1,Q(x))
    assert a>0 if sgn==1 else b<0
    points[x]={"sign":sgn,"enclosure_display":[float(a),float(b)]}
derivatives={}
for lo,hi,sgn in [("3.83","3.84",-1),("7.01","7.02",1)]:
    m=(Q(lo)+Q(hi))/2;rad=(Q(hi)-Q(lo))/2
    a=bessel_interval(0,m);b=bessel_interval(2,m)
    enc=((a[0]-b[1])/2-rad,(a[1]-b[0])/2+rad)
    assert enc[0]>0 if sgn==1 else enc[1]<0
    derivatives[lo+","+hi]=[float(v) for v in enc]
cells=[]
cursor=Q("3.84")
for row in source["interior_negative_cover"]:
    lo,hi=Q(row["lo"]),Q(row["hi"])
    assert lo==cursor and lo<hi
    mid=(lo+hi)/2;rad=(hi-lo)/2
    upper=bessel_interval(1,mid)[1]+rad
    source_upper=Q(row["center_upper_plus_radius"])
    assert upper<=source_upper<0
    cells.append({"lo":str(lo),"hi":str(hi),"upper_display":float(upper),
                  "source_rational_upper_verified":True})
    cursor=hi
assert cursor==Q("7.01") and len(cells)==25
corners={}
for interval,row in source["corner_intervals"].items():
    lo,hi=map(Q,interval.split(","))
    upper=bessel_interval(1,(lo+hi)/2)[1]+(hi-lo)/2
    assert upper<=Q(row["strict_rational_upper"])<0
    corners[interval]=float(upper)
out={"status":"ALL_SOURCE_INTERVALS_INDEPENDENTLY_CHECKED",
     "method":"91 direct factorial terms; exact Fraction; alternating-tail bound",
     "source_and_rerun_math_content_equal":True,"points":points,
     "root_derivative_intervals":derivatives,"negative_cover":cells,
     "corner_upper_bounds_display":corners,
     "analytic_dependencies":"Integer Bessel integral gives |J_n'|,|J_n''|<=1; J1'=(J0-J2)/2.",
     "source_json_sha256":hashlib.sha256((base/"source_certificate.json").read_bytes()).hexdigest()}
(base/"independent_certificate_check.json").write_text(json.dumps(out,indent=2),encoding="utf-8")
print(json.dumps(out,indent=2))

