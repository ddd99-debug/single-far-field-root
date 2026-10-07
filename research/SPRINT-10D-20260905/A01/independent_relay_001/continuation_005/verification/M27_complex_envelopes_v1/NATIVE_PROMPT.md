Run_id: 20260908T170835Z_e1cc172d6f3e. Statement: # Complex components sharpen the finite-envelope bounds

Contract A_INDEPENDENT_RELAY_V1_20260908; device A; configured Astra/ultra.
Complete author candidate. No native verifier was called by this packet.
The unrestricted original uniqueness problem remains unresolved.

Fix k>0 and d in S2. An admissible obstacle is a bounded open set D in
R3 with compact one-sided C-infinity boundary and connected exterior
G_D=R3 minus closure D. Neither the obstacle nor its boundary is required
to be connected. Let

    U_D(x)=exp(ik d.x)+u_D^s(x)

be its sound-soft total field: (Delta+k^2)U_D=0 in G_D, the entire
boundary has zero Dirichlet trace, and u_D^s is outgoing. All incident
waves have exactly coefficient one. Fix an admissible D0, and let F be
all admissible obstacles with the same full complex far field as D0,
using the same normalization and the same fixed k,d.

There exist R>0 and L>R, depending only on D0 and its physical field,
such that every H in F satisfies closure H subset B_R. Define

    M = #{n in {1,2,...}^3 : pi^2 |n|^2/(4L^2) <= k^2},
    J = floor(M/2).

The following hold throughout the original obstacle class.

1. For each fixed D in F, the open set {x in G_D : U_D(x) != 0}
   has exactly one unbounded connected component and at most J bounded
   connected components. Every bounded component lies in B_R. For each
   bounded component Omega, the two real zero extensions

       1_Omega Re U_D,  1_Omega Im U_D

   belong to H_0^1((-L,L)^3) and are real-linearly independent. Their
   entire real span, over all bounded components, has Dirichlet energy
   equal to k squared times its L2 norm squared.

2. For each fixed D in F, at most 2^J distinct sets occur as

       E(D,H) = the unbounded component of G_D intersect G_H,
       H in F.

   Equivalently, at most 2^J distinct filled unions
   R3 minus closure E(D,H) occur. No connectedness of the whole common
   exterior G_D intersect G_H is assumed.

3. For each fixed D in F, at most 2^J members H of F contain D.
   Every subfamily of F totally ordered by inclusion has at most J+1
   members.

4. There are actual members D0,D1,...,Ds in F, with s<=2^J-1, such
   that, if E* is the unbounded component of the intersection of their
   exteriors and

       K = R3 minus closure E*,

   then every member H of F is contained in K. K is bounded and regular
   open, its exterior is E*, and the common field on E* retains the same
   coefficient-one incident plane wave and outgoing far field. That
   field extends continuously by zero to the entire boundary of K.

No smoothness or Lipschitz regularity of K is asserted. K is not asserted
to be an admissible obstacle. These conclusions do not assert that F
is finite or a singleton in general, and do not give a distinct physical
equal-data pair. Under the additional explicit condition M<=1, the
conclusions do imply that F is a singleton; no such condition is imposed
on the original unrestricted problem.
. Proof:
# Complete proof using complex nonzero components

This proof establishes the exact statement in STATEMENT.md. It includes
the exterior matching, localization, H10 and spectral arguments, relative
regular-open reconstruction, and finite-envelope geometry in full. No
previous verifier verdict or unproved real-component encoding is used
as a premise. The two-dimensional contribution of each bounded complex
nonzero component is proved rather than assumed.

## 1. Physical background and a uniform containing ball

For a smooth one-sided sound-soft obstacle, the total field is smooth
up to each exterior boundary chart, has zero trace there, and is real
analytic in its connected exterior. Its scattered part has the uniform
far-field expansion

    u_D^s(r omega)=exp(ikr) F_D(omega)/r+O(r^-2).

These are the usual properties of the smooth exterior Dirichlet
scattering solution specified in the statement. Analyticity is an
interior property of the constant-coefficient equation; no analyticity
of the obstacle boundary is required. For instance, locally
U_D(x) exp(kt) is harmonic in four real variables, which gives this
interior analyticity.

For completeness, equal far fields imply equality on precisely the
unbounded common exterior. Outside a ball containing a pair of
obstacles, their scattered-field difference is outgoing and has zero
far field. Its coefficient in any spherical harmonic of degree l
satisfies

    a''+(2/r)a'+(k^2-l(l+1)/r^2)a=0.

The outgoing condition selects a=c h_l^(1)(kr). The coefficient of
exp(ikr)/r in this mode is c(-i)^(l+1)/k, so the zero far field makes
c=0. Completeness of spherical harmonics gives equality outside the
ball. Interior analyticity and connected continuation extend this
equality to E(D,H), the unbounded component of the common exterior.
No equality on other components is inferred.

Choose a>0 such that closure D0 subset B_a and

    |u_D0^s(x)|<1/2 for |x|>=a.

Then |U_D0(x)|>1/2 there. If a competitor H has a farthest closed-set
point q with |q|>=a, q is on its boundary, and the whole ray tq, t>1,
lies outside both closed obstacles and connects to infinity. It lies
in E(D0,H). Taking t down to 1 contradicts the zero exterior trace
of U_H and the continuous nonzero value of U_D0 at q. Thus every
closed H lies inside B_a.

Fix any R>a and L>R. All fields in F match outside B_R and satisfy

    |U_D(x)|>1/2 for |x|>=R, D in F.                   (1.1)

This choice of R and L is independent of the later reference D. A
one-sided smooth obstacle is regular open: D=int(closure D). In
particular its exterior determines it by

    D=R3 minus closure G_D.                            (1.2)

If empty obstacles are allowed, the same arguments apply, with their
zero scattered field and empty boundary.

## 2. Every open part of a physical exterior has two real field directions

Fix D in F and write

    v=Re U_D, w=Im U_D.

Suppose real constants b,c satisfy bv+cw=0 on a nonempty open subset
of G_D. The function bv+cw is real analytic in connected G_D and
therefore vanishes throughout it. For large positive r on the ray x=rd,
the coefficient-one incident wave and the far-field decay give

    v(rd)=cos(kr)+O(1/r),
    w(rd)=sin(kr)+O(1/r).

Using r=2pi n/k and letting n tend to infinity yields b=0. Using
r=(2pi n+pi/2)/k yields c=0. Consequently v and w are real-linearly
independent on every nonempty exterior open subset. This statement
uses k>0, the fixed nonzero plane wave, and the connected exterior.
It need not hold in an isolated bounded cavity or for a real-valued
standing-wave model; neither is substituted here.

In particular U_D is nontrivial and cannot vanish on an open subset of
G_D. Its complex zero set has empty interior.

## 3. Compact cutoffs on one bounded complex nonzero component

Let Omega be a bounded connected component of

    T_D={x in G_D : U_D(x) != 0}.

The region |x|>=R is connected and contained in T_D by (1.1). Every
unbounded component of T_D meets that region and hence is the same
component. Thus T_D has exactly one unbounded component, while every
bounded component Omega is contained in B_R.

The continuous exterior field is zero on the whole boundary of Omega.
Indeed, a point of that boundary in G_D with nonzero value would have
a ball in T_D meeting Omega and hence lie in Omega itself. A boundary
point outside G_D must lie on partial D, where the trace is zero; it
cannot lie inside the open set D.

On a compact neighborhood of closure B_R, v,w and their exterior
gradients are bounded. To see that there is no boundary singularity
hidden here, use smooth up-to-boundary charts on the compact smooth
boundary, together with a finite interior cover. The field extended
by zero into D is continuous on this compact neighborhood. We use
these facts only for this fixed D; no uniform derivative bound over F
is needed.

Put rho=|U_D|=(v^2+w^2)^(1/2). On Omega, rho is positive and smooth,
with

    grad rho=(v grad v+w grad w)/rho,
    |grad rho| <= (|grad v|^2+|grad w|^2)^(1/2)
                 =: |grad U_D|.                       (3.1)

Choose a smooth real function chi on [0,infinity) with

    0<=chi<=1, chi(t)=0 for t<=1, chi(t)=1 for t>=2,
    |chi'(t)|<=C_chi.

For epsilon>0 define on Omega

    v_epsilon=chi(rho/epsilon) v,
    w_epsilon=chi(rho/epsilon) w.                       (3.2)

Their supports lie in

    closure Omega intersect {rho>=epsilon}.

Here rho on closure Omega is understood through its continuous zero
trace. This set is compact and lies entirely in Omega, since rho=0
on its boundary. The functions (3.2) are smooth inside Omega, because
rho is positive there; their support is compactly contained in Omega.
Thus they are actual C_c^infinity(Omega) test functions. Their zero
extensions also belong to C_c^infinity(Q), Q=(-L,L)^3. No regularity
of the nodal boundary is used to obtain these test functions.

For f=v or w, differentiation inside Omega gives

    grad[chi(rho/epsilon)f]
      =chi(rho/epsilon) grad f
        +chi'(rho/epsilon)(f/epsilon) grad rho.         (3.3)

The second term is supported in epsilon<rho<2epsilon. There
|f|/epsilon<=rho/epsilon<=2; hence throughout Omega

    |grad[chi(rho/epsilon)f]|
        <=(1+2C_chi)|grad U_D|.                        (3.4)

For each fixed x in Omega, eventually rho(x)>2epsilon, so (3.2)
equals f and (3.3) equals grad f. Boundedness on this bounded domain
and dominated convergence show that (3.2), extended by zero, converge
in H1(Q) to

    V_Omega=1_Omega v, W_Omega=1_Omega w.

Consequently both limits are in H_0^1(Q), with weak gradients

    grad V_Omega=1_Omega grad v,
    grad W_Omega=1_Omega grad w.                        (3.5)

The same convergence on Omega shows their restrictions belong to
H_0^1(Omega). The construction proves this on the arbitrary rough
domain directly; it does not appeal to an extension theorem requiring
a Lipschitz nodal boundary.

## 4. Full cross-energy identity and two independent dimensions per component

Each of v,w solves the real Helmholtz equation in Omega. For either
f=v or w and either g=v or w, test the equation for f by the compactly
supported function g_epsilon in (3.2). This gives

    integral_Omega grad f . grad g_epsilon
        = k^2 integral_Omega f g_epsilon.

The H1 convergence from Section 3 and boundedness of f,grad f permit
the limit. Thus, for all four choices of f,g,

    integral_Omega grad f . grad g
        = k^2 integral_Omega f g.                     (4.1)

In particular this is the mixed v,w identity, not just two separate
Rayleigh equalities. Equations (3.5) turn (4.1) into the same identity
for their two zero extensions on Q.

If b V_Omega+c W_Omega=0 in L2(Q), continuity makes bv+cw=0
throughout the nonempty open set Omega. Section 2 then gives b=c=0.
Thus these two zero extensions are real-linearly independent. This
argument covers components with phase vortices or other nontrivial
phase topology; no global phase function is chosen.

For distinct components Omega_i and Omega_j, the zero extensions
vanish outside their respective open components and have weak gradients
given by (3.5). They are therefore orthogonal both in L2(Q) and in the
gradient inner product, for all choices of their real or imaginary parts.

It follows that for any m distinct bounded components the real span
of these 2m functions has dimension 2m and satisfies

    integral_Q |grad F|^2 = k^2 integral_Q |F|^2
    for every F in that span.                         (4.2)

There is no assumption that the union of two physical exteriors is
simply connected or that their intersection is connected in this step.

## 5. Explicit cube spectrum gives the half-dimension count

The functions

    phi_n(x)=L^(-3/2) product_(j=1)^3
                    sin(n_j pi(x_j+L)/(2L)),
    n in {1,2,...}^3,

form a real orthonormal basis of L2(Q), with Dirichlet eigenvalues

    lambda_n=pi^2 |n|^2/(4L^2).

For F in H_0^1(Q) and a_n=(F,phi_n), the sine Parseval identities are

    ||F||_2^2=sum_n a_n^2,
    ||grad F||_2^2=sum_n lambda_n a_n^2.                (5.1)

These follow first by odd Fourier extension for compactly supported
smooth functions, and then by their defining H1 density for H10. Let
M count all modes with lambda_n<=k^2, including the entire eigenspace
if equality occurs. This count is finite.

Any nonzero F orthogonal to all M low modes has energy strictly greater
than k^2 ||F||_2^2, because every nonzero term remaining in (5.1)
has lambda_n>k^2. If 2m>M, the projection of the 2m-dimensional
space in (4.2) onto those M modes has nontrivial kernel, contradicting
(4.2). Hence every finite collection of bounded components has

    2m<=M.

An infinite collection would contain a finite one violating this
inequality. Therefore the number N of bounded components satisfies

    N<=floor(M/2)=J.                                   (5.2)

The cube and M are identical for all D in F by Section 1. This proves
conclusion 1 of the statement, including its asserted energy identity.

## 6. Encoding the entire unbounded common exterior by complex components

Fix D in F and list its bounded nonzero components as
Omega_1,...,Omega_N, N<=J. For a competitor H let E=E(D,H).

If q belongs to partial E intersect G_D, then q is on partial H.
For a point in G_H, a small connected ball inside both exteriors
meeting E would put it inside the same component E. A point in the
open set H cannot be a limit of E. These observations leave only
partial H. Matching of the two fields on E and the zero exterior
trace of U_H therefore give

    U_D(q)=0 for q in partial E intersect G_D.         (6.1)

Each connected component Omega of T_D is path connected, since it is
open in Euclidean space. If it met both E and its complement, a path
inside Omega would cross the boundary in (6.1), contradicting
U_D!=0 on Omega. Thus every component is wholly contained in E or
wholly excluded. The unbounded component meets the common region
outside B_R and is contained in E. Every excluded component is one
of the N bounded ones.

Let I(H) be the set of excluded bounded indices. Let A_I be the union
of all components of T_D except Omega_j for j in I. Then

    A_(I(H)) = E intersect T_D.                        (6.2)

This set is dense in E, because U_D has no open zero set. To recover
E itself from it, rather than only its nonzero portion, we need the
following relative regular-openness.

For q on the relative boundary of E in G_D, the preceding geometric
argument puts q on partial H. Within a small one-sided smooth chart
lying in G_D, every neighborhood of q contains an open piece of H.
H is open and disjoint from E, and is therefore disjoint even from
closure E. It follows that q is not an interior point of the relative
closure of E. Points outside that closure are not interior points
either, so

    E=int_(G_D)(closure_(G_D) E).                      (6.3)

Taking relative closures in (6.2), and using density and (6.3), proves
the exact reconstruction formula

    E(D,H)=int_(G_D)(closure_(G_D) A_(I(H))).           (6.4)

There are at most 2^N<=2^J index sets I. Formula (6.4) therefore
proves the common-exterior bound in conclusion 2. No equality of fields
on a bounded common-exterior component is used. Such pockets are
handled through the components excluded from E, not filled by an
unjustified continuation argument.

## 7. Filled finite unions: topology and continuous zero trace

Let A0,...,As be any finite list from F and let O be the unbounded
component of their common exterior. Put

    C=union_(j=0)^s closure A_j,
    K=R3 minus closure O.

There is exactly one unbounded component of R3 minus C, since that
set contains the whole connected outside of B_R. If q is on partial O,
then q belongs to C; otherwise a small connected ball in its complement
meeting O would put q inside O. The point is not interior to any A_j.
Finiteness of the list therefore implies q is on partial A_j for at
least one j. Every neighborhood of q contains an open piece of this
A_j, disjoint from closure O. Hence q cannot be interior to closure O,
and O is regular open:

    O=int(closure O).                                  (7.1)

Elementary closure/interior complement identities now show that K is
regular open and

    R3 minus closure K=O, partial K=partial O.         (7.2)

K is bounded because O contains the outside of B_R. Every A_j is
contained in K: it is open and disjoint from O, so lies in
int(R3 minus O)=K.

O is connected, unbounded and contained in each pair of exteriors,
so lies in the unbounded common component of each pair. All their
physical fields therefore agree on O by Section 1. At a given boundary
point q choose one fixed j with q on partial A_j. As x tends to q
within O, the common field equals U_Aj(x) and tends to its zero
exterior trace. This proves continuous extension by zero on the whole
boundary in (7.2), even at nonsmooth junctions. The field on O keeps
the specified plane wave and outgoing scattered part. No regularity
or well-posedness assertion about a Dirichlet problem on rough K is
needed.

Applied to the pair D,H, (7.1)-(7.2) show that E(D,H) is recovered
as the exterior of its filled union. This proves the equivalent
filled-union formulation in conclusion 2.

## 8. Containing competitors and inclusion chains

If D is contained in H, their exteriors satisfy G_H subset G_D.
The exterior G_H is connected by the original admissibility condition,
so

    E(D,H)=G_H.

Equation (1.2) says that this exterior determines H. The bound from
Section 6 therefore gives at most 2^J competitors H containing the
fixed D.

For any finite strict chain

    H0 subsetneq H1 subsetneq ... subsetneq Ht,

use H0 as reference. Its bounded complex nonzero components number
at most J. The exteriors G_Hj strictly decrease, since regular-open
obstacles with identical exteriors would be equal. Their excluded
index sets from Section 6 increase. Equal index sets would reconstruct
equal exteriors by (6.4); hence every strict step adds at least one
index. There are at most J such steps, so t+1<=J+1.

This also bounds an arbitrary totally ordered subfamily: any J+2
distinct members could be sorted into a forbidden finite strict chain.
No smallest member of an infinite total order is assumed. This proves
conclusion 3.

## 9. Finite actual generators for an envelope covering the entire fiber

With reference D0, let q be the number of attained common exteriors.
Section 6 gives q<=2^J. Select one actual competitor per attained
value. For the value E(D0,D0)=G_D0, select D0 itself. List the other
representatives as D1,...,Ds, where

    s=q-1<=2^J-1.

Let E* be the unbounded common exterior component of this finite list,
and let K=R3 minus closure E*. Section 7 proves all the asserted
topological and trace properties of K.

For an arbitrary H in F, choose its representative D_j, possibly D0,
so that E(D0,H)=E(D0,D_j). The connected unbounded set E* lies in
G_D0 intersect G_Dj, hence in E(D0,D_j)=E(D0,H). It is therefore
disjoint from H. Openness of H gives

    H subset int(R3 minus E*)=R3 minus closure E*=K.

Thus the finite actual list covers the whole family through its filled
union. Neither injectivity of H into the exterior list nor smoothness
of K is inferred. This proves conclusion 4.

## 10. Exact scope and the restrictive zero-index corollary

If M<=1, then J=0. With reference D0 there is only one common
exterior, namely G_D0; every H is therefore disjoint from G_D0 and,
being open, is contained in D0 by regular openness. A distinct H
would give a two-member inclusion chain, forbidden by J+1=1. Hence
the fiber is a singleton in that explicitly restricted spectral case.

For arbitrary M this proof supplies no injective encoding of the
obstacles themselves when they need not contain a fixed reference.
The envelope K may have junctions, and it is not asserted to belong
to the smooth admissible class. Its finite generation and the finite
upper-cone bound do not alone bound the number of smaller fillings.

All counted components are components of the complement of the complex
zero set of the actual fixed physical total field. The proof has not
replaced that field by a Herglotz wave, changed the incident coefficient,
assumed connectedness of a pair's entire common exterior, chosen a
global phase, or inserted an unverified finite-dimensional span
assumption. The factor two follows from the actual two real field
directions on every open exterior set. No unrestricted uniqueness
proof or precise physical counterexample is obtained. QED.


# Fresh verification scope

Check this complete proof independently, including both real directions on each complex nonzero component, the compact smooth cutoffs and all four mixed energy identities, relative regular-open recovery with bounded common-exterior pockets, the uniform choice of R and L, and the exact finite-generator count. Historical weak bounds and verifier labels are not premises. The nonsmooth envelope is not declared admissible, and the unrestricted Goal remains open.


Use AGENTS.md to verify the above proof for the statement.