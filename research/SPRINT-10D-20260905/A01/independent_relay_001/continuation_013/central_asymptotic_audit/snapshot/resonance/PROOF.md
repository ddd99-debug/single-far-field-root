# Exact second-order dipole resonance compatibility

Supporting author proof. RH_MODE=RETHLAS_ONLY. Requested inherited model:
gpt-6-astra / ultra; effective backend UNVERIFIED. No verifier requested.
New namespace: `relay001/continuation_013_second_order`.

## 1. Statement, exact input, and dependency boundary

Work first in the dimensionless coordinates k=1, d=e_z used in the complete
staged c006 construction. Let a and b be its first two positive zeros of
j_1, isolated in (4.493,4.494) and (7.725,7.726). Put

    t=θ_z,  σ²=1-t²,  Ψ=θ_x+iθ_y,  κ_R=j_1'(R), R=a,b.

All appearances of σ² below mean the polynomial 1-t²; no square-root
coordinate is used at a pole. The unperturbed incident and total field is
U_0=j_1(r)Ψ, with zero scattered field for either ball. The actual incident
path is

    v_ε=(1-ε)U_0+ε p,  p(x)=exp(ix_z).

Take the exact infinite first-order solution in the complete staged
`COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md`, with the finite certificate and
the written infinite-tail proof. The functions X_l,Y_l are its actual
infinite coefficients, not a truncation. Write

    W_p=p+V,        W=W_p-U_0,
    W_p(Rθ)=σ² conjugate(K_R(t))+Ψ²K_R(t),
    ∂r W_p(Rθ)=P_R(t)+Ψ²L_R(t),
    f_R=-(ΨK_R+conjugate(Ψ)conjugate(K_R))/κ_R.           (1.1)

The first-order proof establishes convergence with all derivatives at both
spheres and that K_R,L_R,P_R are entire functions of t. In particular all
integrals, products, projections and boundary differentiations below are
well-defined for the complete fields. The derivative P_R includes the
plane-wave residual G_R in the staged higher-order note; it is not replaced
by a scattered-field DtN term alone.

Use the path convention

    r_R(ε,θ)=R+ε f_R(θ)+(ε²/2)g_R(θ)+o(ε²),
    U_ε=U_0+ε W+(ε²/2)Z+o(ε²),                         (1.2)

where f_R,g_R are real. For a twice differentiable physical equal-data path,
Z must be one common outgoing Helmholtz field, because the incident path
has second derivative zero. The second-order boundary equation below is a
necessary Taylor identity for such a path. Its stated projection solutions
are exact solutions of the corresponding projected boundary problem; they
do not assert that the full twice differentiable path exists.

The conclusions proved here are:

1. The full second-order load for (1.2) reduces, by a real acceleration
   change, to the quadratic additive load, with all factors of two fixed.
2. Its l=1,m=1 two-radius obstruction is identically zero by an exact
   annular flux identity for the complete first-order field.
3. A common outgoing dipole and real analytic accelerations can match the
   entire l=1 projection of the full quadratic load on both spheres.
4. The complete three-azimuthal-sector polar divisibility condition is
   given explicitly. Matching the low projection alone does not satisfy it.
5. The fixed low outgoing coefficient has a convergent expression in the
   first-order scattering coefficients and their far field.

The complete staged first-order statement, all eleven proof sections, code,
certificate data, topology addendum, source audits, RADIAL V2, and higher-order
note were read. The old note's sentence about a historical flux argument is
not a premise: the flux proof and its normalization appear below. No earlier
namespace, certificate, source byte or manifest was modified or executed.

## 2. Actual interpolation boundary equation

### Statement

For convention (1.2), at each R=a,b the complete second-order boundary condition is

    Z(Rθ)+2f_R∂rW(Rθ)+f_R² j_1''(R)Ψ+κ_R g_RΨ=0.       (2.1)

Define the real adjusted acceleration

    γ_R=g_R-2f_R-2f_R²/R.                               (2.2)

Then (2.1) is exactly equivalent to

    Z(Rθ)=-2f_R∂rW_p(Rθ)-κ_Rγ_RΨ.                     (2.3)

### Proof

Expand the zero trace U_ε(r_R(ε,θ)θ) to order ε² at fixed θ. The base trace
is zero and its linear coefficient is W(Rθ)+κ_R f_RΨ=0. The coefficient
of ε² is

    (1/2)Z+f_R∂rW+(1/2)g_Rκ_RΨ
                 +(1/2)f_R²j_1''(R)Ψ.

Multiplying by two proves (2.1). The radial ODE

    j_1''+(2/r)j_1'+(1-2/r²)j_1=0

gives j_1''(R)=-2κ_R/R at a zero. Also ∂rW=∂rW_p-κ_RΨ. Substituting both
identities in (2.1) gives (2.2)–(2.3). No derivative of a moving normal is
missing: (1.2) is a radial graph at fixed θ and has been differentiated as
that graph. A velocity-flow convention can encode a different acceleration;
it must first be converted to (1.2).

Every f_R is real analytic and real. Thus the transformation between real
g_R and real γ_R is bijective on smooth or real analytic functions. In
particular the interpolation subtraction of U_0 is not dropped: its entire
second-order effect is the explicit -2f_R in (2.2). For the additive incident
path U_0+εp, the corresponding adjusted acceleration is g_R-2f_R²/R.
Second-order solvability of the two paths is consequently equivalent by
g_interpolation=g_additive+2f_R, within this order alone.

## 3. Full quadratic decomposition

Suppress R temporarily and define the complete forcing F=-2f∂rW_p. Direct
multiplication of (1.1) gives

    F=(2/κ){conjugate(Ψ)conjugate(K)P
          +Ψ[KP+σ²conjugate(K)L]+Ψ³KL}.                 (3.1)

Thus the only forced azimuthal orders are -1,1,3. Formula (3.1) is an identity
in the Cartesian angular coordinates θ_x,θ_y,t, so all factors and poles
are included. The two terms in the central bracket are both required.

For later use put

    I_R=∫_{-1}^1 σ²[K_RP_R+σ²conjugate(K_R)L_R]dt,
    J_R=∫_{-1}^1 σ² conjugate(K_R)P_R dt,
    H_R=3I_R/(2κ_R),       D_R=3J_R/(2κ_R).              (3.2)

No asymptotic of Y_l or an individual term replaces these exact integrals.

## 4. Projection normalization and resonant radial values

The functions Ψ and conjugate(Ψ) are orthogonal l=1 harmonics with

    ∫S²|Ψ|²dω=2π∫_{-1}^1(1-t²)dt=8π/3.              (4.1)

For a smooth A(t), the l=1,m=1 coefficient of ΨA(t), in the Ψ convention,
is (3/4)∫σ²A(t)dt. The analogous formula holds for conjugate(Ψ)A(t).
Distinct azimuths are orthogonal by integration in φ. Consequently H_R
and D_R in (3.2) are exactly the m=1 and m=-1 dipole coefficients of F_R.
Its m=0 dipole coefficient is zero. Also

    projection_l=1[σ² conjugate(Ψ)]=(4/5)conjugate(Ψ),   (4.2)

since ∫(1-t²)²dt=16/15 and (3/4)(16/15)=4/5.

The spherical Wronskian is

    j_1 y_1'-j_1' y_1=1/r².

At either root this implies

    h_1(R)=i y_1(R),
    κ_R y_1(R)=-1/R².                                  (4.3)

These identities also show κ_R and y_1(R) are nonzero. They can be verified
without imported special-function conventions from
j_1(r)=sin(r)/r²-cos(r)/r and y_1(r)=-cos(r)/r²-sin(r)/r.

## 5. The complete central resonance cancels

### Necessary and sufficient central condition

Let the l=1,m=1 coefficient of Z be c h_1(r), with c independent of R;
this is exactly the outgoing radial solution in that harmonic. The m=1
dipole coefficient of γ_RΨ is real: only the real azimuth-zero part of
γ_R contributes, with the real weight σ². Hence (2.3) gives

    Im[c h_1(R)]=Im H_R=3 Im I_R/(2κ_R).                (5.1)

Using (4.3), its left side is y_1(R) Re c. A common c can satisfy both
equations if and only if

    a² Im I_a=b² Im I_b.                               (5.2)

Once (5.2) holds the real parts can be matched by independent real
azimuth-zero acceleration moments on the two spheres. Thus this is the
complete central dipole compatibility condition, not only a necessary
condition obtained by discarding one real equation.

### Exact all-mode proof of (5.2)

For any smooth complex solution Q of (Δ+1)Q=0,

    div Im(conjugate(Q)∇Q)=0.

Apply the divergence theorem to Q=W_p on the fixed annulus a<r<b.
It has no sources in this annulus, and its smoothness up to both spheres
was established by the full first-order construction. With normals radial
outward on the outer sphere and radial inward on the inner sphere,

    Φ:=b²∫S² Im(conjugate(W_p(bθ))∂rW_p(bθ))dω
       =a²∫S² Im(conjugate(W_p(aθ))∂rW_p(aθ))dω.       (5.3)

At a sphere the azimuth-zero part of the product inside this integral is

    σ²K_RP_R+σ⁴conjugate(K_R)L_R.

The other two azimuths integrate to zero, exactly. Therefore

    Φ=2πR² Im I_R,   R=a,b,                            (5.4)

which proves (5.2) for the complete infinite field. This includes P_R's
plane residual and both terms in I_R; no truncation or separate term sign
appears. If either term were removed, (5.4) would in general no longer
be the conserved current of W_p.

The same flux is obtained from W=W_p-U_0. On either sphere W=W_p and
∂rW=∂rW_p-κ_RΨ. By the first-order boundary condition W_p=-κ_R f_RΨ,
conjugate(W_p)κ_RΨ=-κ_R²f_R|Ψ|² is real pointwise. Thus the subtraction
does not alter the flux at either sphere. This supplies an independent
check that the actual interpolation has been used correctly.

### General Green-identity interpretation

One can see the same cancellation before choosing angular coordinates.
Pair a candidate second-order Helmholtz equation with conjugate(U_0) on
the annulus. Since U_0 has zero trace on both boundaries, its compatibility
contains the difference of R²κ_R∫Z conjugate(Ψ)dω. Insert (2.1).
The terms involving real g_R and f_R²j_1''(R) give real multiples of
|Ψ|² and disappear from its imaginary part. The remaining term is the
difference of -2R²κ_R Im∫ f_R conjugate(Ψ)∂rW. Because
conjugate(W)=-κ_R f_R conjugate(Ψ) on both boundaries, this is exactly
twice the conserved W-flux difference. This proves the cancellation
directly from the entire quadratic load, including its acceleration terms.

## 6. Exact solution of the whole dipole projection

Set M=Φ/(2π)=a²Im I_a=b²Im I_b, a real number, and choose

    c=-(3/2)M,       Z_low(r,θ)=c h_1(r)Ψ.              (6.1)

This is a genuine common outgoing Helmholtz field, smooth on r≥a.
For each R define real a_R and complex b_R by

    a_R=Re H_R/κ_R,
    b_R=5 conjugate(D_R)/(4κ_R),
    γ_R^low=a_R+Ψ² b_R+conjugate(Ψ)²conjugate(b_R),
    g_R^low=γ_R^low+2f_R+2f_R²/R.                      (6.2)

These are globally real analytic real-valued accelerations. They involve
no division by Ψ. Their l=1 contribution after multiplication by Ψ is,
by (4.2),

    projection_l=1[γ_R^lowΨ]
        =a_RΨ+(4/5)conjugate(b_R)conjugate(Ψ).         (6.3)

The m=1 coefficient of F_R-κ_Rγ_R^lowΨ is

    H_R-κ_Ra_R=i Im H_R=i y_1(R)c,

by (4.3)–(5.4). The m=-1 coefficient is
D_R-(4κ_R/5)conjugate(b_R)=0. The m=0 coefficient vanishes on both
sides. These are precisely the dipole coefficients of Z_low. Thus

    projection_l=1[Z_low+2f_R∂rW_p+κ_Rγ_R^lowΨ]=0     (6.4)

on both spheres, for the entire actual load.

This is an exact projected solution, not a finite approximation to a full
solution. Its acceleration also creates higher angular components, including
l=3. The residual in those components is not claimed to vanish, and
Z_low by itself need not satisfy the full polar matching below. No conclusion
about all low annular resonances outside l=1 is asserted here.

## 7. Necessary and sufficient polar-safe three-sector equation

Consider a smooth candidate Z restricted to the three forced azimuths, with

    Z(Rθ)=conjugate(Ψ)A_R(t)+ΨB_R(t)+Ψ³C_R(t),          (7.1)

where A_R,B_R,C_R are smooth functions of t on [-1,1] (entire functions
suffice). This is the natural smooth angular form of modes -1,1,3. Put

    E_- = A_R-(2/κ_R)conjugate(K_R)P_R,
    E_0 = B_R-(2/κ_R)(K_RP_R+σ²conjugate(K_R)L_R),
    E_+ = C_R-(2/κ_R)K_RL_R.                            (7.2)

There exists a smooth real γ_R satisfying the complete boundary equation
(2.3) if and only if, for all t∈[-1,1],

    E_0(t) is real,
    E_-(t)=(1-t²)conjugate(E_+(t)).                    (7.3)

Under these conditions one can take

    γ_R=-κ_R^-1[E_0+conjugate(Ψ)²conjugate(E_+)+Ψ²E_+]. (7.4)

### Proof

On the punctured sphere the residual divided by Ψ is

    [Z-F_R]/Ψ=e^(-2iφ)E_-+E_0+(1-t²)e^(2iφ)E_+.

It is real for every φ precisely when its zero Fourier coefficient is
real and its coefficients at ±2 are conjugates. Those are exactly (7.3).
They turn this expression into the globally smooth Cartesian polynomial
combination on the right side of (7.4), multiplied by -κ_R. This proves
sufficiency at the poles as well as elsewhere. Conversely any smooth real
γ_R satisfying (2.3) gives those Fourier identities on -1<t<1. Continuity
extends them to both endpoints, proving necessity. The resulting acceleration
g_R=γ_R+2f_R+2f_R²/R is smooth and real by Section 2.

Equivalently, the coupled side-sector equation is

    A_R-(1-t²)conjugate(C_R)
       =(2/κ_R)conjugate(K_R)[P_R-(1-t²)conjugate(L_R)]. (7.5)

In particular A_R(±1)=(2/κ_R)conjugate(K_R(±1))P_R(±1).
These endpoint identities are stronger than merely observing that all
terms in (2.3) vanish at Ψ=0. A residual proportional to conjugate(Ψ)
can vanish at the pole while still failing to be Ψ times a smooth real
function. Conditions (7.3) explicitly exclude that mistake.

The low construction (6.1)–(6.2) establishes (6.4), not (7.3). Its real
accelerations are smooth at the poles, but this fact alone does not make
the full unprojected boundary residual smoothly divisible. No polar
condition has been discharged merely by projection.

## 8. Exact first-order far-field expression for the low coefficient

For the complete coefficients from the staged first-order construction put

    u_l=X_l/h_l(a),      v_l=Y_l/h_l(a),
    p_l=(2l+1)i^l.

The radial m=0 coefficient of W_p is p_l j_l(r)+u_l h_l(r); the m=2
coefficient is v_l h_l(r) in the angular basis Q_l(t)e^(2iφ), where
Q_l=(1-t²)P_l'' and l≥2. Their angular squared norms are

    N_l^0=4π/(2l+1),
    N_l^2=4π(l+2)!/[(2l+1)(l-2)!].                      (8.1)

Orthogonality of the usual associated Legendre functions gives these
normalizations; equivalently integrate their Rodrigues formulas by parts
twice. All sums below converge absolutely by the actual supergeometric
coefficient bounds and the factorial lower bound on |h_l(a)| in c006.

For arbitrary constants p,u and real radial j_l,y_l, the Wronskian gives

    r² Im{conjugate(pj_l+u h_l)(p j_l'+u h_l')}
          =|u|²+Re(conjugate(p)u).                      (8.2)

Indeed the j_l-square term is real, the h_l-square term has flux |u|²,
and the cross term is Im[conjugate(p)u·r²(j_l h_l'-j_l'h_l)]
=Im[i conjugate(p)u]=Re(conjugate(p)u). Consequently

    Φ=Σ_l≥0 N_l^0[|u_l|²+Re(conjugate(p_l)u_l)]
       +Σ_l≥2 N_l^2 |v_l|².                            (8.3)

This is an exact expression for the complete flux, not a finite-mode
certificate. It makes the low coefficient c=-3Φ/(4π) computable from
the full first-order outgoing data without subtracting near-zero annular
determinants.

In the outgoing normalization V=e^(ir)V∞/r+O(r^-2), the far-field modal
factor is (-i)^(l+1). Thus the two positive-square sums in (8.3) equal
||V∞||L²(S²)². At e_z the m=2 harmonics vanish and P_l(1)=1, so

    V∞(e_z)=Σ_l≥0 (-i)^(l+1)u_l.

The cross sum in (8.3) is 4π Re Σ_l (-i)^l u_l
=-4π Im V∞(e_z). Hence

    Φ=||V∞||²-4π Im V∞(e_z),
    c=3 Im V∞(e_z)-(3/(4π))||V∞||².                    (8.4)

The real number Φ is not asserted to vanish: W_p is a first-order common
field with nonzero shape boundary data, not itself a sound-soft total
field at the base spheres. Imposing an optical-theorem zero flux for W_p
would add a false premise. Only its equality at the two radii was used.

## 9. Sources, adversarial checks, and mathematical scope

The full staged c006 infinite solution is an explicitly retained dependency,
with its exact arithmetic certificate combined with the complete tail proof.
The first-order matrix inverse is not borrowed as an inverse for the present
second-order operator. RADIAL V2 was read for contrast: its constant-phase
assumption fails for this complex dipole, and its first-order no-go does not
apply here. The topology addendum supplies first-order smooth far-field
convergence only. The comparison's c011 collar is empty for these strictly
nested base obstacles; no hidden-component or visible-contact conclusion
is imported.

Primary-source reading: Kirsch, *The domain derivative and two applications
in inverse scattering theory*, Inverse Problems 9 (1993), 81–96,
`paper_id=Kirsch1993_IP9_81`, `theorem_id=Theorem 2.1`, no arXiv id.
The complete applied statement is: for a real C² boundary deformation of
a C² sound-soft obstacle at fixed k and fixed incident plane, the far-field
directional derivative is the far field of the outgoing Helmholtz solution
whose boundary trace is minus the normal speed times the base total-field
normal derivative. Its fixed-domain proof on printed pp.83–87 was reread
from the freshly downloaded primary PDF. Its use for the retained varying
incident first derivative is the explicit linearity extension in c006.
It supplies no second-order solvability theorem here, and its separate
vector-field injectivity wording is not imported.

The fresh primary preprint Bao–Ma–Lai–Li, *Shape Taylor expansion for wave
scattering problems*, `paper_id=BaoMaLaiLi2025`, `arXiv_id=2501.03719`,
Theorem 3.3 and acoustic Section 5.1, was downloaded and read with the
Dirichlet proof and definitions. It is source context for repeated shape
boundary differentiation. Its flow/mixed-parameter conventions are not
substituted for the literal graph (1.2). No existence, convergence, or
factor-of-two claim from that paper is a premise: Section 2 is the direct
one-parameter Taylor calculation. The low flux theorem is proved from
Green's identity and the elementary Wronskian, independently of both papers.

The native theorem search returned unrelated quad-curl, convected-wave and
Aharonov–Bohm statements; none was imported. Public retrieval supplied the
primary PDFs under this new resonance write root. No installation occurred.

`exact_algebra_checks.py` performs only exact Fraction arithmetic checks:
the complete load factorization for nontrivial Gaussian rational inputs,
the interpolation acceleration terms, the 3/4 and 4/5 projection factors,
the explicit paired low coefficients, and the radial flux identity for
arbitrary rational Wronskian data. These tests can catch normalization errors.
They are not a substitute for the all-mode analytic proof or a computation
of the actual infinite first-order solution.

Adversarial consequences: an individual nonzero low quadratic summand is
not an obstruction, since the complete two-radius combination is identically
zero. Conversely, the exact low solution cannot be called a second-order
pair: the remaining equations (7.3) and a common outgoing realization are
not satisfied merely by its construction. Pointwise zero values at the
dipole poles cannot replace smooth real divisibility.

## 10. Return to the fixed target and first unresolved implication

Under y=kx after rotating the z-axis to the prescribed d, use radii R/k,
velocities f_R/k and accelerations g_R/k. Dimensionless fields composed
with y solve the physical Helmholtz equation at k. The outgoing
normalization multiplies far fields by 1/k. The interpolation still has
coefficient-one prescribed plane only at ε=1; at ε=0 its incident field
is the complex dipole Herglotz field. This is solely an auxiliary local
jet analysis.

The first open arrow in this supporting calculation is:

    the exact low dipole cancellation and smooth real acceleration moments
      => a common outgoing Z and real smooth g_a,g_b satisfying every
         second-order boundary equation, including (7.3) at both poles.

Even that full second-order result would leave nonlinear persistence and
continuation to ε=1 unproved. Neither original alternative A nor B follows.
This helper submits complete supporting reasoning for root review; it makes
no fresh verifier, Goal, publication, or original-completion claim.
