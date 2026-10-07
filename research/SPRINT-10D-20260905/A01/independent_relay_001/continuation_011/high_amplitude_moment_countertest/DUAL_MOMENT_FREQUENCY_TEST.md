# The phase-sensitive frequency pairing: a necessary constraint, not a zeroth-order obstruction

Status: exact supporting derivation, not requested as a separate fresh theorem. Dependency tag: CONDITIONAL_ON_AN_ORIGINAL_SAME_DATA_PAIR. The complete fixed-shape analytic-frequency foundation and outgoing cancellation argument are in the fully read c007 N_scale_identity_v1/proof.md and N_physical_variations_v1/proof.md, bound in SOURCE_BINDING.json. No verdict is a premise.

## 1. Full statement of the added pairing

Let D_1,D_2 have precisely the original assumptions: bounded one-sided C-infinity open obstacles, connected individual exteriors, full Dirichlet condition, the same k>0, real unit d and coefficient-one exp(ikx dot d), outgoing scattered fields and identical full complex far field F. No regularity or connectedness of their common-exterior pockets is assumed.

Let W_j be the zero extension of U_j. Their difference has compact support by Rellich equality outside a ball. Put

    M=integral_R3 (|W_1|^2-|W_2|^2),
    M_c=integral_R3 (W_1^2-W_2^2),
    A(omega)=partial_q [F_1(omega;d,q)-F_2(omega;d,q)] at q=k.

Both integrands have compact support. The retained conjugated identity is

    L_F(A):=4pi A(d)-2ik integral_(S^2) A conjugate(F)=2k M. (1.1)

The identical argument without conjugation gives

    4pi A(-d)=2k M_c.                                      (1.2)

For proper nesting D_1 subset D_2, put Z=W_1-W_2. Then

    M=integral|Z|^2>0,       M_c=integral Z^2,
    |M_c|<M,                                                 (1.3)

and consequently

    |4pi A(-d)|<L_F(A)=2k integral|Z|^2.                      (1.4)

The right side in (1.4) is a strictly positive real number. Formula (1.4) does not claim that the backward derivative A(-d) is nonzero; it may be zero. It is a restriction on a derivative that is not part of the original measured data.

## 2. Derivation on the individually smooth exteriors

The complete analytic-frequency proof in the bound c007 source uses a fixed-eta combined layer operator, Fredholm invertibility by interior impedance and exterior outgoing uniqueness, and its analytic inverse near each real k>0. It proves that each fixed-shape frequency derivative dot U_j is smooth up to its own boundary and

    (Delta+k^2)dot U_j=-2k U_j,
    dot U_j=U_j=0 on boundary D_j.

Choose one sphere S_R containing both closures. At the base frequency U_1=U_2 and their normal derivatives agree on and outside S_R by Rellich. The difference V=dot U_1-dot U_2 is an outgoing homogeneous Helmholtz field outside S_R, even though individual frequency derivatives need not be outgoing: differentiate the exterior Green representation for u_1^s(q)-u_2^s(q). Its base Cauchy data vanish on S_R, so every term differentiating the kernel vanishes, leaving an ordinary outgoing potential at frequency k. Its far field is A.

Apply Green's second identity separately to dot U_j and U_j on B_R minus closure(D_j):

    integral_(S_R)[dot U_j partial_r U_j
                         -U_j partial_r dot U_j]
        =2k integral_(B_R minus closure(D_j)) U_j^2.

The original obstacle boundary makes no contribution, because both traces vanish there. Subtract the two identities. The common U on S_R yields

    integral_(S_R)[V partial_r U-U partial_r V]=2k M_c.       (2.1)

No integration on the boundary of a difference domain has occurred.

Write U=p+s outside S_R. The bilinear flux between the two outgoing homogeneous solutions V,s vanishes. This follows either from their uniform outgoing expansions, where the leading ik product cancels and the remaining sphere integral tends to zero, or from the outgoing spherical expansion. Since that flux is independent of R, it is zero at the chosen sphere.

The remaining plane pairing is exactly

    integral_(S_R)[V partial_r p-p partial_r V]=4pi A(-d).

Indeed the far-field coefficient of the outgoing Green representation of V at observation direction -d has the plane factor exp(+ikd dot y)=p(y). Substitution into (2.1) proves (1.2), with its sign and -d argument fixed.

For comparison, replace U_j in the same calculation by conjugate(U_j). Its outgoing-versus-conjugated-outgoing flux is -2ik integral A conjugate(F), while its plane contribution is 4pi A(d); this reproduces (1.1). Thus the two equations are genuinely conjugated and unconjugated versions of the same smooth-domain identity.

## 3. Strictness for a hypothetical nested physical pair

Since G_2 is a connected subset of G_1 and the fields agree near infinity, analytic continuation gives U_1=U_2 on G_2. Therefore Z equals U_1 on the bounded open set Omega=D_2 minus closure(D_1) and vanishes elsewhere almost everywhere. The zero extensions are locally H^1 because their whole traces vanish; Z is a compactly supported H^1 function. This argument requires no smoothness of boundary Omega, even if the obstacles touch.

Proper inclusion of these one-sided smooth domains makes Omega nonempty. To see this without a measure assumption, if D_2 were contained in closure(D_1), openness would give D_2 contained in int closure(D_1)=D_1, contrary to proper inclusion. A point of D_2 outside closure(D_1) has an open ball in Omega.

The analytic physical U_1 cannot vanish on any such ball, or it would vanish on connected G_1, contrary to p plus an outgoing field. Hence M>0. The triangle inequality gives |integral Z^2|<=integral|Z|^2. Suppose equality holds. Choose beta so that exp(-2i beta)integral Z^2 is nonnegative real. Then

    integral [|Z|^2-Re(exp(-2i beta)Z^2)]
       =2 integral [Im(exp(-i beta)Z)]^2=0.

It follows that Im(exp(-i beta)U_1)=0 on Omega, and therefore on all connected G_1 by real-analytic unique continuation. But on a far ray x=r d,

    Im(exp(-i beta)U_1(r d))=sin(kr-beta)+O(1/r),

which cannot vanish for all sufficiently large r. This contradiction proves the strict inequality in (1.3). It also explains precisely where the coefficient-one plane wave enters the strictness argument.

## 4. Why this does not close the original-pair problem

Equations (1.1)-(1.2) determine two linear functionals of the unknown frequency derivative A from two relative volume integrals. The original observation asserts only equality at q=k; it does not assert A=0. The fully retained c007 proof already proves A is nonzero for every distinct matching pair, including nonnested ones with M=0. Thus an argument setting A(-d), A(d), or L_F(A) to zero would add unmeasured derivative data.

The first unsupported step is exactly:

    equality at the one measured frequency
         => equality of the frequency derivative pairing.

Nothing in the force, stress, or two phase-sensitive moment formulas establishes that implication.

There is also no sign for M_c, and no implication M>0=>M_c not zero. For an explicit PDE test take U=Psi(theta)[y_1(r)+E t j_2(r)] between any two of the exact zero graphs in PROOF_v2.md. The shell is rotationally invariant; integration in the azimuth gives integral U^2=0, while integral|U|^2>0. Both real and imaginary parts are nonzero. This tests the proposed sign inference on an exact smooth bounded zero shell; its incident field is auxiliary, so it does not manufacture an original physical pair.

This note records a complete necessary-condition refinement and its exact boundary. It is not an exclusion of a fixed-frequency coincidence and is not proposed as a separate duplicate verification packet.
