# Complete proof B: a genuine shell-sign compatibility countertest

This object is separate from Theorem A. It constructs actual smooth radial shell eigenfields, NOT the original-plane response or a matching pair. Read DEFINITIONS_AND_INTERFACES_B.md and EXACT_SEED_B.md first. All references below to the B002 tensor mean the full definitions in the former file; all seed references mean the complete latter file. Historical source paths are provenance, not unseen premises. The complex field's freely selected tau is solely a shell-test parameter and is never a physical source amplitude.
## Object and precise conclusion

There are smooth analytic strictly nested ball-like radial materials A_eps,B_eps, with no imposed equatorial reflection, and a complex ACTUAL shell eigenfield v_eps in the COMPLETE E_1(B_eps\cl A_eps), such that the algebraic tensor

    M_i(q_i)=C_i(q_i)-Sym(F_i(q_i) tensor e3)

is strictly positive on R3 for BOTH walls, where q_i=partial_nu_i v_eps, C and F are B002's exact surface integrals. No q_i is claimed to equal the physical q_i[p]; no outside incident or outgoing extension is asserted. The result shows that the matrix's required sign is compatible with actual nonspherical full radial shell geometry and exact eigenfunctions. Consequently a general sign-only exclusion requires additional information that is absent from B001/B002.

This is a local counterexample to a PROPOSED UNIVERSAL INCOMPATIBILITY of the shell tensor, not the main C120 result. A near-seed construction of a physical original-p pair remains entirely unproved. Arbitrary chosen shell coefficients are never identified with physical source amplitudes.

## 1. Frozen exact seed, with its complete spectrum boundary

Use the exact radial content of inputs/c108/priors/C104/p002_PROOF.md section1 (read in full for this use), itself attributed there to C103. Put

    T=(-15+sqrt(160pi^2-375))/4,
    a=-pi+sqrt(pi^2+T), b=a+2pi,
    phi_l(r)=j_l(r)y_l(a)-y_l(r)j_l(a).

The elementary bounds are 0<T<5, 0<a<5/6, 6<b<7. At eigenvalue1 the COMPLETE round-shell resonant degrees are exactly0 and3, with all 1+7 angular modes; the axisymmetric subspace has exactly two modes

    u0=phi0(r),       v0=phi3(r)P3(mu).

For explicit reproduction, phi_l(b)=(b-a)Q_l/(ab)^(l+1), where
Q0=Q3=0, Q1=1, Q2=9+3ab,
Q4=-4725-3150ab-600(ab)^2-32(ab)^3,
Q5=-382725-255150ab-48195(ab)^2-2457(ab)^3-(9/5)(ab)^4,
Q6=-39293100-23856525ab-3206385(ab)^2+163863(ab)^3+(189126/5)(ab)^4+(5901/5)(ab)^5<0.
The last sign follows by bounding its positive terms by 1912470(ab)^2 using ab<5. All l>=7 are excluded by the full radial energy inequality l(l+1)>b^2. These exact polynomial identities follow from the spherical Bessel recurrence, as displayed in the read source. No old verification verdict is used.

Write the actual seed normal factors

    gamma=phi0'(a)=phi3'(a)=-a^-2,
    alpha=phi0'(b)=-(ab)^-1,
    beta=phi3'(b)=-1/(b^2 E3)>0,
    E3=(a/b)^4 (15-6b^2)/(15-6a^2)<0.

In what follows the full nonaxisymmetric spectrum is not discarded. We construct genuine axisymmetric eigenfunctions in the invariant axisymmetric space; any other resonant modes in the full space remain permitted and unused. This does not pretend every complete shell eigenspace has dimension2.

## 2. Exact persistence of a double axisymmetric eigenvalue

Consider the actual full radial walls

    r_A=a+sigma+eps mu,
    r_B=b+sigma+eta P3(mu).

For small real parameters they are smooth nested positive radial graphs. Choose real smooth radial cutoffs equal to one near their respective seed boundary and zero near the other. They give a diffeomorphism Phi_theta from the seed shell to the changed shell by interpolating both displayed boundary displacements, preserving axial symmetry. Its derivative and inverse are uniformly bounded for sufficiently small parameters theta=(eps,sigma,eta). Write J_theta=det D Phi_theta>0. The ACTUAL pulled energy and mass forms on fixed H01 are

    a_theta(w,z)=int J_theta (D Phi_theta^-T grad w).(D Phi_theta^-T grad z),
    m_theta(w,z)=int J_theta w z.

Use their complex sesquilinear extensions when needed. The physical spectral equation is a_theta=lambda m_theta. To work on fixed L2, the unitary physical pullback is w=J_theta^(1/2)(u composed with Phi_theta); its energy form is a_theta(J_theta^-1/2 w,J_theta^-1/2 z). Both forms and the positive mass multiplier are real analytic and uniformly elliptic in a small neighborhood on this fixed domain. Thus the family is the genuine changing Dirichlet Laplacian, not an energy-only operator with incorrectly frozen mass. Around the isolated eigenvalue1 of the AXISYMMETRIC operator, a small spectral contour and its resolvent Neumann expansion give a real analytic rank2 spectral projection. Transport the original real normalized basis and apply the positive Gram square-root to obtain a real analytic orthonormal basis. The restricted operator is an EXACT real symmetric 2-by-2 matrix K(eps,sigma,eta); it is the full spectral projection, not a two-mode approximation of the changing PDE.

Impose K11-K22=0 and K12=0. These are exactly the two conditions for the entire projected eigenvalue pair to coincide. The required derivative is nonsingular:

* Along sigma, both round radii increase by the same amount. The l=0 radial eigenvalue with interval length2pi is constantly1. The l=3 radial problem, after setting psi=r phi3 and translating to a fixed interval, has potential12/(r+sigma)^2. Its simple radial eigenvalue derivative is

      -24 int_a^b |psi(r)|^2 r^-3 dr / int_a^b |psi(r)|^2 dr <0.

  The sigma off-diagonal derivative is zero by angular orthogonality. Thus the diagonal difference has nonzero sigma derivative.
* The outer eta P3 variation has nonzero off-diagonal Hadamard derivative

      -b^2 alpha beta int_S2 P3^2 /(||u0||_2 ||v0||_2) !=0.

  Both diagonal derivatives vanish, since int P3=int P3^3=0.
* The inner eps P1 variation has every projected first derivative zero: the relevant angular factors are P1, P1 P3^2 and P1 P3, all integrating to zero.

The Hadamard derivative here follows by differentiating the full zero-boundary equation and Green pairing the resulting Dirichlet load -h partial_n u; it is a computed coefficient of the full operator. The real analytic implicit-function theorem therefore supplies actual sigma(eps),eta(eps) with sigma(0)=eta(0)=0 and sigma'(0)=eta'(0)=0, so K is scalar. The common eigenvalue lambda(eps)=1+O(eps^2)>0. Scale BOTH materials by sqrt(lambda(eps)); their exact eigenvalue becomes1. This scale is 1+O(eps^2) and does not change any first derivatives computed below.

This proves an exact real geometry and double eigenspace for sufficiently small eps, with the whole elliptic spectrum present. It is not merely an order-by-order retuning assertion or a fabricated approximate root. Analytic elliptic regularity gives real eigenfields u_eps,v_eps and convergent parameter dependence in the needed boundary C1 norms. Here and below derivatives of fields on physical overlap are Eulerian. Choose first a physically L2-orthonormal real basis of the exact double eigenspace. Differentiation of its physical inner products has no boundary term because both fields have zero trace. The matrix of kernel components of their Eulerian derivatives is therefore skew. A real analytic orthogonal basis rotation cancels that skew matrix at zero, while normalization has already removed the diagonal components. Multiplying the two fields by their fixed seed norms now gives u0,v0 as displayed, with no added u0,v0 components in their Eulerian first derivatives. This gauge fixes eigenfield representation only; it creates no physical source parameter. Uniform finite-order elliptic estimates after the above actual pullback give the boundary C1 Taylor remainders used below.

## 3. Exact first variation of the outer Cauchy data

Since sigma',eta',lambda' vanish at zero, the Eulerian derivative u1 solves the ACTUAL seed Helmholtz equation with

    u1(a,mu)=-gamma P1(mu),   u1(b,mu)=0.

The corresponding derivative v1 has

    v1(a,mu)=-gamma[(3/7)P2(mu)+(4/7)P4(mu)],  v1(b,mu)=0.

All indicated degrees are nonresonant by section1. Let t_l denote the derivative at b of the radial solution with value1 at a and0 at b. The exact Wronskian gives

    t_l=1/[b^2 phi_l(b)],  l=1,2,4.

Thus the complete moving outer normals have convergent expansions

    q_u=alpha+eps A1 P1+O_C1(eps^2),       A1=-gamma t1,
    q_v=beta P3+eps(B2 P2+B4 P4)+O_C1(eps^2),
    B2=-(3/7)gamma t2,     B4=-(4/7)gamma t4.

Only the exact FIRST derivative has finite angular support because its explicitly computed forcing does. The actual eigenfields and walls include their entire changing higher angular content; the C1 remainder is from the exact analytic family, not from deleting modes.

## 4. A nonzero positive transverse sign

For an axisymmetric complex normal q on a round outer sphere, the definitions in DEFINITIONS_AND_INTERFACES_B.md give

    c(q)=-pi b int_-1^1 mu(1-mu^2) Im(conj(q) q_mu) dmu,
    C=diag(c,c,-2c).

Use first q=q_u+i q_v. Elementary complete angular integrals give

    c'(0)= (4pi b/7) gamma [beta t1+(3/5)alpha t2] <0.          (B12)

For checking the coefficients: int mu(1-mu^2)(mu P3'-P3)=4/7; int mu(1-mu^2)P2'=4/5; int mu(1-mu^2)P4'=0. Also t1,t2>0 and t1/t2=(9+3ab)/(ab)>3. Finally

    beta/|alpha|=(b/a)^3(15-6a^2)/(6b^2-15)
                > (5/3)b/a^3 >1,

so beta t1>(3/5)|alpha|t2. Since gamma<0, the strict sign in (B12) follows without numerical evaluation. Define K=-c'(0)>0.

For the real eigenfield u_eps alone, the actual outer pressure vector is axial and

    Fz(q_u)= -P eps+O(eps^2),
    P=(8pi b^2/3)alpha gamma t1>0.                            (B13)

This follows directly from int mu P1=2/3 and q_u's expansion. Let R be the finite exact derivative Fz'(q_v)|0; its value is not needed for the sign choice (it is determined by beta,B2,B4 and the integrals6/35,8/63).

Now FIX a small real tau>0 and take the ACTUAL shell eigenfield

    v_eps=u_eps-i tau v_eps^(real),

where v_eps^(real) denotes the real continuation of v0, avoiding a name ambiguity. Its C is the sign reversal of (B12), multiplied by tau:

    c= tau K eps+O(eps^2),
    Fz=eps(-P+tau^2 R)+O(eps^2).

Choose tau so 2tau K+tau^2 |R|<P. For every sufficiently small positive eps,

    M=diag(c,c,-2c-Fz)>0.

All estimates refer to exact smooth surfaces and exact eigenfields. The inner wall has the identical C,F,M by complete-shell Green, so its sign also holds. Both materials remain ball-like, strictly nested, with connected entire boundaries and exteriors by the positive radial graph condition.

## 5. Interpretation and the missing physical arrow

This countertest invalidates the proposed route 'every complete radial shell has an incompatible tensor inertia/sign.' The supplied round seed fails the sign, but exact nonspherical shells can attain it. Indeed, for every field in that seed's complete degree-0/3 eigenspace, F=0: the squared terms have even parity and the degree-0/3 cross term is orthogonal to every degree-1 coordinate. Hence trace M=-Fz=0 at this seed, preventing positive definiteness. No general assertion about all other round shells is used. It does NOT say their q equals q_B[p], that their eigenfield extends with the original incident, or that their outgoing boundary relation holds. The freely selected tau is a choice of a genuine shell eigenfield to test a necessary inequality; it is NOT a freely chosen physical source amplitude.

The missing condition remains the full infinite-dimensional equality between THIS outer Cauchy normal and the independently determined actual q_B[p]. Positive M, even on both walls with actual topology and exact shell PDE, does not solve that equality. No new meaningful full radial subclass exclusion beyond the standard/separable calibrations has emerged. The particular M-sign test does not supply that identification. No impossibility assertion about additional positivity identities or other physical constraints follows from this calculation.

