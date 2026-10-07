from pathlib import Path

root = Path(__file__).resolve().parent
p = (root / 'PROOF_v1.md').read_text(encoding='utf-8')
p = p.replace('STATEMENT_v1(A)-(C)', 'STATEMENT_v2(A)-(C)')
start = p.index('Choose orthonormal coordinates (e1,e2,a) about o.')
end = p.index('We discard indices for which v_m', start)
p = p[:start] + '''The projectors v_m are globally defined Cartesian differential expressions on the ACTUAL exterior, including the rotation axis. No choice of azimuth, evaluation through a solid, or global orbit completion is used. For any interior point, a sufficiently short rotation segment remains in G_D, and (2) gives v_m(R_t x)=exp(imt)v_m(x) along that segment. This local identity is all the flow algebra requires.

''' + p[end:]
p = p.replace('For x in G* define ordinary complex polynomials', 'For x in G_D define ordinary complex polynomials')
p = p.replace('f_m(x)', 'v_m(x)')
p = p.replace('Both have degree at most M+N. Define R(x) to be their Sylvester resultant using degree M+N for both. It is a polynomial in their coefficients, so it is real analytic on G*, smooth from the fluid side at S, and LR=0.', '''Both have degree at most K=M+N. Define R(x) to be their Sylvester resultant using degree K for both. It is a polynomial in their coefficients, so it is real analytic on G_D and smooth from the fluid side at S. It satisfies LR=0. Here is the full algebra, avoiding any global azimuth section. On every short fluid rotation segment, (2) gives

    F_(R_t x)(z)=exp(-iNt) F_x(exp(it)z),
    H_(R_t x)(z)=exp(-iMt) H_x(exp(it)z).

For two degree-K polynomials, multiplying them by scalars alpha,beta multiplies their resultant by alpha^K beta^K, while replacing z by lambda z in both multiplies it by lambda^(K^2). These identities follow directly from the determinant or from the products of root differences, and extend polynomially to coefficient specializations with degree drops. In the displayed flow, the scalar factor exp(-i(N+M)Kt)=exp(-iK^2 t) exactly cancels the variable factor exp(iK^2 t). Thus R(R_t x)=R(x) locally, proving LR=0 throughout G_D.''')
p = p.replace('At x in S the nonzero number z=e^{i phi(x)} is a common root of F_x and H_x: their values are z^N U(x) and z^M conjugate(U(x)), respectively. Thus R=0 on S.', 'At x in S the number z=1 is a common root of F_x and H_x: their values there are U(x) and conjugate(U(x)), respectively. Thus R=0 on S.')
p = p.replace('Its image contains a nonempty open subset of G*. The real-analytic identity theorem therefore gives', 'Its image contains a nonempty open subset of G_D. The real-analytic identity theorem on the ACTUAL connected exterior therefore gives')
p = p.replace('R=0 throughout G*.', 'R=0 throughout G_D.')
start = p.index('For r sufficiently large every full rotation orbit lies in G_D.')
end = p.index('Divide all f_m by p', start)
p = p[:start] + '''The physical outgoing expansion, after each fixed polynomial projector, gives for every unit vector theta,

    v_0(o+r theta)=p(o+r theta)+exp(ikr)/r a_0(theta)+O(r^-2),
    v_m(o+r theta)=exp(ikr)/r a_m(theta)+O(r^-2), m!=0.             (6)

Every a_m is real analytic on S^2. If a retained nonzero m had a_m identically zero, Rellich would make v_m identically zero on G_D, contrary to retention. A nonzero real-analytic function on the connected sphere cannot vanish on an open set. Select one direction theta different from d for which a_M(theta)!=0 whenever M>0 and a_-N(theta)!=0 whenever N>0. The complements of their zero sets are open and dense, so this simultaneous choice is possible. The actual plane along this ray is exactly

    p(o+r theta)=exp(ik o dot d) exp(ik r theta dot d).

The direction theta is fixed below. No transformation of the incident amplitude has occurred.

''' + p[end:]
p = p.replace('Divide all f_m by p at this fixed theta', 'Divide all v_m(o+r theta) by p(o+r theta) at this fixed theta')
p = p.replace('Since 1-sigma cos(theta)>0, eta(r)=exp(ik r(1-sigma cos(theta))-ik o dot d)', 'Since 1-theta dot d>0, eta(r)=exp(ik r(1-theta dot d)-ik o dot d)')
p = p.replace('a zero extreme means f0~p', 'a zero extreme means v0~p')
p = p.replace('the field is real analytic on G*', 'the field is real analytic on G_D')
p = p.replace('`exact_polynomial_tests.py`', '`exact_polynomial_tests.py`')
assert 'G*' not in p
assert 'f_m' not in p
(root / 'PROOF_v2.md').write_text(p, encoding='utf-8')
s = (root / 'STATEMENT_v1.md').read_text(encoding='utf-8')
(root / 'STATEMENT_v2.md').write_text(s, encoding='utf-8')
print('Created preserved-version Cartesian proof v2.')
