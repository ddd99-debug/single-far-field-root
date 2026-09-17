Run_id: 20260917T174646Z_b1d4c8b78cb5. Statement: # Actual remote-ball descent of a complete second-wall residual

Fix the ORIGINAL k>0 and d in S2, with coefficient-one plane p(x)=exp(ik d dot x). Let O be a nonempty bounded open one-sided C-infinity set, and A,C bounded open one-sided C-infinity sets, either of which may be empty, with closure(A) compactly contained in O and closure(C) disjoint from closure(O). Suppose D=A union C and Dplus=O union C have connected exteriors and are original admissible obstacles. No connectedness of their individual boundaries or solids is required. Let U_D=p+s_D be the ACTUAL outgoing sound-soft field, Sigma=boundary(O), f=U_D|Sigma, and J=integral_Sigma |f|^2 dS.

Use Phi_k(x)=exp(ik|x|)/(4pi|x|), so (Delta+k^2)Phi_k=-delta, and outgoing Dirichlet Green function G_D(x,y)=Phi_k(x-y)+the outgoing response with trace -Phi_k(.-y) on boundary(D). Define the outgoing residual field

  Z(c)=integral_Sigma G_D(x,c) conjugate(f(x)) dS_x,

for c in the exterior of D away from Sigma, with its continuous single-layer extension across Sigma.

(A) If J>0, the full outgoing far field Z^infinity is NOT identically zero. This is a statement about the ACTUAL full residual f, not injectivity for arbitrary surface densities. In distributional form on the exterior of D, (Delta+k^2)Z=-conjugate(f) delta_Sigma; Z vanishes on the entire boundary of D. All source and boundary terms are retained.

(B) For every fixed center c outside closure(D union O), and every sufficiently small epsilon>0 such that the ball is separated from both sets, the ACTUAL original-plane field for D_epsilon=D union B_epsilon(c) satisfies, in every fixed C^m norm on Sigma,

  U_(D_epsilon)=U_D-4pi epsilon U_D(c)G_D(.,c)+O(epsilon^2).

The constants may depend on this fixed geometry, center, k and m; no uniform estimate over unbounded families is asserted. In particular

  J(D_epsilon;Sigma)=J-8pi epsilon Re[U_D(c) Z(c)]+O(epsilon^2).

This uses an actual finite-radius sound-soft ball and the full interacting outgoing field, not a prescribed monopole as a substitute obstacle.

(C) If J>0, there exist centers arbitrarily far away for which EVERY sufficiently small positive epsilon gives a STRICT decrease of J. There also exist arbitrarily remote centers giving a strict increase. All new obstacles D_epsilon and O union C union B_epsilon(c) are admissible with the same fixed incident plane. More precisely choose theta!=-d with Z^infinity(theta)!=0. Along that ray the real part in (B) equals

  r^(-1) Re[exp(ik r(1+d dot theta)) Z^infinity(theta)]+O(r^(-2)),

so centers on suitable phase sequences give the two signs.

(D) At an ACTUALLY attained J=0, D and Dplus are an exact distinct original same-plane same-full-far-field pair, by restriction of the same physical field. Consequently any global minimizer of J among admissible finite common backgrounds C, closed under adding separated remote balls, must have J=0. Neither existence of a minimizer, infimum zero, compactness of minimizing sequences, a nonvanishing shell norm along a sequence, nor an original counterpair is asserted by (A)-(C). Descent alone does not prove the original alternative. These are tests toward a special counterpair, not restrictions substituted for full original uniqueness.


(E) An exact hostile endpoint test for this proposed construction: if A=B_a(o) and O=B_b(o), for ANY 0<a<b and any original common C satisfying the above separation and admissibility assumptions, J is strictly positive. Hence A union C and O union C never have equal full far fields for the SAME original coefficient-one plane. This holds without any symmetry, size or component-number assumption on C. In this fixed concentric-wall design, strict actual remote-ball descent exists at every member, but an exact zero is impossible and a global minimizer over the stated class of finite common backgrounds cannot be attained. This does NOT assert that the infimum is zero, classify any generated limiting sequence, or exclude nonround walls, coupled wall changes or arbitrary original pairs.
. Proof:
# Complete proof of S(A)-(D)

## Dependency boundary and conventions

Everything used below is provided here in the needed form. No phase010, phase020, phase033 or phase035 theorem, old verdict or hash is a premise. The earlier common-source discussion only motivated retaining C. We use the ordinary Sobolev and smooth traces on compact smooth surfaces, Green's formula, completeness of spherical harmonics, elementary Fredholm/Neumann inversion, and local elliptic regularity. The particular exterior and layer-potential consequences needed are derived below. There is no numerical cutoff, small residual certificate, analytic-family assumption or hidden prescribed incidence change.

The exterior of a set X means G_X=R3 minus closure(X). The normal nu_X points out of the solid. Phi_k=exp(ik|x|)/(4pi|x|) satisfies L_k Phi_k=-delta, L_k=Delta+k^2. All far fields use v(x)=exp(ikr)v^infinity(hat x)/r+O(r^-2). Complex products in Green's identity are bilinear unless a conjugate is displayed.

## Lemma 1. Exterior response, reciprocal Green kernel and local sources

For a bounded one-sided smooth obstacle X with connected exterior, every smooth Dirichlet datum g has a unique smooth outgoing Helmholtz solution v in G_X. It is smooth to the boundary, real analytic in the interior, and its local norms depend continuously on g. Empty X is interpreted by the free fundamental solution and the entire-outgoing uniqueness statement.

Here are the exact foundations. Uniqueness with zero trace follows by applying the sesquilinear Green identity outside X truncated by a large sphere. The boundary trace on X is zero; the imaginary part of the outer flux tends to k integral_S2 |v^infinity|^2. It follows that the far field is zero. Projecting outside a larger sphere onto spherical harmonics solves each radial ODE: the outgoing radial factor is a_lm h_l^(1)(kr), whose far-field coefficient is a nonzero constant times a_lm. Thus all coefficients vanish, and v=0 outside that sphere. Interior Helmholtz analyticity/unique continuation gives v=0 throughout connected G_X. The outgoing expansion and its differentiated large-r remainder follow either from the same radial expansion on two nested enclosing spheres or from Green representation with two fixed smooth Cauchy densities on an enclosing sphere.

For completeness existence is obtainable without an interior Dirichlet nonresonance assumption. Use the combined potential v=D_k mu-i eta S_k mu, eta a fixed nonzero real number, with S the single layer and D the double layer using the outward source normal. Its exterior trace operator is (1/2)I+K_k-i eta S_k. On a smooth compact surface the last two operators are compact on L2 (their kernels have at most the weak order 1/|x-y| singularity in local two-dimensional charts). For example cutoff truncation makes compact continuous-kernel operators and the weakly singular remainder is small in operator norm by the local integral bound O(cutoff); tangential regularity provides the usual trace interpretation. The operator is therefore Fredholm of index zero. If its trace is zero, exterior uniqueness gives v=0 outside. The single layer has continuous value and normal jump -mu, and the double layer has value jump +mu and continuous normal derivative. These jumps follow by integrating the Newton singularity over a local tangent disk; the difference from that singularity is weakly smoother and has no jump. Hence the interior field obeys v_minus=-mu and partial_nu v_minus=i eta v_minus. Taking the imaginary part of its interior Green identity gives eta integral |v_minus|^2=0 on the whole boundary. Both its value and normal trace vanish; extension by zero and interior unique continuation imply that the interior field and mu vanish. This argument applies on each solid component. Fredholm invertibility follows. Smooth data produce smooth densities by bootstrapping the weakly smoothing integral equation, or equivalently local elliptic Dirichlet regularity. The inverse bound gives the claimed continuity. This supplies exactly the outgoing response for the data below; no spectral condition on the obstacle interior is imposed.

Define G_D(x,y)=Phi_k(x-y)+H_D(x,y), where H_D is that outgoing response to -Phi_k(.-y). It is zero on boundary(D) as a function of x and is outgoing, with L_x G_D=-delta_y. On a compact set of y in the exterior separated from boundary(D), the boundary data and all their parameter derivatives are smooth and bounded, so differentiating the bounded response operator gives joint smoothness of H_D near any (c,c) with c in G_D. G_D(x,y)=G_D(y,x). To prove this reciprocity, apply bilinear Green's identity to the two point-source Green fields in a large exterior domain with small balls removed about their two distinct sources. The obstacle-boundary terms vanish by the zero values. The outer term tends to zero since the leading ik outgoing terms cancel without conjugation. The source-sphere terms, computed from 1/(4pi distance), are the two evaluations with opposite signs. They give the asserted symmetry. The coincident regular parts follow by limits where needed.

For a smooth density eta on Sigma disjoint from D, the potential integral_Sigma G_D(c,x)eta(x)dS_x is smooth on either side, continuous across Sigma, outgoing, and zero on boundary(D). Its distributional equation on G_D is L_k Z=-eta delta_Sigma and its normal jump, measured with nu_O, is partial_nu Z_plus-partial_nu Z_minus=-eta. These facts follow from the fundamental-solution singularity; H_D is smooth across Sigma. Differentiating under the integral is legitimate away from Sigma and the usual single-layer trace follows from the locally integrable 1/distance singularity. Smooth densities give smooth one-sided derivatives. These conventions keep the sign of every source term fixed.

Ordinary interior analyticity/unique continuation used above can be seen directly for the constant Helmholtz operator: in a ball separated from its enclosing integration surface, Green representation has a real analytic kernel in the observation point; its derivatives have local factorial bounds. A solution is therefore real analytic on interior balls. Vanishing on an open ball propagates through a chain of overlapping balls in a connected domain. Zero Cauchy data on a smooth boundary allow extension by zero as a weak homogeneous solution; local elliptic regularity then permits this interior argument. No equality in a disconnected inaccessible exterior is being assumed.

## Lemma 2. The actual residual source cannot be nonradiating

Let Sigma=boundary(O), f=U_D|Sigma, and Z be exactly the function in S. Reciprocity identifies its definition with the layer potential in Lemma1 with density conjugate(f). The physical U_D is smooth on a full neighborhood of Sigma, since both A and C are separated from it. In particular this density is smooth. All boundary/source statements in (A) now follow from Lemma1.

Suppose Z^infinity=0. The outgoing uniqueness continuation argument first gives Z=0 on G_(O union C), which is connected by the stated admissibility assumption. Indeed this is a subset of G_D outside the source Sigma, and Z solves the homogeneous equation throughout it. It follows in particular that its outer value and normal derivative are zero on the entire Sigma, approached from outside O. Continuity and the displayed jump give

  Z_minus|Sigma=0,
  partial_(nu_O) Z_minus=conjugate(f).             (1)

On Omega=O minus closure(A), Z and U_D solve the homogeneous Helmholtz equation, and both vanish on the full inner boundary of A. No connectedness of Omega is needed. Green's bilinear identity on all its components yields

  0=integral_partial(Omega) [U_D partial_nu Z-Z partial_nu U_D]
   =integral_Sigma f conjugate(f)=J.              (2)

The inner terms are zero because BOTH values are zero there; there is no discarded normal source. The outer terms use exactly (1). Thus J>0 implies Z^infinity not identically zero. This is not an assertion about arbitrary surface loads: for a general eta the last integral would be integral f eta, which need not force eta=0. It is the complete actual residual density conjugate(f) that makes (2) positive. This proves (A).

## Lemma 3. The actual small-ball response with the preexisting obstacle retained

Fix c outside closure(D union O). Shrink epsilon so that its closed ball is separated from these sets. Seek the correction v_epsilon to U_D as the background Green single layer

  v_epsilon(x)=integral_boundary(B_epsilon(c)) G_D(x,y) sigma_epsilon(y)dS_y.

It is exactly outgoing and zero on every preexisting component of boundary(D). The unknown density is chosen to make its ball trace -U_D, so that the full field has zero trace on ALL boundaries. This representation incorporates the interaction with A and C through the full G_D, not through a free-space substitute.

Scale y=c+epsilon eta, x=c+epsilon xi, with eta,xi in S2, and set tau_epsilon(eta)=epsilon sigma_epsilon(c+epsilon eta). The exact ball trace operator on tau is

  T_epsilon tau(xi)=epsilon integral_S2 G_D(c+epsilon xi,c+epsilon eta)tau(eta)dS_eta.

Let T0 have kernel 1/(4pi|xi-eta|). As an operator from L2(S2) to H1(S2), T0 is an isomorphism: its multiplier on degree-l spherical harmonics is 1/(2l+1), and these multipliers are comparable to (1+l(l+1))^(-1/2). For clarity that multiplier follows by solving the Newton single-layer potential of one harmonic: the interior and exterior harmonic radial terms are proportional to r^l and r^(-l-1); continuity and normal jump -Y_lm give the common boundary coefficient 1/(2l+1). Completeness and the standard spectral norm definition of H1 give the bounded inverse. In particular T0(1)=1.

The perturbation satisfies

  ||T_epsilon-T0||_(L2->H1)=O(epsilon).           (3)

Here is a direct norm justification. The free-space difference kernel is

  [exp(ik epsilon q)-1]/(4pi q), q=|xi-eta|,

which is ik epsilon/(4pi)+O(epsilon^2 q). Its weak tangential xi derivative is bounded by O(epsilon^2), since q is Lipschitz with gradient bounded by1 and differentiating the canceled quotient leaves an O(epsilon^2) term, uniformly for 0<=q<=2. The background contribution is epsilon H_D(c+epsilon xi,c+epsilon eta), with value O(epsilon) and tangential derivative O(epsilon^2), by Lemma1. Thus the kernel and its first weak tangential derivatives are L2 on S2 times S2, with norm O(epsilon). Cauchy--Schwarz bounds the induced operator into H1 and proves (3). This argument has no high-mode truncation.

The Neumann series for T0^(-1)T_epsilon therefore converges on L2 for sufficiently small epsilon, with a uniform inverse bound as epsilon tends to zero for this fixed c,D. The exact data are

  -U_D(c+epsilon xi)=-U_D(c)1+O(epsilon) in H1(S2).

Consequently the exact solution of the boundary equation has

  tau_epsilon=-U_D(c)1+O(epsilon) in L2(S2),
  integral_S2 tau_epsilon=-4pi U_D(c)+O(epsilon).   (4)

The layer constructed with this density solves the outgoing Dirichlet problem on G_(D union B_epsilon(c)) with trace zero on D and -U_D on the new ball. Its sum with U_D is therefore precisely the ACTUAL physical original-plane total field by exterior uniqueness. The representation density may initially be read in L2; the smooth boundary data and elliptic regularity give the physical smooth solution. No exterior singular point source has been introduced.

For x on Sigma, separated from c, all fixed numbers of x derivatives of G_D(x,c+epsilon eta) equal those of G_D(x,c)+O(epsilon), uniformly in eta. Rescaling the integral and using (4) gives in every fixed C^m(Sigma) norm

  v_epsilon(x)=-4pi epsilon U_D(c)G_D(x,c)+O(epsilon^2). (5)

All constants in (3)-(5) are finite for the fixed configuration and center, and are not asserted uniform as c, C or the geometry changes. Squaring the full trace and integrating gives

  J(D_epsilon;Sigma)-J
    =2 Re integral_Sigma conjugate(f) v_epsilon+integral_Sigma |v_epsilon|^2
    =-8pi epsilon Re[U_D(c)Z(c)]+O(epsilon^2).       (6)

This proves (B), including the actual coefficient, sign, conjugation and whole-wall interpretation.

## Lemma 4. Radiation and the prescribed incoming plane force both signs

Assume J>0. By (A) and continuity of the far field there is theta in S2 with theta!=-d and a=Z^infinity(theta)!=0. Such a direction exists because a nonzero continuous function cannot be supported at the single point -d. On the ray c=r theta, outside an enclosing ball, the physical and residual fields satisfy

  U_D(r theta)=exp(ik r d dot theta)+O(r^-1),
  Z(r theta)=exp(ikr)a/r+O(r^-2).

Their product has exactly the asymptotic in S(C). The O(r^-2) includes the scattered-background times residual-field product, so no physical background term was discarded. Put omega=k(1+d dot theta)>0. If a=|a|exp(i beta), choose radii r_n=(2pi n-beta)/omega tending to positive infinity. The real part of the product is |a|/r_n+O(r_n^-2)>0 for large n. Radii r'_n=(2pi n+pi-beta)/omega give the opposite sign. These are actual physical sampling points; no opposite incidence or changed plane coefficient is used.

Choose one of the positive-sign centers beyond any prescribed enclosing ball. By (6) every sufficiently small positive epsilon makes J strictly smaller. The negative-sign centers make it strictly larger. The O(epsilon^2) estimate suffices for an actual finite epsilon: if the absolute value of the first coefficient is b>0 and the remainder is bounded by M epsilon^2, take 0<epsilon<b/(2M), additionally respecting the separation and operator-invertibility bounds. When M=0 only those latter bounds are needed. No finite-precision sign test is involved.

Adding a separated ball in the free region beyond an enclosing sphere preserves the one-sided C-infinity boundaries and connected exteriors of both D and O union C. To see connectedness directly, connect any two points in the original exterior by a path; any portion entering the new closed ball can be replaced by a detour in a slightly larger concentric shell that is entirely disjoint from the old obstacles. The shell is connected in R3 and can also connect points initially near the new boundary to the unchanged exterior. The obstacle remains bounded with one additional component. This proves (C).

## Main physical application and exact stopping boundary

If J=0 at an ACTUAL configuration, continuity gives U_D=0 on the whole Sigma. The exterior G_(O union C) is contained in G_D; restriction of the same U_D there solves Helmholtz with the same coefficient-one p, the same outgoing scattered part, zero on Sigma and zero on every C boundary. By uniqueness it is the physical field of O union C. The two far fields are exactly equal. The obstacles are distinct: closure(A) lies strictly inside the nonempty O and C is disjoint from closure(O), so O minus closure(A) has nonempty interior. If a common far field were zero, Rellich would make the outgoing part zero, and p, which has modulus1, could not have zero trace on the nonempty boundary of O union C. Thus the common scattered field is nonzero as well, although original alternative B does not need that as an extra assumption.

Now consider the class of all admissible finite smooth common backgrounds C disjoint from closure(O), with A and O fixed and the two indicated exteriors connected. If a global minimum of J were attained at a positive value, (C) would produce another member with a smaller value. Therefore every ACTUALLY attained global minimum has J=0 and supplies the pair just proved. This is NOT an existence theorem for a minimizer or a zero. It does not show that the infimum is0, that a descent sequence has bounded support or controlled topology, or that any limiting object is admissible. All these distinctions are essential to (D), which is now proved.

## Exact physical countercheck and primary literature

For a normalization/sign countercheck take A=C=empty and O=B_b(0). Then U_D=p and J=4pi b^2. Direct integration of the free Green far field gives

  Z^infinity(theta)=b^2 sin(kb|theta+d|)/(kb|theta+d|),

with its continuous value b^2 when theta=-d. This follows by aligning the polar axis of the spherical integral with theta+d: integral_S2 exp(-it cos alpha)dS=4pi sin(t)/t. Directions sufficiently close to, but different from, -d therefore have a positive nonzero coefficient and omega>0. The two remote phase sequences above give actual strict decreases/increases for a small ball, confirming that the sign mechanism is not relying on a nonexistent background source or a hidden conjugation. This is an actual one-obstacle perturbation test, NOT a two-obstacle equality or a zero of J.

The small-sound-soft-body capacity expansion and forward/adjoint products are established background techniques, not new discoveries claimed here. Primary grounding read: A. G. Ramm, Wave scattering by small bodies of arbitrary shapes, arXiv:math-ph/0011034v1, paper_id Ramm2000, Section2 equations(3)-(7),(14)-(15) and their derivation. Its scalar outgoing single-layer formulation uses the same Phi normalization and derives leading sound-soft amplitude -C u0/(4pi), with C the electrostatic capacity (4pi epsilon for a ball). It treats a small body with a local incident field; it does not supply the present actual-residual nonradiation contradiction, arbitrary preexisting Dirichlet background estimates, or a counterpair. The relevant complete primary derivation was read through the web PDF text. Two ordinary public PDF-download attempts returned HTTP406 and are retained in DL/DL2; no unavailable external proof is used as a black box. Lemma3 supplies the complete needed fixed-background estimate independently, including its operator norm and source reconstruction. Native theorem search and actual public primary responses are retained in TOOLS.

No numerical computation or installation is required to reproduce the proof: the sphere multiplier, kernel bounds, jump identity and phase sequences are explicit. No Horizon/Lean verification, original full-class uniqueness, actual original counterpair or final original-scope nonauthor audit is claimed. The theorem provides a physical descent action at every positive residual; attaining a zero remains unproved.


# Additional full physical endpoint argument for (E)

# Hostile physical endpoint test: a common exterior background cannot complete two fixed concentric walls

The following is the complete proof of additional claim (E); every needed exterior foundation is given above, not imported by verdict.

Fix the same original k,d and coefficient-one p. Let A=B_a(o), O=B_b(o), 0<a<b. Let C be any bounded smooth one-sided common obstacle with closure(C) disjoint from closure(O), such that A union C and O union C are admissible with connected exteriors. Claim: their full far fields cannot agree. Equivalently the ACTUAL field U of A union C cannot have zero trace on the whole sphere r=b. There is no size, symmetry, number-of-components or small-scattering assumption on C. This is a special original-incidence exclusion, not full-class uniqueness.

Suppose U vanished on both spheres. The actual connected shell a<r=|x-o|<b contains no C. Smoothness and spherical harmonics give the complete expansion

  U(r,theta)=sum_(l>=0) sum_(m=-l)^l u_lm(r)Y_lm(theta),

where each radial coefficient solves

  -(r^2 u_lm')'+l(l+1)u_lm=k^2 r^2 u_lm,
  u_lm(a)=u_lm(b)=0.                                (E1)

Multiplying by conjugate(u_lm) and integrating shows

  integral_a^b r^2|u_lm'|^2 + l(l+1) integral_a^b |u_lm|^2
       =k^2 integral_a^b r^2 |u_lm|^2
       <=k^2 b^2 integral_a^b |u_lm|^2.

Therefore every degree with l(l+1)>k^2 b^2 is identically zero. Only finitely many angular degrees remain. This is an all-mode estimate, not a cutoff approximation. At each remaining l, the radial solution with zero value at a is one-dimensional, since the real second-order ODE with both initial value and derivative zero has only the zero solution. A convenient nonzero solution is

  phi_l(r)=j_l(kr)y_l(ka)-y_l(kr)j_l(ka),

where j_l,y_l are spherical Bessel/Neumann functions. Their Wronskian j_l(z)y_l'(z)-j_l'(z)y_l(z)=1/z^2, obtained from the radial ODE and the sine/cosine base solutions or their recurrence, makes phi_l'(a) nonzero. Thus the ACTUAL shell field equals a finite sum

  V(x)=sum_(finite l,m) c_lm phi_l(|x-o|)Y_lm((x-o)/|x-o|). (E2)

Every summand solves Helmholtz on R3 minus {o}, so V is defined and smooth throughout the exterior of A, including the exterior of A union C. On that connected physical exterior, U-V is a homogeneous Helmholtz solution, vanishes on the nonempty shell, and hence vanishes everywhere by interior unique continuation. This is not an assumed equality in an inaccessible cavity; the shell belongs to G_(A union C), and V has a genuine global continuation there. Nor have the C sources been deleted by a moment argument: the actual field equality follows directly from the exhibited continuation of its full shell restriction.

For each fixed l, j_l(kr) and y_l(kr) are O(1/r) at real infinity. This follows directly from j0=sin(kr)/(kr), y0=-cos(kr)/(kr) and the usual finite-order recurrence, or their finite sine/cosine-over-r formulas. All Y_lm are bounded on the unit sphere. The finite sum V is therefore O(1/r), uniformly in direction. But the actual physical total U=p+s has |p|=1 and s=O(1/r). It cannot be O(1/r). Contradiction.

If the full far fields of the two actual obstacles were equal, Rellich and connectedness of G_(O union C) would identify their fields there. The outer member's whole zero trace, together with smoothness of U across r=b, would imply the forbidden trace U|_(r=b)=0. Conversely that zero trace would give equality by outgoing uniqueness. Thus the proof excludes exactly the original physical endpoint stated.

In particular every finite sequence of actual remote-ball descents in S(C), when A,O are these fixed balls and C is kept outside O, has J>0 at every stage. The descent mechanism and the strict absence of an attained zero coexist on actual original-plane fields. This is the concrete reason that descent, without the needed geometric variation/attainment proof, is not a counterpair construction. The conclusion does not prohibit nonconcentric or nonround walls, coupled changes of A/O, or other original methods. The old auxiliary two-ball incidences have no coefficient-one incoming plane and do not contradict it.

Foundations are the outgoing/unique-continuation arguments supplied in full in P. The additional radial ODE and energy argument above are complete and independent of old certificate outputs or verifier verdicts. No new computation, external theorem, source truncation or old unchanged certificate replay is required.


Use AGENTS.md to verify the above proof for the statement.