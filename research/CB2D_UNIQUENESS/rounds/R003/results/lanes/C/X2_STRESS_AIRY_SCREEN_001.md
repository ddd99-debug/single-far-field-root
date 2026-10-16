# R003/C: one competing X2 route — actual stress and its Airy periods

RH_MODE=RETHLAS_ONLY. This is the only X2 competitor screened in lane C. Its input is the globally conserved quadratic stress of the original actual field, rather than a characteristic-domain continuation, finite jet, Hardy source class, or a positivity assertion for U/p. Its global period obstruction is proved below. It produces no complete X2 exclusion.

## Hypotheses and dependencies

Use the original k,d,p, material, q, Sommerfeld condition for s only, and full complex F. Let U=u+iv, and let J(x1,x2)=(-x2,x1). Define on the actual exterior

    T=Re(grad U tensor grad conjugate(U))
           -( |grad U|^2-k^2|U|^2 )I/2.              (X.1)

The source normalization and exact force identity below are rederived from the R001 full-source formula; the complete R001 source file and geometry/contact/cell/errata chains were read. Elementary differential identities supply all new arguments. No retrieved paper theorem is used.

## 1. Local Airy potential and its actual monodromy

Differentiating X.1 and using Delta U=-k^2U gives div T=0. It is symmetric and

    tr T=k^2|U|^2.                                   (X.2)

Write B=J^T T J, so B11=T22, B12=-T12, B22=T11. The divergence equations say each row of B is a closed differential one-form. Locally integrate these rows to a vector g; symmetry of B says g is a gradient. Thus locally there is a real Airy potential A with

    Hess A=B,   Delta A=k^2|U|^2.                    (X.3)

The potential exists globally on the universal cover, up to an initial affine function. Single-valuedness on the physical exterior has not been established by this construction.

Let C be a positively oriented simple loop enclosing the material, tau its tangent, nu=-J tau its outward normal, and

    F_T=integral_C T nu ds,
    M_T=integral_C x cross (T nu) ds.

These are independent of the enclosing loop by div T=0 and symmetry. Along the loop,

    d(grad A)/ds=B tau=J T nu,
    d(A-x dot grad A)/ds=-x dot J T nu=x cross T nu.

Therefore one positive deck turn changes the Airy germ by

    Delta_deck grad A=J F_T,
    Delta_deck A=(J F_T) dot x+M_T.                  (X.4)

For the Jordan exterior, this is its sole topological generator. Consequently a single-valued Airy A exists precisely when both force and torque periods vanish. No elasticity constitutive law or biharmonic equation is assumed; the statement is the elementary period calculation for the Helmholtz stress.

On the original wall, grad U=q nu and U=0, hence

    T nu=|q|^2 nu/2,
    F_T=(1/2)integral_Gamma |q|^2 nu ds.              (X.5)

## 2. The original unit plane wave forces a nonzero period

For an outgoing v with wall value f and far field F_v, the complete original-source Green identity, in the problem's two-dimensional normalization, is

    integral_Gamma f conjugate(q)ds
       =F_v(d)-i/(4pi) integral_S1 F_v conjugate(F).   (X.6)

Its sign is obtained by applying Green's identity to v and conjugate(U): the original-wall term on the fluid-side domain is +f conjugate(q), the incident contribution at the large circle is -F_v(d), and the outgoing/outgoing contribution is i integral F_v conjugate(F)/(4pi). For v=s, f=-p, the far-field source formula gives integral p conjugate(q)=-conjugate(F(d)); X.6 then yields

    Im F(d)=||F||_2^2/(8pi).                         (X.7)

Take v=e dot grad s for any real constant vector e. Its trace and far field are

    f=(e dot nu)q-ik(e dot d)p,
    F_v(theta)=ik(e dot theta)F(theta).

Substituting these exact expressions into X.6 and using X.7 gives

    integral_Gamma nu |q|^2 ds
       =-k/(4pi) integral_S1 (d-theta)|F(theta)|^2 dtheta,
    F_T=-k/(8pi) integral_S1 (d-theta)|F(theta)|^2 dtheta. (X.8)

The far field is not zero: otherwise outgoing uniqueness gives s=0, contradicting p=0 on the nonempty original wall. Its smooth nonzero density cannot be supported at theta=d alone. Therefore

    d dot F_T=-k/(8pi) integral_S1 (1-d dot theta)|F|^2 <0. (X.9)

Combining X.4 and X.9 proves the actual-source obstruction

    (Jd) dot Delta_deck grad A=d dot F_T<0.            (X.10)

Thus every original nonempty material has nontrivial affine Airy monodromy. A globally single-valued Airy potential cannot be used for the original scattering field. This is a negative conclusion about the proposed stress route, not about uniqueness. The force identity itself is R001 reuse; the explicit obstruction to this proposed global potential is the present route screen.

## 3. Same data and complete cells do not remove the cost

Two equal-data materials have equal exterior fields in E, hence equal stresses there, and X.8 gives equal nonzero force periods. Subtracting their periods gives zero, which is compatible with equal data. A difference potential on a common-fluid component does not identify the two hidden fields or make a stress tensor available across either material.

For a complete active cell V from the full R001 chain, use only its own actual U_j, which has zero trace on the whole cell boundary. Its stress is divergence free inside V. Because V is simply connected in X2, an Airy potential exists there. Direct integration gives

    integral_boundary V |partial_n U_j|^2 n ds=0.     (X.11)

Corners contribute no extra point term: the field and its first derivatives remain bounded on the closure, and small circular excisions have vanishing flux. Every hidden common-fluid region stays inside the appropriate complete cells with its own U_j.

X.11 is the cell force balance already implicit in the complete eigenfunction system. It supplies no contradiction to X.9: the original-wall and exposed-envelope pieces enter with their actual differing cell orientations. Their sum cancels in the complete cell.

Moreover, on any regular zero-wall point with q nonzero, B has eigenvalues |q|^2/2 in the tangent direction and -|q|^2/2 in the normal direction. In particular

    det Hess A=-|q|^4/4<0.                            (X.12)

The Airy potential is subharmonic but not convex there. Treating X.3 as a convexity estimate would already fail on the original wall of an actual scatterer.

## 4. Exact full-cell diagnostic for the remaining subharmonicity argument

To test the claim that two independent phases, a complete Dirichlet cell, a single-valued A, and Delta A>=0 force the field to vanish, take

    Q=(0,pi)^2, k^2=5,
    U=sin x sin(2y)+i sin(2x) sin y.                  (X.13)

Both phases are real-linearly independent, solve the same Helmholtz equation throughout the plane, and vanish on every side of Q. For one real term h=sin(mx)sin(ny), k^2=m^2+n^2, set

    A_mn=n^2 x^2/8+m^2 y^2/8
         +k^2 cos(2mx)/(16m^2)+k^2 cos(2ny)/(16n^2)
         -cos(2mx)cos(2ny)/16.                        (X.14)

Differentiation gives A_yy=T_xx, A_xx=T_yy and A_xy=-T_xy for h. Hence A=A_12+A_21 is an exact single-valued stress potential for X.13, with

    Delta A=5[sin^2 x sin^2(2y)+sin^2(2x) sin^2 y]>=0,

and all full-cell force/torque periods vanish. It is nonzero. Thus the proposed residual maximum-principle/convexity shortcut is false even for a complete convex cell with two independent phases. Scaling x,y by k/sqrt(5) gives the same diagnostic for any prescribed positive k.

This is not an actual same-data pair: it has no original coefficient-one plane-wave-plus-outgoing decomposition. It refutes only the weakened intermediate stress claim after that decisive source data has been discarded. No physical counterexample search is performed.

## First unsupported implication and route decision

The one remaining stress-route implication would be: the equal nonzero affine monodromy and the complete, separately retained actual cell stresses force an incompatible global inequality or period relation. The derivation supplies no such relation. The naive zero-period potential is false by X.10, and replacing it by cell subharmonicity fails by X.13-X.14. Correctly retaining the periods returns the known force balances; their re-expression is not new uniqueness progress.

This competing route is therefore frozen after this exact screen. No second X2 mechanism is opened in lane C.

## Reproduction and source boundary

Differentiate X.1 to verify conservation, integrate the two closed-row forms to derive X.4, and check the Green identity constants against the stated far-field normalization. For X.14 take its three second derivatives; no numerical approximation or spectral truncation is involved. Native theorem search and the narrow web fallback are saved in logs. Returned external papers are not used as proof dependencies. The entire calculation is public above.

Terminal verdict: CHECKPOINT
