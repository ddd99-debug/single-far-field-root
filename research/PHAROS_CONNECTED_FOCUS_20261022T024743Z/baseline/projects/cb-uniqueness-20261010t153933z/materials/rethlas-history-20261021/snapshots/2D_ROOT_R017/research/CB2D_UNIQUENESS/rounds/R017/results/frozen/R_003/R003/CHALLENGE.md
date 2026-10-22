# R017 R003 — full challenge of the completed second-stage synthesis

2026-10-21. RH_MODE=AUDIT_RH, local analytical reconstruction. Same activation CB2D-R017-20261021T073820Z-74452e8e, original T0 07:38:20 UTC, hard end 13:38:20 UTC. No clock reset. **CHECKPOINT.** This is a nonleading route challenge, not a full-problem verifier, final adjudication, or authority to close the round.

FIRST_REPORT.md was frozen at 09:10:00.8359517 UTC before feedback, SHA256 `87b75ea3f726a118157acd791728d01a2b4924088e9dd6af484f37bb66b92b93`. This file gives the carrying reconstruction and review limits. Any proof newly added by R003 is separately identified; it is not independently accepted here.

## 1. Exact statement and hypotheses being reviewed

Fix the original preassigned k>0 and d in S1, p(x)=exp(ik d.x) with coefficient one. D and Omega are nonempty bounded connected C-infinity Jordan materials, their own exteriors connected, and closure(D) is strictly inside Omega. Put A=Omega\closure(D), Gamma=boundary(D), Sigma=boundary(Omega), delta=dist(Gamma,Sigma)>0. Material normals point into each material's fluid; the annular normal is -nu_D on Gamma and +nu_Omega on Sigma.

The hypothetical match is the equality of the two actual full complex far fields for this same p. Rellich on the full angular far field, followed by continuation in connected G_Omega, identifies U_D=U_Omega there. Thus w=U_D|A has both complete zero traces, and its derivatives along material normals are q_D and q_Omega. These are not freely assigned densities. The field w is nonzero. Every nontrivial real combination of Re w and Im w is also nonzero: continuation to connected G_D would otherwise give a nontrivial real plane sinusoid canceled by a decaying scattered field. For example, take lines x=c d+R e with e perpendicular to d and let R tend to infinity for all c.

Let K_A be the ENTIRE real Dirichlet kernel in H1_0(A), equivalently the weak solutions of -Delta phi=k^2 phi with full zero trace. Smooth-boundary regularity gives smooth fields and normal traces; before this regularity those traces lie in H^(1/2) and H^(-1/2). Only when dim_R K_A=2 do the actual phases form a basis of the whole kernel. The reviewed equations generally need no dimension assumption. At multiplicity m>2 the actual two-phase coefficient system is 2 by m and the other modes persist. No conclusion here identifies hidden common-fluid cells for general nonnested geometries.

Dependencies are the exact original full-source convention, distributional integration by parts and trace theory, constant-coefficient continuation, and the stated outgoing far-field expansion. Smooth-wall Cauchy uniqueness follows by zero extension with zero Dirichlet and normal trace, then interior regularity and the harmonic lift exp(kt)h(x). Full Rellich follows by the outgoing Fourier-Hankel expansion outside an enclosing circle and continuation; no finite angular truncation is used. The exact R001 source proof and the older R002 interface carrying these operations were read in the scopes in READ_LEDGER.json. No new paper theorem or search metadata is a premise.

## 2. P001 source pairings, translation phase and the real matrix

Use Phi=i H0^(1)/4, L Phi=-delta, U_j=p-S_j q_j, and

    F_j(theta)=-integral_boundary j exp(-ik theta.y) q_j(y) ds_y.

For a homogeneous outgoing z in G_Omega, trace f and far field H, the two full Green identities are

    integral_Sigma f conjugate(q_Omega)
      =H(d)-i/(4pi) integral H conjugate(F_Omega),
    integral_Sigma f q_Omega=H(-d).                         (R3.1)

Reconstruction of the signs: the exterior-domain inner normal is -nu_Omega. The inner boundary contribution in the sesquilinear Green identity is +f conjugate(q_Omega). At infinity the plane term is -H(d), while the outgoing cross-flux is i/(4pi) integral H conjugate(F_Omega). The bilinear outgoing-outgoing Wronskian tends to zero; its plane term evaluates -H(-d). These yield (R3.1). They retain the coefficient-one incident evaluation, not only radiation energy. Taking z=s recovers Im F(d)=||F||^2/(8pi).

For |h|<delta, D-h remains inside Omega, so U_D(x+h) is a homogeneous field on G_Omega. Its plane is exp(ik d.h)p and its scattered far field is exp(ik theta.h)F. The difference

    z_h=U_D(.+h)-exp(ik d.h)U_Omega

is outgoing there and has full far field H_h=(exp(ik theta.h)-exp(ik d.h))F. In particular H_h(d)=0. Substituting in (R3.1) gives exactly P001 (3.1)–(3.2), reproduced as MAIN002 (2.1). The physical coefficient-one translated material field is exp(-ik d.h)U_D(.+h); omitting that phase away from transverse h changes the input.

For h=te, e perpendicular to d, define S=integral sin(kt theta.e)|F|^2 and C=integral(1-cos(kt theta.e))|F|^2. F is not identically zero: otherwise U=p by Rellich and cannot vanish on a nonempty wall. Compact full-source representation makes F analytic in the observation angle. For any nonzero t the nonnegative cosine weight cannot vanish on an angular open arc, so C>0.

Writing physical phase normals beta_1=Re q_Omega and beta_2=Im q_Omega, the real matrix M_ij=integral beta_i phi_j(.+h) satisfies

    B=M11+M22+i(M12-M21),
    A=M11-M22+i(M12+M21).

Since A=0 and B=(S+i C)/(4pi), this gives

    M_Sigma(te)=(1/(8pi)) [[S,C],[-C,S]].                  (R3.2)

Both phases and conjugates are necessary for this conclusion. A real basis change is a congruence; the special scalar-plus-skew form is attached to the physical phase basis. Pointwise zeros of the normal pair cause no problem.

**Review disposition:** limited analytical PASS for these source/translation formulas. Their positive determinant is a genuine conditional statement, not a contradiction with dim K_A=2.

## 3. MAIN002 complete translated-wall balance at contacts

Let W_D be the actual total field extended by zero into D, and let phi_tilde_i be the compact zero extension of the physical annular phase phi_i. The full distributional equations are

    L W_D,j=alpha_j delta_Gamma,
    L phi_tilde_i=alpha_i delta_Gamma-beta_i delta_Sigma,   (R3.3)

where alpha=(Re q_D,Im q_D). These signs follow from the annular outward normal: the compact zero extension has source minus its annular outward normal derivative. The physical exterior zero extension has the positive material normal source.

Both extensions are H1 locally, because the value traces vanish. They need not be H2 across a source wall, and the extension is not a physical homogeneous continuation into D. Define M_Gamma(h)_ij=integral_Gamma alpha_i(x)W_D,j(x+h) ds_x. Pair the second equation of (R3.3) with W_D,j(.+h), and pair the translated first equation with phi_tilde_i. A smooth cutoff equal to one on a neighborhood of closure(A) makes the pairings compactly supported. Its derivatives do not meet the support of phi_tilde_i; the weak bilinear form is symmetric. The H^(-1/2)/H^(1/2) pairings are legitimate; smoothness on each side also supplies continuous pointwise representatives for the displayed integrals. The result is

    M_Gamma(h)_ij-M_Sigma(h)_ij
       = integral_Gamma alpha_j(y)phi_tilde_i(y-h) ds_y.  (R3.4)

Since |h|<delta, Gamma-h lies inside Omega. Therefore phi_tilde_i(y-h)=W_D,i(y-h) whether y-h is in A, in D, or on Gamma. The last case has value zero. Hence

    M_Sigma(h)=M_Gamma(h)-M_Gamma(-h)^T.                  (R3.5)

This proof does not require finitely many intersections or transverse contacts. The translated source sheet is integrated against an H1 trace, not differentiated as a moving integration endpoint. There is consequently no discarded endpoint or half-trace term at tangencies, and no division by e.nu, alpha, beta or q. The strict distance condition is used to avoid a translated inner sheet meeting the outer wall. It is not being removed globally.

The one-sided expansion can also be checked without treating tangencies as a finite set. Smooth signed distance r_D and the boundary Taylor formula give, uniformly on Gamma,

    W_D,j(x+te)=t(e.nu_D(x))_+ alpha_j(x)+O(t^2), t downarrow 0.

At e.nu_D=0 the possible exterior displacement is O(t^2), which fits the error. Substitution into (R3.5) produces the DIFFERENCE of positive half-wall matrices, not their sum. With (R3.2) its derivative is

    integral_Sigma(e.nu_Omega) beta beta^T
      =integral_Gamma(e.nu_D) alpha alpha^T
      =k/(8pi) [integral(theta.e)|F|^2] I_2.              (R3.6)

There is an open portion of Gamma where e.nu_D>0 (a support maximum provides one). Each half-wall matrix is positive definite: a real phase with zero normal on that open portion has zero Cauchy data, and hence is zero. This does not give a sign for their difference.

The first false rank implication is concrete. W_D(.+h)|A has a source on Gamma-h wherever that sheet crosses A, and generally has nonzero fixed-wall traces. It is not in K_A. For comparison, any nonzero compactly supported L2 function has linearly independent finite collections of distinct translates. Its continuous Fourier transform is nonzero on an open set, so a proposed dependence forces an exponential polynomial to vanish there and identically. Restricting to a line with distinct projected translations gives a Vandermonde system. This diagnostic is not a physical counterpair; it refutes the claimed rank principle.

**Review disposition:** limited analytical PASS for MAIN002 (3.1)–(4.2), including crossings. No repair is needed. The source sheet and actual inner trace are the precise compensation. A separate new R003 single-obstacle derivation is in AUTHOR_ADDENDUM.md and is not needed for this PASS.

## 4. P001 full contact source and off-circle sign

The globally defined cross-wall correlation B0(h)=integral_Sigma conjugate(q_Omega(x))W_D(x+h) ds has the distributional forcing

    L_h B0=mu,
    mu(h)=integral_Sigma integral_Gamma
             conjugate(q_Omega(x))q_D(y) delta(h-y+x) ds_y ds_x.

Fourier transformation gives mu_hat(xi)=Q_D(xi)conjugate(Q_Omega(xi)). The support of mu avoids |h|<delta, but it is nonzero because on |xi|=k its transform is |F|^2. Therefore continuation of the homogeneous germ near h=0 cannot be identified with the global physical zero extension. This carries the real contact source, with both normal signs preserved.

For a nonzero real eta supported in radius less than delta/4, the two mollified source sheets have disjoint support. Plancherel yields

    integral Re(Q_D conjugate(Q_Omega)) |eta_hat|^2=0.

The integrand's real cross factor is positive on an open neighborhood of some k theta_0. Eta_hat cannot vanish on that open set unless eta=0. Smooth compact support gives convergence at infinity. Hence the cross factor must be strictly negative somewhere off the radiation circle. P001's quantitative Lipschitz-ball estimate has the stated constants: H>=a/2 on radius a/(2L0), and |eta_hat|>1/2 there, giving a pi r^2/8.

P001's annulus 1<r<2 diagnostic retains the full kernel. The radial Schrödinger potentials (m^2-1/4)/r^2 put the m=1 first eigenvalue in [pi^2+3/16,pi^2+3/4], strictly above the m=0 first eigenvalue, below every m>=2 first eigenvalue and below every second radial eigenvalue. Thus the whole real eigenspace is exactly the sine/cosine pair. The endpoint derivative signs and full Bessel transforms give a negative off-circle product for small positive radius, while the characteristic source transforms agree. The displayed alternating-series bound verifies J1(kappa)>0 without a rounded root.

**Limit:** these are shell eigenfield sources, not the actual coefficient-one plane sources on either disk. This countertest refutes an inference from full rank two, shell matching and on-circle positivity alone. It does not refute a stronger positivity theorem that truly uses the original forward-source equation. Such a theorem has not been supplied. No original-source restriction may be declared impossible merely because this nonphysical diagnostic exists.

## 5. MAIN002 fixed-source versus physically recomputed-source dilation

At a hypothetical original match W_D^k-W_Omega^k is the compact zero extension of w. Its source is q_D^k delta_Gamma-q_Omega^k delta_Sigma. With Fourier convention exp(-i xi.x),

    Q_D^k(xi)-Q_Omega^k(xi)=(k^2-|xi|^2) W_hat(xi).      (R3.7)

The sign is fixed by Fourier(Delta)=-|xi|^2. Consequently

    2 Re(Q_D^k conjugate(Q_Omega^k))
       =|Q_D^k|^2+|Q_Omega^k|^2-(k^2-|xi|^2)^2|W_hat|^2.

Mollification of disjoint sheets gives MAIN002 (5.3), an equality of positive integrals. Off-circle negative cross spectrum is compatible with this identity; it is not negative radiation power of either physical obstacle.

For rho>0 and lambda=rho k, the pullback of the actual fixed-k problem on rho j has

    U_(rho j)^k(rho x)=U_j^lambda(x),
    q_(rho j)^k(rho y)=rho^(-1)q_j^lambda(y),
    F_(rho j)^k=F_j(lambda).

The normal and arclength factors cancel exactly. The far-field asymptotic denominators also agree: sqrt(8pi k rho |x|)=sqrt(8pi lambda |x|). This uses the original physical plane at every scaled geometry and does not assume measurements at an additional frequency or incidence.

Define Delta Q_j(lambda,xi)=integral exp(-i xi.y)(q_j^lambda-q_j^k) ds. Using F=-Q on its OWN radiation circle and (R3.7) gives

    R_lambda(theta)=(lambda^2-k^2)W_hat(lambda theta)
                   -Delta Q_D(lambda,lambda theta)
                   +Delta Q_Omega(lambda,lambda theta). (R3.8)

Thus the frozen source is not the recomputed physical source. The two update functions are constrained by their actual forward problems; the draft has not shown them free, zero, negligible, finite rank, or of a usable sign. Replacing (R3.8) by its first term is the unsupported implication, not a failure of its Fourier algebra.

The annular field w_lambda=U_D^lambda|A still has zero inner trace but generally nonzero outer trace T_lambda. Green's formula with the OLD w gives

    integral_Sigma T_lambda conjugate(q_Omega^k)
        =(lambda^2-k^2) integral_A w_lambda conjugate(w).

Here L_k w_lambda=(k^2-lambda^2)w_lambda; this body term cannot be set to zero. Combining with (R3.1) at lambda gives

    B_lambda(R_lambda)=(lambda^2-k^2) integral_A w_lambda conjugate(w)
       +integral_Sigma T_lambda(conjugate(q_Omega^lambda)-conjugate(q_Omega^k)),
    B_lambda(H)=H(d)-i/(4pi) integral H conjugate(F_Omega(lambda)). (R3.9)

This reconstructs MAIN001 (4.6) and MAIN002 (5.6). Substituting (R3.8) into (R3.9) gives MAIN002 (5.7) with its stated sign. No old kernel invertibility is used; off root w_lambda is not in the old Dirichlet domain.

The optical closure is important and survives the challenge. Write R=F_D-F_Omega at the same lambda. Subtracting BOTH actual optical rows yields

    Im R(d)=[2 Re integral R conjugate(F_Omega)+||R||^2]/(8pi),
    Im B_lambda(R)=||R||^2/(8pi).                         (R3.10)

This is the imaginary part of (R3.9). Calling the complex mass and changed-source term both real would falsely force R=0 off root. Selfadjointness of the homogeneous annular Dirichlet operator is inapplicable to a nonzero T_lambda.

Locally, differentiability of the actual exterior solution follows from an invertible combined-layer equation on a fixed smooth wall: its logarithmic singular kernel and differentiable remainder are retained, the homogeneous problem reduces to an interior impedance problem and exterior uniqueness, and the inverse differentiates by the resolvent identity. This is local for each fixed geometry, not a uniform quantitative bound. Since R_k=T_k=0, (R3.9) gives B_k(R'_k)=2k integral_A |w|^2>0. In rho the factor is 2k^2. This proves transversality along common dilation and permits an isolated root; it does not preclude that root.

**Review disposition:** limited analytical PASS for MAIN002 (5.1)–(5.7) and the specified MAIN001 finite dilation/optical closure. NO-GO for the frozen-source/rank closure as supplied. This is not a theorem that no further estimate on the coupled physical susceptibility can exist.

## 6. P002 exponential pressure: independent derivation and scope

For a bounded smooth V, a unit real mathematical weight direction a, tau>0, and smooth complex h, set v=exp(tau a.x)h, c=tau^2+k^2, A_tau=Delta+c and P_tau=A_tau-2tau partial_a. P_tau v=exp(tau a.x)Lh. Direct integration by parts gives

    2 Re integral_V (A_tau v) conjugate(partial_a v)
      =integral_boundary V C_tau(v,n),
    C_tau=2 Re(partial_n v conjugate(partial_a v))
             -(a.n)|grad v|^2+c(a.n)|v|^2.

Expanding ||P_tau v||^2 therefore gives P002 (3.2). C_tau is odd in n. On a zero-value wall it reduces to (a.n)exp(2tau a.x)|partial_n h|^2. For Lh=0, A_tau v=2tau partial_a v, so the two bulk terms sum to 8tau^2||partial_a v||^2, not to two independent inequalities. This proves

    P_Omega(tau,a)-P_D(tau,a)
       =4tau integral_A |partial_a(exp(tau a.x)w)|^2>0,
    P_j=integral_boundary j (a.nu_j)exp(2tau a.x)|q_j|^2. (R3.11)

The minus sign on the inner wall is NOT removed by squaring the normal derivative. The zero extension of v is compact H1; if its derivative in direction a is zero, its restrictions to almost every parallel line are constant and compactly supported, hence zero. This proves strictness using the original nonzero w. Applying the identity to every nonzero real phase combination gives a positive definite 2 by 2 pressure form on the physical phase span. If the whole kernel has dimension two this is the whole kernel; otherwise no mode is deleted. The identity itself is valid for any homogeneous zero-trace eigenfield, while its source interpretation requires the actual matched field.

For Lh=f, put g=exp(tau a.x)f. Substituting A_tau v=2tau partial_a v+g retains the cross term

    signed pressure=4tau||partial_a v||^2+2 Re integral partial_a v conjugate(g).

Off a matched root, the actual U_D|A has outer value T and normal q_Omega+J. Its weighted normal and tangent components are exactly q_Omega+J+tau(a.nu)T and partial_s T+tau(a.t)T. All their squared and conjugate products belong in C_tau. A lift that cancels T creates f and the displayed body cross term. These are necessary limitations, not optional error corrections.

### Large weights are not a separator

For arbitrary actual strictly nested materials, let H=max_Omega a.x and H_D=max_D a.x. Strict containment gives H_D<H. At every maximizer on Sigma the smooth outward normal is a. A neighborhood of the full maximum set has a.nu>1/2, and its compact complement has height H_c<H. Choose delta_0>0 with H_D,H_c<=H-3delta_0. On an open outer arc of height greater than H-delta_0, the actual q cannot vanish identically by smooth-wall Cauchy uniqueness and the original plane. Its positive weighted integral c0 is therefore nonzero, even if q vanishes to high order at every maximizing point. All negative outer terms and all inner terms have an upper exponential factor exp(2tau(H-3delta_0)). Thus

    P_Omega-P_D >=c0 exp(2tau(H-delta_0))
                     -C0 exp(2tau(H-3delta_0))>0

eventually. The argument is uniform over the unit circle of real phase coefficients by positivity of the arc Gram matrix and compactness. It is not a uniform threshold over all geometries or weight directions.

This is a statement about ALL strictly nested actual sources, without matching. It proves that the LARGE-weight sign alone is not newly restrictive. It does not prove all finite weights have that sign for unmatched pairs; P002 correctly leaves finite weights as conditional screens. Calling the whole finite-weight family vacuous would overstate the calculation.

## 7. Infinity, plane removal and all derivative wall terms

On V_j(R)=B_R\closure(j), the exact conjugated identity reads Q_j(R)=2tau(I_j(R)-P_j), with Q_j the full positive bulk and I_j the cap integral. At a matched pair the actual fields coincide outside Omega. Subtracting at FINITE R cancels identical caps and identical exterior integrands, leaving

    2tau(P_Omega-P_D)=Q_D(R)-Q_Omega(R)=Q_A.

It gives (R3.11) again. It does not make the pressure depend only on the far field; the annular volume has not disappeared. Individual terms need not have finite limits as R grows.

For the incident plane itself,

    C_tau(exp(tau a.x)p,n)
       =2[tau^2(a.n)+k^2(a.d)(d.n)]exp(2tau a.x).

The leading weighted derivative has modulus at least tau, while the scattered derivative is O(R^(-1/2)). The total-field cap therefore cannot be omitted as an outgoing remainder.

The legitimate stronger test is z=partial_e U=partial_e s, e perpendicular to d. This differentiates the same field in space; it neither changes incident direction nor solves an auxiliary illumination. Its complete far field is H(theta)=ik(theta.e)F(theta), nonzero analytic. With a CCW tangent t and signed curvature defined by partial_s nu=kappa t, put A=e.nu, B=e.t, alpha=a.nu, beta=a.t. Differentiating the actual zero wall gives

    Hess_tt U=kappa q,  Hess_nn U=-kappa q,  Hess_nt U=q_s,
    partial_nu z=-kappa A q+B q_s,
    partial_s z=kappa B q+A q_s.

These curvature signs check, for example, on a circle with outward nu. For weighted z define M=-kappa A q+B q_s+tau alpha A q and N=kappa B q+A q_s+tau beta A q. Then

    C_tau(exp(tau a.x)z,nu)=exp(2tau a.x)
       {alpha(|M|^2-|N|^2)+2beta Re(M conjugate(N))
                               +(tau^2+k^2)alpha A^2|q|^2}. (R3.12)

In particular q_s can survive at q=0. No step divides by q, A, curvature, or a normal pair. The full fixed wall expression remains finite for each fixed tau and geometry.

For every a, analyticity and nonzero H give a compact angular arc E in a.theta>0 with |H| bounded below. The differentiated outgoing expansion, uniformly on E, is

    partial_a(exp(tau a.x)z)(r theta)
       =C_k exp(tau r a.theta)exp(ikr)r^(-1/2)
                     [(tau+ik a.theta)H(theta)+O(r^(-1))],
    |C_k|^2=1/(8pi k).

Since |tau+ik a.theta|>=tau, the bracket is bounded below on E for large r. Integrating in the shell R-1<r<R shows Q_z(R)>=c exp(2tau c1(R-1)). The exterior identity, WITH (R3.12), gives I_z(R)=Q_z(R)/(2tau)+fixed-wall-term, which tends to positive infinity. This proof covers all directions, including zeros H(a)=0. It uses the actual original source to show H nonzero; no arbitrary angular density is substituted.

When H(a) is nonzero, the leading cap density is

    exp(2tau R a.theta)[2(tau^2+k^2)(a.theta)|H(theta)|^2/(8pi k R)+O(R^(-2))].

The gradient leading vector is tau a+ik theta. Its norm square cancels c in C_tau, and the surviving cross term is exactly 2(tau^2+k^2)(a.theta). Local Gaussian integration near theta=a gives P002 (8.8), including its coefficient. The O(R^(-2)) density is a relative O(R^(-1)) contribution there. This sharp formula must not be applied at a zero leading coefficient to infer a vanishing cap; the cone proof already covers those cases.

**Review disposition:** limited analytical PASS for P002 §§3–8. The proposed weighted-cap deletion is specifically false for the same actual physical field. No repair or additional physical solve is needed for that conclusion. The BigInt checker/source and its raw output were read, not rerun; its elementary polynomial checks are not the evidence for the PDE identity or its asymptotic uniformity. Direct coefficient comparison also verifies the rectangle primitive in §9; the rectangle is nonphysical and not a smooth annular counterpair.

## 8. C001 geometry, source equation and numerical evidence

The delivered C001 proof and numerical-evidence documents were read in full. The packet does not supply its raw arrays, numerical programs or execution logs, although the prose names them. Their reported values are therefore not independently replayed or byte-audited here. This does not alter their stated AUTHOR discovery status.

The normalization y=k O^T x with Oe1=d is legitimate and keeps unit amplitude. Within those coordinates the materials are rotated images of disks under T_(beta,gamma)(u,v)=(u+beta v^2+gamma v^3,v), a global smooth diffeomorphism of determinant one. On the stated finite path the inner reference radius after inverse outer shear is at most 3+9|beta-1|+27|gamma-.04|, leaving margin greater than 1.686. The inverse outer map has Lipschitz bound 14 in the needed strip, so physical separation exceeds 1.686/14 in normalized units. Areas stay 9pi and 25pi, and the fixed disk B1 stays inside the common core. These are legal distinct finite geometries, independently of any response calculation or resonance claim.

The reach estimate also survives a direct check. Inverse Lipschitz gives chord length at least 2r Delta/(pi L) for minimal parameter separation Delta<=pi. The normal component of the chord is at most H Delta^2/2. If a point had two distinct nearest wall points at distance t, equality of squared distances would give chord^2<=2t times that normal component, contradicting t<4r^2/(pi^2 L^2 H). At r=5, L<=14,H<=150 yield reach>1/3000; the inner bound is larger, and half the wall separation exceeds this. The derivative and cumulative-displacement bounds follow from the stated sine powers. None supplies a limiting C-infinity root or an inverse radius.

The symmetry moment formula can be checked using the complete even disk moments. Centering x subtracts beta r^2/4; the linear beta terms in its third moment cancel. The determinant det(z,Cz) has the given negative sign under beta,gamma>0 and 3gamma^2 r^2<2beta^2, valid along the finite path. An isometry preserving a bounded domain fixes its centroid; preserving a covariance with distinct eigenvalues and a non-eigenvector z leaves no nonidentity orthogonal part. Thus this path escapes that Euclidean symmetry screen. Escaping it proves no positive matching or spectral claim.

For the actual sources, exterior single-layer differentiation gives (1/2+K')q=partial_nu p and Vq=p. Their combined equation (1/2+K'-iV)q=partial_nu p-ip has the stated sign. Its homogeneous interior impedance problem and exterior outgoing uniqueness give injectivity; the smooth-wall Fredholm formulation then provides the actual source. Interior Dirichlet resonances are not removed. The far field is the full integral -integral exp(-i theta.y)q ds on each actual geometry. For an outer normal displacement h, the derivative of F_D-F_Omega is the outgoing response to +h q_Omega. The double-minus-i-single-layer far-field coefficient -i(theta.nu+1) in normalized k=1 coordinates is consistent with this representation. These are correct analytical formulas; no numerical inverse bound follows from uniqueness alone.

The conformal body defect and shear body defect are direct chain rules. The scalar-amplitude obstructions use the conserved current of BOTH homogeneous real fields, including its first boundary coefficient. At a nonzero metric cross term that coefficient forces the common amplitude to vanish on an open boundary arc, hence gives zero Cauchy data and only the trivial pair. This rejects that specific transported pair and common real amplitude. General spatial matrix corrections, other eigenfields, and the actual full kernel remain open. I do not review the unneeded shell-only conformal-map classification as a carrying result.

Numerically, the reported fixed endpoint decreases the approximate full original-response norm from 32.3091890925 to 32.0422515604 at N2048. The step is about 0.83 percent of the initial norm, with no demonstrated route to zero. Higher resolutions hold the endpoint fixed, which is useful discovery evidence. The derivative table is visibly resolution-dependent; finite differences support it only numerically. A matrix residual near 1e-14 is not a continuous residual or inverse bound. Neither approximate Cauchy mismatch nor sampled source winding replaces the two far fields, and no source nonvanishing is certified.

The all-angle argument for the FINITE output is structurally sound: finite coefficients and bounded source locations give a Bessel Fourier tail; a degree-200 trigonometric polynomial has squared degree at most 400 and is integrated exactly by 512 equally spaced observation angles. This statement concerns the angular quadrature representation. It does not bound q_actual-q_N, wall quadrature error, kernel interpolation or floating arithmetic. The stated inequality

    ||R_actual-R_app|| <=sqrt(2pi)(sqrt(length Gamma) epsilon_D
                                 +sqrt(length Sigma) epsilon_Omega)+eta_D+eta_Omega

shows the precise missing bridge. To bound epsilon_j through the combined equation requires the COMPLETE continuous residual and the continuous inverse norm. Neither is supplied. I have not independently checked the numerical 10^(-100) tail constant against the absent C raw coefficients/code; its interpretation alone is checked here.

**Allocation consequence:** no terminally relevant reason to certify or continue THIS seed is supplied by the finite step. Proving its decrease would still leave a discrepancy about 32 and no controlled correction mechanism. Unknown complete annular multiplicity is a separate gap: it bars calling this an N2[2] example, though it would not by itself bar a full original counterpair construction if the actual responses were exactly matched. No engineering, replay, auxiliary illumination or new physical solve was undertaken.

## 9. What survives, what is unpaid, and an exact allocation boundary

The reviewed formulas preserve real constraints: finite translations have a positive radiative skew part; physical dilation has a positive conditional crossing functional; every finite exponential weight gives a positive pressure form at a match. Their algebraic correctness does not make them sufficient for matching or incompatible with it. They retain q from the actual forward problems rather than treating the source as a free variable.

Conversely, the original-source information is NOT exhausted by the nonphysical diagnostics. P001's shell eigenfield sources do not satisfy the actual original plane wall equations merely because their characteristic transforms agree. R001's reciprocal operators and the coordinator's fixed-first-operator diagnostic carry no second material. They stay AUTHOR-grade and are not independently accepted here. The R002 antipodal geometric screen remains exactly one narrow review: common actual symmetry supplies a composed pure reverse-plane field; general time reversal retains its smooth correction. Nothing here upgrades that screen to full N2[2].

The one minor attribution issue is in MAIN001 §1: the supplied R001_ERRATA file concerns real scalar phase multiples, dependency scope and file-reading clarifications; it does not itself contain the claimed physical-diagonal/complex-source positivity warning. The necessary source and optical formulas were reconstructed directly above, so this inaccurate description is not a carrying mathematical gap. The frozen file is not edited.

**NO-GO allocation, with exact reasons:**

| Proposed continuation | Precise compensated or uncontrolled implication | Different input that could change the decision |
|---|---|---|
| Bound translation correlation rank by dim K_A | Shifted actual field is not a zero-trace homogeneous member of K_A; (R3.5) retains its sheet and trace | A legitimate map into the SAME full Dirichlet kernel that pays those defects and has an independently forced rank obstruction |
| Turn frozen off-circle source sign into physical dilation exclusion | Deletes the two actual Delta Q functions in (R3.8); the local positive derivative permits an isolated endpoint | A genuine bound on the coupled actual source susceptibility strong enough for a finite-parameter contradiction, not another derivative with no global premise |
| Use support separation plus weighted infinity deletion | Large weights have the compatible sign for every nested actual pair; outgoing cap grows and cap cancellation leaves annular bulk | An opposite finite-weight bound for the same original q and every required geometry, with full wall/body terms retained |
| Certify/continue C001 based on the current step | Approximate response decrease does not control continuous error, residual correction or nonlinear continuation; full annular spectrum unknown | A concrete same-p full-response correction mechanism with real shape controls, a validated residual/error/inverse estimate and finite legal continuation cost |

No such new physical input or formula is present in the supplied packets. I therefore make no GO recommendation for an untested next calculation on these routes. This is not a claim of mathematical exhaustion and does not instruct the coordinator to shut down the round. The authors' returns or opinions were not used as proof of failure; the displayed equations are the reasons.

The single first open terminal arrow remains: **exclude or realize the actual fixed-plane entire-wall source in the complete annular normal image on a legal distinct pair**. Complete N2[2], U, general N2, X2, X0 and M remain open; B is not constructed and there is no certified near-root. Only a mature complete candidate can trigger the two fresh nonauthor whole-chain rebuilds required for terminal acceptance.

## 10. Reproducibility and review limits

Reproduce §§2–7 by distributional Green identities, the displayed source normalization, the full far-field expansion and finite-domain integrations before taking limits. Reproduce the geometry checks by the explicit inverse polynomial map, disk moments and chord estimate. No sampled numerical output is a premise of the analytical conclusions. Exact target hashes, full/partial reads, packet hash comparisons and old-stage preservation are in READ_LEDGER.json, TARGET_HASHES.json and INPUT_AND_PRESERVATION_CHECK.json. Hashes identify bytes, not truth.

Every limited PASS above is this scoped nonauthor analytical review of the specified author body only. It is neither a service result nor full-problem independent acceptance. AUTHOR_ADDENDUM.md is new R003 authorship, separately unaccepted. R001 and R002 bytes are preserved. Historical source-zero replay remains MISSING after prelaunch EPERM; no retry, permission change, alternate launcher, memory/search call, model spawn, Git, Goal, service or control edit occurred. Numerical C programs were not run; P's checker was read only; R001's failed Python checker was not retried. Current read-path and administrative parser failures are recorded without recasting them as mathematical evidence.
