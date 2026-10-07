# R2 separate independent audit of submission02_SC

Assessment: **CORRECT** for the finite-cap carrying theorem, and separately **CORRECT** for the specified limit L. This assessment is independent of the T/P/G/F assessment. It is not original SC or CB acceptance and is not a verification-service result. CB=UNRESOLVED; SC=UNRESOLVED.

## Frozen scope and binding

This bounded addition was expressly assigned to the same R2 context after the T/P reconstruction. No new role, model, reviewer, or verifier was started. No author verdict, other reviewer report, or prior verification output was read. The SC FREEZE_BINDING.json was used only to locate source originals and check hashes, not as evidence of correctness.

| Input | SHA256 |
|---|---|
| submission02_SC/STATEMENT.md | 53b89da05372e60b1e05d2f789a71fa1d78089eb0d2740cfead3eff3564ca65a |
| submission02_SC/PROOF.md | 0627c12cdb9263bdf2381a55441b281c6d8117915c9cc10667d69c4f80b11cd5 |
| submission02_SC/BINDING.json | 6cd454c5f3df233f7845db15c956b7ed856cc06a88f4e906c68fb4a4b8cee19e |

The copied inputs are in `frozen_SC/`. All line references below refer to that frozen PROOF.md. The whole combined statement, including the separate limit and its fixed-load scope, was audited. The near-sphere calibration and any earlier project assertions were not imported.

## Finite geometry and complete physical response

For A>h>h0>0 and sigma<ell<pi A, let E(t) be the flat positive exponential used in the statement. F=psi_ell(s)+chi(u^2+v^2) is smooth even at s=0 because psi vanishes on a neighborhood of zero. F<1 forces |s|<ell and u^2+v^2<h^2. At F=1 at least one summand is positive. If it is psi, |s|>0 and its signed s derivative is nonzero; if it is chi, u^2+v^2>h0^2>0 and its radial derivative is nonzero. Thus grad F is nonzero on the entire wall.

The radial derivative (s,u,v).grad F is strictly positive on F=1. Every ray starts at F=0 and eventually exceeds one, with strict increase once F is positive. Its unique boundary radius R(omega) is smooth by the implicit function theorem. The displayed radial map using c<min R and a nondecreasing smooth cutoff has derivative

    c + eta(t)(R-c) + t eta'(t)(R-c) > 0.

It is linear near the origin and smoothly invertible, so closure(K_ell) really is a smooth ball. This proves simple connectivity directly, not from homology. The bending map X has positive scale (A+u)/A and is injective on a neighborhood of the compact closure because the entire angular interval has length less than 2pi and rho>=A-h>0. It produces a smooth embedded ball of positive thickness.

Exterior connectivity follows from the explicit meridian cross-sections: outside their disks one can move outward from the cross-section center until reaching the axis or the region outside the reference torus. Both connect to the clear angular gap or to large |z|. This applies to endpoint-plane fluid points as well. The endpoints at s=+/-ell are genuine planar cap disks of radius h0, and the positive smooth radial gradient makes their flat joining to the rounded rims a regular C-infinity boundary. Both rims and the retained toroidal side are present. In particular, no disk of zero thickness is counted as material.

As ell increases, psi_ell decreases pointwise. Thus these are nested materials for fixed A,h,h0,sigma, with a strict core-arc witness for different ell. The explicit pair in the statement satisfies every parameter inequality; its 3pi/4 core point is strictly inside the long material and outside the short closure.

The combined potential is signed consistently with the outward material normal:

    (1/2 I+K-i eta V) mu = -p on the complete boundary, eta=k>0,
    s=(D-i eta S)mu,
    f(theta)=integral[-ik theta.n-i eta] exp(-ik theta.y) mu(y) dS_y.

The exterior double-layer trace is +1/2 I+K; the jump of the single-layer normal derivative is -I. In the homogeneous integral-equation kernel, exterior uniqueness gives w^+=0, so w^-=-mu and partial_n w^-=i eta w^-. The imaginary part of the interior Green identity forces the interior boundary trace to zero; Cauchy uniqueness then gives mu=0. On the smooth closed surface K and V are compact of order -1 relative to the identity, so Fredholm index zero proves invertibility. Smoothing of the homogeneous second-kind equation justifies the regularity used in this kernel argument. No interior Dirichlet eigenfrequency is excluded.

The five wall blocks are partitions of that one whole-boundary equation, not independent loads. The right-hand side is the same nonzero p=exp(ikz) on side, caps, and rims. Since on caps n=+/-e_phi, partial_n p=0 there but p is not zero. This distinction is respected.

For each integer m, Fourier integration of the observation azimuth gives

    B_m=(-i)^m exp(-im phi-iktz) J_m(k rho sqrt(1-t^2)),
    F_m(t)=integral(partial_n B_m-i eta B_m)mu.

Differentiating B_m yields exactly the n_rho, m n_phi/rho, and k t n_z terms in (2.6), with the correct cap signs. All m, all radial/polar orders, and all five wall pieces remain. The unprojected boundary inverse includes all mutual interactions and the original forcing.

## Cap reflection and exact injectivity

The local Cauchy principle used is justified in the actual flat cap chart: zero Dirichlet and normal traces remove both distributional surface terms upon extension by zero; elliptic regularity and constant-coefficient analyticity force local vanishing. A zero-Dirichlet solution can similarly be reflected oddly through the plane, with continuous normal derivative and no surface term. All required high cap derivatives therefore exist.

For the reflection lemma, take any meridional plane Pi containing the original d-axis, reflection J, and an interior zero disk C of a physical U in the unbounded component H of G intersection J(G). The function W=U+U composed with J solves Helmholtz on H. On C, W=0 and its normal derivative is zero because J reverses the plane normal. Cauchy uniqueness and continuation yield W=0 on H. But J leaves z invariant, and at infinity

    W=2 exp(ikz)+O(1/r),

which is impossible. No rotational symmetry of U is assumed.

For ell1>ell2, equality of complete far fields gives equality of the total fields throughout G_ell1 by outgoing Rellich and connectedness. The long positive cap lies strictly in the short field's fluid domain, so the latter field has zero trace on this disk. Its whole positive meridional half-plane, at azimuth ell1/A, misses the short material and its closure. Every vertical ray through the disk is fixed by J, lies in both exteriors, and reaches the exterior of a containing sphere. Thus the disk is actually in H, not in a possibly hidden bounded common-fluid component. The reflection contradiction proves injectivity for every allowed fixed set of parameters and every positive k, with no smallness condition.

## Strict infinite azimuthal support

L=x1 partial_x2-x2 partial_x1 commutes with Helmholtz and kills the fixed p. It is a smooth local differential operator on the whole physical exterior, even though that exterior is not invariant under rotations. No global Fourier projection through material is taken.

Near a flat cap, cylindrical coordinates give L^2 U=-T U with

    T=rho^2(partial_rho^2+rho^(-1)partial_rho+partial_z^2+k^2).

T is tangential to that planar cap and commutes with L. Since U=0 there and is smoothly oddly extendible, L^(2j)U=(-T)^j U has zero trace for every j. Therefore V_M=A_M(L)U vanishes on the cap, and its normal derivative is +/-L V_M/rho.

W_M=L A_M(L)U is an outgoing Helmholtz field: its only incident contribution is killed by L. Its complete far field is L A_M(L)f. If this were zero, outgoing Rellich and connected continuation would make W_M zero everywhere. Then V_M has both zero Cauchy traces on the cap and also vanishes everywhere. Yet A_M(0)=1, so V_M=p+O(1/r), a contradiction. Hence the stated strict L2 norm is positive for every finite M.

Parseval with surface element dt dphi gives the exact weighted sum in (4.1); its multiplier vanishes precisely on m=0,+/-1,...,+/-M. Smoothness of the far field justifies each fixed angular derivative and the infinite sum. Consequently there are arbitrarily large nonzero |m|. The proof does not claim every individual m is nonzero or provide a uniform numerical lower bound. The central finite-azimuth obstruction follows by applying the same local differential operator to a field on an open central ball and continuing it, not by presuming a separated full exterior field.

## Separate limit L: true walls, spaces, and uniform inverse

Set ell_epsilon=pi A-epsilon and sigma_epsilon=epsilon, with 0<epsilon<pi A/2. Both conditions are necessary for the stated limit. The explicit psi_epsilon=E(2-(pi A-|s|)/epsilon)/E(1) decreases as epsilon decreases. The increasing materials fill the reference solid torus except for its azimuth-pi meridional disk.

For each fixed cross-section q=u^2+v^2<h^2, the physical fluid interval has angular length 2epsilon[2-tau(q)]/A, where 0<tau<=1. Its physical length is at most 4epsilon(A+h)/A. Its endpoints lie on real cap or rim walls, with zero traces. The one-dimensional two-endpoint Dirichlet Poincare inequality, integrated over the cross-section, gives the exact constant 4epsilon(A+h)/(pi A). The cylindrical Jacobian is constant along an individual fiber and does not spoil this inequality. It controls every angular mode. The bound is for the actual fluid slit, not for an artificial screen.

On a fixed containing ball, use H=H1 and the actual zero-extended spaces V_epsilon={v=0 a.e. on D_epsilon}, V_T={v=0 a.e. on T}. For the smooth material boundaries, these are precisely the zero-material-trace energy spaces. Weak limits in V_epsilon_n vanish on each fixed D_delta and therefore a.e. on T; the missing disk has zero volume. Constant sequences from V_T belong to every V_epsilon. This proves both Mosco conditions directly. A positive-capacity disk inside an open material cannot sustain an H1 function that is zero a.e. throughout that material. Thus no screen trace or hidden finite-energy slit mode is silently retained or removed.

The common form includes the exact all-order outgoing sphere map Lambda_k and the fixed original-plane load g=<partial_n p-Lambda_k p,gamma v>. The no-real-zero Wronskian argument validates every harmonic multiplier at every k>0. The difference Lambda_k-Lambda_0 has O(1/(l+1)) multipliers and is compact from H^(1/2) to H^(-1/2). Thus a=a0+b on the single fixed H, where a0 is Hermitian with a0(v,v)>=||v||_H^2 and b:H->H* is compact. These constants do not invoke any uniform smoothness at the shrinking rim.

Each restriction to V_epsilon or V_T is Fredholm of index zero and injective by actual exterior outgoing Dirichlet uniqueness. Uniform inverse boundedness is genuinely proved: otherwise normalize approximate nullvectors v_n in V_epsilon_n to norm one. A weak subsequential limit is in V_T, and testing against the included V_T shows that it is a torus nullvector, hence zero. Compactness gives b(v_n,v_n)->0; the residual bound tested against v_n gives a(v_n,v_n)->0. Coercivity then contradicts unit norm. There is no assumed uniform inverse, no spectral-gap exclusion at k, and no curvature-uniform trace theorem in this step.

The actual total fields are bounded and have unique weak limit U_T. Since U_T belongs to every V_epsilon, w_epsilon=U_epsilon-U_T belongs to V_epsilon. The exact equation gives

    a(w_epsilon,w_epsilon)=g(w_epsilon)-a(U_T,w_epsilon)->0.

Again b(w_epsilon,w_epsilon)->0 and a0 is coercive, proving strong H1 convergence. This also forces the entire slit gradient energy to zero. The Poincare estimate adds an O(epsilon) L2 bound but does not imply an unstated H1 rate.

## Full outgoing, holomorphic, and load convergence

Traces of the difference on a fixed outer sphere tend to zero in H^(1/2). Its complete far-field coefficients are (4pi/k)(-i)^(l+1) times the trace coefficients divided by h_l^(1)(kB). The factorial decay of that inverse multiplier dominates every fixed spherical derivative weight. Thus the full far fields converge in every fixed C^j norm, with every l,m included.

The central sphere S_b, b<A-h, has a fixed material-free annulus. Strong H1 convergence and interior elliptic estimates give convergence of both Cauchy traces there. For a complex vector z with |z|<=L<b/4 and real |y|=b, the bilinear squared distance differs from b^2 by at most 2bL+L^2<b^2. A single holomorphic square-root branch therefore exists for all such z,y. The interior Green representation has the sign Phi partial_n v-(partial_n Phi)v and gives uniform convergence on the complex ball. This controls genuine holomorphic fields, not only real-axis agreement.

On a closed polydisc with sqrt(3)r2<L, Cauchy estimates give |c_alpha|<=M_epsilon r2^(-|alpha|). Summing the three-variable geometric series gives M_epsilon/(1-q)^3. For |alpha|>N, q^|alpha|<=(q/q')^(N+1)(q')^|alpha|, which gives the exact displayed tail bound. These are absolute norms over every Cartesian multi-index. They make no finite-mode assumption and give no equality at positive width.

The fixed-load extension is also justified. A cutoff equal to one around the reference material reduces a local Helmholtz incident load q to a fixed compactly supported forcing away from all cut materials. The same restricted-form proof applies for each fixed functional in H*. Uniform operator bounds and a finite-net argument give uniform convergence on compact sets of such functionals. On a fixed central sphere separated from the material, the outgoing Green kernels smooth bounded energy Cauchy data into a relatively compact family of local q and cutoff forcings. Uniform inverse bounds then provide the stated feedback convergence, including every nonaxisymmetric mode. This does not make the torus feedback itself small and gives no uniformity over moving torus positions or changing attachments.

The precise conventional energy norm for that example is H^(1/2)(S_c) x H^(-1/2)(S_c), restricted to compatible outgoing Cauchy pairs. The source describes this as bounded Cauchy data without printing a norm; specifying these spaces would improve the statement. The smoothing argument proves the assertion in this natural energy setting and, more generally, any fixed finite-order distribution norm for which the separated kernel pairing is bounded. It does not cover an unspecified class with no norm bound at all.

## Original-source verification and limits of the review

The Hu-Liu WIAS 1952 (2014) original text, Lemma 3.1, states the reflection result on a symmetric connected domain whose two sides are connected, for Helmholtz and zero Dirichlet data on the hyperplane. This matches the quoted background. The source points to harmonic/Helmholtz reflection literature rather than giving a separate long proof there; the actual local distributional proof was reconstructed above. None of the paper's point-source uniqueness conclusions is transferred to this unit-plane problem.

Kirsch 1993, Theorem 2.1 proof, equation (2.7) and the following compactness/variational argument on printed pp.84-85, contains exactly the all-harmonic outgoing sphere map and its comparison with the Laplace map. Printed pp.83-84 were additionally rendered from the PDF to resolve OCR omissions. The shape-derivative theorem is not a limit theorem for the changing cap geometry and was not used as one. The changing-space and uniform-inverse proofs above are direct.

No counterexample or unsupported mathematical arrow was found in the frozen finite-cap theorem or the specified limit L. The real scope limitation remains: these positive-width devices have different data when only ell varies, and every positive width has an infinite azimuthal tail. Their approach to an axisymmetric torus does not construct an exact finite-width match, nor a connected multi-device SC material. The first open arrow is **a finite-positive-geometry full infinite-azimuth matching and return construction under the original unit plane**.

Reproduction requires the exact geometry formulas, all-boundary combined-potential equation, reflection/filter identities, and fixed-Hilbert-space variational estimates above. No numerical scattering experiment is a premise. Hashes of the exact inputs and consulted source originals are in `INPUT_BINDINGS.json`; review files and source renders are covered by `CHECKSUMS.sha256`.
