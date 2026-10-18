# Explicit critical-incidence screen on the fixed-t middle curve

AUTHOR_RESEARCH; unreviewed algebraic diagnostic, not a field continuation.
Use017, a regular complex B chart, B=s+i h, x(B)=u+i w,
x'(B)=r+i j, and a real source v. Resolve its two tangential coordinates
in the fixed orthonormal directions t and l. Put X=Re Y, I=Im Y,
A=(X-v).e1, T=(X-v).t, L=(X-v).l. Then
I=w e1+s t. All A,T,L,s,w,r,j are real numbers at the chosen target.

The four real equations q_v=0 and q'_v=0 are exactly
  A w+T s=0,
  A^2+T^2+L^2=w^2+s^2,
  A r-w j-s=0,
  A j+w r+T=0.

Eliminating A,T without division gives the necessary condition
  C(B)=(w^2-s^2)j+s w(1-r^2-j^2)=0.                 (*)
Indeed multiply the first equation after substituting
T=-Aj-wr by r, and use Ar=wj+s.
This is a condition on the ACTUAL selected algebraic curve, not a
free source parameter or a replacement for the wall equation.

If r!=0, set A=(wj+s)/r and T=-Aj-wr; then (*) and
L^2=w^2+s^2-A^2-T^2>=0 determine at most two real source candidates.
They must still lie on the actual Gamma_D, and source/target joint
rank and current regularization remain to be checked.
If r=0, keep the displayed four equations without division.
In particular no assertion for the exceptional cases is inferred
by taking a quotient limit.

The function C is real analytic on each regular algebraic B chart.
On017's final positive real ray, x'=c+O(1/B), w=B Im c+O(1), and
  C(B)/B^2 -> -(Im c)(Re c)^2 !=0.
Thus it is not identically zero on the chosen regular chart component
continued to that ray. Its zero set is not automatically discrete:
it is a real analytic condition in a complex parameter.

This screen neither proves that all later cut-current pullbacks exist,
nor that avoiding C=0 can be done on the required actual Q/field branch.
It can only help separate a regular middle region from specific critical
configurations. The full ambient Cauchy normalization is still unpaid.

