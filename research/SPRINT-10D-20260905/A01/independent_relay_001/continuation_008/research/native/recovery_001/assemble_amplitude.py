from pathlib import Path
import json,hashlib
rec=Path(__file__).resolve().parent
old=rec.parent
out=rec/'amplitude_complete_v1'
assert not out.exists()
out.mkdir()
statement=(old/'amplitude_statement.md').read_text(encoding='utf-8')
body=(old/'amplitude_proof_body.md').read_text(encoding='utf-8')
code=(old/'sphere_exact_v2.py').read_text(encoding='utf-8')
raw=(old/'sphere_exact_v2_raw.json').read_text(encoding='utf-8')
assert json.loads(raw)['all_assertions_passed']
assert '<!-- EXACT_CODE_AND_OUTPUT -->' in body
# A complete new assembly, preserving every original source unchanged.
scope=body.split('# lemma lem:full-boundary-series')[0]
series='# lemma lem:full-boundary-series'+body.split('# lemma lem:full-boundary-series',1)[1].split('# lemma lem:full-tail-bound',1)[0]
tail='# lemma lem:full-tail-bound'+body.split('# lemma lem:full-tail-bound',1)[1].split('# lemma lem:exact-rational-sign',1)[0]
normal='# lemma lem:intensity-and-original-normalization'+body.split('# lemma lem:intensity-and-original-normalization',1)[1]
definitions='''
# Definitions and elementary radial foundations

Use the real functions j_n,y_n and h_n=j_n+i y_n given by

    j0(r)=sin(r)/r, j1(r)=sin(r)/r²−cos(r)/r,
    y0(r)=−cos(r)/r, y1(r)=−cos(r)/r²−sin(r)/r,
    f_(n+1)(r)=(2n+1)f_n(r)/r−f_(n−1)(r).

Their initial formulas and recurrence give the spherical radial equation and the differential identity f_n'=f_(n−1)−(n+1)f_n/r for n≥1. The Wronskian j_n y_n'−j_n' y_n=1/r² holds at n=0 by direct differentiation. For n≥1 the differential identity reduces it to j_n y_(n−1)−j_(n−1)y_n, and the three-term recurrence makes that expression equal to the preceding Wronskian. Hence it holds for every n and h_n(r) never vanishes for real r>0. Define

    a_n=−i i^n(2n+1)/(9h_n(3)), b_n=−y_n(3),
    z_n=3e^(−3i)h_n(3),
    C=(−i/3)Σ_(n=0)^11 i^n(2n+1)/z_n.

These definitions precede all tail and coefficient claims. Direct substitution gives z0=−i, z1=−1−i/3 and z_(n+1)=(2n+1)z_n/3−z_(n−1), so C is a well-defined Gaussian rational. Legendre polynomials are normalized by P_n(1)=1; their standard Rodrigues formula is P_n(t)=(2^n n!)^(-1)(d/dt)^n(t²−1)^n.

# lemma lem:finite-exact-arithmetic

## statement

The definitions above obey 0<b2<b3 and b3>1/2. More precisely, exact enclosing intervals are

    b2 ∈ [53407667/200000000, 2086237/7812500],
    b3 ∈ [101604611/200000000, 31751441/62500000],
    Re(e^(−6i)C) ∈ [−184515437/10^9, −46128859/250000000].

Put T=81/1146880. Both endpoints of the last interval, with error2T added to −2Re, lie between 368889621/10^9 and 369172127/10^9. The former number is greater than1/3. This lemma concerns finite exact constants and does not yet assert a physical truncation estimate.

## proof

The recurrence gives b2=−2cos(3)/9+sin(3)/3 and b3=−13cos(3)/27+2sin(3)/9. For cos(x), sum the Taylor polynomial through degree40 and use error |x|^41/41!; for sin(x), sum through degree41 and use |x|^42/42!. These are Lagrange remainder bounds because every real sine/cosine derivative has modulus≤1. They are valid at x=3 and6 without assuming the initial Taylor terms decrease. The finite Gaussian-rational recurrences and all interval operations are specified in the entire code below. Outward rounding of displayed bounds uses only exact Fraction floor and ceiling. The statements follow by integer comparison of the resulting fractions.

This code was actually executed before recovery; its unchanged output is preserved below. Recovery does not rerun the already completed arithmetic certificate. The code's assignment named 'derivative' is, at this stage, merely the finite interval −2Re(e^(−6i)C)±2T; its identification with a physical enclosure is proved after the full-tail and boundary-series lemmas. Thus no tail claim is smuggled into this arithmetic lemma.

```python
'''+code+'''```

Actual preserved output:

```json
'''+raw+'''```

QED.

'''
tail=tail.replace('The absolute sum of the terms of (1)','The absolute sum of a_n P_n(t)').replace('The exact Taylor enclosures computed explicitly in the next lemma','The exact Taylor enclosures in the preceding lemma').replace('In (1), the magnitude of its nth term','The magnitude of a_n P_n(t)')
tail=tail.replace('## proof\n\nWrite b_n=', '## proof\n\nThe elementary bound |P_n(t)|≤1 used here follows from P_n(t)=(1/π)∫_0^π[t+i sqrt(1−t²)cosφ]^n dφ: binomial expansion gives Rodrigues\' polynomial and the integrand has modulus≤1.\n\nWrite b_n=')
series=series.replace('The next lemma gives','The preceding full-tail lemma gives')
sign='''
# lemma lem:full-sign

## statement

For the exact physical boundary derivative, −2Re[e^(−3i)q(1)]>1/3.

## proof

Since 1/h_n(3)=3e^(−3i)/z_n, the n=0,...,11 part of e^(−3i)q(1) is e^(−6i)C. The full-tail lemma gives |e^(−3i)q(1)−e^(−6i)C|<T. Therefore −2Re[e^(−3i)q(1)] lies inside the finite arithmetic interval −2Re[e^(−6i)C]±2T. Its certified lower endpoint is 368889621/10^9>1/3. This controls all remaining angular modes and proves a strict inequality for the actual physical field. QED.

'''
main='''
# theorem thm:original-plane-amplitude-overshoot

## statement

'''+statement+'''
## proof

The full-sign lemma gives the strict dimensionless derivative bound. The intensity and normalization lemma identifies it with the physical scattered-intensity derivative and restores every prescribed k,d with coefficient exactly one. At the boundary |s|²=1. Smoothness up to the sphere and the strict derivative bound imply that for some δ>0 the radial derivative remains greater than k/6 on [0,δ). Integrating gives |s((3/k+ρ)d)|²>1+(k/6)ρ for 0<ρ<δ. This proves the complete scoped assertion. QED.

## Dependencies, scope and first open arrow

The carrying chain is elementary radial/Legendre identities, finite exact rational arithmetic with Taylor remainders, an analytic bound for the entire infinite tail, smooth physical Dirichlet regularity and exterior uniqueness, and exact scaling back to the original k,d and unit incident coefficient. Every nontrivial calculation is above. No literature theorem, previous verifier verdict or finite-mode equality is a carrying premise.

The first unproved original-goal arrow is to exclude, or exactly realize, a second entire zero Dirichlet boundary of a coefficient-one single-plane physical field. A scattered modulus greater than one does not imply U=0, nor a closed zero surface, nor a distinct same-data obstacle pair. The original full target remains unresolved.

## Reproducibility

The complete saved request contains this whole proof and its exact statement. The original sphere_exact_v2.py and its actual output remain frozen; the source and output are embedded above. Repeating that arithmetic is unnecessary to reproduce the logical tail bounds and original physical normalization. Any external verification report must be a real fresh native response; this file asserts none in advance.
'''
proof=scope+definitions+tail+series+sign+normal+main
assert 'EXACT_CODE_AND_OUTPUT' not in proof
(out/'statement.md').write_text(statement,encoding='utf-8')
(out/'blueprint.md').write_text(proof,encoding='utf-8')
(out/'verification_request.json').write_text(json.dumps({'statement':statement,'proof':proof},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
audit={'arithmetic_rerun':False,'source_proof_reordered_to_place_dependencies_first':True,'full_code_embedded':code in proof,'actual_output_embedded':raw in proof,'sources':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in [old/'amplitude_statement.md',old/'amplitude_proof_body.md',old/'sphere_exact_v2.py',old/'sphere_exact_v2_raw.json']},'proof_sha256':hashlib.sha256((out/'blueprint.md').read_bytes()).hexdigest(),'proof_characters':len(proof)}
(out/'ASSEMBLY_AUDIT.json').write_text(json.dumps(audit,indent=2)+'\n',encoding='utf-8')
print(json.dumps(audit))
