# Actual original-p field in a thin stem collar

P2, AUTHOR_RESEARCH, 2026-10-04. Same proposal(ii) star model.
This is a bounded extension of the actual stem-load test. It controls
the true field close to a new wall; it does not assume thin-surgery C1
convergence, a shape inverse, independent cavity amplitudes, or symmetry
of that field. Novelty is unresolved. No reviewer or verifier has run.

## Statement and exact hypotheses

Fix a smooth bounded old material D^0 with connected whole exterior and
the prescribed p=exp(ik d.x). Fix one smooth finite stem curve K entering
the interiors of two assigned old solid nodes. Its external part has a
positive tubular radius, bounded curvature, and positive distance from
all other stem curves outside the nodes. Its endpoints are buried deeply
enough that the end disks of a sufficiently small fixed sleeve are solid.

Let D_epsilon be the actual outward-rounded attachment, containing D^0
and the full radius-epsilon tube about K, with every collar included and
with connected exterior. The hypotheses and construction of section 4 of
P_MECHANISM_DERIVATION.md apply. In particular the old materials and all
curve geometry are fixed before epsilon tends to zero, and the actual
zero-extended original-p fields converge in H1 with its proved bound.

Assume K contains a straight interval parametrized by z in [-2L,2L],
with a fixed surrounding neighborhood in the old fluid. The actual old
field U^0 does not vanish at its midpoint. Shrinking L and that fixed
neighborhood, choose a constant unit complex alpha and m>0 so

    Re(alpha U^0)>=2m                                         (S1)

throughout that neighborhood. Multiplication by alpha is only an
estimating real projection and does not change the incident plane.
No symmetry of U^0 or U_epsilon is assumed.

There exist a fixed sleeve radius delta>0 and epsilon_0>0 such that the
actual field satisfies, for 0<epsilon<epsilon_0,

    Re(alpha U_epsilon(r,phi,z))
        >= (m/2) log(r/epsilon)/log(delta/epsilon)>0             (S2)

whenever epsilon<r<delta and |z|<=L/2. All azimuths are included.
Here r is Euclidean distance to the straight centerline. The sidewall in
|z|<=L is exactly circular and has no attachment collar or other material.
The constants may depend on the whole fixed star and its actual p-field.

Independent sufficiently small smooth real node/wall perturbations can
be included if their ambient maps are identity on this test cylinder,
have uniformly bounded small C3 norms elsewhere, and preserve a smooth
uniformly tubular stem sleeve with buried endpoints. Their size is
restricted after delta is fixed. This includes small unequal whole-node
displacements which remove the old common remote wall patches. It is
not a theorem for arbitrary wall roughness or arbitrary non-small changes.

## Dependency boundary

The complete actual outgoing convergence proof, including roots, all
walls, the full sphere DtN and the original load, is section 4 of P2's
P_MECHANISM_DERIVATION.md. Its nearest predecessor is C068 continuation002
req2b, sections 2-3 and the complete outgoing foundation. The extension
to attached old-node roots was reconstructed in that P2 section.

The remaining proof below uses explicit scalar barriers and an energy
maximum principle in a thin domain. It uses no old spectral verdict or
C095 inverse. C095 matters only when choosing a reference geometry and
checking (S1), for example on an outward normal interval at a regular
central zero wall.

## 1. Maximum principle in the actual thin sleeve

Let W_delta=G_epsilon intersect {dist(x,K)<delta} for this single stem.
The curve continues into the nodes far enough that there are no fluid
end caps. For delta below its fixed reach, its normal disk coordinates
have Jacobian and metric uniformly comparable with product coordinates.
Extend an H1_0(W_delta) function by zero through the removed solid. On
each normal disk it vanishes at radius delta. The disk Poincare bound
(obtained by extending into a square and integrating coordinate lines)
gives

    ||v||_2^2 <= C delta^2 ||grad v||_2^2.                     (1.1)

Choose delta so C k^2 delta^2<1. If (Delta+k^2)v>=0 weakly and v<=0
on the entire boundary, testing with v_+ yields
||grad v_+||_2^2<=k^2||v_+||_2^2. Equation (1.1) forces v_+=0.
The same argument applies to the straight finite annular cylinder below.
The global exterior need not have any positivity property or spectral gap.

For the complex Helmholtz field, the weak inequality

    (Delta+k^2)|U_epsilon|>=0                                (1.2)

follows by differentiating (|U|^2+s^2)^{1/2}, using Delta U=-k^2 U,
and then sending s down to zero. The gradient-square terms have the
required nonnegative sign. This argument is local in actual fluid.

## 2. A uniform modulus bound down to the new wall

In the fixed tubular region write r=dist(x,K). The distance is smooth
away from the axis, with

    |grad r|=1,       Delta r=1/r+c(x),       |c(x)|<=K_0.      (2.1)

One obtains (2.1) directly in normal coordinates: the circle curvature
contributes 1/r and the longitudinal factor 1-kappa.r_normal contributes
a term bounded by the fixed curvature divided by 1-delta times curvature.
No point of the axis is in the actual fluid, since D_epsilon contains
the radius-epsilon tube.

Set A=K_0+1 and f(r)=log(r/epsilon)/log(delta/epsilon). For

    q(r)=exp(A(delta-r)) f(r),                               (2.2)

direct differentiation gives, with H=log(delta/epsilon),

 (Delta+k^2)q
 =exp(A(delta-r))[(c-2A)/(r H)
       +(A^2-A/r-Ac+k^2)f(r)].                              (2.3)

For delta small enough that
delta(A^2+A K_0+k^2)<=A/2, both terms on the right are nonpositive.
Thus q is a nonnegative supersolution, zero at r=epsilon and one at
r=delta. It need not be monotone, and monotonicity is not used.

There is an M independent of small epsilon with |U_epsilon|<=M on the
fluid part of r=delta. This uses the proved actual H1 convergence only
at a fixed positive distance delta from K. Interior regularity supplies
uniform C0 bounds in fluid charts there. At intersections with old node
walls the geometry is the retained smooth wall, a fixed distance from
every epsilon-scale root modification, so ordinary fixed-wall Dirichlet
regularity supplies the same bound. A finite chart cover suffices.
For the permitted small real node changes, pull back these charts; their
coefficients and boundary regularity constants remain uniformly bounded,
and the perturbation estimate in (4.5) gives the same conclusion. This is
not a C1 estimate at r=epsilon. One may fix an upper M from the limiting
smooth field plus one, and then reduce the parameter thresholds for each
chosen delta.

On every actual material piece bounding W_delta the field is zero and
q>=0, including rounded roots where r may exceed epsilon. Applying the
maximum principle to (1.2) and Mq gives

    |U_epsilon(x)|<=M exp(A(delta-r)) f(r)                    (2.4)

through the whole fluid sleeve. This keeps the generated large root-wall
datum: the field can change by order one while its H1 change is small.

## 3. Positive lower bound in the straight middle

Reduce delta again so the outer cylinder {r=delta, |z|<=L} is in the
neighborhood of (S1). Actual convergence away from K gives

    v:=Re(alpha U_epsilon)>=m on that outer cylinder           (3.1)

for sufficiently small parameters. On r=epsilon, v=0 exactly. On the
two end annuli z=+-L, equation (2.4) gives v>=-M exp(A delta) f(r).

For k delta<=1/4 define

    a=1/(4 delta),  lambda=1/(4 delta),
    q_*(r)=exp((delta-r)/(4 delta)) f(r),
    B(r,z)=q_*(r) cosh(lambda z)/cosh(lambda L).                (3.2)

In this straight cylinder, calculation gives

 (Delta+k^2)B
 =exp(a(delta-r)) cosh(lambda z)/cosh(lambda L)
    [-2a/(r H)+(a^2-a/r+k^2+lambda^2) f(r)] <=0.              (3.3)

Indeed r<=delta implies a/r>=1/(4 delta^2), whereas
a^2+lambda^2+k^2<=3/(16 delta^2). Keep all three terms; the slack is
1/(16 delta^2). This inequality is independent of epsilon.

Choose C_*=m+M exp(A delta) and put

    w(r,z)=m f(r)-C_* B(r,z).                                (3.4)

Since Delta f=0 in the transverse annulus, (Delta+k^2)w>=0. At the
inner wall w=0=v. At the outer wall w<=m<=v. On either end annulus,
q_*>=f implies w<=(m-C_*)f=-M exp(A delta)f<=v. The thin-cylinder
maximum principle consequently gives v>=w.

For |z|<=L/2,

    B(r,z)/f(r) <=2 exp(1/4) exp(-L/(8 delta)).                (3.5)

Choose delta small enough that
2 C_* exp(1/4) exp(-L/(8 delta))<=m/2. The constants m,M are finite
and fixed as described above, so this can be done before choosing
epsilon. Equations (3.4)-(3.5) prove (S2). The proof controls the full
actual field, including every mode and feedback from every other wall.

## 4. Bounded joint test for coincident straight stems

Apply this to each actual device where needed. Suppose in a common fixed
straight test interval the two stems have the SAME centerline, with radii
0<epsilon_1<epsilon_2<delta and no other material in the sleeve. Assume
the limiting original-p field for the smaller-radius device satisfies
(S1), and all fixed finite geometry and small-change hypotheses above.
Then on the outer device's cylinder, in |z|<=L/2,

 Re(alpha U_{D_1}[p])
    >=(m/2) log(epsilon_2/epsilon_1)/log(delta/epsilon_1)>0.     (4.1)

This trace is legal: that cylinder lies in D_1's actual fluid. The D_2
field is zero there. A small outside collar has access to the common
unbounded exterior for this isolated finite stem segment, checked by
the same explicit clearance path used in section 5 of the preceding
P2 derivation. Equal complete far fields would identify the two fields
on this collar and force (4.1) to be zero, a contradiction. If the radius
order is reversed, interchange devices and use its own actual limiting
field and phase estimate. No complex control coefficient is chosen.

If the radii agree on the whole straight segment, its exposed cylindrical
walls agree there. Such a segment does not meet proposal(ii)'s explicit
no-shared-open-wall requirement. Removing that equality by small remote
node changes alone does not change the shared segment; changing the
two radii to distinct values triggers (4.1) under the stated hypotheses.

The positive bound is allowed to approach zero arbitrarily rapidly when
the radii approach each other. No lower bound for the complete far-field
norm, uniform inverse, or positive separation between all possible
geometries is asserted.

## 5. Limits, stress tests, and first open arrow

The lower bound needs a nonzero old actual field on the chosen interior
stem neighborhood, an exact straight circular segment, and a fixed smooth
star. It does not cover a stem following an old nodal curve, all possible
noncircular wall perturbations, non-small node changes, or geometry whose
length/curvature/separation degenerates together with epsilon. It cannot
be extrapolated to the full CB class or to SC.

The two inequalities have been stress-tested against: k=0 (where f is
harmonic); arbitrarily small epsilon (no assumed positive derivative at
r=epsilon); vanishing gap epsilon_2-epsilon_1 (the strict bound correctly
vanishes); large k delta (explicitly excluded by the energy condition);
and a zero limiting field on the stem (S1 fails and no lower bound follows).
Thus the proof has not silently imported the lead's old C1 screen.

First open arrow remains the full one: an actual original-p replacement
local solve and admissible real correction for the no-shared-wall star
outside these bounded tests, with all modes and controlled nonlinear and
geometric error. No complete carrying matching mechanism has been found.

Reproduction is the elementary differentiations (2.3),(3.3), the complete
fixed-space convergence argument in the preceding P2 document, and the
positive-part energy tests. No numerical or interval calculation is used.
Correctness is author-level at this scope; novelty remains
NOVELTY_UNRESOLVED; terminal contribution is M/preparation only.
