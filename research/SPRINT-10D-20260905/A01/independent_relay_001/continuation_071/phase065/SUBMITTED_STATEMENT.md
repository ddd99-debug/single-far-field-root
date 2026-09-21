# Actual full-trace correction, an inner-Cauchy barrier, and its finite physical control test

This is a scoped construction/control result, not the original full-class uniqueness theorem or a counterpair. Fix the original k>0 and unit d FIRST, with coefficient-one p(x)=exp(ik x·d). Choose orthonormal coordinates with third axis d. Only scattered fields are outgoing. All obstacles mentioned below have their whole sound-soft boundary conditions, and all fields are actual unique exterior responses.

Use the old dimensionless annular design b_e(n)=2+e P2(n3)+e²H4(n), where P2=(3n3²−1)/2 and H4=n1^4−6n1²n2²+n2^4. Its complete xy eigenvalue is lambda_e, exactly double for small positive e. Let L=sqrt(lambda_e)/k, A=B_L(0), B0={rn:0<=r<L b_e(n)}. The old complete spectral proof is supplied as a dependency, not counted anew. For a common obstacle C disjoint from B0, set u=U_(A union C), T=u|Gamma, Gamma=boundary B0, and F=||T||²/2. Norms of target traces below are physical surface L2 norms. The unitary pullback from a normal graph f is Z(f)=sqrt(j_f)u(x+f(x)nu(x)), where j_f is its full area Jacobian.

## A. A genuine finite full-residual contraction, with two different constraint choices

Choose a sufficiently large but FINITE integer n and R=(pi/4+pi n)/k. Put four ball centers p_(tau,s)=(tau 3R,0,s R), tau,s in{+1,−1}, and give all balls the same sufficiently small positive radius b. Write their union C_b. First choose R; then choose e>0 sufficiently small and b>0 sufficiently small. These are actual positive geometries. The complete field includes all A/four-ball interactions.

On Gamma put a=partial_nu u+H T/2, q=Re(conjugate(T)a), and q_o=(q−q composed with horizontal reflection)/2. Here H=div_Gamma nu. Then D=||q_o||²>0. The proof includes the complete-field interval certificate at the spherical limit: q(north)−q(south) lies strictly between−1.081 and−1.080 in dimensionless units, and its rigorous all-mode tail. Continuity transfers strict nonvanishing to these positive e,b, without identifying their fields with the limiting sphere field.

One may use r=−q_o. One may instead use r=−q_o+delta r_b, where r_b(n)=n1+sqrt(2)n2, delta is any sufficiently small nonzero real number, and angular functions on Gamma are understood by radial parametrization. In both cases Re<T,a r>=−D. In the second case ||a r||²=||a q_o||²+delta²||a r_b||². The second direction breaks the old half-turn at first order; no claim of a trivial full symmetry group is needed.

There exist TWO real smooth normal-graph paths f_s(t), f_d(t), with f(0)=0 and f'(0)=r:

* f_s keeps target area EXACTLY equal to area(Gamma) and keeps the COMPLETE shell eigenvalue at k² with multiplicity exactly2, with a positive full complementary gap;
* f_d keeps the same area but imposes NO spectral constraint. Its true E,N(E),Q, if evaluated, are those of its current geometry; no nonzero-E theorem is used on this path.

Each path has an actual finite interval and constants C_f,K,t_legal>0 on which ||f(t)||_C2<=C_f t and ||Z(f(t))−T−t a r||_L2<=K t². Their construction and bounds are specified in the proof through a full constraint Jacobian, its inverse, second derivative bounds, the actual field collar, and the full spectral gap. They are not an assumed nonlinear inverse for T.

Let N=||T||, V=||a r||², and choose

 t_* = min{t_legal, D/V, D/(4 N K)} >0,

with the last restriction omitted if K=0 and with t_legal decreased as in the proof. At t=t_* the COMPLETE linear and actual nonlinear residuals satisfy

 ||T+t a r||² <= N²−D t,
 ||Z(f(t))|| <= N−D t/(4N) < N.

Thus a definite eta=1−D t_*/(4N²)<1 and a finite legal correction magnitude C_f t_* are obtained from the ACTUAL full residual. The constants may be chosen uniformly on a compact positive e,b parameter rectangle contained in the proven neighborhood. They are not asserted uniform as the doublet/singlet gap collapses at e=0. Area is fixed, A/C are unchanged, all separations remain positive, and M=int_(B(t)\closure A)|u|² stays in a positive finite interval. No near-root or iterative convergence neighborhood is claimed.

## B. A target-only nonlinear barrier beyond retained target symmetry

There are a sufficiently small C4 neighborhood U of the round target sphere of radius2L (with L sufficiently close to sqrt(lambda_*)/k), a fixed open ball K compactly contained in every shell, and a constant C0 independent of u,C, such that the following holds for EVERY smooth target B in U. No symmetry or isospectrality of B is assumed. For every smooth homogeneous field u on its closed shell with u|boundary A=0, define the TWO complex actual inner normal moments

 ell_i(u)=int_boundaryA n_i partial_nuA u dS, i=1,2,
 sigma_K(u)=min_theta ||Im(exp(−i theta)u)||_L2(K).

Then

 sigma_K(u) <= C0( ||u|boundaryB||_L2 + |ell(u)|_C2 ).       (B1)

The proof uses the COMPLETE three-dimensional nearby spectral cluster, the uniformly gapped complement, and the rank-two inner-moment map on that cluster. It does not treat all three nearby eigenvalues as equal to k². In particular, if C is ANY fixed original-admissible common obstacle separated from all these targets, invariant under the half-turn about d, then its ACTUAL unit-plane u has ell(u)=0 and sigma_K(u)>0. Consequently

 ||T|| >= sigma_K(u)/C0 >0                                (B2)

for all such target deformations, including arbitrary symmetry-breaking and variable-spectrum paths in U. This obstruction applies to nonlinear target paths and their higher-order terms, not merely to one linearized range. It is not a full-class uniqueness theorem and imposes no constraint on paths leaving U or changing the actual common response.

## C. An exact real physical control of the obstructing moments

For the four finite balls in A, replace their radii by b(1+tau alpha_s) and their centers by (tau 3R,beta_s,s R). The FOUR controls (alpha_+,alpha_−,beta_+,beta_−) are real. For a fixed small parameter box and small positive b the balls stay positive, mutually separated, and disjoint from every target in U; all required exteriors remain connected. Let H_b(alpha,beta)=ell(U_(A union C_(alpha,beta))).

H_b(0)=0 and the actual real derivative R4->C2 is invertible for every sufficiently small positive b. More precisely H_b/b has a C2 limit on a fixed parameter neighborhood, whose derivative at0 is an invertible real matrix. There are constants delta0,c0,C1>0, depending on the fixed physical A,R but not small b, such that every h in C2 with |h|<c0 b is EXACTLY realized as H_b(alpha,beta)=h by unique sufficiently small real controls, with |(alpha,beta)|<=C1 |h|/b. This is a finite nonlinear inverse for TWO complex necessary moments ONLY, not for T.

The complete background-Green layer system proves this with its actual differentiated remainder. At the symmetric base the cross blocks vanish, and with U_s=U_A(3R,0,sR), H_R=h_1(k sqrt(10)R)/h_1(kL), the leading blocks are

 partial_alpha_s ell_1 = −8pi b (3/sqrt(10)) H_R U_s+O(b²),
 partial_beta_s ell_2 = −8pi b H_R U_s/(sqrt(10)R)+O(b²).

The two real phases U_+,U_− are independent for the chosen sufficiently large R, since U_s=exp(i s kR)+O(1/R) and sin(2kR)=1. No free complex boundary load has been used. The actual shape derivative has boundary0 on A and −rho partial_nu u on EVERY controlled C wall.

## D. Executed amplitude/cumulative limitation of this repair

On that fixed real parameter box, full-background estimates give ||u−U_A||_L2(K)+|ell(u)|<=C2 b, uniformly. Hence, after choosing b sufficiently small, (B1) yields a uniform positive lower bound on the ACTUAL full T for EVERY B in U and EVERY such four-ball control, even though C's half-turn can be broken and H_b is locally onto. The moment range has radius of order b, whereas a zero T in U requires sigma_K(u)<=C0|ell(u)| with sigma_K(u) bounded away from0. The exact small moment inverse therefore does not supply the required finite amplitude or the whole-wall correction.

For ANY actual smooth C-motion with A fixed and all targets in U, ending at T=0, put u0=U_(A union C_b), sigma0=sigma_K(u0)>0 and w_s=partial_s u_s. Whenever the integral exists in the indicated norms, a necessary accumulated RESPONSE cost is

 int ( ||w_s||_L2(K)+C0 |ell(w_s)| ) ds >= sigma0.          (D1)

Every w_s is the full outgoing old-boundary response, not an arbitrary source. Under an independently established uniform local response bound of this integrand by L0||rho_s||_C3, this implies physical shape cost at least sigma0/L0; that bound is proved for the finite ball parameter box used here, not assumed for arbitrary moving geometries. There is no extrapolation of the local inverse beyond its legal box and no global nonattainment claim.

The actual contraction in A can be partitioned into finitely many steps with the same positive geometry and finite C2 path cost. It cannot be iterated within the class of D to T=0. Leaving this precise neighborhood/control regime, or a different finite full-wall correction, remains open. Fixed area alone gives no higher-order compactness. No infinite component limit, C2-to-C-infinity promotion, diagonal endpoint or auxiliary incidence is used.

## Scope

The original full-class same-unit-plane alternative is UNRESOLVED. The new content is an actual finite full-trace contraction with legal nonlinear control, followed through to a complete-cluster actual-direction barrier and a genuine finite physical repair test whose amplitude is insufficient in its proved regime. Classical spectral/shape/Green facts and the old annular design are dependencies. Formalization NOT_RUN. A scoped fresh verdict is not original completion.
