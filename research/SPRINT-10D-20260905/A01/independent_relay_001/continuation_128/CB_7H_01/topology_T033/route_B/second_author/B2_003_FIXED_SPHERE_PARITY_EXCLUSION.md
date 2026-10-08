# B004: finite spherical-seam test of the complete original-p parity equation

AUTHOR_DERIVATION, scoped exclusion candidate. Not independently reviewed or service-verified. No claim of new general method or whole-CB/SC uniqueness.

## Hypotheses and dependencies

Keep exactly the finite materials D1_epsilon,D2_epsilon, cutoff functions, epsilon=1/10, original k>0 and coefficient-one p(x)=exp(ik x1) of B002/B004. Write D1,D2 for those materials, G_j for their whole own exteriors, U_j=p+s_j for their actual solutions, and E for the unbounded component of G1 intersect G2. Use s_j=e^(ikr)F_j/(4pi r)+O(r^-2). The exact reflection R0(x1,x2,z)=(x1,x2,-z) fixes p and gives U2(x)=U1(R0x) on G2 and F2(theta)=F1(R0theta).

The imported finite-boundary-order statement is: a real nonzero Helmholtz solution on a connected one-sided neighborhood of a smooth graph, smooth up to and zero on the graph, has a nonzero finite-order derivative at each graph point. No uniform order is required. Source: results/c018_topology/T030/candidate002/dependencies/C033_COMPLETE.md, complete carried Lemma 1 with its harmonic lift and signed boundary-frequency proof, FULL read. theorem_id=C033-carried-Lemma1; paper_id and arXiv_id not applicable, since this is a local project proof. That same FULL source supplies the precise smooth own-wall regularity, all-mode Rellich equality on E only, interior continuation and outgoing O(r^-1) facts used below.

The exact Kelvin chain rule and finite resonant projection method were previously proved in T027/candidate001/PROOF.md, FULL read. We do not apply T027's geometric theorem to spheres. The required change of coordinates and entire specialized projection are displayed below, so there is no appeal to a verdict or an unevaluated all-order criterion. C074/C075 are provenance/comparison dependencies only, as specified in B2_002.

# lemma lem:constant-principal-part-edge-compatibility

## statement

Let I be a nonempty open interval. Let w and Q be real smooth up to the edge of a small quadrant {X>0,Y>0,s in I}, with w=0 on both faces. Suppose

    w_XX+w_YY+w_ss+Q(X,Y,s)w=0.

If Q_XY(0,0,s) is nowhere zero on I, every full mixed derivative of w vanishes along the edge. Smoothness here means true-side jets are represented by a smooth local extension; no equation in another quadrant is assumed.

## proof

Let P_j(s,X,Y) be the homogeneous transverse Taylor coefficient of degree j. Each vanishes on the two coordinate axes. If any P_j is not identically zero on I, choose the least such degree n. All lower coefficients and all their s derivatives vanish identically. The lowest equation gives Delta_perp P_n=0, hence

    P_n=A(s)H_n,  H_n=r^n sin(n theta),  n>=2 even,

where A is smooth and not identically zero, X=r cos(theta), Y=r sin(theta). The harmonic classification follows from the polar Laplacian and the two face zeros. The next polynomial P_(n+1) is harmonic of odd degree with the same face zeros and is therefore zero.

Write Q=q0+q1+q2+..., with transverse homogeneous coefficients, and

    q2=(Q_XX(0,0,s)/2)X^2+Q_XY(0,0,s)XY
       +(Q_YY(0,0,s)/2)Y^2,
    T0=partial_s^2+q0(s).

Since Delta_perp(r^2 H_n)=4(n+1)H_n, the COMPLETE degree n+2 solution is

    P_(n+2)=-[T0 A]r^2 H_n/[4(n+1)]+B(s)H_(n+2).

The degree n+3 equation includes -q1 P_n and need not vanish. At degree n+4, however, the exact equation is

    Delta_perp P_(n+4)=-T0 P_(n+2)-q1 P_(n+1)-q2 P_n
                     =-T0 P_(n+2)-q2 P_n.                 (1)

P_(n+3) does not enter (1) because there are no first transverse derivatives. All tangential derivatives, including those of q0 and derivatives through order four of A, remain inside T0 P_(n+2).

Put P_(n+4)=r^(n+4)f(s,theta). Its zero face traces give f(s,0)=f(s,pi/2)=0. Integrating the angular equation against sin((n+4)theta) over [0,pi/2], twice by parts, gives zero on the left: its boundary term is [sin((n+4)theta)f_theta-(n+4)cos((n+4)theta)f] at the endpoints. The T0 term has normal angular frequencies n and n+2 only, so its projection is zero. The X^2 and Y^2 terms have frequencies n-2,n,n+2, likewise orthogonal; the zero sine mode when n=2 causes no exception. Thus

    0=-Q_XY(0,0,s) A(s) I_n,
    I_n=int_0^(pi/2) sin((n+4)theta)cos(theta)sin(theta)
                         sin(n theta) dtheta
       =1/4[-1/3+1/((n+1)(n+3))]
       =-n(n+4)/[12(n+1)(n+3)] != 0.                      (2)

For the integral, use sin(n theta)sin((n+4)theta)=[cos(4theta)-cos((2n+4)theta)]/2 and cos(theta)sin(theta)=sin(2theta)/2. The two elementary integrals are -1/3 and -1/[(n+1)(n+3)]. This calculation covers every even n, not a finite set of modes or orders.

Equation (2) forces A identically zero, a contradiction. Every P_j vanishes identically. Their s derivatives vanish as well, proving the full-jet assertion. This proof needs neither a closed edge, an angular Fourier restriction, constant vanishing order nor Taylor convergence.

# lemma lem:exact-spherical-chart

## statement

For the unchanged B004 exposed circle there is an actual common-fluid quadrant and a smooth local Kelvin transform of a hypothetical common field satisfying the previous lemma with

    Q(X,Y,s)=k^2[(X-1/8)^2+(Y-1/8)^2+s^2]^-2,
    Q_XY(0,0,s)=(3k^2/8)(s^2+1/32)^-4 > 0.              (3)

## proof

Let h=2 sqrt(2), a=(h,0,0), a*=(-h,0,0), c1=h e3, c2=-h e3. The actual walls near both a and a* are the spheres |x-c_j|=4, by B2_002. Set

    n1=(a-c1)/4=(e1-e3)/sqrt(2),
    n2=(a-c2)/4=(e1+e3)/sqrt(2),  t=e2.

This is an orthonormal frame. Use inversion centered at a, but ONLY on a small neighborhood of a*, away from a:

    zeta=(x-a)/|x-a|^2,
    x=a+zeta/|zeta|^2,
    zeta=(X-1/8)n1+(Y-1/8)n2+s t.                       (4)

For each sphere its exact defining function becomes

    |x-c_j|^2-16
      =|x-a|^2+8n_j dot (x-a)
      =(1+8 n_j dot zeta)/|zeta|^2.

Consequently sphere 1 maps to X=0 and sphere 2 to Y=0, with their own exterior inequalities X>0 and Y>0. The point a* maps to X=Y=s=0. There |zeta|^2=1/32, so neither the inversion nor the positive weight below is singular.

Shrink to a product 0<X<delta,0<Y<delta,|s|<s0. Its inverse lies near a*, with horizontal radius r>5/2; the genuine spherical walls there have not been modified. At fixed z and azimuth an increase of r increases both sphere defining functions and eventually reaches infinity, avoiding every modified part. Hence this entire common quadrant is in E. Its two half-faces are the actual respective own-wall faces. This explicitly verifies access rather than inferring it from own-exterior connectedness.

Under hypothetical full equality let u be the actual common field on E, and set locally

    v(zeta)=|zeta|^-1 u(a+zeta/|zeta|^2).

The three-dimensional Kelvin chain rule gives

    Delta_zeta v=|zeta|^-5 (Delta_x u)(a+zeta/|zeta|^2),
    (Delta_zeta+k^2|zeta|^-4)v=0.

For a direct check, the inversion Jacobian is |zeta|^-2(I-2 zeta zeta^T/|zeta|^2). Its coordinate Laplacians are -2 zeta_i/|zeta|^4, and their first derivative terms cancel the product-gradient term from the factor |zeta|^-1; Delta(|zeta|^-1)=0 here. The orthonormal affine coordinates (4) leave the principal Laplacian equal to partial_X^2+partial_Y^2+partial_s^2. They give exactly Q in (3). Differentiating the entire potential yields

    Q_XY=24 k^2 (X-1/8)(Y-1/8)
                [(X-1/8)^2+(Y-1/8)^2+s^2]^-4.

At X=Y=0 this is (3). The transformation is a local identity for the same physical field; it neither changes the original incident wave nor imposes radiation on v, adds a physical source, or creates a solution inside a material.

# theorem thm:B004-full-parity-defect

## statement

For exactly the two finite materials defined in B002/B004, with the original fixed k>0 and p(x)=exp(ik x1), their actual complete farfields obey

    F1(theta)-F1(R0 theta) is not identically zero on S^2.

Equivalently F1 is not equal to F2. This is a qualitative exclusion of this fixed pair; it asserts neither a quantitative gap nor whole-CB/SC uniqueness.

## proof

Suppose the displayed difference were identically zero. Reflection and actual forward uniqueness give F2(theta)=F1(R0theta), so full Rellich equality and connected continuation identify U1=U2 on E. Both true own-wall traces therefore vanish on the two genuine faces of the quadrant in lem:exact-spherical-chart. Smooth own-wall extensions supply their common smooth jets: all derivatives agree by limits from the open actual common-fluid quadrant. No equality on the hidden component is used.

Take w=Re v. It obeys the full three-dimensional equation and both zero traces in lem:constant-principal-part-edge-compatibility. Equation (3) makes every full jet of w zero on the edge.

On the other hand Re U1 is not identically zero on any own-fluid open set. Interior continuation on the connected G1 would otherwise make it zero everywhere, contradicting Re U1((2pi N/k)e1)=1+O(1/N) as N tends to infinity. Smooth boundary regularity and C033-carried-Lemma1 therefore give a finite nonzero jet of Re U1 at a*. The local inversion and its positive nonvanishing weight preserve finite nonzero order. The jet of w at X=Y=s=0 cannot be zero in every order. Contradiction.

Thus the complete original-p parity equation B8 fails for this fixed actual pair. Both fields throughout their own whole exteriors, both hidden Cauchy datasets and the exact actual cancellation on the shielded disk remain part of the hypothesis; none was replaced by arbitrary densities or erased.

## Reproducibility and limits

Reproduce by checking (4) in the two radius-4 sphere equations, differentiating the explicitly displayed Q, and performing the finite projection (1)–(2) for a general even integer n. Then check the actual exposed quadrant and apply precisely C033's complete finite-boundary-order lemma. No executable/numerical result is a premise.

The first unproved arrow toward the ORIGINAL full CB problem is a restriction on the actual two-source system that also applies when every exposed orthogonal spherical arc is absent. No reduction of arbitrary CB to this geometry is asserted. The author proof above remains unreviewed; it has not been submitted to any verification service, and later edits cannot inherit acceptance.
