# Root proposed exact two-phase physical diagnostic — UNREVIEWED

This is a new author derivation to CHECK and history-deduplicate, not a theorem accepted by root/fresh and NEVER a counterexample for the prescribed unit plane. It attacks any proposed static bridge that uses actual complete walls, two independent real phases, full Cauchy matching, finite true-defect eigenspaces and singular angular incoming data, but fails to use the single prescribed plane channel.

Fix k>0, a=2k/3 and b=sqrt(5)k/3. In cylindrical coordinates (rho,phi,z), define the entire Cartesian Helmholtz field

  V_eps = exp(i phi) F_eps(rho,z),
  F_eps = -J_1(a rho) cos(b z) + eps J_1(k rho), eps>0.

J_1(c rho) exp(i phi)=(x+iy)J_1(c rho)/rho extends smoothly/analytically across the axis, so no artificial axis singularity. Each term solves (Delta+k^2)V=0 because a^2+b^2=k^2. F_eps is REAL and periodic in z with period 2pi/b.

Let j1<j2 be the unique J_1 zeros in (3.83,3.84) and (7.01,7.02), with no zero between them (identification as the first two global positive zeros is not needed). The rectangle

  Q=(j1/a,j2/a) times (-pi/(2b),pi/(2b))

has F_0>0, simple zero sides and four transverse nodal corners. At every corner, J_1(k rho) is strictly negative: j1 in (3.83,3.84), j2 in (7.01,7.02), and J_1(t)<0 for t in (5.745,5.760) and (10.515,10.530). These sign/range facts need actual rigorous certification (e.g. convergent Bessel series plus interval bounds / exact standard zero brackets), not guessed numerics.

Proposed smoothing argument: on open sides away from corners, implicit-function theorem deforms each zero side for small eps. Near a corner use inward coordinates u,v. F_0=uv A(u,v), A(0,0)>0; the perturbation is eps h with h<0 there. The zero curve in the inward quadrant therefore rounds the corner as uv~eps|h|/A>0; it is regular (gradient cannot vanish on that branch for small eps), joining the two deformed sides and disconnecting the interior positive sector from the diagonally exterior positive sector. Patch the four corner branches and four side branches into a closed analytic Jordan curve Gamma_eps close to boundary Q. Its bounded interior Q_eps has F_eps>0. Need write the compactness/patching argument completely, including no unaccounted internal zero and a positive rho lower bound. This is a finite eps smooth curve, NOT a corner endpoint eps=0.

Rotating Q_eps produces a bounded analytic solid torus D_eps with connected exterior. V_eps vanishes on its WHOLE smooth boundary, Re V_eps and Im V_eps are independent inside it (F_eps>0 and full azimuth), and the complex field has no zero inside it. The translated torus D_eps+(2pi/b)e_z has the same property by exact z periodicity. For small fixed eps these tori have disjoint closures. For the common ENTIRE incidence V_eps, both complete exterior solutions are exactly V_eps with scattered part identically zero. This supplies two actual distinct smooth sound-soft obstacles and full exterior matching for this AUXILIARY incidence only. All individual fluid domains and all walls are included, no source placed inside a solid, no background omitted (C empty for the diagnostic).

The angular incoming measure is supported on three latitude circles: theta_z=+b/k, theta_z=-b/k, and theta_z=0, with azimuthal density proportional to exp(i alpha). Derive constants via the exact Bessel plane-wave integral; it is a finite singular measure, not an L2 density and not a point delta. Its real/imaginary phases are both actual. Therefore a proved diagnostic would refute automatic angular regularity from finite-dimensional actual two-phase interior data even within genuine legal smooth obstacle scattering. It does NOT refute any argument that genuinely uses the ORIGINAL unit-plane channel. No iteration is asserted to manufacture that channel.

Distinctness and legality are explicit at fixed positive eps; the only exploratory limits are for proving existence of a finite neighborhood. This is neither a near-root for the original plane, nor a claim that arbitrary Herglotz/measure incidence can be physically synthesized by retained sound-soft C. That realization arrow is exactly missing.

Native lead may route this to R2/R3 and independent reviewers if it is genuinely new relative to saved exact models and useful for a current bearing implication. Do not let a local diagnostic alone halt substantive static research. A proof failure should be saved precisely rather than treated as original impossibility.

## Actual root sign certificate and the exact physical-return boundary

ROOT_BESSEL_SIGN_CERTIFICATE.py has actually run with the existing Python, no added packages. It uses exact Fractions and an alternating-series tail after the monotonicity threshold. With the analytic integer-Bessel integral bound |J_n'|,|J_n''|<=1, it certifies the two unique simple root brackets, negativity between them using25 interval cells, and the complete corner perturbation intervals. Rigorous upper bounds are saved as rational numbers; their decimal displays are below -0.3101 and -0.0764. This checks the signs, not the contour gluing proof.

For the angular representation, set I_t(x)=integral_0^(2pi) exp(i alpha) exp(ik[sqrt(1-t^2)(x cos alpha+y sin alpha)+tz]) d alpha. The exact integer-Bessel identity gives I_t=2pi i exp(i phi)J_1(k sqrt(1-t^2)rho)exp(iktz). Thus

 V_eps=-(I_(sqrt(5)/3)+I_(-sqrt(5)/3))/(4pi i)+eps I_0/(2pi i).

This fixes the measure and all constants; it is not freely chosen compensation after solving the two obstacles.

In fact an exact common-background realization of THIS COMPLETE GERM by the original plane is impossible, rather than merely unproved. V_eps is entire and vanishes identically on the full z axis. If the actual total field for any bounded admissible obstacle, with the original coefficient-one plane and outgoing scatter, agreed with V_eps on a nonempty physical exterior open set, analytic continuation on that actual connected exterior would give equality on the far axis. There the incident plane has modulus one while outgoing scatter is O(1/|z|), a contradiction. This is the already known kind of entire-germ far-plane/line test applied to this diagnostic, NOT counted as a new original exclusion. It explains why the auxiliary physical example cannot be promoted by adding a bounded retained background while preserving its full germ. Finite jets or modified higher-order fields are different inputs and need a new complete analysis.

Primary identities actually opened by root: NIST DLMF10.2.2 https://dlmf.nist.gov/10.2#E2 (convergent J_n power series); DLMF10.9.2 https://dlmf.nist.gov/10.9#E2 (integer n integral J_n(x)=pi^-1 integral_0^pi cos(x sin t-nt)dt); DLMF10.6 https://dlmf.nist.gov/10.6 (recurrences, J_1'=(J_0-J_2)/2). For real x, differentiating the finite integral once/twice gives the uniform absolute derivative bounds1 used in the certificate. The displayed angular integral follows by its integer Fourier coefficient. These are definitions/identities, not a new external geometric existence theorem.

## Complete author repair of the meridian geometry (still awaiting independent review)

The corner-patching gap above can be avoided by an exact scalar description; no Taylor series is used as a substitute for a surface. Set r1=j1/a, r2=j2/a, A(rho)=-J_1(a rho)>0 on (r1,r2), h(rho)=J_1(k rho), and q(rho)=h(rho)/J_1(a rho). Then

 F_eps=A(rho)[cos(bz)-eps q(rho)].

The certified h(r1),h(r2)<0 and simple zeros of J_1 imply positive simple poles

 q(rho)=c1/(rho-r1)+O(1), q'(rho)=-c1/(rho-r1)^2+O(1),
 q(rho)=c2/(r2-rho)+O(1), q'(rho)=c2/(r2-rho)^2+O(1),

with c1,c2>0. These follow from analytic division at a simple zero; the bounded differentiated remainders follow from its convergent local Laurent expansion, which is valid for the entire Bessel functions here (not an assumption about general C-infinity boundaries).

Choose one fixed small delta>0 so q>0 and q'<0 on (r1,r1+delta], q>0 and q'>0 on [r2-delta,r2), and the intervals are disjoint. On the compact middle interval q and all its derivatives are finite. Choose eps0>0 so eps0 times the maximum of1, |q| on that middle interval is below1/2. For every FIXED 0<eps<eps0 there is exactly one l_eps in (r1,r1+delta) and exactly one r_eps in (r2-delta,r2) with eps q=1, by the indicated strict monotonicity and divergence. On (l_eps,r_eps) one has -1/2<eps q<1 (near endpoints q is positive; on the middle interval the absolute bound holds). Set

 Z_eps(rho)=b^-1 arccos(eps q(rho)),
 Q_eps={(rho,z): l_eps<rho<r_eps, |z|<Z_eps(rho)}.

Z_eps is positive and analytic on the open interval, tends to zero at its endpoints, and is less than 2pi/(3b) since eps q>-1/2. Its two graphs form a closed Jordan curve with endpoints (l_eps,0),(r_eps,0). Along every nonendpoint graph point, sin(bz) is nonzero, hence partial_z F_eps=-A b sin(bz) is nonzero. At the two endpoints, partial_rho F_eps=-A eps q' is nonzero by the fixed monotonicity intervals. Thus the entire closed boundary, including endpoints, is a regular analytic level curve; the apparent arccos endpoint singularity is only a graph-coordinate choice. The implicit-function theorem supplies analytic charts there. There are no corners left at finite eps.

Inside Q_eps, |bz|<arccos(eps q)<pi and cos(bz)>eps q, hence F_eps>0 exactly. The boundary is zero; the interior is connected because each vertical interval contains z=0 and the center line l_eps<rho<r_eps is inside. Every point outside this bounded Jordan region is connected to infinity within its complement in the half-plane rho>=0: the closure lies a positive distance from rho=0, and the planar Jordan theorem applies. Rotating yields a bounded open solid torus with analytic complete boundary and connected exterior. Since the azimuthal factor never vanishes there, the complex field has no interior zero and both real phases are independent (vary phi while keeping any fixed interior rho,z).

The z half-height is less than 2pi/(3b). Translation by period2pi/b therefore leaves a gap at least2pi/(3b) between the two meridian vertical enclosures, so the two closed tori are disjoint. The entire field is exactly unchanged by that translation. Their separate exterior scattering solutions for THIS auxiliary incidence are therefore exactly the stated field with zero outgoing scattered part. Each has full zero Dirichlet trace and actual normal derivative; no fabricated source density or omitted cap enters. Smoothness and strict separation hold for each finite eps in the proved interval, not only at a limiting geometry.

Consequently the auxiliary two-phase singular-angular-input diagnostic has a complete author geometric argument plus exact sign certificate. Independent review/fresh acceptance remains separate. A counterpart with nonzero outgoing scatter or nonempty C is NOT asserted here and is not needed for the precise failed regularity bridge; the separate reviewer sphere test addresses a different diagnostic.
