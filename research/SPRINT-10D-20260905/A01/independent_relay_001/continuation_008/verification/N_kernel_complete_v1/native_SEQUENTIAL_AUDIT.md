# Sequential proof audit

Run: 20260908T215809Z_7b06b681cccf

## 1. Statement — hypothesis and scope extraction

Status: checked. Critical errors: 0. Gaps: 0.

1. The parameter k is an arbitrary positive real number, fixed throughout. N=128, c in {0,1/100}, the angular grid, weights, two radial root intervals and corresponding actual obstacles are frozen.
2. E_k contains every global complex C-infinity Helmholtz solution on R^3, without any growth or Herglotz assumption. The target is the exact kernel equality over this entire space, followed by injectivity of the finite-measure Fourier extension and measure-class consequences.
3. Equality means equality of complete complex outgoing far fields for the same incident field, with zero total Dirichlet trace on each whole obstacle boundary.
4. Claims about L1, L2 and smooth densities are restrictions of the relative linear far-field map; measure statements use complex finite Borel measures with respect to the ordinary surface-area measure dS.
5. The original arbitrary-obstacle single-plane problem is explicitly excluded from the claimed conclusion. No original-target claim or prior verifier label is assumed.

## 2. Opening scope declarations and def:angular-grid

Status: checked. Critical errors: 0. Gaps: 0.

1. The proof is nonempty, usable mathematical Markdown; its author-preparation and prior-log remarks are not premises.
2. h=pi/N, theta in (0,pi), and the 2N azimuths are distinct modulo 2pi. Distinct theta determines the third coordinate, and nonzero sin(theta) makes distinct azimuths distinct nodes. Hence exactly 2N^2=32768 nodes.
3. All c_ab=pi sin(theta_a)/(4N^2)>0. Under a'=N-1-a, theta'=pi-theta; under b'=b+N modulo 2N, phi'=phi+pi modulo 2pi. Thus omega'=-omega and weights are equal.
4. Pairing antipodes cancels imaginary parts, giving the displayed real cosine expression on real y.
5. Every exponential has Delta_y exp(i y dot omega)=-|omega|^2 exp(i y dot omega)=-exp(i y dot omega); finite sums are entire real analytic. Scaling y=kx yields Delta_x v=-k^2 v.

## 3. lem:tensor-midpoint

Status: checked. Critical errors: 0. Gaps: 0.

1. On each cell, the Taylor remainder bound is |f(t)-f(m)-f'(m)(t-m)| <= M (t-m)^2/2. The odd linear term integrates to zero, while integral (t-m)^2/2=h^3/24.
2. Summing length L/h cells gives L h^2 M/24. This is valid for the real-valued applications here, and also for complex C2 functions via the modulus remainder.
3. Writing I_theta I_phi-Q_theta Q_phi=(I_theta-Q_theta)I_phi+Q_theta(I_phi-Q_phi) is exact.
4. The first term is bounded by pi h^2(2pi M_theta)/24, since differentiation commutes with the compact phi integral; the second by pi(2pi h^2 M_phi/24), since theta weights are positive and sum to pi.
5. Dividing by 4pi gives pi h^2(M_theta+M_phi)/48=pi^3(M_theta+M_phi)/(48N^2). No mixed derivative bound is needed.

## 4. lem:uniform-radial-approximation

Status: checked. Critical errors: 0. Gaps: 0.

1. Rotation invariance of dS reduces the cosine average to (1/2) integral_-1^1 cos(rt)dt=sin(r)/r, with its continuous value 1 at r=0. Compact smooth integration permits radial differentiation.
2. For A=eta dot omega, the unit-vector geometry bounds |A|, |A_theta|, |A_phi|, |A_thetatheta| and |A_phiphi| by 1; the displayed second-derivative formulas justify both nontrivial bounds.
3. For F=b(A)sin(theta), F_thetatheta=b'' A_theta^2 sin(theta)+b' A_thetatheta sin(theta)+2 b' A_theta cos(theta)-b sin(theta), so the bound is ||b''||+3||b'||+||b||. F_phiphi gives ||b''||+||b'||.
4. For b(t)=cos(rt), the norms are at most 1,R,R^2, giving total 2R^2+4R+1.
5. For b(t)=-t sin(rt), b'=-sin(rt)-rt cos(rt) and b''=-2r cos(rt)+r^2 t sin(rt), giving 1,1+R,2R+R^2 and total 2R^2+8R+5.
6. Q_N(F)/(4pi) equals the displayed angular-grid field exactly, because h^2/(4pi)=pi/(4N^2); the differentiated quadrature likewise equals the radial derivative of V.
7. At R=7 the polynomials are 127 and 159. pi^3<32 makes the respective bounds strictly 127/24576 and 53/8192, both below 1/100. Bounds are uniform in eta and r in [0,7].

## 5. lem:two-uniform-zero-shells

Status: checked. Critical errors: 0. Gaps: 0.

1. For n=1,2 and |s|<=1/4, r=n pi+s lies strictly between 11/4 and 7, using 3<pi<22/7.
2. j'(r)=(-1)^n(r cos(s)-sin(s))/r^2. cos(s)>=1-s^2/2>=31/32 and |sin(s)|<=1/4 imply (-1)^n j'(r)> (31/32-1/11)/7=309/2464>1/8.
3. At endpoints, |j(r)|=sin(1/4)/r>(1/4-(1/4)^3/6)/7=95/2688>1/32. The lower sign is (-1)^(n+1), upper sign (-1)^n.
4. The uniform value error <1/100<1/32 preserves these nonzero signs; the derivative error <1/100 preserves strict signed monotonicity, with the stated margin >1/8-1/100.
5. Continuity and opposite endpoint signs yield an interior root, and monotonicity excludes every other root in the full interval.
6. V(r eta) is real analytic in every analytic sphere chart and has nonvanishing r derivative at the root. The real-analytic implicit function theorem applies locally; interval uniqueness identifies overlapping local roots, producing global analytic rho_n.

## 6. lem:exact-admissible-obstacles

Status: checked. Critical errors: 0. Gaps: 0.

1. The positive uniform lower radius supplies an open ball about 0 contained in D_n; continuity of rho supplies openness away from 0, and the uniform upper radius supplies boundedness.
2. The radial graph is injective with continuous analytic inverse x/|x| on its image. Its differential is k^-1[(d rho)(xi)eta+rho xi]; perpendicular radial/tangent terms and rho>0 show injectivity.
3. Consequently the graph is a compact embedded real-analytic sphere. The function f_n=k|x|-rho_n(x/|x|) is real analytic near it, with directional radial derivative k>0, so its gradient is nonzero and the domain occupies one side.
4. The radial inequality and continuity identify the graph as the complete boundary and its non-strict inequality as the closure. Thus no extra component or hidden boundary is omitted.
5. Every exterior point can move outward along its fixed direction to an enclosing sphere, wholly in the exterior. Connecting along that sphere proves path connectedness.
6. rho_1<pi+1/4<2pi-1/4<rho_2 gives strict containment of the closed smaller obstacle in the larger. Exact root equations give V(kx)=0 on both whole boundaries.

## 7. lem:physical-zero-scattering

Status: checked. Critical errors: 0. Gaps: 0.

1. The zero scattered field solves the homogeneous Helmholtz equation, is outgoing and gives total trace V(kx)=0 on both complete boundaries. This is an exact exterior solution.
2. For the difference w of two outgoing solutions with the same Dirichlet data, Green identity on the exterior truncated by S_R gives Im integral_(S_R) conjugate(w) partial_r w=0; the inner boundary term vanishes because w=0.
3. The outgoing far-field expansion turns the limiting imaginary flux into k integral_(S^2)|w_infinity|^2. Real k>0 therefore forces the full far field to vanish.
4. Outside an enclosing sphere, projection onto each spherical harmonic solves the radial Helmholtz ODE. The outgoing condition removes incoming Hankel solutions; the remaining h_l^(1) has nonzero outgoing leading coefficient. Zero far-field coefficients force all radial coefficients to vanish.
5. Unique continuation for constant-coefficient Helmholtz then extends zero through the connected exterior. This uniqueness does not impose an interior Dirichlet spectral restriction.
6. The zero solution is thereby the unique physical scattered field and the common full complex far field is exactly zero.

## 8. lem:atomic-incidence-is-not-regular-herglotz

Status: checked. Critical errors: 0. Gaps: 0.

1. L2(S^2,dS) embeds into L1 because dS(S^2)=4pi is finite. Thus lambda=mu-g dS is a finite complex measure.
2. Compact sphere support and finite total variation justify every derivative and the locally uniformly convergent exponential series. Its Fourier extension W is real analytic on connected R^3.
3. Agreement on any nonempty open subset makes W vanish globally by the real-analytic identity theorem.
4. At zero, partial^alpha W=(ik)^|alpha| integral omega^alpha d lambda. Since k>0, all polynomial moments vanish.
5. Restrictions of real coordinate polynomials form a unital real subalgebra separating points of the compact sphere. Real Stone-Weierstrass gives uniform density in real continuous functions; complexification gives all complex continuous functions.
6. Integration against a finite complex measure is continuous in the uniform norm; all continuous integrals therefore vanish. Finite Borel measures on this compact metric space are regular, so uniqueness gives lambda=0.
7. An angular-grid singleton has mu-mass c_ab>0 and g dS-mass 0, contradiction. No boundary matching or density assumption was used to infer a growth property.

## 9. def:nonzero-common-scattering

Status: checked. Critical errors: 0. Gaps: 0.

1. The normalized spherical exponential average equals sinc by symmetry (the sine integrand cancels); hence H_lambda=V(kx)+ic j(k|x|) for lambda=mu+(ic/(4pi))dS.
2. The displayed sinc series has only powers of x dot x and converges everywhere, including 0. Alternatively its sphere integral directly proves the entire Helmholtz property.
3. s_c=-c exp(ik|x|)/(k|x|) solves the radial outgoing Helmholtz equation off 0; W_c is real analytic there and also solves Helmholtz after scaling.
4. The identity ic sin(t)/t-c[cos(t)+i sin(t)]/t=-c cos(t)/t is exact, so v_c+s_c=W_c(kx). Its only possible singularity is at 0, which later lies inside both obstacles.

## 10. lem:nonzero-root-control

Status: checked. Critical errors: 0. Gaps: 0.

1. On I_1 and I_2, 11/4<r<7. The value error is <1/100+(1/100)(4/11)=3/220<1/50.
2. d[-c cos(r)/r]/dr=c[sin(r)/r+cos(r)/r^2], giving derivative error <1/100+(1/100)(4/11+16/121)=181/12100<1/50.
3. The sinc endpoint magnitudes >1/32 exceed this value error, preserving opposite endpoint signs. Its signed derivative >1/8 and derivative error <1/50 yield the stated positive monotonicity margin.
4. An exact interior root exists by continuity and is unique by strict monotonicity. Nonzero radial derivative and real analyticity off 0 permit the analytic implicit function theorem in sphere charts; uniqueness patches those local roots globally.

## 11. lem:nonzero-admissibility-and-physical-field

Status: checked. Critical errors: 0. Gaps: 0.

1. The exact radial functions have the same positive lower and finite upper bounds as in the zero case; the proof of openness, boundedness, complete radial boundary, analytic embedding and a nonzero defining-function gradient applies verbatim with the displayed c-dependent quantities.
2. Outward radial paths and a common large sphere prove connected exteriors. The pointwise uniform radial gap proves closure(D_(1,c)) subset D_(2,c) and excludes 0 from both exteriors.
3. On each entire boundary W_c(kx)=0, and v_c+s_c=W_c(kx). Thus the same s_c meets each exact Dirichlet datum.
4. The radial identity for exp(ikr)/r gives the Helmholtz equation in each exterior. Direct differentiation gives partial_r s_c-ik s_c=c exp(ikr)/(k r^2), whose Sommerfeld quantity r times this tends to zero uniformly.
5. Exterior uniqueness already proved identifies s_c as the actual scattered solution. The exact equality s_c(r eta)=exp(ikr)(-c/k)/r gives full far field -c/k, nonzero since c=1/100 and k>0.

## 12. lem:nonzero-incidence-still-singular

Status: checked. Critical errors: 0. Gaps: 0.

1. Every singleton has zero dS mass; lambda retains exactly the 32768 masses c_ab. The finite node set is dS-null, so mu is precisely the singular part and the other part has smooth density ic/(4pi).
2. If v_c had a local L2 Herglotz representation, subtracting the constant L2 density ic/(4pi) would give one for V(kx), contradicting the preceding injectivity/atomic lemma.

## 13. thm:nonzero-actual-obstacle-relative-kernel and its scope/reproducibility paragraphs

Status: checked. Critical errors: 0. Gaps: 0.

1. The theorem selects exactly the already constructed lambda, v_c, s_c and nested actual obstacles with c=1/100; all geometric, scattering and angular-measure properties are supplied by preceding proofs.
2. Equal nonzero far fields mean lambda is in the relative map's kernel despite each individual far field being nonzero. The L2-density exclusion is supported by the explicit atomic injectivity proof.
3. The claim refutes the specifically stated inference from equality of nonzero far fields to regular incident angular density; it neither asserts a single incident plane nor removes the added smooth part.
4. Rotations bijectively preserve the finite support cardinality, and nonzero scalar multiplication cannot cancel any of its distinct atoms. Thus these operations cannot reduce the incidence to one delta mass.
5. Prior script logs, copies, parent-verifier provenance and frozen files are explicitly non-premises; no claim in this construction depends on executing or trusting them. The analytic displayed inequalities and formulas carry the proof.

## 14. Classical solvability convention used in the kernel argument

Status: checked. Critical errors: 0. Gaps: 0.

1. With Phi_k=exp(ik|x-y|)/(4pi|x-y|), source outward normal, and exterior +, the double-layer value jump is gamma_+D-gamma_-D=I, the single-layer value jump is zero, the single-layer normal jump is partial_nu^+S-partial_nu^-S=-I, and the double-layer normal jump is zero. These conventions are mutually consistent.
2. The real singular principal part is the Laplace kernel. The difference (exp(ikr)-1)/(4pi r) has no layer jump; smooth-surface cancellation nu_y dot (x-y)=O(|x-y|^2) reduces K to weak order-one singularity, as for V. On a compact smooth surface these operators regularize and are compact on C^(0,alpha), 0<alpha<1.
3. A=(1/2)I+K-i eta V is a nonzero scalar identity plus compact, hence Fredholm of index zero.
4. For a density in the kernel, (1/2)phi=-(K-i eta V)phi provides regularity bootstrap. Thus the subsequent classical interior traces and Green identity are legitimate; for general smooth data the same equation bootstraps the solution density. The proof explicitly includes this smoothing/regularity premise.
5. If v=Dphi-i eta Sphi has zero exterior trace, exterior uniqueness gives v_+=0. The value jump gives v_-=-phi. The normal jump of v is i eta phi, hence 0-partial_nu^-v=i eta phi and partial_nu^-v=-i eta phi=i eta v_-.
6. Interior Green identity has real volume integral. Its boundary imaginary part is eta integral |v_-|^2, so eta>0 makes the interior Dirichlet trace zero and Robin then gives the normal trace zero.
7. Zero extension of this interior field has no boundary delta terms because both Cauchy traces vanish. Elliptic regularity and unique continuation make it zero globally; phi=-v_-=0.
8. Fredholm index zero plus injectivity yields surjectivity and bounded inverse on the chosen Holder space. Smooth datum produces a smooth exterior solution, outgoing because both potentials use Phi_k. No interior eigenvalue exclusion and no incident growth bound were added.

## 15. Notation for the two exact pairs

Status: checked. Critical errors: 0. Gaps: 0.

1. The assignment rho_(n,0)=rho_n and W_0=V identifies the original c=0 construction exactly with the unified notation. lambda_0=mu, v_0=V(kx), s_0=0 in the relevant exteriors.
2. For c=1/100 every symbol refers to the explicitly proved nonzero construction. k, root intervals, normalization, node weights and obstacles are unchanged.

## 16. lem:strict-positive-shell

Status: checked. Critical errors: 0. Gaps: 0.

1. The positive smooth rho functions and their positive separation make the displayed affine radial parametrization bijective with smooth inverse (direction, affine radial parameter); its differential is nonsingular since radial thickness and radius are positive. Thus Omega_c is a connected smooth bounded shell with exactly the two disjoint boundary spheres.
2. On the portion after rho_1 within I_1, (-1)^1 partial_r W>0 means W is strictly decreasing, so W<0. On the portion before rho_2 within I_2 it is strictly increasing and W<0.
3. The middle interval [pi+1/4,2pi-1/4] is inside (11/4,7). There sin(r)<=-sin(1/4), and sin(1/4)>95/384, so j(r)<-95/2688 (using r<7 with the negative sign correctly).
4. For either c, the middle value error is <1/100+(1/100)(4/11)=3/220; 3/220<95/2688. Hence W_c<0 on the whole middle interval as well. These three portions cover every point between the two exact roots.
5. Therefore psi_c=-W_c(kx) is real and strictly positive everywhere in the shell. The origin is separated from its closure, making psi smooth on a neighborhood of the closure and a Helmholtz solution there.
6. The exact root equations give both complete zero traces. Nonzero dimensionless radial slope becomes nonzero physical radial derivative after multiplication by k>0. A nonzero gradient follows; the constant boundary trace forces the gradient to be normal. Thus every boundary zero is simple.

## 17. lem:positive-state-Cauchy-rigidity

Status: checked. Critical errors: 0. Gaps: 0.

1. In the interior psi>0 makes w=u/psi a well-defined smooth complex function.
2. At each boundary point grad psi is nonzero, and the defining function psi gives local coordinates (y,t) with t=psi and interior t>0. Smoothness up to the boundary supplies a one-sided smooth coordinate expression.
3. Since u(y,0)=0, the fundamental theorem of calculus gives u(y,t)=t integral_0^1 partial_t u(y,st)ds. The right-hand quotient is smooth up to t=0, for complex u as for its two real parts.
4. These local quotient extensions equal u/psi inside and therefore agree on overlaps. Compactness provides smooth w on the closed bounded domain, with bounded first derivatives.
5. psi^2 grad w=psi grad u-u grad psi. Taking divergence cancels the cross terms, leaving psi Delta u-u Delta psi=0 by the two identical Helmholtz equations.
6. Multiplication by conjugate(w) and integration by parts yields integral psi^2 grad w dot grad conjugate(w)=boundary integral psi^2 conjugate(w)partial_nu w=0.
7. Because psi is real and w is complex, the interior integrand is precisely psi^2 sum |partial_i w|^2, nonnegative. The boundary term vanishes from psi=0 and bounded w and derivatives.
8. Positivity in the interior and continuity force grad w=0 pointwise; connectedness makes w a constant complex number. There is no invocation of an unproved eigenspace simplicity assumption or division by a nonsimple zero.

## 18. lem:global-entire-outgoing-rigidity

Status: checked. Critical errors: 0. Gaps: 0.

1. For a globally smooth Helmholtz solution and real k, Green identity on every ball gives zero imaginary boundary flux, since the interior energy is real and there is no inner singularity or boundary.
2. The outgoing condition outside a ball permits the usual outgoing exterior expansion and its far-field flux limit k integral |F_f|^2. Thus k>0 gives F_f=0.
3. The spherical harmonic radial ODE outside that ball, with only h_l^(1) allowed by the outgoing condition and nonzero leading far-field coefficient for each l, then forces f=0 outside.
4. Analytic regularity and unique continuation of the constant-coefficient Helmholtz equation give f=0 throughout R^3. The global field is not assumed bounded or Herglotz; the hypothesis used at infinity is outgoing behavior of f itself.

## 19. lem:full-entire-relative-kernel

Status: checked. Critical errors: 0. Gaps: 0.

1. Every h in E_k is smooth on each compact analytic boundary. Solvability just established gives a unique outgoing scattered solution for datum -h, irrespective of h's behavior at infinity; elliptic boundary regularity gives smoothness up to the obstacle.
2. If the far fields agree, s_1-s_2 is outgoing with zero far field on the exterior of D_2. Rellich yields zero near infinity and unique continuation gives s_1=s_2 throughout connected G_2; hence U_1=U_2 there.
3. Strict nesting gives Gamma_2 subset G_1, so U_1 is smooth across Gamma_2. Taking the exterior trace of U_1=U_2 gives U_1=0 on Gamma_2; its own Dirichlet condition gives zero on Gamma_1.
4. Thus U_1 restricted to Omega_c is a smooth Helmholtz solution on the closed shell with both full zero boundary traces. The strict-positive-shell and quotient-energy lemmas imply U_1=B psi_c.
5. Putting A=-B yields U_1=A W_c(kx) on the nonempty open shell. Both solve Helmholtz on connected G_1: the possible singularity at 0 is inside D_1. Unique continuation gives equality on all G_1.
6. Using the exact construction identity W_c(kx)=v_c+s_c gives h-A v_c=A s_c-s_1 on G_1. The left side is globally smooth and Helmholtz, while its restriction outside a ball is outgoing by the right side.
7. Entire-outgoing rigidity therefore gives h=A v_c globally, with no assumption on a representation or growth of h.
8. Conversely h=A v_c has scattered solution A s_c on either obstacle by linearity and uniqueness. This includes A=0 and proves both directions of (K).

## 20. lem:measure-kernel-and-single-plane-separation

Status: checked. Critical errors: 0. Gaps: 0.

1. Finite total variation on compact S^2 allows all differentiated integrals and proves H_sigma is globally smooth and Helmholtz.
2. The earlier moment/Stone-Weierstrass argument applies to any finite complex measure, so H_sigma=0 implies sigma=0. For sigma-A lambda_c this gives H_sigma=A v_c iff sigma=A lambda_c.
3. Combining this exact injectivity with (K) yields (M), without presuming all entire solutions have a finite-measure representation.
4. For sigma=g dS, g in L1, each singleton mass is zero. Equality sigma=A lambda_c at any positive angular-grid atom forces A=0. Consequently the relative map has zero kernel on L1 densities (as equivalence classes); linearity makes it injective. Finite sphere area gives the L2 and smooth restrictions.
5. For c=0, lambda_0=mu gives the nonzero purely atomic kernel and common scattered field zero. A nonzero scalar multiple of mu has 32768 nonzero atoms, so no single delta_d can lie in its span.
6. For c=1/100, the Lebesgue decomposition is A mu + (A ic/(4pi))dS. A purely singular measure in this span must have A ic/(4pi)=0; since c>0, A=0. An absolutely continuous measure likewise cannot retain any atom unless A=0.
7. Thus this mixed kernel contains no nonzero purely singular or nonzero absolutely continuous measure. Every finite sum of planes with nonzero combined measure is excluded; repeated-node coefficients are combined first. Fourier injectivity ensures a nonzero combined measure gives a nonzero incident field.
8. The coefficient-one plane in every direction corresponds to delta_d. It is excluded in both cases at the same arbitrary k>0. The common far field for lambda_c is exactly -c/k and is nonzero in the c>0 case.

## 21. thm:complete-exact-relative-kernel — statement, assembly, hypotheses, scope and reproducibility

Status: checked. Critical errors: 0. Gaps: 0.

1. The final statement reproduces the frozen definitions and quantifiers: N=128, 32768 nodes, two values of c, arbitrary positive k, actual complete analytic boundaries and global E_k. No narrower surrogate incidence class replaces E_k.
2. The c=0 and c=1/100 construction arguments establish the root-defined exact obstacles, nesting, connected exteriors, prescribed scattered fields and normalized far fields.
3. The sign proof covers the full shell; quotient rigidity and global outgoing rigidity together give precisely the one-dimensional kernel in (K). Measure injectivity then yields (M) and every stated density/measure/plane consequence.
4. Every nontrivial parameter restriction has a role: N controls the analytic quadrature errors; c bounds preserve shell sign and c>0 supplies a nonzero absolutely continuous part; k>0 permits scaling, positive outgoing flux and moment recovery.
5. No Herglotz assumption, growth bound, interior noneigenvalue assumption, finite angular truncation of a scattered solution, prior verifier acceptance, or numerical root-finding result enters the inference.
6. Reproducibility of this proof is supplied by displayed exact formulas, inequalities and unique-root intervals. Mentions of assembly hashes, author audits and arithmetic logs are explicitly provenance and not independent mathematical dependencies.
7. The proved scope is only these two constructed exact pairs. The unchanged original arbitrary-obstacle single-plane problem remains unresolved; its stated first open arrow is outside the auxiliary theorem. There is no unsupported implication within the scoped theorem found by the root sequential audit.
