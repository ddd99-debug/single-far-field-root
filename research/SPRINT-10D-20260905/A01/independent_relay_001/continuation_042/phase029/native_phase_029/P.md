# Complete proof and carrying foundations

## 1. Normalization and the actual fixed-ball problem

Work first with the unit disk Gamma={z=0,rho<=1}, incidence p_kappa=exp(i kappa z), and a fixed ball B_R, R=3. kappa=0 will mean the static limit with incidence1 and a scattered field decaying at infinity. Use ordinary complex H1 spaces with conjugation in the test argument. The plane trace map H1(B_R)->H^(1/2) locally on its planar section is bounded: after a fixed cutoff/extension, tangential Fourier transform and the one-dimensional estimate
 |g(0)|^2 <= C integral ((1+|xi|^2)^(1/2)|g|^2+(1+|xi|^2)^(-1/2)|g'|^2)
give the assertion upon multiplication by (1+|xi|^2)^(1/2) and integration in xi. Define the closed space
 V_Gamma={v in H1(B_R): its plane trace is0 on rho<1}.
This is a trace condition on a positive-capacity screen, NOT the vacuous requirement of vanishing almost everywhere in its three-dimensional volume. On both faces the H1 traces agree. The disk edge has zero three-dimensional H1 capacity and causes no additional free trace: a cutoff across a tube of radii delta^2 and delta has gradient energy O(1/log(1/delta)), as verified in section7.

Here is the full exterior sphere operator including all modes and the static limit. For normalized spherical harmonics Y_lm, define
 T_kappa,l = kappa h_l'(kappa R)/h_l(kappa R),   kappa>0,
 T_0,l=-(l+1)/R.
The outgoing spherical Hankel function has the exact formula
 h_l(z)=exp(iz) sum_{j=0}^l i^(j-l-1)(l+j)!/[2^j j!(l-j)!] z^(-j-1)
       =-i(2l-1)!! z^(-l-1)exp(iz) B_l(z),
 B_l(z)=sum_{m=0}^l (-iz)^m/m! product_{h=0}^{m-1} 2(l-h)/(2l-h),             (1)
with B_0=1 and (-1)!!=1. Substitution in the radial ODE determines the displayed adjacent factorial recursion, and its leading term is (-i)^(l+1)exp(iz)/z, fixing the outgoing normalization. Each coefficient product lies in[0,1]. Consequently, uniformly in l on a fixed small complex disk,
 |B_l(z)-1|<=exp(|z|)-1,  |B_l'(z)|<=exp(|z|).
Choose r0>0 with exp(r0)-1<1/2. There are no zeros of B_l there and
 T_kappa,l=-(l+1)/R+kappa[i+B_l'(kappa R)/B_l(kappa R)].                    (2)
Thus T_kappa is analytic near0 as a bounded operator H^(1/2)(S_R)->H^(-1/2)(S_R), and
 ||T_kappa-T_0||<=C|kappa|.                                               (3)
This includes l=0 exactly, T_kappa,0=-1/R+i kappa. It is an all-mode estimate, not a truncation.

For real kappa>0, write h_l=j_l+i y_l. Abel's ODE identity and the sine/cosine leading terms in(1) give
 j_l y_l'-j_l' y_l=z^-2.
In particular h_l has no positive-real zero and
 Im T_kappa,l=1/[kappa R^2 |h_l(kappa R)|^2]>0.                            (4)
The outgoing field with sphere trace f is the complete sum
 sum f_lm h_l(kappa r)/h_l(kappa R) Y_lm.
Convergence in exterior Sobolev spaces and on compact sets follows directly from(1), first for finite sums and then by harmonic completeness and the usual weighted square sums. One useful large-l bound follows from
 |1-product_{h<m}2(l-h)/(2l-h)|<=m(m-1)/(2l):
 B_l(z)=exp(-iz)+O(1/l)
on every fixed complex disk, with derivative bounds by Cauchy's formula. Hence the denominators have the factorial growth needed for all exterior derivatives and smooth far fields. In the static case use (R/r)^(l+1). If an outgoing homogeneous field has zero far field, every coefficient in this expansion is zero. Analytic unique continuation then gives zero on the connected exterior. Constant-coefficient Helmholtz unique continuation follows, for example, by the harmonic lift exp(kappa t)u(x); harmonic Taylor expansion implies real analyticity and continuation. An entire outgoing solution is zero: integrate its imaginary Green identity in a containing sphere, use(4), then continue. At0 use the decaying harmonic expansion and the real energy identity.

The trace H1(B_R)->H^(1/2)(S_R) and its right inverse can be verified by spherical harmonics in a fixed collar: extend a degree-l trace by exp[-(l+1)(R-r)/R] with a fixed collar cutoff and integrate its radial/tangential energy. The reverse estimate is the one-dimensional trace estimate above. We also use
 ||u||H1^2 <= C [integral_B_R |grad u|^2+||gamma u||L2(S_R)^2].              (5)
For a proof, if(5) failed, normalize ||u||L2=1 with gradients and traces tending0. Compactness in L2 and the Poincare estimate modulo constants give a nonzero constant limit with zero trace, a contradiction. The compactness/Poincare statements on the fixed ball follow from a bounded reflection extension, Fourier truncation for the high-frequency tail, and the fact that a function with zero weak gradient is constant. These facts concern only fixed smooth domains.

Set
 a_kappa(u,v)=integral_B_R(grad u dot grad bar v-kappa^2 u bar v)
                 -<T_kappa gamma u,gamma v>,
 f_kappa(v)=<partial_r p_kappa-T_kappa gamma p_kappa,gamma v>.              (6)
The positive Hermitian form
 a_0(u,u)=integral|grad u|^2+sum_{lm}(l+1)/R |gamma u_lm|^2
is coercive on the WHOLE H1(B_R), by(5). From(3), a_kappa-a_0 has operator norm O(|kappa|). Thus for one kappa0>0 it is coercive in real part, with a fixed positive constant, on H1(B_R) and EVERY closed subspace, for 0<=kappa<=kappa0. More precisely, represent the perturbation by a bounded operator relative to the a_0 inner product; its norm is less than1/2. The geometric Neumann series gives the unique inverse on any closed subspace and the uniform inverse bound. This proves existence, uniqueness, and analytic parameter dependence without assuming a limiting-domain resolvent.

The solution U_kappa in V_Gamma of a_kappa(U_kappa,v)=f_kappa(v) has the whole disk zero trace. Interior tests give Helmholtz off the disk; tests in the sphere collar give the EXACT relation
 partial_r(U_kappa-p_kappa)=T_kappa gamma(U_kappa-p_kappa).
Extend the difference outgoing by the full expansion. This is the actual finite-energy Dirichlet screen scattering solution. Uniqueness also follows from(4) and connectedness of R3 minus the disk. The solution and its sphere trace are analytic in kappa near0 in the stated fixed spaces. In particular U_kappa->U_0 strongly in H1(B_R). All fixed exterior derivatives converge by cutoff elliptic estimates and the exterior expansion. The elementary local estimate used here is
 ||w||H^(j+2)(K) <= C [||(Delta+kappa^2)w||H^j(K')+||w||L2(K')],
 K compactly inside K'.
It follows by applying the Fourier multiplier (1+|xi|^2)^(-1) to cutoff versions of w, estimating the commutator, and induction. The constants are uniform for bounded kappa.

## 2. Actual source, symmetry and uniform far-plane control

Extend the actual total field across the disk as its H1 representative. It is not homogeneous across the disk. Its distribution
 M_kappa=(Delta+kappa^2)U_kappa
is supported on Gamma and is uniformly bounded in H^-1 on a fixed neighborhood of Gamma. To see the bound take a fixed cutoff equal to1 near Gamma and use the weak expression -integral grad U dot grad phi+kappa^2 U phi. This also proves analytic dependence of M_kappa in this distribution space.

With G_kappa=exp(i kappa |x|)/(4pi|x|), for which (Delta+kappa^2)G_kappa=-delta, the ACTUAL scattered field is
 s_kappa=-G_kappa*M_kappa.                                               (7)
The difference between the two sides is globally homogeneous distributionally, hence smooth by the cutoff elliptic estimate, and outgoing (decaying harmonic at0); the uniqueness argument in section1 makes it zero. This retains the surface source, with its correct sign. For smooth portions of a solid boundary the corresponding source is +partial_nu U times surface measure, nu outward from the solid; on a screen it is the actual derivative jump, not deleted.

For |x| sufficiently large and real, the H1 norm on the fixed source support of a cutoff times G_kappa(x-.) is at most C/|x|, uniformly for 0<=kappa<=kappa0. This follows by differentiating the exact kernel once: its value is O(1/|x|), and its source derivative is O((1+kappa0)/|x|). Pairing with M_kappa gives
 |s_kappa(x)|<=C/|x|.                                                    (8)
No angular cutoff appears in this bound.

Rotations about the z axis preserve the space, equation and incident field, so U_kappa is axisymmetric by uniqueness. The odd entire field i sin(kappa z) vanishes on the disk. Therefore
 V_kappa=U_kappa-i sin(kappa z)=cos(kappa z)+s_kappa
is the actual solution for incidence cos(kappa z), and reflection z->-z plus uniqueness makes V_kappa and s_kappa even. At each point of the plane outside Gamma the field is analytic, so
 U_kappa(rho,0)=V_kappa(rho,0),    partial_z U_kappa(rho,0)=i kappa.        (9)
This is a property of the full actual solution, not a imposed boundary load.

## 3. The static disk solution with exact normalization

Let P be the capacitary potential of the unit disk, equal1 on both faces and decaying at infinity. An explicit solution uses oblate coordinates
 rho=sqrt((1+xi^2)(1-eta^2)),  z=xi eta,  xi>=0, -1<=eta<=1.
For a function f of xi alone the axisymmetric Laplacian is a positive metric factor times partial_xi[(1+xi^2)f'(xi)]. This formula is verified from the coordinate derivatives: the scale factors are
 h_xi=sqrt((xi^2+eta^2)/(1+xi^2)),
 h_eta=sqrt((xi^2+eta^2)/(1-eta^2)),
 h_phi=rho,
and the orthogonal-coordinate divergence formula gives
 Delta f=partial_xi[(1+xi^2)f']/(xi^2+eta^2).
Hence
 P=(2/pi) arctan(1/xi)
is harmonic away from the disk, with trace1 and decay. It has finite local energy at the edge (the gradient is O(distance^-1/2)); uniqueness by the static energy identity identifies it as the actual potential. Thus U_0=1-P. On the exterior plane,
 P(rho,0)=(2/pi)arcsin(1/rho),  rho>1,
 F_0(rho)=U_0(rho,0)>0.                                                  (10)
Near rho=1+x from outside,
 F_0(1+x)=(2sqrt(2)/pi)sqrt(x)+O(x^(3/2)).                                (11)
The source M_0 has total mass8. For example on the disk interior the normal derivative jump of U_0 is
 4/[pi sqrt(1-rho^2)],
whose integral is 8. Equivalently P(x)=2/(pi|x|)+O(|x|^-2), and comparison with the kernel1/(4pi|x|) gives the same mass. Finite energy verifies that this edge density defines the required H^-1 surface distribution. No approximate point-source field replaces(7).

## 4. Uniform control of the actual edge and positivity

Compact exterior convergence alone cannot prove positivity near the disk edge, because F_0 tends0 there. We handle that region in the ACTUAL meridian PDE.

Put x=rho-1 and use the slit coordinate x+i z=(b+i c)^2, with b>0. The cut is x<=0,z=0; its two faces correspond to b=0. Write
 r(b,c)=rho=1+b^2-c^2,
 v_kappa(b,c)=V_kappa(1+b^2-c^2,2bc).
On a fixed sufficiently small half disk, r is bounded away from0. The axisymmetric Helmholtz equation gives exactly
 Delta v_kappa+(grad r/r) dot grad v_kappa
                  +4 kappa^2(b^2+c^2)v_kappa=0.
With w_kappa=sqrt(r)v_kappa, this becomes
 Delta w_kappa+(b^2+c^2)[4kappa^2+r^-2] w_kappa=0.                         (12)
Here Delta r=0 and |grad r|^2=4(b^2+c^2), so every factor, including the three-dimensional rho term, is retained. The potential is smooth, indeed analytic, and even in b. The actual disk trace gives w_kappa=0 on b=0.

The pullbacks belong to H1 on the half disk and converge in H1 as kappa->0. For gradients this follows from two-dimensional conformal invariance of the Dirichlet integral and the equivalence of meridian energy with three-dimensional axisymmetric energy since rho stays bounded away from0. For their unweighted L2 norms use angular Poincare on each small half-circle: the trace at both ends is0, and
 integral_halfdisk |v|^2 <= C delta^2 integral_halfdisk |grad v|^2.
First apply it on punctured half disks and then let the puncture shrink; the finite energy gives the limit. Thus no inverse Jacobian bound at the edge is assumed.

Oddly extend w_kappa through b=0. Equation(12) holds weakly on the full disk, because its potential is even and the zero trace removes a value jump; pairing tests on the two half disks gives the assertion without an assumed classical normal trace. The local elliptic estimate in section1, applied successively to(12) and the difference equation, gives w_kappa->w_0 in H3, hence in C1, on a smaller disk. The latter embedding follows from Cauchy--Schwarz in Fourier space for derivatives of order1, with an arbitrarily small fractional margin above2 in dimension2.

By(11),
 partial_b w_0(0,0)=2sqrt(2)/pi>0.
Choose a fixed small disk and then kappa1>0 so that
 Re partial_b w_kappa(b,0)>sqrt(2)/pi
for 0<=b<=b0 and 0<=kappa<=kappa1. As w_kappa(0,0)=0, integration in b proves
 Re U_kappa(rho,0)>0,     1<rho<1+b0^2.                                 (13)
This is an actual edge estimate and includes the complex outgoing field.

On any remaining compact planar annulus 1+b0^2<=rho<=R1, positivity follows from(10) and uniform exterior convergence, after reducing kappa1. Choose R1 large enough in(8) that |s_kappa|<1/2 for rho>=R1. There U_kappa=1+s_kappa on the plane, and its real part exceeds1/2. These three regions prove(A)'s positive trace for one c_*>0. All constants are finite, and their construction is given by the fixed-ball operator and local estimates; an explicit numerical value of c_* is NOT claimed.

The same argument proves uniform convergence F_kappa->F_0 on the entire exterior plane: use edge and compact convergence on a fixed bounded part, and the uniform O(1/rho) tails beyond a large radius. It does not prove norm-analytic frequency dependence there.

One bound needed for the whole-wall test follows from the SAME edge argument. For fixed small kappa, near the circular edge, letting q be the meridian distance to it,
 |U_kappa|<=C sqrt(q),     |grad U_kappa|<=C/sqrt(q).                      (14)
Indeed |w|<=C|(b,c)|, its first derivatives are bounded, and the inverse square map contributes1/|(b,c)|. The odd incident part is O(|z|) with bounded derivative. Thus |bar U partial_z U| is bounded uniformly near the edge. Away from the edge, ordinary smooth boundary regularity on either open disk face follows by flat odd reflection of the Dirichlet solution after subtracting the odd incident part, or directly from the zero-trace homogeneous Helmholtz equation. In particular U tends0 on the disk faces.

## 5. The exact enclosing-whole-wall obstruction

Suppose D is any bounded open one-sided C-infinity solid with Gamma strictly inside D and U_kappa=0 on its WHOLE boundary. The field is smooth near boundary(D), since it is separated from Gamma. No symmetry, shape, size, boundary connectedness or spectral assumption on D is used.

Choose regular positive heights h_j down to0 for the restriction of z to boundary(D). Sard's theorem in this scalar smooth setting provides such a sequence; equivalently almost every height is a transversal slice. On Omega_h=D intersect {z>h}, Green's energy identity is legitimate on each smooth piece with its transversal corner. Its volume side is real. Its curved-boundary term is zero because U=0 there. Hence
 0=Im[-integral_{A_h} partial_z U(rho,phi,h) bar U(rho,phi,h) dxdy],
 A_h={ (x,y):(x,y,h) in D}.                                             (15)

The limit of this integral is rigorous even if the height-zero slice of boundary(D) is tangent or contains planar patches. Near boundary(D) the field is smooth and zero on the boundary, so the integrand tends0 at each such boundary point and is uniformly bounded on a compact set. Away from this boundary, membership in D stabilizes pointwise. On the disk interior U tends0; its normal derivative is bounded on compact face subsets. At the edge use(14), giving an integrable uniform bound. Dominated convergence in a fixed enclosing planar disk therefore applies. On the plane outside Gamma, (9) gives
 Im[-partial_z U bar U]=-kappa Re U.
Thus(15) yields
 integral_{(D intersect {z=0}) minus Gamma} Re U=0.                        (16)

The integration set contains a planar annular neighborhood just outside Gamma, because Gamma is compactly contained in D. It has positive area. Section4 makes its integrand strictly positive everywhere. This contradicts(16). The normal source on the disk was not set to zero; its contribution vanishes in this energy pairing because the ACTUAL trace is zero, justified at the edge by(14).

If an admissible D containing Gamma had the same far field as the screen, Rellich plus connectedness of its exterior would make its total field equal U_kappa outside D. Trace continuity near boundary(D) would give precisely the impossible whole zero condition. This proves(A). The scattered screen field is nonzero, since s=0 would give plane trace1 rather than0 on Gamma.

## 6. The actual failure of a global analytic-frequency repair

We now execute, rather than assume, the natural frequency-continuation test. Although U_kappa is analytic in a fixed-ball H1 norm and on each fixed exterior compact set, differentiation in the unbounded-plane uniform norm fails.

The analytic compact source in(7) gives, by differentiation at0 for each fixed exterior point,
 s'_0(x)=-i M_0(1)/(4pi)-G_0*M'_0(x)
        =-2i/pi+O(1/|x|)  as |x|->infinity.                              (17)
Here M'_0 is a fixed compactly supported H^-1 distribution, so its static potential is O(1/|x|). U'_0 is harmonic off the disk, has zero disk trace, and has incident derivative iz. Therefore
 H=U'_0-iz+(2i/pi)U_0
is harmonic off the disk, has zero trace and decays at infinity, by(17) and U_0=1+O(1/r). It is finite-energy locally and its exterior static energy is finite. Green's identity (with the disk trace zero and the edge controlled either weakly or by its square-root chart) makes H=0. Consequently on the exterior plane
 F'_0(rho)=-(2i/pi)F_0(rho).                                             (18)

If an L-infinity derivative at0 existed, its restriction to each compact subset would have to equal(18), since point evaluation can alternatively be recovered by averaging continuous functions on small fixed neighborhoods and using the proven local uniform convergence. But for each fixed kappa>0,
 lim_{rho->infinity} [F_kappa(rho)-F_0(rho)]/kappa=0,
whereas the right side of(18) tends-2i/pi. Hence for every such kappa,
 || [F_kappa-F_0]/kappa - (-(2i/pi)F_0) ||L-infinity >=2/pi.               (19)
The same lower bound holds for essential supremum since the functions are continuous in rho. This proves(C). It is an actual complete-field quantifier obstruction, not a finite source approximation. It does not disprove positivity for larger frequencies: that question is still open in this work. It does refute the specific attempted global norm-analytic continuation step.

## 7. Smooth solid approximants and the actual two-wall limit test

For 0<e<=1 let E_e={rho^2+z^2/e^2<1} and
 V_e={v in H1(B_R):v=0 almost everywhere in E_e}.
These are genuine analytic one-sided bounded obstacles with connected exteriors. Their closures decrease to Gamma, and V_e is contained in V_Gamma. We prove the precise density needed as e->0, rather than replacing the screen by its zero three-dimensional volume.

Every weak limit of elements of V_e has zero trace on the disk, because V_e is contained in the fixed closed space V_Gamma. Conversely every v in V_Gamma can be approximated strongly in H1 by functions vanishing on an open neighborhood of Gamma. To see this first truncate real and imaginary parts at height T; truncation converges in H1. Remove the edge circle with a cutoff zero within distance delta^2 and one beyond delta, whose intermediate profile is log(r/delta^2)/log(1/delta). Tubular volume is bounded by C r dr dtheta dl, so its gradient energy is at most C/log(1/delta), and its removed volume tends0. Multiplication approximates each bounded H1 function, since the extra gradient term is bounded by T times this vanishing gradient norm, and the original gradient on the shrinking tube tends0 in L2. A diagonal argument removes the boundedness restriction.

Away from that edge, flatten the plane (already flat here), split into the upper/lower side, and use the zero trace: extend each side by zero across the plane, translate its support slightly away from it and mollify at less than half the translation distance. Translation/mollification converge in H1. Partition into finitely many patches of the now compact regular disk part and a region away from Gamma. This produces smooth approximants vanishing near Gamma; no condition is imposed on the fixed outer sphere. Each such approximant belongs to V_e for all sufficiently small e by compactness and E_e decreasing to Gamma. This proves both strong-approximation and weak-limit conditions, with the screen trace retained.

For fixed 0<kappa<c_* reduced if necessary to the coercive range of section1, use the actual form(6) on V_e. Uniform coercivity gives actual outgoing solutions U_e. Since V_e is a subspace of V_Gamma, their equations and the screen equation give Galerkin orthogonality. For any w_e in V_e,
 c||U_e-U_Gamma||H1^2
 <= |a_kappa(U_e-U_Gamma,U_e-w_e)|
      +|a_kappa(U_e-U_Gamma,w_e-U_Gamma)|
 = |a_kappa(U_e-U_Gamma,w_e-U_Gamma)|.
The first term is zero by orthogonality; boundedness gives
 ||U_e-U_Gamma||H1 <= C inf_{w_e in V_e}||w_e-U_Gamma||H1 ->0.
The zero extensions are the ACTUAL total fields, with boundary normal sources retained by the variational spaces. If the incident data vary toward p on complex compact sets, their exact sphere functionals in(6) converge; uniform inverse bounds give the same conclusion. Exterior derivatives and full far fields converge by the local estimates and complete radial expansion in section1.

Now suppose a sequence of enclosing whole zero boundaries converges by uniform embeddings to a smooth admissible boundary strictly enclosing Gamma. All those boundaries are eventually separated from Gamma and in a fixed compact set. The just-proved actual exterior field convergence transfers every complete zero trace to the limiting boundary: evaluate at its approximating boundary points and use uniform convergence of fields there. This produces the forbidden boundary in section5. This proves(B), including its stated limitations. There is no asserted sequence, no conclusion about arbitrary inner degenerations, and no automatic outer compactness.

## 8. Antecedent comparison and the first unsupported global step

It is important not to overcount section5's small-size exclusion. Here is an independent coarse proof illustrating its antecedent content. From(8), any enclosing whole zero boundary for the fixed coefficient-one plane lies inside a fixed ball B_M, M independent of sufficiently small kappa. If an open bounded solid has its entire boundary in B_M, it is itself contained there: any point outside B_M in it could be connected to infinity through R3 minus B_M and would have to meet its boundary outside B_M. Extend its shell field by zero outside that solid, keeping the disk zero trace. This gives a nonzero H1_0(B_M) function w with
 integral |grad w|^2=kappa^2 integral|w|^2.
A Poincare lower bound on B_M excludes it when kappa is sufficiently small. For an elementary bound extend by zero to the cube(-M,M)^3 and integrate along x1; the one-dimensional sine expansion gives
 integral|grad w|^2 >= pi^2/(4M^2) integral|w|^2.
Reduce kappa if needed. Thus low-frequency no-wall exclusion is already a small-scale coercive/energy mechanism of the same kind as older work. It is not a newly solved original physical class. What the present calculation additionally proves is the exact everywhere-positive plane trace, the full half-domain flux identity and the actual obstruction(19) to the attempted uniform-frequency continuation.

For the original problem the first open arrow is unchanged: an actual coefficient-free endpoint-approaching two-whole-wall sequence with the retained geometry required by the phase028 criterion, or a different complete original solution. This proof constructs no such sequence. On the new screen test itself the first unsupported broader step is positivity of the ACTUAL trace at arbitrary kappa, or another sign condition sufficient in(16). A theorem about the pointwise sign cannot be inferred merely from positivity of a sesquilinear single-layer form. No such inference is used here.

## 9. Primary-source grounding, exact scope and reproducibility

The actual retrieval is Chandler-Wilde and Hewett, 'Wavenumber-explicit continuity and coercivity estimates in acoustic scattering by planar screens', Integral Equations and Operator Theory82(2015),423--449, DOI10.1007/s00020-015-2233-6, paper_id=CWH2015, arXiv:1407.6863v2. Local CW.pdf/CW.txt include the full paper. Its definitions, Theorem3.1 and proof, and the complete proof of Theorem1.7 were inspected, with the supporting continuity proof and definitions.

The exact relevant part of Theorem3.1 is: for a smooth density phi supported in a bounded open planar screen and the outgoing branch Z(xi)=sqrt(k^2-|xi|^2) for |xi|<=k and i sqrt(|xi|^2-k^2) otherwise, the tangential Fourier transform of its single-layer potential is
 i exp(i|z|Z(xi)) phi_hat(xi)/(2 Z(xi)).
The screen form is
 <S_k phi,phi>=(i/2) integral |phi_hat(xi)|^2/Z(xi) dxi.
Here the unitary Fourier convention is used in the plane, Htilde^s is the closure of compactly supported smooth screen functions in H^s(R2), and the dual is the restriction H^(-s) space. Formula follows by Fourier transforming the fundamental-solution equation in the tangential variables, selecting exp(i|z|Z), and imposing the derivative jump -phi. Inverting and applying Plancherel yields the form. Theorem1.7 states
 |<S_k phi,phi>| >= 1/(2sqrt(2)) ||phi||Htilde^(-1/2)_k^2,
where the squared norm is integral(k^2+|xi|^2)^(-1/2)|phi_hat|^2.
Its complete argument splits the form into its nonnegative real evanescent integral and nonnegative imaginary propagating integral, uses |a+ib|>=(a+b)/sqrt(2), and
 |k^2-|xi|^2|^(-1/2)>=(k^2+|xi|^2)^(-1/2).
This establishes a quadratic-form inequality, not pointwise positivity of U. The actual sign proved in section4 therefore required a different argument. We do not import the paper's BVP equivalence theorem by a title or a missing proof: section1 constructs the actual small-frequency solution and its full outgoing continuation directly.

The older Mosco stability mechanism appears in Chandler-Wilde--Hewett--Moiola--Besson2021, Numerische Mathematik147, DOI10.1007/s00211-021-01182-y, Lemma2.5. Its definitions/proof were read in phase028 and its carrying argument in phase028 B was reread in this phase. Section7 supplies a full direct density and coercive Galerkin proof for the present screen limit, so no old verdict or missing parent is needed. The phase028 volume148 bibliographic error is not repeated.

No numerical sign, cutoff solution, new external package or formalization is used. The finite check.py/output.json only checks the displayed edge-coordinate polynomial identities. The full field assertions are the analytic proof above. All submitted strings are written with write_bytes and are frozen on submission. Original target and all predecessor files stay unchanged.


# Final complete scoped statement

## statement
# Actual disk trace sign, whole-wall flux, and a failed uniform-frequency continuation

Fix the original k>0,d and coefficient-one plane exp(ik x dot d). There exists a dimensionless number c_*>0 with the following properties. Let Gamma_a be the closed circular disk of radius a in the plane x dot d=0, centered at0, with 0<ka<c_*. A disk screen is NOT an admissible solid obstacle for the original problem. Let U_a=p+s_a be its genuine finite-energy outgoing sound-soft screen solution, with zero trace on both faces.

(A) On the entire plane outside the disk, Re U_a(x)>0. The scattered field is nonzero. No bounded open one-sided C-infinity solid D strictly containing Gamma_a can have U_a=0 on its WHOLE boundary. In particular no such D can share the screen's full complex far field for the same plane. There is no symmetry, connected-boundary, size or nesting-of-components assumption on D beyond containing the screen and the stated original admissibility.

The exact additional-wall constraint behind the exclusion is
 integral_{(D intersect {x dot d=0}) minus Gamma_a} Re U_a = 0.
It follows from the actual whole zero boundary, screen trace and outgoing field; no normal-derivative source is deleted.

(B) For the oblate spheroids E_e={|x_perp|^2/a^2+(x dot d)^2/(e a)^2<1}, e down to0, their ACTUAL same-plane total fields extended by zero into E_e converge strongly in H1 on a containing ball to the screen field, with all derivatives on exterior compact sets and full far fields. The same conclusion holds for incident fields converging to p on complex compact sets. Consequently there is no sequence of actual nested two-whole-zero-wall pairs with these E_e as inner obstacles and a separated outer boundary converging uniformly by embeddings to a smooth admissible boundary strictly enclosing Gamma_a. No such pair sequence is assumed to exist; this is an excluded limiting configuration, not a construction or a general compactness theorem.

(C) In unit-disk variables, with frequency kappa tending to0, write F_kappa(rho)=U_kappa(rho,0), rho>1. The fields are analytic in kappa on every fixed exterior compact set and continuous at0 uniformly on the whole plane. Their exact static trace and first derivative are
 F_0(rho)=1-(2/pi)arcsin(1/rho),
 partial_kappa F_kappa|_0=-(2i/pi)F_0(rho).
Nevertheless the map kappa -> F_kappa-F_0 is NOT differentiable at0 in L-infinity of the exterior plane. Thus compact-set analytic frequency dependence cannot be used as a global norm-analytic continuation of the positive trace. No failure of positivity at larger kappa is claimed.

Scope and antecedents: (A)'s small-size no-wall conclusion also follows from a coarse small-frequency coercive/energy argument, supplied below; it is not counted as a new original uniqueness result. The exact pointwise trace estimate, complete-wall flux test and actual failure of uniform norm differentiation are the bounded research content. The all-frequency sign, a global two-wall endpoint sequence, retained geometry for the established continuation, and the original alternative remain unresolved. No screen is promoted to an original counterpair, and no old verdict or WEB statement is a premise.

## proof
Sections1--5 prove(A), section7 proves(B), and section6 proves(C). Sections8--9 state the limitations and complete source applicability.
