"""Arithmetic cross-check for the exponents in the HT integrated manuscript.
This does not verify any analytic inequality, domain or uniformity hypothesis.
All powers in the input are exact. Use Python 3, without -O.
"""
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
import json
import sys

if not __debug__:
    sys.exit("Run without -O")
root = Path(__file__).resolve().parent
proof = (root / "review-tilt/manuscript.md").read_bytes()
proof_sha = sha256(proof).hexdigest()
assert proof_sha == "155487d6a9aa7c90f695932086dc7bf3763538fc93a3bacbf7f77bb5fbf6cc34"
assert proof == (root / "author/tilted-integrated.md").read_bytes()
rows = []

def gap(label, small, large, units="X"):
    a,b = F(small),F(large)
    assert a < b, (label,a,b)
    rows.append(dict(term=label,base=units,small=str(a),large=str(b),gap=str(b-a)))

j,half,h,ray,w,d0=map(F,(".01",".5",".49",".94",".15",".40"))
gap("11 first pass, H_old^(3/2) vs sqrt(R)",half*half*F("1.5"),half,"R")
gap("19 disk cutoff energy",ray,2*h)
gap("22 iterate",ray/2+j,h)
gap("22 remote iterate",F(".20")+(ray/2+F(".10"))/2,1,"d")
gap("22 distance weight",w,".20","d")
gap("6.2 capacity bound",d0+j/2,ray/2)
gap("23 two factorials (2J)!^2",4*j,".05")
gap("24 spatial tail scale",(j+F(".86"))/2,half,"d")
gap("24 frequency tail scale",2*F(".17")+F(".20")/2,half,"d")
gap("24 distance weight",w,".17","d")
gap("24 width for lowest test",F(".20")+2*j,d0)
gap("25 interior bump",d0,h)
gap("26 stacked centers score",F(".08"),".10")
gap("26 stacked centers depth",F(".08")+h,".8")
gap("26a contraction",ray+2*j,2*h)
gap("26a area contradiction",2*h,ray+F(".08"))
ap=F(".59")
gap("8 patch angular size",ap-1,"-.4")
for name,data in (("oblique",(".86",".015",".875",".01",".75",".10")),
                  ("axial",(".57",".030",".600",".11",".595","0"))):
    t,z,h0,loss,top,cost = map(F,data)
    assert h0==t+z
    def test(label,a,b):gap(name+" "+label,a,b)
    test("27 score",ap,top-cost)
    test("27 top vs truncation",top,h0)
    test("8.2 averaging support",t+j,h0)
    test("8.2 off-cone integration",4*j,t-F(".20"))
    test("31 support",t/2+z+F(".025"),half)
    test("32 first moment",3*z+(t-1)/2,-loss)
    test("32 derivative cost",2*z-half,-loss)
    test("34 curvature",h0-1,-loss)
    test("36 cutoff",max(-F(".25"),-half,-t,-half+F(".25")),-loss)
    test("38 modulus", -half,-loss)
    if name=="oblique":test("37 plane oscillation",4*j,t-2*F(".4"))
    else:
        test("37 plane variation",j+t-2*F(".4"),-loss)
        test("39 phase derivative",half-F(".4"),loss)
        test("41 movement vs inward shift",j+t,".585")
        test("41 propagation vs patch",F(".585"),ap)
        test("41 steps vs T",F(".585")-half,t)
gap("38 enlargement",j+half,ap)
gap("41 initial square",F(".53"),".585")
gap("9.2 final iteration",j+half,".525")
gap("9.2 final patch",".525",".53")
gap("9.2 interior test ball",h,".525")
assert F(20,3)*w==1
assert (-1j/2)*(-2j)==-1
result=dict(manuscript_sha256=proof_sha,strict_inequalities=rows,
            reciprocal_weight="20/3",upper_conormal_multiplier_product=-1)
print(json.dumps(result,ensure_ascii=False,indent=2))
