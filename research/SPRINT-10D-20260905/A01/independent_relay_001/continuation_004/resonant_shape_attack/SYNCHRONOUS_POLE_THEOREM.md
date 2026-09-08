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
