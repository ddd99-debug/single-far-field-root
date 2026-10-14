# C135 paid proof chain and explicitly unpaid target

Terminal verdict: CHECKPOINT. This is a proof inventory with the reconstructed interfaces written out. It is not a proof of T_N. The only independently checked new packet is packet001, whose files remain immutable. The source and contribution limits in SOURCES_USED.md and CONTRIBUTION_CORRECTION_001.md apply throughout.

## 1. Full physical bridge, including the reverse implication

Put L=Delta+k^2, so L Phi=-delta. Smooth Dirichlet regularity gives smooth e and its conormals on the two smooth walls. Green's second identity on the full shell, with e=0 on every boundary component, gives

    e=S_+r_e-S_-q_e in Omega,
    0=S_+r_e-S_-q_e off closure(Omega).                       (1)

The first formula follows by excising a small sphere about the evaluation point; the second has no pole. The inner shell outward normal is -nu_-, which fixes the minus sign. This operation sums over every shell component and never prescribes q and r separately.

Suppose S_+r_e=p throughout D_+. Equation (1) gives S_-q_e=p in D_-. Set U_-=p-S_-q_e on G_- and U_+=p-S_+r_e on G_+. Both solve Helmholtz in their own fluids and have zero whole Dirichlet trace by single-layer continuity. Their scattered fields are outgoing. On the full shell U_-=e, and on G_+ their layers agree, so their full far fields agree. On the inner wall the exterior derivative of U_- is q_e because U_-=e in the shell collar. On the outer wall the single-layer normal jump is partial_nu(Sr)_exterior-partial_nu(Sr)_interior=-r; the interior equals p, so partial_nu U_+=r_e. Thus these are exactly the actual source normals. Exterior uniqueness identifies these fields with the physical scattering solutions.

Conversely suppose the original plane produces equal full far fields. Rellich outside a containing sphere and analytic continuation on connected G_+ give U_-=U_+ on G_+. Since Gamma_+ lies in the actual inner fluid, U_- is smooth across it and has zero trace there. Its restriction e to the whole shell is smooth, solves Helmholtz and has zero trace on both walls; collar cutoff approximation gives e in H1_0. Its inner normal is the actual q_-, and its outer normal equals the actual r_+ by continuity across Gamma_+ and equality of the fields on its exterior side.

For any one physical obstacle and incident entire f, define W=f inside the material and W=-u^s=f-U in its exterior. W is continuous across the wall and its exterior-minus-interior normal derivative is -partial_nu U. Therefore L W=-(partial_nu U) delta_Gamma. The outgoing single layer S(partial_nu U) has the same distributional equation. Their difference is globally homogeneous and outgoing outside a ball; the outgoing spherical expansion, zero flux and analytic continuation make it zero. Hence

    S(partial_nu U)=f inside D, and S(partial_nu U)=-u^s outside.

For the outer obstacle this gives S_+r_e=p throughout D_+, proving the reverse implication. This is the reconstructed C134 equivalence, not new coverage. Physical fields were never extended through material as homogeneous solutions; the piecewise distributional construction explicitly retains their surface source.

## 2. Entire tempered angular representation

If an entire tempered f satisfies Lf=0, its spatial Fourier transform T satisfies (k^2-|xi|^2)T=0. Consequently T is supported on |xi|=k. In local coordinates (omega,t) near that sphere with t=|xi|-k, the multiplier has a nonzero smooth factor times t, so tT=0. Decompose any test function as its restriction at t=0 times a fixed transverse cutoff plus t times a smooth test. The latter is annihilated, proving that T is a distribution on the sphere with no normal derivatives. After the convention-dependent nonzero Fourier scaling is absorbed into alpha, f=H alpha.

Conversely a sphere distribution has finite order; applying it to the exponential produces an entire Helmholtz function with polynomial growth on real space. Fourier injectivity proves uniqueness of alpha: pushing it to |xi|=k is injective by extending sphere tests to a tubular neighborhood, and the Fourier transform of compactly supported distributions is injective by Fourier inversion on Schwartz tests. This also proves uniqueness of the continuation, together with analytic continuation from D_+. Existence of that entire tempered continuation is still a real requirement in E_ent, not a consequence of a local analytic germ.

## 3. Time reversal with its smooth correction

Let C alpha(omega)=conjugate(alpha(-omega)) and c=k/(8pi^2). For any compact surface density q,

    (S_out-S_in)q
      =i c H[ integral_Gamma exp(-ik omega.y)q(y)dS_y ].       (2)

Indeed integrate exp(ik omega.z) over the sphere to get 4pi sin(k|z|)/(k|z|); (2) is then exactly the difference of outgoing and incoming kernels. For a compatible alpha, write F_alpha=-integral exp(-ik omega.y)q(y)dS_y in FF4 normalization, using either correlated wall source. Conjugation of the total field gives

    conjugate(U)=H(C alpha)-S_in conjugate(q)
       =H(C alpha-i c C F_alpha)-S_out conjugate(q).

Thus T alpha=C alpha-i c C F_alpha lies in K, represents conjugate(e), and has far field F_(T alpha)=C F_alpha. All sources and both whole walls have been retained. Since C is antilinear and C^2=id,

    T^2 alpha=alpha+i c F_alpha-i c F_alpha=alpha.             (3)

The far-field term is smooth and cannot be discarded as an actual incidence. It can be discarded ONLY when recording atomic coefficients: A_d(T alpha)=(conjugate(b),conjugate(a)). Hence delta_d in K would give two independent atomic columns (1,0),(0,1), proving the conditional implication T_rank => T_N.

## 4. Critical angular Gram: calibration only

Let w_l=1/(1+l(l+1)). The addition theorem and antipodal parity give for the two atomic directions

    A_L=sum_(l<=L) w_l(2l+1)/(4pi)=log L/(2pi)+O(1),
    B_L=sum_(l<=L) (-1)^l w_l(2l+1)/(4pi)=O(1).

The first follows by comparison with 2/l, whose error is summable; the second follows from the alternating series after finitely many initial terms. For a smooth h, repeated integration by parts with the sphere Laplacian makes its harmonic coefficients decay faster than any power. Cauchy--Schwarz within each l, together with sum_m |Y_lm(d)|^2=(2l+1)/(4pi), makes the weighted atom/h cross series absolutely convergent. The h/h series is absolutely convergent as well. Thus for TWO FIXED profiles,

    G_L(i,j)=[a_i conjugate(a_j)+b_i conjugate(b_j)]
                         log L/(2pi)+O(1),
    det G_L=|a_1 b_2-a_2 b_1|^2(log L)^2/(4pi^2)+O(log L).

The O(1) constants may depend on the fixed smooth corrections. No uniformity is asserted along the near-kernel sequence in CHECKPOINT_003. No H^-1 or L2 membership of a delta is assumed; every finite sum is defined directly. The missing geometric conclusion is det G_L=o((log L)^2) for actual fixed compatible profiles. None of this algebra establishes it.

## 5. Actual constructions and failed arrows

The complete cap geometry/layer proof is CHECKPOINT_002. The entire order-one construction, axis regularity, complete two-wall geometry, exact layer/normal identities and distributional independence are in the immutable PROOF_PACKET_001.md. The coordinator's native review checked exactly that statement/proof/dependency object, as recorded in review_001. Its current mechanism has a historical smooth predecessor and is not counted separately as new.

The subsequent actual-kernel investigations are preserved, with their first missing lines:

1. CHECKPOINT_005: the two full wall pairings coincide and yield one optical identity; incident-incident flux is exactly zero. Turning that signed identity into a positive atomic determinant upper bound is unpaid.
2. CHECKPOINT_006 and CONTRIBUTION_CORRECTION_001: the phase cutoff and period necessity are historical, including the original unit plane. Their reformulation does not eliminate surviving periods or detect the smooth coset.
3. CHECKPOINT_007: the exact identity integral t(kappa) conjugate(r_z)=(kappa^2-k^2)<U_-(kappa),z> retains the nonzero spectral displacement. Setting the unmeasured nearby-frequency defect to zero is invalid.
4. CHECKPOINT_008: boundedness, unbalanced zero-order atoms and compact zero set coexist with a winding circle for p-2j_0, the coordinator's actual STEER_005 auxiliary input. That field has no complete zero wall and is not asserted to be in K. Therefore only the relaxed phase inference is refuted.

These are explicit mechanism boundaries. They neither prove the order-zero full-wall implication nor show all possible methods exhausted.

## 6. Main target: proof not available

The first open arrow is the implication from the actual correlated complete q/r reproduction conditions at the single original k to exclusion of S_+r=p on all D_+. T_rank and the weaker pure-delta coset obstruction are both unproved. No remaining step is labeled automatic. This is why the terminal verdict is CHECKPOINT, although the tightly scoped packet001 received an independent native correct response.
