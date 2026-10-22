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
