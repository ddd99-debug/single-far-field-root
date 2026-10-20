# R015 coordinator diagnostic: the exact-kernel defect jumps with geometry

Status: author-only mathematical countertest, not an original counterpair, a general uniqueness result, or a new acceptance of P002. It is not a request for another circle-radius search or certification. The original fixed plane and all full kernels remain. This diagnoses use of P002's correct-looking fixed-geometry criterion as a nonlinear objective; it does not refute the criterion itself.

## 1. Exact object

Use only the original normalization y=k O^T x, O e1=d, so k=1 and p(y)=exp(i y1) with coefficient one. Restore physical lengths by 1/k at the end. The physical probe-volume squared defect is k^(-2) times the normalized delta, so the discontinuity and its strict inequalities survive with that factor; no far-field norm is substituted for this volume norm.

Let a=j_(1,1), b0=j_(1,2), the first two positive zeros of J1. Fix a probe disk B_rho centered at the origin with 0<rho<min(a,1). For b near b0 set

    A_b={a<r<b}, K_b=ker_C(-Delta_(A_b)-1) in H0^1(A_b),
    T_b w=partial_r w on r=b,
    H_b w=S_(r=b)(T_b w)|B_rho,
    delta(b)=dist_L2(B_rho)(p,H_b K_b)^2.

This is exactly the strictly nested P002 interior-layer defect, with the COMPLETE eigenspace for each b. The shape pair is the two actual disks of radii a,b. Neither these disks nor any reference eigenmode is asserted to have equal data. The kernel representation is mathematical, not a free physical density.

Claim: delta is discontinuous at b0. More precisely,

    0<delta(b0)<pi rho^2,
    delta(b)=pi rho^2 for every b in a sufficiently small punctured
    one-sided interval b0<b<b0+epsilon0.

No numerical root approximation or unproved absence of other resonances is used.

## 2. All resonant branches leave eigenvalue 1 under this perturbation

For angular order m>=0 the real radial equation is

    (r u')'+(lambda r-m^2/r)u=0,
    u(a,lambda)=0, u'(a,lambda)=1.

The two initial conditions define a nonzero solution smoothly in (r,lambda). A radial eigenvalue at b satisfies u(b,lambda)=0; u'(b,lambda) cannot also vanish by ODE uniqueness. Write v=partial_lambda u. Differentiation gives

    (r v')'+(lambda r-m^2/r)v=-r u, v(a)=v'(a)=0.

Integrating the exact Wronskian identity

    [r(u v'-u'v)]'=-r u^2

at an eigenvalue yields

    b u'(b) v(b)=integral_a^b r u(r)^2 dr>0.

Thus v(b) is nonzero. The ordinary implicit-function theorem provides the radial eigenvalue branch lambda(b), and

    lambda'(b)=-u'(b)/v(b)
              =-b |u'(b)|^2 / integral_a^b r u^2 dr<0.       (1)

Every branch through lambda=1 moves strictly below 1 for b>b0 near b0. This includes ALL accidental resonances, not just the displayed J1 pair.

Only finitely many branches can meet a fixed neighborhood of 1 for b near b0. Indeed the angular energy lower bound is lambda>=m^2/b^2, so only finitely many m are relevant. For each such m, regular Sturm--Liouville eigenvalues on the fixed positive radial interval are discrete, simple and tend to infinity. Equivalently, shooting zeros are isolated with the nonzero lambda derivative above; a bounded spectral interval contains only finitely many radial eigenvalues. The latter finiteness also follows from the compact H0^1 to L2 embedding on the annulus. Continuous dependence and a finite gap around the remaining eigenvalues exclude any other branch from reaching 1 after a sufficiently small change of b.

Hence some epsilon0>0 has

    K_b={0} for b0<b<b0+epsilon0.

The definition then gives delta(b)=||p||^2=pi rho^2 exactly. No mode has been deleted: the whole kernel is actually zero at those geometries.

## 3. The defect at b0 is strictly smaller

At b0 the FULL kernel contains the two real functions

    psi_c=J1(r)cos(theta), psi_s=J1(r)sin(theta).

They vanish on both circular walls and extend regularly to the entire outer disk, where they are Dirichlet eigenfunctions. With Phi=(i/4)H0^(1) and (Delta+1)Phi=-delta, the exact distributional Green identity gives

    S_(r=b0)(partial_r psi)=psi inside B_b0,
    S_(r=b0)(partial_r psi)=0 outside closure(B_b0).       (2)

Thus these modes are nonradiating outside but their interior layer values are NONZERO. They must be retained.

Put I=integral_0^rho J1(r)^2 r dr>0. Angular orthogonality and the full plane expansion give

    ||psi_c||^2=||psi_s||^2=pi I,
    <psi_c,p>=2 i pi I, <psi_s,p>=0,

where <f,g>=integral conj(f)g. The exact projection of p on the complex span of these two interior layer functions has norm squared 4 pi I. Enlarging to the FULL H_b0 K_b0 can only decrease the defect. Consequently

    delta(b0)<=pi rho^2-4 pi I<pi rho^2.                  (3)

Possible extra resonances improve this upper bound; they do not invalidate its strictness.

Also delta(b0)>0. Separation in angle shows that the full finite-dimensional annular kernel uses finitely many angular orders. The outer conormal and the circular single-layer map preserve each angular order, so H_b0 K_b0 uses only those finitely many orders. The coefficient-one plane has nonzero regular coefficients i^|n| J_|n|(r) for infinitely many n on B_rho. For rho<1, their nonvanishing follows directly from the alternating J series with first correction less than 1/4 of its leading term. An order missing from the finite kernel therefore supplies a strictly positive orthogonal volume-norm component. This proves the lower inequality without assuming that the J1 doublet is the entire kernel.

Combining (1)--(3) proves the claimed jump.

## 4. Nonlinear meaning and limits

This is an actual fixed-plane, complete-kernel diagnostic on a legal nested disk pair, not a new physical illumination or a fake equal-data example. The physical far fields of the two actual disks depend continuously on b. One may see this from their complete Fourier--Hankel solutions (the real-positive Hankel denominators never vanish), with uniform convergent tails locally in b; or from the full outgoing variational forward problem. Their difference is not identified with delta(b).

Therefore:

- A fixed-geometry statement delta=0 iff original equal data does not make delta a continuous or differentiable residual in a shape chart.
- Exact source witnesses remain valid for the geometry at which their complete kernel was computed. They do not certify a neighborhood or a physical contraction.
- Optimizing delta alone would return the same pi rho^2 on this open set of nonresonant geometries, despite changing full physical responses. Requiring a nonzero exact kernel at every off-root iterate can therefore reintroduce an unnecessary exact-compatibility gate.
- A local augmented system retaining BOTH a fixed-space spectral equation and the full source equation can avoid the moving-kernel definition. Its off-root shell reconstruction then has a body residual. That residual and its full physical output error must be paid; deleting it is not a remedy.

These statements do not prove that any legitimate augmented method succeeds, that the disk reference is a near-root, or that all source-based routes fail. They give no new generic N2/X2 exclusion. The proposed use is only to guard the next nonlinear research decision and prevent a fixed-geometry equivalence from being promoted to a smooth global minimization mechanism.

Dependency: full P002 definitions and the fundamental solution convention; regular radial ODE/Green identities are rederived here. No R014 2/6 linear certificate, no R009/R012 compensation chain, no extra physical incidence, and no assumption that the raw incoming angular atom is L2 are used. This note has not undergone independent review.
