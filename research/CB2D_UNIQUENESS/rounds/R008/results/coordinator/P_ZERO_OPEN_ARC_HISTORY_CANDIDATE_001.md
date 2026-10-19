# R008: a tentative reflected-history matrix for an actual open P=0 arc

Status: AUTHOR CANDIDATE / NOT INDEPENDENTLY CHECKED. This is a new finite-constraint attack for the original B role, not a claim of M or a replacement for the main's global source work. It concerns a genuine open source interval, never a merely positive-measure or accumulating zero set.

Use the complete fixed-endpoint histories and notation already reconstructed in R007 and R008 B001. Let X=(z,phi(z)), v=phi'(z), Y=(bar b,bar phi(b)) on the actual source trace, and let F=(F_1,F_2), C(eta)=overline(F(bar eta)) be the two full reflected histories. With Pi exchanging components,

    dot F(xi) = -J((xi_1-z)(xi_2-Y_1)) L,
    dot C(eta) = J((eta_1-Y_1)(eta_2-z)) Pi L,
    L = DF(X) (1,v),
    L_1=q/(2i tau), L_2=bar q/(2i tau).

The dot means tau^{-1}d/dt on the actual trace. Derivatives of F and C below are field derivatives at FIXED source endpoint. All original regular terms, full J evolution, and the actual finite layer are inside F and C. Their omission would invalidate the calculation.

## Tentative open-arc premise

Suppose P=F_{1,1}(X) is identically zero on an ACTUAL open interval of the original mixed collar. Assume the actual q, A=F_{1,2}(X), v and rho=phi(b)-bar b are nonzero. The last inequality is automatic for a genuine mixed source point because the second coordinate lies strictly in the other fluid domain. Fix a compact subinterval and one actual layer before choosing field bidisks.

The original two zero phases give F_1(X)=F_2(X)=0. Differentiating P=0 along this interval retains the J endpoint forcing:

    0 = kappa rho L_1 + F_{1,11}(X) + v F_{1,12}(X),
    F_{1,12}(X)=-kappa F_1(X)=0,
    F_{1,11}(X)=-kappa rho L_1 != 0.

This uses the derivative of J at zero, J'(0)=-kappa. It must be checked against the exact orientation and source convention in the old bodies. Since C is the coefficient reflection of the full F history, along the actual trace

    C_{1,1}(Y)=bar P=0,
    C_{1,2}(Y)=bar A != 0,
    C_{1,11}(Y)=overline(F_{1,11}(X)) != 0,
    C_{1,12}(Y)=-kappa C_1(Y)=0.

Consequently the matrix using the value and first field derivative of the first reflected phase is invertible:

    M = [[ C_{1,1}(Y),  C_{1,2}(Y) ],
         [ C_{1,11}(Y), C_{1,12}(Y) ]],
    det M = -bar A * overline(F_{1,11}(X)) != 0.

## Proposed full-history ODE

Keep the two full J-valued evolution equations above and set

    M Y' = ( -L_2, kappa (Y_2-z) L_2 )^T.

At fixed eta,

    (dot C_1)(Y) = L_2,
    partial_eta1(dot C_1)(Y) = -kappa (Y_2-z) L_2.

Thus the displayed ODE preserves both C_1(Y)=0 and C_{1,1}(Y)=0. It does not delete C_{1,12} off the constraint set: the full matrix is used in a neighbourhood of the initial state. The initial nonzero determinant supplies the same kind of analytic, locally Lipschitz state vector field used for B002, now with bounded SECOND derivative evaluations on a strictly interior smaller bidisk.

The actual smooth reflected history trace satisfies this system throughout the assumed open P=0 interval. If the boundary Picard and real-trace uniqueness arguments can be carried over with all domains checked, they should identify the constructed Y_1(b(t)) with bar b(t). Its nonzero derivative bar tau/tau would then provide the same actual Schwarz continuation of the wall, without assuming the wall analytic in advance.

This proposal does not automatically assert conservation of C_2(Y) by the displayed two constraints. One must either verify its conservation from the actual full system or recover it by boundary identity after the actual trace has been matched. F(X)=0 is preserved by dot F=-JL and L=DF(X)(1,v). A candidate proof must not silently replace the missing reflected phase by only the first one.

After a legitimate wall continuation, obtain the original graph, both actual fields and actual q,bar q by the complete reference/Goursat transport or an explicitly justified analytic continuation argument. No unrelated interior zero branch can be substituted. Even if this step succeeds, it applies only to the stated OPEN P=0 arc and needs its own review.

## What must still be checked

1. Every sign, the reflected phase swap, and fixed-endpoint versus ambient derivatives.
2. Invertibility on a fixed state ball with bounded second derivative evaluation; no unbounded H-infinity derivative operator or shrinking-radius iteration.
3. The actual trace solves the same ODE on a whole interval, and one-sided boundary initial-value uniqueness and Schwarz side matching really apply.
4. Recovery of the second reflected phase, the actual graph and original densities, keeping all source terms and integers.
5. Whether any extension beyond an OPEN P=0 interval can be proved from the actual source. Flatness on a measurable zero set alone does not provide the whole-interval ODE premise.

The local exact fold/cubic histories in R008 B001 remain nonphysical diagnostics; this proposal does not turn them into original-source examples. The calculation supplies neither zero original-mu mass nor a general singular-removal theorem. M, general N2, X2 and CB2D remain unproved.
