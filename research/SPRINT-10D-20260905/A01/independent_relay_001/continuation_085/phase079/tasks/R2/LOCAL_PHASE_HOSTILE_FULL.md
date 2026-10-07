# C085 R2 independent hostile reconstruction of the local real-phase obstruction

RH_MODE=RETHLAS_ONLY. Role gpt-6-astra/ultra; effective backend UNVERIFIED. This text was derived after reading only the two exact staged root notes and the already completed R2 sphere proof. No R1 current draft has been read. The earlier independent judgment is preserved in LOCAL_PHASE_HOSTILE_INITIAL.md. No verifier is called by this author/reviewer.

## 1. Exact candidate scope

Assume a hypothetical distinct pair D1,D2 in the original full smooth class has equal complete complex far fields for the original coefficient-one p_d at fixed k,d. Write E for the unbounded common fluid and U for the actual common total field there. Choose a strict exposed original patch P of Gamma1 contained in G2, whose Gamma1 exterior half-collar belongs to E. Choose x0 in P with q=partial_nu1 U1(x0) nonzero.

The proposed conclusion is valid in the following precise form. In every nonempty open source region O contained in E, there is an open dense set of fixed centers z for which there exist a0>0 and a fixed neighborhood of the zero real normal graph over the complete Gamma1 such that, for every 0<a<a0 and EVERY smooth graph rho in that neighborhood,

    farfield(D1,rho union B_a(z); p_d)
       != farfield(D2 union B_a(z); p_d).

This quantifier is over an infinite-dimensional graph neighborhood. No continuity of rho as a function of a, no finite-dimensional chart, no injective shape derivative, and no estimate rho=O(a) is assumed. In the class retaining a pre-existing common background C unchanged, impose rho=0 on its boundary components. A broader one-sided whole-Gamma1 deformation statement is also mathematically valid, but should not be described as leaving C unchanged.

The other OLD obstacle D2 is fixed throughout. Only the same new ball is added to it. The theorem is not a statement about arbitrary simultaneous deformations of D1 and D2.

## 2. Legality of x0 and nonzero q

The complete R2 exposed-patch argument uses only the relative boundary of E inside a connected original exterior. It supplies P without any smoothness or finite-face assertion about the filled union. On P, U2 is an actual analytic Helmholtz solution on a FULL neighborhood because P lies in G2. Since U2 agrees with U1 on the E-side collar and the actual U1 trace is zero,

    U2(x0)=0,       grad U2(x0)=q nu1(x0).

Tangential derivatives are zero because the restriction to the smooth surface patch is zero. No U1 evaluation through D1 has been made.

The q trace cannot vanish on an entire exposed open patch. If it did, zero-extending the actual U1 through its original physical wall in a small patch ball would have zero value and zero normal-source distribution there. The extension would solve homogeneous Helmholtz in that ball, hence be analytic and vanish because it is zero on its material half. Continuation in connected G1 would force U1=0, contradicting its plane-wave behavior. Thus x0 with q nonzero exists. This uses a physical wall zero extension with its actual source, not an artificial homogeneous enclosure.

## 3. Radial phase test, including all possible zeros

For the FULL D2 Green function, normalized by L G2=-delta and outgoing exp(ikr)/r, define

    B(z)=Im[U(z) G2(x0,z) conjugate(q)],       z in E.              (11)

The point x0 is on the original Gamma1 and hence is not in E. Thus G2(x0,z), though singular at source x0 in the larger domain G2, is analytic on E. U and the product in (11) are real analytic on E. Neither the product nor its imaginary part is claimed to solve Helmholtz. A real-analytic identity is sufficient.

Suppose B vanishes on a nonempty open subset. Connectedness of E and real-analytic continuation give B=0 throughout E. Reciprocity gives G2(x0,z)=G2(z,x0). Its far field b(theta)=G2^infinity(theta,x0) is not identically zero: otherwise Rellich and continuation in connected G2 minus {x0} would force this point-source Green field to vanish, contradicting its genuine free singularity. Removing one point from an open connected subset of R3 preserves connectedness by a local spherical detour.

A nonzero continuous far field has a nonempty open nonzero set. Consequently one can choose theta with b(theta) nonzero and theta different from -d. Then lambda=k(1+d dot theta)>0. For all sufficiently large r, r theta lies in E, and the exact physical plane-plus-outgoing structure gives

    U(r theta)=exp(ikr d dot theta)+O(1/r),
    G2(x0,r theta)=exp(ikr)b(theta)/r+O(1/r^2).

The term formed from the scattered part of U times the Green field is O(1/r^2). Thus

    r U(r theta)G2(x0,r theta)conjugate(q)
        = c exp(i lambda r)+O(1/r),   c=b(theta)conjugate(q) !=0.   (12)

Choose r_n tending to infinity with lambda r_n+arg(c)=pi/2 modulo 2pi. The imaginary part of (12) tends |c|>0, contradicting B(r_n theta)=0. This rules out the only problematic radial direction theta=-d without any angular-support assumption. It also accounts for all zeros of U and G: they may make B zero at individual centers, but cannot make it zero on an open source set.

Therefore {z in E:B(z)!=0} is open and dense. In particular it meets every prescribed nonempty open O. Fix one such z for the rest of the argument. No subsequent center motion z(a) is allowed by this conclusion.

## 4. Actual C2 local remainder from the exact sphere inverse

Fix a compact closed neighborhood W of x0 contained in G2 and disjoint from z. Choose a positive source-ball radius r_z with closure(B_(r_z)(z)) disjoint from W and the complete D2. The R2 exact small-sphere construction provides the physical scaled density sigma_a=a q_a(z+a eta), satisfying its entire sphere equation, with

    ||sigma_a-U(z)||_L2(S2) <= C_sigma a,       0<a<a_sphere.       (13)

Its derivation in PROOF_v2 Sections 4-5 inverts the exact L2-to-H1 operator, includes every old D2 component through G2, and identifies q_a as the actual sphere normal derivative through interior small-ball uniqueness. Equation (13) is not a prescribed loading.

The actual physical field is exactly

    U2,a(x)=U2(x)-a integral_S2 G2(x,z+a eta)sigma_a(eta)dS_eta.     (14)

For multiindices |alpha|<=2 define finite constants

    M0=max sup_(x in W, y in B_(r_z)(z)) |partial_x^alpha G2(x,y)|,
    M1=max sup_(x in W, y in B_(r_z)(z)) |grad_y partial_x^alpha G2(x,y)|.

They are finite by actual separated-domain Green smoothness. Using (13), Taylor's formula in y and Cauchy-Schwarz on S2 gives the explicit estimate

    ||U2,a-U2+4pi a U(z)G2(.,z)||_C2(W)
       <= [sqrt(4pi) M0 C_sigma + 4pi |U(z)| M1] a^2.             (15)

Enlarging M0 if desired handles every a below a fixed smaller radius. This is a direct near-field estimate. No far-field smallness has been inverted. The only obstacle changing in (14)-(15) is the added ball; D2 and its arbitrary old background remain fixed.

For x(s)=x0+s nu1(x0) contained in W, Taylor expansion of the actual U2 and G2 gives

    U2,a(x(s))=q s-4pi a g+R(s,a),
    g=U(z)G2(x0,z),
    |R(s,a)|<=K(s^2+a|s|+a^2).                                (16)

All constants concern the fixed actual geometry, center and compact W. Only positive a are needed.

## 5. A quantitative zero-free fiber, without a displacement-rate assumption

Regard C as R2. The real linear map

    T:R2->C,       T(s,a)=q s-4pi g a

has determinant -4pi Im(g conjugate(q))=-4pi B(z), which is nonzero. Hence there is kappa>0 with

    |T(s,a)| >= kappa(|s|+|a|)       for all real s,a.            (17)

For example its least Euclidean singular value divided by sqrt(2) is a valid kappa. This is a two-variable finite matrix bound at one fixed point, not an inverse estimate for an infinite-dimensional shape derivative.

From (16), |R(s,a)|<=K(|s|+a)^2 for a>0. Choose delta,a0>0 with the full segment in W, all sphere conditions satisfied, and K(delta+a0)<=kappa/2. Then

    |U2,a(x0+s nu1)| >= (kappa/2)(|s|+a)>0,
           |s|<delta,   0<a<a0.                                (18)

This proves the required entire zero-free segment. In particular no putative zero can occur at a displacement s=a^beta, at a non-power-law rate, or along an arbitrary sequence, as long as s tends into the fixed segment. The original root argument that first derives s=O(a) from the real equation is also correct; (17)-(18) express the same obstruction more directly and quantitatively.

The local lower bound (18) is NOT a uniform far-field lower bound. Such a bound would require a separate stable continuation estimate and uniform control of the first member's geometry. This theorem only needs exact far-field equality to imply exact local equality.

## 6. Uniform access for all complete small graph functions

Use a global tubular neighborhood of the compact original smooth Gamma1 with normal coordinates F(y,t)=y+t nu1(y), |t|<tau. Fix a cutoff chi(t) equal to one on a smaller central interval and zero near the tube ends. If rho is real C-infinity and

    ||rho||_infinity ||chi'||_infinity < 1/2,

the map on the normal bundle

    (y,t) -> (y,t+chi(t)rho(y))

is a smooth diffeomorphism: for each y it is strictly increasing in t and fixes the ends, while its derivative matrix is triangular with last diagonal entry 1+chi'(t)rho(y)>0. Conjugating by F and extending by the identity gives an ambient diffeomorphism T_rho. It sends D1 to a bounded smooth obstacle D1,rho with the same connected exterior topology and displaces each point by at most ||rho||_infinity. In the central tube its exterior side is exactly t>rho(y).

Thus a sufficiently small C1 graph neighborhood certainly suffices. In fact this argument proves the same access statement for ALL smooth complete normal graphs with sufficiently small sup amplitude, even if their slopes or higher derivatives are large. This refinement is specific to a complete graph in a fixed global tube. It is NOT an inference from arbitrary C0 Hausdorff closeness, which could allow extra sheets or topology changes.

Choose an anchor b=x0+s_* nu1 in the old exposed positive collar, with 0<s_*<delta and inside the central tube. Choose the allowed graph bound below s_*/2. Choose a path from b to a fixed far-region point within E and avoiding z. This exists because E minus {z} is connected. The compact path has strictly positive distance from the old closed D1 and D2 and from z. Beyond its endpoint, append a path to infinity outside a ball containing the old obstacles, their allowed tube deformation and the added ball.

Choose the graph sup bound below half the compact path's material clearance, and choose a0 below half its source-center clearance and all geometric clearances to the source ball. Then that SAME path stays in the fluid of both D1,rho union B_a(z) and D2 union B_a(z), uniformly over every allowed rho. The open normal segment

    {x0+t nu1 : rho(x0)<t<=s_*}

lies on the exterior side of D1,rho, lies in G2 since the entire patch neighborhood was chosen there, and misses the inserted ball. It joins the moved graph point's fluid side to the anchor and the fixed path. Therefore the whole segment belongs to the UNBOUNDED common fluid of the two perturbed obstacles.

The new ball is disjoint from both obstacles for these uniform bounds. Each individual exterior remains connected: adding a compactly contained ball to a connected three-dimensional exterior admits local spherical path detours. Thus all obstacles compared are actually admissible, not merely formal graph boundaries.

If a common background C is to remain unchanged, simply restrict rho to vanish on its complete boundary components and take the tubular deformation to be the identity near C. No other change to the argument is needed.

## 7. Full nonlinear graph exclusion and terminal limitation

Suppose some allowed rho and 0<a<a0 yielded equal full complex far fields for the unchanged original p_d. Their outgoing difference vanishes by Rellich and analytic continuation on their unbounded common exterior. Section 6 places a genuine fluid-sided segment ending at

    x_rho=x0+rho(x0)nu1

in that component. The first member's complete physical Dirichlet trace is zero at x_rho. The second member's physical field U2,a is smooth in its true fluid neighborhood there. Taking the actual exterior trace along the segment therefore gives U2,a(x_rho)=0. This contradicts (18), since |rho(x0)|<delta.

The contradiction applies simultaneously to every graph in the fixed neighborhood, at every sufficiently small positive sphere radius. It therefore excludes infinite-dimensional graph repair at ANY displacement rate. It does not merely exclude a chosen finite chart or rho=O(a). Its main inputs are the fixed-plane radial phase forcing B nonzero in every source open region, the ACTUAL local sphere response, and the explicit unbounded-exterior access.

The first original open arrow remains unchanged: nonrepair after a specified new common ball with D2 otherwise fixed does not imply impossibility of the original hypothetical pair at a=0. No simultaneous two-member repair theorem, topology-changing theorem, moving-center theorem, or remote-endpoint exclusion is proved.

## 8. Hostile diagnostics and source status

The local auxiliary model F(s,a)=q(s-at), with t real, has exact zeros s=at; it corresponds to B=0 and shows why a nonzero transverse phase coefficient is essential. It is only a local algebraic test, not an admissible global scattering pair. If z were allowed to depend on a so that B(z(a))=O(a), the O(a^2) remainder could compete with the phase term, so the fixed-good-center quantifier cannot be dropped. If both old obstacles move, the second member's local first-order field changes and the coefficient in (16) is no longer fixed; this proof provides no exclusion in that larger class.

Actual native search_arxiv_theorems calls were performed for the radial phase and local small-ball/no-zero-fiber claims. Returned Calderon, elasticity and periodic-curve statements do not apply; no external theorem is used from them. The needed outgoing and Green facts are exactly those proved in R2 PROOF_v2. This audit required no new numerical surrogate and makes no empirical claim about an actual ambiguous pair.
