# C142 extension — the actual quartic field cannot have the proposed product continuation

RH_MODE=RETHLAS_ONLY; same history-aware native author and original C142 activation. This is a complete author candidate for T_quartic_product, not an independent verification. The structural criterion is stated and proved separately in TRANSFERABLE_CRITERION.md; it is not a premise of the new obstruction. Main T_ell and every main review byte are unchanged.

## 1. Conventions and the fixed physical foundation

Fix a,c,O,k,d,epsilon as in STATEMENT.md, and put delta=O^T d and q=ka. Physical source points on Gamma=partial K_epsilon are denoted s, and v=O^T(s-c)/a. Complex evaluation coordinates are (z,omega), with omega.omega=1. Dots are complex bilinear; ||omega|| is Hermitian. The outward normal nu(s) points from material into fluid, and n(s)=O^T nu(s).

The following fixed-obstacle foundation is used, with its full assumptions. For a fixed bounded C-infinity obstacle with connected exterior and real k>0, the exterior outgoing Dirichlet problem has a unique solution for every H^(1/2) boundary datum. On a fixed enclosing annulus X its solution operator is bounded into H^1(X), and its outward-from-material weak Neumann trace belongs to H^(-1/2)(Gamma), with a bounded map from the Dirichlet datum. Smooth data give smooth exterior traces. The outgoing field is O(1/r), with its differentiated outgoing asymptotics. Zero complete far field implies zero outgoing field on the connected exterior.

Exact supplied source: C048_P.md, Appendix F, section 2, including the complete outgoing spherical DtN and fixed-domain Fredholm proof, commit 6a5d2a2dc566e78aaf92dfedae0cbd329ba58848, SHA-256 869c071678c8ce33f99875e461de7b24f17574ce5de22fe1d0ce30b7237127dd. The local document identifier is paper_id=local-C048 (not an external research paper), theorem_id=Appendix F section 2, arXiv_id=not applicable. It applies at all positive k, including interior resonances; it gives no uniform inverse for varying obstacles. DEPENDENCIES.md states its proof boundary and exact path. The whole supplied appendix was read, including the positive spherical flux that makes the real-frequency kernel zero.

For clarity the actual norm payment needed below follows directly from that foundation. Choose a physical ball enclosing closure(K_epsilon) with positive distance, let X be its complement of K_epsilon, and let V be H^1(X) functions of zero inner trace. With the actual outgoing DtN T_k on the outer sphere, set

    b(u,w)=integral_X (grad u.grad conjugate(w)-k^2 u conjugate(w))
                 -<T_k gamma_out u,gamma_out w>.

Let C_b bound this form on H^1(X) and let beta>0 satisfy ||B^(-1)||<=1/beta for its invertible restriction B:V->V*. A fixed collar lift E of inner Dirichlet data, zero at the outer boundary, has norm C_E. For the actual outgoing solution v_f of datum f,

    ||v_f||H1(X) <= (1+C_b/beta) C_E ||f||H^(1/2)(Gamma).       (1.1)

Indeed v_f-Ef in V solves B(v_f-Ef)=-b(Ef,.). For a test inner trace psi use the same fixed collar lift. Green's identity with the inner annulus normal equal to -nu gives

    <partial_nu v_f,psi>=-b(v_f,E psi),
    ||partial_nu v_f||H^(-1/2)
         <=C_b C_E (1+C_b/beta) C_E ||f||H^(1/2).              (1.2)

Pairings in (1.1)-(1.2) can be sesquilinear. When the kernel is used as an analytic test below, use the equivalent complex-bilinear distribution pairing, with the same norm bound. All constants concern this fixed real obstacle and fixed real k. They are not norms of an unknown continued field.

## 2. Geometric calibration for the one selected family

Let F(y)=|y|^2+epsilon sum_i y_i^4. Its Hessian is diagonal with entries 2+12epsilon y_i^2>0. The sublevel F<1 is nonempty, bounded and strictly convex. On F=1,

    y.grad F=2|y|^2+4epsilon sum_i y_i^4>0.

Thus its boundary is a regular real analytic surface. Each ray r theta, theta in S^2, meets it exactly once at r=r(theta)>0, solving

    r^2+epsilon r^4 sum_i theta_i^4=1.                         (2.1)

The derivative in r is positive. The implicit function theorem gives a global real analytic radial function, hence a connected boundary. Radial paths to a surrounding sphere show that the exterior is connected; strict convexity also gives connected material. Because sum_i theta_i^4<=1, its minimum radius is rho=r(e1), where

    rho^2+epsilon rho^4=1,
    rho^2=2/(1+sqrt(1+4epsilon)).                              (2.2)

Every source point satisfies |v|<=1. These facts verify the original smooth connected-boundary obstacle conditions directly.

This obstacle is not an ellipsoid. Its normalized material is invariant under independent coordinate sign changes and coordinate permutations, and is centrally symmetric about 0. A bounded nonempty set has at most one center of central symmetry: two different centers give a nonzero translation preserving the set, whose iterates contradict boundedness. Hence any ellipsoid representation would be centered at 0, of the form y^T A y<1 with A positive definite. Sign invariance forces all off-diagonal entries of A to vanish, and permutation invariance forces its diagonal entries equal. It would be a sphere. But (2.1) at (1,1,1)/sqrt(3) has quartic coefficient epsilon/3, giving a strictly larger radius than rho for epsilon>0. Contradiction. This calibration is not the principal extension result.

## 3. Both actual Green layers and a common complex infinity germ

Define the signed, normalized actual outgoing field

    V(x)=-exp(-ik d.c) u_epsilon^s(x).

The normalized total field is therefore the normalized incident wave minus V. Its ACTUAL traces on the whole physical Gamma are

    f(s)=V(s)=exp(ik d.(s-c))=exp(iq delta.v),
    t(s)=partial_nu V(s)=-exp(-ik d.c) partial_nu u_epsilon^s(s). (3.1)

The second trace is determined by the one physical solution. It is never chosen independently. Equations (1.1)-(1.2), applied to this particular f, give

    N_epsilon=||f||H^(1/2)(Gamma)+||t||H^(-1/2)(Gamma)
             <= C_forward(epsilon,a,k) ||f||H^(1/2)(Gamma)<infinity. (3.2)

The norm of f is bounded by its explicit smooth exponential and the fixed boundary charts. No continuation norm occurs. No uniform bound for C_forward as epsilon varies is needed.

For physical exterior x the precise representation is

    V(x)=integral_Gamma f(s) partial_nu_s Phi_k(x-s) d sigma(s)
                       -<t,Phi_k(x-.)>,
    Phi_k(x-s)=exp(ik|x-s|)/(4pi|x-s|).                       (3.3)

Here (Delta+k^2)Phi_k=-delta_0. Apply Green's second identity on an exterior annulus with a small ball about x removed. The inner obstacle normal of the annulus is -nu. The small-sphere contribution supplies -V(x), giving exactly the double layer minus the single layer in (3.3). The outer-sphere term tends to zero: both V and the source-variable kernel are outgoing there, their leading ik products cancel, and the remainder is O(r^(-3)) before integration. The outgoing expansions from the fixed foundation justify this estimate. Approximation or the weak Green identity gives the displayed pairings for the trace spaces in (3.2). Both layers are retained.

We now continue only this FAR exterior germ, without using (3.3) as a real formula inside material. Put w=1/z and, for ||omega||<2 in Q and |v|<=1, define

    h(w,omega,s)^2=1-2w omega.v+w^2|v|^2,    h(0,omega,s)=1,
    rho_complex=a z h,
    Psi=a(h-1)/w=a[-2omega.v+w|v|^2]/(h+1).                  (3.4)

Take w0=1/48. On |w|<=w0 and ||omega||<=2,

    |h^2-1|<=4/48+1/48^2=193/2304<1/4.                     (3.5)

The power-series square root at 1 is therefore single-valued, jointly holomorphic in w and omega, and smooth in s, on a neighborhood of this closed range. Re h>0, |h|>1/2 and |h+1|>=1. The apparent singularity of Psi at zero is removed by the second expression in (3.4), with

    Psi(0,omega,s)=-a omega.v,
    |Psi|<=a(4+1/48)<5a.                                   (3.6)

For positive real z>48 and real omega, rho_complex is precisely the positive Euclidean distance |c+a O z omega-s|. Thus (3.4) fixes the physical outgoing distance branch, including its sign.

The two EXACT normalized kernels are

    K_S(w,omega,s)=z exp(-iqz) Phi_k(c+a O z omega-s)
                 =exp(ik Psi)/(4pi a h),                    (3.7)
    K_D(w,omega,s)=z exp(-iqz) partial_nu_s Phi_k
                 =K_S [ik-w/(a h)] [-(omega-wv).n(s)/h].    (3.8)

In (3.8), partial_nu_s rho_complex=-(omega-wv).n(s)/h. Thus differentiation is in the real physical source variable, with its physical normal and area element; no missing factor a or normalized surface measure is suppressed.

These kernels have uniform source C^1 bounds on the displayed closed ranges. One can check them without an unknown field bound: in orthonormal physical source coordinates,

    grad_s h=-(w/a) O(omega-wv)/h,
    grad_s Psi=-O(omega-wv)/h.                              (3.9)

Consequently |grad_s Psi|<5 and |grad_s h|<=5/(48a). Differentiate (3.7)-(3.8), using |h|>1/2, |omega-wv|<3 and the finite C^1 norm of nu on Gamma. The resulting bounds are rational polynomials in a^(-1),k,1+||nu||C1, times exp(5ka), with fixed numerical coefficients. On the compact physical surface, C^1 embeds continuously into H^1 and H^(1/2). In particular a finite explicitly geometric constant C_Gamma,a,k satisfies

    sup_{|w|<=1/48, ||omega||<=2}
        (||K_S||H^(1/2)(Gamma)+||K_D||H^(1/2)(Gamma))
                      <= C_Gamma,a,k exp(5ka).              (3.10)

This constant uses only fixed chart/normal bounds, not an estimate of S or H. Formula differentiation and locally uniform Cauchy estimates also show the kernels are holomorphic with values in H^(1/2)(Gamma). Thus the weak source pairing is holomorphic. The double-layer pairing is bounded already by its L^2 pairing, and the single-layer pairing by H^(-1/2)-H^(1/2) duality.

Let U_Q be the connected component containing e1 of the open subset {omega in Q: ||omega||<2}. It contains S^2, the disk {(1,lambda,i lambda): |lambda|<=1}, and the conjugate-line disk {(1,lambda,-i lambda): |lambda|<=1}. Indeed each disk is joined to e1 by scaling lambda, with norm at most sqrt(3), and S^2 is path connected. Conjugation fixes e1 and preserves the norm, so it preserves this component.

Define the holomorphic Green germ S on {|z|>48} x U_Q by the two kernels and the SAME sources in (3.1), undoing the normalization z exp(-iqz). Then (3.2)-(3.10) give

    |z exp(-iqz) S(z,omega)|<=C_epsilon,
    C_epsilon=C_Gamma,a,k exp(5ka) N_epsilon,                (3.11)

after enlarging a fixed chart constant to cover the L^2 pairing. This holds throughout that product domain. For the full reflected germ

    S^sharp(z,omega)=conjugate(S(conjugate(z),conjugate(omega))),

conjugation invariance of the domain and real q give

    |z exp(+iqz) S^sharp(z,omega)|<=C_epsilon.               (3.12)

Reflection is a mathematical operation on this SAME field, not a second physical incident problem. No harmonic mode has been removed in (3.3)-(3.12). This bounded-angular infinity estimate is all that the obstruction will use; no growth estimate on all of Q is claimed.

## 4. Identifying a hypothetical extension with the actual Green germ

Fix 0<R<rho and suppose H exists as in the theorem. Define its FULL reflection first, on the conjugation-invariant product domain,

    H^sharp(z,omega)=conjugate(H(conjugate(z),conjugate(omega))). (4.1)

It is holomorphic there. On positive real z>48 and real omega in S^2, physical representation (3.3) gives

    H(z,omega)=exp(iq z delta.omega)-S(z,omega).             (4.2)

This equality holds throughout {|z|>48} x U_Q by a legitimate identity theorem. First fix real omega. Both sides are holomorphic in the connected domain |z|>48 and agree on a real interval, so they agree for every such complex z. Then fix any such z. The difference is holomorphic on connected U_Q and vanishes on S^2. In local sphere charts, S^2 is a real two-dimensional form of the complex two-dimensional Q; applying the one-variable identity theorem successively in the two real parameters proves local vanishing, and connectedness proves it everywhere on U_Q. Since U_Q is conjugation invariant, (4.1) now gives on the same domain

    H^sharp(z,omega)=exp(-iq z delta.omega)-S^sharp(z,omega). (4.3)

The real Green formula was used only at genuinely exterior points with z>48. Neither this argument nor the definition of S transports that real formula through material. The hypothesized H supplies its own global holomorphic domain; (4.2)-(4.3) identify only its far exterior germ.

## 5. Two real wall parameters force a full common complex wall germ

Near e1, parameterize the real sphere by

    omega(s,t)=(sqrt(1-s^2-t^2),s,t),

with the square root equal to 1 at (0,0). The same expression is a local holomorphic chart for Q in two independent complex variables. At (z,s,t)=(rho,0,0), the polynomial wall equation

    P(z,s,t)=z^2+epsilon z^4 sum_i omega_i(s,t)^4-1=0       (5.1)

has z derivative 2rho+4epsilon rho^3>0. The holomorphic implicit function theorem therefore gives z=r(s,t), with r(0,0)=rho, on a small complex bidisk. It has real coefficients under conjugation and agrees with the actual radial boundary for real s,t. Since R<rho, shrink the bidisk so that r(s,t) lies in C\[-R,R].

For real s,t in that bidisk, the exterior sequence (r(s,t)+tau,omega(s,t)), tau>0, approaches the actual whole Dirichlet boundary. The physical solution has zero trace and is smooth up to it, while H is holomorphic across its image in the product. Thus

    H(r(s,t),omega(s,t))=H^sharp(r(s,t),omega(s,t))=0       (5.2)

for TWO real wall parameters. For each fixed real t, the composed holomorphic functions vanish for an interval of real s; then, for each complex s, they vanish for an interval of real t. The one-variable identity theorem twice proves that both compositions vanish on the entire complex bidisk. This establishes a common complex two-dimensional wall germ. No assumption on a nonzero normal derivative, no Cauchy-uniqueness assertion at this wall, and no finite jet replacement has been made.

Set (s,t)=(lambda,i lambda). Then sqrt(1-s^2-t^2)=1, so the exact ruling is

    omega(lambda)=(1,lambda,i lambda) in Q,
    F(z,lambda)=z^2+epsilon z^4(1+2lambda^4)-1=0.            (5.3)

The local solution z=zeta(lambda) supplied by (5.1) is a common-zero germ of the restrictions of the FULL H and FULL H^sharp to this SAME line. Its expansion begins

    zeta(lambda)=rho-[epsilon rho^3/(1+2epsilon rho^2)]lambda^4
                         +O(lambda^8).                   (5.4)

The coefficient is nonzero for every epsilon>0. The projection of this curve to z has genuine fourth-order ramification at lambda=0. Reflecting H after line restriction would replace this line by its conjugate and would not justify (5.2)-(5.3); it is not the operation used here.

## 6. An explicit legal branch reaches infinity with bounded angle

For z!=0 rewrite the exact equation (5.3) as

    lambda^4=f_epsilon(z)=(1-z^2-epsilon z^4)/(2epsilon z^4).
                                                               (6.1)

Set eta^2=(1+sqrt(1+4epsilon))/(2epsilon). The finite zeros of f_epsilon are exactly

    rho, -rho, i eta, -i eta,                                (6.2)

and all are simple: the derivative of the numerator is -2z(1+2epsilon z^2), nonzero at each of them. Its only finite pole is z=0, of order four, already removed by [-R,R]. At infinity f_epsilon tends to -1/2, a nonzero finite value. Thus no omitted zero or pole can interfere with a fourth-root continuation away from (6.2); zeros in (6.2) are precisely the finite ramification points of this projection in the domain. A fourth-order pole at 0 would not produce nontrivial fourth-root monodromy, but no use of 0 is made.

The plane minus [-R,R] and the four points (6.2) is path connected: polygonal paths can avoid the segment by an upper or lower detour and avoid each of finitely many points by a small arc. Local logarithms of f_epsilon continue along any chosen such path. We do not require path independence on that multiply connected domain.

In fact a simpler explicit route pays the required continuation. The half-plane

    D_rho={z in C: Re z>rho}

is simply connected, avoids the cut, zeros and pole, and f_epsilon is holomorphic and nonvanishing there. An analytic logarithm exists: integrate f_epsilon'/f_epsilon in this half-plane and choose its value at one positive real point. Choose that value to have imaginary part pi. Its analytic fourth root Lambda(z) then satisfies, on the whole positive real ray z>rho,

    Lambda(z)=exp(i pi/4)[-f_epsilon(z)]^(1/4),               (6.3)

where the fourth root in brackets is positive. Indeed f_epsilon(z)<0 there, and the continuous argument remains pi. This root tends to zero as z decreases to rho and satisfies F(z,Lambda(z))=0. For real z>rho sufficiently near rho, uniqueness in the implicit construction of zeta gives z=zeta(Lambda(z)). Thus (5.2)-(5.3) show that both holomorphic functions on D_rho,

    H(z,omega(Lambda(z))),  H^sharp(z,omega(Lambda(z))),

vanish on a short real interval in that half-plane. The identity theorem makes them identically zero on D_rho. This argument starts with the ramified germ (5.4); it never asserts a holomorphic fourth root at rho itself.

Along the positive real ray,

    f_epsilon(z)=-1/2-(z^2-1)/(2epsilon z^4)
                    ->-1/2,
    Lambda(z)->exp(i pi/4) 2^(-1/4).                        (6.4)

In particular Lambda remains bounded. More explicitly, for real

    z>=max(2,epsilon^(-1/2)),

we have |f_epsilon(z)|<=1/2+1/(2epsilon z^2)<=1 and hence |Lambda(z)|<=1. The corresponding omega lies in the compact ruling disk in U_Q from section 3. This proves the needed continuation all the way to a bounded-angular sequence tending to infinity without a global sheet count, proper projection, or assumed algebraic-curve compactification. The threshold depends on epsilon, as it may.

There is also an exact budget on the ENTIRE positive ray, independently checked against coordinator author note 002. For real z>rho,

    d/dz |Lambda(z)|^4=(2-z^2)/(epsilon z^5),
    sup_(z>rho)|Lambda(z)|^4=1/2+1/(8epsilon),
    sup_(z>rho)||omega(Lambda(z))||
                     =sqrt(1+2 sqrt(1/2+1/(8epsilon))).     (6.5)

Since rho<1<sqrt(2), the maximum is attained at z=sqrt(2). Formula (6.5) bounds this path only. It locates no pole or other singular point, and gives no maximal continuation domain. The contradiction below needs just the smaller uniform tail disk |Lambda|<=1, with the epsilon-dependent starting radius already displayed.

## 7. The exact same-plane product contradiction

At every point of the large positive real ray on this common-zero curve, (4.2)-(4.3) hold. Define the outgoing amplitudes

    A(z,omega)=exp(-iqz) S(z,omega),
    A^sharp(z,omega)=exp(+iqz) S^sharp(z,omega).

These are the full-reflection pair, not new source solutions. The two zero equations give the exact equalities

    exp(iq z(delta.omega-1))=A(z,omega),
    exp(-iq z(delta.omega-1))=A^sharp(z,omega),
    A(z,omega) A^sharp(z,omega)=1.                          (7.1)

But for all real z>max(48,2,epsilon^(-1/2)) on the same curve, (3.11)-(3.12) give

    |A(z,omega) A^sharp(z,omega)|<=C_epsilon^2/z^2 ->0.     (7.2)

This contradicts (7.1). Every fixed epsilon>0 and every fixed original k,d obey the same argument. No special value of delta.omega or delta.ell is excluded; even a direction parallel to e1 is included. The two exact phases cancel in their product, and no correction has been dropped. The contradiction uses a real z sequence and bounded complex angular values of the original complete field, not a numerical or modal approximation.

## 8. Scope, dependence and reproducibility boundary

The proof is nonperturbative in epsilon and uses no expansion of the physical solution in epsilon. The local polynomial expansion (5.4) only records ramification; the continuation and contradiction use the exact equation (6.1). At epsilon=0 the coefficient in (5.4) vanishes and the exact wall on this line is z^2=1; no escape curve is obtained. Thus the result does not incorrectly exclude the sphere's known continuation. We make no uniform claim for source inverse norms as epsilon approaches zero.

Admissibility in section 2 is calibration. Sections 3-7 are the new actual-field obstruction. They do not depend on the conditional criterion, on T_ell as a uniqueness theorem, on exact angular commutation, on separated radial equations, or on a hypothetical pair of equal far fields. They use the supplied fixed physical exterior foundation and direct real/complex identities proved above. No theorem about every possible continuation domain follows from the failure of this specified product domain.

For reproducibility, read the exact original extension instruction in INPUT_PROMPT.md, the complete source statement in DEPENDENCIES.md, and replay the elementary equations (2.1)-(7.2). BINDING_CHECK.json and LINEAGE.json record local byte identities; they do not prove mathematical correctness or attest the backend model. SOURCE_COUNTERCHECKS.md records the delicate arrows and their limits. The first remaining gate for this completed author candidate is coordinator-owned independent native verification. The stronger unknown mathematical arrow is from a replacement domain or another full-field mechanism to arbitrary-CB uniqueness for this quartic obstacle; it is outside this theorem.

# theorem T_quartic_product — complete final target

## statement

Fix any a>0, c in R^3, orthonormal frame O, original real k>0 and real unit direction d, and one epsilon with 0<epsilon<=1. In the normalized frame y=O^T(x-c)/a, let

    K_epsilon={x: |y|^2+epsilon(y1^4+y2^4+y3^4)<1}.

This is an admissible bounded nonempty smooth connected-boundary obstacle with connected exterior, is strictly convex and real analytic, and is not an ellipsoid. Let U_epsilon=exp(ik d.x)+u_epsilon^s be its one actual sound-soft total Helmholtz field, with coefficient-one original plane, zero whole Dirichlet boundary trace and complete outgoing Sommerfeld response at that same k,d. Put

    rho_epsilon=sqrt(2/(1+sqrt(1+4epsilon))),
    Q={omega in C^3: omega.omega=1}.

For every 0<R<rho_epsilon, the actual normalized total field can NOT admit a single-valued holomorphic extension H to (C\[-R,R]) x Q agreeing with exp(-ik d.c) U_epsilon(c+a O z omega) for positive real z, real omega in S^2, and c+a O z omega in the physical real exterior. No nonresonance, smallness, extra incidence, source freedom or finite-mode hypothesis is imposed. The quantification over positive epsilon is analytic and pointwise in epsilon; no unpaid uniform source or resolvent constant is asserted.

This is a specific product-domain continuation obstruction, not nonexistence of the actual scattering solution, not failure of every continuation domain and not a counterexample or uniqueness theorem for K_epsilon.

## proof

Section 2 proves admissibility and the nonellipsoid assertion. Assuming the stated H, sections 4-5 force the full reflected pair to vanish on the exact complexified quartic wall. Section 6 carries its ramified local common-zero germ to the explicit bounded-angular large-z ray. Sections 1 and 3 pay both actual physical sources and their common analytic exterior Green germ; section 4 identifies that germ with H without an interior real Green formula. Equations (7.1)-(7.2) are incompatible. This proves the claimed nonexistence with all stated quantifiers, subject to the distinct pending independent-review gate for this author candidate.
