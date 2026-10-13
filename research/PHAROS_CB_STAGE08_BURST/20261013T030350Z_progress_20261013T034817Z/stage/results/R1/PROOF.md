# R1: Green/source consumer cross-check

Native helper reconstruction only; no fact submission or acceptance claim.
First formula saved 2026-10-13T03:12Z, before exposure to author drafts.

## 1. First check formula: shell signs

Let D_- have closure strictly inside D_+, with smooth complete walls, and put
Omega=D_+\overline{D_-}. Let nu_-,nu_+ point out of the respective obstacles.
Thus n_Omega=-nu_- on Gamma_- and n_Omega=nu_+ on Gamma_+.
Write L=Delta+k^2. If Lu=0 in Omega and u=0 on both walls, q_-=partial_nu_- u,
q_+=partial_nu_+ u, then for every smooth test z on the closed shell,

    integral_Omega u Lz
      = integral_Gamma_- z q_- - integral_Gamma_+ z q_+.        (R1.1)

This is the bilinear (no conjugation) Green identity. For Lz=0, including
z=p=exp(ik d.x), the right side is zero. This is automatic compatibility;
it cannot by itself separate p from a genuine shell state.

The sesquilinear version replaces z by conjugate(z) on the right and Lz
by conjugate(Lz) on the left. Resonances and complementary response will
be retained below. First unpaid arrow: obtain a nonautomatic restriction
on the actual paired normal sources while preserving the unit-plane load.

## 2. Complete resonant split and its conormal debt

Use (a,b)=integral conjugate(a)b. On any bounded open filled set O,
let A=-Delta_D be the variational Dirichlet operator, E=ker(k^2-A),
Pi its ENTIRE orthogonal projector, Q=I-Pi and R=(k^2-A)^(-1)Q.
For w in H^1(O), Lw=f in L2, put

    alpha=Pi w, z=RQf, ell=w-alpha-z.
    Pi ell=0, Lell=Pi f, ell-w in H_0^1(O).            (R1.2)

For a smooth shell and any complete orthonormal basis e_a of E,

    (e_a,f)=-integral_boundaryO (trace w) partial_n conjugate(e_a).
                                                               (R1.3)

All a, including the complete multiplicities, are imposed. At rough filled
boundaries the corresponding variational identity replaces the surface
notation. Define the complete weak conormal by

    B_O(eta,z)=(eta,Qf)+integral_O grad(conjugate eta).grad z
                            -k^2 integral_O conjugate eta z.
                                                               (R1.4)

It vanishes on eta in H_0^1(O). If Leta=0, then
B_O(eta,z)=(eta,Qf). In ambient distributions,

    L(1_O z)=1_O Qf-N_z,
    N_z(phi)=B_O(conjugate(phi|O),z).                  (R1.5)

Thus subtracting a zero-Dirichlet resolvent response changes ALL conormal
data by N_z; zero trace never permits deleting that term. Equations
R1.2--R1.5 reconstruct the interface already present in accepted cebb;
they are not submitted as new results.

## 3. Exact finite-sphere source consumer

Take S_R enclosing both obstacles, Omega_j=G_j intersect B_R, and the
outgoing spherical DtN Lambda. Define the nonhomogeneous original load
b_p=(partial_r-Lambda)p. Then partial_r U_j=Lambda(U_j|S_R)+b_p.
For any smooth z_j with Lz_j=F_j on Omega_j, Green gives

    integral_Gamma_j conjugate(z_j)q_j
      = (z_j|S_R,b_p)_S_R + (F_j,U_j)_Omega_j
        + (z_j|S_R,Lambda U_j)_S_R
        - (partial_r z_j,U_j|S_R)_S_R.                (R1.6)

If partial_r z_j=Lambda^*(z_j|S_R), the last two terms cancel exactly.
This is an incoming adjoint condition, not the outgoing one. For two
tests with equal value and derivative on S_R, subtraction cancels the
unit-plane load as well as the common response. A useful separator must
therefore retain a proved nonzero source load together with the volume
term, not simply subtract identical sphere traces.

R1.6 uses the full Omega_j, including all hidden common fluid with its
own field. It is valid before any limit to infinity and before any
Dirichlet spectral inversion.

## 4. All spherical channels, without a nonresonance assumption

Use orthonormal spherical harmonics Y_lm on the unit sphere, t=kR, and
h_l=j_l+i y_l. Spherical DtN acts diagonally by

    lambda_l=k h_l'(t)/h_l(t),
    Im lambda_l=1/(k R^2 |h_l(t)|^2)>0.               (R1.7)

The Wronskian j_l y_l'-j_l' y_l=t^-2 proves both the imaginary-part
formula and h_l(t)!=0 for real t>0. This excludes no interior j_l zero.
For the coefficient-one plane, the entire inhomogeneous source is

    p_lm=4pi i^l j_l(t) conjugate(Y_lm(d)),
    (b_p)_lm=-4pi i^(l+1)/(k R^2 h_l(t))
                                      conjugate(Y_lm(d)).      (R1.8)

Indeed k(j_l'-h_l'j_l/h_l)=-i/(k R^2 h_l). In particular an
interior spherical Dirichlet resonance j_l(t)=0 does NOT make that
incident channel disappear. Equations hold coefficientwise; smooth
data give the usual Sobolev-convergent complete expansions. No angular
truncation is an exact replacement for b_p.

If z is itself outgoing instead of incoming, R1.6 has the retained term

    (z|S_R,(Lambda-Lambda^*)U_j|S_R),                 (R1.9)

which is generally nonzero. Positive Im lambda_l is the radiative
quadratic form, not a sign for this mixed pairing with the complete
incident-plus-scattered U. For tests obtained from the same field on
the common exterior, both R1.9 and the original b_p term cancel upon
subtracting the two obstacles; neither supplies a leftover source sign.

## 5. Reconstruction of D1's actual nonhomogeneous test

This section was developed after exposure to D1's initial D1.1--D1.2.
Let W_j=1_Gj U_j, H=W_1-W_2 and mu=q_1 delta_Gamma1-q_2 delta_Gamma2.
Then LH=mu and H is compactly supported. For compactly supported L2 f,
put psi_f=Phi_k*f, so Lpsi_f=-f. The complete individual source
representation from edce is W_j=p-S_jq_j throughout space (including
its prescribed zero values in the material). Symmetry of Phi gives

    integral_Gamma_j q_j psi_f
      =integral (S_jq_j)f
      =integral p f-integral W_j f.                 (R1.10)

Equivalently the first term is the FF4 amplitude F_psi_f(-d).
The surface/volume interchange is justified here: the wall is smooth
and q_j is smooth, while the Newton kernel against a compact L2 f is
locally integrable, with Cauchy--Schwarz using |x-y|^-2 in three
dimensions. Compactness makes the far-distance part harmless.

Subtracting the two COMPLETE individual rows gives

    mu(psi_f)=-integral H f;
    mu(psi_conjugate(H))=-||H||_2^2.                 (R1.11)

This independently reconstructs D1.1--D1.2, including the minus sign.
The positive mass has not separated the incident wave: the SAME
source term integral p f cancels in R1.10. Its far-field interpretation
shows explicitly where the original plane disappeared. For arbitrary
CB pairs H contains U_1-U_2 on every hidden common-fluid component.
Nothing in equality of the exterior far fields sets the left side of
R1.11 to zero for this inhomogeneous test.

## 6. Reconstruction of A2's two-wall phase balance

On the complete strict shell, put T=partial_d-ik, v=Tu,
Jz=p^2 conjugate(z), e=Ju-u, and f=Le=4ik Jv.
At each original wall e=0 and partial_nu e=p^2 conjugate(q)-q.
Green with any smooth homogeneous Z gives

    integral_Gamma_+ Z[p^2 conjugate(q_+)-q_+]
     -integral_Gamma_- Z[p^2 conjugate(q_-)-q_-]
       =4ik integral_O Zp^2 conjugate(v).            (R1.12)

This verifies A2.2 with the stated normals. For Z=conjugate(v), set
C_±=integral_Gamma_± (d.nu_±)p^2 conjugate(q_±)^2.
The original complete force identities give equal integrals
integral_Gamma_±(d.nu_±)|q_±|^2=-Fwd. Therefore

    C_+-C_-=4ik integral_O p^2 conjugate(v)^2.        (R1.13)

This is the nested specialization of accepted 4cd (7.3), not a new
vanishing result. Writing e=c+h with c=Pi Ju-u and h=4ik R Jv,
the resonant piece satisfies for every homogeneous Z

    integral_boundaryO Z partial_n c=0,
    integral_boundaryO Z partial_n h=integral_O Zf. (R1.14)

Thus the conormal of h supplies the ENTIRE mixed term in R1.13.
The individual conormals of c need not vanish. The bound on Pi J Pi
does not make e a homogeneous outgoing state, does not force c=0,
and supplies no sign for the complex square in R1.13.

For clarity, write a=p^-1 u=A+iB with real A,B. Then

    integral_O p^2 conjugate(v)^2
       =integral_O [(partial_d A)^2-(partial_d B)^2
                             -2i(partial_d A)(partial_d B)].  (R1.15)

The bilinear gauge equation gives integral_O grad(a).grad(a)=0;
it balances the SUM of three directional squares, not the single
directional square R1.15. Replacing that square by |v|^2 changes the
identity and fabricates a sign.

## 7. Follow-up C1: exact axial spectral mechanism

Scope: fixed original smooth own-exterior fields with the unit incident
plane; fixed transverse V=J_perp grad psi, psi in C_c^infinity(d-perp);
fixed compact C,a. The prescribed collar entrance is invoked only for
the final consumer. All following limits keep these objects fixed.
This is a disclosed reconstruction after reading C1, not a blind proof.

Put S=sym D_y V, r=sqrt(S_11^2+S_12^2), and d=(0,0,1) in this splitting.
On the axial ends the full matrix is

    A_T=[[2chi S,b],[b^T,0]], b=chi'(tau)V/T, tau=t/T.

Because d.A_T.d=0, its spectral negative part satisfies

    d.(A_T)_-.d=(1/2)d.|A_T|.d<=|b|/2.              (R1.16)

The inequality is Cauchy--Schwarz applied to d and |A_T|d, since
d.|A_T|^2.d=|A_T d|^2=|b|^2. If r=0 this is equality:
the nonzero eigenvalues are +/-|b| and the axial direction has weight
one half on each. If chi=0 then chi'=0 by smooth nonnegativity.

At fixed chi>0,r>0, diagonalize the transverse block to diag(a,-a),
a=2chi r. For |b|<a/2, eigenvalue variation gives two eigenvalues of
absolute value >=a/2 and a central eigenvalue of absolute value <=|b|.
For a normalized far eigenvector (v,z), lambda z=b.v, whence
|z|<=2|b|/a. Its weighted |lambda| contribution is O(|b|^2/a).
For the central eigenvalue, its transverse equation can be inverted:

    lambda_0=-b^T(diag(a,-a)-lambda_0 I)^(-1)b,
    |lambda_0|<=2|b|^2/a.                            (R1.17)

Thus d.(A_T)_-.d=O(T^-2) pointwise where chi r>0. Combined with
T d.(A_T)_-.d<=|chi'| |V|/2, dominated convergence gives

    lim integral_ends k^2 d.(A_T)_-.d
      =(k^2/2) TV(chi) integral_{S=0}|V|dy.          (R1.18)

The majorant is integrable on the fixed compact (tau,y) set. It needs
no lower bound for r or chi, and includes positive-measure degeneracy.

For the ACTUAL grad U=ikdp+e_T on the ends, |e_T|<=C/T. Matrix norms
are uniformly bounded and the end volume is O(T), so
integral e_T^* (A_T)_- e_T=O(T^-1). The plane budget is O(1) by
R1.16; the integrated cross term is O(T^-1/2) by positive-form
Cauchy--Schwarz. Hence R1.18 is also the actual-field limit.

## 8. Follow-up C1: quantitative term and full legal connection

For every a>0 and every b, the preceding spectral estimate together
with R1.16 gives d.A_-.d<=12|b|^2/a. In the eigenbasis of S, write
b=(b_+,b_-). The negative outer mode contributes b_-^2/a+o(|b|^2)
and the central eigenvalue is (b_-^2-b_+^2)/a+O(|b|^4/a^3).
Therefore at fixed chi r>0,

    lim T^2 d.(A_T)_-.d
       =chi'^2 max(|V_+|^2,|V_-|^2)/(2chi r).        (R1.19)

When I_chi=integral chi'^2/chi<infinity,
integral_{r>0}|V|^2/r<infinity and V=0 a.e. on {r=0}, the coarse
bound supplies a product-integrable majorant for R1.19. Hence

    integral_ends k^2 d.(A_T)_-.d=K_end/T+o(T^-1),
    K_end=(k^2/2)I_chi integral max(|V_+|^2,|V_-|^2)/r.
                                                               (R1.20)

Equivalently, with no eigenvector choice,

    K_end=(k^2/4)I_chi integral_{r>0}
                   [|V|^2/r+|V^T S V|/r^2]dy.       (R1.21)

The two expressions agree since the spectral projectors are
(I+/-S/r)/2. This is useful at varying transverse eigenlines.
On the actual field grad_y s=O(T^-2), partial_t s=O(T^-1).
The transverse error square integrates to O(T^-3); the longitudinal
one is bounded by O(T^-2) times the plane coefficient integral O(T^-1),
hence also O(T^-3). Positivity controls their cross term. The cross
term with ikdp is O(T^-2), so the actual source has the SAME K_end.

Now take the actual legal pair
X_T=d+chi(t/T)V+C, alpha=a, with C,a fixed compact and chosen to
agree with the specified local pair after addition of d+V. Exact
divergence and differentiation give

    M_T=2chi S+(chi'/T)(d tensor V+V tensor d)
                   +2sym DC+(a-div C)I,
    W_T=k^2(div C-a)-Delta a/2.                       (R1.22)

In particular the scalar end potential is exactly zero, not discarded.
For large T the full walls and the compact correction lie in chi=1.
Outside that core the infinite-cylinder coefficient is purely transverse,
so its omitted actual-field tail is O(T^-3). Consequently

    N_j[X_T,a]=N_infty,j
        +(k^2/2)TV(chi) integral_{S=0}|V|+o(1),      (R1.23)

and under the integrability conditions of R1.20 the error refinement is
N_j[X_T,a]=N_infty,j+K_end/T+o(T^-1). This is C1.7 and C1.14 with all
compact connection, full-wall and scalar-potential terms retained.

The smooth swirl V=f(rho)J_perp y with
f=exp(-1/(1-rho^2/R^2)) on rho<R and zero outside has
r=rho|f'|/2, V^TSV=0, and
|V|^2/r=R^2 f(1-rho^2/R^2)^2. Its degeneracy fee is zero and the
integrability requirement holds. The letter R here is a fixed transverse
parameter in a test multiplier, not a new obstacle radius or root search.

## 9. Follow-up C1: source contribution and exact remaining bound

On a full own exterior the transverse stress identity is

    2 integral_Gj S:Re(grad_y s_j tensor grad_y bar(s_j))
       =-integral_Gamma_j(V.nu_j)|q_j|^2.             (R1.24)

Proof: the bulk has no plane or mixed incident term since grad_y p=0;
the lateral current is zero outside supp V, the axial cap current is
O(T^-2), and the fluid's inner normal is -nu_j. These facts justify
the infinite-cylinder limit. As (2S)_-=r I_perp-S,

    integral_Gj grad_y bar(s_j)(2S)_-grad_y s_j
       +integral_Gamma_j (-(d+V).nu_j)_+|q_j|^2
      =Fwd/2+integral_Gj r|grad_y s_j|^2
                  +(1/2)integral_Gamma_j|(d+V).nu_j||q_j|^2.
                                                               (R1.25)

The full force identity integral(d.nu_j)|q_j|^2=-Fwd supplies Fwd/2.
Removing the collar, adding the compact difference of matrix negative
parts and the complete scalar negative part, and adding the full change
in wall negative pressure gives precisely C1.8's K_j. Thus

    N_infty,j=Fwd/2+E_V+Y_V,j+A_d+V,j/2+K_j.         (R1.26)

Here the symbols are the exact integrals in C1.8--C1.9, with each hidden
fluid component using its own U_j. In a generalization to arbitrary
bounded open Omega, the removed bulk integral must be over closure(Omega)
intersect G_j (or boundary(Omega) must be volume-null). For the actual
smooth-faced collar Omega_s its boundary is volume-null, so C1.8 as
printed is correct. This qualification matters only to a broadened
status-level quantifier, not to its stated exact-collar application.

Under the ENTIRE accepted f8b part 6 entrance, every finite T legal pair
satisfies N_j[X_T,a]>=E_s/2+Fwd. If an independent argument proved
N_infty,j<=E_s/2+E_D/k for one j with zero end fee, R1.23 would imply,
for all sufficiently large T,

    N_j[X_T,a]<E_s/2+Fwd,                            (R1.27)

because Fgap=Fwd-E_D/k>0. The non-strict E_D/k bound itself need not
hold at finite T; R1.27 already contradicts the accepted lower bound.
The same lower bound also passes directly to N_infty,j by R1.23.

The source upper bound on R1.26 is NOT proved. The reviewed result pays
the axial legalization and computes the compact debt K_j; it does not
make that debt small and does not prove source exclusion or general X.

## 10. Shrinking-collar check: the baseline has an exact positive surplus

This checks C1's later C1.24--C1.26, read at 03:28 UTC. It is a direct
one-obstacle calculation, not a counterpair construction. For the fixed
transverse cylinder define X=d+V and the FULL positive baseline part

    P_base,j=integral_Gj grad_y bar(s_j)(2S)_+ grad_y s_j
                +integral_Gamma_j (X.nu_j)_+|q_j|^2.

Let N_base,j be R1.25's left side. Complete signed cylinder stress
and the original force identity give EXACTLY

    N_base,j=Fwd+P_base,j.                           (R1.28)

Indeed the signed bulk is -int(V.nu_j)|q_j|^2 by R1.24, while
the signed X-wall term is -Fwd+int(V.nu_j)|q_j|^2. Their sum is
-Fwd=P_base,j-N_base,j. No triangle-inequality loss is needed.

Moreover P_base,j>0 for EACH original nonempty bounded smooth obstacle.
At a maximum of t=d.x on its closure, the outward unit normal is d;
hence X.nu_j=1 there because V.d=0. It remains positive on an open
wall patch. The actual q_j cannot vanish identically on that patch:
together with the complete zero Dirichlet trace, zero Cauchy data would
extend the field by zero across the smooth wall as a Helmholtz solution,
and connected-own-exterior continuation would contradict the original
nonzero plane at infinity. Thus its weighted pressure integral is
strictly positive. This gives a fixed positive surplus, with no claimed
uniform lower constant as the obstacle or cylinder varies.

For C1's cutoff eta_s around the fixed crossing circle, the displayed
actual Taylor bounds and coefficient estimates give
|K_j(s)|<=K_0 s^(2q-1). The estimates are correctly scaled:
the gradient term is s^-1*s^(2q-2)*s^2, the potential term is at most
s^-2*s^(2q)*s^2, and the full changed-wall term is s^(2q-2)*s.
The true collar energy E_s is O(s^(2q)). Consequently

    N_infty,j(s)-(E_s/2+E_D/k)
       =Fgap+P_base,j+O(s^(2q-1))-E_s/2
       -> Fgap+P_base,j>0.                           (R1.29)

Thus this fixed cylinder with an ever-thinner compensating collar does
not approach the desired source upper target. C1's vanishing compact
correction is compatible with an explicit, strictly larger baseline.
This identifies the scale limitation of that proposed shrinking step;
it does not exclude other field-dependent finite-scale multipliers or
give any general statement about CB uniqueness. In a hypothetical
matching pair the calculation remains a necessary cost identity, not
an assertion that such a pair exists.

## 11. Final phase-kernel sign and source audit

After exposure to A2.21--A2.31, the complete layer nullspace has the
correct interpretation: S sigma=0 iff its outer Dirichlet Green layer
is the zero extension of a full shell eigenfunction, with outer normal
sigma. This retains every multiplicity; in particular Sr=S conjugate(r)=0.
For tau=p^2 conjugate(r), the mixed functional is C=(S tau,tau).
Reciprocity makes both Re G=H and Im G real symmetric kernels; hence

    Re C=double_integral H(x,z)
          [(cos(2kt)-1)Re(r(x)conjugate(r(z)))
                     -sin(2kt)Im(r(x)conjugate(r(z)))],
    t=d.(z-x).                                      (R1.30)

The subtracted unmodulated term is zero because Hr=H conjugate(r)=0.
The sine factor and the imaginary normal-source factor are BOTH odd
under x,z exchange; their product survives. Equivalently, writing
beta=Im(conjugate(p)r), one gets the same functional as

    Re C=4 double_integral H(x,z)cos(kt)beta(x)beta(z),
    integral_Gamma beta=-gamma||F||_2^2.             (R1.31)

Its real Helmholtz Green kernel has no asserted positive sign.
In tangential coordinates z=x+xi+O(|xi|^2), the bracket in R1.30 is

    2k(d_T.xi)[(j_r-k|r|^2d_T).xi]+O(|xi|^3).       (R1.32)

The sign follows from Im(r(x)conjugate(r(z)))=-j_r.xi+O(|xi|^2).
The local disk integral is therefore k epsilon^3 d_T.j_(r/p)/6
+O(epsilon^4), agreeing with A2.28. The accepted whole-wall derivative
flux gives, with delta=d.nu,

    integral_Gamma delta d_T.j_(r/p)
          =E_D+k integral_Gamma delta^3 |r|^2.       (R1.33)

The original linear force cancels in this demodulation, leaving the
complete cubic pressure moment. These checks confirm the current signs
without controlling either the full off-diagonal kernel or the cubic
moment. No source-separating conclusion is obtained.
