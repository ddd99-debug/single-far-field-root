# Exact analytic two-boundary countertest: statement

Let a<b be the first two positive zeros of spherical j_1. At frequency
one define on real space, using entire power-series interpretations,

    U_0=(x+i y)j_1(sqrt(x^2+y^2+z^2))/sqrt(x^2+y^2+z^2),
    V_n=(x+i y) I_1(n sqrt(x^2+y^2))/sqrt(x^2+y^2)
                                         cos(sqrt(1+n^2)z), n>=1,
    U_epsilon=U_0+sum_(n>=1)epsilon^n V_n.

Here I_1(w)=sum_(m>=0)(w/2)^(2m+1)/(m!(m+1)!), so no denominator
or square-root singularity is present in any individual V_n.

There is epsilon_0>0 with the following properties.

1. The family is jointly analytic on |epsilon|<epsilon_0 and a fixed
   spatial neighborhood of a real ball containing both base spheres.
   It solves (Delta+1)U=0 there. Every Eulerian jet at epsilon=0 is
   globally entire on C3: its n-th coefficient is V_n, n>=1.

2. For real |epsilon|<epsilon_0 there are real analytic positive
   radial graphs r_R(epsilon,theta_z), R=a,b, strictly nested, on
   which U_epsilon is exactly zero on BOTH ENTIRE boundaries.
   The graph functions are analytic on a neighborhood of the full
   closed theta_z interval, so the assertion includes both poles.
   They enclose smooth one-sided star-shaped balls with connected
   exteriors. The field on the annulus is nontrivial, with two
   linearly independent real components, and has analytic pullback
   dependence in every fixed C^m norm.

3. For every 0<epsilon<epsilon_0 put L=-log epsilon. The local
   field continues on the real cylinder sqrt(x^2+y^2)<L, but along
   the positive x axis it tends to plus infinity as x increases
   to L. More precisely, for h=L-x sufficiently small,

       U_epsilon(x,0,0)>=exp(-3)/(8pi sqrt(L)) h^(-1/2)-C_L.

   Consequently no globally smooth Helmholtz function on R3 can
   agree with this field on the annulus.

4. All outgoing Cauchy-extraction coefficients of this exact local
   field are zero. All outgoing Taylor jets are likewise zero.
   For positive epsilon there is therefore no alternative
   representation on the annulus by a globally entire incident
   plus an outgoing field on the exterior of its inner radial
   ball: such an outgoing field would have to vanish identically.

5. For every fixed R>0 and integer m>=0,

       lim_n ||V_n||_(C^m(closed B_R))^(1/n)=e^R.

   Thus the parameter series has exact radius e^(-R) in each such
   compact spatial norm, and zero common radius in the topology
   of globally entire Helmholtz fields. This failure occurs despite
   the exact analytic two-zero-boundary realization in item2.

This is an explicit auxiliary countertest to sufficiency of local
analyticity, entire finite jets and two exact zero surfaces for a
common global entire-incidence radius. Its first tangent is V_1,
not the canonical W_p-U_0; it does not test the specific canonical
higher jets. It is not an original fixed coefficient-one-plane
physical pair, a uniqueness theorem, or a statement at epsilon=1.
No claim that every negative or complex nonzero parameter fails
individual continuation is needed or made.

The complete proof and whole-tail bounds are in PROOF.md. This is
a private author candidate, not a native-verifier verdict.
