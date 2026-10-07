# P001 — actual momentum flux and its exact finite-feedback consequence

Role: author research, C122-BRIDGE-01, same frozen torus and original k,d,p as RESUMABLE_FRONTIER.md. This is the selected bounded attempt, not an independently accepted result.

## Statement, hypotheses, and source boundary

Let D be either of the two smooth complete torus materials q0 or q*. Let G be its connected complete exterior, with material-outward unit normal nu. Let U=p+s be its ACTUAL field, p=exp(ik d.x), coefficient one, k>0, all of partial D zero, and only s outgoing. Write zeta=partial_nu U and s=e^(ikr) f(theta)/r+O(r^-2).

Then the exact vector identity is

    integral_partialD nu |zeta|^2 dS
       = -2 k^2 integral_S2 (d-theta)|f(theta)|^2 dtheta.       (P1)

In particular, in the fixed coordinate frame d=e3,

    Q_D := -integral_partialD nu_z |zeta|^2 dS
          = 2 k^2 integral_S2 (1-mu)|f|^2 dtheta > 0.         (P2)

This is a source-specific conservation identity, not an assertion for arbitrary boundary densities. The complete actual outgoing solution is retained. It is standard momentum conservation derived below, with no imported paper result or new illumination.

## Complete derivation, including the incident-scattered term

For any fixed REAL constant vector a define the auxiliary mathematical field

    T_a=(ik d.a-a.grad)U=(ik d.a-a.grad)s.

It is outgoing and solves the same Helmholtz equation on the same own fluid. Its full far field is

    t_a(theta)=ik a.(d-theta) f(theta).                       (P3)

This follows by differentiating the complete outgoing asymptotic; it retains every angular order. On the whole true wall, tangential derivatives of U vanish, and hence

    T_a|partialD=-(a.nu) zeta.

The conjugate of U will only be a Green-identity test function. It is not asserted to be outgoing, and no incoming physical solution or new source is introduced.

Apply Green's identity to T_a and conj(U) on G intersect B_R, with R enclosing the material. Its fluid inner normal is -nu. Define

    W_R(v,h)=integral_partialB_R [v partial_r h-h partial_r v].

The exact inner boundary contribution is

    T_a partial_(-nu) conj(U)-conj(U)partial_(-nu)T_a
       =(a.nu)|zeta|^2.

Consequently,

    integral_partialD (a.nu)|zeta|^2 + W_R(T_a,conj(U))=0.    (P4)

The incident cross term is zero EXACTLY; it is not dropped by an oscillatory heuristic. For any outgoing v outside the ball and entire test exp(-ik theta.x), exterior Green representation with Phi_k=exp(ik|x-y|)/(4pi|x-y|) gives

    v_infinity(theta)
      =(1/(4pi)) W_R(v,exp(-ik theta.x)).

The sign follows from the representation
v(x)=integral_partialB_R [v(y) partial_nu_y Phi_k(x,y)
-Phi_k(x,y) partial_nu_y v(y)] and its large-|x| expansion.
This representation is obtained by Green's identity on the exterior annulus; the far enclosing boundary cancels for the two outgoing kernels. No obstacle-interior evaluation is involved.

Taking theta=d and v=T_a, (P3) gives

    W_R(T_a,conj(p))=4pi t_a(d)=0.

For the remaining term use the full outgoing expansions of T_a and s:

    lim_(R->infinity) W_R(T_a,conj(s))
       = -2ik integral_S2 t_a(theta) conj(f(theta)) dtheta
       = 2k^2 integral_S2 a.(d-theta)|f(theta)|^2 dtheta.

The O(R^-1) integrated remainder vanishes. These expansions and their radial derivatives follow directly from the outgoing layer representation read in A1/006 on a fixed enclosing sphere; all observation directions are retained.

Substitution in (P4), for every real a, proves (P1). Thus the force sign includes the incident-scattered interference even though it vanished in this particular translation test.

For strictness in (P2), f cannot vanish identically. Indeed its complete spherical outgoing expansion would then have every Hankel coefficient zero, making s zero outside the enclosing ball; analyticity of Helmholtz solutions on the connected G propagates this zero throughout G. The whole wall would then have U=p, contradicting |p|=1 there. Since the nonnegative weight 1-mu vanishes only at one direction and f is continuous and nonzero, its integral is strictly positive. This argument uses every spherical mode, without a finite block or any quantitative far-field-to-near-field estimate.

## Apply the identity to the ACTUAL finite map

Keep lambda=7/2, zeta0=partial_nu0 U0, and eta=zeta0+E with E exactly as in F17. The old complete normal and area transport gives

    |zeta_*|^2 dS_* = omega |eta|^2 dS0,
    (nu_*)_z = sin chi/N_*,
    (nu0)_z = sin chi/N0.

Therefore the axial weight transforms to

    -(nu_*)_z |zeta_*|^2 dS_*
      = alpha w0 |zeta0+E|^2 dS0,                       (P5)

where

    w0=-(nu0)_z=-sin chi/N0,
    alpha=(rho_*/(lambda rho0))(N_*/N0)^2=G/lambda,
    0<alpha<=3/7.

This alpha is NOT omega: the extra normal component changes the exponent of N_*/N0. M disappears here solely because |M|=1 in this Hermitian momentum moment. It remains present with the displacement phase in the full F17 equation; no far-field phase was discarded.

All fields in (P5) are the actual named own-exterior fields or their legal fluid-to-fluid pullbacks. No source is prescribed independently.

Define the concrete original-source moment

    A = integral_Gamma0 (1-alpha) w0 |zeta0|^2 dS0,      (P6)

and the exact feedback contribution

    B_E = 2 Re integral_Gamma0 alpha w0 conj(zeta0) E dS0
           + integral_Gamma0 alpha w0 |E|^2 dS0.

Let r=f_*-f0 be the COMPLETE actual far-field residual. Subtracting the two identities (P2) using (P5) yields

    B_E-A
      = 2k^2 [ 2 Re integral_S2 (1-mu) conj(f0) r dtheta
                 + integral_S2 (1-mu)|r|^2 dtheta ].     (P7)

This is an exact source/geometry/radiation coherence relation for the same complete response as F17. Its mixed term and its nonnegative quadratic residual term are both retained; a derivative or a normal norm is not substituted. The equality is in far-field variables only and asserts no inverse stability into H^(1/2)(Sigma).

If exact matching holds, (P7) imposes B_E=A. This is an additional useful way to test the actual finite feedback but is not sufficient for matching. In particular a zero value of one weighted scalar residual cannot certify the complete equation.

## Scope limitations and first unproved implication

The tempting implication

    alpha<=3/7 and Q0>0
       ==> integral alpha w0 |zeta0|^2 <= (3/7)Q0

is NOT established. The weight w0 changes sign on the actual torus. Multiplying an integrand of both signs by a nonconstant positive function is not licensed by the sign of its total integral. This is the first unsupported step in the proposed automatic force-contraction argument.

We have not proved the reversed inequality either and have not provided an arbitrary-density counterexample as evidence about zeta0. The next record tests the ACTUAL source symmetry and pinpoints the remaining actual mixed moment.

No complete-response gain, nonzero mismatch for q*, near-root, or global CB result follows yet. The first endpoint q1 remains excluded by its old thin-shell proof; it was not retested here.

## Dependencies and reproduction

FULL used originals: A1/001 and A2/001 for the physical object and actual normals; A1/006 for the complete outgoing representation; A2/012–014 for Psi_*, E, normal/area transport and G<=3/2; B2/DERIVATION_014 for the actual translation correlation, independently rederived in (P3). The full source bindings are in SOURCE_BINDINGS.json; no source verdict is a premise.

Reproduce (P1) by the two Green identities and the stated entire-plane test; reproduce (P5) by multiplying the three exact normal/area factors; reproduce (P7) by polarization of the same actual f0+r. These are analytic derivations, with no floating solver, scan, optimization, interval enumeration or model/service request. Correctness status remains AUTHOR_DERIVATION, not independent acceptance.

