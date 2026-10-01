# Complete A1 calculation and physical counterattack

This proves the author claims in CLAIM.md. It does not prove either original alternative. All normals on material walls point into the fluid. Only scattered and differentiated fields are outgoing.

## 1. Carrying reduction and the correct integration domain

The exact C084 Part II proof was read in full, including Lemmas1-7 and the appended B4 foundations, corrections and actual returned scope. Finitely many original material closures are grouped into finitely many compact filled components K_alpha. Their pairwise positive distance permits disjoint smooth enclosures B_alpha with their WHOLE boundaries in the unbounded common exterior E. The first-exit path argument uses an original connected exterior to connect every point of each recombined exterior to E. The physical fields are glued on an OPEN cover, not merely along equal Dirichlet traces; hence both Cauchy traces and all derivatives match. Every hidden common-fluid component remains WHOLE and receives one of the actual original fields. Every common material component remains physical. In particular the reduction cannot erase the common background or replace the illumination near the active component by the free plane.

C081 Part C supplies the complete rough-defect argument: a distinct hypothetical equal-data pair has a bounded defect with actual zero trace, and its nonzero components support two real independent Dirichlet eigenfunctions and nonzero phase winding. Neither smoothness of the defect nor equality in a hidden pocket is assumed. These facts motivate the attempted bridge but are not used to assert a new positivity sign.

## 2. Plane-annihilating derivative and exact whole-wall flux

For a real constant vector e define P_e=partial_e-ik(e.d) and V_e=P_e U. The equation has constant coefficients, so V_e is Helmholtz in the true exterior. P_e p=0 exactly, and differentiation of the full outgoing representation gives

    V_e(r theta)=exp(ikr) ik[e.(theta-d)]f(theta)/(4 pi r)+O(r^-2).

This plane annihilation is the only special-incidence step. For a generic Herglotz incidence P_e p is not zero, and the following pure outgoing positivity is unavailable.

On a physical wall U=0, so grad U=nu q. Write a_e=e.nu and e_T=e-a_e nu. The boundary Helmholtz equation in signed normal coordinates is partial_nu^2 U+H q=0 because U has identically zero tangential trace. Differentiating grad U along the normal and using the mixed tangential-normal derivative yields

    V_e=a_e q,
    partial_nu V_e=e_T.grad_Gamma q-H a_e q-ik(e.d)q.

Thus Im(conj(V_e)partial_nu V_e) is exactly the integrand defining Q. Green's identity in the exterior truncated at a sphere gives

    Q_boundary(D)(e)=lim_R integral_SR Im(conj(V_e)partial_r V_e)
      =k^3/(16 pi^2) integral_S2 [e.(theta-d)]^2 |f(theta)|^2.

For nonempty D, f is not identically zero. Indeed zero far field gives s=0 by Rellich and connected-exterior continuation, whereas the nowhere-zero p cannot have zero whole-wall trace. A nonzero continuous f is nonzero on an open angular patch, which cannot lie in the zero set of the nonconstant linear function e.(theta-d). This proves strict positivity for e nonzero. It uses the whole actual far field, not a finite angular sum.

Summing over an orthonormal basis cancels the tangent phase term because sum_i nu_i (e_i)_T=0. Consequently

    trace Q=-k integral_boundary(D) (d.nu)|q|^2
       =k^3/(8 pi^2) integral_S2 (1-theta.d)|f(theta)|^2.

This is the standard pressure identity, not new terminal information.

## 3. Why localization does not inherit positivity

On B_alpha minus ALL its chosen physical material apply the same Green identity. With n the outward normal of the COMPLETE artificial boundary,

    Q_active(e)=integral_boundary(B_alpha) Im(conj(V_e)partial_n V_e).

This formula integrates every fluid piece of the selected actual exterior inside B_alpha; there is no deletion of hidden pockets. It needs no boundary regularity of K_alpha or of original wall intersections. If the artificial enclosure has holes, ALL its oriented boundary components enter. The physical background outside the enclosure determines the two traces on that boundary. Its contribution cannot be removed by saying V_e is outgoing at infinity.

For a hypothetical same-data pair these traces agree in an open neighborhood of the artificial boundary, and hence the two active Q values agree. Equality is all the calculation gives. If one local material configuration is empty, its V_e solves Helmholtz throughout B_alpha and the complete enclosure flux is zero. The candidate L proposed that every nonempty component nevertheless has positive Q. We now refute that sign with an actual physical geometry.

## 4. Exact small-sphere realization with background feedback

Fix a nonempty background ball C=B_b(0) and any fixed z outside its closure. Take rho>0 so that closure B_(3rho)(z) avoids C and k rho<1/4. Let G_C(x,y)=Phi_k(x-y)+H_C(x,y) be the outgoing Dirichlet Green function for the exterior of C, with Phi_k=exp(ik|x-y|)/(4 pi|x-y|). It has (Delta+k^2)G_C=-delta_y and vanishes on boundary C. For this spherical background its construction is explicit: expand the smooth source trace -Phi_k(x-y) on r=b into spherical harmonics and extend each coefficient by h_l^(1)(kr)/h_l^(1)(kb). The denominator has no positive-real zero, since j_l and y_l have nonzero Wronskian. For x,y in a fixed compact subset of B_(3rho)(z), H_C is smooth with all derivatives bounded; convergence with derivatives follows from separation from the background sphere and the large-degree geometric factor. Thus this step requires no inverse at an interior Dirichlet resonance of C.

Write the correction caused by the added sphere as

    U_a(x)=U_C(x)-a integral_S2 G_C(x,z+a eta) tau_a(eta) dS_eta.

Its complete Dirichlet condition on x=z+a omega is

    (S_(ka)+a H_a)tau_a=U_C(z+a omega),

where S_t has kernel exp(it|omega-eta|)/(4 pi|omega-eta|), and H_a has kernel H_C(z+a omega,z+a eta). The spherical harmonic eigenvalue of S_t in degree l is

    i t j_l(t) h_l^(1)(t).

For 0<t<t_0 sufficiently small these eigenvalues are bounded above and below in absolute value by fixed positive multiples of 1/(2l+1), uniformly in l. This follows directly from the convergent small-argument series: j_l(t)=t^l/(2l+1)!! times a factor between 1-c t^2 and 1+c t^2, and y_l(t)=-(2l-1)!! t^(-l-1) times a factor uniformly bounded above and away from zero. Therefore S_t is uniformly invertible from H^s(S2) to H^(s+1)(S2), with inverse in the reverse direction, for every fixed s. H_a is a uniformly smoothing operator because its kernel is uniformly smooth.

It follows that a S_t^(-1)H_a has norm at most C_s a on H^s. Choose a positive finite a so small that this is less than 1/2. The Neumann series gives a unique tau_a with uniformly bounded H^s norm, for every fixed s. No guessed inverse or ignored resonance is used: the small satellite radius is deliberately chosen in this explicit invertibility range, while the full original class remains unchanged.

Separate the free singular layer from the regular background response by defining

    v_a(x)=U_C(x)-a integral_S2 H_C(x,z+a eta)tau_a(eta)dS_eta.

Then v_a solves Helmholtz on B_(2rho)(z) and, for every fixed m,

    ||v_a-U_C||_(C^m(B_(2rho)(z))) <= C_m a.

The remaining free-space layer is outgoing and produces the exact spherical Dirichlet response to v_a. The displayed U_a vanishes on BOTH entire physical spheres and is p plus outgoing at infinity. The disjoint spheres have connected exterior. Exterior Dirichlet uniqueness identifies U_a with the actual original-plane solution for C union B_a(z). Thus every feedback between the two spheres, not only a first reflection, is retained by the convergent equation for tau_a.

## 5. Complete normal-trace expansion and all-mode remainder

Set A=v_a(z), g=grad v_a(z), T=D^2 v_a(z), so tr T=-k^2 A. Write t=ka. The regular Helmholtz expansion of v_a about z has complete spherical harmonic degrees. For each degree the exact normal derivative multiplier of the total spherical Dirichlet response is

    k[j_l'(t)-j_l(t)h_l'(t)/h_l(t)]=-i/(k a^2 h_l(t)).

The l=0 term is A exp(-it)/a. The l=1 term is 3 exp(-it)/(1-it) g.omega. If T_0=T+(k^2 A/3)I is trace free, the l=2 term is

    (5a/2) exp(-it)/(1-it-t^2/3) T_0[omega,omega].

Expanding these rational analytic factors at a=0 gives

    q_a(omega)=A/a-ik A+3g.omega
        +a[(5/2)T[omega,omega]+(k^2/3)A]+r_a(omega),
    ||r_a||_(C^1(S2))<=C a^2.                                      (1)

Here is the whole-tail justification. Fix the radius rho above. The coefficients of the regular field on its sphere are uniformly bounded in every H^s, because v_a is uniformly smooth there. Dividing by j_l(k rho), using the positive small-argument bound, and applying the displayed exact normal multiplier bounds the degree-l normal coefficient by

    C (2l+1) a^(l-1) rho^(-l) times its regular coefficient at rho.

For l>=3, factor out a^2 rho^(-3); the remaining geometric factor (a/rho)^(l-3), together with any fixed polynomial degree weights needed for C^1 embedding on S2, is summable uniformly for a<rho/2. This proves the C^1 O(a^2) remainder in (1), including EVERY omitted mode. The l=0,1,2 remainders obey the same order directly. No finite sum is asserted equal to the full physical trace.

## 6. Exact leading coefficient of the local Gram

On the satellite sphere nu=omega, dS=a^2 dOmega, and grad_Gamma=a^(-1)grad_S2. Therefore

    Q_ball(e)=a integral_S2 (e.omega) Im(conj(q_a)e_T.grad_S2 q_a)
               -k(e.d)a^2 integral_S2 (e.omega)|q_a|^2.

Insert (1). The putative order-one term from the degree-zero/degree-one cross term is odd and integrates to zero. The degree-one self term has real integral and contributes no imaginary part. In the leading nonzero phase term, only the degree-zero/degree-two cross term survives. Using

    integral omega_i omega_j=4 pi delta_ij/3,
    integral omega_i omega_j omega_l omega_m
       =4 pi(delta_ij delta_lm+delta_il delta_jm+delta_im delta_jl)/15,

one obtains

    phase term=4 pi a Im[conj(A)(T[e,e]-|e|^2 tr(T)/3)]+O(a^2).

Since tr(T)=-k^2 A, its trace contribution has zero imaginary part. The pressure term is

    -8 pi k a(e.d) Re[conj(A)(g.e)]+O(a^2).

Every error is O(a^2): in the phase term the largest omitted cross product is a times O(a^-1) times O(a^2); the pressure term follows similarly after the odd leading constant vanishes. The uniformly bounded jets of v_a give constants independent of small a. Thus

    Q_ball(e)=4 pi a Im[conj(A)(T[e,e]-2ik(e.d)(g.e))]+O(a^2)
       =4 pi a Im[conj(v_a(z))P_e^2 v_a(z)]+O(a^2).

Replacing v_a by U_C incurs only O(a^2), by Section4. This proves claim3. The exact rational script sphere_moment_check.py independently checks the universal tensor coefficients, odd cancellations and symmetry of the degree-one self term, with 126 checks. Its actual output is SPHERE_MOMENT_CHECK.json. This algebra check is not presented as verification of the analytic remainder.

## 7. A finite actual geometry with negative local flux

The nonempty background ball has f_C not identically zero. Choose theta distinct from both d and -d with f_C(theta) nonzero. Such a theta exists because nonzero continuous f_C is nonzero on an open patch. Choose e perpendicular to d with e.theta nonzero, for example the nonzero transverse projection of theta.

Differentiated outgoing asymptotics give, for z=R theta,

    P_e^2 U_C=P_e^2 s_C
       =-k^2[e.(theta-d)]^2 exp(ikR)f_C(theta)/(4 pi R)+O(R^-2).

Multiplying by conj(U_C)=conj(p)+O(R^-1) shows

    c_e(R):=Im[conj(U_C(R theta))P_e^2U_C(R theta)]
      =-k^2[e.(theta-d)]^2
         Im[exp(ikR(1-d.theta))f_C(theta)]/(4 pi R)+O(R^-2).

Write f_C(theta)=|f_C(theta)| exp(i phi). Since 1-d.theta>0, choose

    R_m=(pi/2-phi+2 pi m)/(k(1-d.theta)).

For all sufficiently large integers m, R_m is positive, z=R_m theta is a finite exterior point, and c_e(R_m)<0. FIX one such m. This is a finite-center choice; no geometry is sent to infinity in the conclusion.

Now Section6 supplies a finite constant C_z with

    |Q_ball(e)-4 pi a c_e(R_m)|<=C_z a^2

for every sufficiently small a>0. Choose a positive finite a satisfying all Section4–5 bounds, disjointness, and C_z a<-2 pi c_e(R_m) (if C_z=0 only the other bounds are needed). Then Q_ball(e)<0. The background is a fixed actual ball, the satellite has positive radius, both complete walls are sound soft, and the incident wave remains exactly the original coefficient-one p. This proves claim2 and refutes L.

## 8. First failure and exact original substitution

Global Q is strictly positive. Its sum over complete material components may include negative components. In a hypothetical original same-data pair, all complete artificial Cauchy traces agree and hence active Q values agree. The inference

    outgoing positivity at infinity ==> positive active Q in arbitrary background

is FALSE for actual original-plane geometries, by Section7. Imposing equality of far fields as an additional hypothesis could alter the local sign, but no argument here establishes such a restricted statement. The constructed example is unmatched, so it is not a counterpair and cannot refute original uniqueness.

No restricted resonance space, hidden-fluid deletion, free complex wall load, or surrogate incidence has entered the derivation. Full resonance remains available in the actual same-data reduction. The first unresolved physical arrow for this attempted route is whether exact same-data coupling supplies a new constraint on the indefinite active Cauchy flux strong enough to exclude a nontrivial active replacement. Equality of the displayed Grams alone does not do this.

## 9. Sources and reproducibility

The imported carrying proofs are the exact staged C084 PartII and C081 PartC, including appended foundations and corrections. They are used in Section1 and in delimiting the reduction only. The original-plane Green flux, sphere harmonic formulas, small-sphere realization and coefficient calculation are derived above. Searches through actual search_arxiv_theorems returned no applicable theorem for the proposed local sign or the exact small-sphere formula; raw results are saved. Web fallback exposed related small-obstacle papers but none is used as a black-box premise. Stefanov–Uhlmann (2004), Theorem1/Proposition1/Lemma1, was read fully in its supplied author text and is only a classical scope check: the volume-smallness hypothesis closes a Poincare contradiction, not the present unrestricted physical bridge.

Reproduce the exact algebra with the already installed interpreter:

    C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe staged_continuation/continuation_093/tasks/A1/sphere_moment_check.py

No installation, package, numerical scattering solve, Git operation, verifier, formalization, service change or model subprocess was used. The lead may separately decide whether this diagnostic claim warrants independent audit; no such audit has occurred in this lane.
