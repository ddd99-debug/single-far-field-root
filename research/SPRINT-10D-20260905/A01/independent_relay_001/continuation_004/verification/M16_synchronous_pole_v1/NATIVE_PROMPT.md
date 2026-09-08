Run_id: 20260908T153249Z_fe0fb81c94db. Statement: Let alpha and beta be the first and second positive zeros of j_1:

    pi<alpha<3pi/2,       2pi<beta<5pi/2.

Put r_*=alpha/k and R_*=beta/k. Choose two nonparallel directions omega_1,omega_2, and two geodesic disk windows of physical radius epsilon centered at R omega_i on S_R. Let U_(R,epsilon) be the exact finite-energy Dirichlet screen total field for the sphere with these windows removed. Its incident wave is exactly p.

Let g_R be the exterior normal derivative of the physical closed-sphere total field on S_R. Assume

    Im(conjugate(g_(R_*)(R_*omega_1)) g_(R_*)(R_*omega_2))!=0.       (1.1)

Such pairs exist at R_*; the fixed-incident exterior Cauchy/constant-phase argument proves that g_(R_*) cannot take values in one real line, and a small perturbation makes the two axes nonparallel.

Let kappa>0 be the disk constant defined by

    2|D| psi_0=1 on the unit disk,  psi_0=0 off that disk,
    kappa=integral psi_0.

Set C_*=3/(4pi R_*^2), q=omega_1 dot omega_2, and suppose

    [R(epsilon)-R_*]/epsilon^3 -> s,
    s not in {0,-kappa C_*(1+q),-kappa C_*(1-q)}.                  (1.2)

Then there are a direction theta_0 and h>0, with

    0<r_*-h<r_*+h<R_*,

such that, for every sufficiently small epsilon,

    U_(R(epsilon),epsilon)(r theta_0)!=0
        for all r in [r_*-h,r_*+h].                             (1.3)

Consequently no nonempty open zero-boundary domain Omega can satisfy

    B_(r_*-h) subset Omega,       closure(Omega) subset B_(r_*+h),
    U_(R(epsilon),epsilon)=0 on the entire boundary(Omega).       (1.4)

No smoothness or radial-graph condition is imposed on Omega. Thus a closed zero surface surrounding the origin and remaining in this fixed thin annulus around the first j_1 zero sphere is excluded in the stated synchronous regime.

For each such epsilon, the same exclusion holds for sufficiently thin smooth physical thickenings of the screen. The thickness must be chosen last, depending on epsilon. This is an application of the previously proved fixed-screen thickening theorem; no uniform thickness rate is asserted here.

The exceptional scales in (1.2) are not discarded as nonexistent. The exact reduction below remains valid there, but the stated limiting inversion and the ensuing exclusion do not.

Also prove the exact pole-removed finite equation at and near the second j1 pole, strict positive imaginary matrix part, uniform aperture moments, the reflection-decoupled epsilon^5 third mode and epsilon^6 bright imaginary scale as fully stated in sections 3-9. The exceptional detunings and nonuniform moving walls remain outside the closed-node exclusion. The previous fixed-screen physical thickening proof is appended in full; no verdict is a premise.. Proof:
# Synchronous second-radial resonance: exact reduction and a closed-node exclusion

RH_MODE: AUDIT_RH. Contract: A_INDEPENDENT_RELAY_V1_20260908. This is a new author-side candidate, not a fresh native result. The original k>0, d in S^2 and coefficient-one incident wave p(x)=exp(ik d dot x) are fixed. No B activity, recursive team, installation, or native submission was used.

## 1. Precise result

Let alpha and beta be the first and second positive zeros of j_1:

    pi<alpha<3pi/2,       2pi<beta<5pi/2.

Put r_*=alpha/k and R_*=beta/k. Choose two nonparallel directions omega_1,omega_2, and two geodesic disk windows of physical radius epsilon centered at R omega_i on S_R. Let U_(R,epsilon) be the exact finite-energy Dirichlet screen total field for the sphere with these windows removed. Its incident wave is exactly p.

Let g_R be the exterior normal derivative of the physical closed-sphere total field on S_R. Assume

    Im(conjugate(g_(R_*)(R_*omega_1)) g_(R_*)(R_*omega_2))!=0.       (1.1)

Such pairs exist at R_*; the fixed-incident exterior Cauchy/constant-phase argument proves that g_(R_*) cannot take values in one real line, and a small perturbation makes the two axes nonparallel.

Let kappa>0 be the disk constant defined by

    2|D| psi_0=1 on the unit disk,  psi_0=0 off that disk,
    kappa=integral psi_0.

Set C_*=3/(4pi R_*^2), q=omega_1 dot omega_2, and suppose

    [R(epsilon)-R_*]/epsilon^3 -> s,
    s not in {0,-kappa C_*(1+q),-kappa C_*(1-q)}.                  (1.2)

Then there are a direction theta_0 and h>0, with

    0<r_*-h<r_*+h<R_*,

such that, for every sufficiently small epsilon,

    U_(R(epsilon),epsilon)(r theta_0)!=0
        for all r in [r_*-h,r_*+h].                             (1.3)

Consequently no nonempty open zero-boundary domain Omega can satisfy

    B_(r_*-h) subset Omega,       closure(Omega) subset B_(r_*+h),
    U_(R(epsilon),epsilon)=0 on the entire boundary(Omega).       (1.4)

No smoothness or radial-graph condition is imposed on Omega. Thus a closed zero surface surrounding the origin and remaining in this fixed thin annulus around the first j_1 zero sphere is excluded in the stated synchronous regime.

For each such epsilon, the same exclusion holds for sufficiently thin smooth physical thickenings of the screen. The thickness must be chosen last, depending on epsilon. This is an application of the previously proved fixed-screen thickening theorem; no uniform thickness rate is asserted here.

The exceptional scales in (1.2) are not discarded as nonexistent. The exact reduction below remains valid there, but the stated limiting inversion and the ensuing exclusion do not.

## 2. The second j_1 pole is isolated from every other angular degree

The positive j_1 zeros solve tan z=z and are simple. At either root z,

    j_0(z)=cos z!=0,       j_1'(z)=j_0(z).

At beta, recurrence gives

    j_2(beta)=-cos beta,
    j_3(beta)=-5 cos beta/beta,
    j_4(beta)=cos beta(1-35/beta^2)>0.                           (2.1)

Here cos beta>0 and beta>2pi>6.

For angular degree l, the squared radial Dirichlet zeros are the eigenvalues on (0,1) of

    -w''+l(l+1)w/r^2,

with the regular Dirichlet condition at zero and Dirichlet condition at one. The forms have common H^1_0 domain by Hardy's inequality. Min-max and the strictly larger centrifugal potential show that each fixed-index zero increases strictly with l.

In particular the second zero of j_4 is larger than beta. Since j_4 is positive near zero and at beta, and its zeros are simple, its first zero cannot be below beta: that would require two sign changes before beta. Hence its first zero is above beta. Every degree l>=4 has its first zero still larger. Together with (2.1) and j_0(beta)!=0, only degree one is resonant at beta.

Choose a small closed interval I about R_* on which j_1'(kR)!=0, all other angular denominators stay nonzero, and the only degree-one zero is R_*. The same reasoning shows j_l(alpha)!=0 for l!=1: for l>=2 the first zero is larger than alpha, and j_0(alpha)!=0.

## 3. Remove the pole before taking the aperture limit

Use a real orthonormal degree-one basis on S_R:

    e_j^R(R theta)=sqrt(C_R) theta_j,
    C_R=3/(4pi R^2),       j=1,2,3.

Write E_R t=sum_j t_j e_j^R and E_R^* h=(integral h e_j^R dS)_j, so Pi_1=E_R E_R^* is the degree-one projection.

The interior-minus-outgoing-exterior interface operator has multipliers

    b_l(R)=k j_l'(kR)/j_l(kR)-tau_l(R),
    tau_l(R)=k h_l^(1)'(kR)/h_l^(1)(kR).

For R!=R_* set gamma_R=k j_1'(kR)/j_1(kR). Define the pole-removed operator A_R at ALL R in I by

    A_R on l!=1: multiplier b_l(R);
    A_R on l=1: multiplier -tau_1(R).

Then the exact identity away from the pole is

    B_R=A_R+gamma_R Pi_1.                                  (3.1)

The A_R are continuous through R_*. Relative to the Laplace interface operator B_0,R with multipliers (2l+1)/R, the difference A_R-B_0,R is uniformly bounded on L^2(S_R), for R in I. For large l this follows from the fixed-positive-argument recurrences

    b_l(R)=(2l+1)/R-k j_(l+1)(kR)/j_l(kR)
                         -k h_(l-1)^(1)(kR)/h_l^(1)(kR),

whose last ratios are O(1/l), uniformly on the compact kR interval. The finite remaining modes are bounded after the degree-one pole is removed. The leading fixed-argument power series

    j_l(z)=z^l/(2l+1)!![1+O(1/l)],
    y_l(z)=-(2l-1)!!z^(-l-1)[1+O(1/l)]

and their recurrences give precisely these uniform bounds.

Let V_(R,epsilon) be the closure in H^(1/2)(S_R) of smooth functions compactly supported in the two open windows, extended by zero elsewhere. The Laplace form is

    q_0,R(h)=1/(2pi) double_integral
                   |h(x)-h(y)|^2/|x-y|^3 dS_x dS_y
                +(1/R) integral |h|^2.                     (3.2)

The constant follows from the ball's Laplace Poisson kernel and Kelvin transform: B_0,R=2 Lambda_int,0+1/R. On functions supported in the two windows, integrating against an exterior annulus of size epsilon gives uniformly

    ||h||_2^2<=C epsilon q_0,R(h).

Therefore, for all sufficiently small epsilon uniformly in R in I,

    Re <A_R h,h> >= q_0,R(h)/2.                            (3.3)

Let S_(R,epsilon) be the inverse of this restricted variational operator: S f is the unique h in V with <A_R h,v>=integral f conjugate(v) for all v in V.

The singular degree has been removed BEFORE asserting uniform coercivity. Applying the fixed-R estimate to B_R itself would be invalid in this regime.

## 4. Exact three-dimensional effective equation, including the pole

Define

    M=E_R^* S E_R,       b=E_R^* S g_R,
    sigma_R=j_1(kR)/(k j_1'(kR)).                            (4.1)

All these quantities are defined at R=R_*, and sigma_(R_*)=0. The exact screen equation is equivalent to

    (sigma_R I+M)t=b,                                      (4.2)
    h=S(g_R-E_R t),       E_R^*h=sigma_R t.                 (4.3)

For R!=R_* this is simply finite-rank elimination in (3.1), with t=gamma_R E_R^*h. At the pole it is the Fredholm-compatible continuation, not an assignment of a value to a divergent logarithmic derivative.

The interior solution is exactly

    U_in(x)= [j_1(k|x|)/(k j_1'(kR))] E_R(xhat)t
                        +P_R^reg h(x),                    (4.4)

where P_R^reg uses all interior Poisson modes except l=1. Its trace is

    sigma_R E_R t+(I-Pi_1)h=h.

Its normal derivative has resonant part E_R t. Thus A_R h+E_R t=g_R is precisely the weak normal matching on the open windows, including when R=R_*. The exterior field is the closed-sphere physical field plus the outgoing exterior Poisson extension of h. The traces match and vanish on the screen, so the resulting field is the exact connected-complement finite-energy screen solution with incident p.

The matrix in (4.2) is invertible for every real R in I and every sufficiently small positive epsilon. Here is a direct proof. The imaginary part of A_R is minus the imaginary part of the outgoing exterior DtN. Its eigenvalues satisfy

    Im tau_l=1/[k R^2 |h_l^(1)(kR)|^2]>0.

For c!=0 let v=S E_R c. The load E_R c cannot vanish on an open window unless c=0, so v!=0. The variational identity gives

    a_R(v,v)=conjugate(c^* M c),
    Im(c^* M c)=Im<T_ext v,v>>0.                            (4.5)

Since sigma_R is real, sigma_R I+M has strictly positive Hermitian imaginary part and no kernel.

Finally, the Bessel equation at beta gives

    sigma_R=(R-R_*)+O((R-R_*)^2).                           (4.6)

Thus sigma, not an uncontrolled infinite pole coefficient, is the natural detuning variable.

## 5. Uniform aperture moments for the regular operator

For a smooth load f with uniformly bounded derivatives, (3.3) gives

    q_0,R(S f)=O(epsilon^3),   ||S f||_2=O(epsilon^2),
    ||S f||_1=O(epsilon^3).                                 (5.1)

The constants are uniform for R in I. On a window centered at q_i=R omega_i, rescale physical geodesic coordinates by x=exp_(q_i)(epsilon y) and h(x)=epsilon H_i(y). The normalized weak equation converges to

    2|D| H_i=f(q_i) on the unit disk,
    H_i=0 off the disk.                                    (5.2)

For clarity, the proof uses the exact kernel (3.2). Its local distances and area measures converge to the planar ones uniformly relative to the fractional kernel. The H^(1/2) energy bound controls the local errors by Cauchy--Schwarz. Tails beyond rescaled radius M are bounded by C/M and then removed. The other window stays a fixed distance away. The uniformly L^2-bounded A_R-B_0,R contributes O(epsilon^4) to the bilinear equation, whereas its principal scale is epsilon^3. These errors vanish uniformly even when R depends on epsilon.

The limiting disk space is the closure of C_c^infinity of the disk in H^(1/2)(R^2). A supported function can be contracted into the disk and then mollified, so no edge trace identification is presumed. The flat form is coercive by interaction with the zero exterior. Uniqueness identifies every weak limit in (5.2), and the integral moments converge.

Consequently, along any R(epsilon)->R_*,

    epsilon^-3 S f dS  -> kappa sum_i f(R_*omega_i) delta_(R_*omega_i)
                                                               (5.3)

weakly against smooth tests, with uniformly bounded total variation. For smooth Poisson kernels on a fixed interior compact set, the same assertion gives convergence of all derivatives of their integrals.

Put v_i=sqrt(C_*) omega_i, let V be the 3 by 2 matrix with columns v_i, and let g=(g_1,g_2)^T with g_i=g_(R_*)(R_*omega_i). Equations (5.1)--(5.3) give

    M/epsilon^3 -> kappa V V^T,
    b/epsilon^3 -> kappa V g.                              (5.4)

This is a uniform regular-part argument; it does not exchange a fixed-R singular estimate with R->R_*.

## 6. The bright epsilon^3 scale and the next interior field

Under (1.2), the limiting matrix

    s I+kappa V V^T

is invertible. Its eigenvalues are s on the direction perpendicular to the two window centers, and s+kappa C_*(1+q), s+kappa C_*(1-q) on their plane. From (4.2) and (5.4),

    t->t_0=kappa(s I+kappa V V^T)^-1 Vg.

Define the effective window loads

    f=g-V^T t_0=s(s I_2+kappa V^T V)^-1 g.                  (6.1)

The matrix multiplying g is real and invertible. Assumption (1.1) therefore implies Im(conjugate(f_1)f_2)!=0. Moreover,

    t_0=(kappa/s)V f.                                      (6.2)

Let

    A_epsilon(theta)=E_R(theta)t/[k j_1'(kR)].

Its limit is

    A_0(theta)=D [f_1(theta dot omega_1)+f_2(theta dot omega_2)],
    D=kappa C_* /[s k j_1'(beta)] !=0,                    (6.3)

where D is real. Formula (4.4) gives the exact decomposition

    U_(R,epsilon)(r theta)
        =j_1(kr) A_epsilon(theta)+epsilon^3 W_epsilon(r theta),
    W_epsilon=epsilon^-3 P_R^reg h.                        (6.4)

The forcing g_R-E_R t converges smoothly to the loads in (6.1), so (5.3) yields, on every fixed compact ball inside B_(R_*),

    W_epsilon -> W_0
       =kappa sum_i f_i K_*^reg(.,R_*omega_i)               (6.5)

in every C^m norm. Here

    K_*^reg(r theta,R_*omega)
      =1/(4pi R_*^2) sum_(l!=1)(2l+1)
                  j_l(kr)/j_l(beta) P_l(theta dot omega).

All remaining denominators are nonzero, and the series converges with every derivative on compact interior balls.

## 7. A nonzero phase residual on the first radial zero sphere

At r=r_*, write

    tau(mu)=1/(4pi R_*^2) sum_(l!=1)(2l+1)
                         j_l(alpha)/j_l(beta) P_l(mu).

It is real analytic. Its degree-zero coefficient is

    j_0(alpha)/[4pi R_*^2 j_0(beta)] !=0.                   (7.1)

Let mu_i=theta dot omega_i. From (6.3)--(6.5),

    Im(conjugate(A_0(theta)) W_0(r_*theta))
      =D kappa Im(conjugate(f_1)f_2)
                      [mu_1 tau(mu_2)-mu_2 tau(mu_1)].      (7.2)

The bracket is not identically zero. If it were, the map theta->(mu_1,mu_2) has an image containing a neighborhood of (0,0), because the two directions are nonparallel. Thus

    x tau(y)-y tau(x)=0

for all sufficiently small real x,y. Fixing a small x!=0 shows tau(y)=c y near zero. Analyticity extends that identity throughout (-1,1), contradicting its nonzero degree-zero coefficient (7.1).

Choose theta_0 with the nonzero value in (7.2). Continuity supplies h>0 such that

    Im(conjugate(A_0(theta_0)) W_0(r theta_0))

stays bounded away from zero on [r_*-h,r_*+h]. Importantly, the exact resonant term in (6.4) contributes no phase residual:

    Im(conjugate(A_epsilon(theta_0))
              j_1(kr) A_epsilon(theta_0))=0.

Therefore (6.5) gives, uniformly on that interval,

    epsilon^-3 Im(conjugate(A_epsilon(theta_0))
                          U_(R,epsilon)(r theta_0))
      -> Im(conjugate(A_0(theta_0)) W_0(r theta_0)) !=0.

This proves (1.3). It also shows why merely moving the candidate nodal sphere by a real normal displacement cannot remove this residual.

If an Omega satisfying (1.4) existed, the ray r theta_0 starting in its inner ball would have a first exit before leaving the outer ball. That exit is a boundary point in the interval where (1.3) says the field is nonzero. This proves the announced exclusion.

For a smooth physical thickening, the fixed-screen convergence theorem gives a sufficiently small thickness, depending on epsilon, for which the field difference on this compact radial segment is smaller than the positive minimum in (1.3). The same ray obstruction persists. The inner compact ball is contained in its connected exterior for all such small thicknesses.

## 8. The third mode really has an epsilon^5 scale

The rank deficiency in (5.4) is geometric and cannot be ignored. Let n be a unit normal to the plane P=span(omega_1,omega_2). Reflection in P preserves the sphere, both circular windows, and A_R. The basis function e_n is odd, while every degree-one function with axis in P is even. Thus the exact matrix M is block diagonal between P and R n:

    M_(n,P)=M_(P,n)=0.                                     (8.1)

Let Psi_1 be the unique disk solution 2|D|Psi_1=y_1, zero off the disk, and put

    kappa_1=integral y_1 Psi_1>0.

For a load f vanishing at both window centers, the same uniform argument as in section 5 uses h=epsilon^2 H and the limiting linear load grad_S f(q_i) dot y. The energy is O(epsilon^5), and pairing with another such load gives

    epsilon^-5 integral (S f) g dS
       -> kappa_1 sum_i grad_S f(q_i) dot grad_S g(q_i).     (8.2)

For complex loads this is the bilinear identity; real basis loads give its positive diagonal. Rotational symmetry of the disk makes the two coordinate constants equal and the mixed constant zero.

Since grad_S e_n(q_i)=sqrt(C_*) n/R_*, (8.2) gives

    M_nn/epsilon^5 -> c_5=2 kappa_1 C_*/R_*^2>0.            (8.3)

The restricted operator is symmetric in the complex bilinear pairing, so

    b_n=integral (S e_n) g_R.

The function S e_n is odd under reflection in P; the even part of g_R contributes zero. The odd part vanishes at both centers. Hence

    b_n/epsilon^5 -> b_5
       =kappa_1 sum_i grad_S e_n(q_i) dot grad_S g_(R_*)(q_i).
                                                               (8.4)

In particular, if [R-R_*]/epsilon^5->s_5 with s_5!=-c_5,

    t_n -> b_5/(s_5+c_5),                                  (8.5)

while the planar component has the leading limit determined by

    kappa (V V^T)|_P t_P=kappa Vg.

This exhibits a different synchronous scale. At that scale the leading effective loads at the window centers vanish, so the epsilon^3 residual used in section 7 is zero. Higher aperture moments are genuinely needed; one cannot extend (1.3) to this regime by continuity in s.

## 9. Radiation enters the bright matrix one order of coupling later

For completeness the exact identity (4.5) also identifies the scale of the imaginary matrix part. The imaginary outgoing DtN has a smooth real kernel J_R(x,y), since its positive harmonic multipliers 1/[kR^2|h_l^(1)(kR)|^2] decay faster than every power of l.

The measures epsilon^-3 S E_R c dS have uniformly bounded total variation and converge to kappa sum_i (v_i dot c) delta_(q_i). Applying this to the smooth quadratic kernel gives

    epsilon^-6 Im(c^* M c)
       -> kappa^2 sum_(i,j)
           conjugate(v_i dot c) J_(R_*)(q_i,q_j)(v_j dot c).
                                                               (9.1)

The two-point kernel matrix is positive definite: all its harmonic weights are positive, and a nonzero finite combination of distinct point masses has a nonzero spherical-harmonic coefficient. Thus the limit is strictly positive for nonzero c in P.

The bright radiative imaginary part is therefore of order epsilon^6, whereas its leading real shift is epsilon^3. Locating a resonance within its epsilon^6 width requires the intervening real corrections to M. The leading matrix (5.4) alone does not locate that resonance accurately enough.

## 10. Scope and unresolved cases

The new result covers a true simultaneous limit and gives a complete exclusion for the nondegenerate bright epsilon^3 scale (1.2). It neither applies a fixed-R theorem uniformly through the pole nor mistakes the leading spherical zero set for an exact boundary.

It does not resolve s=0, the two bright singular values, the dark resonance s_5=-c_5, or an arbitrary nonaxisymmetric moving outer wall. The latter requires its own shape expansion. The companion REAL_SHAPE_PHASE_OBSTRUCTION.md proves that the natural first-order smooth-shape phase equation has no solution when its aperture term contains a nonzero finite point source and the leading degree-one mode has independent real and imaginary parts. That is an exact linearized obstruction; transferring it to all moving-wall families requires a proved remainder statement.

The first unclosed condition for the untouched degenerate synchronous regimes is the next nonzero aperture-moment and pole-shift expansion together with the actual real boundary-phase equation. No original equal-far-field obstacle pair has been constructed or excluded in full.


# Complete dependency appendix: physical screen and fixed-screen thickening

# Complete candidate proof: physical exterior phase vortex

Status: AUTHOR_CANDIDATE_UNVERIFIED. This file is the complete mathematical input, including the window and thickening limits. No numerical root, native verification, or original-goal completion is asserted.

Throughout, k>0 and d in S^2 are the originally fixed values, p(x)=exp(ik x dot d) has coefficient one, and outgoing spherical waves use exp(ikr)/r. All surfaces and auxiliary parameters below are chosen in these physical coordinates. Standard variational pairings are linear in the first entry and conjugate-linear in the second.

## 1. The spherical interface operator

Write S_R={|x|=R}. Initially fix R such that k^2 is not a Dirichlet eigenvalue of B_R. If h in H^(1/2)(S_R), denote by P_int h the regular interior Helmholtz solution with trace h, and by P_ext h the outgoing exterior Helmholtz solution with trace h. Both maps and their normal traces are defined by spherical harmonic expansion and extend continuously to the usual trace spaces. Normals in both normal traces point in the increasing-r direction. Set

    B_k h = partial_r P_int h - partial_r P_ext h.

On a degree-l spherical harmonic this operator has eigenvalue

    b_l(k,R)=k[j_l'(kR)/j_l(kR)-h_l^(1)'(kR)/h_l^(1)(kR)].       (1.1)

The real positive argument has h_l^(1)!=0: its real and imaginary parts j_l,y_l cannot vanish together, by their nonzero Wronskian. Nonresonance supplies j_l(kR)!=0.

At zero frequency the interior and decaying exterior eigenvalues are l/R and -(l+1)/R. Consequently

    B_0 Y_lm=(2l+1)Y_lm/R.

The fixed-positive-argument large-order expansions give

    j_l'(z)/j_l(z)=l/z+O(1/l),
    h_l^(1)'(z)/h_l^(1)(z)=-(l+1)/z+O(1/l).                    (1.2)

For clarity, these follow by inserting the leading fixed-z power series for j_l and y_l into their logarithmic derivatives; equivalently use their order recurrences and the ratios j_(l+1)/j_l=O(1/l), h_(l-1)^(1)/h_l^(1)=O(1/l). In particular the exact recurrence gives

    b_l(k,R)=(2l+1)/R-k j_(l+1)(kR)/j_l(kR)
                         -k h_(l-1)^(1)(kR)/h_l^(1)(kR)

for l>=1. The leading terms are j_l(z)=z^l/(2l+1)!![1+O(1/l)] and y_l(z)=-(2l-1)!!z^(-l-1)[1+O(1/l)]. The power-series remainders are uniform on each compact positive z interval, so the two displayed ratios are O(1/l); the finite remaining l are covered by nonresonance and the Hankel Wronskian. These are the ordinary fixed-argument, large-order expansions, not a high-frequency approximation.

Thus, for this fixed nonresonant R,

    B_k=B_0+E_R,      ||E_R||_(L2 -> L2) < infinity.            (1.3)

The constant may diverge as R approaches an interior resonance; we never assume otherwise.

The exact Laplace interface quadratic form is

    q_0(h,h)=<B_0 h,h>
      = (1/(2pi)) integral_(S_R) integral_(S_R)
            |h(x)-h(y)|^2/|x-y|^3 dS_x dS_y
        +(1/R) integral_(S_R)|h|^2 dS.                         (1.4)

One way to verify the constant is to differentiate the ball's Poisson kernel: the interior Laplace normal map is

    Lambda_int,0 h(x)=(1/(2pi)) PV integral_(S_R)
                       (h(x)-h(y))/|x-y|^3 dS_y.

The Kelvin transform gives Lambda_ext,0=-Lambda_int,0-1/R. Symmetrizing the displayed integral proves (1.4). This also proves the equivalence of q_0 with the H^(1/2)(S_R) norm. All formulas first hold for smooth h and extend by completion.

## 2. Two small windows: exact equation and uniform estimates

Fix two different, non-antipodal directions omega_1,omega_2, and let q_j=R omega_j. Let W_(epsilon,j) be the geodesic disk of radius epsilon around q_j; epsilon is sufficiently small that their closures are disjoint. Let W_epsilon be their union and

    Sigma_(R,epsilon)=S_R\W_epsilon.

This auxiliary screen is compact and has two smooth boundary circles. Its complement is connected. Let V_epsilon be the closure of C_c^infinity(W_epsilon) in H^(1/2)(S_R), extended by zero outside W_epsilon.

Let U_R^closed be the physical field for the solid closed sphere B_R, and put g_R=partial_r U_R^closed on S_R. The two-window screen solution is given exactly by

    U_in=P_int h_epsilon,
    U_out=U_R^closed+P_ext h_epsilon,                           (2.1)

where h_epsilon in V_epsilon solves

    <B_k h_epsilon,v>=integral_(W_epsilon) g_R conjugate(v)dS
                         for every v in V_epsilon.            (2.2)

Indeed, the traces from the two sides coincide with h_epsilon, both vanish on the screen, and (2.2) imposes equality of the normal derivatives across the open windows. The resulting global H1_loc field is a weak Helmholtz solution off the screen. It has exactly incident p and an outgoing remainder. Uniqueness follows from Green's identity, the outgoing flux identity, Rellich and continuation on the connected screen complement. The variational formulation below proves existence at sufficiently small epsilon.

For h supported in W_epsilon,

    ||h||_L2^2 <= C epsilon q_0(h,h).                          (2.3)

This estimate follows directly from (1.4): for x in a window take y outside both windows in a fixed-multiple-epsilon annular region around that window. It has area bounded below by c epsilon^2, its distances to x are bounded above by C epsilon, and h(y)=0. Integrating this portion of the nonnegative double integral gives q_0>=c epsilon^(-1)||h||_L2^2. The constants depend on the fixed sphere and separated window centers, not epsilon.

By (1.3) and (2.3), for sufficiently small epsilon (with R fixed),

    Re <B_k h,h> >= (1-C_R C epsilon)q_0(h,h)
                  >= q_0(h,h)/2.                             (2.4)

Lax--Milgram on V_epsilon therefore gives the unique h_epsilon. Since g_R is smooth, its L2 norm on the windows is O(epsilon). Testing by h_epsilon and using (2.3) proves

    q_0(h_epsilon,h_epsilon)<=C epsilon^3,
    ||h_epsilon||_L2^2<=C epsilon^4.                          (2.5)

These are estimates for the exact solution of (2.2). No point-interaction model is substituted for the windows.

## 3. The epsilon^3 transmission limit

Use geodesic coordinates x_(epsilon,j)(y)=exp_(q_j)(epsilon y) for |y|<1, with orthonormal tangent coordinates, and define

    H_(epsilon,j)(y)=h_epsilon(x_(epsilon,j)(y))/epsilon,

extended by zero outside the unit disk D in R^2. The estimates (2.5), the exact kernel (1.4), and the uniformly smooth coordinate maps give boundedness of H_(epsilon,j) in H^(1/2)(R^2). The zero extension has support in closure(D).

Here is a detailed account of this localization, including the tails. In a fixed coordinate neighborhood of q_j the metric and distance are uniformly comparable to their planar counterparts. Rescaling its double integral in (1.4) divides q_0 by epsilon^3 and bounds the planar seminorm on every fixed disk |y|<M. The omitted planar tail outside a fixed M>2 is bounded by C||H_(epsilon,j)||_L2^2/M, because H is supported in D and the kernel is |x-y|^(-3). The rescaled L2 norm is bounded by epsilon^(-4)||h_epsilon||_L2^2. These facts give the full uniform H^(1/2) bound.

The space of H^(1/2)(R^2) functions supported in closure(D) equals the closure of C_c^infinity(D). For this disk, no delicate edge trace assertion is needed: first contract a supported function by H(y)->H(y/rho), rho<1, which converges in H^(1/2) as rho increases to one; then mollify while keeping support inside D. Thus each weak limit belongs to this closed space, denoted V_D.

Take a weakly convergent subsequence H_(epsilon,j) -> H_j. In (2.2) test with a function supported in one window and equal to epsilon psi(y) in its coordinates, with psi in C_c^infinity(D). After dividing by epsilon^3, (1.4) converges to

    a_flat(H_j,psi)
      = (1/(2pi)) integral_(R2) integral_(R2)
           (H_j(x)-H_j(y)) conjugate(psi(x)-psi(y))
                           /|x-y|^3 dxdy
      = g_R(q_j) integral_D conjugate(psi).                    (3.1)

The bilinear limit can be justified without postulating convergence of an unknown strong profile. On every fixed rescaled disk the metric coefficients and the rescaled kernel approach the flat ones uniformly relative to |x-y|^(-3). Cauchy--Schwarz in the uniformly bounded fractional seminorm controls the resulting error. Pairing the limiting flat form with the fixed smooth psi then passes through weak H^(1/2) convergence. For points outside radius M the preceding tail bound, applied bilinearly, is uniform and tends to zero as M tends to infinity. Contributions from the other window are O(epsilon^6) before normalization (the centers remain a positive distance apart and each L1 trace is O(epsilon^3)); the remaining far-sphere and (1/R)L2 terms are O(epsilon^4). Finally the E_R term in (1.3) is bounded by C_R||h_epsilon||_L2||v_epsilon||_L2=O(epsilon^4). All vanish after division by epsilon^3. The right side converges by smoothness of g_R and the area Jacobian. This proves (3.1).

The form a_flat is exactly the form of 2|D| and is coercive on V_D, by the same outside-support argument used in (2.3). Let psi_0 in V_D solve

    a_flat(psi_0,psi)=integral_D conjugate(psi),   psi in V_D.

It is real, by uniqueness, and

    kappa:=integral_D psi_0=a_flat(psi_0,psi_0)>0.              (3.2)

Strict positivity follows because the right-hand-side functional is nonzero and hence psi_0!=0. Therefore H_j=g_R(q_j)psi_0. Uniqueness of each weak limit gives convergence of the whole family, and in particular convergence of its integral moments.

For x in a fixed compact subset K of B_R the interior Poisson representation is

    U_in(x)=sum_j integral_(W_(epsilon,j)) K_R(x,y)h_epsilon(y)dS_y.

Every x derivative of K_R is smooth as a function of y in these windows. Also ||h_epsilon||_L1=O(epsilon^3). Replacing y by q_j in any fixed x derivative thus has O(epsilon^4) error, uniformly on K. Using the weak integral-moment convergence proves, for every finite m,

    epsilon^(-3) U_(R,epsilon)|_K
      -> kappa sum_j g_R(q_j)K_R(.,q_j) in C^m(K).             (3.3)

R has been fixed throughout sections 1--3. No estimate uniform through an interior pole was invoked.

## 4. A resonant pole with two independent complex coefficients

Let alpha be the first positive zero of j_1, equivalently the unique root of tan alpha=alpha in (pi,3pi/2), and put R_0=alpha/k. This zero is simple: j_1'(alpha)=j_0(alpha)!=0. No other angular degree has a zero at alpha. For l=0 its zeros are positive multiples of pi. For l>=2 the first radial Dirichlet eigenvalue is strictly larger than that for l=1, by the one-dimensional Rayleigh quotient with centrifugal potential l(l+1)/r^2; subsequent zeros are larger still. Thus the degree-one pole is isolated, with its three angular modes.

Although the interior ball is resonant at R_0, the exterior physical closed-sphere field and g_R are regular there. In fact its normal derivative has the convergent spherical expansion

    g_R(R omega) = -i/(kR^2) sum_(l>=0)
                       (2l+1)i^l P_l(omega dot d)/h_l^(1)(kR), (4.1)

obtained from the spherical Bessel Wronskian. The reciprocal Hankel coefficients decay faster than exponentially in l, uniformly for R near R_0; all angular derivatives and R derivatives therefore converge locally uniformly.

There are directions omega_1,omega_2, not parallel to one another, for which

    Im(conjugate(g_(R_0)(R_0 omega_1))
                         g_(R_0)(R_0 omega_2)) !=0.           (4.2)

To prove existence, suppose all values of g_(R_0) lay in a single real line in C. For a suitable phase beta, Im(exp(-i beta)U_(R_0)^closed) would have zero Dirichlet and normal data on the sphere. Extend it by zero across the sphere. The zero Cauchy data give a weak Helmholtz solution across it; its harmonic lift exp(kt) times that solution is real analytic. Continuation would force the imaginary part to vanish throughout the connected exterior. But along x=t_l d with kt_l=beta+pi/2+2pi l, its value is 1+O(1/t_l), a contradiction. The identically zero g case has the same contradiction. Hence a pair with (4.2) exists. By continuity, its directions can also be chosen nonparallel; (4.2) persists under small directional perturbations.

Fix such directions. Write c_j=g_(R_0)(R_0 omega_j). The interior Poisson kernel is

    K_R(x,R omega)= (1/(4pi R^2)) sum_(l>=0)
       (2l+1) j_l(kr)/j_l(kR) P_l((x/r) dot omega).            (4.3)

For R approaching R_0 through nonresonant radii,

    j_1(kR) K_R(x,R omega)
      -> (3/(4pi R_0^2)) j_1(kr) (x/r) dot omega              (4.4)

in every C^m norm on compact interior sets, uniformly in omega. At x=0 the right side has its smooth limiting value. To justify (4.4), separate the l=1 terms. The other finite-degree denominators stay nonzero. The remaining large-degree series and each of its derivatives converge geometrically on any ball strictly smaller than B_(R_0), since j_l(kr)/j_l(kR)=(r/R)^l[1+O(1/l)] uniformly there. This proves a uniformly bounded remainder after removing the pole, not a formal mode truncation.

Combining (4.1) and (4.4), define the exact limit

    F(x)= (3 kappa/(4pi R_0^2))
                 [j_1(kr)/r] (c_1 omega_1+c_2 omega_2) dot x. (4.5)

The real and imaginary parts of A=c_1 omega_1+c_2 omega_2 are linearly independent over R by (4.2) and independence of omega_1,omega_2. On the plane P spanned by these directions, the map x -> A dot x is an invertible real-linear map from P to C. Since j_1(kr)/r -> k/3 as r->0, F has a regular complex zero at the origin. On a sufficiently small oriented circle gamma_0 in P, F is nonzero and its winding is +1 after choosing the orientation. Its transverse real Jacobian remains invertible on a sufficiently small disk bounded by that circle.

## 5. Sequential choices produce an exact screen vortex

Choose a closed ball K centered at the origin, strictly inside B_(R_0), containing the preceding disk and a neighborhood of it. Choose a C1 tolerance tau>0 so small that every complex C1 field within tau of F on K is nonzero on gamma_0, has winding +1 there, and has rank-two real derivative at every zero in that disk. Such a tolerance exists by the positive boundary minimum and the positive minimum transverse singular value of F on a sufficiently small disk. Winding gives a zero in the disk; the derivative condition makes it regular.

First choose a nonresonant R sufficiently close to R_0 that

    j_1(kR) kappa sum_j g_R(R omega_j)K_R(.,R omega_j)

is within tau/3 of F in C1(K). This follows from section 4. Now hold that R fixed and choose epsilon sufficiently small that (3.3), multiplied by the fixed nonzero j_1(kR), has error less than tau/3. The normalized exact screen field

    F_screen = j_1(kR) epsilon^(-3) U_(R,epsilon)

is then within 2tau/3 of F. Thus it has a regular interior vortex near the origin and winding +1 on gamma_0. Its normalization is a nonzero spatial constant used only to compare fields; it does not change zero sets or phase circulation. The underlying screen scattering problem still has exactly incident p.

The screen itself is not an admissible open obstacle. The remaining section supplies an actual smooth thickening and proves persistence, rather than declaring screen realizability by assumption.

## 6. Smooth thickenings and density of the limiting energy space

For this now fixed R and epsilon, write Sigma for the compact two-window screen. It is a smooth sphere with two disks removed, hence a compact smooth annulus with two boundary circles E. Here is an explicit smooth solid thickening; no regular-neighborhood theorem is required.

Put a_w=epsilon/R and, on the unit sphere, set

    f_j(theta)=cos(a_w)-theta dot omega_j,    F(theta)=f_1(theta)f_2(theta).

The windows have disjoint closures. Thus F>=0 precisely on the screen directions, F<0 inside either window, and grad_(S2)F is nonzero at F=0. Define the C-infinity real function

    q(s)=0 for s<=0,      q(s)=s exp(-1/s) for s>0.

It is strictly increasing on positive s and tends to infinity. Let b>0 be its unique value with q(b)=1. For small dimensionless eta>0 define

    D_eta={x!=0:
       (|x|-R)^2+(R eta)^2 q(-F(x/|x|)/eta)^2 < (R eta)^2}.   (6.1)

This set lies in R(1-eta)<|x|<R(1+eta), so the missing coordinate at x=0 causes no issue. It contains every point of Sigma. Its boundary is smooth and one-sided: at a boundary point with r!=R the radial derivative of the defining function is 2(r-R)!=0; at r=R its equation is F=-b eta and its angular derivative is a nonzero multiple of grad F. This gradient stays nonzero on that small negative level, since grad F!=0 on the compact zero level. Hence the implicit function theorem applies everywhere on the compact boundary.

Only directions with F>-b eta occur in D_eta. Directions newly entering a window are therefore within O(eta) of its edge, by the nonzero angular gradient. Consequently

    Sigma subset D_eta subset {dist(x,Sigma)<C eta}.          (6.2)

The constant may depend on this fixed R and epsilon. For each direction the intersection with D_eta is either empty or one open radial interval centered at R. A point in the exterior of its closure can move radially either to the inner ball r<R(1-eta) or to the outer region r>R(1+eta), without crossing the obstacle. Each window center has F<0 fixed, so for sufficiently small eta its entire radial cone misses closure(D_eta). The inner ball connects to infinity through either such cone. This proves connectedness of the full exterior, not merely connectedness of the two named regions. All sufficiently small eta leave K and gamma_0 in this exterior. Thus (6.1) supplies actual bounded open C-infinity admissible geometries.

Fix an outer ball B_L containing all these neighborhoods. Work in H1(B_L), with fields extended by zero through the solid obstacles. Set

    V_eta={v in H1(B_L):v=0 almost everywhere in D_eta},
    V_0={v in H1(B_L):the trace of v on Sigma is zero}.

The spaces converge in the following two precise senses:

    (i) if v_eta in V_eta is weakly convergent in H1, its limit is in V_0;
    (ii) every v in V_0 has approximants v_eta in V_eta converging in H1.

For (i), trace on the fixed smooth sphere is continuous, and every v_eta has zero trace on Sigma because Sigma is contained in D_eta.

Here is a proof of (ii) including the screen edges. A finite union of smooth curves in R3 has zero H1 capacity. In a tube around each curve, a cutoff rising logarithmically from zero at transverse distance delta^2 to one at distance delta has gradient-square integral O(1/|log delta|) and is supported in a shrinking tube. First truncate v in modulus to a bounded H1 function (this converges in H1 and preserves its zero trace). Multiplying this bounded function by the edge cutoffs changes its H1 norm by a quantity tending to zero: the v times cutoff-gradient term is controlled by the capacity estimate, and the remaining derivative term by absolute continuity of the gradient integral. Thus it suffices to approximate functions vanishing near the edges.

Away from the edges, Sigma is a complete smooth surface in each local chart. Zero trace on it gives the one-dimensional Hardy estimate on each side in the normal coordinate t:

    integral |v|^2/t^2 <= C integral (|grad v|^2+|v|^2)

after localization. Remove a shrinking strip |t|<eta by a normal cutoff. Its derivative error is bounded by the integral of |v|^2/t^2 on that shrinking strip and hence tends to zero. The remaining H1 error also tends to zero. A finite chart cover and partition of unity therefore approximate v by H1 functions vanishing in an open neighborhood of the entire screen. Such a function belongs to V_eta for all sufficiently small eta. A diagonal choice proves (ii). Mollification away from the screen, if desired, preserves this construction. No unproved trace regularity of an edge domain is used.

## 7. Scattering convergence for the thickenings

Let T be the exact outgoing exterior Dirichlet-to-Neumann operator on the outer sphere S_L, with outward radial normal. Define on H1(B_L)

    a(u,v)= integral_(B_L)(grad u dot conjugate(grad v)-k^2 u conjugate(v))
                         -<T trace(u),trace(v)>,
    f(v)=<partial_r p-Tp,trace(v)>_(S_L).                     (7.1)

This is the same bounded form and forcing for every eta. It satisfies a uniform Garding inequality, for which an exact sphere calculation suffices. Write z=kL and

    |h_l^(1)(z)|^2=z^(-2)Q_l(z),
    Q_l(z)=sum_(j=0)^l A_lj z^(-2j),
    A_lj=(l+j)!/(l-j)! * (2j)!/[2^(2j)(j!)^2] >0.

For completeness, the exact finite expression (obtained from h_0=-i exp(iz)/z and the order recurrence) is

    h_l^(1)(z)=(-i)^(l+1) exp(iz)/z
          * sum_(m=0)^l i^m (l+m)!/[m!(l-m)!(2z)^m].

Its product with its complex conjugate shows that Q_l is a real even polynomial in 1/z with constant term one. If w=z h_l^(1)(z), its ODE is w''+[1-l(l+1)/z^2]w=0. Differentiating |w|^2 gives

    Q_l'''+4[1-l(l+1)/z^2]Q_l'+4l(l+1)Q_l/z^3=0.

Matching its coefficients yields

    A_(l,j+1)=[(2j+1)(l-j)(l+j+1)/(2(j+1))] A_lj,

which proves the displayed positive formula from A_l0=1. The Wronskian and logarithmic derivative then give, for the eigenvalue t_l=k h_l^(1)'(kL)/h_l^(1)(kL),

    Re t_l=-(1/L)(1+ sum_j j A_lj z^(-2j)/Q_l(z))
                       in [-(l+1)/L,-1/L],
    Im t_l=k/Q_l(z) in (0,k].

In particular T is bounded from H^(1/2) to H^(-1/2), and Re<Tphi,phi><=0. Thus directly

    Re a(v,v)+(k^2+1)||v||_L2^2 >= ||v||_H1^2.               (7.2)

There is no hidden obstacle-dependent resolvent constant in this inequality.

On V_eta, (7.1) is precisely the physical sound-soft scattering problem with incident p, after zero extension; on V_0 it is the finite-energy two-window screen problem already constructed in (2.1). The latter equivalence can also be checked from the matching traces and normal derivatives across each open window. Smooth test functions supported away from the screen are dense among the admissible energy tests after the cutoffs of section 6, so no extra condition at an edge is imposed. All homogeneous problems are unique by the outgoing flux identity, Rellich and continuation on the relevant connected complements.

The Garding inequality and compact embedding H1(B_L) into L2(B_L) give the Fredholm alternative on these closed subspaces, hence existence as well as uniqueness. Their solution norms are uniformly bounded for small eta. To prove this assertion rather than assume it, if they were unbounded, normalize solutions to norm one. A weak H1 and strong L2 subsequence has limit w in V_0 by (i). Approximate each test v in V_0 by v_eta in V_eta using (ii). Passing to the equation gives a(w,v)=0, so w=0 by uniqueness. The normalized equations tested with themselves and (7.2) then force their H1 norms to zero, a contradiction.

The same argument shows convergence of the actual solutions U_eta to U_screen. A weak H1 subsequential limit solves the unique V_0 problem, so it is U_screen, and compactness gives strong L2 convergence. To obtain strong H1 convergence, select v_eta in V_eta converging strongly to U_screen. The difference e_eta=U_eta-v_eta is in V_eta and satisfies

    a(e_eta,e_eta)=f(e_eta)-a(v_eta,e_eta).

The right side tends to zero by weak convergence of e_eta to zero and strong convergence of v_eta. Since e_eta tends to zero in L2, (7.2) gives e_eta->0 in H1. Therefore U_eta->U_screen in H1(B_L).

On every compact set away from Sigma the fields solve the same homogeneous Helmholtz equation for all small eta. The outer sphere may initially be chosen large enough to contain any such compact set and its neighborhood. Interior elliptic estimates and Sobolev embedding then upgrade the convergence to every C^m norm there. This proves the asserted exact physical thickening limit. It does not exchange eta with the previously chosen epsilon or R.

## 8. Final physical field and scope

Choose eta so small that the C1 difference between

    j_1(kR)epsilon^(-3) U_eta

and F_screen on K is below tau/3. The resulting field is within tau of F, and therefore has a regular complex zero x_* in the disk and phase winding +1 on gamma_0. For a nonzero smooth complex field along a loop, the integral of Im(conjugate(U)dU)/|U|^2 equals 2pi times that winding. Multiplication by the fixed nonzero comparison constant leaves this one-form unchanged. Thus the actual unnormalized physical U_eta has the claimed period +2pi and a local smooth vortex curve by the real implicit function theorem.

Take D=D_eta. It is bounded, open, has a C-infinity one-sided boundary and connected exterior. Its full physical total field obeys the Helmholtz equation everywhere in the exterior, zero Dirichlet data on every boundary component, the same fixed coefficient-one p, and an outgoing scattered part. The vortex disk lies inside the cavity but is connected to infinity through the two apertures; it is in the exterior as defined in the original problem.

The comparison limits establish existence for sequentially sufficiently small exact geometric parameters. They are not residual-based numerical certificates and do not provide an explicit numerical threshold. The construction yields one admissible obstacle with a phase vortex. It supplies no second equal-data obstacle and no entire additional closed zero surface. In particular it does not contradict single-far-field uniqueness, and it does not eliminate the narrower pair-level obstruction involving a bounded domain whose entire boundary is a zero set.


# Primary-source and dependency audit

This candidate is a quantified existence construction. It has no numerical-root premise. The two-window transmission estimate and the smooth-thickening argument are proved in PROOF.md rather than imported from a narrow-neck asymptotic theorem.

## Spherical functions and the exact interface spectrum

The [NIST DLMF definitions, Section 10.47](https://dlmf.nist.gov/10.47), equations 10.47.1 and 10.47.3–10.47.5, fix the spherical ODE and its regular and outgoing solutions. [Section 10.51](https://dlmf.nist.gov/10.51) supplies the derivative/order recurrences used to express b_l-(2l+1)/R through adjacent-order ratios. [Section 10.19(i)](https://dlmf.nist.gov/10.19) gives the fixed-argument, large-order Bessel/Hankel behavior; translating the half-integer order yields the ratios O(1/l). These pages were opened in this subtask. No large-k uniform approximation is inferred from them.

The Wronskian sign and the closed-sphere derivative can also be checked directly from j_l y_l'-j_l' y_l=1/z^2. This yields j_l' h_l-j_l h_l'=-i/z^2, hence the minus-i sign in equation (4.1). The ball Poisson kernel, its spherical addition formula, and the Kelvin transform produce the exact Laplace quadratic form in section 1. The surface measure is dS on S_R, explaining the 1/(4pi R^2) factor in the interior Helmholtz Poisson kernel.

The isolated l=1 pole is justified by the radial variational problem and the explicit j_0,j_1 formulas in the proof. No source asserting generic multiplicity or accidental spectral simplicity is used.

## Sobolev spaces, energy and regularity

[Hunter, Notes on Partial Differential Equations](https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf), Theorem 2.10 and Corollary 2.11, printed pp.24–25, provide harmonic analyticity and continuation. The lift H(x,t)=e^(kt)U(x) converts our constant-coefficient Helmholtz equation into a harmonic equation in four dimensions. The same author-hosted notes' Chapter 3 provides trace/compactness facts, and Theorems 4.30–4.31 provide the smooth-boundary and interior elliptic regularity used after the variational limits. No rough-domain regularity theorem is applied to the window edges.

The Garding inequality in (7.2) has an exact proof from the positive finite polynomial for |h_l^(1)|^2; its coefficient recurrence is derived from the radial ODE in the proof. The compact embedding H1(B_L) into L2(B_L), complex Lax--Milgram, and the compact-perturbation Fredholm alternative are the classical bounded-domain versions. Their domains and closed subspaces are stated explicitly.

The relevant edge density is not presumed from general screen terminology. For the flat disk it is proved by contraction and mollification. For the curved screen it is proved using a logarithmic cutoff around its finite edge circles, bounded H1 truncation, and a localized one-dimensional Hardy inequality. Thus the critical trace index 1/2 and the codimension-two edge both have explicit arguments. Formula (6.1) supplies a global C-infinity defining function for the solid obstacles and an explicit radial-path proof of exterior connectedness.

## Screen literature checked without substituting a different problem

[Chandler-Wilde and Hewett, arXiv:1407.6863](https://arxiv.org/pdf/1407.6863) was opened as a primary account of finite-energy Dirichlet screen formulations and Sobolev layer-potential spaces. Its setting and estimates are not used as a shortcut to the curved two-window transmission limit or to three-dimensional smooth-obstacle thickening; those are established directly here.

The [author-hosted Gadyl'shin publication list](https://gadylshin.narod.ru/publications.html) and the [Duyckaerts–Martinez resonator manuscript](https://cris.unibo.it/retrieve/e1dcb338-9216-7715-e053-1705fe0a6cc9/DuMa2016-165.pdf) identified rigorous resonator literature during route selection. Their resonance-width statements do not directly furnish the two independent complex driving coefficients required here. No theorem from those references is imported as an accepted missing bridge. The proof instead keeps R nonresonant during each window limit.

## Scattering and topological conventions

Every exact finite-parameter field has incident e^(ik x dot d) with coefficient one. The auxiliary normalization j_1(kR)epsilon^(-3) multiplies an already defined field only to compare it with the limiting profile; it is removed when identifying the physical field and has no effect on zeros or the phase one-form.

The outer DtN formulation imposes the ordinary outgoing solution for the difference from this plane. Homogeneous uniqueness follows from the imaginary boundary-flux identity and Rellich on the exterior sphere, followed by continuation through the connected complement. The [Stefanov–Uhlmann author manuscript, proof of Proposition 1, p.3](https://www.math.purdue.edu/~stefanov/publications/obst.pdf) is one direct primary instance of precisely that Rellich/continuation implication for the fixed-plane sound-soft problem. Its local-volume uniqueness theorem is not used.

On the transverse disk, nonzero boundary winding forces an interior zero because a zero-free field on a disk has a real phase lift. The rank-two Jacobian gives a local smooth zero curve by the real implicit function theorem. This is a local vortex; no assertion about a globally closed vortex curve or an additional two-dimensional zero boundary is made.

## Unresolved original step

Even a verified physical one-obstacle vortex does not furnish the second obstacle required for an exact equal-data counterexample. The bounded discrepancy domain in the pair-level theorem has zero field on its entire boundary. The perforated cavity here does not: its windows transmit the field. Confusing these two statements would falsely complete the original goal. The present result only defeats an unrestricted physical no-vortex assertion.


Use AGENTS.md to verify the above proof for the statement.