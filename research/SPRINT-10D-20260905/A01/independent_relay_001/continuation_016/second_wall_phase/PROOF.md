# Complete proof and the next-step physical diagnostic

## 0. Coordinate-invariant smooth-boundary version

We first prove the general smooth-wall assertion of STATEMENT.md. Let
y(s,z) be surface Fermi coordinates near p, with C given by s=0 and s the
signed surface-normal arclength to C. Write the exterior tubular coordinates
as x=y(s,z)+t nu(y(s,z)), t>=0. The Euclidean Laplacian has the form

 Delta=partial_t²+H_t partial_t+Delta_(Sigma_t),

where H_t=partial_t log J_t and J_t is the volume Jacobian of the normal
map. This identity follows from the block diagonal tubular metric and the
coordinate divergence formula for the Laplacian. The tangential metric on
Sigma_t is smooth in t; the symbols H_t and Delta_(Sigma_t) have real smooth
coefficients. At t=0, all tangential derivatives of U vanish because its
boundary trace vanishes identically. Consequently

 U_tt|_0=-H_0 q,
 U_ttt|_0=(H_0²-partial_t H_t|_0-k²)q-Delta_Sigma q.     (G1)

To obtain the second line, differentiate the PDE before restricting to0.
The t derivative of the tangential operator applied to U contributes zero
there because all tangential derivatives of the zero trace are zero. Its
remaining term is Delta_Sigma U_t=Delta_Sigma q. Formula(G1) needs no sign
convention for principal curvatures beyond the definition of H_t, and the
coefficient multiplying q is real. In particular it drops out on C.

As in Section1 below, F(t,s,z)=U(t,s,z)/t extends smoothly from t>0. Put
c(z)=q_s(0,z), which is nonzero after shrinking around p. Because q(0,z)=0
on the whole curve, the real function Re(F/c(z)) at t=0 has derivative1
in s and derivative0 in t. The real implicit function theorem with
parameters (t,z) represents all its nearby zeros by s=psi(t,z), with
psi(0,z)=0 and psi_t(0,z)=0. Write psi(t,z)=alpha(z)t²+O(t³), uniformly in
a smaller z interval, where alpha is real. Formula(G1) and the Taylor
expansion give

 F(t,psi(t,z),z)/c(z)
   =t²[alpha(z)-Delta_Sigma q(0,z)/(6c(z))]+O(t³).     (G2)

All terms proportional to q in(G1), and the term -H_0 t q/2 in F, have
order at least3 after substitution. The real part of(G2) is zero, while
its imaginary part has nonzero t² coefficient at p by hypothesis. By
continuity this coefficient stays bounded away from zero on a smaller z
interval, and smooth Taylor bounds are uniform there. Hence for all small
t>0 the imaginary part does not vanish on this entire real-zero graph.
Any complex zero would have to lie on it, a contradiction. This proves
absence of all other exterior zeros in a sufficiently small coordinate
product neighborhood. The smooth extension used for the implicit function
theorem, if desired, is not required to solve the PDE at negative t.

The conclusion is a local necessary-condition test on a candidate zero wall,
not a global uniqueness theorem. In particular the vanishing of the phase
quantity would leave this test inconclusive; it would not construct another
wall. At an actual simple transverse intersection curve of two zero walls,
the absence conclusion shows that this quantity must vanish wherever both
walls would supply exterior zeros in the neighborhood covered by the
statement. No assertion is made about an unexposed wall hidden entirely on
the other side or about a critical curve whose transverse derivative c is0.

## 1. Normal expansion with all coefficients fixed

Put t=r-a. Since U(a,mu)=0 identically, its tangential derivatives vanish
on that whole local spherical patch. The stated PDE gives

 U_rr(a,mu)=-2q(mu)/a.

Differentiate the PDE once in r before setting r=a. The derivative of
2U_r/r is 2U_rr/r-2U_r/r², and the derivative of r^(-2)L_mu U is
r^(-2)L_mu U_r-2r^(-3)L_mu U. Substituting the boundary identities gives

 U_rrr(a,mu)=(6/a²-k²)q(mu)-L_mu q(mu)/a².

The quotient F(t,mu)=U(a+t,mu)/t for t>0 extends smoothly to t=0 by

 F(t,mu)=integral_0^1 U_r(a+s t,mu) ds.

Its one-sided Taylor expansion, locally uniform in mu with all needed
derivatives, is therefore

 F(t,mu)=q(mu)-t q(mu)/a
   +(t²/6)[(6/a²-k²)q(mu)-L_mu q(mu)/a²]+O(t³).       (1)

Only smoothness on the closed exterior side is used. No continuation as a
Euclidean Helmholtz solution through the physical wall is assumed.

## 2. A real graph containing every possible additional zero

Divide F by the fixed nonzero complex number c=q'(mu0). This is solely an
algebraic device in the proof; it does not change the physical illumination.
Let A(t,mu)=Re(F(t,mu)/c) and B(t,mu)=Im(F(t,mu)/c). At (0,mu0),

 A=0,  A_mu=1,  A_t=0.

The real implicit function theorem on a sufficiently small neighborhood
therefore represents all the zeros of A there by a unique real smooth graph
mu=psi(t), psi(0)=mu0. One may use a smooth extension of F to t<0 to apply
the usual theorem, or its parameter version on the closed half-neighborhood.
Such an extension is only a smooth extension, never an asserted PDE
continuation. Restrict the resulting graph to t>=0. The uniqueness can also
be seen from A_mu being bounded away from zero and the intermediate value
theorem in a small mu interval, uniformly for small t.

The first derivative gives psi'(0)=0. Write
psi(t)=mu0+alpha t²+O(t³), alpha real. Substituting into (1), using q(mu0)=0,
q'(mu0)=c and psi'(0)=0, gives

 F(t,psi(t))/c
   =t²[alpha-L_mu q(mu0)/(6a² c)]+O(t³).             (2)

Since its real part is zero by construction,

 alpha=Re(L_mu q(mu0)/(6a² c)),
 B(t,psi(t))=-t² Im(L_mu q(mu0)/(6a² c))+O(t³).      (3)

Now

 Im(L_mu q(mu0)/c)
   =(1-mu0²) Im(q''(mu0)/q'(mu0)),                  (4)

because -2mu0 is real. By hypothesis this is nonzero. After shrinking the
positive t interval, the right side of (3) has a fixed nonzero sign whenever
t>0. A complex zero of F would first have to lie on the graph A=0 and then
have B=0, which is impossible. Taking a smaller product neighborhood gives
the stated absence of additional exterior zeros of U=tF. Axisymmetry makes
the result uniform in the azimuthal coordinate along the whole latitude.

If instead a C² zero graph were given, differentiating its real-part equation
would identify it with psi, and the full complex version of (2) would force
alpha=L_mu q/(6a² c) to be real. Equivalently mu''(0)/2 equals that number.
This proves the necessary condition as well as the stronger exclusion.

## 3. Exact auxiliary critical circle without a second wall

Take k=a=1. For l=0,1,2 let j_l and y_l be the real spherical Bessel
solutions of the radial Helmholtz equation, normalized by
W(j_l,y_l)(r)=j_l(r)y_l'(r)-j_l'(r)y_l(r)=1/r². Define, for r>0,

 w_l(r)=j_l(1)y_l(r)-y_l(1)j_l(r).

Then w_l solves w_l''+2w_l'/r+[1-l(l+1)/r²]w_l=0,
w_l(1)=0, and w_l'(1)=1. These statements follow by linearity and the
displayed Wronskian; no small-frequency approximation is involved. Set

 U(r,mu)=w_1(r)P_1(mu)
           +i[(2/3)w_2(r)P_2(mu)+(1/3)w_0(r)P_0(mu)].       (5)

The Legendre identity L_mu P_l=-l(l+1)P_l shows term by term that (5)
solves the three-dimensional axisymmetric Helmholtz equation on r>0.
It is analytic in any annulus about r=1 and vanishes on the whole sphere.
Since P_0=1, P_1=mu, P_2=(3mu²-1)/2,

 q(mu)=U_r(1,mu)=mu+i mu².

Thus q(0)=0, q'(0)=1 and Im(q''(0)/q'(0))=2. The gradient of U vanishes
along the equator, while Sections1–2 prove that no second zero surface lies
in its nearby exterior side. This is an exact countertest to the implication
“a boundary critical circle automatically produces an additional zero wall.”
It is an auxiliary annular field and is not represented as a physical
coefficient-one plane-wave scattering example or a same-data obstacle pair.

## 4. Actual physical diagnostic, without upgrading its evidence

The current numerical two-ball solution uses k=1, d=e_z, equal radii3 and
centers0 and (6+g)e_z. Root's independent diagnostic.py reads the current
two_ball.py implementation without modifying it, uses g approximately
2.71056433896696 and mu approximately0.789490405837654, and differentiates
the physical q (not its varying complex normalization) by five-point formulas.
Modes22,28,36,48 and four difference steps are all preserved in OUTPUT.json.

For the more stable modes28–48 and step0.001, the computed ratio is close to

 q''/q' = 1.93471336 + 2.60904102 i,

and L_mu q/(6a²q') is close to

 -0.0157437928 + 0.0182007136 i.

This sizable imaginary part suggests that the first numerical physical
critical-circle candidate fails the second-wall condition. It is still a
floating computation from a finite approximation at approximate parameters;
neither the physical root nor this exact ratio is certified here. The
complete local theorem above is independent of these numbers. An interval
certificate for the physical root and its phase ratio would be required
before applying the theorem conclusively to that actual obstacle.

The first remaining original-target issue is to exclude or realize a second
whole physical zero boundary, not merely a critical curve. A real ratio would
only pass this necessary second-order test; higher-order compatibility and
global boundary closure, incidence and radiation would still have to be proved.

Root also performed a finite Newton continuation of this two-equal-ball
candidate in the common radius, keeping k=1 and the same incident field.
branch_scan.py and BRANCH_SCAN.json preserve the actual run. Along the
computed branch from radii2.1 to8 the sampled imaginary ratios were positive,
approximately2.11 to4.28; the decreasing-radius continuation failed to
converge at2.05. This is not a connected-branch existence theorem, a proof
of phase nonvanishing between samples, or an exclusion of other branches.
The finite search only tests whether this immediate continuation readily
produces a candidate passing the necessary phase condition; it did not.
