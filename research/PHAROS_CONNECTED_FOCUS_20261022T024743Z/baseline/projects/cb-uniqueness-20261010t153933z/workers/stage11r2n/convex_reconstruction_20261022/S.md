# Independent convex-domain reconstruction and the ordinary C0 consumer

Worker stage11r2n; execution_backend: PHAROS; continuation 2026-10-22.
**AUTHOR_UNVERIFIED independent reconstruction. No gate is authorized or called.**
This is one complete theorem and proof, reconstructing the mathematical scope
of stage11b round19, native finding a49597edbc8a3010. That finding is the
object examined, not a correctness predecessor. The proof uses native facts
f0504a2b98a31670 and the exact C139 interface preserved in c9b870abbc056ca4.

## Definitions

Fix a wavenumber k>0 and direction d in the unit sphere S², and keep the
incident field p(x)=exp(ik d·x) with coefficient one. A legal CB obstacle C
is a nonempty bounded open subset of R³ with path-connected material,
complete compact connected embedded one-sided C-infinity boundary, and
connected complete exterior G_C=R³\closure(C). Its actual sound-soft field
U_C=p+s_C solves (Delta+k²)U_C=0 throughout G_C, has zero Dirichlet trace
on the entire boundary, and has outgoing scattered part s_C. The data are
the complete complex far field in the convention

    s_C(r theta)=exp(ikr) F_C(theta;d,k)/(4 pi r)+O(r^-2).

Let u_C be the extension by zero into C of U_C, in H¹_loc(R³;C).
Equal data always means F_B(theta;d,k)=F_D(theta;d,k) for every theta,
with these same k,d,p. A convex competitor has convex open material.

Fix 0<R<L, Q=B_L(0), and H=H¹(Q;C) with its full norm. For a compact
K contained in closure(B_R), define

    V_R(K)=closure in H¹(Q;R) of
      {v smooth on a neighborhood of closure(Q): v=0 near K},
    V(K)=V_R(K)+i V_R(K).

There is no zero condition at the outer sphere S_L=partial Q. For a smooth
open obstacle C compactly contained in B_R, write V(C)=V(closure C)
and V_R(C)=V_R(closure C).
Sobolev capacity means H¹ capacity. Its null sets on this fixed interior
region are the same as the null sets of Newtonian capacity

    cap_N(E)=inf integral_R³ |grad eta|²,
    eta in C_c^infinity(R³;R), eta>=1 on a neighborhood of E.

Write v-tilde for a quasi-continuous representative. Quasi-everywhere
(q.e.) means outside a set of capacity zero. A two-dimensional compact
convex K is called a screen; its relative interior and relative boundary
are taken in its affine plane. This does not make K a legal open obstacle.

Let gamma be the outer trace and Y_lm an orthonormal spherical-harmonic
basis on S_L, continued along radial rays. Put h_l=j_l+i y_l, with j_l,y_l
the spherical Bessel functions, and define the complete outgoing DtN map

    Lambda_k Y_lm=tau_l Y_lm,
    tau_l=k h_l'(kL)/h_l(kL),  l=0,1,2,... .

Every angular degree and multiplicity is included. Set

    a(u,v)=integral_Q (grad u·grad conjugate(v)-k²u conjugate(v))
              -<Lambda_k gamma u,gamma v>,
    ell_p(v)=<(partial_r-Lambda_k)p,gamma v>.

The prime denotes the continuous complex anti-dual with its induced norm.
For compact convex K, define u_K as the solution, whose existence is part
of the theorem, of

    u_K in V(K),  a(u_K,v)=ell_p(v) for all v in V(K).

Extend u_K outside Q by p plus the outgoing extension of gamma(u_K-p).
Let T_K=(Delta+k²)u_K be its entire ambient distributional source. For a
smooth body C this is (partial_nu_C U_C)dS_partial C, where nu_C points
from material into fluid. No surface-measure representation is required
at a nonsmooth or screen limit.

## Native and historical inputs at their exact scopes

Fact f0504a2b98a31670, part 1, states the following. For a fixed admissible
reference A whose every complete component of G_A\{U_A=0} is unbounded,
and fixed enclosing R<L, there are eta_H,eta_V>0 such that every legal D
with closure(D) contained in B_R,

    ||u_D-u_A||_H¹(B_L)<eta_H,  |D triangle A|<eta_V,

and every matching legal B satisfy

    O_D=G_D\closure(E(D,B))=empty,
    B!=D implies closure(B) compactly contained in D.

Here E(D,B) is the unbounded common exterior. O_D includes every hidden
common-fluid component. The competitor has no initial enclosing-ball,
size, response, or closeness hypothesis. Part 5 supplies the component
condition for a fixed sphere through precisely the following P1/P2.
Neither the C1 geometric entry in part 2 nor part 0's C1 forward theorem
is used below to prove a C0 assertion.

For a fixed sphere A=B_a(c), put alpha=ka, t=k|x-c|, and
mu=(x-c)·d/|x-c|. With P_l the Legendre polynomial normalized at 1, define

    W_alpha(t,mu)=sum_(l>=0)(2l+1)i^l
       [j_l(t)-j_l(alpha)h_l(t)/h_l(alpha)]P_l(mu),
    W_alpha^sharp(t,mu)=conjugate(W_alpha(conjugate(t),conjugate(mu))).

The exact C139 interface in c9b870abbc056ca4 gives:

P1. The full W_alpha has a holomorphic realization on C* times C and
all finite derivatives of the full series converge on compact punctured
real sets. The field

    U_tilde_A(x)=exp(ik d·c) W_alpha(k|x-c|,(x-c)·d/|x-c|)

is real analytic and solves Helmholtz on R³\{c}, equals the actual sphere
field on G_A, and is p+O(|x-c|^-1) uniformly at real infinity.

P2. Every nonconstant holomorphic disk germ into C* times C on which
W_alpha and W_alpha^sharp both vanish, with positive real initial radial
coordinate b, has b=alpha. This includes ramified germs and both axis
values at every b>0, with no assumption on ends approaching t=0; it
imposes no wall hypothesis.

The source is local-C139, P1/P2 and PROOF §§1–6, commit
7cc51ec9ce79bf19e49b0514fa8bfce5756096df, SHA-256
638f8279486437a2c7a1700050591003079710d432254bb38424e93f65b8405a.
Its local branch construction in §2.2 is retained. P1/P2 are historical
mathematics with this exact preserved scope, not new assumptions on B.

## Reconstructed theorem

1. Let B_j be smooth nonempty convex open bodies with closure(B_j)
contained in B_R, and suppose their closures converge in Hausdorff
distance to a nonempty compact convex K in closure(B_R). Then V_R(B_j)
Mosco-converges in real H¹(Q) to V_R(K), and the complexified spaces
also Mosco-converge. Explicitly, each vector in the limit space has
strong approximants in the moving spaces, and every subsequential weak
limit of vectors in the moving spaces belongs to the limit space.
Moreover,

    V(K)={v in H: v-tilde=0 q.e. on K}.

For affine dimension three this is exactly zero a.e. in int(K), with
zero trace on its Lipschitz boundary. For dimension two this is exactly
zero planar trace on relint(K), from both faces; the edge has capacity
zero. For dimension zero or one, V(K)=H.

The restriction of a to V(K) is invertible V(K)->V(K)' at every k>0.
There is a constant C_inv(k,R,L)<infinity such that

    ||(a|V(B))^-1||_(V(B)' -> V(B))<=C_inv

for every confined smooth convex B. Thus for F_j->F strongly in H',
the solutions with the restricted loads converge strongly in H to the
solution on V(K). In particular the actual original-plane solutions obey

    u_Bj->u_K strongly in H¹(Q),
    T_Bj->T_K strongly in H^-1(R³).

The latter source statement concerns the physical load ell_p and all
ambient tests; it does not discard screen faces, edge behavior, or modes.

2. Fix a>0,c,k,d,R,L with closure(A)=closure(B_a(c)) contained in B_R.
There exist epsilon_H,epsilon_V>0, chosen before D and B, such that
every legal D satisfying

    closure(D) contained in B_R,
    ||u_D-u_A||_H¹(B_L)<epsilon_H,
    |D triangle A|<epsilon_V

has no distinct convex legal competitor with the same full complex data.
The competitor has no prior size, inradius, curvature, gap, response,
or proximity restriction. A nonconvex such D has no convex fiber member.

3. For each fixed k,d,a,c there is delta in (0,a/2) such that every legal
known D with

    B_(a-delta)(c) subset D subset B_(a+delta)(c)

has the same uniqueness property against all convex legal competitors.
This includes every smooth radial graph r=a+f(omega) with ||f||_C0<delta
and every image Phi(A) under a smooth ambient diffeomorphism of R³ with
sup_x |Phi(x)-x|<delta. No derivative, curvature, surface-area, or common
holomorphic-width bound is imposed.

This is the convex-competitor structural subcase near each fixed sphere.
It is not the general CB target, not uniqueness near arbitrary convex
references, and not a neighborhood uniform in frequency or radius.
