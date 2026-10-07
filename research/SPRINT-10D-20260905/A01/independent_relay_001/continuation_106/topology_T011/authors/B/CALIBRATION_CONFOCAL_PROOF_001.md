# Complete B author derivation: actual confocal response and its obstruction

AUTHOR_RESEARCH; no independent review or verification service has accepted these bytes. The main diagnostic statement is last. No original target is replaced by this construction subclass.

## 1. Frozen physical problem and legitimate complete devices

Keep the original k>0,d and p_d=exp(ik d·x), with coefficient one. The only normalization is x=Oy/k, Oe3=d. Hence in y coordinates k=1 and p=exp(i z). Composition with this real similarity later restores the exact original data. No rescaling of field amplitude or phase is used.

Fix c>0 and use prolate coordinates

    rho=c sqrt((xi²-1)(1-eta²)), z=c xi eta,
    xi>1, -1<=eta<=1, phi modulo 2pi.

The full material D_s, s>1, is the ellipsoid

    rho²/[c²(s²-1)]+z²/(c²s²)<1.

A nonsingular real diagonal linear map takes the open unit ball to D_s and its sphere to the entire boundary. The same radial map gives a path to infinity from every exterior point. Thus D_s is ball-like, simply connected, has connected whole boundary, and has connected whole exterior. The apparent coordinate degeneracy at eta=±1 is only a chart degeneracy: both pole caps are ordinary analytic points of the ellipsoid and are included in the zero wall. No material component, port, neck, cap, or fluid cavity is omitted.

If 1<s<t, each positive semiaxis strictly increases, so closure(D_s) is a compact subset of D_t. The boundaries share no point. The common unbounded exterior is G_t. The shell s<xi<t is actual fluid for D_s only; U_t will never be evaluated there. This geometry is distinct from the aligned Gaussian annular-web family assigned to A.

## 2. Physical PDE facts used, with their precise role

The actual sound-soft solution is U_s=p+v_s with (Delta+1)U_s=0 in G_s, U_s=0 on the complete wall, and v_s outgoing. We use ordinary local smooth boundary regularity for this analytic ellipsoid. The assertions below concern these actual solutions; no hypothetical matched base field is assumed.

Exterior uniqueness and the implication from equal complete far fields to equal fields on a connected common exterior are used in precisely the following scope: outgoing Helmholtz functions exterior to a bounded smooth obstacle, with zero whole-wall trace for uniqueness, or zero far-field difference for comparison. A direct proof is as follows. Outside a containing sphere the outgoing expansion contains every spherical harmonic h_l^(1)(r)Y_lm. Its imaginary radial flux is a positive constant times the sum of squares of the complete far-field coefficients. Green's identity and zero wall values make that flux zero in the uniqueness case. Zero far field makes the coefficients zero directly in the comparison case. The outgoing function is therefore zero outside the sphere and analytic continuation propagates zero in each connected actual exterior under consideration. These are also reproduced in the fully read C033 source, but no C033 verdict is a premise.

The exterior Dirichlet solutions in the physical task exist for each fixed smooth D_s. For completeness, one can truncate at a containing sphere and impose its complete outgoing DtN on the scattered field. In harmonic degree l this operator has multiplier h_l'(L)/h_l(L), with nonzero denominator by the real j_l,y_l Wronskian. Its leading multiplier is -(l+1)/L. The variational form is coercive after an L² shift modulo compact terms; the zero kernel follows from the preceding flux proof, and the Fredholm alternative gives the fixed-domain solution. This statement is not a uniform estimate as c,s vary and excludes no interior eigenvalue. No new bound on that inverse is used in the mechanism test.

Rotating about e3 preserves D_s and p. The rotated actual solution has the same incident field, wall trace and radiation condition, so uniqueness implies exact rotational invariance. Thus every m≠0 coefficient of this actual solution vanishes. This is a proved invariant subproblem; no nonaxisymmetric residual is removed by an averaging operation. Section 7 also describes the full operator on arbitrary m loads.

## 3. Complete angular spectrum and nonzero endpoint values

In the axial subspace use L²(-1,1;d eta) and

    A_c S=-[(1-eta²)S']'+c² eta² S,

with the regular sphere endpoint condition. This is the restriction of -Delta_S²+c² eta² to rotation-invariant functions. Let S_n be a complete real orthonormal eigenbasis, ordered by eigenvalues lambda_n, n=0,1,... .

Here are the needed spectral details, so there is no assumed simple shell spectrum. For c=0, normalized Legendre polynomials form the complete orthonormal eigenbasis with eigenvalues n(n+1); polynomial density proves completeness. Multiplication by c² eta² is a bounded, real, nonnegative self-adjoint perturbation, bounded above by c². The diagonal inverse of 1+A_0 is compact because its eigenvalues tend to zero. The resolvent identity then makes (1+A_c)^-1 compact as well. Positivity gives invertibility, and the compact self-adjoint spectral theorem supplies the displayed complete basis. Equivalently, that theorem follows here by successive maximum/minimum Rayleigh choices for the compact inverse and exhaustion of its orthogonal complement. The variational eigenvalue comparison gives

    n(n+1) <= lambda_n <= n(n+1)+c².                    (3.1)

Each eigenfunction is smooth up to the poles. This can be seen directly in the Legendre basis: multiplication by eta² has only shifts by 0,±2 with bounded coefficients. From (1+A_0)S=(1+lambda-c² eta²)S, repeated weighted-sequence bootstrapping gives arbitrarily rapid polynomial coefficient decay, hence all eta derivatives converge up to ±1. The equivalent elliptic regularity on S² gives the same fact.

Every nonzero regular eigenfunction satisfies

    S_n(1) != 0 and S_n(-1) != 0.                     (3.2)

To prove the first assertion, suppose S(1)=0. Integrate

    [(1-eta²)S']'=(c² eta²-lambda)S

from eta to 1, using bounded S' at 1. For eta close to 1 and M_eta=sup_[eta,1]|S|,

    |S'(eta)| <= C M_eta/(1+eta) <= C M_eta.

Integrating once more from eta to 1 yields M_eta<=C(1-eta)M_eta. On a short interval this forces M_eta=0; ordinary ODE uniqueness on (-1,1) forces S=0, contradiction. The other endpoint is identical. The angular Wronskian (1-eta²)(S T'-S'T) is constant for two solutions at the same eigenvalue and tends to zero at 1. Together with (3.2) this proves the regular axial eigenvalue is simple. This is a conclusion for this particular one-dimensional operator, not an assumption about three-dimensional shell eigenvalues. Reflection eta->-eta consequently gives definite parity, though the argument below does not require labeling the parity by n.

## 4. The actual unit plane excites every angular degree

Define its exact projections, with no adjustable incident coefficient,

    P_n(xi)=integral_-1^1 exp(i c xi eta) S_n(eta) d eta.       (4.1)

For every fixed xi, orthonormal completeness gives the full L² expansion p=sum_n P_n(xi)S_n(eta). Since the integrand is entire in xi, P_n is entire. Integration by parts twice, with the regular endpoint terms (1-eta²)S_n' zero, gives

    [(xi²-1)P_n']'+(c² xi²-lambda_n)P_n=0.             (4.2)

In detail, moving A_c from S_n onto exp(i c xi eta) yields

    lambda_n P_n = 2xi P_n' + c² xi² P_n +(xi²-1)P_n''.

There is no physical source created by this projection. It is only the exact coefficient of the original plane in a complete basis.

There are two independent checks that P_n is nonzero. If it were identically zero, its derivatives at xi=0 would make S_n orthogonal to every polynomial, impossible. More decisively for radiation, integration by parts in eta gives, for each fixed n,

    P_n(xi)=[S_n(1)e^(icxi)-S_n(-1)e^(-icxi)]/(icxi)
               +O_n(xi^-2),  xi->+infinity.          (4.3)

The remainder follows by a second integration by parts since S_n is C². By (3.2), both oscillatory coefficients are nonzero. In particular the incoming radial amplitude

    a_n^-=-S_n(-1)/(ic)                               (4.4)

is nonzero in EVERY degree. This is the fixed-plane input that a finite-mode construction loses. The estimate (4.3) is for each fixed n; no uniform n asymptotic or exchange of the far-field limit with the infinite incident expansion is assumed.

## 5. Complete outgoing radial response, including resonances

Put q(xi)=xi²-1. For each n, let H_n be the outgoing solution of

    (q H_n')'+(c² xi²-lambda_n)H_n=0,
    H_n(xi)=e^(icxi)/xi+O_n(xi^-2).                   (5.1)

One construction avoids any special-function denominator assumption. Set v=sqrt(q)H_n. Then

    v''+[c²+V_n(xi)]v=0,
    V_n=(c²-lambda_n)/q+1/q².

For sufficiently large X, integral_X^infinity |V_n|/c<1. The Volterra equation

    v(xi)=e^(icxi)-integral_xi^infinity
                 sin(c(t-xi)) V_n(t)v(t)/c dt

is a contraction on bounded continuous functions there. Differentiation supplies the outgoing derivative asymptotic. Ordinary ODE continuation defines H_n on all xi>1. The conjugate is incoming. Their Wronskian is nonzero, because the conserved flux is

    q Im(conj(H_n) H_n')=c>0.                         (5.2)

It follows at once that H_n(s) is NEVER zero at a real s>1. This does not require k² to avoid an interior Dirichlet eigenvalue. H_n and conj(H_n) are a basis of radial solutions on xi>1. Comparing (4.3) to their normalized asymptotics gives the exact identity

    P_n=a_n^+ H_n+a_n^- conj(H_n),
    a_n^+=S_n(1)/(ic), a_n^-=-S_n(-1)/(ic).           (5.3)

Project the ACTUAL U_s on S_n. Its incident projection is (4.1). The scattered projection satisfies the same radial ODE and is outgoing, hence is a multiple of H_n. To justify this last point in physical coordinates, r=c sqrt(xi²+eta²-1)=cxi+O(xi^-1) uniformly in eta; the usual smooth outgoing expansion and its first derivatives on a containing sphere therefore imply the projected outgoing radial condition. It excludes the incoming solution conj(H_n). The complete zero trace at xi=s determines the multiplier uniquely:

    u_n^s(xi):=(U_s)_n(xi)
       =P_n(xi)-P_n(s)H_n(xi)/H_n(s)
       =a_n^- [conj(H_n(xi))
                   -conj(H_n(s))H_n(xi)/H_n(s)].     (5.4)

The coefficient a_n^- is nonzero. Thus u_n^s is not the zero radial solution, for any n. This conclusion holds even if an individual regular coefficient P_n(s) vanishes and at every interior resonance. No comparison-shell kernel has been divided out.

The outgoing/incoming total-field reflection ratio in this channel is exactly

    R_n(s)=-conj(H_n(s))/H_n(s), |R_n(s)|=1.          (5.5)

For any continuous choice of its phase on a real parameter interval,

    d arg R_n(s)/ds=-2c/[(s²-1)|H_n(s)|²]<0.         (5.6)

This follows by differentiating the quotient and applying (5.2). The nonzero incoming amplitudes in (4.4) are prescribed by the unit plane. The real parameter s changes all these actual phases together. They are not independently assignable complex controls. No bound uniform in n or in changing c is asserted by (5.6).

## 6. All-mode retention and physical weights

The representation (5.4) describes the angular projections of an existing smooth actual solution, so reconstruction by the complete angular basis is exact. More explicitly, on any fixed compact xi interval I subset [s,infinity), smoothness gives finite

    M_q(I)=sup_(xi in I) ||(1+A_c)^q U_s(xi,.)||_L²

for every nonnegative integer q. Parseval yields the complete bound

    sup_I sum_(n>N)|u_n^s(xi)|²
        <=(1+lambda_(N+1))^(-2q) M_q(I)².            (6.1)

The same argument applies to fixed xi derivatives, and after increasing q to angular derivatives. This records genuine complete-field convergence. These are fixed-device constants, not computed uniform realization estimates over a nonseparable geometry family. The exclusion below needs only individual exact projections and completeness, so it does not infer a root from small tails.

The scale factors give the exact full physical surface measure and outward material normal at xi=s:

    dS=c² sqrt((s²-eta²)(s²-1)) d eta d phi,
    partial_n=sqrt(s²-1)/(c sqrt(s²-eta²)) partial_xi,
    dS partial_n=c(s²-1) partial_xi d eta d phi.       (6.2)

At poles these formulas are interpreted by the smooth surface chart limit. They ensure that no area factor or real normal condition is replaced by a coordinate derivative without its weight. The radial energy below is also obtained by angular projection of the full PDE with these correct metric factors.

## 7. Full device operator, arbitrary azimuthal loads, and exact feedback

For clarity the complete device response can be specified beyond its axial incident subspace. Let Psi_nm(eta,phi) be a complete orthonormal eigenbasis of -Delta_S²+c² eta² with fixed azimuth m, n>=|m|, eigenvalue lambda_nm. Separation gives the radial equation

    (q H_nm')'+[c²xi²-lambda_nm-m²/q]H_nm=0.          (7.1)

The same Volterra construction has potential

    V_nm=(c²-lambda_nm)/q+(1-m²)/q²,

and the same conserved outgoing flux c. Hence H_nm(s)!=0 for every real s>1 and every n,m. If f is a complete smooth boundary load and f_nm are its coefficients in d eta d phi, its actual outgoing Dirichlet correction is characterized by

    (S_Ds[f])_nm(xi)=-f_nm H_nm(xi)/H_nm(s).          (7.2)

This is an equality of the complete actual projections. The usual energy trace extension gives the corresponding relation for H^(1/2) loads. Its physical normal response includes the multiplication factor in (6.2); the coordinate radial multiplier alone is not the unweighted physical DtN. All m, both signs of m, all poles and all degrees are retained. The original p has only m=0 by the proved symmetry, not by deleting loads after solving.

For the original plane, f=p|xi=s, so (7.2) is precisely (5.4) with the exact coefficients (4.1). There are no artificial ports for this complete ellipsoid. If one inserts an outer sphere, the total field obeys the exact inhomogeneous condition

    (partial_r-Lambda_out)U_s=(partial_r-Lambda_out)p.

Only v_s is outgoing; the source on the right is not removed.

Now let w be any outgoing Helmholtz solution on the ENTIRE actual exterior G_s, with its full trace on xi=s. Then -w itself is the outgoing solution with boundary trace -w. By exterior uniqueness,

    S_Ds[w]=-w on G_s.                               (7.3)

It follows exactly, with the same coefficient-one p,

    p+w+S_Ds[p+w]=p+S_Ds[p]=U_s[p].                  (7.4)

This proves that an outgoing central field whose singularities all lie inside the complete material is not an independent feedback variable after the whole wall is imposed. On any nonzero outgoing-data norm for which the trace/reconstruction is defined, that cancellation has norm one, not an arbitrarily small remote-return gain.

This does NOT contradict C095's remote-only construction. In that construction S_C acts on the exterior of remote tori alone; w has a central singularity or excluded central material in that exterior, so -w is not a source-free solution throughout G_C. It is a legitimate load near the remote walls, but not the global homogeneous competitor needed for (7.3). The exact difference in domain is essential. For a whole connected device containing the central material, G_D is a subset of the true domain of w and (7.3) does apply. No extension through solid has been used.

## 8. Source-specific high-degree impossibility of a second confocal wall

Suppose the actual U_s vanishes on the full xi=t surface, t>s. Every exact angular projection u_n^s then has zero endpoints at s and t and solves its radial ODE throughout the REAL fluid shell. Multiplication by its complex conjugate, integration by parts, and the two zero endpoint traces give

    integral_s^t [(xi²-1)|(u_n^s)'|²
                    +(lambda_n-c²xi²)|u_n^s|²] d xi=0.       (8.1)

Fix the finite physical parameters c,s,t FIRST. Choose any integer n with

    n(n+1)>c²t².                                    (8.2)

Such n always exists. By (3.1) the second coefficient in (8.1) is strictly positive throughout [s,t], and the first one is positive. Hence u_n^s=0 on that interval. ODE uniqueness then gives the zero solution everywhere on xi>1. This contradicts the fixed nonzero incoming amplitude a_n^- in (4.4)-(5.4).

Thus the source-specific entire two-wall system fails, however finitely many lower phases or shell resonances are tuned. In fact the same contradiction applies to every degree satisfying (8.2). This is not a finite-spectrum approximation and does not assume the full shell has a simple eigenvalue. It derives the exact obstruction from the complete plane's infinitely many nonzero incoming channels.

Equivalently, if all the reflection phases R_n(s),R_n(t) agreed, then (5.4) would give a second zero endpoint in every channel. The high-degree energy test proves that this cannot happen. The real phase compatibility and the infinite tail are therefore tested together rather than imposed separately.

## 9. Applicability, failed extension, and reproducibility

No mature CB/SC endpoint pair or all-class uniqueness theorem follows. Confocal separation is a substantive extra hypothesis. At a nonconfocal radial graph xi=t+h(eta,phi), evaluation of (5.4) at the varying xi mixes every degree and azimuth. A zero value of the total sum at that graph does not imply u_n(t)=0 for individual n. Equation (8.1) with zero endpoints then lacks its second zero endpoint. This is the FIRST unsupported extension. Positive radial/angular energy in isolated high degrees cannot be retained by merely projecting a geometry-changed equation and ignoring coupling.

Countertest: regular spherical Helmholtz waves can have two spherical zero walls for special non-plane incidences (e.g. j0(r), whose two successive positive zeros enclose a shell). Thus two zero walls plus positive high spectral values alone do not give a general contradiction. The incident field may excite only low resonant channels. Here (4.4), derived from the actual unit plane, prevents precisely that escape. This toy example does not satisfy the original unit-plane incidence and is not an original counterpair.

For (7.3), dropping the assumption that w solves Helmholtz throughout G_D also invalidates the conclusion. A point-source outgoing fundamental solution with its source in G_D has a nonzero delta source there, while S_D[w] is source-free in G_D; they cannot be negatives. This explains why remote-only illumination is not excluded.

Reproduction needs no floating scattering, scanning, optimization, interval sweep, or model call. Check the coordinates and surface weights, the angular projection integration by parts, the endpoint nonvanishing argument, the Volterra/flux identities, and the finite-interval energy identity in that order. Fix arbitrary finite c,s,t and then pick an integer satisfying (8.2). Do not truncate the physical problem at that integer: it supplies one exact impossible projection from the complete system.

Public background: Gonzalez, Lavia and Blanc, arXiv:1603.00499v3, *A Computational Method to Calculate the Exact Solution for Acoustic Scattering by Fluid Spheroids*, Section 2, equations (1)-(3), supplies the standard prolate-coordinate and separated-wave background. The whole public PDF and extracted text are LOCAL_ONLY under this author directory; its relevant derivation was read. It is not a carrying uniqueness theorem (theorem_id: none). Its main setting is penetrable fluids; Section 4's numerical low-density Dirichlet comparisons are not exact evidence here. No theorem or numerical limit from that paper is assumed: (4.1)-(8.1) independently derive the sound-soft result with complete modes.

## 10. Scoped diagnostic theorem

### statement

Fix the original k>0 and d in S² and p_d(x)=exp(ik d·x) with coefficient one. Choose Oe3=d and x=Oy/k. For any fixed finite c>0 let D_s, s>1, be the whole solid prolate spheroid rho²/[c²(s²-1)]+z²/(c²s²)<1, transformed to physical coordinates by k^-1 O. The actual original-plane sound-soft far-field map s->f_s is injective. In particular no finite distinct s,t with this same c and center gives an original-plane same-data pair. Every D_s is in both the required CB and ball-like SC construction subclasses, and distinct members have no shared boundary point. The conclusion includes every physical wall, all angular modes, full complex data, and all interior or comparison-shell resonances.

Separately, if D is any bounded smooth complete device with connected exterior and w is outgoing Helmholtz on its entire actual exterior, its actual whole-wall outgoing correction satisfies S_D[w]=-w, so p+w+S_D[p+w]=U_D[p]. This exact feedback identity does not assert general obstacle uniqueness.

### proof

Order distinct s,t as s<t. Equal complete far fields imply U_s=U_t in G_t by Section 2. Taking the exterior limit to its entire xi=t wall gives U_s=0 there. Only U_s is used in the shell. Sections 3-8 contradict this second zero wall using one of the infinitely many fixed-plane excited high degrees, with no simple shell-spectrum hypothesis. Section 1 proves the full topology and restores the exact original k,d and coefficient-one plane. The feedback assertion is (7.3)-(7.4), proved by actual exterior uniqueness. The scope limitation and first unsupported extension are in Section 9.
