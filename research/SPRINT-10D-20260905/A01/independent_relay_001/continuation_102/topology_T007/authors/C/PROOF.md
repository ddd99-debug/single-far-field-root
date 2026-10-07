# Full author derivation and physical countertest

AUTHOR_RESEARCH. This document proves the scoped algebraic/PDE claims in
STATEMENT.md at author level; no independent acceptance is inherited.
All fields live in their actual fluid domains.

## 1. Basic outgoing flux and its normalization

We use s(r theta)=e^(ikr)f(theta)/r+O(r^-2), with differentiated remainders.
For a smooth compact scatterer, a Green representation on any enclosing
sphere expresses s using the outgoing fundamental solution
e^(ik|x-y|)/(4pi|x-y|), its normal derivative, and the actual Cauchy data.
Expansion at infinity, under the compact surface integral, gives the stated
asymptotic expansion and its fixed spatial derivatives. Thus f is smooth
and a constant directional derivative has far field ik(v.theta)f.

For any outgoing Helmholtz W in the entire exterior of a smooth material,
Green's identity in B_R\closure(D) has inner domain normal -nu. Its
imaginary part gives

Im integral_Gamma conjugate(W) partial_nu W
 =lim_R Im integral_S_R conjugate(W)partial_r W
 =k integral_S2 |f_W|^2.                                    (1)

The sign is material-normal positive on the left. This is not a claim
that the total incident-plus-scattered field is outgoing.

For completeness, zero outgoing far field forces W=0. Outside an enclosing
sphere, expand its smooth boundary trace in ALL spherical harmonics.
The radiation condition selects H_l(kr)=j_l(kr)+i y_l(kr) in each radial ODE.
The nonzero Wronskian j_l y_l'-j_l' y_l=r^-2 ensures H_l has no positive
real zero. The far-field coefficient is the boundary coefficient multiplied
by a nonzero constant, because
H_l(kr)~(-i)^(l+1)e^(ikr)/(kr). Hence zero far field sets every coefficient
to zero. Normal convergence outside a larger sphere follows from the
fixed-radius large-degree estimates and the finite Hankel polynomial.
The Helmholtz solution is real analytic in the fluid; overlapping analytic
balls continue the vanishing on its connected exterior.

In particular the scattered f of a nonempty sound-soft obstacle under the
unit plane cannot vanish: otherwise s=0 in E, and its boundary condition
would give p_d=0 on Gamma, impossible since |p_d|=1.

## 2. Whole-wall differential identity, without extending into the solid

Let U solve Helmholtz in a fluid collar of Gamma and vanish on the whole
wall. Put q=partial_nu U, H=div_Gamma nu, alpha=v.nu and
v_T=v-alpha nu. Since every tangential derivative of U is zero,

partial_v U=alpha q,
partial_nu^2 U=-Hq.

For a tangent vector tau,
tau(q)=Hess U(tau,nu)+grad U . partial_tau nu
      =Hess U(tau,nu),
because grad U=q nu and partial_tau nu is tangent. Symmetry of the Hessian
therefore gives, from the fluid side,

partial_nu partial_v U=v_T.grad_Gamma q-H alpha q.            (2)

No analyticity of the boundary or extension through material is needed.
The curvature term in the imaginary flux is real:

Im[conjugate(alpha q)(v_T.grad q-H alpha q)]
 =alpha Im(conjugate(q) v_T.grad q).

Thus the complete flux of partial_v U on Gamma is exactly M_Gamma(v).
The formulas retain true normals and actual surface measure.

## 3. The source-coupled endpoint tensor

At the actual original-plane endpoint, v.d=0 implies partial_v p_d=0.
Consequently W=partial_v U=partial_v s is outgoing. Equations (1)-(2) give

M_Gamma(v)=k^3 integral (v.theta)^2 |f|^2.                    (3)

For nonzero v the weight vanishes only on a great circle. If the integral
were zero, continuity would force f=0 first off that circle and then on it,
contrary to section 1. Hence the transverse quadratic form is positive
definite on d-perp. This is a complete angular identity.

For a unit v, |alpha| |v_T|<=1/2. Hence

M_Gamma(v)<= (1/2) integral |q| |grad_Gamma q|
          <= (1/2)||q||_2||grad_Gamma q||_2.

Combining with (3) gives the claimed lower bound. No uniform positive
constant over changing geometries is inferred.

A useful sign check is obtained with an orthonormal basis e1,e2,d:
pointwise nu.grad_Gamma q=0 gives

M_Gamma(e1)+M_Gamma(e2)+M_Gamma(d)=0,

so at the endpoint M_Gamma(d)
=-k^3 integral [1-(theta.d)^2]|f|^2<0.
This longitudinal sign concerns M, not the outgoing flux of partial_d U,
since partial_d p is nonzero.

Indeed (partial_d-ik)U is outgoing and (2) gives the additional -ikq
in its normal derivative. Applying (1) yields

M_Gamma(d)-k integral_Gamma(d.nu)|q|^2
 =k^3 integral (theta.d-1)^2|f|^2.

Together with the preceding trace identity this reconstructs

integral_Gamma(d.nu)|q|^2
 =-2k^2 integral (1-theta.d)|f|^2.

This last momentum relation is a consistency check, not the main result
and not a imported radiation-pressure theorem.

## 4. The lead-suggested hostile outgoing correction

Now use the task's ACTUAL source g=t p+epsilon H, epsilon=1-t. Parameters
inside H (real center, real c1,c2 and lambda) are fixed when taking the
spatial derivative. This is not differentiation along a proposed path.
Put h=partial_v H for real v perpendicular to d and set

V_h=h+P_A[-h|boundary A]=h+s_h,
W=partial_v U_g-epsilon V_h
 =partial_v s_g-epsilon s_h.                                (4)

This is an outgoing field on the actual E_A. It is a diagnostic linear
combination of physical responses, not a new physical incident control.
Let q=partial_nuA U_g and q_h=partial_nuA V_h. On the ENTIRE inner wall,

W=alpha q,
partial_nuA W=v_T.grad q-H_A alpha q-epsilon q_h.
f_W=ik(v.theta)f_g-epsilon f_h.

Thus

M_A(v)-epsilon C_A(v)
 =k||ik(v.theta)f_g-epsilon f_h||_2^2,                       (5)
C_A(v)=Im integral_boundaryA alpha conjugate(q) q_h.

In particular the source-normal term cannot be dropped simply because
V_h has zero value on A. A zero value is not a zero normal source.

Expanding and bounding the right side gives the exact estimate

|M_A(v)-k^3||(v.theta)f_g||_2^2|
 <=2k^2 epsilon ||(v.theta)f_g||_2 ||f_h||_2
   +k epsilon^2 ||f_h||_2^2
   +epsilon ||alpha q||_2 ||q_h||_2,                         (6)

for 0<=t<=1. All norms concern the ACTUAL current geometry and source
response. Incident-size bounds alone do not bound q_h across arbitrary
geometry. The complete C095 local forward machinery bounds such quantities
only under its actual local geometry/input/width hypotheses. Equation (6)
is no new changed-geometry inverse or cumulative cost bound.

## 5. Both zero walls and the indispensable outer trace defect

Assume, only in this section, A compactly contained in B and that the SAME
U_A,g vanishes on both complete walls. Omega=B\closure(A) is actual fluid.
Normals nu_A,nu_B both point out of the respective materials.

First apply the imaginary Green identity to partial_v U in Omega:
with domain normals -nu_A,+nu_B, (2) gives

M_B(v)-M_A(v)=0.                                            (7)

There is no negative-positive contradiction at t=1: both material-normal
moments in (7) are positive. The inner boundary's orientation has already
supplied the minus sign.

For the outgoing correction (4), define, from the SAME inner response,

F_h=V_h|boundary B,
b_h=partial_nuB V_h,
q_B=partial_nuB U,
T_B=v_T,B.grad_B q_B-H_B(v.nu_B)q_B.

Even at a full double zero of U, F_h is generally not zero. The two actual
traces of W on B are

W_B=(v.nu_B)q_B-epsilon F_h,
partial_nuB W=T_B-epsilon b_h.

Consequently its full integrated flux is

M_B-epsilon C_B-epsilon D_B+epsilon^2 E_B,                  (8)
C_B=Im integral_B (v.nu_B)conjugate(q_B)b_h,
D_B=Im integral_B conjugate(F_h) T_B,
E_B=Im integral_B conjugate(F_h)b_h.

Green applied to V_h in Omega gives E_B=0, because V_h has zero inner
value. It does NOT imply F_h=0 or b_h=0. Green applied to the mixed
polarized flux of partial_v U and V_h gives C_A=C_B+D_B. Thus equality of
(8) to the inner flux in (5) reduces exactly to (7).
This proves why the hostile extension diagnoses the source term but does
not create wall monotonicity. All two Cauchy datasets have been retained.

The argument does not evaluate any field in an opponent's solid. It makes
no assertion for a nonnested opponent hidden inside solid; such geometry
would need separate common-exterior and hidden-fluid accounting.

## 6. Entire source family and its incoming/outgoing cross term

In normalized coordinates y=k O^T x, Oe3=d, the task source is exactly

H=q_z+c1 Q_1,z+c2 Q_2,z,
q_z=e^(-iz)q0(lambda;y+ze3),
Q_j,z=e^(-iz)Q_j(lambda;y+ze3),

with z,c1,c2 real. Write H[a](y)=integral_S2 e^(i omega.y)a(omega)domega.
In these coordinates

a0(omega)=e^(i chi)[-iH0(a)+zeta H3(a)P3(omega3)]/(4pi),
a_j(omega)=C_j P_j(omega3)/(4pi i^j),
C_j=e^(i chi)gamma zeta/
    {alpha0 v0 [j_j(b)-E_j j_j(a)]},  j=1,2,
v0=1/10, alpha0=-1/(ab), E_j=H_j(b)/H_j(a).

These are exactly the task Q_j densities; no complex loading coefficient
is free. Translation gives the complete density

a_z,c,lambda(omega)=e^(iz(omega3-1))[a0+c1 a1+c2 a2].         (9)

Real z changes its phase but not its L2 norm. The shifted field generally
has infinitely many angular modes. Spatial differentiation is multiplication
of this exact density by i(v.omega). The original coordinate version has
ik(v.omega). Nothing in (4) adds that derivative as an allowed control.

For a smooth density a and physical wavenumber k, a direct endpoint
integration gives

H[a](r theta)={2pi/(ik r)}
 [e^(ikr)a(theta)-e^(-ikr)a(-theta)]+O(r^-2).                 (10)

One proof averages a over the azimuth around theta: the resulting smooth
function A_theta(mu) has endpoints 2pi a(±theta). Two integrations by
parts in integral_-1^1 e^(ikr mu)A_theta(mu)dmu give (10);
angular smoothness of the average at the poles follows by averaging its
smooth local transverse Taylor expansion. Fixed derivatives are handled
in the same manner. We use (10) at each finite real z, not a uniform
large-z asymptotic assertion.

For partial_v U_g, v.d=0, the outgoing and incoming amplitudes are

(v.theta)[ik f_g+2pi epsilon a(theta)],
2pi epsilon (v.theta)a(-theta).

For e^(ikr)A/r+e^(-ikr)B/r, the cross term in
Im(conjugate(W)partial_r W) is zero: it is real after combining conjugate
terms. The limiting flux is k integral(|A|^2-|B|^2).
The density-square terms cancel by theta -> -theta. Therefore

M_A(v)=k^3||(v.theta)f_g||_2^2
 -4pi k^2 epsilon Im integral (v.theta)^2 f_g conjugate(a).  (11)

This includes every actual incoming component and the full physical
outgoing response. It also shows explicitly where the indefinite term
comes from. The Cauchy bound is

|M_A-k^3||(v.theta)f_g||_2^2|
 <=4pi k^2 epsilon ||(v.theta)f_g||_2 ||(v.theta)a||_2.       (12)

It is a scalar observable bound, not a control of full wall tails.
The amplitude epsilon c_j must vanish at the endpoint if controls grow;
bounded c suffices but is not silently assumed for an arbitrary path.
The countertest below has c=0 and z=0 identically.

## 7. Actual ball field, seed, and complete endpoint conormal

Keep the exact task a,b,gamma,zeta from STATEMENT.md. At normalized k=1,

phi_l(r)=j_l(r)y_l(a)-y_l(r)j_l(a),
U_q=e^(i chi)[phi0+zeta phi3 P3].

The Wronskian gives phi_l'(a)=-a^-2=gamma and
phi_l=-i H_l(a)j_l+i j_l(a)H_l. Thus U_q=q0+s_q, where s_q is the actual
outgoing finite Hankel field on r>a. No solid extension is needed.
It has complete inner normal

q_q(mu)=e^(i chi)gamma(1+zeta P3(mu)).                        (13)

The task b satisfies both phi0(b)=phi3(b)=0: b-a=2pi and ab=T; the
degree-three recurrence reduces its determinant to
-3[2T^2+15T+75-20pi^2]=0. These are genuine auxiliary two-zero spheres.
For this proof no numerical enclosure or historical certificate is used.

The actual original-plane solution on the same inner exterior is

U_p(r,mu)=sum_l>=0 (2l+1)i^l
 [j_l(r)-j_l(a)H_l(r)/H_l(a)]P_l(mu).                        (14)

Each coefficient solves the full radial equation, is zero at r=a, and
has the correct regular plane coefficient. Exterior uniqueness identifies
the sum with the physical field. There is no angular cutoff. At r=a,

Q(mu):=partial_r U_p(a,mu)=sum Q_l P_l(mu),
Q_l=-(2l+1)i^(l+1)/(a^2 H_l(a)).                            (15)

The sign follows from j_l'H_l-j_l H_l'=-i/a^2. Every Q_l is nonzero.
The large-degree series gives
H_l(a)=-i(2l-1)!! a^(-l-1)(1+O(1/l)), so (15) and all its angular
derivatives converge uniformly on each finite complex mu set. In
particular the finite polynomial moment calculations below are applied to
the COMPLETE smooth Q, not a finitely supported approximation. The
scattered far field is the complete series

f_p(theta)=i sum_l>=0 (2l+1)j_l(a)/H_l(a) P_l(theta3).        (16)

All other azimuthal orders vanish by the exact axial symmetry of this
specified source and geometry, rather than being discarded.

## 8. Exact moment evaluation and sign-changing physical family

On the sphere r=a, for an axisymmetric q(mu) and transverse v=e1,

v.nu=sqrt(1-mu^2)cos(phi),
grad_Gamma mu=(e3-mu nu)/a,
v_T.grad_Gamma q=-mu sqrt(1-mu^2)cos(phi)q'(mu)/a.

Integrating the ACTUAL dS=a^2 dmu dphi gives

M(q)=-pi a integral_-1^1 w(mu) Im(conjugate(q)q')dmu,
w(mu)=mu(1-mu^2).                                         (17)

For A(mu)=gamma(1+zeta P3), Im(conjugate(A)A')=gamma^2 v0 P3'.
It is even, whereas w is odd. Thus M(e^(i chi)A)=0 exactly.

The actual source g_t=(1-t)q0+t p has by linearity the complete solution
U_t=(1-t)U_q+t U_p and inner conormal
q_t=(1-t)e^(i chi)A+tQ. Its outgoing remainder is
(1-t)s_q+t s_p; no interior material values are used.

Expansion of (17), keeping both cross terms, yields

M(q_t)=t^2 P-pi a t(1-t) Im[e^(-i chi)K(u)],                 (18)
P=M(Q)>0,
K(u)=integral w[conjugate(A)Q'-Q conjugate(A)']
    =gamma[I0+(u-i v0)I3].

Here

I0=integral w Q'=2 integral P2 Q=(4/5)Q2,
I3=integral w(P3 Q'-Q P3')
   =integral [(20/7)P5-(6/7)P1]Q
   =(40/77)Q5-(4/7)Q1.                                    (19)

The boundary terms vanish because w(±1)=0. The exact degree-five identity is

-(w'P3+2wP3')=(20/7)P5-(6/7)P1.

The executed small integer check supports this identity only.
Its first PowerShell version produced errors despite exit0 and is NOT
credited; the separate corrected v2 check succeeds. Both are preserved.

The full field has not been truncated: polynomial orthogonality computes
these particular linear cross moments exactly. The positive quadratic P
retains the complete sum (16) through (3).

Now I0=(4/5)Q2=4i/(a^2 H2(a)) is nonzero. If K were zero at both distinct
allowed u0=2/25 and u1=9/100, subtraction would force I3=0, and then I0=0,
a contradiction. Choose u0 if K(u0)!=0 and otherwise u1; this is an exact
two-case definition, not a numeric scan. Choose the allowed source phase
chi=arg K(u)-pi/2 modulo 2pi. Then e^(-i chi)K=i|K|.

Putting L=pi a|K|>0 reduces (18) to

M(q_t)=t[(P+L)t-L].

Thus t_*=L/(P+L) lies strictly between 0 and 1, and the stated signs follow.
No value of t_* is claimed to have been numerically computed. This exact
zero is a scalar moment zero ONLY, not a second-wall root.

The outgoing correction (4) strengthens the countertest. Whenever
0<t<t_* its right side in (5) is nonnegative while M<0, so
C_A<=M/epsilon<0. The genuine source-normal term supplies the negative
quantity; deleting it gives an immediate false positivity claim.
Already at t=0, M=0 and W has nonzero boundary alpha q_q, so W is a
nonzero outgoing field and (5) gives C_A=-||f_W||_2^2<0 at k=1.
This last observation occurs at the ACTUAL known auxiliary double-wall
seed, with every source and wall retained.

## 9. Geometry, source, width, and scope of the crossing

The countertest has exactly one fixed SC material A=B_a for all t.
At t=0 only, B_b is also a complete zero wall. For positive t no outer
zero wall has been asserted. This is a counterexample to a proposed
one-wall source/topology sign invariant, NOT to a theorem assuming two
actual zero walls throughout.

At t=1 U_p is the original unit-plane field. The inverse similarity
x=O y/k restores fixed original k,d; materials scale by 1/k and conormals
by k. Surface moments scale by k, so all signs and t_* are unchanged.
Source amplitudes remain exactly the task's amplitudes.

The fixed sphere is analytic at every finite angular width, and the
conormal series is entire in mu. For each fixed width the linear family
is uniformly bounded on 0<=t<=1, with constants depending on that width
and a. No moved-geometry bound is imported. Inner normal speed is zero;
there is no asserted moving outer wall or geometry cost for a return.
Source center and real controls are zero, and u,chi are fixed once chosen.
No lambda root or continuous selection of double-wall zeros is used.

This is a rigorous mechanism countertest in the permitted limited sense.
The original CB/SC existence/uniqueness problem remains open here.
The first unsupported arrow is a strict geometric ordering or source-
specific obstruction for the two separate moments on an actual double
zero state. Equations (5)-(12) do not supply it.

