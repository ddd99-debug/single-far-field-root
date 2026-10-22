# Substantive new bound under derivation

AUTHOR / UNVERIFIED. Write-ahead mathematical record; the complete proof
and sign review will be in PROOF.md and REVIEW.md.

Put a=R_+B=p-g. The specified class is c=a+e, with arbitrary compact
H^1 corrections e. It contains all outgoing compact-source fields with
far field -F. Requiring zero trace for c on both original walls means
e=-p there. For every such repair r=Le, compact reciprocity gives

    <r,a>=-conjugate(F(d)),
    <r,c>=-conjugate(F(d))-Q(e),
    Q(e)=integral(|grad e|^2-k^2|e|^2) real.

Consequently Im<r,c>=k||F||^2/(16pi^2), and for every s>1/2,

    ||r||_(H^1_-s)^* >= |F(d)| / ||a||_(H^1_-s) > 0,

where ||v||_(H^1_-s)^2=integral <x>^(-2s)(|grad v|^2+|v|^2).
The lower bound permits arbitrarily large compact supports for e.

There is also a stronger obstruction in the ORIGINAL field-weighted
multiplier cost. Outside the compact repair support, c=-s_j. There U_j
has no zeros and alpha_j=c/U_j=-s_j/(p+s_j). Its exact density is

    |U_j|^2 |grad alpha_j|^2
       = |(grad-ikd)s_j|^2 / |p+s_j|^2.

Writing Fwd=2k^2/(16pi^2) integral_(S^2)(1-d.omega)|F|^2>0, the full
far-field expansion gives

    integral_(R0<|x|<R) |U_j|^2|grad(c/U_j)|^2
       = Fwd (R-R0)+O(1).

The angular average of the order-1/r coefficient of
r^2 |(grad-ikd)s_j|^2 vanishes by integration by parts on S^2; the
remaining plane-scattered denominator term is oscillatory and contributes
O(r^-2) after angular integration. Thus the remainder is bounded, not
merely logarithmic. This is a full-tail cost for the ACTUAL source and
original unit incidence, independent of hidden fluid or resonant modes.
