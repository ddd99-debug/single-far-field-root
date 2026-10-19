# R010 A — actual X2 jets and fixed-source phase tensor

Author-stage working derivation; RH_MODE=RETHLAS_ONLY. Same problem_id `cb2d/CB2D-R001-20261016`; activation `CB2D-R010-20261019T074408Z-a723e674`. Requested model gpt-6-astra/ultra; actual backend weights UNKNOWN. No independent review or whole-problem verification. Allowed history: fresh-author packet, all 13 fixed R001 references, and current failure sheet only.

## 0. Frozen scope and evidence boundary

The complete original problem `data/cb2d/CB2D-R001-20261016.md` was read. All original hypotheses, preselected k,d, unit p, full walls, actual q, two phases, regular source remainders, and resonant kernels are retained. Equality U1=U2 is used only in E. Hidden common fluid retains two different fields. No physical illumination, free density, matching search, material perturbation, analytic-wall assumption, or nested agent is introduced. Only this results directory is written.

The 13 EXACT_INPUTS files match byte counts and SHA256. Actual reading is separately recorded. R001 S1 is used through the self-contained B boundary proof; historical C033/T030 originals are not imported as unseen proof dependencies. C's supplied full geometry proof is used directly. Both original FIRST_REPORT files and ROOT_ERRATA were read in full. The S8 source proof is recomputed below rather than promoted on the strength of its second-review reports, which are absent from this packet.

## 1. Exact physical edge labels

Put Omega=R2\\cl(E), Q_j=G_j\\cl(E). Let A_j=Gamma_j intersect partial Omega denote exposed open arcs and B_j=Gamma_j minus cl(A_j), with the finitely many exposed vertices understood separately. Hidden intersections do not subdivide the boundary definition. Each component V of Q_j is a complete Lipschitz Jordan cell.

Use each curve's outward normal n and positive tangent tau=J n, J(x,y)=(-y,x). For original walls n=nu_j points from material to fluid. On an edge of partial V:

| edge | n_V | g_V=partial_nV U_j | tau_V |
|---|---|---|---|
| own nonexposed wall B_j | -nu_j | -q_j | -tau_j |
| other exposed wall A_l, l!=j | +nu_l | +q_l | +tau_l |

The second row uses equality of actual derivatives from E and smoothness of U_j at this interior-fluid arc. An other-wall hidden arc in Q_j is an interior curve, with no zero condition. Every point of B_j bounds exactly one Q_j cell locally, including points where it meets a hidden other wall.

## 2. All-order common jet and two ray signs

At x in X choose Cartesian angle coordinates with exposed ray of Gamma1 at theta=0, exposed ray of Gamma2 at theta=alpha, E between them, G1 on the upper side of ray 0 and G2 below ray alpha. Signed local arclength t on each original wall increases along its exposed ray. Thus nu1=e_theta(0), nu2=-e_theta(alpha). These t orientations need not equal the global positive orientations of section 1.

For every multiindex beta, equality on E followed by actual one-sided smooth boundary limits gives

    D^beta U1(x)=D^beta U2(x).

This identifies a formal Taylor series only; no physical continuation through either wall follows. The formal series solves the Helmholtz recurrence and vanishes on the full formal jets of both smooth original wall germs. Equality of all boundary derivatives of the zero trace on a half arc suffices for this formal assertion.

Rotate phase so its lowest term is A Im(z^m), A>0. Its independent imaginary phase first appears as B Im(z^n), B real nonzero, n>m. Both are actual projections of the same U. Write alpha=a*pi/b in lowest terms, 0<a<b. Then b divides m and n; put ell=m*a/b and h=n*a/b. For the aligned field the exact leading normal jets are

    q1(t)= A*m*t^(m-1) + real higher terms + i B*n*t^(n-1)+O(t^n),
    q2(t)= (-1)^(ell+1)*A*m*t^(m-1)
           + real higher terms + i*(-1)^(h+1)*B*n*t^(n-1)+O(t^n).

"Real higher terms" here means coefficients before degree n-1; the real part is allowed arbitrary later coefficients. It is not a deletion of any full source or regular term. Normals varying with curvature affect later coefficients, not these displayed first coefficients. In particular both complex normal traces have order m-1 and the same projective limit. Their second aligned phase orders agree as n-1.

Set L=n-m and beta0=B*n/(A*m). Undoing the fixed phase rotation gives Theta0 in S1. Smooth division along each original wall gives

    Theta1(t)=Theta0*(1+2i*beta0*t^L+O(t^(L+1))),
    Theta2(t)=Theta0*(1+2i*(-1)^(h-ell)*beta0*t^L+O(t^(L+1))).

Thus b divides L and L>=2. Write sigma=(-1)^(h-ell). The full signed-arclength matching table, giving the coefficients multiplying 2i*beta0*Theta0*s^L, is

| oriented boundary | incoming coefficient, s<0 | outgoing coefficient, s>0 | L-th derivatives agree iff |
|---|---:|---:|---|
| Q1 cell at this vertex | 1 | sigma | sigma=1 |
| Q2 cell at this vertex | (-1)^L | (-1)^L*sigma | sigma=1 |
| exposed envelope | (-1)^L | sigma | sigma=(-1)^L |

For Q1 the incoming own-wall parameter is t=s<0 and the outgoing other-wall parameter is t=s>0. For Q2 the incoming Gamma1 parameter and outgoing Gamma2 parameter are both t=-s. For the envelope they are t=-s on Gamma1 and t=s on Gamma2. The real signs of g in section 1 do not change Theta. Each glued phase is C^(L-1), hence at least C1, in the signed boundary arclength; when the displayed condition fails it is not C^L. No general C-infinity vertex continuation follows.

## 3. Full formal recurrence and first curvature compatibility

Write the common jet as sum P_N, homogeneous degree N. With P_N=0 for N<0,

    Delta P_N=-k^2 P_(N-2),
    [t^N] sum P_r(gamma_i(t))=0, i=1,2,
    q_i(t)=nu_i(t) dot sum grad P_r(gamma_i(t)).

These formulas determine all available vertex matching conditions, retaining every curvature jet and k-dependent term. At a new degree N the free harmonic part is C_N Re(z^N)+D_N Im(z^N). The two trace equations have matrix with rows (1,0) and (cos(N alpha),sin(N alpha)). Nonresonant degrees sin(N alpha)!=0 determine both coefficients. At resonant degrees there is a compatibility equation and one free harmonic coefficient. Merely knowing the lowest two orders does not discharge the later compatibility equations or establish convergence of the formal series.

Let the signed curvatures for tangents e0,e_alpha be kappa1,kappa2, measured to their left. Since m>=2, P_(m+1) is harmonic. Direct expansion of both zero traces yields

    P_(m+1)=A*m/2 * [-kappa1 Re(z^(m+1))
                  +(kappa1*cos(alpha)-kappa2)/sin(alpha) Im(z^(m+1))].

All these coefficients have the leading phase. For a right angle use graph parameters

    Gamma1: (t, a2*t^2+a3*t^3+...),
    Gamma2: (c2*t^2+c3*t^3+..., t).

Here m is even, kappa1=2a2, kappa2=-2c2. The m+2 Helmholtz particular term is -k^2 |z|^2 P_m/[4(m+1)], whose trace on a tangent vanishes. If D is the Re(z^(m+2)) coefficient, the two curved trace equations give respectively

    D=-A*m*[a3+(m+1)*a2*c2],
    D=-A*m*[c3+(m+1)*a2*c2].

Hence a3=c3, equivalently kappa1'(0)+kappa2'(0)=0 in the stipulated tangent orientations. This is a local geometric jet condition for either phase, not a new full X2 exclusion. It is independent of m and does not become contradictory when imposed for both m and n.

## 4. Global phase closure: the remaining quantity is an identity

Theta_j=q_j/conj(q_j) extends smoothly over each original normal zero by real-order division. The finite-order theorem for every actual real projection also implies a finite nonzero phase variation order at every point: choose the local leading coefficient and subtract its real phase as in section 2. Consequently the derivative of a local argument of Theta_j has only finitely many zeros on each compact original wall. This gives finitely many monotonic pieces, not a common sign or nonzero degree.

By section 2 Theta_* on the envelope and Theta_V on each cell are continuous and piecewise smooth, with C1 vertex gluing. Define their degrees by (2*pi*i)^(-1) integral Theta^(-1)dTheta in positive boundary orientation. Exact edge accounting gives

    sum_(V component of Q_j) deg(Theta_V)=deg(Theta_*)-deg(Theta_j),
    sum_(j,V) deg(Theta_V)=2 deg(Theta_*)-deg(Theta_1)-deg(Theta_2).

No fractional corner term is omitted: the glued phase values coincide. These are chain identities; their remaining difference is exactly zero by cancellation, not a contradiction. The independent integer degrees are not forced to vanish. Interior common zeros and phase vortices are retained. No assertion that all interior zeros are isolated, or that the nonzero set is simply connected, is used.

First unsupported implication of this attack: infer any impossible sign or nonzero degree solely from the local nonconstant phases and these chain identities. The calculation supplies neither.

## 5. Second attack: the actual plane-wave annihilator

For every real constant vector e define D_e=e dot grad-ik(e dot d). This uses the preselected original p exactly: D_e p=0. The field v_e=D_e U=D_e s is outgoing on the original exterior and has far field

    F_e(theta)=ik e dot (theta-d) F(theta).

On any smooth zero-wall edge, write a=e dot n, b=e dot tau, c=e dot d, g=partial_n U, and kappa=div n. Actual one-sided derivatives, the zero trace, and the Helmholtz equation give

    v_e=a*g,
    partial_n v_e=b*partial_tau g-kappa*a*g-ik*c*g.

In particular the curvature term is real in conj(v_e)partial_n v_e. With J_g=Im(conj(g)partial_tau g),

    Im(conj(v_e)partial_n v_e)=a*b*J_g-k*c*a*|g|^2.       (5.1)

This attack does not change physical incidence; e is a mathematical differentiation direction. No ph test is declared homogeneous.

## 6. Exact actual-source phase tensor, including constants

Put gamma=1/(8*pi). The stipulated outgoing normalization gives

    lim Im integral_C_R conj(v_e) partial_r v_e = gamma*||F_e||_2^2.

Green's identity on the actual exterior (whose inner outward normal is -nu) and (5.1) therefore give

    integral_Gamma (e.nu)(e.tau) J_q
      -k(e.d) integral_Gamma (e.nu)|q|^2
      =gamma*k^2 integral_S1 [e.(theta-d)]^2 |F|^2.       (6.1)

The original full-source force formula is retained, with no omitted regular source part:

    integral_Gamma nu |q|^2
       =-2*gamma*k integral_S1 (d-theta)|F|^2.            (6.2)

For sign checking, use the full original source identity for an outgoing field v with wall value f:

    integral_Gamma f conj(q)=F_v(d)-i/(4*pi) integral F_v conj(F).

Taking v=s and f=-p yields Im F(d)=gamma||F||^2. Taking v=partial_e s, f=(e.nu)q-ik(e.d)p, and F_v=ik(e.theta)F yields (6.2) because integral p conj(q)=-conj(F(d)). These are the complete fixed-source Green formulas from the fully read R001 S8 proof, rechecked with the current normalization. No S8 second-review acceptance is invoked.

Substitution into (6.1) gives the exact tensor formula

    T_D := integral_Gamma sym(nu tensor tau) J_q
         =gamma*k^2 integral_S1 (theta tensor theta-d tensor d)|F|^2,  (6.3)

where sym(a tensor b)=(a tensor b+b tensor a)/2. It is independent of the orientation chosen for tau: both tau and the derivative in J_q change sign together. Also

    J_q=|q|^2/(2i) * Theta^(-1) partial_tau Theta,

with the product extending over every q zero. For e perpendicular to d, |e|=1,

    d.T_D.d=-gamma*k^2 integral (1-(d.theta)^2)|F|^2 <0,
    e.T_D.e=+gamma*k^2 integral (e.theta)^2|F|^2 >0,
    trace T_D=0.

Strictness uses F not identically zero, since otherwise Rellich and the full original wall force p=0, and continuity of F, so it cannot be supported on the two axial directions. Thus the actual normal-phase shear has a specified strictly negative directional integral. This is a concrete boundary-phase expression of a fixed-source restriction. Its scalar strictness is equivalent to the already recorded R001 inequality E_D/k<Fwd; it must not be sold as a new independent positivity theorem.

## 7. Execute the complete graph comparison: the tensor cancels too

On each complete cell V, use the actual U_j, including its values on all hidden common fluid contained in V. The stress tensor

    S=Re(grad U tensor grad conj(U))
      -(|grad U|^2-k^2|U|^2) I/2

has div S=0 and boundary flux S n=|g|^2 n/2. Consequently

    integral_partialV n|g|^2=0.                         (7.1)

The field v_e=D_e U_j satisfies the homogeneous equation in V, whether or not it has zero boundary values. Its imaginary Green identity and (5.1) give

    integral_partialV (e.n)(e.tau) J_g
      -k(e.d) integral_partialV (e.n)|g|^2=0.

Together with (7.1), for all e,

    T_V:=integral_partialV sym(n tensor tau) J_g=0.       (7.2)

There is no unaccounted corner term. Remove small disks at the finitely many exposed vertices. There U_j=O(r^m), grad U_j=O(r^(m-1)), Hess U_j=O(r^(m-2)), m>=2, by the common actual jets. The v_e flux on a small circle is O(r^(2m-2)) and tends to zero; the stress flux tends to zero as well. Smooth-edge integrals are integrable. No regularity or finiteness of hidden intersection sets is needed.

On an own edge, n=-nu, tau=-tau_j, g=-q_j, and

    Im(conj(g) partial_tau g)=-J_qj.

Although the tensor sym(n tensor tau) is unchanged, its density therefore has a minus sign. On an other-wall exposed edge it has a plus sign. Summing all cells, without deleting any hidden cell, yields

    sum_(V in Q_j) T_V = T_* - T_Dj = 0.                (7.3)

Here T_* is the integral over the full exposed envelope, carrying the appropriate actual q on each edge. It can equivalently be computed by the outgoing formula on E, with the same small-circle justification. Since its far field is the same F, (6.3) makes T_*=T_D1=T_D2, each with the same strict negative d-component. Thus the strict physical quantity survives equally on the envelope and both originals; it is not a nonzero defect on a cell. The attempted contradiction is fully computed and fails at the precise subtraction T_*-T_Dj=0.

This second attack uses a different input from phase topology: the exact annihilation of the original p and the full outgoing radiation norm. Its failure is not an unperformed plan. No M/reflection closure, source-variable contraction, ph-forcing deletion, or resolvent replacement is involved.

## 8. Nonphysical challenge of the proposed stronger local conclusions

The following is solely an abstract Helmholtz/eigenfunction pressure test already available in R001, extended here by exact phase and tensor computations. It is not a same-data pair or physical matching construction.

Set a=k/sqrt(5), X=ax, Y=ay, V=(0,pi/a)^2 and

    U=sin X sin(2Y)+i sin(2X) sin Y.

Both phases solve the same Helmholtz equation and vanish on the full boundary. Near the origin, after multiplication by exp(-i*pi/4),

    Re U= sqrt(2)*a^2 Im(z^2)+ terms of degree >=4,
    Im U= -a^4/(4*sqrt(2)) Im(z^4)+ terms of degree >=6.

Thus m=2, n=4, alpha=pi/2, L=2 and h-ell=1. The projective phase glues C1 but not C2 at this corner. This directly refutes the proposed general inference "all common field jets imply a smooth arclength projective phase at a switched corner" at the weakened local level. It does not refute the original physical problem.

For positive boundary orientation tau=Jn, each edge has

    J_g=-4 a^3 sin^3(t),

where t is X or Y in (0,pi); its sign is negative on all four edges. Each edge contributes a projective-phase change -pi, so deg Theta_partialV=-2. On a horizontal edge sym(n tensor tau) has off-diagonal entries -1/2, and on a vertical edge +1/2. Since integral_0^pi sin^3(t) dt=4/3, the two horizontal contributions total +(16/3)a^2 in each off-diagonal entry, and the two vertical ones total -(16/3)a^2. Diagonal entries vanish. Therefore T_V=0 exactly, despite the nonzero degree and nonconstant phase on every edge.

The interior vortex is retained. This rules out "zero phase tensor implies zero phase degree" as a general cell lemma and shows explicitly why tensor cancellation cannot be read as removal of vortices. The original source condition is absent in this pressure test; it cannot settle the remaining actual-source exclusion.

## 9. Second resonant order: a two-phase right-angle obstruction

This section was obtained after the two global cancellations above. It uses additional actual higher jets, not a reopening of the reflection route. The exact algebra log first identified the pattern at m=2,4,6. The following calculation proves it for every even m; those finite checks are not substituted for the proof.

### 9.1 Statement and hypotheses

Suppose two nonparallel smooth zero-wall germs meet orthogonally at a point and share the full formal jets of a complex Helmholtz field. Suppose every nonzero real phase projection has finite order, and the two phases are locally independent in the actual sense already supplied by the original source. Orient Cartesian coordinates as in section 2, with alpha=pi/2, and write the full original curves as

    Gamma1: (t, a*t^2+b*t^3+e*t^4+f*t^5+O(t^6)),
    Gamma2: (c*t^2+d3*t^3+g*t^4+h*t^5+O(t^6),t).

The t here is the indicated Cartesian graph parameter, not arclength. Then necessarily

    d3=b=2*a*c,                                           (9.1)
    f+h=2*(e*c+a*g)+4*a*c*(a^2+c^2).                     (9.2)

These conditions apply in particular at every exposed right-angle vertex of an original X2 same-data pair. They do not impose orthogonality on other vertices. In the signed left-curvature convention of section 3, the cubic condition is

    kappa1'=-3*kappa1*kappa2,
    kappa2'=+3*kappa1*kappa2,

at the vertex. No convergence of a Taylor series or physical continuation through a wall is needed.

### 9.2 Normalized Helmholtz modes and general single-phase relation

For a harmonic homogeneous polynomial H_l=Re(z^l) or Im(z^l), its normalized formal Helmholtz mode is

    H_l*[1-K*r^2/(4(l+1))+K^2*r^4/(32(l+1)(l+2))-...],
    K=k^2>0.

The coefficient of the j-th term is (-K)^j/[4^j*j!*(l+1)...(l+j)]. This follows directly by applying Delta to r^(2j)H_l, which gives 4j(l+j)r^(2j-2)H_l. Thus these modes parametrize the required finite Taylor jets without an analytic-wall assumption.

Take one real phase, normalize its leading harmonic coefficient to Im(z^m), m even. Denote the coefficients of Re and Im modes of degrees m+r by A_r,B_r. Section 3 gives

    A_1=-m*a,  B_1=m*c,
    A_2=-m*[b+(m+1)*a*c],  B_2=lambda,
    d3=b.

Here lambda is the unrestricted resonant coefficient; it is retained. Expanding the next degree in the actual graph parameters gives, with C_m=(m^2+3m-1)/3,

    A_3=-m*e-m*C_m*a^3+K*m*a/[4(m+1)(m+2)]
          -m(m+1)*b*c-(m+2)*a*lambda,
    B_3=-m*g-m*C_m*c^3+K*m*c/[4(m+1)(m+2)]
          -m(m+1)*b*a+(m+2)*c*lambda.                  (9.3)

For transparency, the contribution R on Gamma1 at degree m+4 before A_4 is

    R = m*f-3*binom(m,3)*a^2*b-K*m*b/[4(m+1)]
       +A_1*[-2*binom(m+1,2)*a*b]
       +B_1*[(m+1)*e-binom(m+1,3)*a^3-K*(m+1)*a/(4(m+2))]
       +A_2*[-binom(m+2,2)*a^2-K/[4(m+3)]]
       +lambda*(m+2)*b+B_3*(m+3)*a.

Its trace equation is A_4=-R. Swapping x and y and normalizing the leading Im mode sends (a,c,e,g,f,h,lambda) to (c,a,g,e,h,f,-lambda) and sends A_4 to -A_4. Therefore the second trace equation requires R+R_swapped=0. Substitute (9.3) and simplify. All lambda terms cancel, but the K terms do not. The exact resulting equation is

    R+R_swapped = m*( C - K*[b-2*a*c]/[(m+1)(m+3)] ) = 0,

where

    C=f+h-2*(e*c+a*g)-3*b*(a^2+c^2)+2*a*c*(a^2+c^2).    (9.4)

For example, the coefficient of K*b in the sum is

    2*m*(-1/[4(m+1)]+1/[4(m+3)])=-m/[(m+1)(m+3)],

and that of K*a*c is +2*m/[(m+1)(m+3)]. The coefficients of e*c+a*g, b(a^2+c^2), and a*c(a^2+c^2) are respectively -2m, -3m, and +2m. These explicitly check the simplification for arbitrary m, rather than extrapolating from the executable's three sample orders.

### 9.3 Use both actual phases

At the original exposed vertex, align the leading complex coefficient as before. The real phase has order m and the imaginary phase order n>m; orthogonality forces both to be even. Each is a nonzero actual phase, so the finite-order input applies. Apply (9.4) to both, normalizing their nonzero real leading coefficients separately. The same original wall jets give

    C=K*(b-2*a*c)/[(m+1)(m+3)]
     =K*(b-2*a*c)/[(n+1)(n+3)].

Since K>0 and n>m, the two denominators differ. Hence b=2ac and C=0. Inserting this into (9.4), together with d3=b, proves (9.1)-(9.2). The free resonant kernels were never removed; their relevant coefficient lambda cancelled in the compatibility equation. All higher resonant coefficients remain unrestricted except by their own equations.

### 9.4 Scope as an actual geometric exclusion, not a global result

Let C_bad be the class of complete original nonnested configurations whose common unbounded exterior has an exposed orthogonal crossing with the displayed original graph jets violating (9.1) or (9.2). If such a pair had the prescribed equal far field, the full original source would supply the independent actual phases, section 2 would identify their jets, and sections 9.2-9.3 would contradict that violation. Thus the argument excludes equal-data realizations of this precisely stated geometric subclass, at author-proof level.

This is stronger than the old orthogonal-angle gcd necessity: the orders 2,4 alone allow that angle, but the higher coefficient equations add information. It does not exclude the class of all orthogonal graphs, any arbitrary nonorthogonal rational-angle graph, or any N2 annulus. The excluded class is specified in terms of actual original wall geometry and E-exposure, not a freely prescribed q, nor a finite jet substituted for the full physical problem. No general-position reduction to this class is claimed.

The first unproved extension of this scoped result is that every remaining full original X2 graph must violate such a source-compatible condition somewhere. The present calculation does not establish that extension; it is not needed for the limited C_bad implication.

### 9.5 Exact abstract challenge: why two phases and k>0 matter

Consider the real entire Helmholtz solution I_2+epsilon*R_4, epsilon real nonzero, where the modes are the complete convergent series above. Their series convergence follows from the displayed factorial denominators; the termwise equation follows from the checked recurrence. This is an abstract local test, not a physical incident field or a same-data obstacle construction.

Its analytic nodal arcs through zero have tangent axes. For the horizontal arc divide the substitution y=t*z by t^2: the derivative in z at (0,0) is 2. The analytic implicit-function theorem gives y=-(epsilon/2)*t^3+O(t^5). The vertical arc gives x=-(epsilon/2)*t^3+O(t^5) in exactly the same way. Thus a=c=0 and b=d3=-epsilon/2 !=0. A single real phase does not force b=2ac. The two-phase conclusion is therefore not merely the first one-phase curvature restriction rewritten. For K=0, the decisive difference in (9.4) vanishes as well; the proof explicitly uses k>0.

## 10. What was and was not gained

Author-derived additions to this packet are: complete normal-sign bookkeeping; the first nonzero phase coefficient and its corner derivative mismatch; an all-order formal-jet recursion with its resonance boundary; the right-angle two-phase constraints (9.1)-(9.2); finite phase turning points; exact full-graph degree accounting; and the actual-source phase tensor with its complete cell cancellation. The tensor's strict sign is a new expression here of an old source budget, not independent new source evidence.

T=0, I=0. There is one S-level author candidate, the explicitly defined C_bad exclusion in section 9.4, pending independent reconstruction and root adjudication; accepted new classes=0. All other outputs are D-level calculations and diagnostics. Internal/global novelty is not claimed beyond the supplied packet. M, direct N2, general X2, and the original uniqueness target remain unproved. N2 was not claimed as this author's solved branch. Nothing reopens the frozen R009 reflection mechanism.

Exactly one first open target arrow: the complete fixed original p and actual two-source conditions, beyond the local jet constraints and the computed cancelling quadratic phase tensor, exclude a nontrivial full X2 comparison graph.

Unused actual input for a subsequent authorized stage: the pointwise full layer equation on every original wall and its source-variable correlations, or higher resonant compatibility at the remaining rational-angle vertices tied to those same actual global sources. The current work has used the plane-wave annihilator and quadratic radiation, and extracted the two-phase right-angle fifth-order restriction; it has not converted the pointwise full source condition into a general graph exclusion. No claim that such a conversion exists is made.

## 11. Reproduction and scope limitations

Read the original problem and the exact fixed sources listed in READ_LEDGER_001.json. Recompute the ray-normal signs, solve the displayed harmonic coefficient equations, substitute the oriented edges into both graph sums, and reproduce the outgoing flux constant from the stipulated asymptotic. For the stress test differentiate the displayed trigonometric field and integrate sin^3. No floating-point agreement or computer output is used as a theorem certificate. Any algebra script supplied with this packet is a reproducibility aid only.

Only scoped author derivations are present. Formal jets need not converge. No physical wall continuation or real analyticity of the original walls was derived. None of the cited old independent audits covers these new calculations. No service call, Lean proof, or author-to-auditor promotion occurred. Terminal verdict for this stage: CHECKPOINT.
