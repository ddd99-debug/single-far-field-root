started_at_utc: 2026-10-13T18:51:17.000711+00:00
command: /home/ddd/src/Pharos/runtime/venv/bin/codex exec --model gpt-6-astra --config 'model_reasoning_effort="max"' -C /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier --skip-git-repo-check -c 'mcp_servers.pharos={command="python3",args=["-m","pharos.gateway"],env={PHAROS_ROLE="verifier"}}' --dangerously-bypass-approvals-and-sandbox -

OpenAI Codex v0.153.4
--------
workdir: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
model: gpt-6-astra
provider: openai
approval: never
sandbox: danger-full-access
reasoning effort: max
reasoning summaries: none
session id: 01a1369a-d05e-7333-bfda-d1156c9500d6
--------
user
Run_id: 20261013T185117Z_b1b7a9857067. Statement: # Full third transport and finite classification of the periodic formal kernel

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
. Proof:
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


Use AGENTS.md to verify the above proof for the statement. Write the verification JSON to this exact path: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261013T185117Z_b1b7a9857067/verification.json.
codex
I’ll use the sequential verification, reference checking, and report synthesis skills to check the proof in order, read the two cited facts, and write the verdict to the requested JSON file.
exec
/bin/bash -lc pwd in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/verify-sequential-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier

 succeeded in 0ms:
---
name: verify-sequential-statements
description: Verify a markdown proof in the order it is written. Use when the task is to check local correctness, theorem applicability, and reasoning gaps statement by statement through a paper-style proof.
---

# Verify Sequential Statements

Check each statement and subproof in order and log all local issues.

## Input Contract

Assume:

- `Proof` is markdown text.
- The proof is written in good mathematical order.
- `Statement` contains the target theorem statement and its hypotheses.

Do not split the proof with utility code. Read the markdown in order and use its own structure.

## Procedure

1. Extract the assumptions and hypotheses from `Statement` before checking the proof.
2. Iterate through the statements/subproofs in the order they appear in the markdown.
3. For each item, determine a location key:
   - use the displayed theorem/lemma/claim heading if present,
   - otherwise use a local textual locator such as `proof paragraph 2`.
4. Check local reasoning:
   - Is the inference valid?
   - Are assumptions stated and sufficient?
   - Is each theorem application valid in context?
   - Are there skipped or hand-wavy steps?
5. Pay special attention to assumptions that an object exists or satisfies a property — sometimes such an object has not been constructed, or it exists but has not been proved to satisfy the claimed property.
6. Audit whether the assumptions from `Statement` are actually used in the proof.
7. If some assumptions seem unused, do not assume they are harmless. Reason carefully about whether:
   - the assumption is truly redundant, or
   - the proof is silently omitting a necessary use of it and therefore has a gap or error.
8. Classify findings:
   - `critical_error`: logical contradiction, invalid theorem use, false implication.
   - `gap`: missing derivation, vague justification, unsupported step, or suspiciously unused assumptions whose role is not justified.
9. Also apply the **Hard Prohibitions** defined in the verifier contract (`agents/contracts/verifier.md`, "Hard Prohibitions to enforce"): P1 (citing `problem.md` / `data/<NAME>.md` as a substantive math source), P3 (an unproven conditional premise with no same-paragraph `fact_id` citation), P5 (a vague gesture at a "well-known"/"classical" result without a specific citation), and P6 (a statement that is not self-contained). Do not restate or fork the prohibition wording here — read and apply it from the contract so there is a single source of truth. These prohibitions are strictly additive: they only ever add findings (reject more), never remove them.
10. Keep each checked item in context for the synthesis step. You persist nothing —
   the verifier is stateless; the worker does all writing.

## Output Contract

Produce one record per checked item, kept in context for synthesis:

```json
{
  "location": "Lemma 3",
  "status": "checked",
  "critical_errors": [
    {"location": "Lemma 3", "issue": "Incorrect implication from A to B."}
  ],
  "gaps": [
    {"location": "Lemma 3", "issue": "Missing justification of boundedness."}
  ]
}
```

## Tools

- None — pure reasoning over the proof; findings stay in context.

exec
/bin/bash -lc "rg --files -g AGENTS.md -g SKILL.md -g GUIDANCE.md -g '49bf9327e2f93d1d.md' -g '5c672a0e2a039ba2.md' -g glossary.json .. .agents /home/ddd/src/Pharos/agents/skills/verify" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
/home/ddd/src/Pharos/agents/skills/verify/check-referenced-statements/SKILL.md
/home/ddd/src/Pharos/agents/skills/verify/synthesize-verification-report/SKILL.md
/home/ddd/src/Pharos/agents/skills/verify/verify-sequential-statements/SKILL.md
../expert_guidance/GUIDANCE.md
../delivery/inputs/AGENTS.md
../delivery/inputs/expert_guidance/GUIDANCE.md
../delivery/inputs/materials/pharos_reference/AGENTS.md
../fact_graph/facts/49bf9327e2f93d1d.md
../fact_graph/facts/5c672a0e2a039ba2.md
../delivery/inputs/materials/research_archive/AGENTS.md
../materials/pharos_reference/AGENTS.md
../delivery/inputs/materials/pharos_reference/agents/skills/main/operation/checkpoint/SKILL.md
../materials/pharos_reference/agents/skills/main/math/route-plans/SKILL.md
../delivery/inputs/materials/pharos_reference/agents/skills/main/operation/human-interaction/SKILL.md
../delivery/inputs/materials/pharos_reference/agents/skills/main/math/route-plans/SKILL.md
../delivery/inputs/materials/pharos_reference/agents/skills/main/operation/allocate-workers/SKILL.md
../materials/pharos_reference/agents/skills/main/operation/checkpoint/SKILL.md
../materials/research_archive/AGENTS.md
../materials/pharos_reference/agents/skills/main/operation/human-interaction/SKILL.md
../materials/pharos_reference/agents/skills/main/operation/allocate-workers/SKILL.md
../stages/20261010T193451Z/expert_guidance/GUIDANCE.md
../stages/20261010T193451Z/inputs/baseline/AGENTS.md
../stages/20261011T061631Z/baseline/live-before/AGENTS.md
../stages/20261011T061631Z/baseline/live-before/expert_guidance/GUIDANCE.md
../stages/20261011T061631Z/materials/sources/55379cd5eb470ddb617ee7ea6990067026218251/AGENTS.md
../stages/20261011T061631Z/materials/sources/aa0b72e4a7211311a3156ef7d993cd3be9f57445/AGENTS.md
../stages/20261011T061631Z/materials/sources/aa0b72e4a7211311a3156ef7d993cd3be9f57445/agents/skills/main/math/route-plans/SKILL.md
../stages/20261011T061631Z/materials/sources/aa0b72e4a7211311a3156ef7d993cd3be9f57445/agents/skills/main/operation/checkpoint/SKILL.md
../stages/20261011T061631Z/materials/sources/aa0b72e4a7211311a3156ef7d993cd3be9f57445/agents/skills/main/operation/allocate-workers/SKILL.md
../stages/20261011T061631Z/materials/sources/aa0b72e4a7211311a3156ef7d993cd3be9f57445/agents/skills/main/operation/human-interaction/SKILL.md

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/check-referenced-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
name: check-referenced-statements
description: Validate externally referenced theorems by querying arXiv theorem search first and Codex's built-in web search second. Use when a markdown proof cites statements from external papers.
---

# Check Referenced Statements

Validate every external-paper reference used in the proof.

## Input Contract

For each cited external theorem/lemma/definition:

- location where it is used,
- the full referenced statement text.

## Procedure

1. Query `search_arxiv_theorems` using the full referenced statement as `query`.
2. Inspect returned results and compare theorem text directly to the referenced statement in reasoning.
3. Expand the definitions and terminology appearing in the cited statement using the cited paper's context before deciding whether the theorem applies.
4. Check whether the same words in the current proof mean the same thing as they do in the cited paper. In mathematics, identical words can carry different definitions in different contexts. Distinguish similar-looking definitions: compare their exact formulas, notation, and quantifiers; do not collapse two just because the names or formulas look close.
5. Accept as matched and applicable only when both are true:
   - the result clearly corresponds to the cited statement,
   - the contextual definitions and hypotheses align with the current problem.
6. If the theorem exists but the current proof uses different definitions, hypotheses, ambient objects, or a subtly different defining formula, record a critical error for incorrect application.
7. If the proof uses the cited statement to derive further conclusions, verify that transition too: a hand-wavy specialization or instantiation is a `gap`; a logically invalid transition is a `critical_error`; if it deduces one property from another, compare their exact defining formulas before accepting.
8. If no match is found, use Codex's built-in web search with the same statement text.
9. If still not found, emit a critical error:
   - location: where the citation is used,
   - issue: referenced theorem appears non-existent or incorrectly cited.
10. When a step cites an internal `fact_id` (16 hex characters) rather than an external paper, apply the verifier contract's P3-supplement **chain check** (`agents/contracts/verifier.md`): read the cited fact from the project fact graph and, if its own statement carries an unproven conditional premise, record the inherited defect as a `critical_error`. Read and apply the wording from the contract; do not fork it here.
11. Keep each reference check in context for the synthesis step (you persist nothing —
   the verifier is stateless).

Do not rely on dedicated comparison utility code; perform comparison through careful reasoning.

## Output Contract

Produce one record per reference check, kept in context for synthesis:

```json
{
  "location": "Lemma 2",
  "referenced_statement": "Exact statement text",
  "context_expansion": "In the cited paper, 'regular' means regular with respect to the valuation topology.",
  "arxiv_match_found": false,
  "web_match_found": false,
  "critical_error": {
    "location": "Lemma 2",
    "issue": "Referenced external theorem was not found in arXiv search or Codex built-in web search."
  }
}
```

## Tools

- `search_arxiv_theorems`
- Codex's built-in web search

(Findings stay in context for synthesis — nothing is persisted.)

exec
/bin/bash -lc 'cat ../expert_guidance/GUIDANCE.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
# CURRENT Stage11 sole twelve-hour authorization —2026-10-13

LIVE_STAGE.json and stages/20261013T170103Z/control/STAGE11_MAIN_INSTRUCTIONS.md plus sole TASK/MATH_TARGETS commitbbbeeaa447a7e291404a203bec96ceb1c7b72dd1 govern. T0=2026-10-13T17:01:03.796838Z; ALLSTOP=2026-10-14T05:01:03.796838Z, all preparation/review counts. Same real current Goal/thread/counters; do not create/reset/complete/block it. Six actual actors INCLUDINGreservedrootops1; main+three native authors normally5, sixthcheckerORverifier, one submission. No built-in helpers, account/model/API/credits/reset changes, old queue or outer automation.

Continuously pursue GENERALCB via A full surviving-origin coupling, B actual uncovered X geometry, N original whole two-wall source. N keeps a seat first6h. Local theorem/no bridge/natural author finish is not whole-stage stop. Thirty-minute controls and two-hour formula comparisons adjust methods; they are not early-freeze gates. Native accepted facts retain exact scopes, C044 is historical until properly gated if used, and main personally derives. Ops owns publication/watchdog. Full current route decisions and source limits: stages/20261013T170103Z/delivery/ROUTES.md. All older CURRENT/deadline/quota-only/stop labels below are historical only.

---
Preserved dated expert guidance follows.

# CURRENT Stage08 override and control — 2026-10-13 05:09UTC

The human canceled the30-minute cutoff: “取消30分钟截止，持续到当前订阅额度耗尽”. Same Stage08T0; NO wallclock/replacement deadline. Stop at current desktop subscription exhaustion/nativehardlimit/userstop only; no paidcredit/API/reset/accountswitch/automatic nextstage. Target16 useful Pharos actors independent of transientops, up to24 INCLUDING verifier/waitingauthors, one fact_submit. Current native helpers ONLY pharos sub, main owns meaningful refill after real terminal/math checks at most5min apart. Outer automation PAUSED; ops owns publication and nonmodel quota watch. Old clocks/caps/early-freeze rules below are historical.

30 actual accepted facts; latest2c98210dc59fde04 fully main-bound. Max2/35 terminal released, max37 andmax2/36 whole distinct preparation ZERO calls. N/X/CB/SC OPEN. Current native Goal UUID differs due documented ops incident; same objective/thread/T0, but counters reset, never counted as whole-stage usage. Current full checkpoint2610130507 and ROUTES govern mathematical position. No new project/main/Goal.

---
Dated guidance history follows.

# CURRENT Stage08 direct human quota continuation

# HUMAN OVERRIDE: original30minute deadline CANCELLED
At2026-10-13T03:24 UTC human explicitly answered: 取消30分钟截止，持续到当前订阅额度耗尽.
This applies to the SAME Stage08 activation20261013T030350Z. OriginalT0 unchanged; NO newstage/main/Goal. The former03:33:50 hardstop,03:33:10reserve and27min no-newlong rule ARE CANCELLED. Continue substantive research untilcurrentaccountsubscriptionexhausted ornativehardlimit/userstop. No inventedreplacementdeadline. Preserve24actorcap inclrootops/allbackground and1fact_submitslot.
No15percentreservation. No credits/API paidfallback orusage-resetconsumption. User will manuallyswitchaccountlater; currentstage stopatcurrentaccountquotaexhaustion, captureactualstate. Keep checkpoints and incrementalGitHub. Original12/22minute coordination remainsuseful, but not stopgates. No maturetheoremnotstopcriterion. Main continues original generalN/X/fullsource attack and coordinates existingroles; no duplicateassignments.
Quota monitor remainsnonmodel and willnativepauseGoal/stopownedmodelsuponexhaustion. Everyrunningrole should readthisoverride and updateitsown STATUS then continue its concreteproof. OldTASKtimingis superseded ONLY by this direct latesthuman instruction; allmath/physical/protection/roles/acceptance rules unchanged.


---
Historical guidance below; old deadlines are not live.

Current Stage07 19:17: edce6d1507222d53 independently bound by main; B29 natural190900 releases sole review. A30 unchanged; existing max B30 now tests the complete noncommuting angular/source relation, zero calls/helpers. CONTENT_DECISION_80 saved with full formulas and continuation. No A1/A2 or uniqueness claim. Original deadlines unchanged.

# Stage07 19:08 method adjustment

CONTENT_DECISION_80.md records the complete source identity, absence of an independent full-L lower bound, actual attempted methods and continued A30/B29. 80 minutes is not an early-stop gate. Existing A30 and sole B29 review only; no duplicate assignment/helper. Hard stop21:48:25.925401UTC unchanged. See stages/20261012T174825Z/control/CONTENT_DECISION_80.md.

Current Stage07 18:45UTC: A is existing max2 controlled29 (same-task recovery after A28 transport failure); B28 naturally returned183431, existing max controlled29 now owns ONE whole source-rigidity/mismatch review. sub18 naturally completed and actual process absence confirmed; no helper may overlap verifier. Full current decision in stage control/MAX_B29_WHOLE_SOURCE_REVIEW.md.

Stage07 ops18:27 clarification: sub18 presently occupies the fourth slot; no verifier overlap. B6–7 may receive ONE whole precise-scope review only after actual slot/queue and natural-report checks. A/B hard-source work continues; no stop/reset. See stage control/ACK_OPS_HEARTBEAT_1827.md.

# CURRENT STAGE07 — explicit hard-task authorization

Sole formal TASK207a346027c9b679d3743cd91b9750dba25597e8, full localstage20261012T174825Z task packet and USER_START_INSTRUCTION read. Same original main/thread/Goal. T0 already2026-10-12T17:48:25.925401UTC, ALLmodelstop21:48:25.925401UTC.80min19:08:25 adjusts METHOD and DOES NOT authorize freezing merely for no mature input/unproved difficulty. Continue hardproof/change concrete implementation until legitimate stop. Mature20:48:25, no newlong21:33:25,reserve21:45:25. No nextstage. Oldstage06stop rules below are historical only.

A primary=max2_28 full finiteL source incompatibility via joint complete boundary elimination; B=max_28 complete remaining-wall torque and ACTUAL outgoing derivative-source pairing. Both started18:00:54 after actual naturalreports/queue read, roundcap28, ZEROsubmissions, nohelpers. Main personally derives geometric/compactrelative/source comparisons.4actors includingwaitingauthors/verifier;1inflight. Existing accepted24 factbytes unchanged;8648 fresh nativeS/P/predmatch. No newfact or hypothesis from taskA1/A2. Full source/hiddenfluid/resonances and exactlocalcosine hypotheses stay.

A0 C+L=-Fwd, extensioninvariance andL1=L2 are baseline interfaces, not opposite sign estimates. A must derive independentA1/A2oractualweakercontradiction; changingcutoff/pickingj gives nooptimization. B must retainKp onfullwalls andscatteredangularmomentum evenaxially, thenfeedactualderivedrelationtoAifneeded. Do not merely renameR orinventoryuncontrolledterms; do not confuse unproved withrefuted. No repeatacceptedresult,N25,oldshortarc,physicalcounterpair/root/donor/radiussearch. Same models/currentdesktopaccount,protectedpathsuntouched. Ops ownsGitHub incremental exactsource/readback and independentwatchdog.

---
## Historical guidance preserved below

# Current explicitly authorized STAGE06 — 20261012T143736Z

Human activation 2026-10-12T14:37:36.342476+00:00, same original Goal/main/project. Sole formal task a185812acbea1b6b78afeeb3f51c8155bf0c1eb6 and saved USER_START_INSTRUCTION govern; old conflicting tasks/steering are history. T_stop 2026-10-12T18:37:36.342476+00:00 immutable, all prep/reading counted. X actual two ORIGINAL walls=>usable physical constraint=>full prescribed-source contradiction primary; N bounded main check unless newinput.4actorsincludingverifier,1inflight, no slotfilling/default submissions.80min formula decision15:57:36; matureby17:37:36; no newlong18:22:36; reserve18:34:36; ALLstop18:37:36UTC.23 baseline facts, preciseX25 quantities preserved. No new Goal/main/project/models/account or nextstage. Read stages/20261012T143736Z/control/MAIN_START_ACK.md.

Current15:19UTC: heartbeat1514 fully read/ACKed; same X26 continues, no new allocation. At natural return assess whole local cap-to-wall candidate and finite deformation/full-wall source defect. No new fact or source-transfer claim.

Current15:34UTC: X26 naturally completed152934; main fully read/bound whole bodies and actual queue. Existing max2_27 now has ONE whole local cap/pressure/rotation review, no helper or other call. General source transfer/uniqueness remain unpaid. Precise frozen review and actual receipt are required; no new accepted fact yet.


Current80min decision15:57:51UTC: fact8648267cb5989c98 accepted and independently whole-byte bound. C>=P+E/2 and |T_K|<=MsP are new scoped local restrictions; complete W_K,rest/source and finite-deformation load remain unpaid. No unused executable input identified after the whole author/consumer probe. Finish existing max2_27 natural accounting and early CHECKPOINT/native pause/scoped shutdown; no new call/actor or old S expansion. N/X/CB/SC OPEN,24facts total,23 baseline bytes unchanged. Original18:37:36.342476UTC ceiling and no nextstage preserved.

---
Historical guidance below; stage05 and earlier stop/timing instructions apply only to their closed stages.

# Current explicitly authorized STAGE05 — 20261012T061036Z

LIVE_STAGE.json and stages/20261012T061036Z/control/STAGE05_MAIN_INSTRUCTIONS.md are authoritative for this newly authorized stage. Original0f63 NEXT_TASK plus PRIORITY066d5e ADDENDUM, both preserved. Same project/main/Goal/models/desktop account. Exactly one T0/absolute max4h cutoff. Exact actual-kernel relationship+physical consumer primary; Q/D optional;80min content decision,180min mature freeze,240min ALLMODELSTOP. Old S is not an automatic fallback; early freeze allowed without new executable input.22 accepted unchanged; N25/postreview load unverified; no count/quota goal. Role-based carrying-source reads and hash identity for unchanged prior same-session reads. No new stage after cutoff. Preserve all physical/protection constraints.

## Stage05 initial actual control06:45UTC
Main completed full binding/new-review/fixed-wrapper reads; independent native22 S/P/pred/live graph identity PASS. max26 andmax2_24 started06:31:52 with ZERO submission authority. X actual-kernel entrance/coupling is primary; N bounded phase-to-exterior transfer probe retains q/r and all critical sets. MAIN01 actual PDE spectral hull and conditional analytic recovery is UNVERIFIED. Native sub16 author-exposed advice only until06:56; main+two authors+helper fills4 slots, no verifier overlap. C006 rooted2nu-1/2nu+1 correction is old scope, not new bridge; N25 remains unverified. Checkpoint2610120645 preserves full portfolio. Nextbeat06:50:44.866909, contentdecision07:40:44.866909, maturefreeze09:20:44.866909; hardstop10:20:44.866909.

## Stage05 content decision, actual07:42UTC
Main recorded control/CONTENT_DECISION_80.md: one complete actual-kernel/single-field short-arc obstruction is under ONE native max2 round25 review; author/helper exposure and primary boundary source are explicit. Sub16/sub17 and both original probes naturally ended. No new accepted stage05 fact yet. Continue the allocated targeted check, then early freeze unless a genuinely new executable input appears; no new exploration or automatic old S/N25 task. General N/X/CB/SC OPEN,22 baseline unchanged. Same original Goal/T0 and10:20:44.866909UTC maximum stop; no next stage.

## Current final mathematical decision — 08:04UTC

X25 is ACCEPTED as24e75b775030b033. Main fresh fact_get(with_proof=true), canonical content ID, exact S/P/predecessors/structured external_refs, real graph and complete329963-byte verifier log all match. Native storage removes exactly one terminal LF from each S/P. The22 baseline graph bytes remain unchanged; total23 accepted, exactly ONE new stage05 fact. Native run20261012T074534Z_0b95e15eca30 is terminal correct with empty errors/gaps and successful graph write. No second call.

The new fact proves actual analytic own-wall entrance and that every nonzero actual field in the exact cosine/strict-slope kernel fails the ALL-finite-sum short-arc lower bound on its own meridian trace span. It does not prove K zero/nonzero, canonical convergence/divergence, general geometry reduction or uniqueness. The specific proposed nonzero-K/common-hull/short-arc sufficient route is now **dead in this exact model**, by the accepted contradictory lower-bound conclusion. Changing the sign ratio, retaining all later origins or passing from coefficient limits to actual finite sums does not repair it: those are already included. General X and relations retaining additional correlated physical state remain OPEN; they are not abandoned by this method result.

N26's actual phase-transfer probe remains parked pending a new original-source/geometry restriction on critical defects and relative cycles; general N remains OPEN. Max27's complete fixed-degree inward-head argument is archived UNVERIFIED, weaker/overlapping and not submitted. N25, MAIN06 and earlier conditional cyclic/common-patch consumers retain their unverified scope; no new executable positive physical input is identified.

Apply the explicit80min decision: freeze research after this sole targeted check and complete checkpoint/native pause/scoped shutdown early. No further author/helper/reviewer allocation or automatic next stage. The immutable maximum stop10:20:44.866909UTC is unchanged; early closure is authorized, not a new clock. Ops publication and actual automation/stop readbacks proceed independently. This mathematical freeze is not itself a claim that main or services have already stopped.

Progress grade: X modest but real progress in actual consumer understanding, supported by24e75; no closing general bridge. N lack of progress on its decisive opposite constraint, with a useful precise local transfer audit. Project modest but real method clarification; general N/X/CB/SC all OPEN. A future new authorization would need a concrete actual-kernel/source separator or correlated-state estimate, not a repetition of S/phase identities.


---
Historical guidance below; old deadlines/STOPPED stage records apply to their old stage only.

# Current human-authorized STAGE04 — 20261011T164627Z

## Final stage04 actual status20:43UTC — supersedes earlier dated live statuses
22 accepted facts,15 entry+7 stage04. Latest d293f2d5cf2747e2 whole formal source/state theorem accepted and independently main-bound20:40; no canonical analytic norm or general uniqueness. N25 whole component candidate remains UNVERIFIED. Both natural reports203523/204035 fully read; both workers max_rounds, no new allocation/call. Final four-hour macro officially published checkpoints/cb-uniqueness-20261010t153933z_2610112041.md, exact stage copy CHECKPOINT_FINAL_MACRO.md. N/X/CB/SC OPEN. Same native automation alreadyPAUSED. No new long round, no nextstage. Existing reserve20:47:15.982444/hardstop20:50:15.982444 controls actual Goal pause/scoped shutdown regardless of upload/theorem/readiness. Main cannot certify its own process absence before ops real readback.


The human explicitly authorized this NEW four-hour stage on the SAME original
main/thread/Goal/project. LIVE_STAGE.json and stage control/STAGE04_MAIN_INSTRUCTIONS.md
are authoritative. T0=2026-10-11T16:50:15.982444+00:00;
reserve20:47:15.982444UTC; absolute stop20:50:15.982444UTC;
no new long round after20:35:15.982444UTC. Stage03 is CLOSED; its deadline and
stop instructions below are historical, not current controls. No clock/budget reset.
Task commit5f44b92d484bd55c9767bfe890c8a58299c46727 is fully locally available.
Main read TASK, REVIEW, NEXT_STAGE_PLAN, HISTORY_AND_COVERAGE, all SOURCE_INDEX,
both complete specialist reviews, mandatory prior-final status/interface/handoff,
and historical FOUNDATIONS/COVERAGE. Proof reading is individually ledgered.
X is prioritized: genuine joint angle/transverse analytic normalization, both signs,
full source/PDE/J/nonresonant and later kernels, full signed column bound.
N first60–90minutes must target fixed ORIGINAL PAIR=>P and a new physical estimate=>notP;
H0/derivative rigidity is not global uniqueness. R may be empty. Reuse C006 periods/Haar.
One newly authorized whole N16 retry only after old interrupted run/free queue check.
Fifteen existing accepted facts were freshly fetched with proof by main and exact
S/P/predecessors match stage baseline. No resubmission of those facts.
Current18:50UTC: total18 accepted facts. N16 accepted184062570f94c998;
X18 accepted11da2d95328e9c19; WHOLE X19 acceptedd4f96bc7e23da36d.
All three have independent main native S/P/predecessor/full-log binding.
Xd4 establishes the full right reduction/source covariance, cubic RIGHT-row
method obstruction in its exact subfamily and complete scalar log identity;
no full signed-column estimate or general geometry follows. Existing max2_20
continues the full angular-dependent branch/log question with NO second call.
N21 naturally returned183952; main read full v2/audit/source ledger/report.
The complete cap/rim method result is AUTHOR-UNVERIFIED and quantifies loss of
source-gap decay after the actual compact restriction. Existing max22 now has
ONE whole native review, cap22, no fragment/retry or added MAIN10 consequence.
X20 terminal/released and completed native helper sub15 leave one verifier
slot; no helper overlaps it. Sub15 advice GM35f1f8616d4473c9 is not a fresh review.
MAIN06 sufficient axis-log estimate, MAIN09 general-a TWO branch equations,
MAIN10 generic-rim consequence and MAIN08 conormal-rank consumer remain advice.
Ops1821 relay read and ACKed, including later N21 recommendation. Its angular
PDE/rank check did not expand the frozen X20 review or duplicate N21.
No author receipt of a late file is inferred without evidence.
Ops1851 relay fully read19:01UTC, with X20 new section9 supplied-cone-axis
majorant. Its signed Hessian and conditional a=0 fixed-loss parameter derivative
bound are exposed UNVERIFIED advice for existing X20 only; no duplicate task
or review. Actual canonical-axis containment and inverse stay unpaid. N22
single frozen call began18:55:01UTC and remains pending at this reading.
Ops1851 triangular supplement fully read19:04 with X20 section9e. Main must
check delayed row indexing, including s=3, within current continuation.
Fixed-degree t=1/q compactification is not uniform control in degree; no
new task/review or enlargement of N22. The paired general-a supplied-data
map bound in9e is likewise not canonical-axis containment or an inverse.
Four model actors/one call maximum; preserve models/current desktop account.
Main synthesizes actual original-pair/geometry consumers. Ops owns existing independent
watchdog and stage04rootbranch publication/readback; no duplicate controls. Every formal
mathematical report links fixed published bodies/receipt first. No next stage.

## Current19:18UTC control update (supersedes earlier live statuses above)
N22 is accepted d3f5f9ce49d040a2 at complete cap/rim METHOD scope; main independently bound native S/P/pred/graph/full203452-byte log. Total19 accepted facts. The19:07 graph-copy false was a filename-selection error, transparently corrected in a separate record while the published original remains. No resubmission. Existing max23 now tests the whole-shell positive-part/actual-source sign with ZERO calls. Existing max2_21 has ONE whole new angular/supplied-axis/paired-boundary result review, after main read full190527 report and complete841-line manuscript. Actual PRE_X21 snapshot shows no pending verifier/helper. No d4 repeat or fragment. Canonical-axis containment/all-degree signed column estimate remain unproved. After terminal review, the same controlled round may test its precise lower-degree load; no second call. Main11 coefficientwise compactification and Main12 full-source cancellation remain advice. All original stage04 deadlines and cap persist.

Operator1921 phase-average relay read at19:32UTC: conditional full-two-wall forward/L1 projection and amplitude identity, with nonnegative interior nodal measure retained. Advice within N23 only, no new assignment/helper/call; X21 sole whole review unchanged. No source/sign contradiction is asserted. Main must check exact phase/wall signs and retain physical U,p,q,r.

Current19:37UTC: X21 ACCEPTED3a277d1db76a1842, independent main binding ALL PASS at complete supplied-axis/paired-boundary scope; total20facts. Sole review terminal and author released turn; existing X21 continues the already allocated actual canonical all-degree load, no second call. N23 and root/main phase-average/amplitude advice remain unverified. MAIN13 is a direct fixed-field amplitude regularization plus accepted1840 INTERIOR geometry only, not its wall-limit extension or a source-sign contradiction.

---
# Historical stage03 guidance (preserved verbatim below)

# Current authorized foundations continuation — 20261011T061631Z

The human explicitly authorizes exactly ONE eight-hour continuation stage under fixed task commit cb3d24a12ba770941f11dcb6dbf1c13a84d0815f. The complete binding execution packet is stages/20261011T061631Z/materials/task_packet/TASK.md. Fully read its four required companion files and appropriate history/catalog/original sources before mathematical use. This current instruction supersedes all old 90-minute gate, no-submission, early NO_MATURE_BRIDGE stop and old expiry instructions. Those were prior-stage controls only. All other genuine scope/protection rules remain.

Reuse project cb-uniqueness-20261010t153933z, native main thread 01a1267c-131b-7d33-9e53-147512812cca and existing sole Goal 3712c2c3-7ab1-4a24-b48a-c9389dbb0bdf. NEVER create another project/main/Goal. Do not alter PROBLEM.md. Actual launch times and identical absolute stop are in stages/20261011T061631Z/control/STAGE.json (also LIVE_STAGE.json). Follow the clock, never reset it. The independent project-scoped watchdog pauses through the tested native API and shuts down owned actors/services at cutoff, with a three-minute shutdown reserve.

General CB uniqueness is the main target. General N/X/CB/SC status stays separate. Full fixed arbitrary k,d, unit plane, complex far fields, all original walls and physical sources, hidden fluid and resonant kernels. Target counterexample construction, fixed-family optimization/new roots/donors, C064, other forks, canonical/control and PR91 remain protected. The old withdrew-paper warning remains: Liu arXiv1610.03237v8 is withdrawn; do not use v7 as a valid general uniqueness dependency.

Main must do actual mathematical synthesis, not only operational dispatch. Start N with complete two-wall P(E_C) and conjugation/radiation defect; start X with actual restriction/convergence/elimination propagation, inheriting C075 and learning precise C076/C084 mechanisms. No mature bridge is NOT a reason to stop exploration. If both choices stall, compare C029/C043/C054/C125 and select a concrete new object within this stage. No optional standalone spectral-lemma detour by default.

Native main plus all workers/helper/verifier at most FOUR active model tasks. Preserve current gpt-6-astra configuration (main ultra, workers/helpers/verifier max), and installed binaries. Only native pharos sub for helpers; no built-in collaboration agents. Only one fact_submit in flight; main explicitly allocates submission slots and releases helper capacity before verifier. Native main NEVER fact_submit. Existing verified scope-matching facts are reused directly. Historical accepted proofs without current IDs are submitted/imported only when actually needed.

Read latest completed native worker reports before any reassignment. Current latest before launch: max/20261010T200309Z.md and max2/20261010T200430Z.md. Use official pharos assign, finite per-round timeouts bounded by remaining time, .run_deadline, and pharos compute for mathematical computation. Every worker/helper/reviewer assignment includes identical absolute T_stop, this one-stage scope and explicit no-auto-continuation instruction. Workers may take meaningful follow-ups WITHIN this same remaining stage; no premature early-stage ending merely because a report finished. Main control beats at least every30min; global audit at4h; use actual clock.

Complete intermediate lemmas may enter native verifier immediately. Only a mature KEY new bridge requires two fresh nonauthor reconstructions: give statement and necessary accepted premises first; preserve reconstruction before author comparison. Save actual exposure limits. No ceremonial double full review without a complete candidate. Acceptance requires actual nonempty fact_id, correct response, successful graph write and fact_get proof readback. Service/approval/write errors are not mathematical wrong and not acceptance. No expert-final or formalized claim without actual evidence.

Write all new outputs under stages/20261011T061631Z/. Live ROUTES.md and guidance may update; frozen old snapshots/stages stay untouched. Save BASELINE_USE, both actual frontier derivations, exact scope/first unpaid arrow, candidates/reviews/readbacks if any, RESULT, STATE_DELTA, DEPENDENCY_GRAPH, immutable official checkpoint. Root existing FINAL_READY/delivery belong to earlier stages; create stage-local readiness only. Use official .agents/skills/operation/checkpoint/scripts/publish_checkpoint.py and copy new published snapshot into this stage. Save timely partial reasoning and actual native reports before cutoff.

Ops handles separate new branch/archive and remote publication/readback; main does not modify Git remotes/worktrees. At absolute cutoff pause the existing Goal (never mark general goal complete/blocked just for checkpoint) and stop this stage's work. Shutdown does NOT wait for readiness, theorem, expert audit or upload. No next stage is authorized.

## Actual interruption state
The first model request of stage20261011T061631Z failed with revoked original credentials. Goal was actually paused and project stopped at2026-10-11T06:32:37Z; eight-hour research was not completed. No current new fact or native author round. Account-specific recovery awaits the human choice; no automatic restart. Read this stage RESULT and latest checkpoint. Original cutoff remains2026-10-11T14:21:05.888300+00:00.

## Account choice resolved — same-stage recovery
User explicitly authorizes always using the desktop current account and retaining the model, without asking again. Shared Pharos auth now points to that current desktop credential; model/config bytes unchanged. Resume SAME stage, SAME Goal and native main. The interruption checkpoint is historical, not a new stop instruction. Original absolute cutoff remains2026-10-11T14:21:05.888300+00:00. No budget reset and no next stage. Finish required source-cone reading and actual N/X author probes now.

## Source correction received in resumed main, 2026-10-11
C087 has FOUR distinct correct packets; REQ3 statement/proof (especially §§2–5) is the complete-shell radical theorem. REQ4 is a distinct two-monopole/nonnested-spectrum diagnostic and does not supersede REQ3. Main has now read the REQ3 statement and §§1–5; its appendix is not yet newly read. Operator reports full C076 including appendices and MATH003/004; do not credit those reads to main. The same absolute cutoff remains binding.

## Response-commutator caution, 2026-10-11T06:53Z
Derivative closure of I=P(E_ent) gives an annihilator only of incident fields. A total-field relation additionally requires control of every physical-response commutator C_b=partial_b R-R partial_b. Its outgoing complete-wall trace is (b·nu)q; for a nonzero response it cannot vanish identically for nonzero real b. This is unverified operator/main algebra and not a new fact. MAIN_01 now records the additional unpaid transfer arrow explicitly.

## Delivery continuity and optional localization cost, 2026-10-11T07:05Z
Prepare this stage's delivery/RESULT.md, STATE_DELTA.json, BASELINE_USE.md, N_FRONTIER.md, X_FRONTIER.md, ROUTES.md, DEPENDENCY_GRAPH.mmd and actual candidate/receipt/checkpoint material. Names/readiness never trigger early stop. Native main owns mathematical beats and macro audit; ops owns stop audit, new-branch push and remote byte readback. Same absolute cutoff.
Operator's QUANTITATIVE_LOCALIZATION_COST note is an UNVERIFIED fixed-geometry consumer/method bound. It does not require C125 support connectedness, does not produce an N bridge, and should only be used if it sharpens a concrete localization proposal; search overlap before submission.

## Operator status steering07:32UTC
Continue same Goal/stage/cutoff. After max2's natural final report, assess its complete formal/local intermediate candidate for worker-native verification; no general bridge prerequisite. Release advice-helper capacity first, one in-flight submission. sub13 is author-exposed advice, not a fresh reconstruction. Operator's reading of round7 files is not main reading credit or acceptance.

## Same-stage supplement86c5e018 and authentication recovery — 10:44UTC
Main finished full TASK/MATH_REVIEW/N_AUDIT/X_AUDIT and operator two-block note reading. Latest natural reports max102718 and max2_102814 were fully read before reassignment; both released/no active call. Native assign/start launched existing max round10 and max2 round13 at10:43UTC with absolute round caps10/13 and hard timeout5400. Current native status confirms both working. No helper or fact_submit turn; fourth actor slot reserved. N9777 and Xc3b already accepted, no duplicate calls. Main get_goal confirms original thread Goal active after auth reload. The previous turn made progress by completing packet reading and issuing both actual assignments.
N10: actual complete-source primitive-factor remainders, both transpose conditions, separate global consumer. X13: directly check off-compatibility recurrence, two residual blocks with ALLlowerstate, expand first noncanceling old-state term and actual reconstruction. Existing analytic/cyclic candidates stay frozen whole/unverified. Operator note is exposed advice, not independent reconstruction.
Substantive macro completed10:21--10:24 and immutable checkpoint1023 retained. Next beat10:51:05.888300UTC; then each original half-hour boundary. Every substantive progress delivery first needs fixed GitHub bodies/dependencies/receipts/readback; unchanged archived bodies may be linked, new work gets an incremental snapshot by ops. Do not create a duplicate automation. T0 unchanged06:21:05.888300UTC, reserve14:18:05.888300UTC, STOP14:21:05.888300UTC, no next stage.

## Stage04 live19:43 allocation
Main FULLY read N23 natural193444/body/audit/ledger and MAIN13, checked native onlymain+X21 actors/no pendingcall. Existingmax24 started19:43:27 cap24/timeout3798 with ONE whole positive-part/source plus independently checked amplitude consumer review; no fragment/duplicate accepted fact. X21 remains same postterminal all-degree continuation, no secondcall/helper. Sources and precise standard theorem locations must be audited. All stage04 deadlines unchanged.

Stage04 ops1951 advice read19:55:31: formal arcsinh left-row cancellation keeps Psi(R)y source, conditional on unverified symbol count. Main16 compares accepted d4 right-normal-form invariance; no analytic or canonical improvement inferred. Existing X22 signed source task only, no duplicate assignment/call/helper. N24 sole review unchanged.

Stage04 final-window user relay20:15UTC: N24 a47 accepted and independently main-bound; no repeat. Ops1951 section5 now fully read, author X22 independently scrutinizes same-state invariance and full source in existing task. Assess whole candidate only after natural report and actual queue/scope; no new long round after20:35:15.982444, reserve20:47:15.982444, stop20:50:15.982444. Ops pauses existing external automation in final heartbeat. Native pause/scopedshutdown does not wait for theorem, acceptance, upload or FINAL_READY. Same Goal/main/models/account; no duplicate task.

20:23 final-window relay: ops natively paused ONLY future ticks of the SAME pharos automation and remains in current control turn through stop/archive. Current research continues N25/X23; no duplicate allocation. Save final whole checkpoint/source inventory before20:47reserve; no newlong after20:35, no nextstage. Publication never delays stop.


Stage07 current19:37 weighted-normal clarification: OPS_MATH_1927 fully read and independently scrutinized in MAIN01 Section12. Strict LOCAL source-pressure gain is an exposed unverified executable input for existing A30/B30; not full L/Fwd. No new assignment/helper/review. Preserve original deadline.

Stage07 19:49 control: weighted-normal advice checked; main13 polynomial negative local forcing retains full compensation. A30 natural194255 read; originalA controlled31 full resonant transfer, zero calls. B30 remote transport failure without report recovered SAME task controlled31, zero calls. See CONTROL_BEAT_1948. Original clocks unchanged.


Stage07 current20:46UTC (supersedes only older live status):26 accepted facts; cebbd3205314890e complete conditional resonant/conormal transfer independently bound and full finalS/P read. Whole B33 actualcall20:44:26 pending, soleturn; A33 global geometric/current continuation zero calls. MAIN17 full radial weightedsource finitepartReF(d) AUTHOR/UNVERIFIED. Mature control and official checkpoint2610122046 saved. Original21:33 no-newlong/21:45reserve/21:48ALLSTOP; no nextstage.

Stage07 current21:03UTC: B33 accepted4cd51a75ed22d09d,27facts, full main/native/source/log bindingPASS; natural205247 read, sole call released. A33 complete global geometric source body/source ledger read, still unverified and finishing natural report. MAIN18 cylindrical stream-function comparison unverified, finite source cost not A2. Original clocks unchanged.

Stage07 actual21:18 control complete:27facts unchanged; A33 natural210459 final body frozen. Existing max34 sole targeted whole nonauthor/native check (call only if complete by21:20); no helper/automatic max2 round34. Main18--20a fixed-interaction comparison keeps exact finite source cost and full relative-source cancellation. General N/X/CB/SC OPEN. Final macro/checkpoint before21:45; immutable ALLSTOP21:48:25.925401; no nextstage.

Stage07 final mathematical state 2026-10-12T21:28:15.968578+00:00:28 accepted, new whole geometric-source f8b1ea68664329c2 fully main-bound;27prior bytes unchanged. B34 terminal slot released, no further call/round. Main18--20a fixed-interaction source cancellation UNVERIFIED. General N/X/CB/SC OPEN. Final whole checkpoint and original21:45reserve/21:48ALLSTOP, no nextstage.

Stage08 AUTHORIZED 2026-10-13T03:12:20.440789+00:00: sole2864f821 TASK in stages/20261013T030350Z/materials/task_packet replaces oldstage timing/caps. OriginalGoal active; T0 03:03:50.871359UTC, ALLSTOP03:33:50.871359, no reset/nextstage. Main deployed12native A--F distinctauthorhelpers+2targetedcheckers03:11:15, plusmain/rootops=16target,cap24. No helper submits/children. Main mathematical synthesis;12minconcentrate,22review,27checkpoint.28acceptedbaseline unchanged, generalN/X/CB/SC OPEN.

exec
/bin/bash -lc 'cat ../fact_graph/facts/49bf9327e2f93d1d.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: 49bf9327e2f93d1d
problem_id: cb-uniqueness-20261010t153933z
author: max2
predecessors: [5c672a0e2a039ba2]
glossary_introduces: {}
external_refs: []
---

## statement
# Complete second periodic obstruction on the double-degenerate orthogonal loop

Fix \(k>0\) and \(d\in\mathbb S^2\), and keep the coefficient-one incident
plane \(p(x)=\exp(ikd\cdot x)\). For \(j=1,2\), let \(D_j\subset\mathbb R^3\)
be a nonempty bounded open obstacle with path-connected material, connected
complete compact embedded one-sided \(C^\infty\) boundary \(\Gamma_j\), and
connected own exterior \(G_j=\mathbb R^3\setminus\overline{D_j}\).
Let \(U_j=p+s_j\) be its actual sound-soft field, locally \(H^1\) up to the
wall, with \((\Delta+k^2)U_j=0\) in \(G_j\), zero trace on all of
\(\Gamma_j\), and outgoing scattered field \(s_j\). Write its complete
complex far field in the convention
\[
s_j(R\omega)=\frac{e^{ikR}}{4\pi R}F_j(\omega)+O(R^{-2}),
\qquad \omega\in\mathbb S^2.
\]
Let \(E\) denote the unbounded connected component of \(G_1\cap G_2\), and
let \(\nu_j\) point from material into the own fluid.

Assume \(\Gamma_1\cap\Gamma_2\cap\partial E\) contains a smooth embedded
closed curve \(\gamma\) on which \(\nu_1\cdot\nu_2=0\). Fix an origin on
this curve and its arclength parameter \(s\in\mathbb R/(L\mathbb Z)\), with
\(L>0\), oriented by \(T=\gamma'=\nu_1\times\nu_2\). Put
\(e_1=\nu_2\), \(e_2=\nu_1\). Define real smooth periodic functions
\(x,y,\tau\) by
\[
T'=xe_1+ye_2,\qquad e_1'=-xT+\tau e_2,
\qquad e_2'=-yT-\tau e_1.
\]
Here \(x,y\) are curvature components. Assume \(\tau(s)\ne0\) everywhere.
In the tube
\[
\Phi(s,X,Y)=\gamma(s)+Xe_1(s)+Ye_2(s),
\]
use the actual original wall graphs
\[
\Gamma_1:(X,Y)=(t,f_1(s,t)),\qquad
\Gamma_2:(X,Y)=(-f_2(s,t),t),
\]
where
\[
\begin{split}
f_1&=a t^2+b t^3+c t^4+d_1t^5+O(t^6),\\
f_2&=e t^2+f t^3+g t^4+d_2t^5+O(t^6).
\end{split}
\]
The letters \(a,b,c,d_1,e,f,g,d_2\) denote smooth real periodic Taylor
coefficients, with their factorial denominators included. In particular
\(d_1,d_2\) here are functions, not the obstacles. All higher actual wall
coefficients are retained. A prime below always means \(d/ds\).

Define
\[
\begin{gathered}
\delta=b+f,\quad v=(f-b)/2,\quad
\psi(s)=\int_0^s\delta(t)/\tau(t)\,dt,\quad w=e^{2\psi},
\qquad \psi(L)=0,\\
K_c=x^2+y^2,\quad V_0=k^2+K_c/4,\quad
\ell_0=-\tau'/(2\tau),\\
\xi_1=x'-\tau y,\quad \xi_2=y'+\tau x,\quad
\eta_1=\xi_1'-\tau\xi_2,\quad \eta_2=\xi_2'+\tau\xi_1,\\
S=x\xi_2+y\xi_1,\quad E_{\rm aux}=x\xi_1-y\xi_2,
\quad T_2=x\eta_2+y\eta_1.
\end{gathered}
\]
Thus \(w\) is positive and periodic. The scalar \(E_{\rm aux}\) is distinct
from the common exterior \(E\). For a smooth real function \(z\), set
\[
\begin{split}
V_*&=V_0-\tau^2-\frac{\tau''}{2\tau}
                         +\frac{3(\tau')^2}{4\tau^2},\\
\mathcal J z&=z''-2\frac{\tau'}\tau z'
 +\left[K_c-9\tau^2-2\frac{\tau''}\tau
                      +3\left(\frac{\tau'}\tau\right)^2\right]z,\\
G_-&=xy(\ell_0'+\ell_0^2-\tau^2)+S\ell_0+\tau E_{\rm aux}
                      +K_cxy/4+T_2/4+5\xi_1\xi_2/12,\\
R&=(v/2-ae)V_*+[-a\mathcal Jx+e\mathcal Jy]/8
             +3\tau(ay'+ex')/4-\tau'(ay+ex)/8+G_-/4,\\
B&=2(ag+ec)+(-2ae+3v)(a^2+e^2)-\delta(a^2-e^2)/2
       +\tau(aa'-ee')-ae\tau^2-a'e'-\tau(a'y+e'x)\\
 &\quad-3\delta(ay+ex)-\delta(x^2-y^2)-\tau^2xy/2\\
 &\quad+\frac{\delta^2}{\tau^2}[-2ae-ax+ey+v+xy/2]
       +\frac\delta\tau[-2(ae)'-a'x+e'y+v']+v\tau^2.
\end{split}
\]
The three real geometric scalars to be used are
\[
J_5=\int_0^L\frac w\tau(d_1-d_2)\,ds,
\qquad Z=\int_0^L\frac w\tau B\,ds,
\qquad K_{\rm new}=4\int_0^L\frac w\tau R\,ds.
\]
They depend on the specified geometry, frame, origin and \(k\), and contain
no unknown physical field.


Assume in addition
\[
K_{\rm new}=0,\qquad J_5+Z=0.                                      \tag{D0}
\]
Together with the stated \(\psi(L)=0\) and nowhere-zero \(\tau\), these
are the double-degenerate hypotheses. Retain the actual wall coefficients
\(f_{i,r}=[t^r]f_i(s,t)\) for \(2\le r\le7\), with their factorials
included. Thus \(f_{1,2}=a,f_{1,3}=b,f_{1,4}=c,f_{1,5}=d_1\) and
\(f_{2,2}=e,f_{2,3}=f,f_{2,4}=g,f_{2,5}=d_2\). The sixth and seventh
coefficients are arbitrary actual smooth periodic functions.

For every nonnegative integer \(j\), define
\(H_j=\operatorname{Im}(X+iY)^j\),
\(C_j=\operatorname{Re}(X+iY)^j\), and
\(r_\perp^2=X^2+Y^2\); thus \(H_0=0\), \(C_0=1\).

The following finite scalar prescription defines the new obstruction
before stating its properties. Every derivative in it acts on the
complete coefficient to its right.

For every integer \(j\), define \(h_j\); define the following scalar
operator and coefficient for positive even \(j\):
\[
h_j=\sqrt{\frac{|\tau(0)|}{|\tau(s)|}}e^{-(j+1)\psi(s)},\qquad
\mathcal L_j z=\frac{j(j+2)}{j+1}
 [\tau z'+(\tau'/2+(j+1)\delta)z],\quad
c_{j,1}=\frac{j(j+2)}{j+1}\tau .
\]
Only positive even \(j\) are used in the transport equations. Negative
parameter values used in the proof refer solely to rational coefficient
identities, not physical origins.

Define the geometric function and the periodic primitives
\[
\begin{split}
V_{\rm aux}&=\frac{(ae)'}{\tau}+\frac{a'x-e'y}{2\tau}
 +\frac{b'-f'}{4\tau}
 +\frac{\delta}{\tau^2}
       [2ae+ax-ey+(b-f)/2-xy/2]\\
 &\quad+\frac32(ay+ex)+\frac12(x^2-y^2),\\
\Lambda&=\frac w2(a^2-e^2),\qquad V=wV_{\rm aux},\\
I_0(s)&=\int_0^s\frac w\tau(d_1-d_2+B)\,dt,\qquad
I_R(s)=\int_0^s\frac w\tau R\,dt,\\
\Delta\Lambda&=\Lambda(s)-\Lambda(0),\qquad
\Delta V=V(s)-V(0).
\end{split}                                                       \tag{1}
\]
The integrands in (1) are evaluated at the integration variable \(t\).
For an even integer \(n\ge2\), a real constant \(C\), and
\(\ell_n=\ell_0-(n+1)\delta/\tau\), set
\[
Z_n(C)=w^{-1}\left[
 C-\frac{n(n+3)}{n+2}I_0
 -\frac{n^2(n+3)}{n+2}\Delta\Lambda
 -\frac{2n}{(n+1)(n+2)}I_R
 -\frac{n}{n+2}\Delta V\right].                                  \tag{2}
\]
In particular \(h_n Z_n(C)\) is retained as a full forced function,
including all of its derivatives.

We next define five real coefficient arrays. An array at relative degree
\(j\) is written \(\mathcal V_j=\{(c_{j,q},s_{j,q})\}_q\). It represents on the unit
normal circle
\[
 \sum_q[c_{j,q}\cos((n+q)\theta)+s_{j,q}\sin((n+q)\theta)] .
\]
Its homogeneous extension has degree \(n+j\).
Let \(\mathcal V_0\) have only \(q=0\), with pair \((0,1)\).
For \(j=1\) the only offset is \(q=1\); for \(j\ge2\) the allowed offsets
are \(2-j,4-j,\ldots,j\). Missing entries are zero. Coincident signed
frequencies are added, and zero sine modes are zero.

For a pair at offset \(q\), define
\[
T_q(c,s)=(c'+\ell_n c-\tau(n+q)s,\quad
          s'+\ell_n s+\tau(n+q)c).
\]
The operator \(T\) applies this to each pair. For functions \(u,v\), the
map \(M(u,v)\) sends a pair \((c,s)\) at \(q\) to the two contributions
\[
 q+1:\ \tfrac12(uc-vs,\ vc+us),\qquad
 q-1:\ \tfrac12(uc+vs,\ -vc+us).
\]
Let \(M_r=M(x,y)\), \(M_b=M(\xi_1,\xi_2)\), and
\(M_e=M(\eta_1,\eta_2)\). For \(a=0,\ldots,4\), put
\[
\begin{split}
\widehat Q_a={}&(a+1)M_r^aT^2
 +a(a+1)M_r^{a-1}M_bT+\tfrac{a+1}{4}K_cM_r^a\\
 &+\tfrac{a(a+1)}4 M_r^{a-1}M_e
 +\tfrac{5a(a-1)(a+1)}{24}M_r^{a-2}M_b^2
 +k^2{\bf1}_{a=0}\operatorname{Id}. 
\end{split}                                                       \tag{3}
\]
Terms with zero numerical prefactors are omitted before taking powers,
so no negative power is used.

Here are explicit finite wall sums. For integers \(0\le j<k\le6\) and
\(1\le h\le k-j\), set
\[
\begin{split}
D_{j,q,h}(n)&=\sum_{v=0}^h(-1)^{h-v}
 \binom{n+(j+q)/2}{v}\binom{(j-q)/2}{h-v},\\
A_{i,m,h}&=\sum_{\substack{a_1+\cdots+a_h=m\\a_\ell\ge1}}
                    \prod_{\ell=1}^h f_{i,a_\ell+1},\\
U_{1,k}&=\sum_{j=0}^{k-1}\sum_q\sum_{h=1}^{k-j}
 A_{1,k-j,h}D_{j,q,h}
 [\cos(h\pi/2)c_{j,q}+\sin(h\pi/2)s_{j,q}],\\
U_{2,k}&=\sum_{j=0}^{k-1}\sum_q\sum_{h=1}^{k-j}
 A_{2,k-j,h}D_{j,q,h}
 [\cos((q+h)\pi/2)c_{j,q}+\sin((q+h)\pi/2)s_{j,q}].
\end{split}                                                       \tag{4}
\]
An empty composition sum is zero. Generalized binomial notation in (4)
means the finite falling-factorial polynomial divided by the factorial;
all the actual section exponents at \(n\ge2\) are nonnegative integers.

For \(j=1,\ldots,5\), construct successively
\[
 G_j=-\sum_{a=0}^{j-2}\widehat Q_a\mathcal V_{j-2-a},\qquad
 (p^c_{j,q},p^s_{j,q})=
       \frac{(G^c_{j,q},G^s_{j,q})}{(j-q)(2n+j+q)}
 \quad(q=2-j,\ldots,j-2),                                      \tag{5}
\]
where the offsets in the last range increase by two. For \(j=1\) the
source and the particular list are empty. Take
\[
\begin{split}
(c_{j,q},s_{j,q})&=(p^c_{j,q},p^s_{j,q})\quad(q<j),\\
c_{j,j}&=-U_{1,j}-\sum_{q<j}p^c_{j,q},\\
s_{j,j}&=-\sin(j\pi/2)
  [U_{2,j}+\sum_{q<j}\sin(q\pi/2)p^s_{j,q}]\quad(j\text{ odd}),\\
s_{2,2}&=Z_n(C),\qquad s_{4,4}=0 .
\end{split}                                                       \tag{6}
\]
Thus all arrays in (5)--(6) are explicitly specified finite scalar
operations. In particular \(\mathcal V_5\) is included. Write
\(W_{n+j}\) for \(h_n\) times the homogeneous polynomial represented by
\(\mathcal V_j\).

Finally form
\[
\begin{split}
G_6&=-\sum_{a=0}^4\widehat Q_a\mathcal V_{4-a},\\
E_n(C)&=U_{1,6}+U_{2,6}
 +\frac{G^c_{6,-4}}{10(n+1)}
 +\frac{G^c_{6,0}}{6(n+3)}
 +\frac{G^c_{6,4}}{2(n+5)},\\
\Theta_n(C)&=\frac{n+5}{n+4}\int_0^L\frac{w^2}{\tau}E_n(C)\,ds,\\
J_7&=\int_0^L\frac{w^2}{\tau}(f_{1,7}+f_{2,7})\,ds,\\
B_n^{(2)}&=\int_0^L\frac{w^2}{\tau}\,
       \frac{E_n(0)|_{f_{1,7}=f_{2,7}=0}}{n}\,ds.
\end{split}                                                       \tag{7}
\]
The restriction in the last line is extraction of the lower-wall part
of the explicit coefficient expression; the original walls themselves
are not changed.

To give finite geometric exclusion tests, let
\(\mathfrak d(n)=(n+1)(n+3)(n+5)\), \(n_l=2+2l\) for \(0\le l\le8\),
and define
\[
 q_j=[t^j]\sum_{l=0}^8
   \mathfrak d(n_l)B_{n_l}^{(2)}
   \prod_{\substack{0\le m\le8\\m\ne l}}\frac{t-2m}{2(l-m)}
 \quad(0\le j\le8).                                             \tag{8}
\]
Define \(p_j\) by
\[
 \sum_{j=0}^8p_jt^j
   =J_7(t^3+15t^2+71t+105)+\sum_{j=0}^8q_jt^j.                 \tag{9}
\]
The condition \(H_{2,\mathrm{mon}}\) holds if either all \(p_j\),
\(j\ge1\), are nonnegative with at least one positive, all are nonpositive
with at least one negative, or all vanish and \(p_0\ne0\).

For a second condition let \(Q(t)=\sum q_jt^j\). If \(Q\ne0\), put
\[
 M=\max\{j:q_j\ne0\},\quad \epsilon_Q=\operatorname{sign}(q_M),
 \quad S_Q=\sum_{j<M}|q_j|,\quad
 R_Q=1+\frac{S_Q}{|q_M|},\quad
 C_Q=\sum_{j=0}^M|q_j|R_Q^j.
\]
If \(Q=0\), put \(\epsilon_Q=1,R_Q=1,C_Q=0\).
The condition \(H_{2,\mathrm{dom}}\) is
\[
                 \epsilon_QJ_7>C_Q/105.                         \tag{10}
\]
These conditions consist of finitely many specified derivatives,
integrals, arithmetic operations, and comparisons of the given
geometric data. No decision algorithm for arbitrary black-box smooth
functions is asserted.

**Theorem.** The following conclusions hold.

1. The construction (1)--(7) uses the complete original finite jet
   equations through the degree \(n+6\) compatibility, for every positive
   even \(n\), including \(n=2\). Its raw residual, before adding the
   degree-\(n+4\) free harmonic, is \((n+6)h_nE_n(C)\).
   Adding \(y(s)H_{n+4}\) and its complete degree-\(n+5\) response gives
   exactly
   \[
       \mathcal L_{n+4}y+(n+6)h_nE_n(C)=0.                       \tag{11}
   \]
   Equation (11) has a smooth periodic solution if and only if
   \(\Theta_n(C)=0\); when it has one, its arbitrary homogeneous constant
   is retained.

2. If \(O_j^{(1)}\) denotes the accepted first obstruction, normalized
   explicitly by
   \[
   O_j^{(1)}=\frac{j(j+3)}{j+2}
      \left[J_5+Z+\frac{K_{\rm new}}{2(j+1)(j+3)}\right],
   \]
   the full propagated constant response satisfies
   \[
       \Theta_n(C+\eta)-\Theta_n(C)=\eta O_{n+2}^{(1)}=0.
                                                                    \tag{12}
   \]
   All legal smooth periodic particular-representative changes give the
   same period. The exact evaluation is
   \[
       \boxed{\frac{\Theta_n}{n(n+5)/(n+4)}=J_7+B_n^{(2)}}.       \tag{13}
   \]
   In particular the seventh-wall term is a sum. The part of
   \(B_n^{(2)}\) involving sixth-wall coefficients is exactly
   \[
       4\int_0^L\frac{w^2}{\tau}(e f_{1,6}-a f_{2,6})\,ds .
                                                                    \tag{14}
   \]
   All remaining terms are given by the finite prescription (1)--(7);
   no unspecified residual is part of the definition.

3. The expression in (13) is the restriction to positive even integers
   of a single real rational function of \(n\), with
   \[
      \mathfrak d(n)[J_7+B_n^{(2)}]
              \text{ a polynomial of degree at most }8.        \tag{15}
   \]
   This is a proven upper bound, not a claimed exact generic degree.
   Formula (8) therefore gives exactly the coefficients of
   \(\mathfrak d(2+t)B_{2+t}^{(2)}\). There are no missing low-order or
   residue-class exceptions. A change of marked origin on the same
   oriented curve from \(0\) to \(b\) multiplies \(J_7\),
   \(B_n^{(2)}\), and all \(p_j,q_j\) by the common positive factor
   \(e^{-4\psi(b)}\); both conditions in (9)--(10) are consequently
   independent of this choice.

4. Every nonzero real projection of a hypothetical actual common field
   with \(F_1=F_2\) has a finite positive even origin \(n\) and must
   satisfy \(J_7+B_n^{(2)}=0\). The two actual real phases supply two
   distinct such origins after real constant elimination.
   \(H_{2,\mathrm{mon}}\) permits at most one positive even zero, and
   \(H_{2,\mathrm{dom}}\) permits none. Consequently
   \[
      \boxed{\text{(D0) and }(H_{2,\mathrm{mon}}\text{ or }
           H_{2,\mathrm{dom}})\quad\Longrightarrow\quad
             F_1\not\equiv F_2.}                               \tag{16}
   \]
   This is a new conditional exclusion of the stated original pair,
   with the fixed coefficient-one incident plane, original complete
   walls, and actual complete sources.

5. The dominance condition is compatible with arbitrary fixed lower
   data satisfying (D0) at the coefficient level: the seventh-wall sum
   alone can change \(J_7\) to either sign and arbitrary finite size.
   More precisely, relative to any already existing pair of smooth
   geometries satisfying all the stated geometric (D0) hypotheses, the
   first wall can be modified in an arbitrarily small collar by a
   \(C^1\)-small smooth perturbation which preserves the curve, the
   frame, all wall jets through six and their \(s\)-derivatives, and all
   the stated topological and exposure hypotheses, while prescribing
   \(J_7\) sufficiently far in the sign required by (10).
   This is a relative geometric compatibility statement. It asserts
   neither existence of a starting admissible (D0) geometry nor
   realization of an equal-data physical pair, and is not used to
   replace the given walls in (16).

All boundary expansions here are finite one-sided jets. No analytic wall,
convergent formal tower, genericity, density, or unconditional nonempty
family is asserted. Twist zeros, other angles, unrestricted (D0), and
general N/X/CB/SC uniqueness remain outside this theorem.

## proof
# Proof of the complete second obstruction and scoped exclusion

## 1. Accepted input and the exact finite-jet equation

The sole direct predecessor is fact 5c672a0e2a039ba2. Its full statement
and proof are used at their stated scopes: the complete conjugated
finite-jet equation, the first obstruction for every positive even
origin, its full inhomogeneous periodic equation, and the actual
two-real-origin entrance for the original coefficient-one plane.
Its predecessors e134fee5ad2d6fa8 and 2c98210dc59fde04 are not used outside
the scopes already included in that fact. No external theorem, computed
sample, unverified note, or independent helper result is a premise of
this proof.

Let rho=xX+yY, h=1-rho, Jrot=-Y partial_X+X partial_Y,
D=partial_s-tau Jrot, and beta=D rho=xi1 X+xi2 Y. In a sufficiently
small tube h>0. The accepted exact equation for W=h^(1/2)U is

 [Delta_perp+D(h^(-2)D)+k^2+Kc/(4h^2)
             +(D beta)/(2h^3)+5 beta^2/(4h^4)]W=0.             (P1)

Its wall substitutions are the original zero wall substitutions,
because h^(1/2) is a positive real unit. This multiplication also
preserves the leading section and the real physical span. We use it as
an exact change of finite jets; there is no assertion of PDE continuation
through material or convergence of a normal series.

Expand only the raising terms needed for the present row. The coefficient
of transverse degree a in the operator other than Delta_perp is

 Q_a=(a+1)rho^a D^2+a(a+1)rho^(a-1)beta D
      +(a+1)Kc rho^a/4+a(a+1)rho^(a-1)(D beta)/4
      +5a(a-1)(a+1)rho^(a-2)beta^2/24+k^2 1_(a=0).          (P2)

For example h^(-2) has coefficient (a+1)rho^a;
2 beta h^(-3)D has coefficient a(a+1)rho^(a-1)beta D;
the last coefficient is (5/4)binom(a+1,3).
A zero numerical coefficient is omitted before a negative power would
be read. Thus Q0 through Q4 in (P2) are the complete operators required,
including every potential and derivative term. The finite equations are

 Delta_perp W_(n+j)=-sum_(a=0)^(j-2) Q_a W_(n+j-2-a),
                         j=1,...,6,                         (P3)

with an empty sum for j=1 and W_n=h_n H_n.
In particular W_(n+5) is absent from the final PDE source but present
in both final wall substitutions.

## 2. The forced primitive and the first four solved rows

Write M=n+1 and ell=ell0-M delta/tau. The accepted first-row calculation
gives the canonical second section

 W_(n+2)=h_n{r_perp^2(p H_n+q C_n)+B_n C_(n+2)}
                         +z_n H_(n+2),
 p=-(ell'+ell^2-n^2 tau^2+k^2+Kc/4)/(4M),
 q=n(2tau ell+tau')/(4M)=-n delta/2,
 B_n=n[(f-b)/2+M ae].                                    (P4)

The first odd section is -n h_n[a C_(n+1)+e H_(n+1)].
The complete odd response to the last term in (P4) is
-(n+2)z_n[a C_(n+3)+e H_(n+3)]. Neither this function nor its
descendants will be removed.

For clarity the accepted full local first forcing is

 F_n=(d1-d2)+B+n Lcal+Sder/(n+3)
                         +2R/[(n+1)(n+3)],
 Lcal=delta(a^2-e^2)+tau(aa'-ee'),
 Sder=tau Vaux'+2delta Vaux.                             (P5)

Fact 5c672a0e2a039ba2 proves (P5) from the entire first finite row,
with the normalizations in its statement; it is not inferred from the
value of its periodic integral. It also proves

 (w/tau)Lcal=[w(a^2-e^2)/2]',
 (w/tau)Sder=(w Vaux)',
 L_(n+2) z_n=-n(n+4)h_n F_n,                             (P6)

where L_j here denotes the scalar operator mathcal L_j in the statement.
The complete solution of this forced equation is

 z_n=h_(n+2)[C-kappa_n integral_0^s (w/tau)F_n],
 kappa_n=n(n+3)/(n+2).                                  (P7)

Use (P5)--(P6) to perform only the two exact-derivative integrations.
This gives

 integral_0^s (w/tau)F_n
   =I0+n DeltaLambda+DeltaV/(n+3)
                              +2IR/[(n+1)(n+3)].        (P8)

Since h_(n+2)/h_n=w^(-1), (P7)--(P8) give exactly (2).
The periods of I0 and IR are respectively J5+Z and Knew/4. On (D0)
they vanish, and the other two differences in (P8) are periodic
functions by their explicit endpoint definitions. All constants C
therefore remain available, and every coefficient in (2) is smooth and
periodic. This proves the required periodicity without replacing z_n
by a homogeneous solution.

## 3. Verification of the real harmonic prescription

In the array calculations and denominator tables, V_j denotes the
array mathcal V_j in the statement. The scalar potential in (P4)
has been written out as k^2+Kc/4 to distinguish it from the array V0.

For a homogeneous function of degree d=n+j with angular frequency
m=n+q, the transverse Laplacian on the unit circle multiplies its
angular coefficient by

 d^2-m^2=(j-q)(2n+j+q).                                (P9)

For n>=2 and q=2-j,4-j,...,j-2 these factors are positive.
The smallest variable factor is 2(n+1). The homogeneous extension is
a polynomial: equivalently its complex angular factor has exponents

 A=n+(j+q)/2,   B=(j-q)/2

in (X+iY)^A(X-iY)^B, both nonnegative integers. This observation
only defines the real cosine and sine basis; all coefficient
operations in the statement are real. It includes signed frequencies
at n=2 and zero sine modes, without treating duplicate tags as
independent polynomials.

On the unit circle D acts on a real pair as
(c'-tau m s,s'+tau m c). Dividing W by h_n adds ell to each derivative,
which is exactly T_q. The four elementary products of cos(theta) and
sin(theta) with cos(m theta) and sin(m theta) give the two shifts in
M(u,v). Applying them to rho, beta, and D beta gives (3) directly
from (P2), in the displayed order. In particular T^2 differentiates
ell, tau, the wall functions, and every primitive as required.

At the first ray v1=(1,0), with wall direction w1=(0,1), the
degree-(n+j) complex angular factor at v1+u w1 is

 (1+iu)^(n+(j+q)/2)(1-iu)^((j-q)/2).

Its coefficient of u^h is i^h D_(j,q,h), by the binomial theorem.
At the second ray v2=(0,1), with the actual graph direction
w2=(-1,0), the same expression is multiplied by
sigma_n i^q, where sigma_n=(-1)^(n/2).
Replacing u by f_i(s,t)/t, and extracting total degree n+k, gives
precisely the finite composition coefficient A_(i,k-j,h).
Thus the exact lower wall shifts satisfy

 S_(1,k)=h_n U_(1,k),    S_(2,k)=sigma_n h_n U_(2,k).     (P10)

All terms with j<k occur in (4). This also proves there is a single
rational formula across the two even residue classes.

Dividing the source coefficient in (P3) by (P9) proves (5).
The first ray value of the particular is sum p^c. The cosine
harmonic has first ray value one, so (6) fixes its coefficient.
For odd j the second ray value of the sine harmonic, divided by
sigma_n, is sin(j pi/2)=1 or -1. The cosine modes vanish on this
ray. This gives the odd line of (6), uniquely.

At j=2, the construction just checked agrees with (P4); its only free
harmonic is z_n H_(n+2). At j=3, odd uniqueness gives the accepted
complete third section including its z_n response.
At j=4, the compatibility of the two ray values is exactly the complete
first obstruction equation in (P6), which (2) solves.
The choice s_(4,4)=0 fixes one periodic particular section. At j=5,
odd uniqueness again imposes both full wall values. Therefore the
prescription solves every required lower PDE and both wall substitutions
through n+5. It does not assume existence of an infinite formal field.

## 4. The whole degree n+6 projection and seventh- and sixth-wall terms

Let r=n+6. If Q is homogeneous of degree r, integration by parts on
[0,pi/2] gives

 P_r(Delta_perp Q)=r[Q(v1)-sigma_r Q(v2)],
 P_r F=integral_0^(pi/2) sin(r theta)F(cos theta,sin theta)dtheta,
 sigma_r=cos(r pi/2)=-sigma_n.                          (P11)

Indeed on the unit circle Delta_perp Q=Q_(theta theta)+r^2 Q,
the endpoint sine values vanish, and the endpoint cosines give (P11).
Thus the necessary and sufficient compatibility of a polynomial
solution of the final PDE with ray values -S1,-S2 is
P_r(source)+r(S1-sigma_r S2)=0. Sufficiency also follows from (P9):
the source has only frequencies of magnitude at most r-2; its
particular polynomial is fixed by those divisions, a cosine harmonic
fixes the first ray, and (P11) fixes the second. A sine harmonic
remains free.

In G6 the offsets are -4,-2,0,2,4. All sine projections vanish.
For a cosine frequency m=n+q, product-to-sum integration gives

 P_r cos(m theta)
  =[1-cos((r+m)pi/2)]/[2(r+m)]
   +[1-cos((r-m)pi/2)]/[2(r-m)].                       (P12)

The nonzero offsets are exactly -4,0,4, with respective values

 r/[10(n+1)],   r/[6(n+3)],   r/[2(n+5)].              (P13)

The zero-frequency value and n=2's negative frequency are already
included in this formula. Equations (P10)--(P13) show that the complete
raw residual is r h_n E_n(C), exactly as defined in (7).
In particular it includes U_(1,6) and U_(2,6), hence W_(n+5).

The seventh coefficients cannot have entered an earlier section or a
PDE operator. Their only occurrence is the first displacement of
W_n. Direct differentiation gives

 partial_Y H_n(1,0)=n,
 (-partial_X)H_n(0,1)=n sigma_n.

Because sigma_r=-sigma_n, their whole residual is
n(n+6)h_n(f17+f27). Thus E_n contains exactly
n(f17+f27); extracting those coefficients gives (13) and its sum sign.

For completeness the sixth coefficients also have a closed contribution.
They enter W_(n+5) only through W_n's first wall shifts, producing

 -n h_n[f16 C_(n+5)+f26 H_(n+5)].

Their two final derivatives contribute
n(n+5)h_n(e f16-a f26) to the combined lower wall shift.
The only other final occurrences are the first shifts of
W_(n+1)=-n h_n[a C_(n+1)+e H_(n+1)], which contribute
-n(n+1)h_n(e f16-a f26).
The difference in the combined lower wall shift is
4n h_n(e f16-a f26). The raw angular residual multiplies that
shift by n+6, so its contribution is
4n(n+6)h_n(e f16-a f26). No sixth coefficient occurs in the final
PDE source through W_(n+4). Dividing this raw contribution by
n(n+6)h_n and integrating with w^2/tau proves (14).

## 5. New harmonic transport, constants, and representative invariance

Put j=n+4 and add y H_j to the degree-j section. Its full next response
is -j y[a C_(j+1)+e H_(j+1)]. This is harmonic, and its two coefficients
are forced by the quadratic-wall displacements of yH_j.
The final source contribution is -Q0(yH_j).
Its cosine coefficient is j(2tau y'+tau'y), whose angular projection
is multiplied by (j+2)/[2(j+1)].
The combined two wall shifts contribute j delta y, multiplied by j+2
in the raw residual; the quadratic products cancel.
Their sum is exactly

 L_j y=j(j+2)/(j+1)[tau y'+(tau'/2+(j+1)delta)y].        (P14)

This proves (11), including the full n+5 response. Since L_j h_j=0,
the entire solution of this row is

 y=h_j[C4-integral_0^s (n+6)h_n E_n(C)/(c_(j,1)h_j)] . (P15)

Every homogeneous constant C4 is retained.
The integrand has period integral Theta_n(C), because
h_n/h_(n+4)=w^2 and c_(n+4,1)=(n+4)(n+6)tau/(n+5).
Consequently (P15) is periodic exactly when Theta_n(C)=0.
The preceding polynomial sufficiency argument then constructs the
degree n+6 section, still with its own arbitrary sine harmonic.

We now compute the response to C before selecting C=0 for the period.
Set m=n+2 and replace C by C+eta in the full five sections.
The complete difference chain is:

 degree m:       eta h_m H_m;
 degree m+1:    -eta m h_m[a C_(m+1)+e H_(m+1)];
 degree m+2:     eta times the accepted canonical second section
                 for origin m, with its additional H_(m+2)
                 coefficient zero;
 degree m+3:     eta times the accepted complete canonical third
                 section for that origin.

To check the third line, its only PDE source is -Q0(eta h_m H_m).
The inverse factor in (5) is 4(m+1), exactly the accepted second
particular factor. Both ray values are its complete origin-m lower
shifts, and the additional sine harmonic is zero in both prescriptions.
Thus the polynomials coincide. For the fourth line the sources are
-Q0 of the entire degree m+1 difference and -Q1 of the degree m
difference, and both wall values include that just-matched degree m+2
section. Odd uniqueness proves equality with the entire third
section, not only its leading harmonic.
This verifies all propagated states through n+5.

It follows, in this fixed real harmonic prescription, that the raw
residual difference is exactly eta times the accepted raw first
residual R_m^(1). With a different smooth periodic particular
prescription, the degree m+2 comparison can instead differ by
chi(s)H_(m+2). Its degree m+3 comparison then differs by
-(m+2)chi[a C_(m+3)+e H_(m+3)], and (P14) adds
L_(m+2)chi to the raw residual. The normalization is the same
c_(m+2,1)h_(m+2) as in the accepted definition of O_m^(1).
The derivative contribution has period

 integral_0^L L_(m+2)chi/(c_(m+2,1)h_(m+2))
       =integral_0^L (chi/h_(m+2))'=0.                 (P16)

Thus the exact change is eta O_m^(1), with no extra degree factor.
On (D0) the accepted formula gives O_m^(1)=0 for every positive
even m, proving (12).

A legal representative change at degree n+2 is paid by subtracting
the same periodic function from its free coefficient. This keeps
the full degree n+2 section unchanged; the complete degree n+3
section is then unchanged by odd uniqueness. Any remaining
degree n+4 difference is a periodic sine harmonic, whose full
n+5 response and zero-period transport are given by (P14)--(P16).
An independent change of the integration constant is exactly the
chain just computed. This covers all legal periodic representatives.
It justifies selecting C=0 in (7) while keeping the entire particular
function (2). It says nothing about any n+8 row.

## 6. Rational degree dependence and the two removable even factors

In this section n is an algebraic parameter in the explicitly printed
coefficient formulas. The functions I0,IR,DeltaLambda,DeltaV and all
geometric data are independent of n. Formula (2) has denominator
dividing (n+1)(n+2). T is affine in n, all M maps are independent of n,
and each wall coefficient D_(j,q,h) is polynomial of degree at most h.
Derivatives in s do not add n denominators.

Write A_r=n+r. The complete frequency-resolved denominator audit is

 row    particular offsets        particular denominator bounds     harmonic bound
 V2     0                         A1                                A1 A2
 V3     -1,1                      A1, A2                            A1 A2
 V4     -2,0,2                    A1, A1 A2, A1 A2 A3               A1 A2 A3
 V5     -3,-1,1,3                 A1, A1 A2, A1 A2 A3,
                                  A1 A2 A4                          A1 A2 A3 A4.       (P17)

Each entry can be checked before any cancellation between unrelated
coefficients. For V4 offset -2 only Q2V0 can reach it; its division
introduces A1. At offset 0, Q0V2 can use only V2 offset 0, and the
other sources are regular or have A1; its division introduces A2.
At offset 2, the full V2 harmonic can occur, with A1 A2, and the
division introduces A3. For V5 the sources at offsets -3,-1,1,3
have respectively bounds 1,A1,A1 A2,A1 A2; their new divisions
introduce A1,A2,A3,A4. In the last two entries a common A1 A2
bound includes all relevant lower sources. The harmonic bounds
follow by the linear wall sums from already constructed sections.
For V2 its cosine harmonic is actually polynomial, but the sine
harmonic has the stated A1 A2 bound.

Before the final angular divisions, the selected G6 offsets
-4,0,4 have denominator bounds 1,A1 A2,A1 A2 A3.
After (P13) their bounds are A1,A1 A2 A3,A1 A2 A3 A5.
The wall terms have bound A1 A2 A3 A4. Thus the product A1...A5
clears E_n, without any repeated factor.

We can remove A4 pointwise by using the full fifth-section derivatives.
Let g^c_q,g^s_q be the coefficients of G5. Direct substitution of
the harmonic coefficients in (6) gives

 D1=partial_(w1)W_(n+5)(v1)/h_n
    =-(n+5)U_(2,5)-g^s_(-3)/(2A1)+g^s_(-1)/6
                              -g^s_1/(2A3)+g^s_3/2,
 D2=partial_(w2)W_(n+5)(v2)/(sigma_n h_n)
    =(n+5)U_(1,5)+g^c_(-3)/(2A1)+g^c_(-1)/6
                              +g^c_1/(2A3)+g^c_3/2.     (P18)

Here is the complete sign and division check. Put d=n+5,m=n+q.
The first derivative multiplies each particular sine coefficient
by m-d sin(q pi/2); the second multiplies each particular cosine
coefficient by d-m sin(q pi/2). Divide by (d-m)(d+m).
For q=-3,-1,1,3 the values of sin(q pi/2) are 1,-1,1,-1.
The resulting first factors are -1/(2A1),1/6,-1/(2A3),1/2;
the second factors are 1/(2A1),1/6,1/(2A3),1/2.
The remaining harmonic terms are the two U terms printed in (P18).
This checks the actual direction w2=-partial_X as well.

In U_(1,6)+U_(2,6), the entire j=5 contribution is a D1+e D2.
The other terms use only V0 through V4. By (P17)--(P18) all of
them have denominator dividing A1 A2 A3. The final bulk adds A5,
so

 d_star(n)=A1 A2 A3 A5 clears E_n pointwise.            (P19)

For growth, V0 is O(1), V1 is O(n), and (2) is O(n^2).
Inductively a source Q_a V_l increases growth by at most two powers,
a particular inverse reduces it by one, and a wall shift from l
to j multiplies by a polynomial of degree at most j-l.
Thus V_j=O(n^j) for j<=5. The final wall sum is O(n^6),
and the final projected source divided by n+6 is O(n^5).
Consequently E_n=O(n^6).

The apparent factor 1/n in (7) is removable. At the algebraic
parameter n=0 the complete physical polynomial sections vanish:
H0=0, Z0(0)=0, all particular inverse factors are nonzero,
odd two-ray solutions are unique, and the even free sine coefficients
have been set to zero. Coincident signed frequencies must first be
combined, which is legitimate because their inverse multipliers agree.
This proves E_0(0)=0 for every s. The same argument includes the
seventh coefficients. Therefore d_star E_n(0)/n is a polynomial
of degree at most nine. Integrating its finitely many coefficients
against w^2/tau preserves this assertion.

The remaining even factor A2 disappears after the periodic integral.
This is a Laurent-residue argument about finite rational formulas,
not a claim of a negative physical origin or a ray identity for
arbitrary real n. Take the coefficient residues at n=-2, and then
combine their signed harmonics at that even integer. Every possible
pole is simple by (P17). Multiplication by h_n is analytic in n
and periodic in s.

The relative degree-0 and degree-1 sections have no pole.
In V2 only Z_n can have a pole at -2; its sine frequency n+2
specializes to zero, so the entire degree-zero residue polynomial
vanishes. The other V2 sector has denominator A1 and is regular.

In V3 the potentially singular particular at q=1 has degree one
and frequency -1. Its q=3 cosine correction subtracts its cosine
coefficient, and its q=3 sine correction adds its sine coefficient.
Thus its residues cancel using cos(-theta)=cos(theta) and
sin(-theta)=-sin(theta). The full Z_n response has the prefactor
n+2, so is regular. The complete degree-one residue is zero.

In V4 the q=-2 sector is regular. The potentially singular q=0
sector has degree two and frequency -2. The q=2 sine residue has
frequency zero and is physically zero. No q=2 cosine pole survives:
the only possible source is Q0 on Z_n H_(n+2), whose cosine
coefficient contains the factor n+2. Explicitly T^2 applied to a
pure sine coefficient s has cosine coefficient
-(n+2)[2tau s'+(tau'+2ell_n tau)s]. This cancels its simple pole.
The q=4 harmonic can have frequency two. Hence the whole V4
residue, after multiplication by h_(-2), is a homogeneous degree-two
polynomial. Its Laplacian and its two ray values vanish, because
the full lower residues vanish. It must be chi(s)H2 for a smooth
periodic chi.

The V5 residue is also a genuine degree-three polynomial. Its
q=-3 sector, the only frequency whose absolute value could exceed
three, is regular at -2. All remaining signed frequencies have
absolute value at most three. Its PDE source has zero residue
because the full V3 and V2 residues vanish. Its two boundary
values come solely from the quadratic shifts of chi H2.
Odd uniqueness therefore gives exactly
-2chi[a C3+e H3].

The complete final raw residue is consequently L2 chi, by (P14).
This residue has a homogeneous degree-two PDE source, so the
specialized angular projection is legitimate. In particular the
otherwise excessive source offsets q=-4,-2 have no pole at -2;
only the polynomial residue is projected. The coefficients in (P13)
at this even integer agree with its actual Green integral.
Regular parameter changes of ray factors cannot create a pole,
since all coefficient poles are simple.

The normalizing denominator at -2 is c_(2,1)h2, which is nonzero,
and its periodic integral of the residue is
integral (chi/h2)'=0. The scalar relating Theta_n to the normalized
integral E_n/n is n(n+5)/(n+4), whose value at -2 is -3, also
nonzero. Thus the integrated rational function in (13) has zero
residue at -2. Cancelling A2 in its denominator proves (15):
the resulting degree is at most eight over
mathfrak d(n)=A1 A3 A5. The seventh term is constant in n and
does not affect any of these removability arguments.

This proof establishes polynomiality and the degree bound before any
evaluation at finitely many n. The nine values in (8) recover that
already-proved polynomial by the explicit Lagrange formula; they do not
supply an inference from finite samples to all degrees.

## 7. Change of marked origin

Keep the oriented curve and its actual frame fixed and choose a new
marked origin b. Then psi_b(s)=psi(s)-psi(b) and

 w_b=e^(-2psi(b))w,
 h_j^b=alpha_j h_j,
 alpha_j=sqrt(|tau(b)|/|tau(0)|) exp((j+1)psi(b)).       (P20)

Each alpha_j is a positive constant in s. Formula (P7), with lower
limit b and the new normalization, gives

 z_n^b(0;s)=alpha_n z_n^0(0;s)
     +alpha_n kappa_n h_(n+2)(s)
                         integral_0^b(w/tau)F_n.       (P21)

The second term is a full constant column, whose period is zero
on (D0) by Section 5. All its descendants must be included for
that conclusion. The remaining leading column scales by alpha_n,
while its new period denominator scales by alpha_(n+4).
Thus Theta_n^b=e^(-4psi(b))Theta_n^0.
J7 has that same factor directly from its weight, hence so does B2.
Every coefficient in (8)--(9) has the same positive scaling.
The sign and radius in (10) are invariant, C_Q scales by that factor,
and J7 does as well. Both finite conditions are independent of the
marked origin. The zero conditions in (D0) are also preserved.

## 8. The finite coefficient tests and the actual original pair

Let P(t)=mathfrak d(2+t)[J7+B_(2+t)^(2)].
By Section 6 this is exactly the polynomial (9). Under either
nonconstant alternative of H2_mon it is strictly monotone on
t>=0: each nonconstant power is increasing, and at least one
coefficient has the common strict sign. Under its constant alternative
it has no zero. Since mathfrak d(n)>0 for n>=2, there is at most
one positive even zero of the normalized period.

For H2_dom, write Q(t)=sum q_jt^j. For 0<=t<=R_Q,
|Q(t)|<=C_Q and mathfrak d(2+t)>=mathfrak d(2)=105. Hence

 epsilon_Q P(t)>=105 epsilon_Q J7-C_Q>0.             (P22)

For nonconstant Q and t>=R_Q>=1,

 epsilon_Q Q(t)>=|q_M|t^M-S_Q t^(M-1)>0,             (P23)

because |q_M|R_Q=|q_M|+S_Q.
For nonzero constant Q its signed value is positive; for Q=0 it is
zero. In every case the signed J7 term is positive by (10).
Thus P has no zero for t>=0. This proves the dominance claim by
finite inequalities on explicitly specified coefficients.

Now suppose the two actual complete complex far fields agree.
Fact 5c672a0e2a039ba2 supplies a common one-sided jet on the exposed
curve for the original fields, and gives a finite even origin
for every nonzero real projection. Its leading section is
alpha h_n H_n for a nonzero real constant alpha. Divide this
projection by alpha solely for calculating its normalized necessary
row. Its actual coefficients obey the complete equations in
Sections 1--5, including some constant C and its actual periodic
degree n+4 amplitude. Equation (P15) forces Theta_n=0, hence
J7+B_n^(2)=0.

The real span of Re U1 and Im U1 has dimension two by the accepted
unit-plane-at-infinity entrance. If two independent real elements
have the same leading degree n, their leading coefficients are
alpha1 h_n and alpha2 h_n with real constants. Subtracting
(alpha2/alpha1) times the first from the second leaves a nonzero
actual real projection with a strictly larger finite first degree.
Thus two distinct positive even origins always occur.
They contradict either finite condition just proved. This establishes
(16) for the given original pair, without modifying its walls,
sources, wave, or measurement. The dominance test already excludes
one nonzero projection, but the same accepted two-origin consumer
also applies to it.

## 9. Compatibility of the new condition with fixed lower geometry

The lower expression B2 uses no seventh coefficient by Sections 3--4.
The old (D0) data use only wall orders through five. For a nonnegative
smooth periodic function chi not identically zero, set

 c_chi=integral_0^L (w^2/tau)chi .

Because tau has one constant sign on the connected circle, c_chi
is nonzero. Changing f17 by lambda chi changes only
J7 by lambda c_chi, with every q_j fixed. Thus at the level of
coefficient data (10) can be achieved for either required sign by
a sufficiently large finite lambda. It is not forced to fail by (D0).

Here is a relative geometric implementation, with no starting geometry
asserted to exist. Suppose a pair of complete smooth walls satisfying
the geometric hypotheses and (D0) is given. Use its existing embedded
tube, and choose smooth compactly supported cutoff functions b,b0,
both equal to one near zero. For a fixed finite lambda, let
epsilon>0 be sufficiently small and define in that tube

 (s,X,Y) maps to
 (s,X,Y+lambda chi(s)X^7 b(X/epsilon)
                          b0((Y-f1(s,X))/epsilon)).               (P24)

Its Y derivative is 1+O(|lambda|epsilon^6), uniformly on the compact
s circle. For small epsilon it is strictly positive; on each Y line
it is the identity outside a compact interval and is therefore
bijective. The full map keeps s and X fixed, has a smooth inverse
from its nonzero Y derivative, and equals the identity near the
tube boundary. Extending it by the identity defines a global smooth
diffeomorphism of physical space through the tube chart.

Apply this diffeomorphism only to the first obstacle; leave the second
wall fixed. On the first graph, b0(0)=1, so its new graph is exactly

 f1_lambda(s,t)=f1(s,t)+lambda chi(s)t^7 b(t/epsilon).       (P25)

All its transverse jets through six, with every s derivative, are
unchanged at t=0. The seventh coefficient changes by lambda chi.
In particular the intersection curve, both normals on it, their
adapted frame and x,y,tau are unchanged exactly, as are (D0) and
every coefficient q_j. The displacement is O(|lambda|epsilon^7)
and its first derivatives are O(|lambda|epsilon^6) plus bounded
s-derivative terms of order epsilon^7. Thus it is arbitrarily
C1-small for that prescribed finite seventh jet.

A global diffeomorphism preserves nonempty bounded material, its
path connectedness, connected complete embedded boundary, one-sided
smoothness, and connected own exterior for the first obstacle.
The second retains its original properties. Exposure to the unbounded
common fluid can be checked without assuming it is preserved by an
arbitrary pair perturbation. Cover the compact curve by finitely many
transverse chart neighborhoods. In each choose a fluid point on a
sufficiently short positive diagonal X=Y>0, and choose a path from
that point through the old unbounded common exterior to a fixed
exterior point. The finitely many compact path pieces avoid the
walls and the curve, so have positive distance from them.
Take the support of (P24) thinner than that distance.
Those paths and their endpoints are untouched.

For the changed local charts, f1_lambda=O(t^2), f2=O(t^2), and their
slopes remain uniformly small. The connected local common-fluid
quadrant therefore contains the short positive diagonal and connects
to its untouched anchor. One can also see the fluid inequalities
directly on X=Y=t>0: Y-f1_lambda(s,X)>0 and
X+f2(s,Y)>0 for small t, uniformly in s. Consequently the local
quadrant still joins the unbounded common exterior, and every curve
point remains on its boundary. The transverse orthogonality and
nowhere-zero twist along the curve persist exactly.

Choosing lambda to meet (10), followed by a sufficiently small
epsilon, proves the relative compatibility statement.
It does not produce a starting closed-loop (D0) geometry, claim that
a given original pair satisfies the inequality, construct an
equal-data field, or change the original pair in the exclusion
argument of Section 8. No genericity, density, or general uniqueness
conclusion follows from this relative freedom.

All steps use finite one-sided coefficients and accepted physical
entrance results. The full second period, its invariances, its
all-even finite formula, and the conditional new original-pair
exclusion are thereby established at the stated scope.

## intuition
The full finite real harmonic jet response gives a second periodic scalar whose free-constant dependence descends to the already-zero first obstruction. Exact frequency tracking and periodic transport residues leave a finite rational sequence; explicit finite polynomial tests exclude the two distinct actual unit-plane origins.

exec
/bin/bash -lc 'cat ../fact_graph/facts/5c672a0e2a039ba2.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: 5c672a0e2a039ba2
problem_id: cb-uniqueness-20261010t153933z
author: max2
predecessors: [e134fee5ad2d6fa8, 2c98210dc59fde04]
glossary_introduces: {}
external_refs: []
---

## statement
# Nondegenerate orthogonal-loop exclusion for the original pair

Fix \(k>0\) and \(d\in\mathbb S^2\), and keep the coefficient-one incident
plane \(p(x)=\exp(ikd\cdot x)\). For \(j=1,2\), let \(D_j\subset\mathbb R^3\)
be a nonempty bounded open obstacle with path-connected material, connected
complete compact embedded one-sided \(C^\infty\) boundary \(\Gamma_j\), and
connected own exterior \(G_j=\mathbb R^3\setminus\overline{D_j}\).
Let \(U_j=p+s_j\) be its actual sound-soft field, locally \(H^1\) up to the
wall, with \((\Delta+k^2)U_j=0\) in \(G_j\), zero trace on all of
\(\Gamma_j\), and outgoing scattered field \(s_j\). Write its complete
complex far field in the convention
\[
s_j(R\omega)=\frac{e^{ikR}}{4\pi R}F_j(\omega)+O(R^{-2}),
\qquad \omega\in\mathbb S^2.
\]
Let \(E\) denote the unbounded connected component of \(G_1\cap G_2\), and
let \(\nu_j\) point from material into the own fluid.

Assume \(\Gamma_1\cap\Gamma_2\cap\partial E\) contains a smooth embedded
closed curve \(\gamma\) on which \(\nu_1\cdot\nu_2=0\). Fix an origin on
this curve and its arclength parameter \(s\in\mathbb R/(L\mathbb Z)\), with
\(L>0\), oriented by \(T=\gamma'=\nu_1\times\nu_2\). Put
\(e_1=\nu_2\), \(e_2=\nu_1\). Define real smooth periodic functions
\(x,y,\tau\) by
\[
T'=xe_1+ye_2,\qquad e_1'=-xT+\tau e_2,
\qquad e_2'=-yT-\tau e_1.
\]
Here \(x,y\) are curvature components. Assume \(\tau(s)\ne0\) everywhere.
In the tube
\[
\Phi(s,X,Y)=\gamma(s)+Xe_1(s)+Ye_2(s),
\]
use the actual original wall graphs
\[
\Gamma_1:(X,Y)=(t,f_1(s,t)),\qquad
\Gamma_2:(X,Y)=(-f_2(s,t),t),
\]
where
\[
\begin{split}
f_1&=a t^2+b t^3+c t^4+d_1t^5+O(t^6),\\
f_2&=e t^2+f t^3+g t^4+d_2t^5+O(t^6).
\end{split}
\]
The letters \(a,b,c,d_1,e,f,g,d_2\) denote smooth real periodic Taylor
coefficients, with their factorial denominators included. In particular
\(d_1,d_2\) here are functions, not the obstacles. All higher actual wall
coefficients are retained. A prime below always means \(d/ds\).

Define
\[
\begin{gathered}
\delta=b+f,\quad v=(f-b)/2,\quad
\psi(s)=\int_0^s\delta(t)/\tau(t)\,dt,\quad w=e^{2\psi},
\qquad \psi(L)=0,\\
K_c=x^2+y^2,\quad V_0=k^2+K_c/4,\quad
\ell_0=-\tau'/(2\tau),\\
\xi_1=x'-\tau y,\quad \xi_2=y'+\tau x,\quad
\eta_1=\xi_1'-\tau\xi_2,\quad \eta_2=\xi_2'+\tau\xi_1,\\
S=x\xi_2+y\xi_1,\quad E_{\rm aux}=x\xi_1-y\xi_2,
\quad T_2=x\eta_2+y\eta_1.
\end{gathered}
\]
Thus \(w\) is positive and periodic. The scalar \(E_{\rm aux}\) is distinct
from the common exterior \(E\). For a smooth real function \(z\), set
\[
\begin{split}
V_*&=V_0-\tau^2-\frac{\tau''}{2\tau}
                         +\frac{3(\tau')^2}{4\tau^2},\\
\mathcal J z&=z''-2\frac{\tau'}\tau z'
 +\left[K_c-9\tau^2-2\frac{\tau''}\tau
                      +3\left(\frac{\tau'}\tau\right)^2\right]z,\\
G_-&=xy(\ell_0'+\ell_0^2-\tau^2)+S\ell_0+\tau E_{\rm aux}
                      +K_cxy/4+T_2/4+5\xi_1\xi_2/12,\\
R&=(v/2-ae)V_*+[-a\mathcal Jx+e\mathcal Jy]/8
             +3\tau(ay'+ex')/4-\tau'(ay+ex)/8+G_-/4,\\
B&=2(ag+ec)+(-2ae+3v)(a^2+e^2)-\delta(a^2-e^2)/2
       +\tau(aa'-ee')-ae\tau^2-a'e'-\tau(a'y+e'x)\\
 &\quad-3\delta(ay+ex)-\delta(x^2-y^2)-\tau^2xy/2\\
 &\quad+\frac{\delta^2}{\tau^2}[-2ae-ax+ey+v+xy/2]
       +\frac\delta\tau[-2(ae)'-a'x+e'y+v']+v\tau^2.
\end{split}
\]
The three real geometric scalars to be used are
\[
J_5=\int_0^L\frac w\tau(d_1-d_2)\,ds,
\qquad Z=\int_0^L\frac w\tau B\,ds,
\qquad K_{\rm new}=4\int_0^L\frac w\tau R\,ds.
\]
They depend on the specified geometry, frame, origin and \(k\), and contain
no unknown physical field.

Here is a finite-row definition of the obstruction in the theorem. It is
given before its evaluation, to fix its normalization independently of
the proposed formula. Let \(n\ge2\) be any even integer. For every integer
\(j\ge0\) define \(H_j,C_j\), and for every positive even integer \(j\)
define \(h_j\), by
\[
H_j=\operatorname{Im}(X+iY)^j,\quad
C_j=\operatorname{Re}(X+iY)^j,\quad r_\perp^2=X^2+Y^2,
\quad h_j=\sqrt{\frac{|\tau(0)|}{|\tau(s)|}}e^{-(j+1)\psi(s)},
\quad A=h_n.
\]
In particular \(H_0=0,C_0=1\). Put \(\rho=xX+yY\),
\(h=1-\rho\), \(J_{\rm rot}=-Y\partial_X+X\partial_Y\),
\(D=\partial_s-\tau J_{\rm rot}\), and \(\beta=D\rho\).
All operator products act on everything to their right. Define the
homogeneous-degree-preserving, raising-one and raising-two operators
\[
\begin{split}
L_0&=D^2+V_0,\\
L_1&=2\rho D^2+2\beta D+K_c\rho/2+(D\beta)/2,\\
L_2&=3\rho^2D^2+6\rho\beta D+3K_c\rho^2/4
                          +3\rho(D\beta)/2+5\beta^2/4.
\end{split}
\]
Construct homogeneous polynomials \(W_n,W_{n+1},W_{n+2},W_{n+3}\), with
smooth periodic coefficients, by \(W_n=AH_n\) and
\[
\Delta_\perp W_{n+1}=0,\quad
\Delta_\perp W_{n+2}=-L_0W_n,\quad
\Delta_\perp W_{n+3}=-L_0W_{n+1}-L_1W_n.
\]
At each degree impose the full Taylor substitution of both stated wall
graphs to that degree, with all degrees below \(n\) zero. The odd sections
are unique. For the even section fix the representative with no additional
\(H_{n+2}\) summand:
\[
\begin{gathered}
M=n+1,\quad \ell=A'/A=\ell_0-(n+1)\delta/\tau,\quad
C_\tau=2\tau\ell+\tau',\\
p_n=-[\ell'+\ell^2-n^2\tau^2+V_0]/(4M),\quad
q_n=nC_\tau/(4M),\quad B_n=n[v+M ae],\\
W_{n+2}=A\{r_\perp^2(p_nH_n+q_nC_n)+B_nC_{n+2}\}.
\end{gathered}
\]
This construction is well defined: \(A\) solves the first compatibility
equation, as the proof shows. It is a finite polynomial construction; no
infinite formal solution is required.

Let \(r=n+4\), \(\sigma=(-1)^{n/2}\), and
\[
\begin{split}
S_1&=[t^r]\sum_{j=n}^{n+3}W_j(s,t,f_1(s,t)),\\
S_2&=[t^r]\sum_{j=n}^{n+3}W_j(s,-f_2(s,t),t),\\
\mathscr F&=-L_0W_{n+2}-L_1W_{n+1}-L_2W_n,\\
\mathscr P_rQ&=\int_0^{\pi/2}\sin(r\theta)
                           Q(s,\cos\theta,\sin\theta)\,d\theta,\\
\mathscr R_n&=\mathscr P_r\mathscr F+r(S_1-\sigma S_2),\\
c_{n+2,1}&=\frac{(n+2)(n+4)}{n+3}\tau,\qquad
O_n=\int_0^L\frac{\mathscr R_n}{c_{n+2,1}h_{n+2}}\,ds.
\end{split}
\]
Here \([t^r]\) means the degree-\(r\) coefficient of the finite Taylor
substitution. Thus \(O_n\) is defined from the complete PDE row and both
original walls, not from the following identity.

**Theorem.** For every positive even integer \(n\), this obstruction obeys
\[
\boxed{\frac{O_n}{n(n+3)/(n+2)}
          =J_5+Z+\frac{K_{\rm new}}{2(n+1)(n+3)}.}
\]
For each nonzero real projection of an actual common field arising from
\(F_1=F_2\), its first transverse order is a finite positive even integer
\(n\), its leading coefficient is a nonzero real multiple of \(h_n\), and
the entire next forced periodic row requires \(O_n=0\). All homogeneous
constants of that forced row are retained. Two independent real
projections of the original unit-plane field require two distinct such
origins, after a real constant elimination if their initial origins agree.
Consequently a hypothetical equal-far-field pair necessarily satisfies
\[
K_{\rm new}=0,\qquad J_5+Z=0.
\]
In particular, under precisely the geometric hypotheses printed here,
\[
\boxed{(K_{\rm new},J_5+Z)\ne(0,0)\quad\Longrightarrow\quad
                 F_1\not\equiv F_2\text{ on }\mathbb S^2.}
\]
This is exclusion of the stated original pair. It asserts no genericity,
density or nonemptiness of the allowed geometric family, and makes no
claim for the simultaneous-zero case, twist zeros, other intersection
angles, or general uniqueness. Every use of a boundary Taylor polynomial
is finite and one-sided; no analytic wall or convergent normal series is
assumed.

## proof
# Proof of the nondegenerate orthogonal original-pair exclusion

## 1. Verified inputs and the exact orientation

The only mathematical predecessors are facts e134fee5ad2d6fa8 and
2c98210dc59fde04. We use the former's exact orthogonal transport and common
one-sided-jet scope, and the latter's finite boundary order for every real
projection of the actual coefficient-one field. Their native statements
and carrying proofs were read. The higher obstruction proved here is not
a conclusion of either predecessor.

Assume for contradiction that the two complete complex far fields in the
statement agree. Fact 2c98210dc59fde04(4), equivalently the jet entrance of
e134fee5ad2d6fa8, identifies U_1 and U_2 only on E. Near a point of the
exposed transverse curve, the two defining functions for the fluid sides,
together with a coordinate along the curve, give a connected common-fluid
positive quadrant. It meets E by exposure, hence is contained in E. Equality
of all derivatives there and their continuous one-sided limits gives one
common full jet on the curve. The zero traces of the two original fields
give both original wall substitutions of this jet. Naming the jet by a
smooth extension through one wall asserts no PDE through that material.

Here is the conversion to the predecessor, including the orientation and
factorials. Denote its normal coordinates by (u,v), so

    gamma + u nu_1 + v nu_2 = gamma + X e_1 + Y e_2,
    u=Y, v=X.

Its arclength orientation is the same T=nu_1 cross nu_2 as in this theorem.
Its twist, called tau_old here, is
nu_1' dot nu_2=e_2' dot e_1=-tau. Its first graph is
u=f_1(s,v); its second is v=-f_2(s,u). Therefore

    beta_1=6b, beta_2=-6f, beta_1-beta_2=6delta.

For even n and sigma=(-1)^(n/2),

    Im(u+iv)^n=Im(i^n conjugate(X+iY)^n)=-sigma H_n(X,Y).

Thus A=-sigma a_old. Substitution in the predecessor's exact equation
2 tau_old a_old'+tau_old' a_old=(n+1)(beta_1-beta_2)a_old/3
gives precisely

    tau A'+[tau'/2+(n+1)delta]A=0.                    (1.1)

No positive orientation of (T,e_1,e_2) is required for the metric below.
In fact the chosen swapped frame has negative orientation. The fixed
orientation is part of this statement; no extra change-of-frame invariance
is claimed.

Every nonzero real projection of U_1 is a nonzero real multiple of
Im(exp(-i theta)U_1) for some constant theta. It is nonzero in its connected
own exterior: on x=R d its incident term is an oscillatory real sine with
nonzero amplitude, and its scattered term is O(R^-1). Fact
2c98210dc59fde04(1) supplies a nonzero finite full boundary derivative for
every such projection at every original wall point.

Consequently its transverse homogeneous Taylor sections along the loop
cannot all vanish identically. If they did, differentiating them in s
would make the entire one-sided jet zero at every curve point, contrary to
that accepted finite-order statement. There is therefore a least transverse
degree n. The lowest PDE and two tangent-wall values say that this section
is a harmonic homogeneous polynomial vanishing on both axes. It must have
the form A(s)H_n; the constant and degree-one cases are zero, and the second
axis requires n even. Thus n is a positive even integer. Equation (1.1)
holds for this first section by the predecessor, or by the direct
calculation in Section 3 below.

Since tau is nowhere zero, a nonzero solution of (1.1) is alpha h_n for
one nonzero constant alpha. For a real projection alpha is real. The
function h_n in the statement is positive, periodic, and nowhere zero;
periodicity uses psi(L)=0. This proves that this actual origin degree is
constant along the loop, rather than assuming constant order in advance.

## 2. The complete operator on finite jets

The derivatives of Phi are

    Phi_s=h T+tau(Xe_2-Ye_1), Phi_X=e_1, Phi_Y=e_2,
    h=1-rho, rho=xX+yY.

The metric and positive volume density are

    h^2 ds^2+(dX-tau Y ds)^2+(dY+tau X ds)^2,     h.

Shrink the tube so that h>0. Applying
h^-1 partial_i(h g^(ij) partial_j) gives

    Delta=Delta_perp-h^-1(x partial_X+y partial_Y)
                          +h^-1 D h^-1 D
         =Delta_perp-h^-1(x partial_X+y partial_Y)
                          +h^-2 D^2+h^-3 beta D,
    D=partial_s-tau J_rot, beta=D rho=xi_1 X+xi_2 Y,
    D beta=eta_1 X+eta_2 Y.                            (2.1)

In particular D acts on every coefficient to its right, including tau,
h, beta, and the s-dependent amplitudes. For example D h=-beta,
D(h^-2)=2 beta h^-3 and

    D(h^(-1/2))=beta h^(-3/2)/2,
    D^2(h^(-1/2))=(D beta)h^(-3/2)/2+3 beta^2 h^(-5/2)/4.

Set W=h^(1/2)U. Direct product differentiation in (2.1) gives the exact
equation

    [Delta_perp+D(h^-2 D)+k^2+K_c/(4h^2)
                   +(D beta)/(2h^3)+5 beta^2/(4h^4)]W=0.      (2.2)

For the transverse part the first derivatives of W cancel and leave
K_c/(4h^2). For the longitudinal part the two first-derivative terms
combine to 2 beta h^-3 D, and the two beta^2 terms have coefficients
3/4 and 1/2, giving 5/4. These observations verify the potential as well
as the placement of D.

The terms of transverse degree zero, one and two in the operator other
than Delta_perp are exactly L_0,L_1,L_2 in the statement. Terms of degree
at least three cannot act on an origin n to enter degree n+2. The
required finite equations are consequently

    W_n=A H_n,
    Delta_perp W_(n+1)=0,
    Delta_perp W_(n+2)=-L_0 W_n,
    Delta_perp W_(n+3)=-L_0 W_(n+1)-L_1 W_n,
    Delta_perp W_(n+4)=-L_0 W_(n+2)-L_1 W_(n+1)-L_2 W_n.     (2.3)

All degrees below n vanish. The real positive unit h^(1/2) preserves the
zero substitution on each actual wall and the real span of the physical
components. Equations (2.1)--(2.3) are equalities of finite one-sided jets,
not an asserted convergent expansion of U.

We use H_j,C_j as defined in the statement, r_perp^2=X^2+Y^2, and the rays

    v_1=(1,0), v_2=(0,1), w_1=(0,1), w_2=(-1,0).

Here w_i is the transverse direction used by the corresponding graph;
w_2 is minus the physical normal nu_2 at the curve. For positive integers
j and integers q>=0, polynomial differentiation gives

    J_rot H_j=j C_j, J_rot C_j=-j H_j,
    Delta_perp(r_perp^(2q) H_j)=4q(j+q)r_perp^(2q-2)H_j,
    Delta_perp(r_perp^(2q) C_j)=4q(j+q)r_perp^(2q-2)C_j.       (2.4)

The q=0 right sides are zero. The formulas with C_0 also hold.

## 3. The first two corrections and the first compatibility

First take the normalized A=h_n; a general alpha h_n is restored by
linearity. Let

    M=n+1, N=(n+1)(n+3), ell=A'/A=ell_0-M delta/tau,
    Ctau=2tau ell+tau'=-2M delta,
    F_H=ell'+ell^2-n^2 tau^2, F_C=-n Ctau.

The two degree n+1 wall values fix the harmonic section to be

    W_(n+1)=-n A[a C_(n+1)+e H_(n+1)].                 (3.1)

Indeed its values on v_1,v_2 are -nAa and -sigma nAe, the negatives of
the first wall shifts of A H_n. Since n+1 is odd, C_(n+1) and H_(n+1)
have independent values on the two rays, so there is no free harmonic
coefficient at this degree.

The next PDE has H_n,C_n coefficients -A(F_H+V_0), -A F_C. By (2.4)
its complete solution with the first-wall harmonic value imposed has form

    W_(n+2)=A[r_perp^2(p H_n+q C_n)+B_n C_(n+2)]
                                                     +z(s)H_(n+2),
    p=-(F_H+V_0)/(4M), q=n Ctau/(4M),
    B_n=n[v+M ae].                                    (3.2)

The wall requirements for its two ray values divided respectively by
A and sigma A are

    -nb+nM ae,                 -nf-nM ae.              (3.3)

The polynomial in (3.2) has respective values q+B_n and q-B_n.
Adding (3.3) gives q=-n delta/2; its comparison with n Ctau/(4M) is
exactly (1.1). Subtracting (3.3) gives the displayed B_n. This derives
the first transport directly from the full finite row and pays for the
quadratic-wall terms. If performed before normalizing A, replace A ell
by A' and A(ell'+ell^2) by A''; the resulting equation is (1.1) without
division at a zero of A.

The smooth periodic function z is the actual next resonant coefficient,
and is not set to zero in the full state. In Sections 4--6 we compute the
forcing column by choosing the representative z=0. Its full contribution,
including its response in W_(n+3), will be restored in Section 7.

## 4. Every part of the third correction

For any scalar coefficient u define nabla u=u'+ell u. Introduce

    D_a=nabla a-M tau e,       D_e=nabla e+M tau a,
    U_a=nabla^2 a-M^2 tau^2 a-M(2tau nabla e+tau'e),
    U_e=nabla^2 e-M^2 tau^2 e+M(2tau nabla a+tau'a).       (4.1)

These are the C/H coefficients of D and D^2 acting on
W_(n+1)/(-nA). On the unit normal circle the source
[-L_0 W_(n+1)-L_1W_n]/A has the four coefficients

    S_+C=n(U_a+V_0 a)+y F_H-x F_C+xi_2 ell+n tau xi_1
                                             +(K_c y+eta_2)/4,
    S_+H=n(U_e+V_0 e)-x F_H-y F_C-xi_1 ell+n tau xi_2
                                             -(K_c x+eta_1)/4,
    S_-C=-y F_H-x F_C-xi_2 ell+n tau xi_1
                                             -(K_c y+eta_2)/4,
    S_-H=-x F_H+y F_C-xi_1 ell-n tau xi_2
                                             -(K_c x+eta_1)/4.        (4.2)

The plus modes have frequency n+1 and the minus modes n-1. For example,
XH_n=(H_(n+1)+r_perp^2 H_(n-1))/2 and
YH_n=(r_perp^2 C_(n-1)-C_(n+1))/2; the corresponding formulas for C_n
give all four lines by substitution in L_1. In particular both potential
terms n V_0 a and n V_0 e are present in (4.2).

A particular polynomial for W_(n+3)/A is

    P_3=r_perp^2[S_+C C_(n+1)+S_+H H_(n+1)]/[4(n+2)]
       +r_perp^4[S_-C C_(n-1)+S_-H H_(n-1)]/[8(n+1)].       (4.3)

This follows from (2.4), including at n=2. Put

    A_c=(n^2+3n-1)/3,
    T_1=n[-c+M e b-a p-A_c a^3],
    T_2w=n[-g-M a f-e p-A_c e^3].                         (4.4)

The full degree n+3 wall substitutions require respectively
W_(n+3)(v_1)/A=T_1 and W_(n+3)(v_2)/(sigma A)=T_2w.
For the first of these, the lower shifts are

    W_n:       n c-n(n-1)(n-2)a^3/6,
    W_(n+1):  -nM e b+n^2 M a^3/2,
    W_(n+2):   n a p.

Negating their sum gives T_1, because
(n-1)(n-2)/6-nM/2=-(n^2+3n-1)/3.
For the second wall divided by sigma A, the corresponding three shifts are

    n g-n(n-1)(n-2)e^3/6,
    nM a f+n^2 M e^3/2,
    n e p.

Their negative sum is T_2w. Thus all graph-composition factorials used here
are explicit.

Since n+3 is odd, the complete polynomial is uniquely

    W_(n+3)/A=P_3+[T_1-P_3(v_1)]C_(n+3)
                         +[P_3(v_2)/sigma-T_2w]H_(n+3).       (4.5)

Its two derivatives needed at the next boundary row are

    Z_1=partial_(w_1)W_(n+3)(v_1)/A
                    =S_+H/2-S_-H/(2M)-(n+3)T_2w,
    Z_2=partial_(w_2)W_(n+3)(v_2)/(sigma A)
                    =(n+3)T_1-S_+C/2-S_-C/(2M).             (4.6)

For verification of the multipliers, the plus-mode derivative in (4.3)
and its harmonic correction together multiply by 2(n+2), which cancels
4(n+2) to give 1/2. The minus-mode pair multiplies by 4, leaving
1/[2(n+1)]. On the second ray the sine values of frequencies
n+1,n-1,n+3 are respectively sigma,-sigma,-sigma; inserting those values
in (4.5) gives exactly the two signs in (4.6). All formulas in this section
refer to the z=0 column; there has been no inversion of a periodic
transport equation.

## 5. The complete final PDE row and both wall substitutions

Let r=n+4. Define Sigma=(S_1-sigma S_2)/A for the lower four sections of
the z=0 column, exactly as in the statement. The contribution from each
section is as follows:

| Lower section | Contribution to Sigma |
|---|---|
| W_n | n(d_1-d_2)-n(n-1)(n-2)(a^2b-e^2f)/2 |
| W_(n+1) | -nM(ec+ag)+n^2M(a^2b-e^2f)+n^2M(n-1)ae(a^2+e^2)/6 |
| W_(n+2) | np(b-f)-M[(n-2)q(a^2-e^2)+(n+2)B_n(a^2+e^2)]/2 |
| W_(n+3) | a Z_1-e Z_2 |

For the first row of this table, the first and third normal derivatives
of H_n at either ray, with the second ray divided by sigma, are n and
-n(n-1)(n-2). The second and fourth are zero. The coefficient of t^r
from its cubic shift is therefore the third derivative times a^2b/2
on wall 1 and e^2f/2 on wall 2. The derivatives of (3.1) give the second
row: its first shift uses c,g, its second uses ab,ef and its third uses
a^3/6,e^3/6. For the third row, the first derivatives of (3.2) divided
by A and sigma A are both np. The second derivatives of its radial
q part are both -M(n-2)q, and those of its C_(n+2) part are
-M(n+2)B_n and +M(n+2)B_n. This yields the printed third row.
The last row uses (4.6). No higher shift can enter degree r.

Collecting the table gives

    Sigma=n(d_1-d_2)+n(n^2+5n-2)(a^2b-e^2f)/2-nM(ec+ag)
       +n^2M(n-1)ae(a^2+e^2)/6+np(b-f)
       -M[(n-2)q(a^2-e^2)+(n+2)B_n(a^2+e^2)]/2
       +aZ_1-eZ_2.                                             (5.1)

The full degree n+2 PDE source is

    mathscr F=-L_0 W_(n+2)-L_1 W_(n+1)-L_2 W_n.             (5.2)

There is no W_(n+3) in this source, since the gauged operator has no term
lowering transverse degree by one. Its nonzero boundary contribution
in (5.1) is nevertheless essential.

For brevity write P=mathscr P_r. When restricting a polynomial to the unit
circle, radial factors are one. Product-to-sum integration gives

    P(H_n)=P(H_(n+2))=P(H_(n-2))=P(C_n)=0,
    P(C_(n+2))=r/[2(n+3)],
    P(C_(n-2))=r/[6(n+1)].                              (5.3)

Here H_0=0 and P(C_0)=1/3 when n=2, agreeing with the last formula.
For a direct check of the two cosine values, use
sin(r theta)cos(j theta)=[sin((r+j)theta)+sin((r-j)theta)]/2;
r-j equals 2 or 6, and r+j is 2 modulo 4. The sine projections vanish
by the same elementary integration of products of distinct even modes.

The following projection table evaluates all factors in L_1,L_2, and
also fixes their signs:

| Polynomial on the unit circle | P of the polynomial |
|---|---|
| rho C_(n+1), rho H_(n+1) | xr/[4(n+3)], -yr/[4(n+3)] |
| beta C_(n+1), beta H_(n+1) | xi_1 r/[4(n+3)], -xi_2 r/[4(n+3)] |
| (D beta) C_(n+1), (D beta) H_(n+1) | eta_1 r/[4(n+3)], -eta_2 r/[4(n+3)] |
| rho^2 H_n | -nr xy/(6N) |
| rho^2 C_n | r(2n+3)(x^2-y^2)/(12N) |
| rho beta H_n | -nr S/(12N) |
| rho beta C_n | r(2n+3)E_aux/(12N) |
| rho(D beta)H_n | -nr T_2/(12N) |
| beta^2 H_n | -nr xi_1 xi_2/(6N) |

For example
rho^2=K_c/2+(x^2-y^2)cos(2theta)/2+xy sin(2theta).
Multiplying by H_n and using (5.3) gives
xy[P(C_(n-2))-P(C_(n+2))]/2=-nr xy/(6N).
Multiplying by C_n gives
(x^2-y^2)[P(C_(n-2))+P(C_(n+2))]/4.
The mixed rows follow by replacing the two factors of rho separately
by beta or D beta; this is a bilinear identity and includes their cross
terms. The first three rows follow directly from multiplying a frequency
n+1 mode by X or Y.

Define the following completely evaluated scalar coefficients:

    Z_op=xU_a-yU_e+xi_1 D_a-xi_2 D_e
                              +[(K_c x+eta_1)a-(K_c y+eta_2)e]/4,
    V_B=(nabla^2+V_0-(n+2)^2 tau^2)B_n,
    G=xy F_H+S ell+(2n+3)tau E_aux+K_cxy/4+T_2/4
                  +5xi_1xi_2/12+(2n+3)Ctau(x^2-y^2)/2.        (5.4)

All p,q terms of L_0 W_(n+2), including their s derivatives, have angular
frequency n and hence zero projection. The remaining C_(n+2) coefficient
is A V_B. The L_1 term follows from the first three rows of the table.
The L_2 terms follow from its last six rows and
D(AH_n)/A=ell H_n-n tau C_n,
D^2(AH_n)/A=F_H H_n+F_C C_n.
In particular the projected 3 rho^2 F_C C_n is present. The result is

    P(mathscr F)/A=-r V_B/[2(n+3)]
                   +nr Z_op/[2(n+3)]+nr G/(2N).          (5.5)

For a homogeneous polynomial Q of degree r, integration by parts gives

    P(Delta_perp Q)=r[Q(v_1)-sigma Q(v_2)].              (5.6)

Indeed its restriction satisfies Delta_perp Q=Q_thetatheta+r^2 Q and
sin(r pi/2)=0, cos(r pi/2)=sigma. The required ray values of W_(n+4)
are -S_1,-S_2. Thus its necessary angular compatibility is
P(mathscr F)+r(S_1-sigma S_2)=0.
This is exactly the residual mathscr R_n in the statement.
Equations (5.1) and (5.5), rather than the target identity, now define

    F_n=Sigma/n-V_B/[2n(n+3)]+Z_op/[2(n+3)]+G/(2N),
    mathscr R_n=n(n+4)A F_n.                            (5.7)

Every quantity on the right of the first line has been evaluated by
(3.2), (4.1)--(4.6), (5.1), and (5.4).

## 6. An all-degree rational identity

We reduce the finite expressions (5.7). Define functions independent of n:

    Lcal=delta(a^2-e^2)+tau(aa'-ee'),
    V_aux=(ae)'/tau+(a'x-e'y)/(2tau)+(b'-f')/(4tau)
       +(delta/tau^2)[2ae+ax-ey+(b-f)/2-xy/2]
       +3(ay+ex)/2+(x^2-y^2)/2,
    S_der=tau V_aux'+2delta V_aux.                      (6.1)

With B,R as explicitly defined in the statement, the identity to prove is

    F_n=(d_1-d_2)+n Lcal+B+R/(n+1)+(S_der-R)/(n+3).     (6.2)

Here is a finite polynomial coefficient verification, valid for an
indeterminate n. It supplies an algebra check for all degrees, rather
than substituting finitely many values of n. Write u=delta/tau. In
(3.2), (4.1)--(4.6) and (5.1), (5.4), replace every occurrence of nabla^2 z,
ell and ell'+ell^2 by

    nabla^2 z=z''+2ell z'+(ell'+ell^2)z,
    ell=ell_0-(n+1)u,
    ell'+ell^2=ell_0'+ell_0^2
                   -(n+1)(u'+2ell_0 u)+(n+1)^2u^2,      (6.3)
    Ctau=-2(n+1)delta, q=-n delta/2,
    ell_0'=-tau''/(2tau)+(tau')^2/(2tau^2),
    u'=delta'/tau-delta tau'/tau^2.

Multiply (5.7) minus (d_1-d_2) by N=n^2+4n+3.
The apparent factor 1/n cancels upon inserting B_n=n[v+(n+1)ae]
and the two derivative expressions (4.6). Expanding by (6.3) and
collecting powers gives the following complete coefficient table:

| Power of n | Coefficient in N[F_n-(d_1-d_2)] |
|---|---|
| 3 | delta(a^2-e^2)+tau(aa'-ee') = Lcal |
| 2 | 4Lcal+B |
| 1 | 3Lcal+4B+tau V_aux'+2delta V_aux |
| 0 | 3B+2R+tau V_aux'+2delta V_aux |
| powers above 3 | 0 |

This table is an identity between the explicit scalar expressions already
printed; it entails no PDE assumption beyond the earlier rows. Some
details of the collection, useful for verifying all its derivative and
potential terms, are as follows. The sum of the two simple-pole residues
in (5.7) is S_der. Its second-derivative part is

    (ae)''-(tau'/tau)(ae)'
     +(a''x+a'x'-e''y-e'y')/2-(tau'/tau)(a'x-e'y)/2
     +(b''-f'')/4-(tau'/tau)(b'-f')/4.                  (6.4)

These are exactly tau times the derivatives of the first three terms of
V_aux. The terms involving delta or delta' are
tau times the derivative of
(delta/tau^2)[2ae+ax-ey+(b-f)/2-xy/2], together with 2delta
times those first four terms. The remaining part is

    3tau(ay+ex)'/2+3delta(ay+ex)
                       +tau(xx'-yy')+delta(x^2-y^2),   (6.5)

which is tau times the derivative plus 2delta times the last two terms
of V_aux. The residue at n=-1 is

    (v/2-ae)[V_0-tau^2+ell_0'+ell_0^2]
      +[-a J(x)+e J(y)]/8
      +3tau(ay'+ex')/4-tau'(ay+ex)/8+G_-/4 = R.        (6.6)

The equality in (6.6) uses
ell_0'+ell_0^2=-tau''/(2tau)+3(tau')^2/(4tau^2).
The other residue is S_der-R. Removing them from (5.7) leaves the
polynomial n Lcal+B. Its fourth-wall-jet terms are 2(ag+ec);
its cubic products are
(-2ae+3v)(a^2+e^2)-delta(a^2-e^2)/2.
Its remaining derivative, frame and u terms are respectively

    tau(aa'-ee')-a'e'-tau(a'y+e'x),
    -ae tau^2-3delta(ay+ex)-delta(x^2-y^2)-tau^2xy/2+v tau^2,
    u^2[-2ae-ax+ey+v+xy/2]+u[-2(ae)'-a'x+e'y+v'].

These are exactly all remaining terms of B. Together (6.3)--(6.6)
and the coefficient table give the explicit polynomial identity

    N[F_n-(d_1-d_2)]
       =Lcal n^3+(4Lcal+B)n^2
           +(3Lcal+4B+S_der)n+(3B+2R+S_der),           (6.7)

which is equivalent to (6.2) by multiplying out its right side.

There is also a short separate check on the full k^2 dependence, where
omitting the potential in (4.2) would change the answer. The k^2 part of
Sigma/n is
k^2[(n-1)ae+v]/[2(n+1)], and that of
-V_B/[2n(n+3)] is -k^2[v+(n+1)ae]/[2(n+3)].
Z_op and G contain no k^2. Their sum is
k^2(v-2ae)/[(n+1)(n+3)], agreeing with 2R/N.
In particular nV_0a and nV_0e in (4.2) contribute +aeV_0 to F_n
through aZ_1-eZ_2. There is no -aeV_0 constant left in B:
its printed term is -ae tau^2.

All divisions in the calculation are by nonzero integers or products of
n, n+1, n+2, n+3 and tau. They are valid at every even n>=2. There is no
division by n-2; at n=2 the factor n-2 in (5.1) is simply zero. The
frequency n-1 is then one, and the occurrence of frequency n-2 is C_0
or H_0, already included in (5.3). The rational identity (6.7) therefore
includes the lowest origin without a limiting convention.

Finally w'=2delta w/tau. Direct product differentiation gives the two
weighted derivative identities

    (w/tau)Lcal=[w(a^2-e^2)/2]',
    (w/tau)S_der=(w V_aux)'.                           (6.8)

Every factor on the right is smooth and periodic because psi(L)=0.
Their integrals over [0,L] vanish.

## 7. The full forced equation, every free constant, and normalization

The previous sections computed the column with normalized A=h_n and z=0.
For a physical real projection A=alpha h_n with alpha a nonzero real
constant, every displayed lower forcing section is multiplied by alpha.
The general even section still contains z(s)H_(n+2).
Its complete degree n+3 response is

    -(n+2)z(s)[a C_(n+3)+e H_(n+3)],                  (7.1)

in addition to alpha times (4.5). This response has zero transverse
Laplacian and is forced by the two quadratic-wall shifts of zH_(n+2).
Both harmonic coefficients in that odd degree are fixed by these wall
values. In particular (7.1) is included when the full row is restored.

For any even j define the scalar operator

    L_j z=j(j+2)/(j+1) [tau z'+(tau'/2+(j+1)delta)z],
    c_(j,1)=j(j+2)tau/(j+1).                          (7.2)

To compute the z contribution to the raw angular residual directly, put
j=n+2. The source -L_0(zH_j) has C_j coefficient
j(2tau z'+tau'z). Its projection against H_(j+2) multiplies this by
(j+2)/[2(j+1)]. Its two complete wall shifts from zH_j and (7.1)
have combined contribution j delta z, multiplied by j+2 in the
boundary residual. The quadratic products cancel between the walls,
as in (3.3). Summing gives exactly (7.2), with no normalization factor
left unaccounted for. The entire equation is therefore

    L_(n+2) z = -alpha n(n+4)h_n F_n.                 (7.3)

This is the complete forced equation, not a homogeneous approximation.
Since L_j h_j=0, its full solution on [0,L] is

    z(s)=h_(n+2)(s)
       [C-alpha*n(n+3)/(n+2)
                    * integral_0^s (w(t)/tau(t))F_n(t) dt],            (7.4)

where C is an arbitrary real constant for a real projection, and an
arbitrary complex constant for complex data. We used

    h_n/h_(n+2)=w,
    c_(n+2,1)*[n(n+3)/(n+2)]=n(n+4)tau.               (7.5)

Thus z is smooth periodic if and only if alpha O_n=0, where the
definition of O_n in the statement and (5.7) give

    O_n=[n(n+3)/(n+2)] integral_0^L (w/tau)F_n ds.     (7.6)

When alpha O_n=0 all values of C remain allowed at this row. Subsequent
rows, which are outside this proof, may constrain C, but cannot be used
to set it to zero here.

For completeness, the degree n+4 unknown is not removed either.
Delta_perp maps the finite-dimensional homogeneous polynomials of degree
n+4 onto those of degree n+2. A polynomial right inverse can be obtained
by integrating twice in X and then finitely correcting with alternating
X antiderivatives of successive even Y derivatives; the last derivative
vanishes because the input is a polynomial. Its kernel is
span{C_(n+4),H_(n+4)}. Condition (5.6) is exactly the compatibility
of its two ray values. When it holds, the C_(n+4) coefficient fixes
the first ray and hence the second, and an arbitrary smooth periodic
coefficient times H_(n+4) remains. That free function has zero Laplacian
and both ray values zero; it cannot affect (7.3). No higher amplitude
enters the row.

A different smooth periodic representative for the section (3.2)
differs by alpha chi(s)H_(n+2), for some real smooth periodic chi in
the real case. Its degree n+3 section changes by the corresponding
response (7.1), and its raw load changes by alpha L_(n+2)chi.
Upon division by c_(n+2,1)h_(n+2), this change is
alpha (chi/h_(n+2))'. It has zero integral. Equivalently the same
actual field is described by replacing z with z-alpha chi.
This proves independence from the legal periodic particular choice.

The use of W=h^(1/2)U also preserves the first unsolved obstruction.
Here is the residual-level argument, so that the real unit is not
silently discarded. The conjugated differential equation is obtained by
applying h^(1/2) to the original equation for h^(-1/2)W. Set r=n+4
and write W_r=U_r+Q, where Q is the homogeneous polynomial of degree r
contributed by lower sections. Denote the source terms in their degree
r-2 PDE equations by mathscr F_W and mathscr F_U, so that the equations
are Delta_perp W_r-mathscr F_W=0 and
Delta_perp U_r-mathscr F_U=0. Multiplication by a unit whose constant
term is one changes that residual only by lower PDE residuals, all
already zero. Hence mathscr F_W=mathscr F_U+Delta_perp Q.
If S_(W,i),S_(U,i) are the corresponding degree-r lower wall shifts,
the identity W=h^(1/2)U on the actual wall and the vanishing lower
wall residuals give S_(W,i)=S_(U,i)-Q(v_i). Thus the change in the
raw angular residual is exactly

    P(Delta_perp Q)-r[Q(v_1)-sigma Q(v_2)]=0

by (5.6). This pays for both the source and boundary changes.
The leading A is unchanged because h^(1/2)=1+O(r_perp);
the next resonant coordinate can undergo only the periodic
particular change just treated. Hence the normalization (7.2)--(7.6)
is also the original-field normalization. No current, phase, or
source is replaced by an unrelated object.

Integrating (6.2) against w/tau, and using (6.8), now proves

    integral_0^L (w/tau)F_n
       =J_5+Z+[1/(n+1)-1/(n+3)] integral_0^L (w/tau)R
       =J_5+Z+K_new/[2(n+1)(n+3)].                    (7.7)

Equations (7.6) and (7.7) prove the stated all-degree evaluation of O_n.
The value on the right has been derived from the full row; it was not
used to define that row.

## 8. Two actual physical origins and the contradiction

Let V=span_R{Re U_1,Im U_1}. Every nonzero real coefficient vector gives
a nonzero field in G_1 by the plane-at-infinity argument in Section 1;
therefore dim_R V=2. Its elements have common two-wall finite jets because
they are real projections of the two original equal fields on E.
Every nonzero element has a finite first degree by the scoped finite-order
input from fact 2c98210dc59fde04. For each such first degree, the lowest
section and (1.1) show that the degree is even and that its leading
real coefficient lies in span_R{h_n}.

Choose two real linearly independent elements v_1,v_2 of V. If their
first degrees differ, label them n<m. If their first degrees coincide
at n, write their leading coefficients alpha_1 h_n and alpha_2 h_n.
The scalar alpha_2/alpha_1 is REAL and independent of s. The field

    v_2-(alpha_2/alpha_1)v_1

is a nonzero element of V, by the independence of v_1,v_2. Its jets
through degree n vanish, so its finite first degree m is strictly
greater than n. It has a leading nonzero real multiple of h_m.
Thus the full actual two-dimensional space always supplies two
different positive even origins. This elimination does not throw away
the later physical phase or replace it by a formal solution.

One may make the same conclusion using one constant complex phase
rotation. The first complex leading coefficient is a constant complex
multiple of the positive h_n. Rotate to make it real. The imaginary
projection has no section at or below n and is still a nonzero original
real projection. Its finite first degree is m>n. Write the first real
and imaginary field coefficients as alpha h_n and beta h_m, with
nonzero real alpha,beta.

The relationship with both complete original sources is explicit.
Let q_j=partial_(nu_j)U_j. On wall 1 its leading coefficients are
n alpha h_n and m beta h_m; on wall 2 they are
-sigma_n n alpha h_n and -sigma_m m beta h_m, where
sigma_l=(-1)^(l/2). Indeed nu_1=e_2 and nu_2=e_1 at the curve, so the
leading derivatives of H_l on the respective rays are l and
-sigma_l l. The actual unit normals, the graph substitutions and the
unit h^(-1/2) are real and triangular in transverse order. They change
only higher coefficients of these source expansions. Thus after the
constant rotation, on the respective complete sources the first
transverse current coefficients are

    [t^(n+m-3)] Im(conjugate(q_1) partial_t q_1)
                      =nm(m-n)alpha beta h_n h_m,
    [t^(n+m-3)] Im(conjugate(q_2) partial_t q_2)
                      =sigma_n sigma_m nm(m-n)alpha beta h_n h_m.   (8.1)

Both are nowhere zero. To check this without suppressing any lower real
term, write q=u+iv. Then Im(conjugate(q)q_t)=u v_t-v u_t.
Its first term is (m-n) times the two leading coefficients, at degree
n+m-3. Every later real coefficient times the leading imaginary one
has larger degree, and the imaginary source has no earlier coefficient.
This is also exactly the two-origin mechanism in
2c98210dc59fde04(4)--(5). All other source coefficients and all other
parts of the two original walls remain present; (8.1) records necessary
coefficients of their full sources, not substitute sources.

Apply (7.3)--(7.7) separately to these two actual real projections.
Both actual next coefficients are periodic, so

    0=J_5+Z+K_new/[2(n+1)(n+3)],
    0=J_5+Z+K_new/[2(m+1)(m+3)].                       (8.2)

The positive integers satisfy n<m, and
(n+1)(n+3)<(m+1)(m+3). Subtracting the two equations in (8.2)
forces K_new=0; either equation then forces J_5+Z=0.
This contradicts the stated nondegeneracy assumption and proves
F_1 is not identically equal to F_2.

The argument proves necessity for actual finite jets and uses the original
unit incident plane to guarantee two independent physical real phases.
It needs no realization or convergence of any infinite formal tower.
It asserts no equality of the fields in a hidden common-fluid component,
no continuation through material, and no exclusion in the simultaneous
zero case. This completes the scoped original-pair theorem.

## intuition
The complete degree n+4 obstruction reduces, after two periodic weighted derivatives vanish, to an affine function of 1/((n+1)(n+3)). Nondegeneracy permits at most one positive even physical origin, whereas the original coefficient-one field has two real independent finite origins.

exec
/bin/bash -lc "rg -n '"'^##|''^# |''^'"\\*\\*|Do not cite|do not cite' ../fact_graph/facts/49bf9327e2f93d1d.md ../fact_graph/facts/5c672a0e2a039ba2.md ../expert_guidance/GUIDANCE.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
../expert_guidance/GUIDANCE.md:1:# CURRENT Stage11 sole twelve-hour authorization —2026-10-13
../expert_guidance/GUIDANCE.md:10:# CURRENT Stage08 override and control — 2026-10-13 05:09UTC
../expert_guidance/GUIDANCE.md:19:# CURRENT Stage08 direct human quota continuation
../expert_guidance/GUIDANCE.md:21:# HUMAN OVERRIDE: original30minute deadline CANCELLED
../expert_guidance/GUIDANCE.md:33:# Stage07 19:08 method adjustment
../expert_guidance/GUIDANCE.md:41:# CURRENT STAGE07 — explicit hard-task authorization
../expert_guidance/GUIDANCE.md:50:## Historical guidance preserved below
../expert_guidance/GUIDANCE.md:52:# Current explicitly authorized STAGE06 — 20261012T143736Z
../expert_guidance/GUIDANCE.md:66:# Current explicitly authorized STAGE05 — 20261012T061036Z
../expert_guidance/GUIDANCE.md:70:## Stage05 initial actual control06:45UTC
../expert_guidance/GUIDANCE.md:73:## Stage05 content decision, actual07:42UTC
../expert_guidance/GUIDANCE.md:76:## Current final mathematical decision — 08:04UTC
../expert_guidance/GUIDANCE.md:92:# Current human-authorized STAGE04 — 20261011T164627Z
../expert_guidance/GUIDANCE.md:94:## Final stage04 actual status20:43UTC — supersedes earlier dated live statuses
../expert_guidance/GUIDANCE.md:148:## Current19:18UTC control update (supersedes earlier live statuses above)
../expert_guidance/GUIDANCE.md:156:# Historical stage03 guidance (preserved verbatim below)
../expert_guidance/GUIDANCE.md:158:# Current authorized foundations continuation — 20261011T061631Z
../expert_guidance/GUIDANCE.md:178:## Actual interruption state
../expert_guidance/GUIDANCE.md:181:## Account choice resolved — same-stage recovery
../expert_guidance/GUIDANCE.md:184:## Source correction received in resumed main, 2026-10-11
../expert_guidance/GUIDANCE.md:187:## Response-commutator caution, 2026-10-11T06:53Z
../expert_guidance/GUIDANCE.md:190:## Delivery continuity and optional localization cost, 2026-10-11T07:05Z
../expert_guidance/GUIDANCE.md:194:## Operator status steering07:32UTC
../expert_guidance/GUIDANCE.md:197:## Same-stage supplement86c5e018 and authentication recovery — 10:44UTC
../expert_guidance/GUIDANCE.md:202:## Stage04 live19:43 allocation
../fact_graph/facts/49bf9327e2f93d1d.md:10:## statement
../fact_graph/facts/49bf9327e2f93d1d.md:11:# Complete second periodic obstruction on the double-degenerate orthogonal loop
../fact_graph/facts/49bf9327e2f93d1d.md:298:**Theorem.** The following conclusions hold.
../fact_graph/facts/49bf9327e2f93d1d.md:388:## proof
../fact_graph/facts/49bf9327e2f93d1d.md:389:# Proof of the complete second obstruction and scoped exclusion
../fact_graph/facts/49bf9327e2f93d1d.md:391:## 1. Accepted input and the exact finite-jet equation
../fact_graph/facts/49bf9327e2f93d1d.md:437:## 2. The forced primitive and the first four solved rows
../fact_graph/facts/49bf9327e2f93d1d.md:489:## 3. Verification of the real harmonic prescription
../fact_graph/facts/49bf9327e2f93d1d.md:556:## 4. The whole degree n+6 projection and seventh- and sixth-wall terms
../fact_graph/facts/49bf9327e2f93d1d.md:619:## 5. New harmonic transport, constants, and representative invariance
../fact_graph/facts/49bf9327e2f93d1d.md:696:## 6. Rational degree dependence and the two removable even factors
../fact_graph/facts/49bf9327e2f93d1d.md:846:## 7. Change of marked origin
../fact_graph/facts/49bf9327e2f93d1d.md:873:## 8. The finite coefficient tests and the actual original pair
../fact_graph/facts/49bf9327e2f93d1d.md:922:## 9. Compatibility of the new condition with fixed lower geometry
../fact_graph/facts/49bf9327e2f93d1d.md:1006:## intuition
../fact_graph/facts/5c672a0e2a039ba2.md:10:## statement
../fact_graph/facts/5c672a0e2a039ba2.md:11:# Nondegenerate orthogonal-loop exclusion for the original pair
../fact_graph/facts/5c672a0e2a039ba2.md:169:**Theorem.** For every positive even integer \(n\), this obstruction obeys
../fact_graph/facts/5c672a0e2a039ba2.md:197:## proof
../fact_graph/facts/5c672a0e2a039ba2.md:198:# Proof of the nondegenerate orthogonal original-pair exclusion
../fact_graph/facts/5c672a0e2a039ba2.md:200:## 1. Verified inputs and the exact orientation
../fact_graph/facts/5c672a0e2a039ba2.md:272:## 2. The complete operator on finite jets
../fact_graph/facts/5c672a0e2a039ba2.md:342:## 3. The first two corrections and the first compatibility
../fact_graph/facts/5c672a0e2a039ba2.md:386:## 4. Every part of the third correction
../fact_graph/facts/5c672a0e2a039ba2.md:464:## 5. The complete final PDE row and both wall substitutions
../fact_graph/facts/5c672a0e2a039ba2.md:579:## 6. An all-degree rational identity
../fact_graph/facts/5c672a0e2a039ba2.md:694:## 7. The full forced equation, every free constant, and normalization
../fact_graph/facts/5c672a0e2a039ba2.md:804:## 8. Two actual physical origins and the contradiction
../fact_graph/facts/5c672a0e2a039ba2.md:883:## intuition

exec
/bin/bash -lc "sed -n '1,260p' ../fact_graph/facts/5c672a0e2a039ba2.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: 5c672a0e2a039ba2
problem_id: cb-uniqueness-20261010t153933z
author: max2
predecessors: [e134fee5ad2d6fa8, 2c98210dc59fde04]
glossary_introduces: {}
external_refs: []
---

## statement
# Nondegenerate orthogonal-loop exclusion for the original pair

Fix \(k>0\) and \(d\in\mathbb S^2\), and keep the coefficient-one incident
plane \(p(x)=\exp(ikd\cdot x)\). For \(j=1,2\), let \(D_j\subset\mathbb R^3\)
be a nonempty bounded open obstacle with path-connected material, connected
complete compact embedded one-sided \(C^\infty\) boundary \(\Gamma_j\), and
connected own exterior \(G_j=\mathbb R^3\setminus\overline{D_j}\).
Let \(U_j=p+s_j\) be its actual sound-soft field, locally \(H^1\) up to the
wall, with \((\Delta+k^2)U_j=0\) in \(G_j\), zero trace on all of
\(\Gamma_j\), and outgoing scattered field \(s_j\). Write its complete
complex far field in the convention
\[
s_j(R\omega)=\frac{e^{ikR}}{4\pi R}F_j(\omega)+O(R^{-2}),
\qquad \omega\in\mathbb S^2.
\]
Let \(E\) denote the unbounded connected component of \(G_1\cap G_2\), and
let \(\nu_j\) point from material into the own fluid.

Assume \(\Gamma_1\cap\Gamma_2\cap\partial E\) contains a smooth embedded
closed curve \(\gamma\) on which \(\nu_1\cdot\nu_2=0\). Fix an origin on
this curve and its arclength parameter \(s\in\mathbb R/(L\mathbb Z)\), with
\(L>0\), oriented by \(T=\gamma'=\nu_1\times\nu_2\). Put
\(e_1=\nu_2\), \(e_2=\nu_1\). Define real smooth periodic functions
\(x,y,\tau\) by
\[
T'=xe_1+ye_2,\qquad e_1'=-xT+\tau e_2,
\qquad e_2'=-yT-\tau e_1.
\]
Here \(x,y\) are curvature components. Assume \(\tau(s)\ne0\) everywhere.
In the tube
\[
\Phi(s,X,Y)=\gamma(s)+Xe_1(s)+Ye_2(s),
\]
use the actual original wall graphs
\[
\Gamma_1:(X,Y)=(t,f_1(s,t)),\qquad
\Gamma_2:(X,Y)=(-f_2(s,t),t),
\]
where
\[
\begin{split}
f_1&=a t^2+b t^3+c t^4+d_1t^5+O(t^6),\\
f_2&=e t^2+f t^3+g t^4+d_2t^5+O(t^6).
\end{split}
\]
The letters \(a,b,c,d_1,e,f,g,d_2\) denote smooth real periodic Taylor
coefficients, with their factorial denominators included. In particular
\(d_1,d_2\) here are functions, not the obstacles. All higher actual wall
coefficients are retained. A prime below always means \(d/ds\).

Define
\[
\begin{gathered}
\delta=b+f,\quad v=(f-b)/2,\quad
\psi(s)=\int_0^s\delta(t)/\tau(t)\,dt,\quad w=e^{2\psi},
\qquad \psi(L)=0,\\
K_c=x^2+y^2,\quad V_0=k^2+K_c/4,\quad
\ell_0=-\tau'/(2\tau),\\
\xi_1=x'-\tau y,\quad \xi_2=y'+\tau x,\quad
\eta_1=\xi_1'-\tau\xi_2,\quad \eta_2=\xi_2'+\tau\xi_1,\\
S=x\xi_2+y\xi_1,\quad E_{\rm aux}=x\xi_1-y\xi_2,
\quad T_2=x\eta_2+y\eta_1.
\end{gathered}
\]
Thus \(w\) is positive and periodic. The scalar \(E_{\rm aux}\) is distinct
from the common exterior \(E\). For a smooth real function \(z\), set
\[
\begin{split}
V_*&=V_0-\tau^2-\frac{\tau''}{2\tau}
                         +\frac{3(\tau')^2}{4\tau^2},\\
\mathcal J z&=z''-2\frac{\tau'}\tau z'
 +\left[K_c-9\tau^2-2\frac{\tau''}\tau
                      +3\left(\frac{\tau'}\tau\right)^2\right]z,\\
G_-&=xy(\ell_0'+\ell_0^2-\tau^2)+S\ell_0+\tau E_{\rm aux}
                      +K_cxy/4+T_2/4+5\xi_1\xi_2/12,\\
R&=(v/2-ae)V_*+[-a\mathcal Jx+e\mathcal Jy]/8
             +3\tau(ay'+ex')/4-\tau'(ay+ex)/8+G_-/4,\\
B&=2(ag+ec)+(-2ae+3v)(a^2+e^2)-\delta(a^2-e^2)/2
       +\tau(aa'-ee')-ae\tau^2-a'e'-\tau(a'y+e'x)\\
 &\quad-3\delta(ay+ex)-\delta(x^2-y^2)-\tau^2xy/2\\
 &\quad+\frac{\delta^2}{\tau^2}[-2ae-ax+ey+v+xy/2]
       +\frac\delta\tau[-2(ae)'-a'x+e'y+v']+v\tau^2.
\end{split}
\]
The three real geometric scalars to be used are
\[
J_5=\int_0^L\frac w\tau(d_1-d_2)\,ds,
\qquad Z=\int_0^L\frac w\tau B\,ds,
\qquad K_{\rm new}=4\int_0^L\frac w\tau R\,ds.
\]
They depend on the specified geometry, frame, origin and \(k\), and contain
no unknown physical field.

Here is a finite-row definition of the obstruction in the theorem. It is
given before its evaluation, to fix its normalization independently of
the proposed formula. Let \(n\ge2\) be any even integer. For every integer
\(j\ge0\) define \(H_j,C_j\), and for every positive even integer \(j\)
define \(h_j\), by
\[
H_j=\operatorname{Im}(X+iY)^j,\quad
C_j=\operatorname{Re}(X+iY)^j,\quad r_\perp^2=X^2+Y^2,
\quad h_j=\sqrt{\frac{|\tau(0)|}{|\tau(s)|}}e^{-(j+1)\psi(s)},
\quad A=h_n.
\]
In particular \(H_0=0,C_0=1\). Put \(\rho=xX+yY\),
\(h=1-\rho\), \(J_{\rm rot}=-Y\partial_X+X\partial_Y\),
\(D=\partial_s-\tau J_{\rm rot}\), and \(\beta=D\rho\).
All operator products act on everything to their right. Define the
homogeneous-degree-preserving, raising-one and raising-two operators
\[
\begin{split}
L_0&=D^2+V_0,\\
L_1&=2\rho D^2+2\beta D+K_c\rho/2+(D\beta)/2,\\
L_2&=3\rho^2D^2+6\rho\beta D+3K_c\rho^2/4
                          +3\rho(D\beta)/2+5\beta^2/4.
\end{split}
\]
Construct homogeneous polynomials \(W_n,W_{n+1},W_{n+2},W_{n+3}\), with
smooth periodic coefficients, by \(W_n=AH_n\) and
\[
\Delta_\perp W_{n+1}=0,\quad
\Delta_\perp W_{n+2}=-L_0W_n,\quad
\Delta_\perp W_{n+3}=-L_0W_{n+1}-L_1W_n.
\]
At each degree impose the full Taylor substitution of both stated wall
graphs to that degree, with all degrees below \(n\) zero. The odd sections
are unique. For the even section fix the representative with no additional
\(H_{n+2}\) summand:
\[
\begin{gathered}
M=n+1,\quad \ell=A'/A=\ell_0-(n+1)\delta/\tau,\quad
C_\tau=2\tau\ell+\tau',\\
p_n=-[\ell'+\ell^2-n^2\tau^2+V_0]/(4M),\quad
q_n=nC_\tau/(4M),\quad B_n=n[v+M ae],\\
W_{n+2}=A\{r_\perp^2(p_nH_n+q_nC_n)+B_nC_{n+2}\}.
\end{gathered}
\]
This construction is well defined: \(A\) solves the first compatibility
equation, as the proof shows. It is a finite polynomial construction; no
infinite formal solution is required.

Let \(r=n+4\), \(\sigma=(-1)^{n/2}\), and
\[
\begin{split}
S_1&=[t^r]\sum_{j=n}^{n+3}W_j(s,t,f_1(s,t)),\\
S_2&=[t^r]\sum_{j=n}^{n+3}W_j(s,-f_2(s,t),t),\\
\mathscr F&=-L_0W_{n+2}-L_1W_{n+1}-L_2W_n,\\
\mathscr P_rQ&=\int_0^{\pi/2}\sin(r\theta)
                           Q(s,\cos\theta,\sin\theta)\,d\theta,\\
\mathscr R_n&=\mathscr P_r\mathscr F+r(S_1-\sigma S_2),\\
c_{n+2,1}&=\frac{(n+2)(n+4)}{n+3}\tau,\qquad
O_n=\int_0^L\frac{\mathscr R_n}{c_{n+2,1}h_{n+2}}\,ds.
\end{split}
\]
Here \([t^r]\) means the degree-\(r\) coefficient of the finite Taylor
substitution. Thus \(O_n\) is defined from the complete PDE row and both
original walls, not from the following identity.

**Theorem.** For every positive even integer \(n\), this obstruction obeys
\[
\boxed{\frac{O_n}{n(n+3)/(n+2)}
          =J_5+Z+\frac{K_{\rm new}}{2(n+1)(n+3)}.}
\]
For each nonzero real projection of an actual common field arising from
\(F_1=F_2\), its first transverse order is a finite positive even integer
\(n\), its leading coefficient is a nonzero real multiple of \(h_n\), and
the entire next forced periodic row requires \(O_n=0\). All homogeneous
constants of that forced row are retained. Two independent real
projections of the original unit-plane field require two distinct such
origins, after a real constant elimination if their initial origins agree.
Consequently a hypothetical equal-far-field pair necessarily satisfies
\[
K_{\rm new}=0,\qquad J_5+Z=0.
\]
In particular, under precisely the geometric hypotheses printed here,
\[
\boxed{(K_{\rm new},J_5+Z)\ne(0,0)\quad\Longrightarrow\quad
                 F_1\not\equiv F_2\text{ on }\mathbb S^2.}
\]
This is exclusion of the stated original pair. It asserts no genericity,
density or nonemptiness of the allowed geometric family, and makes no
claim for the simultaneous-zero case, twist zeros, other intersection
angles, or general uniqueness. Every use of a boundary Taylor polynomial
is finite and one-sided; no analytic wall or convergent normal series is
assumed.

## proof
# Proof of the nondegenerate orthogonal original-pair exclusion

## 1. Verified inputs and the exact orientation

The only mathematical predecessors are facts e134fee5ad2d6fa8 and
2c98210dc59fde04. We use the former's exact orthogonal transport and common
one-sided-jet scope, and the latter's finite boundary order for every real
projection of the actual coefficient-one field. Their native statements
and carrying proofs were read. The higher obstruction proved here is not
a conclusion of either predecessor.

Assume for contradiction that the two complete complex far fields in the
statement agree. Fact 2c98210dc59fde04(4), equivalently the jet entrance of
e134fee5ad2d6fa8, identifies U_1 and U_2 only on E. Near a point of the
exposed transverse curve, the two defining functions for the fluid sides,
together with a coordinate along the curve, give a connected common-fluid
positive quadrant. It meets E by exposure, hence is contained in E. Equality
of all derivatives there and their continuous one-sided limits gives one
common full jet on the curve. The zero traces of the two original fields
give both original wall substitutions of this jet. Naming the jet by a
smooth extension through one wall asserts no PDE through that material.

Here is the conversion to the predecessor, including the orientation and
factorials. Denote its normal coordinates by (u,v), so

    gamma + u nu_1 + v nu_2 = gamma + X e_1 + Y e_2,
    u=Y, v=X.

Its arclength orientation is the same T=nu_1 cross nu_2 as in this theorem.
Its twist, called tau_old here, is
nu_1' dot nu_2=e_2' dot e_1=-tau. Its first graph is
u=f_1(s,v); its second is v=-f_2(s,u). Therefore

    beta_1=6b, beta_2=-6f, beta_1-beta_2=6delta.

For even n and sigma=(-1)^(n/2),

    Im(u+iv)^n=Im(i^n conjugate(X+iY)^n)=-sigma H_n(X,Y).

Thus A=-sigma a_old. Substitution in the predecessor's exact equation
2 tau_old a_old'+tau_old' a_old=(n+1)(beta_1-beta_2)a_old/3
gives precisely

    tau A'+[tau'/2+(n+1)delta]A=0.                    (1.1)

No positive orientation of (T,e_1,e_2) is required for the metric below.
In fact the chosen swapped frame has negative orientation. The fixed
orientation is part of this statement; no extra change-of-frame invariance
is claimed.

Every nonzero real projection of U_1 is a nonzero real multiple of
Im(exp(-i theta)U_1) for some constant theta. It is nonzero in its connected
own exterior: on x=R d its incident term is an oscillatory real sine with
nonzero amplitude, and its scattered term is O(R^-1). Fact
2c98210dc59fde04(1) supplies a nonzero finite full boundary derivative for
every such projection at every original wall point.

Consequently its transverse homogeneous Taylor sections along the loop
cannot all vanish identically. If they did, differentiating them in s
would make the entire one-sided jet zero at every curve point, contrary to
that accepted finite-order statement. There is therefore a least transverse
degree n. The lowest PDE and two tangent-wall values say that this section
is a harmonic homogeneous polynomial vanishing on both axes. It must have

codex
The two cited facts use the same geometry and obstruction normalizations as this candidate. I’m checking the new third row and all-degree recursion, especially the claims made before the interval columns are periodic.
exec
/bin/bash -lc "sed -n '298,555p' ../fact_graph/facts/49bf9327e2f93d1d.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
**Theorem.** The following conclusions hold.

1. The construction (1)--(7) uses the complete original finite jet
   equations through the degree \(n+6\) compatibility, for every positive
   even \(n\), including \(n=2\). Its raw residual, before adding the
   degree-\(n+4\) free harmonic, is \((n+6)h_nE_n(C)\).
   Adding \(y(s)H_{n+4}\) and its complete degree-\(n+5\) response gives
   exactly
   \[
       \mathcal L_{n+4}y+(n+6)h_nE_n(C)=0.                       \tag{11}
   \]
   Equation (11) has a smooth periodic solution if and only if
   \(\Theta_n(C)=0\); when it has one, its arbitrary homogeneous constant
   is retained.

2. If \(O_j^{(1)}\) denotes the accepted first obstruction, normalized
   explicitly by
   \[
   O_j^{(1)}=\frac{j(j+3)}{j+2}
      \left[J_5+Z+\frac{K_{\rm new}}{2(j+1)(j+3)}\right],
   \]
   the full propagated constant response satisfies
   \[
       \Theta_n(C+\eta)-\Theta_n(C)=\eta O_{n+2}^{(1)}=0.
                                                                    \tag{12}
   \]
   All legal smooth periodic particular-representative changes give the
   same period. The exact evaluation is
   \[
       \boxed{\frac{\Theta_n}{n(n+5)/(n+4)}=J_7+B_n^{(2)}}.       \tag{13}
   \]
   In particular the seventh-wall term is a sum. The part of
   \(B_n^{(2)}\) involving sixth-wall coefficients is exactly
   \[
       4\int_0^L\frac{w^2}{\tau}(e f_{1,6}-a f_{2,6})\,ds .
                                                                    \tag{14}
   \]
   All remaining terms are given by the finite prescription (1)--(7);
   no unspecified residual is part of the definition.

3. The expression in (13) is the restriction to positive even integers
   of a single real rational function of \(n\), with
   \[
      \mathfrak d(n)[J_7+B_n^{(2)}]
              \text{ a polynomial of degree at most }8.        \tag{15}
   \]
   This is a proven upper bound, not a claimed exact generic degree.
   Formula (8) therefore gives exactly the coefficients of
   \(\mathfrak d(2+t)B_{2+t}^{(2)}\). There are no missing low-order or
   residue-class exceptions. A change of marked origin on the same
   oriented curve from \(0\) to \(b\) multiplies \(J_7\),
   \(B_n^{(2)}\), and all \(p_j,q_j\) by the common positive factor
   \(e^{-4\psi(b)}\); both conditions in (9)--(10) are consequently
   independent of this choice.

4. Every nonzero real projection of a hypothetical actual common field
   with \(F_1=F_2\) has a finite positive even origin \(n\) and must
   satisfy \(J_7+B_n^{(2)}=0\). The two actual real phases supply two
   distinct such origins after real constant elimination.
   \(H_{2,\mathrm{mon}}\) permits at most one positive even zero, and
   \(H_{2,\mathrm{dom}}\) permits none. Consequently
   \[
      \boxed{\text{(D0) and }(H_{2,\mathrm{mon}}\text{ or }
           H_{2,\mathrm{dom}})\quad\Longrightarrow\quad
             F_1\not\equiv F_2.}                               \tag{16}
   \]
   This is a new conditional exclusion of the stated original pair,
   with the fixed coefficient-one incident plane, original complete
   walls, and actual complete sources.

5. The dominance condition is compatible with arbitrary fixed lower
   data satisfying (D0) at the coefficient level: the seventh-wall sum
   alone can change \(J_7\) to either sign and arbitrary finite size.
   More precisely, relative to any already existing pair of smooth
   geometries satisfying all the stated geometric (D0) hypotheses, the
   first wall can be modified in an arbitrarily small collar by a
   \(C^1\)-small smooth perturbation which preserves the curve, the
   frame, all wall jets through six and their \(s\)-derivatives, and all
   the stated topological and exposure hypotheses, while prescribing
   \(J_7\) sufficiently far in the sign required by (10).
   This is a relative geometric compatibility statement. It asserts
   neither existence of a starting admissible (D0) geometry nor
   realization of an equal-data physical pair, and is not used to
   replace the given walls in (16).

All boundary expansions here are finite one-sided jets. No analytic wall,
convergent formal tower, genericity, density, or unconditional nonempty
family is asserted. Twist zeros, other angles, unrestricted (D0), and
general N/X/CB/SC uniqueness remain outside this theorem.

## proof
# Proof of the complete second obstruction and scoped exclusion

## 1. Accepted input and the exact finite-jet equation

The sole direct predecessor is fact 5c672a0e2a039ba2. Its full statement
and proof are used at their stated scopes: the complete conjugated
finite-jet equation, the first obstruction for every positive even
origin, its full inhomogeneous periodic equation, and the actual
two-real-origin entrance for the original coefficient-one plane.
Its predecessors e134fee5ad2d6fa8 and 2c98210dc59fde04 are not used outside
the scopes already included in that fact. No external theorem, computed
sample, unverified note, or independent helper result is a premise of
this proof.

Let rho=xX+yY, h=1-rho, Jrot=-Y partial_X+X partial_Y,
D=partial_s-tau Jrot, and beta=D rho=xi1 X+xi2 Y. In a sufficiently
small tube h>0. The accepted exact equation for W=h^(1/2)U is

 [Delta_perp+D(h^(-2)D)+k^2+Kc/(4h^2)
             +(D beta)/(2h^3)+5 beta^2/(4h^4)]W=0.             (P1)

Its wall substitutions are the original zero wall substitutions,
because h^(1/2) is a positive real unit. This multiplication also
preserves the leading section and the real physical span. We use it as
an exact change of finite jets; there is no assertion of PDE continuation
through material or convergence of a normal series.

Expand only the raising terms needed for the present row. The coefficient
of transverse degree a in the operator other than Delta_perp is

 Q_a=(a+1)rho^a D^2+a(a+1)rho^(a-1)beta D
      +(a+1)Kc rho^a/4+a(a+1)rho^(a-1)(D beta)/4
      +5a(a-1)(a+1)rho^(a-2)beta^2/24+k^2 1_(a=0).          (P2)

For example h^(-2) has coefficient (a+1)rho^a;
2 beta h^(-3)D has coefficient a(a+1)rho^(a-1)beta D;
the last coefficient is (5/4)binom(a+1,3).
A zero numerical coefficient is omitted before a negative power would
be read. Thus Q0 through Q4 in (P2) are the complete operators required,
including every potential and derivative term. The finite equations are

 Delta_perp W_(n+j)=-sum_(a=0)^(j-2) Q_a W_(n+j-2-a),
                         j=1,...,6,                         (P3)

with an empty sum for j=1 and W_n=h_n H_n.
In particular W_(n+5) is absent from the final PDE source but present
in both final wall substitutions.

## 2. The forced primitive and the first four solved rows

Write M=n+1 and ell=ell0-M delta/tau. The accepted first-row calculation
gives the canonical second section

 W_(n+2)=h_n{r_perp^2(p H_n+q C_n)+B_n C_(n+2)}
                         +z_n H_(n+2),
 p=-(ell'+ell^2-n^2 tau^2+k^2+Kc/4)/(4M),
 q=n(2tau ell+tau')/(4M)=-n delta/2,
 B_n=n[(f-b)/2+M ae].                                    (P4)

The first odd section is -n h_n[a C_(n+1)+e H_(n+1)].
The complete odd response to the last term in (P4) is
-(n+2)z_n[a C_(n+3)+e H_(n+3)]. Neither this function nor its
descendants will be removed.

For clarity the accepted full local first forcing is

 F_n=(d1-d2)+B+n Lcal+Sder/(n+3)
                         +2R/[(n+1)(n+3)],
 Lcal=delta(a^2-e^2)+tau(aa'-ee'),
 Sder=tau Vaux'+2delta Vaux.                             (P5)

Fact 5c672a0e2a039ba2 proves (P5) from the entire first finite row,
with the normalizations in its statement; it is not inferred from the
value of its periodic integral. It also proves

 (w/tau)Lcal=[w(a^2-e^2)/2]',
 (w/tau)Sder=(w Vaux)',
 L_(n+2) z_n=-n(n+4)h_n F_n,                             (P6)

where L_j here denotes the scalar operator mathcal L_j in the statement.
The complete solution of this forced equation is

 z_n=h_(n+2)[C-kappa_n integral_0^s (w/tau)F_n],
 kappa_n=n(n+3)/(n+2).                                  (P7)

Use (P5)--(P6) to perform only the two exact-derivative integrations.
This gives

 integral_0^s (w/tau)F_n
   =I0+n DeltaLambda+DeltaV/(n+3)
                              +2IR/[(n+1)(n+3)].        (P8)

Since h_(n+2)/h_n=w^(-1), (P7)--(P8) give exactly (2).
The periods of I0 and IR are respectively J5+Z and Knew/4. On (D0)
they vanish, and the other two differences in (P8) are periodic
functions by their explicit endpoint definitions. All constants C
therefore remain available, and every coefficient in (2) is smooth and
periodic. This proves the required periodicity without replacing z_n
by a homogeneous solution.

## 3. Verification of the real harmonic prescription

In the array calculations and denominator tables, V_j denotes the
array mathcal V_j in the statement. The scalar potential in (P4)
has been written out as k^2+Kc/4 to distinguish it from the array V0.

For a homogeneous function of degree d=n+j with angular frequency
m=n+q, the transverse Laplacian on the unit circle multiplies its
angular coefficient by

 d^2-m^2=(j-q)(2n+j+q).                                (P9)

For n>=2 and q=2-j,4-j,...,j-2 these factors are positive.
The smallest variable factor is 2(n+1). The homogeneous extension is
a polynomial: equivalently its complex angular factor has exponents

 A=n+(j+q)/2,   B=(j-q)/2

in (X+iY)^A(X-iY)^B, both nonnegative integers. This observation
only defines the real cosine and sine basis; all coefficient
operations in the statement are real. It includes signed frequencies
at n=2 and zero sine modes, without treating duplicate tags as
independent polynomials.

On the unit circle D acts on a real pair as
(c'-tau m s,s'+tau m c). Dividing W by h_n adds ell to each derivative,
which is exactly T_q. The four elementary products of cos(theta) and
sin(theta) with cos(m theta) and sin(m theta) give the two shifts in
M(u,v). Applying them to rho, beta, and D beta gives (3) directly
from (P2), in the displayed order. In particular T^2 differentiates
ell, tau, the wall functions, and every primitive as required.

At the first ray v1=(1,0), with wall direction w1=(0,1), the
degree-(n+j) complex angular factor at v1+u w1 is

 (1+iu)^(n+(j+q)/2)(1-iu)^((j-q)/2).

Its coefficient of u^h is i^h D_(j,q,h), by the binomial theorem.
At the second ray v2=(0,1), with the actual graph direction
w2=(-1,0), the same expression is multiplied by
sigma_n i^q, where sigma_n=(-1)^(n/2).
Replacing u by f_i(s,t)/t, and extracting total degree n+k, gives
precisely the finite composition coefficient A_(i,k-j,h).
Thus the exact lower wall shifts satisfy

 S_(1,k)=h_n U_(1,k),    S_(2,k)=sigma_n h_n U_(2,k).     (P10)

All terms with j<k occur in (4). This also proves there is a single
rational formula across the two even residue classes.

Dividing the source coefficient in (P3) by (P9) proves (5).
The first ray value of the particular is sum p^c. The cosine
harmonic has first ray value one, so (6) fixes its coefficient.
For odd j the second ray value of the sine harmonic, divided by
sigma_n, is sin(j pi/2)=1 or -1. The cosine modes vanish on this
ray. This gives the odd line of (6), uniquely.

At j=2, the construction just checked agrees with (P4); its only free
harmonic is z_n H_(n+2). At j=3, odd uniqueness gives the accepted
complete third section including its z_n response.
At j=4, the compatibility of the two ray values is exactly the complete
first obstruction equation in (P6), which (2) solves.
The choice s_(4,4)=0 fixes one periodic particular section. At j=5,
odd uniqueness again imposes both full wall values. Therefore the
prescription solves every required lower PDE and both wall substitutions
through n+5. It does not assume existence of an infinite formal field.


exec
/bin/bash -lc "rg -ni 'do.?not.?cite|forbidden|citation|reference' ../expert_guidance/GUIDANCE.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
exec
/bin/bash -lc "sed -n '579,755p' ../fact_graph/facts/5c672a0e2a039ba2.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 exited 1 in 0ms:
 succeeded in 0ms:
## 6. An all-degree rational identity

We reduce the finite expressions (5.7). Define functions independent of n:

    Lcal=delta(a^2-e^2)+tau(aa'-ee'),
    V_aux=(ae)'/tau+(a'x-e'y)/(2tau)+(b'-f')/(4tau)
       +(delta/tau^2)[2ae+ax-ey+(b-f)/2-xy/2]
       +3(ay+ex)/2+(x^2-y^2)/2,
    S_der=tau V_aux'+2delta V_aux.                      (6.1)

With B,R as explicitly defined in the statement, the identity to prove is

    F_n=(d_1-d_2)+n Lcal+B+R/(n+1)+(S_der-R)/(n+3).     (6.2)

Here is a finite polynomial coefficient verification, valid for an
indeterminate n. It supplies an algebra check for all degrees, rather
than substituting finitely many values of n. Write u=delta/tau. In
(3.2), (4.1)--(4.6) and (5.1), (5.4), replace every occurrence of nabla^2 z,
ell and ell'+ell^2 by

    nabla^2 z=z''+2ell z'+(ell'+ell^2)z,
    ell=ell_0-(n+1)u,
    ell'+ell^2=ell_0'+ell_0^2
                   -(n+1)(u'+2ell_0 u)+(n+1)^2u^2,      (6.3)
    Ctau=-2(n+1)delta, q=-n delta/2,
    ell_0'=-tau''/(2tau)+(tau')^2/(2tau^2),
    u'=delta'/tau-delta tau'/tau^2.

Multiply (5.7) minus (d_1-d_2) by N=n^2+4n+3.
The apparent factor 1/n cancels upon inserting B_n=n[v+(n+1)ae]
and the two derivative expressions (4.6). Expanding by (6.3) and
collecting powers gives the following complete coefficient table:

| Power of n | Coefficient in N[F_n-(d_1-d_2)] |
|---|---|
| 3 | delta(a^2-e^2)+tau(aa'-ee') = Lcal |
| 2 | 4Lcal+B |
| 1 | 3Lcal+4B+tau V_aux'+2delta V_aux |
| 0 | 3B+2R+tau V_aux'+2delta V_aux |
| powers above 3 | 0 |

This table is an identity between the explicit scalar expressions already
printed; it entails no PDE assumption beyond the earlier rows. Some
details of the collection, useful for verifying all its derivative and
potential terms, are as follows. The sum of the two simple-pole residues
in (5.7) is S_der. Its second-derivative part is

    (ae)''-(tau'/tau)(ae)'
     +(a''x+a'x'-e''y-e'y')/2-(tau'/tau)(a'x-e'y)/2
     +(b''-f'')/4-(tau'/tau)(b'-f')/4.                  (6.4)

These are exactly tau times the derivatives of the first three terms of
V_aux. The terms involving delta or delta' are
tau times the derivative of
(delta/tau^2)[2ae+ax-ey+(b-f)/2-xy/2], together with 2delta
times those first four terms. The remaining part is

    3tau(ay+ex)'/2+3delta(ay+ex)
                       +tau(xx'-yy')+delta(x^2-y^2),   (6.5)

which is tau times the derivative plus 2delta times the last two terms
of V_aux. The residue at n=-1 is

    (v/2-ae)[V_0-tau^2+ell_0'+ell_0^2]
      +[-a J(x)+e J(y)]/8
      +3tau(ay'+ex')/4-tau'(ay+ex)/8+G_-/4 = R.        (6.6)

The equality in (6.6) uses
ell_0'+ell_0^2=-tau''/(2tau)+3(tau')^2/(4tau^2).
The other residue is S_der-R. Removing them from (5.7) leaves the
polynomial n Lcal+B. Its fourth-wall-jet terms are 2(ag+ec);
its cubic products are
(-2ae+3v)(a^2+e^2)-delta(a^2-e^2)/2.
Its remaining derivative, frame and u terms are respectively

    tau(aa'-ee')-a'e'-tau(a'y+e'x),
    -ae tau^2-3delta(ay+ex)-delta(x^2-y^2)-tau^2xy/2+v tau^2,
    u^2[-2ae-ax+ey+v+xy/2]+u[-2(ae)'-a'x+e'y+v'].

These are exactly all remaining terms of B. Together (6.3)--(6.6)
and the coefficient table give the explicit polynomial identity

    N[F_n-(d_1-d_2)]
       =Lcal n^3+(4Lcal+B)n^2
           +(3Lcal+4B+S_der)n+(3B+2R+S_der),           (6.7)

which is equivalent to (6.2) by multiplying out its right side.

There is also a short separate check on the full k^2 dependence, where
omitting the potential in (4.2) would change the answer. The k^2 part of
Sigma/n is
k^2[(n-1)ae+v]/[2(n+1)], and that of
-V_B/[2n(n+3)] is -k^2[v+(n+1)ae]/[2(n+3)].
Z_op and G contain no k^2. Their sum is
k^2(v-2ae)/[(n+1)(n+3)], agreeing with 2R/N.
In particular nV_0a and nV_0e in (4.2) contribute +aeV_0 to F_n
through aZ_1-eZ_2. There is no -aeV_0 constant left in B:
its printed term is -ae tau^2.

All divisions in the calculation are by nonzero integers or products of
n, n+1, n+2, n+3 and tau. They are valid at every even n>=2. There is no
division by n-2; at n=2 the factor n-2 in (5.1) is simply zero. The
frequency n-1 is then one, and the occurrence of frequency n-2 is C_0
or H_0, already included in (5.3). The rational identity (6.7) therefore
includes the lowest origin without a limiting convention.

Finally w'=2delta w/tau. Direct product differentiation gives the two
weighted derivative identities

    (w/tau)Lcal=[w(a^2-e^2)/2]',
    (w/tau)S_der=(w V_aux)'.                           (6.8)

Every factor on the right is smooth and periodic because psi(L)=0.
Their integrals over [0,L] vanish.

## 7. The full forced equation, every free constant, and normalization

The previous sections computed the column with normalized A=h_n and z=0.
For a physical real projection A=alpha h_n with alpha a nonzero real
constant, every displayed lower forcing section is multiplied by alpha.
The general even section still contains z(s)H_(n+2).
Its complete degree n+3 response is

    -(n+2)z(s)[a C_(n+3)+e H_(n+3)],                  (7.1)

in addition to alpha times (4.5). This response has zero transverse
Laplacian and is forced by the two quadratic-wall shifts of zH_(n+2).
Both harmonic coefficients in that odd degree are fixed by these wall
values. In particular (7.1) is included when the full row is restored.

For any even j define the scalar operator

    L_j z=j(j+2)/(j+1) [tau z'+(tau'/2+(j+1)delta)z],
    c_(j,1)=j(j+2)tau/(j+1).                          (7.2)

To compute the z contribution to the raw angular residual directly, put
j=n+2. The source -L_0(zH_j) has C_j coefficient
j(2tau z'+tau'z). Its projection against H_(j+2) multiplies this by
(j+2)/[2(j+1)]. Its two complete wall shifts from zH_j and (7.1)
have combined contribution j delta z, multiplied by j+2 in the
boundary residual. The quadratic products cancel between the walls,
as in (3.3). Summing gives exactly (7.2), with no normalization factor
left unaccounted for. The entire equation is therefore

    L_(n+2) z = -alpha n(n+4)h_n F_n.                 (7.3)

This is the complete forced equation, not a homogeneous approximation.
Since L_j h_j=0, its full solution on [0,L] is

    z(s)=h_(n+2)(s)
       [C-alpha*n(n+3)/(n+2)
                    * integral_0^s (w(t)/tau(t))F_n(t) dt],            (7.4)

where C is an arbitrary real constant for a real projection, and an
arbitrary complex constant for complex data. We used

    h_n/h_(n+2)=w,
    c_(n+2,1)*[n(n+3)/(n+2)]=n(n+4)tau.               (7.5)

Thus z is smooth periodic if and only if alpha O_n=0, where the
definition of O_n in the statement and (5.7) give

    O_n=[n(n+3)/(n+2)] integral_0^L (w/tau)F_n ds.     (7.6)

When alpha O_n=0 all values of C remain allowed at this row. Subsequent
rows, which are outside this proof, may constrain C, but cannot be used
to set it to zero here.

For completeness, the degree n+4 unknown is not removed either.
Delta_perp maps the finite-dimensional homogeneous polynomials of degree
n+4 onto those of degree n+2. A polynomial right inverse can be obtained
by integrating twice in X and then finitely correcting with alternating
X antiderivatives of successive even Y derivatives; the last derivative
vanishes because the input is a polynomial. Its kernel is
span{C_(n+4),H_(n+4)}. Condition (5.6) is exactly the compatibility
of its two ray values. When it holds, the C_(n+4) coefficient fixes
the first ray and hence the second, and an arbitrary smooth periodic

exec
/bin/bash -lc "sed -n '619,695p' ../fact_graph/facts/49bf9327e2f93d1d.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
## 5. New harmonic transport, constants, and representative invariance

Put j=n+4 and add y H_j to the degree-j section. Its full next response
is -j y[a C_(j+1)+e H_(j+1)]. This is harmonic, and its two coefficients
are forced by the quadratic-wall displacements of yH_j.
The final source contribution is -Q0(yH_j).
Its cosine coefficient is j(2tau y'+tau'y), whose angular projection
is multiplied by (j+2)/[2(j+1)].
The combined two wall shifts contribute j delta y, multiplied by j+2
in the raw residual; the quadratic products cancel.
Their sum is exactly

 L_j y=j(j+2)/(j+1)[tau y'+(tau'/2+(j+1)delta)y].        (P14)

This proves (11), including the full n+5 response. Since L_j h_j=0,
the entire solution of this row is

 y=h_j[C4-integral_0^s (n+6)h_n E_n(C)/(c_(j,1)h_j)] . (P15)

Every homogeneous constant C4 is retained.
The integrand has period integral Theta_n(C), because
h_n/h_(n+4)=w^2 and c_(n+4,1)=(n+4)(n+6)tau/(n+5).
Consequently (P15) is periodic exactly when Theta_n(C)=0.
The preceding polynomial sufficiency argument then constructs the
degree n+6 section, still with its own arbitrary sine harmonic.

We now compute the response to C before selecting C=0 for the period.
Set m=n+2 and replace C by C+eta in the full five sections.
The complete difference chain is:

 degree m:       eta h_m H_m;
 degree m+1:    -eta m h_m[a C_(m+1)+e H_(m+1)];
 degree m+2:     eta times the accepted canonical second section
                 for origin m, with its additional H_(m+2)
                 coefficient zero;
 degree m+3:     eta times the accepted complete canonical third
                 section for that origin.

To check the third line, its only PDE source is -Q0(eta h_m H_m).
The inverse factor in (5) is 4(m+1), exactly the accepted second
particular factor. Both ray values are its complete origin-m lower
shifts, and the additional sine harmonic is zero in both prescriptions.
Thus the polynomials coincide. For the fourth line the sources are
-Q0 of the entire degree m+1 difference and -Q1 of the degree m
difference, and both wall values include that just-matched degree m+2
section. Odd uniqueness proves equality with the entire third
section, not only its leading harmonic.
This verifies all propagated states through n+5.

It follows, in this fixed real harmonic prescription, that the raw
residual difference is exactly eta times the accepted raw first
residual R_m^(1). With a different smooth periodic particular
prescription, the degree m+2 comparison can instead differ by
chi(s)H_(m+2). Its degree m+3 comparison then differs by
-(m+2)chi[a C_(m+3)+e H_(m+3)], and (P14) adds
L_(m+2)chi to the raw residual. The normalization is the same
c_(m+2,1)h_(m+2) as in the accepted definition of O_m^(1).
The derivative contribution has period

 integral_0^L L_(m+2)chi/(c_(m+2,1)h_(m+2))
       =integral_0^L (chi/h_(m+2))'=0.                 (P16)

Thus the exact change is eta O_m^(1), with no extra degree factor.
On (D0) the accepted formula gives O_m^(1)=0 for every positive
even m, proving (12).

A legal representative change at degree n+2 is paid by subtracting
the same periodic function from its free coefficient. This keeps
the full degree n+2 section unchanged; the complete degree n+3
section is then unchanged by odd uniqueness. Any remaining
degree n+4 difference is a periodic sine harmonic, whose full
n+5 response and zero-period transport are given by (P14)--(P16).
An independent change of the integration constant is exactly the
chain just computed. This covers all legal periodic representatives.
It justifies selecting C=0 in (7) while keeping the entire particular
function (2). It says nothing about any n+8 row.


codex
The third-row projection factors, constant responses, and eighth- and ninth-wall terms check out. I’m now checking whether the delayed period equations give every periodic formal tower and support the finite matrix classification.
exec
/bin/bash -lc "sed -n '804,882p' ../fact_graph/facts/5c672a0e2a039ba2.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
## 8. Two actual physical origins and the contradiction

Let V=span_R{Re U_1,Im U_1}. Every nonzero real coefficient vector gives
a nonzero field in G_1 by the plane-at-infinity argument in Section 1;
therefore dim_R V=2. Its elements have common two-wall finite jets because
they are real projections of the two original equal fields on E.
Every nonzero element has a finite first degree by the scoped finite-order
input from fact 2c98210dc59fde04. For each such first degree, the lowest
section and (1.1) show that the degree is even and that its leading
real coefficient lies in span_R{h_n}.

Choose two real linearly independent elements v_1,v_2 of V. If their
first degrees differ, label them n<m. If their first degrees coincide
at n, write their leading coefficients alpha_1 h_n and alpha_2 h_n.
The scalar alpha_2/alpha_1 is REAL and independent of s. The field

    v_2-(alpha_2/alpha_1)v_1

is a nonzero element of V, by the independence of v_1,v_2. Its jets
through degree n vanish, so its finite first degree m is strictly
greater than n. It has a leading nonzero real multiple of h_m.
Thus the full actual two-dimensional space always supplies two
different positive even origins. This elimination does not throw away
the later physical phase or replace it by a formal solution.

One may make the same conclusion using one constant complex phase
rotation. The first complex leading coefficient is a constant complex
multiple of the positive h_n. Rotate to make it real. The imaginary
projection has no section at or below n and is still a nonzero original
real projection. Its finite first degree is m>n. Write the first real
and imaginary field coefficients as alpha h_n and beta h_m, with
nonzero real alpha,beta.

The relationship with both complete original sources is explicit.
Let q_j=partial_(nu_j)U_j. On wall 1 its leading coefficients are
n alpha h_n and m beta h_m; on wall 2 they are
-sigma_n n alpha h_n and -sigma_m m beta h_m, where
sigma_l=(-1)^(l/2). Indeed nu_1=e_2 and nu_2=e_1 at the curve, so the
leading derivatives of H_l on the respective rays are l and
-sigma_l l. The actual unit normals, the graph substitutions and the
unit h^(-1/2) are real and triangular in transverse order. They change
only higher coefficients of these source expansions. Thus after the
constant rotation, on the respective complete sources the first
transverse current coefficients are

    [t^(n+m-3)] Im(conjugate(q_1) partial_t q_1)
                      =nm(m-n)alpha beta h_n h_m,
    [t^(n+m-3)] Im(conjugate(q_2) partial_t q_2)
                      =sigma_n sigma_m nm(m-n)alpha beta h_n h_m.   (8.1)

Both are nowhere zero. To check this without suppressing any lower real
term, write q=u+iv. Then Im(conjugate(q)q_t)=u v_t-v u_t.
Its first term is (m-n) times the two leading coefficients, at degree
n+m-3. Every later real coefficient times the leading imaginary one
has larger degree, and the imaginary source has no earlier coefficient.
This is also exactly the two-origin mechanism in
2c98210dc59fde04(4)--(5). All other source coefficients and all other
parts of the two original walls remain present; (8.1) records necessary
coefficients of their full sources, not substitute sources.

Apply (7.3)--(7.7) separately to these two actual real projections.
Both actual next coefficients are periodic, so

    0=J_5+Z+K_new/[2(n+1)(n+3)],
    0=J_5+Z+K_new/[2(m+1)(m+3)].                       (8.2)

The positive integers satisfy n<m, and
(n+1)(n+3)<(m+1)(m+3). Subtracting the two equations in (8.2)
forces K_new=0; either equation then forces J_5+Z=0.
This contradicts the stated nondegeneracy assumption and proves
F_1 is not identically equal to F_2.

The argument proves necessity for actual finite jets and uses the original
unit incident plane to guarantee two independent physical real phases.
It needs no realization or convergence of any infinite formal tower.
It asserts no equality of the fields in a hidden common-fluid component,
no continuation through material, and no exclusion in the simultaneous
zero case. This completes the scoped original-pair theorem.


exec
/bin/bash -lc "rg -n '\"(U_i|U_j|U_1|U1|sound.soft|actual|CB|SC|N)\"|locally H|H\\"'^1|H¹'"' ../fact_graph/glossary.json" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 exited 2 in 0ms:
rg: ../fact_graph/glossary.json: IO error for operation on ../fact_graph/glossary.json: No such file or directory (os error 2)

exec
/bin/bash -lc "sed -n '873,921p' ../fact_graph/facts/49bf9327e2f93d1d.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
## 8. The finite coefficient tests and the actual original pair

Let P(t)=mathfrak d(2+t)[J7+B_(2+t)^(2)].
By Section 6 this is exactly the polynomial (9). Under either
nonconstant alternative of H2_mon it is strictly monotone on
t>=0: each nonconstant power is increasing, and at least one
coefficient has the common strict sign. Under its constant alternative
it has no zero. Since mathfrak d(n)>0 for n>=2, there is at most
one positive even zero of the normalized period.

For H2_dom, write Q(t)=sum q_jt^j. For 0<=t<=R_Q,
|Q(t)|<=C_Q and mathfrak d(2+t)>=mathfrak d(2)=105. Hence

 epsilon_Q P(t)>=105 epsilon_Q J7-C_Q>0.             (P22)

For nonconstant Q and t>=R_Q>=1,

 epsilon_Q Q(t)>=|q_M|t^M-S_Q t^(M-1)>0,             (P23)

because |q_M|R_Q=|q_M|+S_Q.
For nonzero constant Q its signed value is positive; for Q=0 it is
zero. In every case the signed J7 term is positive by (10).
Thus P has no zero for t>=0. This proves the dominance claim by
finite inequalities on explicitly specified coefficients.

Now suppose the two actual complete complex far fields agree.
Fact 5c672a0e2a039ba2 supplies a common one-sided jet on the exposed
curve for the original fields, and gives a finite even origin
for every nonzero real projection. Its leading section is
alpha h_n H_n for a nonzero real constant alpha. Divide this
projection by alpha solely for calculating its normalized necessary
row. Its actual coefficients obey the complete equations in
Sections 1--5, including some constant C and its actual periodic
degree n+4 amplitude. Equation (P15) forces Theta_n=0, hence
J7+B_n^(2)=0.

The real span of Re U1 and Im U1 has dimension two by the accepted
unit-plane-at-infinity entrance. If two independent real elements
have the same leading degree n, their leading coefficients are
alpha1 h_n and alpha2 h_n with real constants. Subtracting
(alpha2/alpha1) times the first from the second leaves a nonzero
actual real projection with a strictly larger finite first degree.
Thus two distinct positive even origins always occur.
They contradict either finite condition just proved. This establishes
(16) for the given original pair, without modifying its walls,
sources, wave, or measurement. The dominance test already excludes
one nonzero projection, but the same accepted two-origin consumer
also applies to it.


codex
The delayed equations also hold for the interval columns before periodicity is imposed. Each non-root equation determines one pending constant, and each root equation constrains only earlier root parameters. I’m completing the source and hypothesis checks before writing the report.
exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/synthesize-verification-report/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
name: synthesize-verification-report
description: Aggregate all detected errors and gaps into the final verification report, apply strict accept/reject logic, and produce repair hints when rejected.
---

# Synthesize Verification Report

Produce the final verification output JSON and verdict.

## Input Contract

Aggregate all findings you produced earlier in this verification session — the
per-item records from the sequential check and the reference check, held in
context. Each issue must include `location` and `issue`.

## Procedure

1. Collect all critical errors and all gaps from previous checks.
2. Build a complete `verification_report` object with:
   - `summary`
   - `critical_errors`
   - `gaps`
3. Apply strict verdict rule:
   - `correct` iff `critical_errors=[]` and `gaps=[]`.
   - otherwise `wrong`.
4. If verdict is `wrong`, produce concrete non-empty `repair_hints`.
5. Self-check the JSON against its schema before emitting — do this by reasoning, not by calling a tool:
   - `verdict` is exactly `"correct"` or `"wrong"`,
   - `repair_hints` is non-empty **iff** `verdict == "wrong"` (empty string when `"correct"`),
   - every entry of `critical_errors` and `gaps` has both `location` and `issue`,
   - the verdict is consistent with the rule in step 3 (any critical error or gap forces `"wrong"`).
   If the self-check fails, correct the object before continuing.
6. Write the final JSON to the run's result file and emit it as your final message.
   Use the exact absolute output path supplied in the launch prompt
   (by default `runs/{run_id}/verification.json` in the verifier home).
   The verify service reads this file
   back and returns it verbatim as the HTTP `/verify` response; you invoke no MCP
   tool to persist it. Stop only after the file is written and the same JSON is
   your final message.

## Output Contract

Final output JSON:

```json
{
  "verification_report": {
    "summary": "string",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
```

If there is any error or gap, verdict must be `"wrong"` and `repair_hints` must be non-empty.

## Tools

- None — you build, self-check, and write the report by reasoning. The final JSON
  is written to the output path supplied in the launch prompt; the verify service returns it
  as the `/verify` response.

(The verdict is the verifier's only output — no memory is written; the worker does
all writing to global memory and the fact graph.)

codex
The proof passes the sequential and source checks. I’m writing a `correct` verdict for the stated formal classification and conditional pair exclusion.
apply patch
patch: completed
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261013T185117Z_b1b7a9857067/verification.json
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261013T185117Z_b1b7a9857067/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261013T185117Z_b1b7a9857067/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..2c175dcc4421c1c967b5907ad34d291eb423d399
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261013T185117Z_b1b7a9857067/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified the statement and proof sequentially, checking signed predecessors 49bf9327e2f93d1d and 5c672a0e2a039ba2 against the uses made of them. Their hypotheses and normalizations support the D0 equivalence, second obstruction polynomial, and actual two-phase common-jet entrance. The complete operator expansion, polynomial inverse, wall sums, and angular projection establish the third residual. The harmonic transport, propagated constant responses, ninth-wall term, and complete eighth-wall contribution have the stated signs and factors. The all-degree interval recursion solves every pointwise compatibility and gives the delayed period identity before imposing periodicity, including the absence of both later constants. Non-root elimination and the retained root equations therefore produce the stated strictly lower triangular matrix. Both directions of the formal-kernel isomorphism are justified, including smooth periodicity of all derivatives, delayed coefficient stabilization, and unique continuation after the last root. The finite path formula and adjacent coupling identity follow from this elimination. The accepted finite-order entrance makes the actual two-dimensional real phase space inject into the formal kernel, proving the conditional exclusion. The identically-zero polynomial branch is correctly separated from the finite classification. The statement is self-contained; no prohibited justification, inherited conditional-premise defect, critical error, or gap was found. There are no external-paper citations requiring retrieval.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261013T185117Z_b1b7a9857067/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261013T185117Z_b1b7a9857067/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..2c175dcc4421c1c967b5907ad34d291eb423d399
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261013T185117Z_b1b7a9857067/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified the statement and proof sequentially, checking signed predecessors 49bf9327e2f93d1d and 5c672a0e2a039ba2 against the uses made of them. Their hypotheses and normalizations support the D0 equivalence, second obstruction polynomial, and actual two-phase common-jet entrance. The complete operator expansion, polynomial inverse, wall sums, and angular projection establish the third residual. The harmonic transport, propagated constant responses, ninth-wall term, and complete eighth-wall contribution have the stated signs and factors. The all-degree interval recursion solves every pointwise compatibility and gives the delayed period identity before imposing periodicity, including the absence of both later constants. Non-root elimination and the retained root equations therefore produce the stated strictly lower triangular matrix. Both directions of the formal-kernel isomorphism are justified, including smooth periodicity of all derivatives, delayed coefficient stabilization, and unique continuation after the last root. The finite path formula and adjacent coupling identity follow from this elimination. The accepted finite-order entrance makes the actual two-dimensional real phase space inject into the formal kernel, proving the conditional exclusion. The identically-zero polynomial branch is correctly separated from the finite classification. The statement is self-contained; no prohibited justification, inherited conditional-premise defect, critical error, or gap was found. There are no external-paper citations requiring retrieval.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261013T185117Z_b1b7a9857067/verification.json' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
{
  "verification_report": {
    "summary": "Verified the statement and proof sequentially, checking signed predecessors 49bf9327e2f93d1d and 5c672a0e2a039ba2 against the uses made of them. Their hypotheses and normalizations support the D0 equivalence, second obstruction polynomial, and actual two-phase common-jet entrance. The complete operator expansion, polynomial inverse, wall sums, and angular projection establish the third residual. The harmonic transport, propagated constant responses, ninth-wall term, and complete eighth-wall contribution have the stated signs and factors. The all-degree interval recursion solves every pointwise compatibility and gives the delayed period identity before imposing periodicity, including the absence of both later constants. Non-root elimination and the retained root equations therefore produce the stated strictly lower triangular matrix. Both directions of the formal-kernel isomorphism are justified, including smooth periodicity of all derivatives, delayed coefficient stabilization, and unique continuation after the last root. The finite path formula and adjacent coupling identity follow from this elimination. The accepted finite-order entrance makes the actual two-dimensional real phase space inject into the formal kernel, proving the conditional exclusion. The identically-zero polynomial branch is correctly separated from the finite classification. The statement is self-contained; no prohibited justification, inherited conditional-premise defect, critical error, or gap was found. There are no external-paper citations requiring retrieval.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261013T185117Z_b1b7a9857067/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261013T185117Z_b1b7a9857067/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..2c175dcc4421c1c967b5907ad34d291eb423d399
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261013T185117Z_b1b7a9857067/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified the statement and proof sequentially, checking signed predecessors 49bf9327e2f93d1d and 5c672a0e2a039ba2 against the uses made of them. Their hypotheses and normalizations support the D0 equivalence, second obstruction polynomial, and actual two-phase common-jet entrance. The complete operator expansion, polynomial inverse, wall sums, and angular projection establish the third residual. The harmonic transport, propagated constant responses, ninth-wall term, and complete eighth-wall contribution have the stated signs and factors. The all-degree interval recursion solves every pointwise compatibility and gives the delayed period identity before imposing periodicity, including the absence of both later constants. Non-root elimination and the retained root equations therefore produce the stated strictly lower triangular matrix. Both directions of the formal-kernel isomorphism are justified, including smooth periodicity of all derivatives, delayed coefficient stabilization, and unique continuation after the last root. The finite path formula and adjacent coupling identity follow from this elimination. The accepted finite-order entrance makes the actual two-dimensional real phase space inject into the formal kernel, proving the conditional exclusion. The identically-zero polynomial branch is correctly separated from the finite classification. The statement is self-contained; no prohibited justification, inherited conditional-premise defect, critical error, or gap was found. There are no external-paper citations requiring retrieval.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

codex
{
  "verification_report": {
    "summary": "Verified the statement and proof sequentially, checking signed predecessors 49bf9327e2f93d1d and 5c672a0e2a039ba2 against the uses made of them. Their hypotheses and normalizations support the D0 equivalence, second obstruction polynomial, and actual two-phase common-jet entrance. The complete operator expansion, polynomial inverse, wall sums, and angular projection establish the third residual. The harmonic transport, propagated constant responses, ninth-wall term, and complete eighth-wall contribution have the stated signs and factors. The all-degree interval recursion solves every pointwise compatibility and gives the delayed period identity before imposing periodicity, including the absence of both later constants. Non-root elimination and the retained root equations therefore produce the stated strictly lower triangular matrix. Both directions of the formal-kernel isomorphism are justified, including smooth periodicity of all derivatives, delayed coefficient stabilization, and unique continuation after the last root. The finite path formula and adjacent coupling identity follow from this elimination. The accepted finite-order entrance makes the actual two-dimensional real phase space inject into the formal kernel, proving the conditional exclusion. The identically-zero polynomial branch is correctly separated from the finite classification. The statement is self-contained; no prohibited justification, inherited conditional-premise defect, critical error, or gap was found. There are no external-paper citations requiring retrieval.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261013T185117Z_b1b7a9857067/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261013T185117Z_b1b7a9857067/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..2c175dcc4421c1c967b5907ad34d291eb423d399
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261013T185117Z_b1b7a9857067/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified the statement and proof sequentially, checking signed predecessors 49bf9327e2f93d1d and 5c672a0e2a039ba2 against the uses made of them. Their hypotheses and normalizations support the D0 equivalence, second obstruction polynomial, and actual two-phase common-jet entrance. The complete operator expansion, polynomial inverse, wall sums, and angular projection establish the third residual. The harmonic transport, propagated constant responses, ninth-wall term, and complete eighth-wall contribution have the stated signs and factors. The all-degree interval recursion solves every pointwise compatibility and gives the delayed period identity before imposing periodicity, including the absence of both later constants. Non-root elimination and the retained root equations therefore produce the stated strictly lower triangular matrix. Both directions of the formal-kernel isomorphism are justified, including smooth periodicity of all derivatives, delayed coefficient stabilization, and unique continuation after the last root. The finite path formula and adjacent coupling identity follow from this elimination. The accepted finite-order entrance makes the actual two-dimensional real phase space inject into the formal kernel, proving the conditional exclusion. The identically-zero polynomial branch is correctly separated from the finite classification. The statement is self-contained; no prohibited justification, inherited conditional-premise defect, critical error, or gap was found. There are no external-paper citations requiring retrieval.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

tokens used
79,239
{
  "verification_report": {
    "summary": "Verified the statement and proof sequentially, checking signed predecessors 49bf9327e2f93d1d and 5c672a0e2a039ba2 against the uses made of them. Their hypotheses and normalizations support the D0 equivalence, second obstruction polynomial, and actual two-phase common-jet entrance. The complete operator expansion, polynomial inverse, wall sums, and angular projection establish the third residual. The harmonic transport, propagated constant responses, ninth-wall term, and complete eighth-wall contribution have the stated signs and factors. The all-degree interval recursion solves every pointwise compatibility and gives the delayed period identity before imposing periodicity, including the absence of both later constants. Non-root elimination and the retained root equations therefore produce the stated strictly lower triangular matrix. Both directions of the formal-kernel isomorphism are justified, including smooth periodicity of all derivatives, delayed coefficient stabilization, and unique continuation after the last root. The finite path formula and adjacent coupling identity follow from this elimination. The accepted finite-order entrance makes the actual two-dimensional real phase space inject into the formal kernel, proving the conditional exclusion. The identically-zero polynomial branch is correctly separated from the finite classification. The statement is self-contained; no prohibited justification, inherited conditional-premise defect, critical error, or gap was found. There are no external-paper citations requiring retrieval.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
