---
fact_id: aa913544e84338bb
problem_id: cb-uniqueness-20261010t153933z
author: stage11a
predecessors: [49bf9327e2f93d1d, 5c672a0e2a039ba2]
glossary_introduces: {}
external_refs: []
---

## statement
# Full third transport and finite classification of the periodic formal kernel

Stage11 author A, controlled round02. Execution backend: PHAROS.
AUTHOR_UNVERIFIED; prepared as one whole review object. The only accepted
mathematical predecessors are 49bf9327e2f93d1d and 5c672a0e2a039ba2.

Fix k>0 and d in S^2 before choosing two nonempty bounded open obstacles
D_1,D_2 in R^3. Each material is path connected, each complete boundary
Gamma_i is connected, compact, embedded, one-sided and C-infinity, and
each own exterior G_i=R^3 minus closure(D_i) is connected. Let
p(x)=exp(ik d dot x) with coefficient one. The actual fields U_i=p+s_i
satisfy (Delta+k^2)U_i=0 in G_i, zero trace on the whole Gamma_i, and
s_i outgoing. Their complete complex far fields use

    s_i(R omega)=exp(ikR)F_i(omega)/(4pi R)+O(R^(-2)), omega in S^2.

Let E be the unbounded component of G_1 intersect G_2. Suppose
Gamma_1 intersect Gamma_2 intersect boundary(E) contains a smooth
embedded closed curve gamma. Its material-to-own-fluid normals nu_1,nu_2
are orthogonal on this curve. Fix a marked origin and the arclength
s in R/(L Z), L>0, oriented by T=gamma'=nu_1 cross nu_2. Put
e_1=nu_2, e_2=nu_1 and define real smooth periodic functions x,y,tau by

    T'=x e_1+y e_2,
    e_1'=-x T+tau e_2,   e_2'=-y T-tau e_1.

Assume tau is nowhere zero. In the tube
Phi(s,X,Y)=gamma(s)+X e_1(s)+Y e_2(s), the original walls are

    Gamma_1: (X,Y)=(t,f_1(s,t)),
    Gamma_2: (X,Y)=(-f_2(s,t),t),

where f_i(s,0)=partial_t f_i(s,0)=0 and f_i are real smooth periodic
functions. All their coefficients f_(i,a)=[t^a]f_i, a>=2, are retained,
with factorial denominators included. Put

    a=f_(1,2), e=f_(2,2), delta=f_(1,3)+f_(2,3),
    psi(s)=integral_0^s delta/tau,   psi(L)=0,   w=exp(2 psi),
    h_j=sqrt(|tau(0)|/|tau(s)|) exp(-(j+1)psi),
    c_j=j(j+2)tau/(j+1),
    L_j u=c_j (u'-(h_j'/h_j)u)
          =j(j+2)/(j+1)[tau u'+(tau'/2+(j+1)delta)u],

where j in the last three expressions is a positive even integer.
Every h_j is positive, smooth, periodic and h_j(0)=1.
Primes denote s derivatives. Define for every integer l>=0

    H_l=Im(X+iY)^l, C_l=Re(X+iY)^l,
    rho=xX+yY, K_c=x^2+y^2,
    J_rot=-Y partial_X+X partial_Y, D=partial_s-tau J_rot,
    beta=D rho, D beta=D(beta).

The real positive conjugation W=(1-rho)^(1/2)U gives the exact finite-jet
operator

    Lcal=Delta_perp+D((1-rho)^(-2)D)+k^2
         +K_c/[4(1-rho)^2]+(D beta)/[2(1-rho)^3]
         +5 beta^2/[4(1-rho)^4].                         (S1)

All operator products act on the entire expression to their right.
The part raising transverse degree by a nonnegative integer q is

    Q_q=(q+1)rho^q D^2+q(q+1)rho^(q-1)beta D
        +(q+1)K_c rho^q/4+q(q+1)rho^(q-1)(D beta)/4
        +5q(q-1)(q+1)rho^(q-2)beta^2/24+k^2 1_(q=0).     (S2)

Zero-prefactor terms are omitted before powers are taken. A formal
tower means W=sum_(l>=0)W_l, each W_l a real homogeneous polynomial
of degree l in X,Y with smooth periodic coefficients in s. Let J be
the real vector space of towers satisfying Lcal W=0 and both original
wall substitutions W(s,t,f_1(s,t))=W(s,-f_2(s,t),t)=0 coefficient by
coefficient. No convergence or physical realizability belongs to this
definition. Let Delta_perp=partial_X^2+partial_Y^2.

The following prescriptions define every scalar in the theorem. They
are also usable on the marked interval [0,L] without imposing endpoint
matching. Set zeta=X+iY and zetabar=X-iY, and define the real
harmonic-free inverse on a homogeneous polynomial by

    I(sum F_ab zeta^a zetabar^b)
       =sum F_ab zeta^(a+1)zetabar^(b+1)/[4(a+1)(b+1)].    (S3)

Here a,b are nonnegative integer exponents and complex-conjugate
coefficients are paired for real polynomials. Define ray vectors
v_1=(1,0), v_2=(0,1), w_1=(0,1), w_2=(-1,0). Given lower sections,
the degree-l source, lower-wall shifts and provisional polynomial are

    F_l=-sum_(q=0)^(l-2) Q_q W_(l-2-q),
    S_(i,l)=[t^l]sum_(v<l) W_v(s,t v_i+f_i(s,t)w_i),
    W_l^0=I(F_l)+[-S_(1,l)-I(F_l)(v_1)]C_l.              (S4)

An empty source sum is zero. At odd l add the unique H_l coefficient
making the second ray value -S_(2,l). At even l define sigma_l=(-1)^(l/2)
and the raw compatibility

    R_l=integral_0^(pi/2)sin(l theta)F_l(s,cos theta,sin theta)dtheta
                      +l[S_(1,l)-sigma_l S_(2,l)].       (S5)

It is necessary and sufficient for the two prescribed ray values; the
additional H_l coefficient remains free. In (S4), v in the sum is a
degree index, not either ray vector.

For a positive even origin n, set W_l=0 for l<n and W_n=h_n H_n.
Apply (S4) successively to all degrees needed in the following passes,
with the listed even harmonic coefficients and unique odd coefficients.
Every rebuild uses the full source and both full lower-wall sums.

* Pass 1: the degree n+2 additional H_(n+2) coefficient is zero.
  Construct through n+3 and set

      E_n^(1)=R_(n+4)/[(n+4)h_n],
      O_n^(1)=(n+3)/(n+2) integral_0^L (w/tau)E_n^(1).

  Assume the double-degenerate condition

      O_j^(1)=0 for every positive even j.                (D0)

  With tau!=0 and psi(L)=0 already stipulated, this is exactly the
  accepted D0 of fact 49bf9327e2f93d1d: by 5c672a0e2a039ba2,
  O_j^(1)/[j(j+3)/(j+2)] equals J_5+Z+K_new/[2(j+1)(j+3)],
  so vanishing at even j=2 and 4 already implies the displayed condition.
  The symbols J_5,Z,K_new occur here only to identify that predecessor's
  notation; (S1)--(S5) and (D0) are the independent definition used here.
  For C in R retain the entire function

      z_n(C)=h_(n+2)[C-(n+3)/(n+2)
                          integral_0^s(w/tau)E_n^(1)].     (S6)

* Pass 2: prescribe the degree n+2 harmonic as z_n(C) and the degree
  n+4 harmonic as zero. Rebuild through n+5 and set

      E_n^(2)(C)=R_(n+6)/[(n+6)h_n],
      O_n^(2)(C)=(n+5)/(n+4)integral_0^L(w^2/tau)E_n^(2)(C).

  On D0 this period is independent of C by the cited accepted fact.
  Write D_n=O_n^(2)(0). The same fact proves the existence of a unique
  real polynomial P of degree at most eight satisfying

      D_n=n(n+5)/(n+4) * P(n)/[(n+1)(n+3)(n+5)]           (S7)

  at every positive even n. This fixes P without choosing a root-finding
  procedure. Define the entire interval function, for C,C4 in R,

      y_n(C,C4)=h_(n+4)[C4-(n+5)/(n+4)
                        integral_0^s(w^2/tau)E_n^(2)(C)]. (S8)

* Pass 3: prescribe the degree n+2 harmonic as z_n(C), the degree n+4
  harmonic as y_n(C,C4), and the degree n+6 harmonic as zero. Rebuild
  every section through n+7. Define

      E_n^(3)(C,C4)=R_(n+8)/[(n+8)h_n],
      O_n^(3)(C,C4)=(n+7)/(n+6)
                        integral_0^L(w^3/tau)E_n^(3)(C,C4),
      K_n=O_n^(3)(0,0).                                  (S9)

These definitions give finite formulas even when an interval primitive
is nonperiodic. At P(n)=0 all three passes have smooth periodic lower
coefficients. To exhibit the third row explicitly, on the unit circle
write G_8=F_(n+8)/h_n with cosine coefficients G^c_(8,q) at frequency
n+q and let U_(1,8)=S_(1,n+8)/h_n,
U_(2,8)=S_(2,n+8)/(sigma_n h_n). Then its full raw formulas are

    F_(n+8)=-Q_0 W_(n+6)-Q_1 W_(n+5)-Q_2 W_(n+4)
            -Q_3 W_(n+3)-Q_4 W_(n+2)-Q_5 W_(n+1)-Q_6 W_n,
    E_n^(3)=U_(1,8)-U_(2,8)
          +G^c_(8,-6)/[14(n+1)]+G^c_(8,-2)/[10(n+3)]
          +G^c_(8,2)/[6(n+5)]+G^c_(8,6)/[2(n+7)].        (S10)

Coincident signed modes are added as polynomials, and a zero sine mode
is zero. All full polynomials at those degrees occur; (S10) is not an
angular truncation. The binomial wall sums and each Q_0,...,Q_6 are
given explicitly in the proof as well as by (S2)--(S4).

For the all-degree construction start W0=W1=0. At each even degree l>=2,
temporarily add an unknown B_l(s)H_l to W_l^0, determine its entire next
odd response, and form R_(l+2). Let R_(l+2)^0 denote that residual with
B_l=0. Define, with a real scalar b_l,

    Pi_l=integral_0^L R_(l+2)^0/(c_l h_l),
    B_l=h_l[b_l-integral_0^s R_(l+2)^0/(c_l h_l)].         (S11)

Rebuild W_l and W_(l+1) with this B_l before advancing. This defines a
formal interval tower from any full real scalar sequence (b_2,b_4,...).
No interval column is called periodic until its period equations hold.
For even i<j let A_(j,i) be Pi_(j+4) in the interval column with b_i=1
and all other constants zero. Only finitely many sections through
terminal degree j+6 enter this number.

If P is not identically zero, let its complete positive even root set be
A_P={n_1<...<n_r}, with 0<=r<=8. Construct a real r by r matrix M as
follows. Process even j from 2 through n_r. Maintain all lower sections
and all pending constants, and apply the scalar equations

    D_j b_j+sum_(i<j; i even) A_(j,i)b_i=0.              (S12)

At a non-root replace b_j in every descendant by
-D_j^(-1)sum_(i<j)A_(j,i)b_i. At a root j=n_a keep b_j=lambda_a,
and retain the remaining equation on earlier lambda's as row a of M.
Retain zero rows. For r=0 define M as the empty matrix on R^0.
This is a finite construction conditional on the specified exact root
set; it makes no claim of an effective finite procedure deciding zeros
of arbitrary black-box smooth functions.

**Theorem (one whole candidate).** Under the preceding hypotheses:

1. The raw third residual is (n+8)h_n E_n^(3). Adding
   v_n H_(n+6), together with its entire degree n+7 response
   -(n+6)v_n[a C_(n+7)+e H_(n+7)], gives precisely

       L_(n+6)v_n+(n+8)h_n E_n^(3)(C,C4)=0,
       v_n=h_(n+6)[C6-(n+7)/(n+6)
                        integral_0^s(w^3/tau)E_n^(3)],    (S13)

   with C6 any real scalar. At P(n)=0 this function is smooth periodic
   exactly when O_n^(3)(C,C4)=0. For every eta in R the complete
   propagated differences obey

       y_n(C+eta,C4)-y_n(C,C4)=eta z_(n+2)(0),
       O_n^(3)(C+eta,C4)-O_n^(3)(C,C4)=eta D_(n+2),
       O_n^(3)(C,C4+eta)-O_n^(3)(C,C4)=eta O_(n+4)^(1)=0. (S14)

   These are identities for the marked-interval prescriptions; their
   periodic uses require the stated completed lower periods. In
   particular, when P(n)=P(n+2)=0 the full third obstruction K_n is
   independent of both old constants. Put

       J9=integral_0^L(w^3/tau)(f_(1,9)-f_(2,9)),
       B_n^(3)=integral_0^L(w^3/tau)
          [E_n^(3)(0,0)|_(f_(1,9)=f_(2,9)=0)]/n.

   The restriction means coefficient extraction in the formula, not
   a change of the original obstacles. Then

       K_n=n(n+7)/(n+6)[J9+B_n^(3)],

   and the complete eighth-wall part of B_n^(3) is
   6 integral_0^L(w^3/tau)[e f_(1,8)+a f_(2,8)]. Every other term is
   included in (S2)--(S10); no remainder is suppressed.

2. In the entire interval construction the residual dependence on B_l
   is L_l B_l, so (S11) solves it pointwise. Pi2=Pi4=0 on D0, and
   for every even j>=2 its next delayed period is exactly (S12):

       Pi_(j+4)=D_j b_j+sum_(i<j; i even)A_(j,i)b_i.      (S15)

   There is no b_(j+2) or b_(j+4) term. This identity holds on the
   interval parameter space, including columns not individually
   periodic. It retains all forced intervening sections and their
   s derivatives. Its non-root substitution divides only by a nonzero
   D_j, never by a resonant diagonal.

3. For P not identically zero, M is strictly lower triangular and the
   map taking a formal periodic tower to (b_(n_1),...,b_(n_r)) is a
   real linear isomorphism

                        J  ->  ker M.                   (S16)

   Hence dim_R J=r-rank M. The empty-root case gives J={0}.
   M uses only the finite operations (S2)--(S12) through terminal
   degree n_r+6, when r>0. Every vector of ker M has a unique formal
   extension through all later degrees: each later D_j is nonzero
   and determines its pending b_j without a new condition on the
   root parameters. After the row at degree j+6, coefficients through
   j+1 are stabilized. All derivatives at 0,L match because each
   completed lower forcing is itself smooth periodic. This is a
   statement about formal towers; it supplies no convergence estimate.

4. Suppose n<m are the only roots in [n,m], and lower constants vanish.
   For intermediate even j set

       t_n=1, t_j=-D_j^(-1)sum_(n<=i<j)A_(j,i)t_i,
       Gamma_(n,m)=sum_(n<=i<m)A_(m,i)t_i.                (S17)

   Equivalently, with j_0=n,

       Gamma_(n,m)=A_(m,n)
        +sum_(ell=1)^((m-n)/2-1)(-1)^ell
          sum_(n<j_1<...<j_ell<m; all even)
          A_(m,j_ell) product_(v=1)^ell A_(j_v,j_(v-1))
                         /product_(v=1)^ell D_(j_v).     (S18)

   For adjacent roots Gamma_(n,n+2)=K_n. This is the complete
   reduced coupling, including the forced non-root columns. If the
   entire root set is {n,m}, M has just this one possibly nonzero
   entry. If it vanishes, dim_R J=2 and no later non-root period
   reduces that formal dimension.

5. For the original pair, far-field equality implies that the actual
   real phase space span_R{Re U_1,Im U_1} maps injectively into J and
   has real dimension two. Thus, when P is not identically zero,

       r-rank M<=1  =>  F_1 is not identical to F_2.       (S19)

   In particular (S19) excludes a pair whose complete root set is
   {n,m} and whose Gamma_(n,m) is nonzero, including the adjacent
   test K_n!=0. The rank condition is an additional exact geometric
   test. It is not asserted to follow from equal data, D0, or P!=0.

If P is identically zero, assertions 1--2 still hold, with D_j=0 at
every even j. There is no last root and assertions 3--5 about the
finite matrix do not apply. No rank, geometric nonvanishing, analytic
boundary, factorial derivative bound, hidden-fluid equality, extension
of the physical PDE through material, or general CB uniqueness is
asserted. All physical fields and complete sources belong to the
original own exteriors and the prescribed single unit plane.

## proof
# Complete third row and delayed elimination of origin constants

Stage11 author A, round02. Execution backend: PHAROS.
**AUTHOR_UNVERIFIED.** No part of the new result below has a new fact_id.
The only accepted mathematical inputs are facts 49bf9327e2f93d1d and
5c672a0e2a039ba2, at their printed scopes. This is one whole candidate,
not a collection of asserted intermediate facts. Its standalone statement is
STATEMENT.md in this same directory. No external result or computation is a
premise. Sections 6--7 below include the full interval construction and the
explicit delayed stabilization proof; the preceding round is not a premise.

Classification: NEW_IDENTITY and NECESSARY_CONSTRAINT; a
SCOPED_PAIR_EXCLUSION follows under the explicit nonzero test below.
No unconditional general CB theorem is claimed.

## 1. Geometry, notation, and the accepted entrance

Let D1,D2 be nonempty bounded open subsets of R^3, with path-connected
material, connected complete compact embedded one-sided smooth boundaries
Gamma_j, and connected own exteriors G_j=R^3 minus closure(D_j).
Fix k>0 and a unit vector d before choosing either obstacle.
Let U_j=p+s_j be the actual sound-soft fields for the same
coefficient-one plane p(x)=exp(ik d dot x): they solve
(Delta+k^2)U_j=0 in G_j, vanish on the entire Gamma_j, and s_j
are outgoing. Their far fields use
s_j(R omega)=exp(ikR)F_j(omega)/(4pi R)+O(R^(-2)).
Let E be the unbounded component of G1 intersect G2.
Assume Gamma1 intersect Gamma2 intersect boundary(E) contains a smooth
embedded closed curve gamma with orthogonal material-to-fluid normals
nu1,nu2. Orient its arclength by T=gamma'=nu1 cross nu2 and set
e1=nu2, e2=nu1.
Use its arclength s modulo L, frame (T,e1,e2), real curvature functions
x(s),y(s), and nowhere-zero real twist tau(s):

  T'=x e1+y e2, e1'=-x T+tau e2, e2'=-y T-tau e1.

The original walls in the tube gamma(s)+X e1+Y e2 are

  wall 1: (X,Y)=(t,f1(s,t)),
  wall 2: (X,Y)=(-f2(s,t),t).

Write f_(i,r)=[t^r]f_i, with factorials included. Here r>=2,
a=f_(1,2), e=f_(2,2), b=f_(1,3), f=f_(2,3), and delta=b+f.
Every coefficient used below is an actual smooth periodic wall
coefficient. The third row uses all orders through nine.

Put psi(s)=integral_0^s delta/tau, assume psi(L)=0, and define

  w=exp(2 psi),
  h_j=sqrt(|tau(0)|/|tau(s)|) exp(-(j+1)psi),
  ell_j=h_j'/h_j,
  c_j=j(j+2)tau/(j+1),
  L_j u=c_j [u'-(h_j'/h_j)u]
       =j(j+2)/(j+1)[tau u'+(tau'/2+(j+1)delta)u].

Only positive even j occur in these transports. Thus h_j(0)=1,
h_j is positive periodic, and h_j/h_(j+2r)=w^r.
For a transverse degree j define H_j=Im(X+iY)^j and
C_j=Re(X+iY)^j; H_0=0.

Assume the accepted D0 layer of 49bf9327e2f93d1d. In this derivation
it can be defined without additional scalar notation by

  O_j^(1)=0 for every positive even j,                         (1)

where O_j^(1) is defined from the full first row in Section 3 below.
Together with the already stated nowhere-zero tau and psi(L)=0,
(1) is equivalent to the two scalar D0 equalities in that fact:
the formula in 5c672a0e2a039ba2 has a constant term plus a fixed
scalar divided by 2(j+1)(j+3), and two distinct positive even values
already force both scalars to vanish. We use its displayed
normalization, not only a zero set. Fact 49bf9327e2f93d1d supplies
the second period O_j^(2) and a real polynomial P, degree at most eight,
with

  O_j^(2)=j(j+5)/(j+4) * P(j)/[(j+1)(j+3)(j+5)].             (2)

In particular O_j^(2)=0 iff P(j)=0. P is assumed nonzero for the
elimination conclusion. Its identically-zero case is separated below.

The new algebra uses only finite jets of the conjugated field
W=(1-xX-yY)^(1/2)U. This real unit preserves both wall zeros.
Actual common-field jets enter this formal system only on the exposed
common-fluid sector, as in the accepted facts. No PDE is continued
through material, and no equality in hidden fluid is used.

## 2. Complete finite operators and both wall sums

Set rho=xX+yY, Kc=x^2+y^2, Jrot=-Y partial_X+X partial_Y,
D=partial_s-tau Jrot, beta=D rho, and Dbeta=D beta. The exact accepted
conjugated operator is

  Delta_perp + D((1-rho)^(-2)D) + k^2
      + Kc/[4(1-rho)^2] + Dbeta/[2(1-rho)^3]
      + 5 beta^2/[4(1-rho)^4].

Its transverse raising-degree a part, for every integer a>=0, is

  Q_a=(a+1)rho^a D^2+a(a+1)rho^(a-1)beta D
      +(a+1)Kc rho^a/4+a(a+1)rho^(a-1)Dbeta/4
      +5a(a-1)(a+1)rho^(a-2)beta^2/24+k^2 1_(a=0).        (3)

Terms with zero prefactors are omitted before powers are read.
Every derivative acts on the entire expression to its right.
In particular the two newly needed terms are

  Q5=6rho^5 D^2+30rho^4 beta D+(3/2)Kc rho^5
       +(15/2)rho^4 Dbeta+25rho^3 beta^2,
  Q6=7rho^6 D^2+42rho^5 beta D+(7/4)Kc rho^6
       +(21/2)rho^5 Dbeta+(175/4)rho^4 beta^2.

Together with (3) for a=0,...,4 these are all Q0--Q6.
Expansion of (1-rho)^(-2), (1-rho)^(-3), and (1-rho)^(-4)
proves (3) at all a; it is not extrapolated from numerical samples.

Fix a positive even origin n. A normalized degree n+j section is
represented on the unit transverse circle by the real array V_j:

  sum_q [c_(j,q) cos((n+q)theta)+s_(j,q) sin((n+q)theta)].

The actual section is h_n times its homogeneous extension of degree n+j.
For j=0 only q=0 occurs and V0=(0,1). For j=1 only q=1 occurs.
For j>=2 the offsets are 2-j,4-j,...,j. Missing entries are zero.
Coincident signed modes are added as polynomials; a zero sine is zero.
Define

  T_q(c,s)=(c'+ell_n c-tau(n+q)s,
            s'+ell_n s+tau(n+q)c).

Multiplication by uX+vY is the map M(u,v) taking (c,s) at q to

  q+1: ((u c-v s)/2,(v c+u s)/2),
  q-1: ((u c+v s)/2,(-v c+u s)/2).

Let xi1=x'-tau y, xi2=y'+tau x,
eta1=xi1'-tau xi2, eta2=xi2'+tau xi1.
The array operator Qhat_a is exactly (3) with
rho replaced by M(x,y), beta by M(xi1,xi2), Dbeta by M(eta1,eta2),
and D by T. The order in (3) is retained. In particular T^2 acts
on all old primitive functions, their coefficients, ell_n and tau.

Here are finite formulas for the two complete lower-wall shifts.
For j<k, 1<=h<=k-j, put

  D_(j,q,h)(n)=sum_(v=0)^h (-1)^(h-v)
       binom(n+(j+q)/2,v) binom((j-q)/2,h-v),
  A_(i,m,h)=sum_(a1+...+ah=m; each a_l>=1)
                          product_l f_(i,a_l+1).

Binomial coefficients have their falling-factorial meaning. Empty
composition sums are zero. Then

  U_(1,k)=sum_(j=0)^(k-1) sum_q sum_(h=1)^(k-j)
       A_(1,k-j,h) D_(j,q,h)
       [cos(h pi/2)c_(j,q)+sin(h pi/2)s_(j,q)],
  U_(2,k)=sum_(j=0)^(k-1) sum_q sum_(h=1)^(k-j)
       A_(2,k-j,h) D_(j,q,h)
       [cos((q+h)pi/2)c_(j,q)+sin((q+h)pi/2)s_(j,q)].        (4)

The actual lower shifts are h_n U_(1,k) and sigma_n h_n U_(2,k),
where sigma_n=(-1)^(n/2). Formula (4), for every k<=8, includes
both walls through nine and every degree j<k.

At a stage with specified free even sine amplitudes, construct arrays
successively by

  G_j=-sum_(a=0)^(j-2) Qhat_a V_(j-2-a),
  (p^c_(j,q),p^s_(j,q))=(G^c_(j,q),G^s_(j,q))
                                  /[(j-q)(2n+j+q)]       (q<j),
  c_(j,j)=-U_(1,j)-sum_(q<j) p^c_(j,q),
  s_(j,j)=-sin(j pi/2)
                 [U_(2,j)+sum_(q<j)sin(q pi/2)p^s_(j,q)]  (j odd).   (5)

For j=1 the source and particular lists are empty. Even s_(j,j)
are prescribed in the next section. The allowed particular offsets
are 2-j,...,j-2. All denominators in (5) are positive for n>=2.
These are not angular truncations: these are the complete polynomials
at the specified transverse degree.

For verification, a mode at relative degree j and offset q has complex
exponents A=n+(j+q)/2, B=(j-q)/2. Its Laplacian inverse multiplier is
4AB=(j-q)(2n+j+q). At wall 1 its factor is
(1+iu)^A(1-iu)^B; at wall 2 the factor has the extra multiplier
sigma_n i^q. Expanding in u=f_i/t proves (4).
The two ray values prove (5). Both exponents are nonnegative, including
the coincident/negative-frequency tags when n=2.

## 3. The three passes, with the complete old forced functions

The following three finite passes define every lower term before the
new period is stated. Rebuilding a section always means recomputing
both its source and all lower-wall shifts by (3)--(5).

Pass 1: construct V0,...,V3 with s_(2,2)=0, and set

  G4=-Qhat0 V2-Qhat1 V1-Qhat2 V0,
  E_n^(1)=U_(1,4)-U_(2,4)
           +G_(4,-2)^c/[6(n+1)]+G_(4,2)^c/[2(n+3)],
  O_n^(1)=(n+3)/(n+2) integral_0^L (w/tau) E_n^(1).       (6)

The whole forced degree n+2 coefficient is

  z_n(C)=h_(n+2)[C-(n+3)/(n+2)
                         integral_0^s (w/tau)E_n^(1)].     (7)

Accepted 5c gives E_n^(1)=n F_n, where its complete local F_n
is the one in its proof, not a primitive reconstructed from its period.
Thus (7) is exactly the accepted z_n=h_n Z_n(C) of 49bf, including
the I0, IR, DeltaLambda and DeltaV terms. Formula (6) is also an
independent finite prescription for all those lower/source terms.
On D0 (7) is periodic for every real constant C.

Pass 2: rebuild V0,...,V5 with

  s_(2,2)=z_n(C)/h_n, s_(4,4)=0,

and set

  G6=-Qhat0 V4-Qhat1 V3-Qhat2 V2-Qhat3 V1-Qhat4 V0,
  E_n^(2)(C)=U_(1,6)+U_(2,6)
       +G_(6,-4)^c/[10(n+1)]+G_(6,0)^c/[6(n+3)]
       +G_(6,4)^c/[2(n+5)],
  O_n^(2)(C)=(n+5)/(n+4) integral_0^L (w^2/tau)E_n^(2)(C). (8)

These are exactly E_n(C) and Theta_n(C) of accepted 49bf.
On D0 the period is independent of C. Assume henceforth P(n)=0,
so it is zero. The complete next forced function is

  y_n(C,C4)=h_(n+4)[C4-(n+5)/(n+4)
                        integral_0^s (w^2/tau)E_n^(2)(C)]. (9)

It is smooth periodic for all constants C,C4.

Pass 3: rebuild V0,...,V7 with

  s_(2,2)=z_n(C)/h_n, s_(4,4)=y_n(C,C4)/h_n, s_(6,6)=0. (10)

In particular the entire V5 is recomputed after (9), and V6,V7
contain every forced descendant of both z_n and y_n. Their derivatives
are not replaced by homogeneous transports. The final source and scalar
are

  G8=-Qhat0 V6-Qhat1 V5-Qhat2 V4-Qhat3 V3
                        -Qhat4 V2-Qhat5 V1-Qhat6 V0,
  E_n^(3)(C,C4)=U_(1,8)-U_(2,8)
       +G_(8,-6)^c/[14(n+1)]+G_(8,-2)^c/[10(n+3)]
       +G_(8,2)^c/[6(n+5)]+G_(8,6)^c/[2(n+7)].           (11)

All symbols on the right of (11) are determined by finite scalar
operations in (3)--(10), derivatives and the explicit primitives
(7),(9). There is no unspecified remainder or unresolved function.
Define

  O_n^(3)(C,C4)=(n+7)/(n+6)
                        integral_0^L (w^3/tau)E_n^(3)(C,C4). (12)

## 4. Exact residual, transport, and both constant responses

For even r and any homogeneous polynomial Q of degree r,
integration by parts on the quadrant gives

  integral_0^(pi/2) sin(r theta)Delta_perp Q
                  =r[Q(1,0)-sigma_r Q(0,1)].

The cosine projection for m of the same parity, |m|<=r-2, is
2r/(r^2-m^2) when r-m is 2 modulo 4, and zero when r-m is
0 modulo 4. All sine projections are zero. For r=n+8 this selects
q=-6,-2,2,6, with exactly the four coefficients in (11) after
division by r. Since sigma_(n+8)=sigma_n, the wall sign is a
difference. This proves that the complete raw residual is

  R_n^(3)=(n+8)h_n E_n^(3).                              (13)

This compatibility is sufficient for the two polynomial ray values
as well: the inverse in (5) fixes the particular, the cosine harmonic
fixes the first ray, and the displayed identity fixes the second.
There remains a free sine harmonic.

Add v_n(s)H_(n+6) to the degree n+6 section. Its whole degree n+7
response is

  -(n+6)v_n[a C_(n+7)+e H_(n+7)].

The only new final PDE source is -Q0(v_n H_(n+6)).
For general even j the cosine coefficient of -Q0(v H_j) is
j(2tau v'+tau'v). Its projection at degree j+2 multiplies by
(j+2)/[2(j+1)]. The combined two wall shifts contribute
j(j+2)delta v; the terms quadratic in a,e cancel between the walls.
Their sum is L_j v, with exactly the coefficient c_j of Section 1.
Thus the complete third transport, including the odd response, is

  L_(n+6)v_n+(n+8)h_n E_n^(3)=0.                         (14)

Its full solution is

  v_n=h_(n+6)[C6-(n+7)/(n+6)
                       integral_0^s (w^3/tau)E_n^(3)].

It is periodic iff (12) vanishes; C6 remains arbitrary at this row.
The factor in (12) follows from division of (13) by
c_(n+6)h_(n+6). It is not chosen to fit a proposed variation.

Now change C to C+eta, keeping C4 fixed. Set m=n+2.
The difference begins with eta h_m H_m and its complete odd response
-eta m h_m[a C_(m+1)+e H_(m+1)]. Before restoring y_n, the
degree m+2 sine coordinate is zero. The common transverse inverse
and the first ray fix its particular and cosine harmonic, and odd
uniqueness fixes degree m+3. Therefore the entire Pass-2 difference
is the first-row chain for origin m. Pointwise,

  Delta_C E_n^(2)=eta w^(-1) E_m^(1).                    (15)

This is a raw-residual identity, not just the already accepted zero
period. Substitution into (9), with zero difference of initial C4,
gives

  Delta_C y_n
    =-eta h_(m+2)(m+3)/(m+2) integral_0^s(w/tau)E_m^(1)
    =eta z_m(0).                                        (16)

Consequently the Pass-3 differences in degrees m,...,m+5 are,
respectively, eta times the complete second-row sections for origin m:
its leading section, first odd response, second section INCLUDING
z_m(0), third section INCLUDING its response, fourth section with
free sine coordinate zero, and its full fifth section.
This follows successively from the identical sources, the same
harmonic-free inverse, both ray values, and the stated even coordinate.
No old function has been deleted. In particular

  Delta_C E_n^(3)=eta w^(-1)E_(n+2)^(2)(0).              (17)

For a change C4 to C4+eta, the difference starts at m=n+4
as eta h_m H_m. Degrees m+1,m+2,m+3 are precisely its
complete first-row chain, since the degree n+6 free sine is zero.
The same reasoning gives

  Delta_C4 E_n^(3)=eta w^(-2)E_(n+4)^(1).                (18)

Multiplying (17),(18) by the weight in (12) proves the exact laws

  O_n^(3)(C+eta,C4)-O_n^(3)(C,C4)=eta O_(n+2)^(2),
  O_n^(3)(C,C4+eta)-O_n^(3)(C,C4)=eta O_(n+4)^(1)=0.   (19)

For the first line, (n+7)/(n+6)=(m+5)/(m+4) at m=n+2;
for the second it equals (m+3)/(m+2) at m=n+4.
Equivalently both shifted raw residuals have the same denominator
c_(n+6)h_(n+6). There is no missing normalization ratio.

A different legal periodic particular changes the representation by
a periodic sine harmonic together with its entire odd response.
At the last free degree its raw change is L_(n+6)chi, whose
normalized period is integral(chi/h_(n+6))'=0. At the two earlier
degrees it changes the constants or their forced representatives,
which are covered by (15)--(19). On the adjacent-root layer these
periods are unchanged. The canonical formulas above avoid any
representative ambiguity when computing the test.

## 5. The actual adjacent-root test and its limitation

Suppose P(n)=P(n+2)=0. On D0, (19) proves that

  K_n := O_n^(3)(0,0)                                   (20)

is independent of both old constants. Every actual real projection
whose first degree is n must satisfy K_n=0, because its actual
periodic degree n+6 coefficient solves (14).
All its lower sections are described by (7),(9) for some C,C4,
after dividing by its nonzero real leading scalar. This division
normalizes a necessary calculation, not the physical incident wave.

Thus the fully specified finite condition K_n!=0 deletes origin n.
If the entire positive even root set of P is exactly {n,n+2},
an original equal-data pair is impossible: the accepted actual-field
entrance requires two distinct finite real origins, and (2) forces both
to be in this set. Eliminating n leaves at most one.
With additional roots (20) only deletes this particular lower origin;
it does not by itself exclude the pair.

The first unpaid arrow for an unconditional result is

  D0 and the two root equations  --->  K_n!=0.

No argument here pays that arrow.

For a transparent geometric form define

  J9=integral_0^L(w^3/tau)(f_(1,9)-f_(2,9)),
  B_n^(3)=integral_0^L(w^3/tau)
       [E_n^(3)(0,0)|_(f_(1,9)=f_(2,9)=0)]/n.

The restriction means extraction of lower-jet terms from (11), not
altering the given obstacles. The exact formula is

  K_n = n(n+7)/(n+6) [J9+B_n^(3)].                       (21)

Only the first displacement of h_n H_n contains a ninth coefficient;
the derivatives at both normalized rays equal n. The final wall
difference in (11) therefore gives n(f_(1,9)-f_(2,9)).
Everything else, including both full old primitives, is in B_n^(3).

The complete eighth-wall part of B_n^(3) is

  6 integral_0^L(w^3/tau)
                    [e f_(1,8)+a f_(2,8)].              (22)

Indeed those coefficients enter degree n+7 as
n h_n[-f_(1,8)C_(n+7)+f_(2,8)H_(n+7)].
Its final quadratic shifts give
n(n+7)[e f_(1,8)+a f_(2,8)] after division by h_n.
The first shifts of the complete degree n+1 section give
-n(n+1)[e f_(1,8)+a f_(2,8)].
All other candidate eighth-wall contributions vanish because the
second derivative of H_n at each ray is zero. Neither the final
bulk source nor either old primitive contains an eighth coefficient.
Subtracting the two displayed contributions gives (22).

Equations (3)--(12), not the top coefficient by itself, define
the finite test. We make no assertion that (21) is nonzero for the
given pair, or that a geometric perturbation preserves equal data.

If P(n)=0 but P(n+2)!=0, (19) instead says exactly

  O_n^(3)(C,C4)=K_n+C O_(n+2)^(2).

Here the third row fixes the older constant
C=-K_n/O_(n+2)^(2), for every C4. It does not delete origin n.

## 6. Exact recursion between nonadjacent origins

This section describes the all-degree algebra that the complete third
row reveals. It constructs the required constraints; finite dimension
alone is not used to assert a matrix or its computability.

Use the unnormalized complex variables zeta=X+iY, zetabar=X-iY.
For a homogeneous source F=sum F_ab zeta^a zetabar^b, define

  I(F)=sum F_ab zeta^(a+1)zetabar^(b+1)/[4(a+1)(b+1)].   (23)

This is a real, harmonic-free right inverse of Delta_perp when F is
real. It is identical to (5) on the actual polynomials, including
coincident tags. Start with W0=W1=0.
Given lower sections, at degree d define

  F_d=-sum_(a=0)^(d-2) Q_a W_(d-2-a),
  S_(i,d)=[t^d]sum_(l<d)W_l(t v_i+f_i(t)w_i),
  W_d^0=I(F_d)+[-S_(1,d)-I(F_d)(v1)]C_d,

where v1=(1,0),v2=(0,1),w1=(0,1),w2=(-1,0).
At odd d add the unique H_d coefficient making the second ray
equal -S_(2,d). At even d the compatibility is

  R_d=integral_0^(pi/2)sin(d theta)F_d
                             +d(S_(1,d)-sigma_d S_(2,d))=0. (24)

It is necessary and sufficient, and a free function B_d(s)H_d
remains. To determine that function, construct the full next odd
section as a function of B_d and form (24) at degree d+2.
Let R_(d+2)^0 denote that raw residual with B_d=0.
The proof of (14), valid at every even d, gives exactly

  L_d B_d+R_(d+2)^0=0,
  Pi_d=integral_0^L R_(d+2)^0/(c_d h_d),
  B_d=h_d[b_d-integral_0^s R_(d+2)^0/(c_d h_d)].          (25)

The constant b_d is retained. The entire function in (25), with all
its derivatives and both complete odd-wall responses, is propagated.
When all lower sections are periodic, its forcing is periodic, and
(25) is smooth periodic precisely when Pi_d=0.
For d=2 its forcing vanishes; for d=4 its period vanishes by D0.

Here is the precise scheduling of this construction. With W0=W1=0, at an
even degree d suppose all sections through d-1 have been constructed. Form
W_d^0 by (23) and the first-ray correction. Its second-ray condition was
the equation solved for B_(d-2) in the preceding even step (at d=2 both
ray values are zero). Temporarily append B_d H_d, solve the next odd
degree uniquely, and form the degree d+2 raw residual. Its dependence on
B_d is exactly L_d B_d. Define B_d by (25), using a new real scalar b_d,
and rebuild both W_d and W_(d+1) with this entire B_d. This finishes the
even step. The degree d+2 polynomial need not yet be built: its compatibility
has just been paid pointwise by the equation for B_d. This schedule defines
one and only one interval tower for each full sequence (b_2,b_4,...).
Each W_l depends only on b_i with i<=l and i even, and if l is odd the
bound improves to i<=l-1. Only finitely many constants enter each section.
All equations are linear in those constants. At d=2 the forcing is zero,
so B2=h2 b2. The degree 2 and 3 polynomials are valid also at this lowest
index; no transport with index zero and no division by zero is involved.

For an entirely specified matrix implementation, perform these primitives
on the marked interval [0,L] before imposing their scalar period equations.
This gives linear functions of all the currently present constants even
off the eventual constraint subspace. All pointwise PDE and wall equations
hold there, but periodicity is not claimed off that subspace. Retain each
root equation as a row rather than using it to choose noncanonical
extensions of later functionals. Once all preceding period equations
hold, all lower functions and their derivatives are periodic. The
forcing in the next (25) is then periodic, so Pi_d=0 gives not only
matching endpoint values but a smooth periodic solution, by its
first-order equation. This supplies the induction justifying the
interval implementation.

For even j>=2, the row Pi_(j+4), whose terminal degree is j+6,
has the following delayed triangular form on the parameter space
satisfying all preceding periods:

  Pi_(j+4)=O_j^(2)b_j+Lambda_j(b_2,b_4,...,b_(j-2)).     (26)

Here Lambda_j is the explicitly computed real linear functional
obtained by (23)--(25); it uses only finitely many Q_a, original wall
jets, derivatives, primitives and integrals. Equation (26) is not
being used to define a rank or assume independence.
With the interval implementation this is also an identity before
imposing the previous scalar constraints; periodicity is invoked only
when interpreting its vanishing as a periodic solvability condition.

Proof of (26): all equations and wall substitutions are linear in
the field coefficients. The period can involve constants only
through b_(j+2), because the degree j+4 free function is precisely
the unknown in (25). Changing b_(j+2) starts the origin j+2
first-row chain, with zero value of the next free sine coordinate.
Its normalized period change is O_(j+2)^(1)=0.
Changing b_j starts the origin j second-row chain. Its complete
degree j+2 forced response is z_j(0), as in (16);
the current degree j+4 free sine is omitted in the raw forcing.
Thus its exact normalized period change is O_j^(2).
Changing a b_i with i<j can have longer forced descendants, all
of which remain in Lambda_j. There are no other constants.
This proves (26), including its diagonal normalization.

Now process j=2,4,6,..., in order, maintaining a linear family
of lower states and the last unresolved constants. At every step (the two
startup periods Pi2 and Pi4 are already zero):

* If P(j)!=0, substitute
  b_j=-Lambda_j/O_j^(2) in ALL previously constructed sections
  and primitives. This imposes this period without imposing a
  new restriction on older parameters.
* If P(j)=0, retain b_j as an origin parameter, and impose the
  genuine compatibility Lambda_j=0 on the older parameters.
* Having imposed the period, use the complete periodic primitive
  (25) for degree j+4, retaining its new homogeneous constant.

At the end of the step indexed by j, b_j has been assigned either its
unique non-root expression in earlier parameters or its retained root
parameter. The other constants still pending in the constructed rows
are b_(j+2) and b_(j+4). They are not assigned zero. Period Pi_(j+4)
does not depend on them: its b_(j+2) coefficient is the first period,
zero on D0, and it is independent of its own b_(j+4). They will be dealt
with at the later steps with indices j+2 and j+4. The current assignment
to b_j is substituted into all of its already constructed descendants.

Substitution never deletes a forced inverse or a resonant constant.
It also does not disturb an earlier constraint: a constant starting
at j has no earlier raw contribution except its homogeneous leading
transport and the zero first period on D0. This is the exact
elimination recursion requested for arbitrary gaps.

For two consecutive surviving roots n<m, with no root between,
start with a unit origin n and carry every non-root elimination
at j=n+2,...,m-2. At the root j=m, the computed functional
Lambda_m on this reduced chain is a scalar Gamma_(n,m) times
its leading coefficient, plus terms from any still earlier roots.
When n is the first root there are no such earlier terms.
For m=n+2 no intermediate elimination occurs and

  Gamma_(n,n+2)=K_n.                                    (27)

For nonadjacent roots the replacements at all intermediate j are
essential: setting the intervening constants to zero changes
Gamma_(n,m) and is not allowed.

There is also a finite scalar path formula for that elimination.
For each even i, construct on [0,L] the column with b_i=1 and every
other constant zero, by (23)--(25), without imposing periodicity.
This is permitted only as a computational column; it is not declared
an actual or periodic solution. Let A_(j,i) for i<j be its value
of Pi_(j+4), and let D_j=O_j^(2). All these numbers are specified
by the finite rules (23)--(25) through degree j+6.
Equivalently A_(j,i) is minus the endpoint change of B_(j+4)/h_(j+4)
in that column. Linearity makes (26) equal

  D_j b_j+sum_(i<j)A_(j,i)b_i=0.                        (28)

Assume n<m are the only roots in [n,m], and all earlier parameters
are zero. For every intermediate even j define

  t_n=1,
  t_j=-D_j^(-1)sum_(n<=i<j)A_(j,i)t_i,
  Gamma_(n,m)=sum_(n<=i<m)A_(m,i)t_i.                    (29)

All intermediate D_j are nonzero; no resonant denominator is inverted.
Substitution in (29), or induction on m-n, gives the explicit expression

  Gamma_(n,m)=A_(m,n)
    +sum_(ell=1)^((m-n)/2-1) (-1)^ell
       sum_(n<j1<...<jell<m; all indices even)
       A_(m,jell) product_(v=1)^ell A_(j_v,j_(v-1))
                          /product_(v=1)^ell D_(j_v),   (30)

where j_0=n.

For ell=1 the numerator is A_(m,j1)A_(j1,n).
Each substitution contributes one factor -1/D_j, and the order
of intermediate indices is strictly increasing, which proves (30)
and its finite endpoint. For example,

  Gamma_(n,n+4)=A_(n+4,n)
     -A_(n+4,n+2)K_n/O_(n+2)^(2).

The coefficient A_(n+4,n+2) here is computed by the full interval
third-row chain for origin n+2. It need NOT be a periodic admissible
origin because P(n+2)!=0; using it as a homogeneous periodic mode
would be wrong. Its complete nonperiodic forced column is exactly
what cancels against the other column after the preceding constraint
has been imposed. This is why dropping intermediate forced functions
cannot reproduce the correct nonadjacent compatibility.

## 7. What the recursion does and does not settle

Suppose P is nonzero and its positive even roots are
n1<...<nr, with r>=1. If there are no such roots, (26) inductively
forces every b_j to vanish, so J is zero. For r>=1,
recursion (23)--(26) gives finitely many homogeneous
linear constraints on the retained constants lambda_a=b_(n_a).
At a root only earlier root parameters can occur; the first row is
zero. Let M be the resulting r by r strictly lower triangular
coefficient matrix in this canonical normalization, with zero rows
retained. It is computed by performing the displayed recursion only
through the last root's terminal degree nr+6. This is a constructive
claim from the raw equations, not from a dimension bound.

For completeness define J to be the real vector space of all
coefficient towers W=sum_(d>=0)W_d, where W_d is a real homogeneous
polynomial of degree d in X,Y with smooth L-periodic coefficients,
and the complete operator equation of Section 2 and both complete
original wall substitutions hold coefficient by coefficient.
Convergence and physical realizability are not part of this definition.
The recursion identifies this entire REAL FORMAL tower space with
ker M. We give both directions and the delayed stabilization in detail.

First, any tower in J has W0=W1=0: the degree zero wall value is W0,
and a linear harmonic polynomial with zero values on both coordinate
axes is zero. At every later degree its polynomial has the same
harmonic-free particular (23) and the same first-ray cosine coefficient.
At an odd degree its sine coefficient is forced. At an even degree its
sine coefficient B_d solves (25), so b_d=B_d(0), because h_d(0)=1 and
the primitive is based at zero. Induction over the even degree identifies
its entire interval tower with the construction. Its periodicity gives
every Pi_d=0, and hence every equation (28). Solving the non-root equations
shows that its vector (b_(n1),...,b_(nr)) lies in ker M and determines all
remaining constants.

Conversely fix one real vector lambda in ker M. Process the constants in
increasing even order. At a root n_a put b_(n_a)=lambda_a. At every non-root
j put b_j=-sum_(i<j)A_(j,i)b_i/D_j. At roots the corresponding sum is zero
by the defining row of M, including every intervening non-root substitution.
After the last root there are no zero D_j, so this recursion defines one
full infinite scalar sequence without a new condition on lambda. For the
empty-root case the same recursion starts at b2=0 and gives b_j=0 for
every j; it defines exactly the zero tower.

Apply the interval construction to this scalar sequence. The first period
Pi2 is zero. Pi4=b2 O_2^(1)=0 by D0. For every even d>=6, write j=d-4.
Equation (28), which was just enforced, gives Pi_d=0. We now prove smooth
periodicity of every coefficient rather than assuming it from endpoint
values alone. Suppose the sections through degree d-1 are smooth periodic.
The degree-d particular and the degree-(d+1) section with B_d=0 are finite
derivatives and polynomial operations on these lower sections and the
periodic geometric coefficients, so they and R_(d+2)^0 are smooth periodic.
The function g_d=R_(d+2)^0/(c_d h_d) is therefore smooth periodic. Its
primitive has period zero exactly when Pi_d=0. In that case its values
at 0 and L match; all derivatives of order at least one match because
they are derivatives of g_d. Multiplying by the smooth periodic h_d
proves that B_d and all its derivatives match. Rebuilding W_d and its
complete odd response then proves smooth periodicity through d+1. This
induction starts with the explicitly periodic B2=b2 h2. It proves that
the constructed tower lies in J and satisfies both entire wall series
and the entire PDE coefficient by coefficient.

The same construction can be carried out using finite lists without
implicitly fixing a future constant. At the step indexed by j, terminal
degree j+6, the constant b_j is determined before any coefficient involving
it is declared stabilized. The two most recent constants b_(j+2),b_(j+4)
remain pending. A section of degree at most j+1 uses no later constant;
after all assignments through j it is therefore stabilized. Future
substitutions change only sections of degree at least j+2. For any desired
cutoff N, processing all even j<=N fixes every constant that enters the
sections of degree at most N, with the last required terminal degree at
most N+6. If lambda is a fixed point of ker M, later root restrictions
are already satisfied and do not alter its coordinates. The stabilized
lists for successive cutoffs agree on their common degrees. Their
coefficientwise inverse limit is exactly the interval tower just proved
periodic. No bound as N tends to infinity and no analytic convergence
is used. If all root parameters vanish the scalar recursion and then
the polynomial recursion give zero at every degree, proving injectivity.

Thus this candidate gives dim_R J=r-rank M, where J denotes the
space of formal towers satisfying the exact full equations.
It does NOT prove rank M>=r-1. Its finite data need not be low order:
the last root may be large, and the recurrence then uses all wall
jets and Q_a needed up to degree nr+6. No finite angular truncation
or effective decision procedure for arbitrary black-box smooth
functions is claimed.

In particular, if the only roots are n<m, the single possibly
nonzero matrix entry is Gamma_(n,m). Nonzero Gamma removes n
and leaves at most one formal origin, excluding the actual two-phase
image. If Gamma=0, the full formal space has dimension two.
In that case continuing to append higher necessary jet rows cannot
reduce it: every later row pays for its own non-root constant.
An exclusion would require information about actual-field
realizability, convergence, global source, or another independent
geometric/physical constraint.

When P is identically zero, division in the non-root branch is
never available and there is no last root. The finite stopping and
kernel conclusion of this section do not apply. The third-row
formulas and constant laws remain valid on D0, but they do not
supply a finite rank bound for this separate branch.

The original-pair implication furnished by this candidate is exactly

  actual equal-data pair
    -> accepted two independent real common-field jets
    -> both lie in the full formal kernel just constructed
    -> contradiction IF the computed kernel has dimension <=1.

The last inequality is a geometric test, not an automatic consequence
of two-wall scattering or of P being nonzero. General CB, N, other
angles, twist-zero configurations and the unrestricted D0 branch
remain open.
