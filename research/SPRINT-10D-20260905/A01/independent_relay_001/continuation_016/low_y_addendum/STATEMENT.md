# Nonvanishing of the spherical Neumann denominators at the two j1 roots

This independent bounded addendum concerns the literal definition in
complete_tail_candidate/PROOF.md, Proposition 6, equation (35).
It does not modify that candidate or any running M96 verification material.

Let a<b be the first two positive zeros of
j1(r)=sin(r)/r²-cos(r)/r. Normalize
y0(r)=-cos(r)/r, y1(r)=-cos(r)/r²-sin(r)/r and
y_(l+1)(r)=(2l+1)y_l(r)/r-y_(l-1)(r).

For every integer l>=2, both y_l(a) and y_l(b) are nonzero.
More precisely, the signs are:

| Degree | y_l(a) | y_l(b) | Q_l=y_l(b)/y_l(a) |
|---|---|---|---|
| 2 | positive | negative | negative |
| 3,4,5 | negative | positive | negative |
| every l>=6 | negative | negative | positive |

The finite exact certificate proves, for all 2<=l<=127,

    |y_l(a)| >= 103873/1000000,
    |y_l(b)| >= 3407/100000.

The all-degree conclusion joins this finite certificate to an analytic estimate
valid simultaneously for all l>=128 and every real 0<r<=8. No finite scan is
used in place of that tail argument.

Consequently Q_l and eta_l(a), eta_l(b) are defined at both root radii for every
l>=2. Together with the elementary shell determinant nonvanishing proved below,
equation (35) is an exact, well-defined scalar formula for all those degrees:

    s_l = [g_(b,l)-Q_l g_(a,l)]/[j_l(b)-Q_l j_l(a)].

This defines a modewise scalar coefficient; it says nothing about rapidity,
actual QTAIL, existence of an outgoing infinite series for given wall data,
or the original inverse obstacle problem. Positivity of Q_l starts at degree
6 in this particular root pair; its negative low degrees are not discarded.

Status: independent mathematical addendum with an actual integer-interval
computation. It is not a fresh-verifier acceptance. Original problem unresolved.

