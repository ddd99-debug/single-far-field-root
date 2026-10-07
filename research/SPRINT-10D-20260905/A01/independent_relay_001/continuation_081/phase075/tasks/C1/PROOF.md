# C081 C1: closed curved-mirror surgery from one actual response

RH_MODE=RETHLAS_ONLY. HISTORY_AWARE bounded support. Required model: gpt-6-astra/ultra; hidden backend unverified. This is an author proof of the scoped statement below, not an independent-verifier acceptance and not a solution of the original inverse problem.

## Exact setting and construction being tested

Fix the original k>0, d in S^2 and p(x)=exp(ik x dot d), with coefficient one. Let D be any original admissible obstacle, including all of its components, and let U=p+s be its actual complete sound-soft response on the connected exterior G. Only s is outgoing. No cavity Cauchy data or outgoing coefficients are selected independently of this U.

Choose an arbitrary a>0, translation x0 and orthogonal matrix R. Put c=6/5 and

    Sigma = {x0 + a R(omega1,omega2,c omega3): omega in S^2}.

Assume the WHOLE Sigma is contained in G. Compactness then supplies a two-sided tubular neighborhood contained in G. Let n point out of the bounded spheroid; use S=dn, so its principal curvatures kappa1,kappa2 are positive. Write

    F(y,t)=y+t n(y),   J(y,t)=det(I+t S(y)),   H=kappa1+kappa2.

Shrink the collar so F is a diffeomorphism and J>0. The canonical geometrically weighted normal reflection of the SAME actual U is

    (TU)(F(y,t)) = sqrt(J(y,-t)/J(y,t)) U(F(y,-t)).       (1)

This is a fixed real weight determined entirely by the surface, not a freely prescribed complex control. It is the unique normalized multiplier that removes the first normal derivative from the Laplacian, as derived below. It satisfies T^2=I.

A proposed finite geometric surgery keeps U on the outside of Sigma, and in the inside collar uses W=alpha U+beta TU, where alpha,beta are constants. To be a physical source-free surgery it must obey (Delta+k^2)W=0 in the full inside collar and match BOTH the value and the same-oriented normal derivative of U on ALL of Sigma. Any deeper replacement wall must also be a complete zero wall of W, but the obstruction below occurs before that further requirement.

## Lemma 1: the fixed physical field has no constant-phase open piece

### Statement

For any nonzero complex z, neither Re(zU) nor Im(zU) can vanish on a nonempty open subset of G.

### Proof and dependencies

These are real Helmholtz solutions. Constant-coefficient elliptic regularity makes them real analytic in G; this also follows by lifting v to exp(kt)v, which is harmonic in one extra variable, and using the local Poisson formula. Analytic continuation on connected G propagates an open zero set to all of G.

The standard outgoing exterior Green representation gives s(x)=O(|x|^-1): choose a sphere outside D, apply Green's identity with Phi_k(x,y)=exp(ik|x-y|)/(4 pi |x-y|), and the radiation condition removes the outer boundary term. The remaining integral over that fixed sphere is

    s(x)=integral [s(y) partial_ny Phi_k(x,y)
                  -Phi_k(x,y) partial_ny s(y)] dS_y.

Both kernels are O(|x|^-1) there, uniformly in direction. Consequently U(td)=exp(ikt)+O(t^-1). Taking arbitrarily large t with kt+arg z congruent to pi/2 modulo 2pi contradicts Im(zU)=0; taking phase 0 contradicts Re(zU)=0. No rotation or rescaling of the physical incidence is made.

We also use the following elementary Cauchy uniqueness consequence: a real Helmholtz solution with zero value and zero normal derivative on an open smooth interface is zero locally. To see this, extend it by zero through the interface from either side. Green's identity shows that no delta or normal derivative of a delta occurs because both traces vanish. The distributional extension satisfies Helmholtz, is smooth and analytic by constant-coefficient elliptic regularity, and is zero on an open set. It is therefore zero locally. This argument uses only a local fluid collar.

## Lemma 2: exact normal-coordinate compatibility operator

### Statement

For any closed smooth oriented surface with an injective normal collar, set V(y,t)=sqrt(J(y,t)) U(F(y,t)). Then

    V_tt + A(t)V = 0,                                      (2)
    A(t)=B(t)+k^2 - H_t'/2-H_t^2/4,
    B(t)=J(t)^(-1/2) div_Sigma[J(t)(I+tS)^(-2)
                                    grad_Sigma(J(t)^(-1/2) .)],
    H_t=partial_t log J(t).

In particular, the derivative L=A'(0) is the real symmetric operator

    L f = -2 div_Sigma(S grad_Sigma f)
          -(Delta_Sigma H/2)f
          -(H (kappa1-kappa2)^2/2)f.                       (3)

If V is odd in t, then L V_t(0)=0. If V is even in t, then L V(0)=0.

### Proof

The tangent metric at normal distance t is g_t(v,w)=g((I+tS)v,(I+tS)w). Its area density relative to g is J. Therefore

    Delta = partial_t^2 + H_t partial_t
          +J^-1 div_Sigma[J(I+tS)^-2 grad_Sigma].

Substituting U=J^-1/2 V and differentiating gives (2) exactly. For the tangential term, J(0)=1 and J'(0)=H, so differentiating the displayed divergence expression gives

    B'(0)f=-2 div_Sigma(S grad_Sigma f)-(Delta_Sigma H/2)f.

For clarity, the derivative inside the divergence is
((H/2)I-2S)grad f -(f/2)grad H; the derivative of the prefactor is -(H/2)Delta f. The H Delta f and grad H dot grad f terms cancel, leaving the stated formula. Also H_t=sum_j kappa_j/(1+t kappa_j), hence

    H_0'=-sum kappa_j^2,   H_0''=2 sum kappa_j^3,
    (-H_t'/2-H_t^2/4)'|0
      =-sum kappa_j^3 +H sum kappa_j^2/2
      =-H(kappa1-kappa2)^2/2.

This proves (3), without a curvature-sign convention hidden in a citation.

If V is odd, V(0)=V_tt(0)=V_tttt(0)=0. Differentiating (2) twice gives V_tttt(0)=-2A'(0)V_t(0), hence the first assertion. If V is even, V_t(0)=V_ttt(0)=0, and differentiating (2) once gives V_ttt(0)=-A'(0)V(0). This gives the second assertion. Equivalently either parity requires the all-order identity

    [A(t)-A(-t)]V(t)=0.                                  (4)

Only its first nonzero coefficient is used below. The weight is not an approximation and no thin-shell limit is taken.

## Lemma 3: an explicit nonspherical coercivity certificate

### Statement

On the complete spheroid of semiaxes a,a,6a/5, the real kernel of L in (3) has dimension at most one.

### Proof

Write c=6/5 initially as a general c>=1. Parametrize an unrotated untranslated spheroid by

    X(theta,phi)=a(sin theta cos phi,sin theta sin phi,c cos theta),
    E(theta)=cos^2 theta+c^2 sin^2 theta.

The two positive principal curvatures are

    kappa_m=c/(a E^(3/2)),  kappa_p=c/(a E^(1/2)).

They follow by direct differentiation of X and its outward unit normal. Thus, globally,

    kappa_min >= 1/(a c^2)=:m,
    H <= 2c/a,
    |kappa_p-kappa_m| <= c(c^2-1)/a,
    |grad_Sigma H| <= 2c(c^2-1)/a^2.                      (5)

For the last estimate, H=c(E^-3/2+E^-1/2)/a, so |dH/dE|<=2c/a. Also |dE/dtheta|<=c^2-1, and the meridional metric coefficient is a^2 E>=a^2. This proves (5) at the poles by continuity as well.

For real smooth f, integration by parts in (3) gives

    Q(f):=integral f Lf
      =2 integral <S grad f,grad f>
       +integral f grad H dot grad f
       -(1/2)integral H(kappa1-kappa2)^2 f^2.

The elementary inequality |f grad H dot grad f|
<=m|grad f|^2+|grad H|^2 f^2/(4m) therefore gives

    Q(f)>=m integral |grad f|^2 -Vmax integral f^2,
    Vmax <= c^3(c+1)(c^2-1)^2/a^3.                       (6)

We need an explicit Poincare bound. Pull back f by omega -> a diag(1,1,c)omega, and call the pullback g. The tangent metric lies between a^2 g_S2 and a^2 c^2 g_S2. The surface Jacobian divided by a^2 lies between 1 and c. Consequently

    integral_Sigma |grad f|^2 >= c^-2 integral_S2 |grad g|^2.

If integral_Sigma f=0, the minimizing-constant characterization of variance and the unit-sphere Poincare inequality yield

    integral_Sigma f^2
      =min_b integral_Sigma (f-b)^2
      <=a^2 c min_b integral_S2 (g-b)^2
      <=(a^2 c/2) integral_S2 |grad g|^2
      <=(a^2 c^3/2) integral_Sigma |grad f|^2.            (7)

The unit-sphere inequality used here is exactly integral(g-mean g)^2<=1/2 integral|grad g|^2. One elementary proof decomposes restrictions of polynomials into spherical harmonics: a homogeneous harmonic polynomial of degree ell satisfies -Delta_S2 Y=ell(ell+1)Y by the polar-coordinate Laplacian. Different eigenvalues are orthogonal by integration by parts; harmonic decomposition of ordinary polynomials and polynomial density on the sphere give the complete expansion. The nonconstant eigenvalues have ell>=1 and are at least 2. Applying Parseval first to finite sums and then by smooth approximation proves the inequality. There is no hypothesis on spectral multiplicity of an obstacle here.

Combining (6),(7), for every nonzero real f of surface mean zero,

    Q(f)>=[2/c^5-c^3(c+1)(c^2-1)^2] a^-3 integral f^2.

At c=6/5 the coefficient is the STRICTLY positive rational

    102918677/1518750000.

Equivalently c^8(c+1)(c^2-1)^2=2235568896/1220703125<2. These exact arithmetic evaluations are independently reproducible by check_exact.py; all analytic estimates are supplied above.

If the real kernel of L had two independent elements, a nonzero real linear combination would have surface mean zero. Its Q would be zero, contradicting strict positivity. Thus the real kernel has dimension at most one. This argument neither assumes nor needs absence of a zero eigenvalue.

## Lemma 4: the two canonical parities are physically impossible

### Statement

For the actual U and complete spheroid Sigma in the setting, neither TU=U nor TU=-U can hold throughout a collar of Sigma.

### Proof

TU=U is exactly V(y,-t)=V(y,t). Put f=V(0)=U|Sigma. Lemmas 2 and 3 imply that the real and imaginary parts of f belong to the same real space of dimension at most one. If f=0, evenness also gives V_t(0)=0, so U has both zero Cauchy data and contradicts Lemma 1. Otherwise some nonzero complex z makes zf real. Evenness gives

    partial_n U=-H f/2

on Sigma, so Im(zU) has zero value and zero normal derivative there. Cauchy uniqueness followed by Lemma 1 is a contradiction.

TU=-U is exactly oddness of V. Now f=U|Sigma=0 and q=V_t(0)=partial_n U. Again q cannot be zero by Cauchy uniqueness. Lemmas 2 and 3 put Re q and Im q in a common one-dimensional real kernel, so some nonzero z makes zq real. Im(zU) again has zero complete Cauchy data on Sigma and yields the same contradiction. Normal-derivative zeros at individual points or curves have not been excluded or divided out.

## The scoped surgery obstruction

### Statement

In the complete setting above, suppose constants alpha,beta define W=alpha U+beta TU in the inside collar of Sigma. If W solves the original Helmholtz equation there and has the same value and same-oriented normal derivative as U on the WHOLE Sigma, then alpha=1 and beta=0.

This statement includes every k>0, every prescribed d, every a>0, every location and orientation of the spheroid whose whole collar lies in the original connected exterior, and every original admissible obstacle supplying U. It is an exact obstruction to this finite curved-mirror surgery, with no freely prescribed cavity field. It is not a statement that an arbitrary second closed zero wall must be a weighted mirror.

### Proof

Let f=U|Sigma and q=partial_n U. Directly from (1),

    (TU)|Sigma=f,  partial_n(TU)|Sigma=-q-Hf.

The exact seam equations are therefore

    (alpha+beta-1)f=0,
    (alpha-beta-1)q-beta Hf=0.                            (8)

If beta=0, at least one of f,q is nonzero by Lemma 1 and Cauchy uniqueness, so (8) gives alpha=1.

Suppose beta!=0. Since W and U solve Helmholtz in the inside collar, TU=(W-alpha U)/beta solves it there as well. If f is not identically zero, the first equation gives alpha+beta=1, and the second gives q=-Hf/2. Then U-TU solves Helmholtz in the inside collar with zero value and zero normal derivative on Sigma, hence U=TU there. Applying the involution T extends this equality to the outside collar. This contradicts Lemma 4.

If f is identically zero, q is not identically zero, and the second equation gives alpha-beta=1. Now U+TU has zero value and normal derivative on Sigma and solves Helmholtz inside, so U=-TU inside and then outside by T^2=I. Lemma 4 again contradicts this. Thus beta!=0 is impossible, proving the theorem.

## Strong exact hostile test: the actual sphere response defeats the repair

This calculation uses an ACTUAL unit-plane scattering field, not arbitrary Helmholtz data. Let D=B_a(0) and rotate only the notation so mu=xhat dot d. The exact separated response is

    U(r,mu)=sum_(ell>=0) (2ell+1)i^ell
       [j_ell(kr)-j_ell(ka)h_ell^(1)(kr)/h_ell^(1)(ka)]P_ell(mu).

Each coefficient is fixed by the coefficient-one incident plane and whole Dirichlet sphere. No coefficients are free. The series and derivatives converge on every compact annulus outside 0 after continuation, and the outgoing radial terms have the correct Sommerfeld character. The Wronskian j_ell(z)h_ell'(z)-j_ell'(z)h_ell(z)=i/z^2 follows from the radial ODE and the sine/cosine normalization. It gives the nonzero normal coefficients

    q_ell=-(2ell+1)i^(ell+1)/(k a^2 h_ell^(1)(ka)).       (9)

The denominator never vanishes at positive real ka, since the real spherical Bessel pair has nonzero Wronskian. For a sphere J=(1+t/a)^2 and V=(1+t/a)U. Formula (3) becomes L=-(2/a)Delta_Sigma. Oddness would require Delta_Sigma q=0, but q_1 is nonzero by (9). More explicitly the degree-one coefficient of V_tttt(0) is

    -8 q_1/a^3 !=0.

Thus the geometric weight removes the second-order curvature defect while leaving a NONZERO fourth-order defect in the actual physical field at every ka>0.

Even allowing an arbitrary nonvanishing radial scalar weight w(t) cannot make this actual sphere response odd. Its ell=0 radial factor is exactly exp(-ika)sin(kt)/(k(a+t)). Oddness of the ell=0 projection forces w(t)/(a+t) to be even for small nonzero t. Therefore multiplying by w makes the full field odd if and only if multiplying by a+t does. The ell=1 contradiction just proved excludes it. This is an exact all-frequency test, not sampled residual evidence.

## Failed extension and the precise first open arrow

The FALSE shortcut is: a complete zero trace on a curved wall implies the weighted odd parity in (1). In fact Dirichlet trace only gives V(0)=0 and V_tt(0)=0. It leaves V_tttt(0)=-2Lq, which need not vanish. The exact physical sphere response above refutes that shortcut even at the original wall. This does not turn the original wall into a counterexample to any inverse uniqueness claim.

A nonlocal continuation repair uses the exact Cauchy evolution of (2), not reflection: V(t)=C(t)f+S(t)g. For a zero wall f=0, the next wall at a normal graph t=h(y) requires the actual coupled condition [S(h)q](y)=0 at every y, along with regularity, closure, admissibility and access in the true physical exterior. The normal evolution is not diagonal on a nonspherical wall and is not assumed bounded on arbitrary smooth Cauchy data. No operator inverse is asserted. The present proof supplies no reason that this actual second-wall equation forces (4).

The first open arrow for the original bridge is therefore: obtain or exclude a whole admissible second zero wall from the actual Cauchy evolution WITHOUT the additional weighted-parity identity. The scoped obstruction cannot close this arrow. It leaves arbitrary surfaces, partial mouths, nonlocal transforms, and additional walls untouched.

## Old proof scope actually inspected and new scope

After saving INITIAL_JUDGMENT.md and initializing native memory, C1 read the original input, common packet, reference assignment/root note, and the three designated staged B texts. Parent then identified prior overlap. C1 read phase_061/continuation_002/SUBMITTED_STATEMENT_2.md and P2_CORE.md, and requested SUBMITTED_PROOF_2.md; that final output was truncated. C1 does NOT claim to have reconstructed its complete appendices or to use that result as a premise. C1 also read phase_061/SUBMITTED_STATEMENT.md. The prior mouth theorem has a planar interface, nu dot d=0, a bounded halfspace cavity and orthogonal source-wall rim. None of those hypotheses supplies the present curved normal-map PDE calculation.

The new theorem uses a complete closed spheroid, arbitrary orientation and size, its normal-coordinate metric, a fixed geometric Jacobian weight, an explicit tangential coercivity estimate and actual-field Cauchy matching. No result from a previous verifier is a premise. No claim is made for open spheroidal caps: the global mean-zero inequality genuinely uses the WHOLE closed surface. It is not a substitute for arbitrary physical zero-wall realization.

## Primary-source grounding, without imported conclusions

Native search_arxiv_theorems was actually called on the reflection, curvature and phase-kernel claims. It supplied no directly applicable theorem. Web retrieval located Alessandrini--Rondi, *Determining a sound-soft polyhedral scatterer by a single far-field measurement*, paper_id math/0307004, arXiv math/0307004; the downloaded and extracted text was read. Their Definition 2.1 requires a compact scatterer with connected exterior and boundary a finite union of hyperplane cells. Theorem 2.2 says such a scatterer is uniquely determined by one fixed-plane-wave far field; Theorem 2.4 excludes a flat nodal point for such scatterers. Their proof uses exact Euclidean flat reflection and propagation through reflected polyhedral cells. Smooth curved walls do not satisfy this finite-flat-cell hypothesis; the normal-coordinate defect (3) explains a specific failed extension. Neither theorem is used to prove the present scoped statement. Search also located the paper's corrigendum math/0601406; the original proof's Proposition 3.2 should not be treated as independently complete without it. No result from that proposition is used here.

The curvature search located da Costa, *Quantum mechanics of a constrained particle*, DOI 10.1103/PhysRevA.23.1982, as contextual motivation for geometric conjugation; its thin-layer quantum limit is not a premise and was not imported into a finite-width Helmholtz claim. All exact formulas needed here are derived above.

## Reproducibility and scope

Run the already installed interpreter on tasks/C1/check_exact.py. It uses only Python's standard-library Fraction, json and pathlib, and writes exact_certificate.json. check_exact.log preserves the actual execution. This verifies only the rational arithmetic in Lemma 3, not the analytic proof. No packages, model sessions, services, Git or Goal operations were used. No verifier was invoked by C1.

The original complete inverse-obstacle A/B target remains unresolved. This standalone construction obstruction has a complete author proof; only the parent can select it for independent review or verification.
