# A003 — actual-source stress moments and the control-column substitution test

AUTHOR_RESEARCH. This is a second, distinct mechanism after A002's derivative estimate reproduced old products. It gives exact moments and a conditional, complete L2 lower bound for the SAME F. It is not an exclusion theorem, an improved strong upper bound, or a numerical evaluation of the moments.

## Statement and hypotheses

Work at the actual unchanged full-zero S_b, t=t_b>0, zeta=u+i v with v=1/10, actual fixed phase chi. Both walls are the complete real analytic A,B with A strictly inside B. The actual U solves (Delta+1)U=0 in the whole shell Omega=B\closure(A) and vanishes on both boundaries. Each normal nu_i points OUT of its material, so the shell outward normal is -nu_A on A and nu_B on B.

Use the ACTUAL displacement/t normal speeds H_i=(rho_i/t)omega.nu_i. They are not asserted to be a matched-family tangent. Define real Helmholtz fields in Omega by

    U_2=Im(e^(-i chi)U)/v,
    U_1=Re(e^(-i chi)U)-u U_2,
    U=e^(i chi)(U_1+zeta U_2).

Let a_alpha=partial_nuA U_alpha, b_alpha=partial_nuB U_alpha, alpha=1,2. In particular b_1=b_R, b_2=b_I in the inherited real-coordinate convention, and a=e^(i chi)(a_1+zeta a_2), b=e^(i chi)(b_1+zeta b_2). All these are actual full fields, not seed modes.

Define the REAL symmetric stress and Gram matrices

    S_alpha,beta=int_A H_A a_alpha a_beta dS_A
                         -int_B H_B b_alpha b_beta dS_B,
    G_alpha,beta=int_B b_alpha b_beta dS_B.                (A6)

No rank assumption on G is required. Let G^dagger be its real symmetric Moore-Penrose inverse, defined by its finite nonnegative spectral decomposition; this is only the Gram matrix of two test functions, not a truncation of any scattering operator. Set e=(1,zeta)^T and f=e^(-i chi)F. Then the actual complete moments are

    m_alpha:=int_B f b_alpha dS_B=(S e)_alpha/t.          (A7)

Moreover for every real control vector k, and indeed every genuine entire incident f_inc,

    int_B e^(-i chi)Gamma k b_alpha dS_B=0,
    int_B M f_inc b_alpha dS_B=0.                        (A8)

Consequently

    inf_(k in R^2) ||F-Gamma k||_L2(B,dS)^2
             >= (1/t^2) e^* S G^dagger S e.              (A9)

The expression is nonnegative. If it is positively bounded at this ACTUAL state, it rules out treating F as, or too close to, a pure current-Q load in this norm. No positivity or evaluated lower bound for its value at S_b is claimed here.

## Proof: actual shell, same source, and exact Hessian terms

For each real U_alpha and any actual Helmholtz w on the shell, Green's second identity, using U_alpha=0 on both complete walls, gives

    int_B (w|B)b_alpha dS_B=int_A(w|A)a_alpha dS_A.       (A10)

No outgoing assumption on U_alpha is needed or made. For w=U_A[f_inc], its inner trace is zero and its outer trace is M f_inc, giving (A8), in particular both full Q_j columns including all high returns. For w=P_A[phi], (A10) gives the exact actual transpose identity

    int_B(E phi)b_alpha dS_B=int_A phi a_alpha dS_A.     (A11)

Take the full test derivative W=U_A[V]-P_A[a H_A] from A001. At the anchor W|A=-a H_A and W|B=-b H_B-t F. Applying (A10), then removing the fixed phase, gives (A7). This derivation retains the entire V=p-q0+d_b.Q and uses no universal seed direction.

The requested joint source/Hessian substitution can also be checked directly. Insert

    f=e^(-i chi){E[Z_A.grad Dcal+j_A]
                                  -[Z_B.grad Dcal+j_B]}

in its left side, with the EXPLICIT j_i from A002. Equation (A11) moves the inner term with its actual dS. Use the exact endpoint equality

    e^(-i chi)U0|i/t=(a_i,1+zeta a_i,2)H_i
                                      -t e^(-i chi)Rhat_i.

The remaining U0 traces cancel by (A10) with w=U0: its only singularity is strictly inside A, so U0 is a genuine Helmholtz field throughout the actual shell. This produces exactly (A7), with all explicit j_i terms included. Deleting j_i, replacing Dcal by W, or using seed dS destroys this calculation.

To prove (A9), regard span_C{b_1,b_2} as a subspace of the COMPLETE physical L2(B,dS). The moments of e^(-i chi)(F-Gamma k) are always m by (A8). Their unique orthogonal projection onto this subspace is sum_alpha b_alpha (G^dagger m)_alpha and has squared norm m^*G^dagger m. This remains valid for singular G because m belongs to its range: any linear dependence between b_alpha annihilates their actual moment vector. Pythagoras gives (A9). Neither an infinite inverse nor a pointwise normal reciprocal is used.

## Exact signed component and compatibility check

The full complex-normal pairing reduces to the real quantity

    int_B F conjugate(b) dS
       =[S_11+2u S_12+|zeta|^2 S_22]/t
       =[int_A H_A |a|^2 dS-int_B H_B |b|^2 dS]/t.      (A12)

Thus its imaginary part vanishes, agreeing with the actual linear physical flux constraint. This does NOT impose a sign on its real part. The independent bilinear pairing int_B e^(-2i chi)F b=e^T S e/t carries the other phase combinations. A scalar flux zero alone discards them.

For completeness a Rellich check fixes the dilation sign. Applying Green to U and x.grad U, using (Delta+1)(x.grad U)=-2U and the two zero walls, yields

    int_B(x.nu_B)|b|^2 dS-int_A(x.nu_A)|a|^2 dS
                                      =2 int_Omega |U|^2 dx.

Since t H_i=(x-R_i^0 omega).nu_i,

    t^2 int_B F conjugate(b) dS
       =-2 int_Omega |U|^2 dx
          -R_A^0 int_A(omega.nu_A)|a|^2 dS
          +R_B^0 int_B(omega.nu_B)|b|^2 dS.             (A13)

The last two ACTUAL surface terms have opposite signs and cannot be deleted. No positivity of the Helmholtz DtN or simple shell spectrum is assumed. This is a normalization/sign check and a possible actual measurement formula, not a useful signed inequality as yet.

## Precise failed substitution and practical limitation

Because v>0 and S is real, S e=0 is equivalent to S=0. Therefore

    F in span_R{Gamma_1,Gamma_2}  implies S=0.           (A14)

The same necessary condition holds if F=M f_inc for any entire f_inc. It is NOT sufficient: the complete orthogonal remainder may retain every angular degree. A true matched tangent also gives a zero stress matrix by the homogeneous outer derivative, but H=rho/t is the test displacement, not that tangent. Substituting matched-tangent stationarity S=0 for this actual H is unsupported.

The current records provide neither a positive evaluation of (A9) nor an upper bound on the remaining high vector. Accordingly (A14) is an actual-state diagnostic for the failed pure-Q substitution, NOT proof that the particular S_b has nonzero S, that favorable plane/Q/Hessian cancellation fails, or that continuation is impossible. The old finite F bound implies only the old-local rate S=O(t) in fixed paid norms through (A7); it does not imply S=0 or a new strong-response gain.

## Whole-target bookkeeping and dependencies

All pairings use actual dS and actual normals; radial source/shape velocity is the unchanged one. Both controls are retained exactly by (A8). A two-function projection is used ONLY for a lower bound, with its full orthogonal complement unbounded here. It cannot replace the normalized all-tail high equations, two low rows, b_R-weighted constant, real inverse, two meridian means, modulus, poles, true center or strong reconstruction. Centering and phase, if performed, must translate both surfaces and the entire incidence once; these formulas are uncentered identities, not a deletion of the center cost. The old delta^-15/delta^-40 and cumulative 8delta0 costs remain.

The proof uses only the frozen actual object, A001/A002, shell Green identities proved above, and elementary orthogonal projection. Nearest read predecessors: C112 section5 physical flux; C117 A010 actual-area bilinear pairings and their remaining high defect; C118 B003/B005's exact-Q calibration and its insufficient actual-source substitution. No public theorem, paper identifier, unpublished proof upload, service result or nonauthor verdict is imported. Corpus/world firstness UNKNOWN.

Reproduction: reconstruct the two real components of the same U; check the two shell normal signs in (A10); substitute the complete W boundary data; form actual S,G; apply the two-dimensional Gram projection only after preserving the full F. No numerical scattering, scans, or invented arrays were used.
