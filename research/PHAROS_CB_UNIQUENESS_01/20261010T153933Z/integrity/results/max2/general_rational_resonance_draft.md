# General rational-angle first resonance: extension draft

Status: UNVERIFIED PROOF ATTEMPT. This is not included in the queued v2
orthogonal-loop payload and is not a fact or a downstream use of that
candidate. It records a separate derivation for the next X step. The useful
explicit geometric exclusion currently remains the orthogonal candidate.

## Proposed general necessary operator

Let gamma(s), s in R/(L Z), be a smooth embedded arclength curve with a
smooth periodic orthonormal normal frame e_1,e_2. Set

    X(s,x,y)=gamma(s)+x e_1(s)+y e_2(s),
    kappa_j=gamma'' dot e_j, tau=e_1' dot e_2,
    h=1-kappa_1 x-kappa_2 y,
    A=x partial_y-y partial_x,
    D_s=partial_s-tau A.

Take two smooth walls in this tube with the following fixed tangent lines
in each normal fiber. Let alpha=p pi/q, where p,q are relatively prime
positive integers, 0<p<q, so q>=2. Put

    l_1=(1,0), eta_1=(0,1),
    l_2=(cos alpha,sin alpha), eta_2=(-sin alpha,cos alpha).

Write the walls exactly as normal-fiber graphs

    (x,y)=rho l_j+f_j(s,rho) eta_j,
    f_j(s,0)=partial_rho f_j(s,0)=0.

Assume a nonflat smooth common jet of a Helmholtz solution is supplied by
two actual one-sided zero-wall solutions agreeing in an exposed wedge.
For physical fields, smooth own-wall regularity, equality on E, and the
finite boundary-order argument are the obligations that produce this jet.
Here these are explicit hypotheses rather than an assumed ambient extension.
Let P_n(s,x,y) denote its homogeneous normal Taylor sections.

Let m be the least degree with P_m not identically zero on the curve. Then
m is a positive multiple of q and

    P_m=a(s) H_m(x,y),  H_m=Im(x+iy)^m,

where a is a nonzero smooth periodic complex-valued function. The following
finite recurrence, defined solely from k, the wall graphs, and the frame,
constructs a real scalar differential operator T_(m,q) in s of order at
most q-1. Every admissible field necessarily satisfies

    T_(m,q) a=0.

The operator can vanish identically. This is a necessary projection of the
full Cauchy system, not a reconstruction theorem or finite-dimensionality
claim for all germs. No claim is yet made that T_(m,q) has trivial periodic
kernel for all m in any new nonorthogonal physical subclass.

## 1. Exact finite polynomial recurrence

The frame derivatives satisfy

    e_1'=-kappa_1 gamma'+tau e_2,
    e_2'=-kappa_2 gamma'-tau e_1.

The tube metric has g_ss=h^2+tau^2(x^2+y^2), g_sx=-tau y,
g_sy=tau x and identity normal block. Its determinant is h^2. Computing
h^-1 partial_i(h g^ij partial_j) gives exactly

    L=Delta_xy -(kappa_1 partial_x+kappa_2 partial_y)/h
      +h^-1 D_s h^-1 D_s+k^2.                       (R1)

All occurrences of h^-1 below mean its formal Taylor coefficients at x=y=0;
only finitely many are required at each indicated degree.

For n>=2, define a fixed right inverse R_n of Delta_xy from homogeneous
polynomials of degree n-2 to those of degree n. On the unit normal circle,
write the input as a sum of angular harmonics of degrees
n-2,n-4,..., down to zero or one. Divide the coefficient of harmonic
degree l by n^2-l^2, and make the result homogeneous of degree n. This is
a polynomial because n-l is even. The identity

    Delta_xy[r^n cos(l theta)]=(n^2-l^2)r^(n-2)cos(l theta)

and its sine version prove the right-inverse property. Its range contains
no harmonic term of degree n, so it specifies one particular solution.

The leading equation and the two tangent-line traces give
Delta_xy P_m=0, P_m(l_1)=P_m(l_2)=0. The first trace leaves only H_m;
the second requires sin(m alpha)=0. Hence q divides m.

Starting with P_m=aH_m, construct successively n=m+1,...,m+q-1. At each
step set

    F_n=-[normal degree n-2 of L(sum_(r=m)^(n-1) P_r)],
    b_(j,n)=-[coefficient rho^n in
              sum_(r=m)^(n-1) P_r(s,rho l_j+f_j(s,rho)eta_j)],
    B_(j,n)=b_(j,n)-(R_n F_n)(l_j).

The actual degree-n equation is Delta_xy P_n=F_n; its two boundary values
are P_n(l_j)=b_(j,n). Define C_n=Re(x+iy)^n. Because n is not a multiple
of q at these steps, the unique solution is

    P_n=R_n F_n+B_(1,n) C_n
         +[B_(2,n)-cos(n alpha)B_(1,n)]H_n/sin(n alpha). (R2)

Each coefficient is a linear differential expression in a with smooth real
coefficients. There is no unspecified remainder from an omitted higher
Taylor term: normal differentiation lowers degree by at most two, and the
other terms of (R1) lower it by at most one. The leading substitution of
P_n at each wall is rho^n P_n(l_j), because f_j=O(rho^2).

At n=m+q, define F_n, b_(j,n), B_(j,n) by the same formulas, using only
the already determined lower sections. Since sin(n alpha)=0, the two
boundary equations are compatible precisely if

    T_(m,q)a := B_(2,n)-cos(n alpha)B_(1,n)=0.        (R3)

This is the first resonant necessary equation. If it holds, an undetermined
coefficient times H_n remains. This free coefficient and subsequent
resonances are why (R3) is not the full Cauchy system.

## 2. Differential order at most q-1

An induction in r shows that the constructed P_(m+r), for r<q, has
differential order at most 2 floor(r/2) in a. Indeed, the only operation
that adds two s derivatives is the longitudinal part applied to a section
of degree at most m+r-2. Terms adding one s derivative satisfy a stronger
bound. The normal first-order part uses degree at most m+r-1 without
adding an s derivative. The boundary substitutions add no derivatives.
Formula (R2) only divides by nonzero constants sin(n alpha). These facts
prove the induction and the same bound for the resonant residual before
the following cancellation.

If q is odd, that bound is already q-1. Suppose q=2v is even. For each
even r=2j<q, the coefficient of the highest derivative a^(2j) in
P_(m+2j) is exactly

    (-1)^j r_normal^(2j) H_m
       / [4^j j! (m+1)(m+2)...(m+j)].              (R4)

To verify (R4), the highest derivative can come only from the constant
normal-degree part of partial_s^2 P_(m+2j-2). Every normal-degree-positive
metric term uses an earlier section with at least two fewer available
s derivatives. The relevant polynomial identity is

    Delta_xy(r_normal^(2j) H_m)
      =4j(m+j)r_normal^(2j-2)H_m.

The proposed particular solution vanishes at both tangent rays because
H_m does. The wall data at this stage have order at most 2j-2 in a.
Thus no harmonic correction of derivative order 2j is added, proving the
inductive formula. The same particular solution at r=q vanishes at both
tangent rays, so the coefficient of a^(q) cancels from (R3). The resonant
operator therefore has order at most q-1 also for even q.

This derivation bounds only the first resonant operator on a leading
coefficient. It supplies no finite order at which all higher coefficients
or all physical fields are determined.

## 3. Nonidentity still has to be checked

If the walls are fixed planes and the axis straight, kappa=tau=0 and both
graphs vanish. The polynomial recurrence in even degree increments is a
multiple of r_normal^(2j)H_m and vanishes on both walls; the intervening
odd sections vanish. Thus the first resonance is identically compatible
for arbitrary a. No nonzero operator should be inferred from its formal
definition.

There is another useful check. Take a straight axis with a normal frame
rotating at constant nonzero rate tau, and let both walls be fixed rays in
the moving frame. Then f_1=f_2=0 and kappa=0. The PDE couples normal
degrees only in increments of two. If q is odd, every section of parity
opposite to m before the first resonance vanishes. The residual at m+q,
which has that opposite parity, is therefore zero. Higher resonances must
be inspected; the first one alone gives no restriction in this model.

For q=2, the explicit curved-wall calculation in the separate v2 candidate
produces the nonidentity first-order equation involving tau and the third
wall coefficients. That calculation is queued, not a verified predecessor
used here. It is the natural first test of the general recurrence.

## First missing arrow

For nonorthogonal rational angles, compute a first nonzero resonant
operator with genuinely geometric coefficients and obtain a checkable
restriction on its periodic kernel for every possible leading degree.
Even success at this step would still leave the actual prescribed source
for geometries satisfying every such condition. Full hidden components
remain in the original one-sided fields throughout this interface.
