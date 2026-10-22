# A moving-state obstruction at the critical propagation width

This is a complete scoped theorem about actual outgoing Helmholtz fields in the annular real-root chart. It is not a solution of the original fixed-incidence A/B problem. The incident part stays exactly fixed along the constructed perturbation, but it is the auxiliary annular incidence. At nonzero perturbation the two real-root spheres are candidate boundaries; their imaginary residuals are not asserted to vanish. In particular the perturbed field is not asserted to be the sound-soft solution of either candidate ball.

All calculations needed below are supplied. The construction starts from the previously checked C13 chart but no numerical C7/C8 certificate or external research-paper theorem is a dependency. Only elementary spherical harmonic identities, the contraction theorem, and elementary facts about Hilbert spaces are used.

# definition def:spherical-data

## statement

Work at wavenumber one, let mu be the cosine relative to the fixed incident direction, and let psi_l=sqrt(2l+1) P_l(mu), orthonormal for normalized spherical area. The real Legendre polynomials satisfy P_l(1)=1, |P_l|<=1 on [-1,1], and (l+1)P_(l+1)=(2l+1)mu P_l-lP_(l-1). Set Y=P_3. For real s,sigma let H^s_sigma be the sequence Hilbert space with squared norm sum_(l>=0) (1+l)^(2s) exp(2sigma l)|f_l|^2. The complex space or its real subspace is specified when used. Throughout this proof, a scalar input gauge means a continuous real-linear functional ell on the real input Hilbert space, imposed as the homogeneous constraint ell(h)=0. Every finite-gauge claim has precisely this linear meaning; nonlinear constraints are excluded.

Let

    h_l(r)=(-i)^(l+1) exp(ir)/r * sum_(m=0)^l [(l+m)!/(m!(l-m)!)] [i/(2r)]^m.

These are outgoing spherical radial Helmholtz solutions. On positive real radii write h_l=j_l+i y_l. Both real radial solutions satisfy the real radial ODE. All outgoing extensions in the proof are initially finite sums, so no convergence of formal fields is assumed.

# lemma lem:hankel-uniform-transfer

## statement

For r>0, h_l(r) is nonzero. If 0<A<B, rho=A/B and eta=log(B/A), then the diagonal trace transfer P_(A,B) with entries p_l=h_l(B)/h_l(A) satisfies

    p_l=rho^(l+1)(1+o(1)).                                      (1)

The o(1) is uniform when (A,B) ranges over a compact set of positive separated radii. Thus for constants c,C>0 depending on those radii,

    c rho ||f||_(s,sigma) <= ||P_(A,B) f||_(s,sigma+eta)
                           <= C rho ||f||_(s,sigma).            (2)

In particular this complex diagonal map is an isomorphism of the indicated sequence spaces. This says nothing yet about the coupled real phase map.

## proof

Put d_l=(2l-1)!!, d_0=1. Reversing the finite sum gives

    h_l(r)=-i d_l r^(-l-1) z_l(r),
    z_l(r)=exp(ir) sum_(j=0)^l alpha_(l,j)(-ir)^j/j!,
    alpha_(l,j)=product_(q=0)^(j-1) [2(l-q)/(2l-q)].

The empty product is one. Each factor lies in [0,1], and for each fixed j the product tends to one as l tends to infinity. The exponential series dominates uniformly on any fixed complex disk. Splitting into a finite initial sum and its uniformly small tail proves z_l->1 uniformly on complex compact sets. Cauchy's integral formula also proves convergence of each fixed derivative.

The radial ODE shows that r^2 Im(conj(h_l)h_l') is constant on the positive real axis. The finite formula has outgoing asymptotic (-i)^(l+1)exp(ir)/r, so this constant is one. A zero of h_l would contradict the identity. The same calculation gives j_l y_l'-j_l' y_l=1/r^2.

Division now gives (1), uniformly on compact positive radial sets. The finite initial multipliers are nonzero and continuous. Consequently |p_l|/rho^(l+1) has a positive lower bound and a finite upper bound. Comparing the squared weighted terms proves (2). Dividing each output coefficient by p_l gives the bounded inverse and its membership in the input space.

# lemma lem:exact-seed

## statement

Define

    P=(-15+sqrt(160 pi^2-375))/4,
    a=-pi+sqrt(pi^2+P),       b=a+2pi,       rho=a/b,
    f_l(r)=j_l(r)y_l(a)-y_l(r)j_l(a).

Then 0<a<1, b>6, ab=P, and f_0,f_3 vanish at a,b. Their derivatives satisfy f_l'(a)=-a^(-2). With p_3=h_3(b)/h_3(a), one has p_3<0 and

    f_0'(b)=-(ab)^(-1),       f_3'(b)=-1/(b^2 p_3).

Fix any real v!=0. The field U_0=f_0+i v f_3 Y has auxiliary regular incident field

    q_0=-i h_0(a)j_0+v h_3(a)j_3 Y,

and an outgoing remainder. Its derivatives at the two spheres are

    g_a=c_a(1+i vY),        g_b=c_b(1-i kappa vY),
    c_a=-a^(-2), c_b=-(ab)^(-1), kappa=-rho/p_3>0.              (3)

## proof

The displayed P is the positive root of 2P^2+15P+75-20pi^2=0. The formula for a gives ab=P>0. Using 3<pi<22/7 gives P<25/4<2pi+1; hence a<1, and b>6. Directly f_0(r)=-sin(r-a)/(ar), so the degree-zero conclusions follow.

The finite h_3 formula yields

    j_3(r)=[A(r)sin r-B(r)cos r]/r,
    y_3(r)=[-A(r)cos r-B(r)sin r]/r,
    A(r)=(15-6r^2)/r^3,       B(r)=(15-r^2)/r^2.

As b-a=2pi, endpoint trigonometric factors agree. Direct expansion gives

    A(a)B(b)-A(b)B(a)
      =3(b-a)/(a^3b^3) [75-5(a^2+b^2)+25ab+2a^2b^2]=0.

Here a^2+b^2=4pi^2+2P, and the quadratic for P cancels the bracket. This proves f_3(b)=0. The real vectors (B(a),A(a)) and (B(b),A(b)) are proportional, and B(a)>0>B(b). Since h_3(r)=-exp(ir)(B(r)+iA(r))/r, their ratio p_3 is real and negative.

The Wronskian gives f_l'(a)=-a^(-2). At a resonant degree p_l=h_l(b)/h_l(a) is real and nonzero. Substituting j_l(b)=p_l j_l(a) and y_l(b)=p_l y_l(a) into the Wronskian at b gives f_l'(b)=-1/(b^2 p_l). At degree zero p_0=rho. Finally

    f_l=-i h_l(a)j_l+i j_l(a)h_l

proves the incident/outgoing split and (3). The j_l terms are regular at the origin by their explicit power series. No plane-wave identification is made.

# lemma lem:actual-radial-outgoing-perturbation

## statement

For delta in a sufficiently small real interval about zero define

    A_delta=a+delta,       B_delta=b+delta,
    e_delta=[cos a-sin a cot(a+delta)]/a,
    U_delta=U_0+e_delta h_0.

The incident part of every U_delta is exactly q_0. Each field is a genuine Helmholtz solution for r>0 with that regular incident part and an outgoing remainder. Write U_delta=mathcal A_delta+i mathcal B_delta on real variables. Then

    mathcal A_delta(r)=-C_delta sin(r-A_delta)/r,
    C_delta=sin a/[a sin(a+delta)]>0,
    mathcal B_delta(r,mu)=v f_3(r)Y(mu)+e_delta y_0(r).           (4)

In fixed sufficiently small disjoint collars about a,b the two real-root surfaces are exactly the spheres r=A_delta,B_delta. They are positive, strictly nested and bound admissible analytic balls. Their propagation loss

    eta_delta=log(B_delta/A_delta)

is strictly decreasing, since eta_delta'=1/B_delta-1/A_delta<0.

## proof

The added term is an actual outgoing monopole. Since j_0(r)=sin r/r, inserting e_delta into f_0+e_delta j_0 yields (4) by the sine subtraction formula. Shrink the interval so sin(a+delta)>0 and A_delta>0. The roots in the chosen collars are simple; their real derivatives are

    c_(a,delta)=-C_delta/A_delta,    c_(b,delta)=-C_delta/B_delta. (5)

The separation remains exactly 2pi. The topology and smoothness statements are immediate for the two balls. Differentiating the logarithm gives the last assertion. Only the real components vanish on these spheres; (4) retains their actual, generally nonzero, imaginary residuals.

# lemma lem:actual-moving-phase-derivative

## statement

Near each U_delta on fixed finite complex angular and radial neighborhoods, locate the two roots of the real component and evaluate the imaginary component there. For real polynomial input h define

    Q_(j,delta)(mu)=u_(j,delta)+w_(j,delta)Y(mu),
    u_(j,delta)=e_delta y_0'(r_j)/c_(j,delta),
    w_(j,delta)=v f_3'(r_j)/c_(j,delta),
    g_(j,delta)=c_(j,delta)(1+i Q_(j,delta)),

where r_a=A_delta and r_b=B_delta. Let

    V_(delta,h)=E_(A_delta)(-g_(a,delta)h),
    E_A f(r,mu)=sum_l f_l h_l(r)psi_l(mu)/h_l(A).

These are actual finite outgoing variations with zero incident derivative. The first inner phase derivative is zero. The outer phase derivative is exactly the real linear operator

    L_delta h=-Im[P_delta(g_(a,delta)h)]
                    +Q_(b,delta) Re[P_delta(g_(a,delta)h)],     (6)

where P_delta=P_(A_delta,B_delta). This assertion holds at the actual nonzero-residual fields U_delta, not just at U_0.

## proof

For completeness the root map used here is an actual map on fields. On each complex radial disk centered at its simple real root, shrink the disk so the unperturbed real derivative differs from its value c_(j,delta) by at most |c_(j,delta)|/4. For a sufficiently small holomorphic field perturbation on a disk twice as large, Cauchy's estimate bounds its radial derivative by another |c_(j,delta)|/4. The map r->r-mathcal A(r,mu)/c_(j,delta) is therefore a uniform contraction on a smaller root disk, for mu in any fixed bounded conjugation-invariant complex neighborhood of [-1,1]. Its holomorphic iterates converge uniformly. This constructs the real-analytic root and justifies implicit differentiation, with no loss of that angular neighborhood. For each fixed polynomial variation, a sufficiently small real multiple belongs to this field neighborhood.

For an arbitrary variation V, differentiating the real root gives dot R_j=-Re V_j/c_(j,delta). Differentiating the imaginary value at that root gives

    dot F_j=Im V_j-Q_(j,delta) Re V_j.                         (7)

The trace V_a=-g_a h makes dot R_a=h and dot F_a=0. Its outer trace is -P_delta(g_a h), which gives (6). The construction uses only actual finite outgoing fields and the actual derivative ratios at U_delta.

# lemma lem:nonzero-high-band-at-moving-state

## statement

After shrinking the delta interval, the matrix of L_delta in the real basis psi_l has bandwidth at most six. If rho_delta=A_delta/B_delta, there is a continuous nonzero function

    K_delta=(5/16)c_(a,delta)
               [w_(b,delta)-w_(a,delta)rho_delta^3]             (8)

such that

    (L_delta)_(n+3,n)/rho_delta^(n+1) -> K_delta.               (9)

Every contributing coefficient has magnitude at most C_delta rho_delta^n. On a smaller compact delta interval both this upper bound and a positive eventual lower bound in (9) can be made uniform.

## proof

Write P_delta=D_R+iD_I, where the diagonals are the real and imaginary parts of p_l. Equation (1) gives R_l/rho_delta^(l+1)->1 and I_l/rho_delta^(l+1)->0, uniformly in delta. From (6),

    L_delta/c_(a,delta)
        =-D_I-D_R Q_a+Q_b D_R-Q_b D_I Q_a.                    (10)

Multiplication by Q_j has bandwidth three, so (10) has bandwidth at most six. The elementary Legendre recurrence gives adjacent multiplication-by-mu coefficients

    (l+1)/sqrt((2l+1)(2l+3)) -> 1/2.

Since Y=(5mu^3-3mu)/2, its (n+3,n) entry tends to 5/16. The constant terms of Q_a,Q_b do not contribute at offset three to -D_R Q_a+Q_b D_R. Their contribution there is exactly

    (Y)_(n+3,n)[w_b R_n-w_a R_(n+3)].

All terms involving D_I, including those with two multiplications, are o(rho_delta^(n+1)) at each fixed offset. This proves (8)--(9). The finite bandwidth, bounded multiplication entries and (1) prove the upper bound.

At delta=0, (3) gives w_a=v and w_b=-kappa v. Therefore

    K_0=-(5/16)c_a v(kappa+rho^3)!=0.

Continuity and the uniform asymptotic provide an interval where |K_delta| stays bounded away from zero, and the uniform lower bound follows. No uncomputed finite matrix or numerical approximation occurs in this argument.

# lemma lem:sharp-moving-width-dichotomy

## statement

Fix delta in that interval and real s,t,sigma,tau. Put lambda=tau-sigma.

1. If lambda<eta_delta, L_delta extends compactly from H^s_sigma to H^t_tau. It admits no bounded left inverse even after any fixed finite family of continuous real-linear scalar input gauges. Adding finitely many target-space control columns cannot produce a bounded right inverse onto the infinite-dimensional target.
2. If lambda>eta_delta, L_delta has no bounded extension between those spaces, already on real polynomials. This failure persists on the common kernel of any fixed finite family of continuous real-linear scalar input gauges.
3. At the critical gain lambda=eta_delta, L_delta is bounded when s=t. No assertion of an inverse at that state is made here.

The conclusions with strict inequality survive any fixed finite change in Sobolev order and bounded invertible linear changes of the specified domain and target norms.

## proof

Set e_n=(1+n)^(-s)exp(-sigma n)psi_n. It has unit input norm. The finite band upper bound gives

    ||L_delta e_n||_(t,tau)
       <= C(1+n)^(t-s)exp[(lambda-eta_delta)n].                (11)

After conjugation by the two sequence norm weights, every band is a weighted shift. If lambda<eta_delta its coefficients tend to zero; truncation to finitely many input columns converges in operator norm. This proves compactness. In a block of m+1 sufficiently high input degrees, m scalar gauges have a nonzero common-kernel vector. Normalize it. Bound (11) makes its output tend to zero. Thus a bounded left inverse on that gauged space is impossible. Compactness persists on adjoining a finite-dimensional control domain, if its columns belong to the target. A bounded right inverse R would make the identity equal to a compact operator composed with R, hence compact, which is impossible in an infinite-dimensional Hilbert space.

If lambda>eta_delta, the single coefficient in (9) gives

    ||L_delta e_n||_(t,tau)
       >= c(1+n)^(t-s)exp[(lambda-eta_delta)n] -> infinity.    (12)

To retain gauges choose input degrees N,N+20,...,N+20m. Their output supports, each contained in [n-6,n+6], are disjoint. A unit input vector in the common gauge kernel exists. Orthogonality of these disjoint output supports and the uniform lower bound (12) show that its output also diverges. This refutes any bounded extension of the polynomial restriction to that gauged subspace.

At lambda=eta_delta and s=t, all conjugated band entries are bounded, proving assertion 3. Polynomial factors cannot cancel a strictly growing or decaying exponential. Norm equivalence under the stated bounded invertible coordinate changes proves their invariance. At an unbounded state no bounded inverse-coordinate equivalence can repair the forward boundedness failure.

# lemma lem:frozen-critical-width-and-finite-corrector-defect

## statement

Let eta_0=log(b/a). At any fixed norm gain tau-sigma=eta_0, every sufficiently small delta>0 gives an unbounded polynomial restriction of the actual L_delta; every sufficiently small delta<0 gives a compact L_delta with the inverse obstructions above. There is no fixed gain lambda for which both a bounded forward extension and a bounded left-inverse estimate, after fixed finite gauges, hold at every state of any two-sided interval about zero.

There is also a precise diagonal test for freezing the seed transfer inverse. Let Pi_N project to degrees 0,...,N, and define R_N=P_0^(-1)Pi_N. On the degree-N output vector, normalized in any chosen output sequence norm, the relative defect of this finite corrector at the moved transfer is exactly

    |1-p_(N,delta)/p_(N,0)|.                                 (13)

For every fixed sufficiently small delta>0 this tends to infinity as N tends to infinity. For delta<0 it tends to one. Moreover, on a fixed small compact delta interval,

    sup_(0<=l<=N) |p_(l,delta)/p_(l,0)-1|
          <= C |delta|(N+1) exp[C |delta|(N+1)].               (14)

Thus choosing a sufficiently small |delta|(N+1) does control this particular diagonal defect. Formulae (13)--(14) concern actual outgoing trace transfer on polynomial data. They do not claim that those data equal the C10 nonlinear residual, or provide a nonlinear correction theorem.

## proof

The strict monotonicity of eta_delta and the previous lemma prove the assertions at gain eta_0. For the more general assertion choose two states delta_-<0<delta_+. Their propagation losses satisfy eta_(delta_-)>eta_(delta_+). If lambda>eta_(delta_+), forward boundedness fails at delta_+. If lambda<=eta_(delta_+), it is strictly smaller than eta_(delta_-), so at delta_- compactness contradicts the left-inverse estimate. This covers every fixed lambda.

Diagonal multiplication gives (13) exactly. From (1),

    p_(N,delta)/p_(N,0)
      =[rho_delta/rho_0]^(N+1)(1+o(1)).                       (15)

The ratio of rhos is greater than one for delta>0 and less than one for delta<0. Taking absolute values proves the two limits of the defect.

For (14), nonvanishing of h_l on the compact positive radial intervals permits logarithmic differentiation along the real delta path. From the proof of (1),

    h_l'(r)/h_l(r)=-(l+1)/r+z_l'(r)/z_l(r).

The second term is bounded uniformly for large l on these intervals, since z_l->1 and z_l'->0. The finitely many smaller l are bounded separately by continuity and nonvanishing. Therefore

    |d/delta log p_(l,delta)| <= C(l+1).

Here the logarithm can be defined continuously along the interval by integrating p'/p from zero; no global complex branch is required. Exponentiating its integral and using |exp z-1|<=|z|exp|z| proves (14).

# lemma lem:scope-and-fixed-target-map

## statement

The construction has exact fixed-target realization y=kx, with mu=hat x dot d: the incident field is q_0(kx), the outgoing term has the Sommerfeld condition at the original prescribed k>0, the candidate radii are A_delta/k,B_delta/k and eta_delta is unchanged. All candidate balls are admissible. The derivative obstruction is a test of the annular auxiliary-incidence field chart. It proves neither nonlinear nonexistence in moving analytic spaces nor either original terminal alternative.

## proof

The chain rule changes Delta_y+1 to k^(-2)(Delta_x+k^2). The finite outgoing factors become h_l(k|x|) and have exactly the outgoing wavenumber k. Radii divide by k and normal derivatives multiply by k; fixed nonzero factors do not change the exponential thresholds or compactness conclusions. Dilation preserves smoothness, boundedness and connected exterior. The regular incident sum remains q_0(kx), never the coefficient-one plane wave. A common fixed unit phase, if desired for matching the saved seed convention, changes the physical fields and their incident parts together; it does not remove any incident mode. No claim of pure-incidence equality or of zero imaginary boundary residual was used.

# theorem thm:actual-moving-critical-width-obstruction

## statement

For the explicit degree-zero/degree-three annular Helmholtz seed above, with any fixed nonzero real amplitude v, there is an exact real-analytic one-parameter family of actual fields U_delta=U_0+e_delta h_0 with unchanged auxiliary incident field and outgoing remainders. Its two nearby real-root surfaces are the strictly nested admissible spheres of radii a+delta and b+delta. The actual phase derivative on the finite outgoing variations whose inner phase derivative vanishes is (6), with the nonzero high-band limit (8)--(9).

In the exponential Legendre spaces defined above its sharp strict threshold for boundedness versus compactness is the moving loss eta_delta=log((b+delta)/(a+delta)). Below that threshold the derivative is compact and has no bounded left inverse after finite input gauges, and finite control columns cannot supply a bounded right inverse onto the infinite-dimensional target. Above it the polynomial restriction is unbounded, including after finite gauges. At the threshold it is bounded for equal Sobolev orders, with no inverse assertion. In particular freezing the seed critical gain eta_0 fails in opposite ways on the two sides of the seed, and no fixed gain gives boundedness plus a bounded left-inverse estimate throughout any two-sided interval. Fixed finite Sobolev losses and bounded invertible coordinate changes do not repair these failures.

The frozen diagonal finite corrector P_0^(-1)Pi_N has the exact moved-transfer defect (13), its stated one-sided large-N limits, and the quantitative small-displacement estimate (14). These statements transfer exactly to the original k,d as specified in the scope lemma. They are a tested obstruction to a fixed critical-width continuation implementation. They do not assert that the perturbed fields solve both sound-soft conditions, do not rule out geometry-dependent nonlinear inversion, and do not resolve the original pure-plane alternative A or B.

## proof

The seed and perturbation lemmas establish the actual fields, exact incident decomposition, real roots and their admissibility. Implicit differentiation in the constructed root chart gives the actual moving derivative. Its explicit finite-band expansion gives the nonzero high-degree coefficient and the sharp strict norm dichotomy, including the gauge and control statements. Strict monotonicity of eta_delta proves the failure of every fixed gain on a two-sided neighborhood. The diagonal identities and logarithmic-derivative estimate prove both defect claims. Finally the fixed-target map proves every scaling and scope assertion.
