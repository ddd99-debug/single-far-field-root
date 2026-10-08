# C010 — independent complete-wall remainder reconstruction

AUTHOR_RESEARCH, C. Same original coefficient-one plane, same fourmode inner graph, fixed outer sphere. This is an independently written proof of the proposed full-wall comparison estimate, for the lead to integrate and have reviewed. It is not a final nonauthor review and carries no inherited acceptance.

## Statement and conventions

Let a=n*pi be sufficiently large, J<=4sqrt(a), and h=sum of four real signed Legendre coefficients of degrees <=J, with coefficient l1 norm rho<=4/a. Let U0 be the COMPLETE original-plane total solution for the sphere a. Set W0=U0. For m=1,...,4 let Wm be the outgoing sphere solution with trace

 g_m=-sum_(q=1)^m h^q/q! partial_r^q W_(m-q)(a).

All Wm have full infinite spherical expansions. Then they converge smoothly on r>=a-1; U_app=U0+W1+...+W4 solves Helmholtz on the actual own exterior of D_(a+h), has the original plane as incidence and only outgoing scattered terms, and

 ||U_app|_(Gamma_h)||_(H1(Gamma_h)) <= C_wall a rho^5.     (1)

The constant is independent of sufficiently large a, J and the four coefficients. The norm uses dimensionless physical surface measure and gradient. No truncated PDE is used. This statement requires ordinary classical exterior existence/uniqueness for the smooth Dirichlet obstacle; the comparison estimates themselves below are explicit.

## 1. Full source norm with an explicit uniform majorant

For an axisymmetric coefficient sequence define

 ||v||_(s,eta,a)^2=sum_(l>=0) |v_l|^2/(2l+1) (1+l/a)^(2s) exp(2eta l/a).

The unweighted norm is L2(S2)/sqrt(4pi). For a>=pi, the norm with s=1 controls both this L2 norm and a^-1 times its spherical gradient norm. All s below are fixed nonnegative integers.

The exact positive squared-Hankel identity, reconstructed in B004 section 4, gives

 |Q_l| <= (2l+1)/a min(1,a^l/(2l-1)!!).

Choose C_eta=2e exp(eta/pi), or any larger fixed real constant. For l<=C_eta a, summing (2l+1)/a^2 gives the bound

 (C_eta+1/pi)^2 (1+C_eta)^(2s) exp(2eta C_eta).

For l>C_eta a, (2l-1)!!>=l!>=(l/e)^l gives

 [a^l/(2l-1)!!] exp(eta l/a) <=2^(-l).

The remaining squared norm is bounded by

 pi^(-2) sum_(l>=0) (2l+1)(1+l/pi)^(2s)4^(-l).

This convergent polynomial-geometric sum plus the preceding displayed constant is a fully specified bound S_(s,eta)^2 on ||Q||_(s,eta,a)^2. It is huge but finite and independent of a. There is no unidentified inverse or discarded transition band. The factorial bound is a direct integral bound for log(l!), and l=0 is covered separately.

## 2. Multiplication in the full weighted Hilbert norm

In the unweighted orthonormal Legendre coefficient basis, multiplication by P_j is the symmetric nonnegative matrix

 M_(ls)=C_(js)^l sqrt((2s+1)/(2l+1)).

Its L2 operator norm is at most one because |P_j|<=1. The positive Gaunt formula and detailed balance are proved in C009. Its entries vanish unless |l-s|<=j. With d_l=(1+l/a)^s0 exp(eta l/a), bandwidth implies d_l/d_s<=exp(eta j/a)(1+j/a)^s0. Entrywise domination and positivity therefore give

 ||P_j v||_(s0,eta,a) <= exp(eta j/a)(1+j/a)^s0 ||v||_(s0,eta,a). (2)

Proof: apply |DMD^-1 v|<=K M|v| componentwise and then the unweighted L2 contraction. It is not enough to assert bandwidth alone for a matrix with signs; positivity supplies the missing step. For multiplication by h use the coefficient triangle inequality. Since J/a<=4/sqrt(a), these factors are uniformly bounded for all sufficiently large a. Products h^q cost at most a fixed factor times rho^q.

## 3. Outgoing radial transfer and the incident-seed issue

Put M_l(r)=|r h_l^(1)(r)|^2. Its exact positive polynomial in r^-2 has degrees 0 through l. Hence

 -(l+1)/r <= Re[h_l'(r)/h_l(r)] <=-1/r.

The spherical Bessel Wronskian gives

 Im[h_l'(r)/h_l(r)]=1/(r^2 |h_l(r)|^2)<=1.

For |r-a|<=1 and a>=pi these yield

 |h_l(r)/h_l(a)|<=exp(2(l+1)/a),
 |partial_r^d h_l(r)/h_l(a)|<=C_d(1+l/a)^d exp(2(l+1)/a). (3)

For d=0,1 this follows directly. Higher fixed d follow inductively by differentiating h_l''=-2r^-1 h_l'-(1-l(l+1)/r^2)h_l; each derivative of a coefficient adds a bounded inverse-radius factor and at most the corresponding power of 1+l/a. Thus an outgoing trace v has, on this collar,

 ||partial_r^d W(r)||_(s,eta,a)<=C'_d ||v||_(s+d,eta+2,a). (4)

At r=a there is no exponential loss. For r>=a the same argument gives convergence on every compact exterior annulus and the outgoing solution; smooth continuation from the collar covers the full graph exterior. A claim about the exact singular set deep inside r<a-1 is unnecessary.

The incident seed must not be treated as outgoing. It can be handled WITHOUT estimating incident and scattered parts separately. In each degree the actual U0 is the radial solution with U0_l(a)=0 and U0_l'(a)=Q_l. Write U0_l(r)=Q_l u_l(r), with u_l(a)=0,u_l'(a)=1. Let mu=1+l/a. For a>=pi on the collar, the first-order system for (mu u_l,u_l') has matrix norm at most 4mu (use r>=a-1, a/(a-1)<3/2). Gronwall gives |u_l|+|u_l'|<=2 exp(4mu); differentiating the radial ODE gives

 |partial_r^d u_l(r)|<=C_d mu^d exp(4mu)

for every fixed d. Consequently the complete U0 satisfies the analogue of (4) with eta+4 and the full source Q in place of v. This is a Cauchy initial-value calculation for the KNOWN sphere solution, not continuation of an unknown opponent field through solid. It also proves full collar convergence for the total seed. At r=a the radial-ODE recurrence gives derivative bounds without an exponential loss.

## 4. Full Taylor fields and finite losses

Fix, for example, all source norms S_(s,eta) with 0<=s<=24 and 0<=eta<=20; these are finite by section 1. Equations (2), the radial diagonal bounds at a, and the seed radial recurrence imply by induction that every g_m, m<=4, obeys

 ||g_m||_(s,eta,a)<=C_(m,s,eta) rho^m

whenever the displayed finite budget includes the required at most m extra radial powers. For definiteness in using this estimate below, only s<=12 and eta<=4 are needed at the traces; source s<=24,eta<=20 safely dominates every resulting loss. Constants are obtained by the finite recursion defining g_m, the factors in (2), the finitely many radial-ODE coefficient bounds in (3), and S_(s,eta). No convergence of an infinite Taylor series in h is required.

Using (4), for m=1,...,4 and 0<=d<=7-m,

 sup_(|r-a|<=1) ||partial_r^d W_m(r)||_(1,0,a) <= C_m rho^m. (5)

For m=0 the seed estimate gives the same bound with rho^0=1 and d<=7. All angular and radial derivatives needed below exist by the exponential norm and smooth series convergence. The full high-l remainder is included in (5).

## 5. Moving-radius evaluation: the essential trace step

A supremum of L2 norms on concentric spheres alone does not automatically bound a variable-radius trace. The following elementary estimate fills that gap. For any C1 scalar function v(r) on I=[a-1,a+1],

 sup_I |v|^2 <= integral_I |v|^2 dr+4 integral_I |v'|^2 dr.

It follows by comparing v(r) to v(t), Cauchy-Schwarz on their difference, and averaging t. Apply it at each omega to v(r,omega), and also to its spherical gradient and radial derivatives, then integrate omega. For any f with |f|<=1/2 and ||grad_S f||/a<=C0 rho, the chain rule gives

 ||v(a+t f(omega),omega)||_(H1_scaled(S2))
 <= C(1+C0 rho) max_(q=0,1,2) sup_(r in I)
       ||partial_r^q v(r,.)||_(H1_scaled(S2)), 0<=t<=1. (6)

Here H1_scaled has gradient divided by a. Two radial derivatives, rather than one, are allowed to control the radial derivative appearing in the chain rule. This costs no power of a. The graph h satisfies the hypotheses since |h|<=rho<=4/a and even the coarse bound ||grad_S P_j||<=j(j+1)/2 gives ||grad_S h||/a<=C0 rho for J^2/a bounded. Poles cause no exception; these are intrinsic derivatives.

## 6. Exact cancellation of orders zero through four

Taylor-expand each W_m in radius through order 4-m with the integral remainder. The sum of polynomial terms vanishes exactly at the graph: at homogeneous order n<=4 its coefficient is

 g_n+sum_(q=1)^n h^q/q! partial_r^q W_(n-q)(a)=0,

and U0(a)=0 at order zero. Therefore the complete boundary error is exactly

 E_h=sum_(m=0)^4 h^(5-m)/(4-m)!
       integral_0^1 (1-t)^(4-m) partial_r^(5-m)W_m(a+t h,omega) dt. (7)

Using (5) and (6) bounds the scaled H1 norm of each radial derivative composed with the graph by C rho^m. Multiplying by h^q, q=5-m, costs at most C rho^q in this norm: the Leibniz derivative contributes q rho^(q-1)||grad_S h||/a<=Cq rho^q. Thus ||E_h||_(H1_scaled(S2))<=C rho^5.

The graph surface has area element (a+h)^2 sqrt(1+|grad_S h|^2/(a+h)^2), comparable to a^2, and its inverse metric is bounded by C a^-2 times the spherical metric. Hence the physical H1 surface norm is at most C a times the scaled angular norm. This proves (1).

## 7. Actual outgoing correction and low-output consequence

The actual error w=U_actual-U_app is outgoing on the entire own exterior, with trace -E_h. This is legitimate also for negative h: the explicitly constructed comparison fields converge down to a-1, below the entire graph. For these radial graphs beta=x.nu is comparable to a and |x| is comparable to a. The multiplier identity proved in B004 section 1 gives

 ||partial_n w||_(L2 Gamma)<=C ||E_h||_(H1 Gamma).

The full Green farfield representation, followed by Cauchy-Schwarz and boundary area O(a^2), bounds each fixed low farfield coefficient by C a ||E_h||_(H1 Gamma). Thus the complete-field contribution to G=(H0,a(H1+3H0)) is at most

 C5 a^3 rho^5.                                      (8)

No assertion that the full farfield residual is small follows: (8) compares the actual field to its four Taylor fields, not the inner actual field to the outer sphere in every mode.

## Costs, dependencies, and status

Source: exactly Q from the coefficient-one plane, with all degrees and the uniform majorant in section 1. Domain: complete own exterior and explicit collar r>=a-1; no unknown field is evaluated in an opponent's solid. Rank: supplied separately by C008/A006, and not used to prove (1). Tail: infinite factorial source tail, weighted full multiplication and radial estimates, not finite Gaunt paths. Geometry: K_four_C(a) from C009 after selecting a once; not B003's coefficient ball.

This reconstruction supplies the whole-wall estimate conditional only on standard classical exterior well-posedness and the displayed identities, not on a guessed shape inverse. Combined with A006's low jets and Brouwer argument it is an AUTHOR candidate for exact finite degree-one feasibility. A root-frozen integrated proof and independent nonauthor checks remain pending. The first open mathematical arrow for the MAIN task remains feasibility for larger N in ONE unchanged protected compact family; a degree-one root supplies no such conclusion.

Reproduction is analytic: finite Gaunt factorials, the exact Hankel positive polynomial, ODE differentiation, the scalar trace inequality, and a fourth-order Taylor formula with integral remainder. No floating scattering or numerical certificate is used.
