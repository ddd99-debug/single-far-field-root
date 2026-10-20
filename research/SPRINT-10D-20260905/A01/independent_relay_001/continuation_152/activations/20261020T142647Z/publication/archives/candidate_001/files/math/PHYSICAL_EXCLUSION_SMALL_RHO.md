# A physical all-mode exclusion from an explicit complex quartic path

Status: AUTHOR_RESEARCH, full candidate derivation, awaiting independent review.
Historical correction after full reading of restored C143 packet002:
the physical small-source continuation method is already present there.
The present explicit path and coordinate-support bound are a rederivation
and numerical-radius increment for this homothetic family, not a new
mechanism. They do not use the unproved C151 continuation or any old
accepted complex transport.

## Statement

Let K, kappa>0, delta in S^2 and D_rho=rho K be exactly the frozen physical
objects. Define

    r_* = sqrt((sqrt(5)-1)/2), c_* = sqrt(2)/5,
    rho_0 = c_*/r_*.

For every 0<rho<=rho_0, and for every original fixed kappa and delta,
the actual outer-obstacle trace g_K is NOT in the complete shell
eigentrace space T_rho E_{rho,kappa}. No restriction on shell resonance,
multiplicity, representation, or frequency is imposed.

More concretely let

    f_rho=U_{D_rho}|partial K,
    ell_rho(h)=integral_partialK conjugate(f_rho) h dS.

Then ell_rho annihilates ALL T_rho E_{rho,kappa}, and

    Im ell_rho(g_K)
      = -kappa ||A_{D_rho}-A_K||_L2(S^2)^2 < 0.

Consequently f_rho is nonzero and

    dist_L2(g_K,T_rho E) >=
      kappa ||A_{D_rho}-A_K||_L2(S^2)^2 / ||f_rho||_L2(partial K) > 0.

The positivity is proved independently below using the explicit path.
It is not inferred from the distance formula or a residual definition.
The inner field occurs only as an annihilator test field. The membership
datum remains the actual g_K of the OUTER obstacle.

## Hypotheses and dependencies

The physical solutions are the original unit-plane-wave sound-soft
solutions with Sommerfeld radiation. Their smooth boundary normal traces,
the physical exterior Green formula, real Helmholtz UCP, outgoing Rellich
uniqueness and the far-field expansion are the standard physical framework.
The trace/gluing equivalence and normal conventions are proved in
PHYSICAL_TRACE_MATCH.md. Below the layer formula, allowed complex domain,
all root choices, polynomial estimate, infinity comparison and annihilator
are derived. No imported C150/C151 field domain or source density is used.

## 1. Actual layer formula on an explicitly paid domain

Write gamma_D=partial_nuD U_D on partial D and
Phi_k(z,S)=exp(i kappa sqrt((z-S).(z-S)))/(4pi sqrt((z-S).(z-S))).
At real exterior points the root is the positive distance.
Exterior Green representation for the scattered field, with nu_D outward
from D, is

    u_D^s = -D_k p - S_k gamma_D + S_k partial_nuD p.

The bounded-domain Green formula for the entire incident plane gives
D_k p-S_k partial_nuD p=0 outside closure(D). Thus

    U_D = p-S_k gamma_D                                      (1)

on the real exterior. This is the ACTUAL normal density, not a freely
chosen single-layer representative or a resonant density coset.

Every S in closure(D_rho) has S_1<=rho r_*.
Consider the open complex domain

    T_rho = {z=x+i y in C^3: x_1>rho r_*+sqrt(y_2^2+y_3^2)}.

For every real S in partial D, q=(z-S)^2 avoids the nonpositive real axis
on T_rho. Indeed q<=0 real would give a.y=0 and |a|<=|y| for a=x-S.
If y!=0, the maximal first component of a vector perpendicular to y
with length <=|y| is sqrt(y_2^2+y_3^2), contradicting
a_1>sqrt(y_2^2+y_3^2). If y=0 then a_1>0, also impossible.
Therefore the principal square root of q is holomorphic and nonzero
throughout T_rho. Compactness of the real source surface gives uniform
kernel bounds on every compact subset, so (1) defines a holomorphic
function there. It agrees with the physical field on the real open
half-space x_1>rho r_*. All sources, roots and plane terms are explicit.

## 2. Exact quartic path and its root labels

Choose sigma in {+1,-1} with sigma delta_2<=0 (either if delta_2=0).
For t>=0 put

    z_2(t)=sigma exp(i pi/4)t, z_3(t)=0,
    z_1(t)=sqrt( (-1+sqrt(5+4t^4-4i t^2))/2 ).             (2)

Both displayed square roots are principal, continued from positive real
values at t=0. The inner radical has positive real part; its square root
has real part at least sqrt(5+4t^4)>1. Thus the argument of the outer
root has positive real part, and both choices are analytic near every
t>=0, with z_1(0)=r_*.
Direct substitution gives

    z_1^4+z_1^2+z_2^4+z_2^2=1,

so the whole path lies on the complexified ORIGINAL quartic Q.
The sign sigma does not alter that identity.

## 3. A global exact bound putting the whole path in T_rho

Let u(t)=Re z_1(t). The principal-root formula gives

    u(t) >= sqrt( (-1+sqrt(5+4t^4))/2 ) =: b(t).

The positive b solves b^4+b^2=1+t^4. Let
a(t)=(t+2/5)/sqrt(2). Exact expansion gives

    a^4+a^2-1-t^4
      = -3t^4/4 + 2t^3/5 +37t^2/50 +58t/125 -571/625.

Use t^3<=(t^4+t^2)/2 and t<=(t^2+1)/2, valid for t>=0.
The right side is at most

    -11t^4/20 +293t^2/250 -426/625
      = -(11/20)(t^2-293/275)^2 -7871/137500 <0.          (3)

Since x^4+x^2 is strictly increasing for positive x,
b(t)>a(t). Therefore, for EVERY t>=0,

    Re z_1(t)-|Im z_2(t)| > sqrt(2)/5 = c_*.

For rho<=rho_0, c_*>=rho r_*. Hence (2) remains in the actual domain
T_rho for its ENTIRE unbounded history, including the endpoint rho=rho_0.
There is no assumed Cauchy continuation through an unpaid kernel contact.

## 4. Consequence of a hypothetical collision

If the far fields agree, Rellich gives U_D=U_K on the K exterior and
the physical U_D is zero on the complete real partial K.
Near (r_*,0,0), U_D is holomorphic by (1). The implicit-function theorem
solves Q for z_1 as a holomorphic function of (z_2,z_3) there.
Restriction of U_D to this graph vanishes for real (z_2,z_3) in an
open real rectangle. Apply the one-variable holomorphic identity theorem
successively in z_2 and z_3: its restriction vanishes on the complex
graph neighborhood. This includes (2) for small t.

Equation (1) and (2) are holomorphic near every finite t>=0. Their
composition vanishes near t=0, so the one-variable identity theorem
continued along the connected positive real t-axis gives

    U_D(z(t))=0 for all t>=0.                              (4)

This only uses the explicitly paid T_rho domain. It does not assume
connectedness of all Q, irreducibility of P, or a global continuation of U_D.

## 5. Physical infinity comparison contradicts (4)

Expanding the exact roots in (2) yields

    z_1(t)=t-(1+i)/(4t)+O(t^-3),
    z(t)=t v+O(t^-1),  v=(1,sigma exp(i pi/4),0).

Here v.v=1+i. Let s=sqrt(1+i) be principal, so Im s>0.
Uniformly for S on the compact real partial D,

    sqrt((z(t)-S)^2)=t s-(v.S)/s+O(t^-1).                 (5)

This is the same principal root as in section1: q/t^2 converges to
1+i in its cut-free neighborhood. Thus, for all large t, the kernel
is bounded in modulus by C exp(-kappa (Im s)t/2)/t.
The fixed actual gamma_D is integrable, so

    S_k gamma_D(z(t)) -> 0 exponentially.

In contrast,

    |p(z(t))|
      =exp[-kappa(delta_1 Im z_1(t)+sigma delta_2 t/sqrt(2))].

Im z_1(t)=O(t^-1) and sigma delta_2<=0. Therefore
liminf |p(z(t))|>=1, and it tends to infinity when sigma delta_2<0.
Equation (1) cannot be zero for all large t, contradicting (4).
Hence the full far fields are unequal. This argument keeps the original
fixed kappa, delta and coefficient one for BOTH obstacles.

## 6. A genuine annihilator of the complete shell trace space

Let f=U_D|partial K, qtilde=partial_nuK U_D|partial K.
For any w in the FULL E, apply Green's identity in the real shell to
w and conjugate(U_D). On the inner wall both values are zero; on the
outer wall w=0. Thus

    ell_rho(Tw)=integral_partialK conjugate(f) Tw=0.        (6)

The physical energy identity for U_D in the same shell gives
Im integral_partialK conjugate(f) qtilde=0.
Outside K, v=U_D-U_K is outgoing, with boundary trace f and derivative
qtilde-g_K. Green on a large truncated exterior, with the inner domain
normal -nu_K, and the outgoing far-field expansion give

    Im integral_partialK conjugate(f)(qtilde-g_K)
       =kappa integral_S2 |A_D-A_K|^2.

Subtracting gives the stated imaginary pairing, strictly negative by
sections2--5. This supplies nonzero pairing with the ACTUAL g_K.
Since ell has L^2 operator norm ||f|| and annihilates TE, Cauchy--Schwarz
gives the strict distance estimate in the statement. This covers every
mode and every multiplicity and does not compute with a truncated basis.

## Scope, first unpaid line and reproduction

The scoped claim excludes the entire radius interval (0,rho_0] for
every kappa and delta, including ALL resonant blocks in that interval.
It does not exclude rho>rho_0, solve arbitrary-k P152 for all radii,
or prove general T_QN/CB. No old Xi interval or C0!=0 theorem is changed.

The exact remaining block is the first full event with rho>rho_0 passing
the applicable representation filters, if that set is nonempty.
Its first unpaid proposition is nonzero actual physical annihilator
pairing (or exact matching) for that COMPLETE block.

Reproduction: substitute (2) into P; verify polynomial expansion (3);
check the two elementary square inequalities; check principal roots and
the uniform expansion (5); then apply the two real Green identities with
the displayed normals. No floating scan, auxiliary illumination, arbitrary
density, spectral simplicity, or free complex loading appears.
