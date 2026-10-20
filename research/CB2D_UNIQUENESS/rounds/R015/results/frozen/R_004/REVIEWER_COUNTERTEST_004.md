# R_004 reviewer-authored countertest: shrinking the probe changes the defect

Verdict: CHECKPOINT. This is a reviewer-authored addition written after FIRST_REPORT_004. It is not independently accepted, does not repair P_002, and is not an original exclusion, counterpair or near-root certificate. It tests the interpretation of the proposed source metric, not a new numerical seed.

## Statement and exact hypotheses

Fix one legal comparison geometry to which P_002's physical criterion applies, with a nonzero complete kernel K and injective interior operator H. Keep the original k,d,p, both materials and all complete kernel/source modes fixed. Pick a nonzero real kernel member psi and put h=H psi.

There is a point o in the open common material core with h(o) nonzero: otherwise h would vanish on that open set, hence throughout the connected hull, contradicting injectivity. Choose a fixed closed disk B_rho0(o) strictly inside the common core, and set

    z0=p(o)/h(o),     R(x)=p(x)-z0 h(x),
    L=sup_(B_rho0(o)) |grad R(x)| < infinity.

For every 0<rho<=rho0, define delta_rho by P's same complete-kernel least-square problem on B_rho(o). Then

\[
0\le\delta_\rho\le {\pi\over2}L^2\rho^4,
\qquad
{\delta_\rho\over\|p\|_{L^2(B_\rho)}^2}
\le {L^2\rho^2\over2}\longrightarrow0.
\tag{A4.1}
\]

Thus even the relative interior defect can be made arbitrarily small by changing only the mathematical probe radius. If this fixed geometry is not an exact physical pair, the criterion implies delta_rho>0 for every positive rho, despite this relative smallness. That conditional statement does not assume or construct a new original nonroot geometry.

## Proof and paid constant

The complete candidate coefficient z0 psi belongs to K_C. Since R(o)=0, the straight segment inside B_rho0 gives |R(x)|<=L|x-o|. Therefore

    delta_rho <= integral_Brho |R|^2
              <= L^2 integral_Brho |x-o|^2
               = (pi/2)L^2 rho^4.

The original coefficient-one plane has norm squared pi rho^2, proving the second inequality. There is no Fourier truncation or missing actual source term in this calculation. A direct finite bound for the derivative constant is

\[
L\le k+{|z_0|k\over4}\|T\psi\|_{L^1(\Sigma)}
\sup_{x\in B_{\rho_0},y\in\Sigma}|H_1^{(1)}(k|x-y|)|.
\tag{A4.2}
\]

It follows by differentiating the complete layer kernel, using H_0'=-H_1 and the positive disk-to-wall separation. Only a mathematical kernel coefficient is chosen; it is not identified with an actual original normal source.

There is a related conditioning check. For a fixed complete basis with m>=2,

\[
{G_{ij}(\rho)\over\pi\rho^2}
\longrightarrow\overline{h_i(o)}h_j(o).
\tag{A4.3}
\]

This is the mean-value limit for continuous functions, and the limiting matrix has rank one when at least one h_j(o) is nonzero. Consequently positive definiteness of every G(rho) supplies no uniform inverse bound for these normalized matrices as rho tends to zero. Equivalently choose a nonzero coefficient vector c with sum c_j h_j(o)=0 and apply the same gradient estimate to Hc.

## Scope and effect on allocation

This does not refute strict positivity of delta on any fixed disk or P's equivalence at delta=0. It also does not refute the legitimate shrinking of a mathematical disk to prove the Bessel tail estimate. It shows that such shrinking cannot count as physical nonlinear improvement, even after dividing by the volume norm of the incident plane, and that G>0 cannot be promoted to a uniform inverse bound independent of probe radius.

A future source estimate must specify and control its probe geometry and normalization. Merely improving the tail by shrinking the disk, then reporting smaller delta or a positive Gram, is not new evidence toward the original problem. This strengthens the reason to require new physical input before allocating a general positive-defect stage. The main's concurrent different source attack and P's general research remain outside this countertest.

First unproved terminal arrow is unchanged: prove an original-source incompatibility or construct an exact physically realized zero. Reproduction is the displayed complete-layer derivative and disk integral, not a numerical replay. This addition needs another nonauthor check before any independent acceptance is claimed.
