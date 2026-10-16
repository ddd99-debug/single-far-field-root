# R003/B: complete symmetric Green-form transport, draft 001

RH_MODE=RETHLAS_ONLY. Author calculation, not an independent audit. The actual
source q, unit plane p, both phases and source-cut branches are those of the
assigned N2b and M004 files. Write J_a(z,w)=J((z-a)(w-conjugate(a))),
H=-integral J_a q(a)ds_a, H#=-integral J_a conjugate(q(a))ds_a, and
N=||F||²/(2pi)>0. No source, field or material is replaced.

## 1. Closed form and its complete ambient periods

For Helmholtz solutions f,g, define

    alpha(f,g)=g d_minus f-f d_minus g,
    d_minus f=f_z dz-f_w dw.

Direct differentiation gives d alpha(f,g)=
-2(g f_zw-f g_zw)dz wedge dw=0. Define

    beta = [alpha(U,H#)+alpha(U#,H)]/2.                 (B1)

The simultaneous deck change U -> U+cH, U# -> U#+cH# does not change beta,
because alpha(H,H#)+alpha(H#,H)=0. Thus beta is a single-valued closed
holomorphic one-form on Omega=G x G*. Using U=V-HL/(4pi), its full formula is

    beta=[alpha(V,H#)+alpha(V#,H)]/2
                    -(HH#/(4pi)) d_minus L.           (B2)

Here d_minus L=dz/(z-a0)-dw/(w-conjugate(a0)), so the right side is
single-valued. No regular part of V has been deleted.

The complete period formula, for every closed piecewise smooth loop eta in
Omega, is

    integral_eta beta = -i N/2 [wind_z(eta)-wind_w(eta)]. (B3)

Both windings are positive complex-plane orientations. In particular the
actual physical wall loop has (1,-1) and integral beta=-iN.

### Direct source proof of the separate characteristic periods

Fix w in G* and integrate beta_z around a sufficiently large positive z-circle.
Terms in U entire in z have zero contour integral, including the entire plane,
E_k contribution, and all w-log terms. This is a contour integration statement,
not deletion of these terms from the field or open-path transport. The remaining
logarithmic terms are symmetrized in a,b. Put

    M_ab=q(a)conjugate(q(b))+conjugate(q(a))q(b),
    W_ab=J_b (J_a)_z-J_a (J_b)_z.

The z-log contribution to beta_z is

    -1/(16pi) integral integral M_ab {
       W_ab log[(z-a)/(z-b)]
       +J_a J_b [1/(z-a)+1/(z-b)] } ds_a ds_b.         (B4)

The ratio logarithm is normalized to zero at infinity. Because
log[(z-a)/(z-b)]=integral_a^b dxi/(z-xi), for an entire f its contour integral
against f(z)dz is 2pi i integral_a^b f(xi)dxi. The straight path lies inside
the chosen large circle. Fubini is legitimate on its uniformly separated
compact source. Define

    K_ab(w)=integral_a^b W_ab(z,w)dz+J_b(a,w)+J_a(b,w).

Each J_a satisfies (J_a)_zw=-(k²/4)J_a. Consequently

    partial_w W_ab = partial_z[(J_b)_w J_a-(J_a)_w J_b].

At z=a, J_a=1 and (J_a)_w=0; at z=b, J_b=1 and (J_b)_w=0.
These identities show K_ab'(w)=0. At w=conjugate(a), J_a=1 and
(J_a)_z=0, so

    K_ab=2 J((a-b)(conjugate(a)-conjugate(b))).         (B5)

It follows from (B4)-(B5) that the positive z-period is

    -i/4 integral integral M_ab J(|a-b|²) ds_a ds_b
      =-i/2 integral integral q(a)conjugate(q(b))J(|a-b|²)ds_a ds_b
      =-iN/2.

The final equality follows by inserting the entire angular identity
J(|a-b|²)=(1/(2pi))integral_S1 exp[-ik theta.(a-b)]dtheta and the exact
far-field formula. Interchanging z,w in this calculation, with the negative
coefficient of dw in d_minus, gives the positive w-period +iN/2.

The product of two Jordan exteriors has first homology Z², with precisely
these generators. A closed form integrates only on the homology class;
this proves (B3). In particular beta+N/(4pi)d_minus L is exact on Omega.
This elementary cohomology conclusion can also be seen by path integration:
every closed-path integral of that corrected form is zero.

## 2. Actual S and what the period does and does not add

On the actual lift S from M004, U=U#=0 and

    beta|S=[H# d_minus U+H d_minus U#]/2.              (B6)

Since wind_z+wind_w=0 on S,

    integral_eta beta|S=-iN wind_z(eta).               (B7)

For the physical outer loop, the complete material-to-fluid convention gives
U_z dz=i q_+ ds/2 and U_w dw=-i q_+ ds/2. Hence

    beta|Gamma_+=i Re(q_+ conjugate(H))ds,
    integral_Gamma_+ beta=-iN.                        (B8)

The common-zero choice alpha(U,U#) is identically zero on S. It cannot
replace (B1). Formula (B7) is a full signed period law, but is automatic for
every actual source once the logarithmic lift exists. It is not an
unbalanced source condition or, alone, a new exclusion of S.

## 3. Full source-boundary transport, including moving endpoints

Orient Gamma by unit-speed gamma(t), 0<=t<=T, as in N2b, and set

    A_t[q]=integral_t^T J_{gamma(s)}q(s)ds,
    C_t=H# q(t)+H conjugate(q(t)),
    Xi_t=alpha(A_t[q],H#)+alpha(A_t[conjugate(q)],H).

The operator alpha in Xi differentiates only the field variables; its
endpoint t is held fixed until the form is restricted to a boundary path.
Let beta^{sigma rho} be (B1) using the complete U^{sigma rho} integrals.
For a smooth source-boundary path z=gamma(t), w=w(t), the exact jump is

    beta^{e rho}-beta^{i rho} = (i/4)[C_t dt-Xi_t].    (B9)

For z=z(u), w=conjugate(gamma(u)), the exact jump is

    beta^{sigma e}-beta^{sigma i} = (i/4)[C_u du+Xi_u]. (B10)

Proof: insert N2b's value jump and BOTH derivative jumps into alpha. At
the z crossing, Delta U=-(i/2)A_t, Delta U_z=i q/(2gamma')-(i/2)(A_t)_z,
Delta U_w=-(i/2)(A_t)_w. The local term becomes (i/2)H#q dt before
symmetrization. At the w crossing Delta U=(i/2)A_u,
Delta U_w=-i q/(2 conjugate(gamma'))+(i/2)(A_u)_w and
Delta U_z=(i/2)(A_u)_z. The minus sign multiplying dw again gives the
positive local term. Applying the same calculation to the reflected phase
and taking half gives (B9)-(B10). Thus local densities and nonlocal arc
Wronskians are both present.

The interior identity gives beta^{ii}=0. At a corner path
(gamma(t),conjugate(gamma(u))), put

    I_q=integral_u^t J_{gamma(s)}q(s)ds,
    I_c=integral_u^t J_{gamma(s)}conjugate(q(s))ds.

The complete trace is

    beta^{ee}=(i/4){C_t dt+C_u du
                 +alpha(I_q,H#)+alpha(I_c,H)}.         (B11)

Again field derivatives in alpha hold the endpoints fixed. Deriving (B11)
from (B9)-(B10) preserves the two mixed-domain integrals; they cancel only
after both actual crossings have been performed at a corner. No such
cancellation is valid at a one-sided mixed endpoint.

If the arriving actual logarithmic lift has integer n relative to the
displayed corner branch, its two zero constraints are

    I_q-nH=0,             I_c-nH#=0.                  (B12)

The integer is fixed by the arrival. Adding a full turn to an arc changes
I_q by -H and I_c by -H#, so (B11) is invariant under that simultaneous
change by alpha antisymmetry. This invariance of the FORM does not erase
the integer from the VALUE constraints (B12).

At t=u on the physical diagonal, Xi contributions cancel and (B11) reduces
to i Re(q conjugate(H))dt. Off diagonal, C_t,C_u and the two arc forms
have no proved common sign. Reflection exchanges arcs and conjugates these
identities; it does not turn either correlation into an absolute square.

## 4. Exact status of the hoped-for global transport

For any compact piecewise smooth oriented subsurface K of S, Stokes gives
integral_boundary(K) beta=0. If its oriented boundary consists of the
physical outer loop with opposite orientation and finitely many controlled
arrival contours, the latter total is -iN with the corresponding orientation.
Passing such an identity to a limiting collection of source arrivals needs
an actual exhaustion and convergence theorem. Neither finite many ends,
finite coordinate degree, rectifiable limiting arrival paths, zero infinity
terms, nor convergence of the signed integrals has been proved here.

The first unpaid implication is: the full actual source-value constraints
on the same S force its admissible boundary transport to be incompatible
with the nonzero period (B7). Without that implication, (B7) and
(B9)-(B12) are a paid balance law and exact boundary dictionary, not N2
exclusion. In particular they cannot be advertised as the desired new
unbalanced relation merely by changing notation.

## 5. Reproducibility and imports

All displayed identities are derived from the full N2b source branches and
the J power series. The source assumptions and exact original problem are
unchanged. Native search request/response 001 and web request/response 001
are preserved. No theorem returned by either search is imported. No numerical
calculation, whole-problem verifier or formalization is used.
