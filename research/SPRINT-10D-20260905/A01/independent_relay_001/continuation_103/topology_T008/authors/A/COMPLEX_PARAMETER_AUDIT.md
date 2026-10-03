# Complete selected iteration: complex-parameter and bounded C2 audit

AUTHOR_RESEARCH. This audits the SAME old selected iteration. It does not change its real outputs, claim a new state set, or promote continuity to C2/analyticity by terminology. EARLY_CHECKPOINT.md is preserved; the weaker C2 test below incorporates the lead's subsequent steering.

## 1. What was read and what is being tested

Read the complete C095 central, infinite-inverse and corrected analytic-foundations proofs, original certificate code and payload. Relevant bearing steps are an:propagation, an:normal-bounds, an:real-inverse, an:projected-correction, an:conformal-correction, an:complex-Q and an:iteration. The finite-correction lemma concerns a DIFFERENT prescribed trial and does not prove parameter analyticity of the selected infinite iteration.

The finite parameters are eta=(t,u,chi) in a local lift of the phase cylinder. Physical parameters and wall velocities are real. Complex parameters are only a device for estimating derivatives. The input is g=(1-t)q0(u,chi)+t p, and controls remain the actual real sums produced by the old iteration; zero-control is imposed afterward.

## 2. Lawful reflection: the first algebraic issue is repairable

For a holomorphic coefficient family F(eta,mu), reflection on the real slice must be extended by

    F^natural(eta,mu)=overline(F(bar eta,bar mu)).                 (2.1)

Here the outer conjugation reflects Taylor coefficients. Formula (2.1) is holomorphic in eta and mu wherever both parameter domains are defined. It agrees with the old angular # operation for real eta. In contrast, `overline(F(eta,bar mu))` is generally antiholomorphic in eta.

Write zeta^+=u+iv, zeta^-=u-iv, with v=1/10 fixed. The lawful extensions of the old real projections are

    R F=(zeta^+ F^- -zeta^- F^+)/(2iv),
    S F=(F^+-F^-)/(2iv),

where F^- is the reflected family. A geometry or modulus coordinate that is real on real eta has Phi^natural=Phi and Q^natural=Q after coefficient reflection. Thus reflection in this sense commutes with the SAME holomorphic diagonal Q^N. It does not replace Q by its complex conjugate at a moving complex point.

The minus scattered field is the reflected INCOMING solution, not another outgoing solution. Its kernel uses exp(-iR)/(4pi R), and its radial denominator is H_l^-(bQ)=j_l(bQ)-i y_l(bQ). This distinction is necessary to complexify both full reflected kernels in the real-wall operator.

The scalar denominators 2iv and the finite entire-control denominators are harmless on a fixed small complex parameter neighborhood. The original D_n(u) are polynomial/rational analytic functions of u after the prescribed real constants have been fixed. Their tail lower bound is relative to Qbar^(n+1); the finite head is finite. Thus the seed high inverse admits a small uniform complex u neighborhood. None of this alone controls its deformed infinite reflected counterpart.

## 3. Scalar flux can also be polarized lawfully

The real quadratic update uses the shell flux to remove the constant residual. This cannot be justified at complex parameters by speaking of a physical complex obstacle or by using conjugation at fixed eta.

The appropriate identity has two fields U^+,U^- solving the same pulled Helmholtz equation, with zero complete inner values. The pulled bilinear Green identity gives

    integral_B (U^- partial_nu U^+ -U^+ partial_nu U^-) J_B dOmega=0.  (3.1)

Here J_B and the normal factors are their analytic geometric extensions with the same geometry, and the minus field reflects both input and outgoing kernel. On real eta, (3.1) is the usual imaginary Green identity up to 2i. It can also be derived algebraically from the symmetric pulled differential operator, so no positivity of a complex domain is needed.

For a paired update with

    F_new^+=zeta^+ c_*+R^+,
    F_new^-=zeta^- c_*+R^-,

the coefficient c_* is the same complexification of the real scalar. Equation (3.1), divided by 2i, becomes

    c_* K_new + integral (R^- b_new^+-R^+ b_new^-)/(2i) J_new=0,
    K_new=integral (zeta^- b_new^+-zeta^+ b_new^-)/(2i) J_new.

At the real seed K_new=-4pi b^2 v alpha !=0. Once a quantitative common bound on the full complex normals and area is supplied, this identity controls |c_*| by the paired remainder norm. The identity itself is exact. The size of its valid complex neighborhood is part of the outstanding iteration estimate.

## 4. Why the written common-disk argument is incomplete

In an:complex-Q, on a geometry annulus A_h the forward residual is bounded and holomorphic in a slightly smaller angular space when

    |log Q-log Q_center|<c delta.                         (4.1)

This is an appropriate one-step Taylor domain. The real induction uses delta_n=delta0*2^(-n-1). The intersection of disks justified only by (4.1) need not contain a parameter polydisk of positive radius for the full selected sequence. A uniform bound for real Q_n does not change that fact. Neither pointwise finite-step holomorphy nor uniform real convergence fills the gap.

All required positive-width limits are explicit in the old proof. They do not automatically supply a PARAMETER neighborhood independent of n. The distinction is between spatial analytic width and parameter holomorphy.

## 5. Tested repair by outer-width transport

Along the complex radial segment s(x)=(1-x)log Q, the natural angular width is

    w(x)=H+(1-x)log|Q|.

Coefficient transport `y_l(x) -> Q^((1-x)l)y_l(x)` identifies it isometrically in modulus with the fixed outer A_H space. Forward radial degree factors cancel and reversed factors decay in the complete Green construction. At the inner endpoint this is h -> Q^N h. The Laurent denominators obey

    |1-Q^(2n)|>=1-q_+^2>0

whenever |Q|<=q_+<1, and the H_l^+/- denominators are controlled by the complete radial asymptotics plus finitely many low degrees on a compact complex Q neighborhood. These are useful exact pieces of a repair.

The unresolved piece is the COMPLETE normalized reflected shape operator, with both actual source-dependent normals, transported multiplication, the b_R reciprocal, full outgoing/incoming kernels, all shifted rows, and source/area terms. Bounds for the propagation K alone do not bound the inverse of their reflected difference. One must establish norm-holomorphic boundedness and a perturbation radius in the very same fixed input/output norms before applying the real inverse's Neumann argument.

An elementary operator countertest prevents skipping that step: in a fixed weighted sequence space the diagonal `(Q/Q0)^n` is unbounded for Q>Q0; for Q<Q0 its difference from I has norm at least one. Therefore small |Q-Q0| does not give norm-smallness for separated unnormalized degree factors. All cancellations and conjugations must be completed BEFORE estimating. The old real variable-D formula addresses this real issue, but is not by itself the quantitative complex extension of the entire reflected update.

No statement that this repair is impossible is made. No common complex disk is claimed established in this role.

## 6. The bounded C2 test requires less

The lead correctly pointed out that C2 need not require a common complex disk or real analyticity. The precise sufficient condition can be proved without a black-box theorem.

Let Delta_n(eta) denote a selected increment, measured in one fixed smaller limiting geometry norm together with the modulus/control norms. Suppose that uniformly for real eta in a compact small parameter set it has a holomorphic extension to a complex polydisk of radius r_n centered at eta, with

    sup_disk ||Delta_n|| <= M_n,
    sum_n M_n/r_n^2 < infinity,                       (6.1)

and analogous initial data regularity. Cauchy's formula gives, for every multiindex |a|<=2,

    ||partial_eta^a Delta_n(eta)|| <= C_a M_n/r_n^|a|.

Thus both first and second derivative series converge uniformly. Applying the fundamental theorem of calculus on real coordinate segments identifies their sums with derivatives of the selected limit. This proves C2 on the interior. The same statement holds for all fixed derivatives if the corresponding sums converge. The outgoing Cauchy data can then be composed with the fixed-sphere physical inverse, provided its derivative norms on this same geometry neighborhood are included.

In particular, the concrete bounds

    M_n <= C exp(Cn) theta^(2^n), 0<theta<1,
    r_n >= exp(-C(n+1)^2)                              (6.2)

would imply (6.1), since the negative term (log theta)2^n dominates every quadratic polynomial in n. This does not imply analyticity.

How one could obtain (6.2): a COMPLETE one-step complex update with a radius >=c delta_n^K and a Lipschitz bound <=C delta_n^-K gives composed radii at worst exp(-C(n+1)^2), because the product of the first n inverse powers of delta_j is exp(O(n^2)). If its paired residual also obeys a quadratic majorant on those disks, the increment bounds have the old superexponential form. These implications are explicit; their physical premise must still be proved.

## 7. Exact first unproved estimate in that weaker test

The required estimate is a uniform polynomial-in-width extension for the COMPLETE normalized selected inverse/update, not merely the forward field. In fixed spaces after all Q normalizations, it must supply some finite K,C and radius c delta_n^K such that

    ||B_n^C(X)-B_n^C(X_real)|| <= C delta_n^-K ||X-X_real||,
    ||(B_n^C(X))^-1|| <= 2 M,
    e_(n+1)^C <= C delta_n^-K (e_n^C)^2,
    ||Delta_n^C|| <= C delta_n^-K e_n^C.                (7.1)

The state X contains geometry, varying Q, both reflected inputs and source-normal responses. The norm identifications must include the full shifted tail and both low rows. The fixed positive smaller spatial width must be chosen so all additional proof margins fit into a summable budget. No free evaluation inside a material is allowed in forming these quantities.

The original proof supplies the real counterparts and forward complex residual estimates; this lane has not completed (7.1) for the full reflected inverse in a uniform quantified scale. It would be circular to assume (7.1) merely because each finite real step has a holomorphic-looking formula. Hence the C2 upgrade remains NOT_ESTABLISHED here. This is missing evidence, not a false regularity statement.

## 8. Concrete counterexample to an insufficient regularity shortcut

Let a_j=2^(-2^j), b_j=2^(2^(j+1)) and

    f_N(x)=sum_(j=1)^N a_j cos(b_j x).

Each f_N is entire and real on the real axis. Since a_(j+1)=a_j^2, the real increments and tails decay superexponentially. The uniform limit f is even and continuous. With h_n=pi/(2b_n), every summand of f(0)-f(h_n) is nonnegative and the n-th summand is a_n. Therefore

    [f(0)-f(h_n)]/h_n^2 >= (4/pi^2)a_n b_n^2 -> infinity.

An even C2 function has a finite limit for this quotient, so f is not C2 at zero. This does not model the scattering iteration. It refutes only the logical inference from superexponential REAL convergence and finite-step holomorphy without quantitative complex radii.

## 9. Selection and scope

No analytic arc selection was applied. The public Bierstone–Milman paper was downloaded locally and its theorem 0.2 and proof location checked as an applicability boundary: it concerns finite-dimensional subanalytic sets. The actual selected control map has not been shown analytic here, so that theorem is not an imported proof premise. C2 alone would not provide its hypothesis either.

Established starting object: EXACT_ZERO_CONTROL_SET.md, a genuine old attained set. Current claimed regularity: the original continuous section. No actual fold, Hessian sign, new t interval or protected continuation follows from this audit. The lead's separate second-variation work is not duplicated.

Reproduction is algebra and the displayed Cauchy estimates, with the original proof labels above. No numerical continuation, new scattering solve, verifier or reviewer call occurred.
