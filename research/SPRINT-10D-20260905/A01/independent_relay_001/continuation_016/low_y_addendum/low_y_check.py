"""Independent finite nonvanishing check for y_l(a), y_l(b), 2 <= l <= 127."""
from pathlib import Path
from fractions import Fraction
import ast, hashlib, importlib.util, json, sys
sys.dont_write_bytecode = True
sys.stdout.reconfigure(encoding="utf-8")
HERE=Path(__file__).resolve().parent
RELAY=HERE.parent.parent
CANDIDATE=RELAY/"continuation_016/complete_tail_candidate"
SOURCE_SHA="6b87f6a3826d6c89ca4783126378da1800156d758f099dda9c1921a654f0cf94"
PROOF_SHA="91eb0a7bfcba2dd572de9c2e4db2bbaec54dda6b9ffd18db762c7f29f7ecf461"

def sha(b):return hashlib.sha256(b).hexdigest()
def jb(x):return (json.dumps(x,ensure_ascii=False,indent=2)+"\n").encode("utf-8")
def exclusive(path,data):
    path.parent.mkdir(parents=True,exist_ok=True)
    with path.open("xb") as f:f.write(data)
    assert path.read_bytes()==data

def main():
    assert not (HERE/"LOW_Y_OUTPUT.json").exists()
    bindings=[]
    for name in ["certify_blocks.py","PROOF.md","SOURCE_BINDINGS.json","dependencies/M02_COMPLETE_PROOF.md"]:
        p=CANDIDATE/name;b=p.read_bytes()
        if name=="certify_blocks.py":assert len(b)==8666 and sha(b)==SOURCE_SHA
        if name=="PROOF.md":assert sha(b)==PROOF_SHA
        target=HERE/"snapshot"/name
        exclusive(target,b)
        bindings.append({"source_relative_to_relay":p.relative_to(RELAY).as_posix(),
                         "snapshot":target.relative_to(HERE).as_posix(),"bytes":len(b),"sha256":sha(b)})
    # Import the unchanged complete snapshot; its __main__ guard is false.
    # We call only root_interval and bessel, not main, LU, any file writer or a verifier.
    path=HERE/"snapshot/certify_blocks.py"
    module_spec=importlib.util.spec_from_file_location("m96_low_y_interval_source",path)
    m=importlib.util.module_from_spec(module_spec)
    module_spec.loader.exec_module(m)
    assert m.Q==10**110
    tree=ast.parse(path.read_text(encoding="utf-8"))
    main_node=next(n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=="main")
    prefixes=[]
    for node in ast.walk(main_node):
        if isinstance(node,ast.Call) and isinstance(node.func,ast.Name) and node.func.id=="root_interval":
            assert len(node.args)==1 and isinstance(node.args[0],ast.Constant)
            prefixes.append(node.args[0].value)
    assert len(prefixes)==2
    prefixes.sort(key=Fraction)
    roots=[]
    cases=[]
    for label,prefix in zip(["a","b"],prefixes):
        interval,signs=m.root_interval(prefix)
        assert 0<interval.lo<=interval.hi<=8*m.Q
        # Current code's bessel computes both j and y by its exact interval series/
        # recurrence. Only yy is used by the finite nonvanishing test.
        _,yy,_=m.bessel(interval,127)
        entries=[]
        for degree in range(2,128):
            y=yy[degree]
            sign=1 if y.lo>0 else (-1 if y.hi<0 else 0)
            distance=y.lo if sign==1 else (-y.hi if sign==-1 else 0)
            entries.append({"degree":degree,"y_interval_numerators":[str(y.lo),str(y.hi)],
                            "strict_sign":sign,"distance_from_zero_lower_numerator":str(distance),
                            "zero_excluded":sign!=0})
        roots.append({"label":label,"decimal_prefix":prefix,
                      "radius_interval_numerators":interval.out(),"sin_minus_r_cos_endpoint_intervals":signs})
        minimum=min(int(x["distance_from_zero_lower_numerator"]) for x in entries)
        low=Fraction(minimum,m.Q)
        floor_bound=Fraction((minimum*10**6)//m.Q,10**6)
        cases.append({"radius":label,"range":[2,127],"checked_degrees":len(entries),
                      "all_intervals_exclude_zero":all(x["zero_excluded"] for x in entries),
                      "containing_zero_degrees":[x["degree"] for x in entries if not x["zero_excluded"]],
                      "positive_degrees":[x["degree"] for x in entries if x["strict_sign"]==1],
                      "negative_degrees":[x["degree"] for x in entries if x["strict_sign"]==-1],
                      "minimum_certified_distance_exact":[str(low.numerator),str(low.denominator)],
                      "simple_uniform_lower_bound_floor_millionth":str(floor_bound),"entries":entries})
    # Elementary rational pi enclosure, for identifying exactly the first two roots.
    # atan(x) alternating sums with 8 and 9 terms enclose atan(x), 0 < x < 1.
    def atan_sum(x,n):return sum(((-1)**i*x**(2*i+1)/Fraction(2*i+1) for i in range(n)),Fraction())
    pi_lo=4*(atan_sum(Fraction(1,2),8)+atan_sum(Fraction(1,3),8))
    pi_hi=4*(atan_sum(Fraction(1,2),9)+atan_sum(Fraction(1,3),9))
    assert Fraction(31,10)<pi_lo<pi_hi<Fraction(16,5)
    a=roots[0]["radius_interval_numerators"];b=roots[1]["radius_interval_numerators"]
    alo,ahi=map(int,a);blo,bhi=map(int,b)
    assert Fraction(16,5)*m.Q<alo and ahi<Fraction(3,2)*Fraction(31,10)*m.Q
    assert 2*Fraction(16,5)*m.Q<blo and bhi<Fraction(5,2)*Fraction(31,10)*m.Q
    E128=Fraction(2*8**257,m.doublefact(255)*m.doublefact(257))
    ratio=Fraction(64,257*259)
    assert E128<Fraction(1,10**100) and ratio<Fraction(1,1000)
    assert Fraction(64,2*(2*128+3))<Fraction(1,2)
    output={
        "status":"ALL_252_FINITE_INTERVALS_EXCLUDE_ZERO" if all(x["all_intervals_exclude_zero"] for x in cases) else "FINITE_NONVANISHING_NOT_ESTABLISHED",
        "scope":"Exact finite nonvanishing only, coupled to the separately supplied analytic all-l>=128 proof. No M96 verifier was read or invoked.",
        "arithmetic_scale":str(m.Q),"endpoint_interpretation":"Each endpoint numerator divided by arithmetic_scale; inclusive exact rational enclosures.",
        "complete_interval_source_sha256":sha(path.read_bytes()),
        "checker_source_sha256":sha(Path(__file__).read_bytes()),
        "candidate_proof_sha256":PROOF_SHA,"python":sys.version,"source_bindings":bindings,
        "roots":roots,"finite_cases":cases,
        "tail_rational_checks":{"E128":[str(E128.numerator),str(E128.denominator)],
            "E128_less_than_10_to_minus_100":True,"successive_ratio_at_128":str(ratio),
            "ratio_less_than_1_over_1000":True,"all_l_tail_not_replaced_by_finite_scan":True},
        "pi_enclosure":{"lower":[str(pi_lo.numerator),str(pi_lo.denominator)],
                        "upper":[str(pi_hi.numerator),str(pi_hi.denominator)],
                        "31_over_10_less_than_lower_and_upper_less_than_16_over_5":True},
        "source_main_executed":False,"source_output_files_written":False,
        "original_goal_completed":False,"new_fresh_verification":False,
    }
    exclusive(HERE/"LOW_Y_OUTPUT.json",jb(output))
    summary={k:output[k] for k in ["status","complete_interval_source_sha256","checker_source_sha256","candidate_proof_sha256","source_main_executed"]}
    summary["finite_cases"]=[{k:v for k,v in x.items() if k!="entries"} for x in cases]
    summary["output_sha256"]=sha((HERE/"LOW_Y_OUTPUT.json").read_bytes())
    print(json.dumps(summary,ensure_ascii=False,indent=2))
    if not all(x["all_intervals_exclude_zero"] for x in cases):
        raise SystemExit(2)

if __name__=="__main__":main()

