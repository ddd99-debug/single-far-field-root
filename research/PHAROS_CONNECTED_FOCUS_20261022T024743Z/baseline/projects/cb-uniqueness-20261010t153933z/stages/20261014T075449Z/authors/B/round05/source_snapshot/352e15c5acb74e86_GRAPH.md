---
fact_id: 352e15c5acb74e86
problem_id: cb-uniqueness-20261010t153933z
author: stage11b
predecessors: [e134fee5ad2d6fa8, 2c98210dc59fde04, 5c672a0e2a039ba2]
glossary_introduces: {}
external_refs: []
---

## statement
# Finite-order twist-zero restriction and full first-successor residue exclusion

Stage11 author stage11b, round02. Execution backend PHAROS.
Status AUTHOR_UNVERIFIED. Classifications NECESSARY_CONSTRAINT and
SCOPED_PAIR_EXCLUSION candidate. No native submission or fact_id.

Fix k>0 and d in the unit sphere S^2 before choosing two obstacles, and
keep the coefficient-one plane p(x)=exp(ik d dot x). For i=1,2 let D_i
be a nonempty bounded open subset of R^3 with path-connected material,
connected complete compact embedded one-sided C-infinity boundary
Gamma_i, and connected own exterior G_i=R^3 minus closure(D_i).
Let U_i=p+s_i be its actual sound-soft field, locally H^1 up to its wall,
solving (Delta+k^2)U_i=0 throughout G_i and U_i=0 on all of Gamma_i,
with outgoing s_i. Use the complete complex far-field convention

    s_i(R omega)=exp(ikR)F_i(omega)/(4 pi R)+O(R^-2).

Let E be the unbounded component of G_1 intersect G_2. Suppose a smooth
embedded closed curve gamma lies in Gamma_1 intersect Gamma_2 intersect
boundary(E) and the material-outward normals satisfy nu_1 dot nu_2=0
along gamma. Give gamma arclength s of period L>0 and orientation
T=gamma'=nu_1 cross nu_2. Set e_1=nu_2, e_2=nu_1. Define the smooth
real functions x,y,tau by

    T'=x e_1+y e_2, e_1'=-x T+tau e_2, e_2'=-y T-tau e_1.

In Phi(s,X,Y)=gamma(s)+X e_1(s)+Y e_2(s), write the ACTUAL walls as

    Gamma_1: (X,Y)=(r,f_1(s,r)),
    Gamma_2: (X,Y)=(-f_2(s,r),r),
    f_1=a r^2+b r^3+c r^4+d_1 r^5+O(r^6),
    f_2=e r^2+f r^3+g r^4+d_2 r^5+O(r^6).

The coefficients include their Taylor factorial denominators and are
real smooth functions. Here d_1,d_2 are wall coefficients, not obstacles.
All higher actual wall coefficients remain present. Primes mean d/ds.
Put delta=b+f and v=(f-b)/2. For a smooth function u at a selected curve
point s0, ord_0(u) is its least nonzero Taylor order there, or infinity
when its entire Taylor jet is zero. The latter is called flatness.
Use t=s-s0 as signed arclength near s0.

Here are all geometric quantities needed for the residue conclusion.
Set K=x^2+y^2, V0=k^2+K/4 and

    xi1=x'-tau y, xi2=y'+tau x,
    eta1=xi1'-tau xi2, eta2=xi2'+tau xi1,
    S=x xi2+y xi1, E0=x xi1-y xi2, T2=x eta2+y eta1.

Where tau is nonzero define

    ell0=-tau'/(2tau),
    Vstar=V0-tau^2-tau''/(2tau)+3(tau')^2/(4tau^2),
    Jop z=z''-2(tau'/tau)z'
             +[K-9tau^2-2tau''/tau+3(tau'/tau)^2]z,
    Gminus=xy(ell0'+ell0^2-tau^2)+S ell0+tau E0
             +Kxy/4+T2/4+5xi1 xi2/12,
    R=(v/2-ae)Vstar+[-a Jop x+e Jop y]/8
        +3tau(ay'+ex')/4-tau'(ay+ex)/8+Gminus/4,
    B=2(ag+ec)+(-2ae+3v)(a^2+e^2)-delta(a^2-e^2)/2
        +tau(aa'-ee')-ae tau^2-a'e'-tau(a'y+e'x)
        -3delta(ay+ex)-delta(x^2-y^2)-tau^2xy/2
        +(delta^2/tau^2)[-2ae-ax+ey+v+xy/2]
        +(delta/tau)[-2(ae)'-a'x+e'y+v']+v tau^2.

If t^q H extends smoothly through zero for some positive integer q,
define the real smooth Laurent residue

    Res_0 H=(t^q H)^(q-1)(0)/(q-1)!.

It is independent of increasing q; no complex analytic extension is
involved.

**Candidate theorem.** Suppose F_1=F_2 on the entire sphere.

1. At any point with tau(s0)=0 of finite order h>=1, one necessarily has

       ord_0(delta)=h-1.

   Write tau=t^h b0(t), delta=t^(h-1)d0(t), with smooth nonvanishing
   b0,d0 at zero. Then lambda=-2d0(0)/b0(0)>0 is rational. Write
   lambda=P/Q in lowest terms, with P,Q positive coprime integers.
   Necessarily Q is odd and P has the same parity as h.

   Every nonzero real projection of the original common field has a
   finite least transverse degree n as a germ along gamma at s0; n is
   even, n>=2, and

       Q divides n+1,
       alpha_n=[P(n+1)/Q-h]/2 is a nonnegative integer.

   In particular these are statements about the section germ; its value
   at s0 is allowed to vanish. Put

       mu=delta/tau+lambda/(2t), M(t)=integral_0^t mu(u)du.

   The removable quotient mu is smooth, and the leading amplitude is
   a nonzero real multiple of the two-sided smooth generator

       h_n(t)=t^alpha_n |b0(t)|^(-1/2)exp(-(n+1)M(t)).

   Each admissible homogeneous kernel has real dimension one. The
   actual two-dimensional real space span_R{Re U_1,Im U_1} yields TWO
   DISTINCT such n after real constant elimination.

2. If tau is flat at s0, then delta must be flat there as well. This
   asserts no further obstruction when both jets are flat, whether
   tau has an isolated flat zero, accumulating zeros, or a zero arc.

3. At a finite-order zero as in part1, suppose the additional geometric
   condition Q=1 holds. Thus P is a positive integer of the same parity
   as h. Set

       w(t)=t^(-P)exp(2M(t)),
       J_h=Res_0 [(w/tau)(d_1-d_2+B)],
       R_h=Res_0 [(w/tau)R].

   Both residues are defined with the common admissible pole bound
   q=P+h+2. Every actual origin n in part1 obeys the FULL first-successor
   necessary compatibility

       J_h+2R_h/[(n+1)(n+3)]=0.

   Consequently J_h=R_h=0. A nonzero pair (J_h,R_h) therefore excludes
   equality of the complete far fields of the stated original pair.

   The successor assertion retains the entire smooth raw forcing and
   its unknown amplitude z at transverse degree n+2, with operator

       T_(n+2)z=tau z'+[tau'/2+(n+3)delta]z.

   For h>1, existence of a smooth z ALSO requires that the complete raw
   right side be divisible by t^(h-1). Equivalently the divided source
   has no excess negative powers before the possible residue. No
   sufficiency of residue vanishing alone is asserted. Every smooth
   homogeneous freedom and all higher sections remain part of the
   actual tower.

For h=1, part1 specializes to the already accepted odd/odd simple-zero
arithmetic, and part3 applies to positive odd P. The proof explicitly
identifies the weight with the earlier simple-zero normalization up to
a nonzero constant. For h>1 the all-tower argument, exact order condition,
and necessary residue exclusion remove the simple-zero hypothesis.

There is no restriction on twist elsewhere on the curve. No claim is
made that an arbitrary original pair has the stated exposed orthogonal
curve, Q=1, or a nonzero residue pair. Other reduced denominators, the
simultaneously zero residues, and simultaneously flat tau/delta are not
excluded by part3. General N/X/CB/SC uniqueness remains open.
Every expansion is a finite one-sided jet in the actual own fluids; no
analytic wall, convergent tower, equality in hidden fluid, physical
source prescription, or Helmholtz extension into material is assumed.

## proof
# Complete proof candidate for finite-order twist zeros

Stage11 author stage11b, round02; PHAROS; AUTHOR_UNVERIFIED.
This is one whole candidate. Its only accepted mathematical inputs are
e134fee5ad2d6fa8, 2c98210dc59fde04, and the finite algebra of
5c672a0e2a039ba2 at the precisely explained scope below.
The earlier B01 and main advice are source drafts, not predecessors.
The delayed Q=3 work is separate and is not used here.

All geometric symbols are defined in STATEMENT.md. Temporary symbols
below are local to their displayed equations. In Sections3--5, the letter
M means the integer n+1; the primitive M(t) is used only from Section7.
The tube gauge h=1-rho in Sections2--6 is distinct from the integer
vanishing order h of tau in Sections6--10.

## 1. Actual jet entrance and a least section germ

Assume equality of the complete complex far fields. Facts
e134fee5ad2d6fa8 and 2c98210dc59fde04(4) identify U_1 and U_2 on E.
At every exposed transverse point the two fluid defining functions
and a curve coordinate form a smooth chart with a connected positive
quadrant. Exposure makes this quadrant meet E, so it lies in E.
Equality of all interior derivatives and their continuous own-fluid
limits gives a common full one-sided jet on the curve. Both original
wall traces may be substituted into it. A smooth extension can name
coefficients of this jet, but is not asserted to satisfy any PDE in
material. No bounded common-fluid component is used.

Let V=span_R{Re U_1,Im U_1}. A nontrivial real combination is a nonzero
constant multiple of Im(exp(-i theta)U_1). On the ray R d its incident
part is a sine of nonzero amplitude and the scattered part is O(R^-1).
The combination is therefore not the zero field. Thus dim_R V=2.
Fact 2c98210dc59fde04(1) states that every nonzero element of V has a
nonzero finite full boundary derivative at each original wall point.

For v0 in V, let W_r be the degree-r normal Taylor section of the real
gauged field defined in Section2. If every coefficient of every W_r
were flat in s at s0, every mixed tangential/normal derivative would
vanish there. The coordinate diffeomorphism and the nonzero smooth
gauge unit would make the whole boundary jet of v0 zero, contradicting
that fact. Consequently, for nonzero v0 some section has a nonzero
germ at s0. Let n be the least degree with a nonzero germ. Finitely
many lower section germs are zero, so on one sufficiently small arc
I about s0 all sections below n vanish identically. The section W_n
need not have a nonzero value at s0.

The lowest PDE is Delta_perp W_n=0, and its two tangent-wall values
are zero. Write C_r=Re(X+iY)^r and H_r=Im(X+iY)^r, with C_0=1,H_0=0.
For r>=1 these span the real degree-r harmonic polynomials; the
degree-zero case is the constants. The first ray eliminates C_n,
and the second eliminates H_n unless n is even. Constants and linear
polynomials cannot survive both rays. Thus n>=2 is even and
W_n=A(s)H_n, where A is a nonzero smooth germ.

In the predecessor e134fee5ad2d6fa8 the normal coordinates are u=Y,v=X,
its twist is tau_old=-tau, and its cubic derivatives are beta_1=6b,
beta_2=-6f. For sigma=(-1)^(n/2), Im(u+iv)^n=-sigma H_n.
Its undivided equation, or Section3 below, therefore gives

    T_n A=tau A'+[tau'/2+(n+1)delta]A=0.              (1.1)

Only this undivided identity is used before the zero geometry has been
analyzed. In particular nonflatness of A is not assumed. Section6 uses
the ENTIRE tower to rule out irregular cases in which individual
homogeneous amplitudes could indeed be flat.

## 2. Exact gauged tube operator

Put rho=xX+yY, h=1-rho, r2=X^2+Y^2,
Jrot=-Y partial_X+X partial_Y, D=partial_s-tau Jrot, and
beta=D rho=xi1 X+xi2 Y, so D beta=eta1 X+eta2 Y.
In a sufficiently small tube h>0. The metric is

    h^2 ds^2+(dX-tau Y ds)^2+(dY+tau X ds)^2,

with volume density h. Inverse-metric substitution gives

    Delta=Delta_perp-h^-1(x partial_X+y partial_Y)
                       +h^-2 D^2+h^-3 beta D.

For the actual jet set W=h^(1/2)v0. Differentiating the real smooth unit
and using D h=-beta yields the exact conjugated equation

    [Delta_perp+D(h^-2 D)+k^2+K/(4h^2)
             +(D beta)/(2h^3)+5beta^2/(4h^4)]W=0.       (2.1)

For example D(h^-1/2)=beta h^-3/2/2 and
D^2(h^-1/2)=(D beta)h^-3/2/2+3beta^2 h^-5/2/4. The transverse
first-order terms cancel, leaving K/(4h^2), and the longitudinal
first-order terms sum to 2beta h^-3 D. These give every term of (2.1).
The terms of relative normal degree 0,1,2 outside Delta_perp are

    L0=D^2+V0,
    L1=2rho D^2+2beta D+K rho/2+(D beta)/2,
    L2=3rho^2 D^2+6rho beta D+3K rho^2/4
                                  +3rho(D beta)/2+5beta^2/4.          (2.2)

All products act on everything to the right. Higher operator degrees
cannot reach normal degree n+2 from a field starting at n. Thus the
complete rows needed are

    W_n=A H_n,
    Delta_perp W_(n+1)=0,
    Delta_perp W_(n+2)=-L0 W_n,
    Delta_perp W_(n+3)=-L0 W_(n+1)-L1 W_n,
    Delta_perp W_(n+4)=-L0 W_(n+2)-L1 W_(n+1)-L2 W_n.    (2.3)

The factor h^(1/2) preserves both zero wall substitutions and the first
nonzero degree. No division by tau or A has occurred in this section.

Write v1=(1,0),v2=(0,1),w1=(0,1),w2=(-1,0). For all integers j>=0,
H_j=Im(X+iY)^j,C_j=Re(X+iY)^j, with H_0=0,C_0=1. The polynomial
identities used are Jrot H_j=j C_j, Jrot C_j=-j H_j, and

    Delta_perp(r2^q H_j)=4q(j+q)r2^(q-1)H_j,
    Delta_perp(r2^q C_j)=4q(j+q)r2^(q-1)C_j.             (2.4)

The q=0 right sides are zero. These are differentiation identities,
also at j=0.

## 3. All lower sections without division by the leading amplitude

Set M=n+1, N=(n+1)(n+3), sigma=(-1)^(n/2), and define smooth functions

    FH=A''-n^2 tau^2 A,
    FC=-n(2tau A'+tau' A),
    P=-[A''+(V0-n^2 tau^2)A]/(4M),
    Q=n(2tau A'+tau' A)/(4M),
    Bn=n[v+M ae]A.                                    (3.1)

The degree n+1 wall values determine the entire odd harmonic section:

    W_(n+1)=-n A[a C_(n+1)+e H_(n+1)].                (3.2)

Equation (2.4) and the two degree n+2 wall values then give

    W_(n+2)^0=r2(P H_n+Q C_n)+Bn C_(n+2),
    W_(n+2)=W_(n+2)^0+z(s)H_(n+2).                    (3.3)

Indeed the required two ray values are
A[-nb+nM ae] and sigma A[-nf-nM ae], whereas (3.3) gives Q+Bn
and sigma(Q-Bn). Their sum requires Q=-n delta A/2, which is exactly
(1.1); their difference gives Bn. The unknown z is retained as a
smooth function. No A^-1 or tau^-1 appears in (3.1)--(3.3).

For the degree n+3 particular column define

    Da=(Aa)'-M tau A e,    De=(Ae)'+M tau A a,
    Ua=(Aa)''-M^2 tau^2 Aa-M[2tau(Ae)'+tau' A e],
    Ue=(Ae)''-M^2 tau^2 Ae+M[2tau(Aa)'+tau' A a].       (3.4)

The complete source -L0 W_(n+1)-L1 W_n has the following four angular
coefficients, with radial powers restoring homogeneity as in (3.6):

    SplusC=n(Ua+V0 Aa)+y FH-x FC+xi2 A'+n tau xi1 A
                                           +(K y+eta2)A/4,
    SplusH=n(Ue+V0 Ae)-x FH-y FC-xi1 A'+n tau xi2 A
                                           -(K x+eta1)A/4,
    SminusC=-y FH-x FC-xi2 A'+n tau xi1 A-(K y+eta2)A/4,
    SminusH=-x FH+y FC-xi1 A'-n tau xi2 A-(K x+eta1)A/4.  (3.5)

The plus frequencies are n+1 and the minus frequencies are n-1.
For instance XH_n=(H_(n+1)+r2 H_(n-1))/2 and
YH_n=(r2 C_(n-1)-C_(n+1))/2; substituting these and the corresponding
C_n identities in (2.2) gives (3.5), including V0 a and V0 e.
A particular polynomial is

    P3=r2[SplusC C_(n+1)+SplusH H_(n+1)]/[4(n+2)]
         +r2^2[SminusC C_(n-1)+SminusH H_(n-1)]/[8M].   (3.6)

Set Ac=(n^2+3n-1)/3 and

    T1=n[(-c+M e b-Ac a^3)A-a P],
    T2w=n[(-g-M a f-Ac e^3)A-e P].                    (3.7)

These are the required ray values for the z=0 column, divided by
1 and sigma respectively. On wall1 the lower shifts are
nA c-n(n-1)(n-2)A a^3/6, -nM A e b+n^2 M A a^3/2, and n a P.
Their negative sum is T1. On wall2, after division by sigma, the
three shifts are nA g-n(n-1)(n-2)A e^3/6,
nM A a f+n^2 M A e^3/2, and n e P. They give T2w.
The entire z=0 odd column is consequently

    W_(n+3)^0=P3+[T1-P3(v1)]C_(n+3)
                          +[P3(v2)/sigma-T2w]H_(n+3). (3.8)

Define the two normal derivatives of this column by

    Z1=SplusH/2-SminusH/(2M)-(n+3)T2w,
    Z2=(n+3)T1-SplusC/2-SminusC/(2M).                  (3.9)

They equal partial_(w1)W_(n+3)^0(v1) and
partial_(w2)W_(n+3)^0(v2)/sigma. Differentiation of (3.6)--(3.8)
gives these factors: the plus radial/harmonic pair contributes a
factor 2(n+2), the minus pair a factor 4, and the sine ray signs are
sigma,-sigma,-sigma for n+1,n-1,n+3. Thus no endpoint term is omitted.

## 4. The complete smooth raw load and every resonant freedom

The degree n+4 lower wall difference, wall1 minus sigma wall2, is

    Sigma=n(d_1-d_2)A
       +n(n^2+5n-2)(a^2b-e^2f)A/2-nM(ec+ag)A
       +n^2 M(n-1)ae(a^2+e^2)A/6+nP(b-f)
       -M[(n-2)Q(a^2-e^2)+(n+2)Bn(a^2+e^2)]/2
       +aZ1-eZ2.                                    (4.1)

Here is an explicit accounting by lower section:

| Section | Contribution to the wall difference |
| --- | --- |
| W_n | n(d_1-d_2)A-n(n-1)(n-2)(a^2b-e^2f)A/2 |
| W_(n+1) | -nM(ec+ag)A+n^2M(a^2b-e^2f)A+n^2M(n-1)ae(a^2+e^2)A/6 |
| W_(n+2)^0 | nP(b-f)-M[(n-2)Q(a^2-e^2)+(n+2)Bn(a^2+e^2)]/2 |
| W_(n+3)^0 | aZ1-eZ2 |

Put r=n+4 and let P_r Q0 be integral_0^(pi/2) sin(r theta)
Q0(s,cos theta,sin theta) dtheta. Define

    VB=Bn''+[V0-(n+2)^2 tau^2]Bn,
    Zop=xUa-yUe+xi1 Da-xi2 De
                           +[(Kx+eta1)a-(Ky+eta2)e]A/4,
    G=xy FH+S A'+(2n+3)tau E0 A+Kxy A/4+T2 A/4
          +5xi1 xi2 A/12
          +(2n+3)(2tau A'+tau' A)(x^2-y^2)/2.          (4.2)

The complete source projection is

    P_r[-L0 W_(n+2)^0-L1 W_(n+1)-L2 W_n]
       =-r VB/[2(n+3)]+nr Zop/[2(n+3)]+nr G/(2N).      (4.3)

For an explicit check of (4.3), projections of H_n,H_(n+2),H_(n-2),
C_n vanish, and those of C_(n+2),C_(n-2) are r/[2(n+3)],r/[6M].
When n=2, H_0=0 and the C_0 projection is 1/3. The needed product
projections are

| Polynomial on the unit circle | P_r value |
| --- | --- |
| rho C_(n+1), rho H_(n+1) | xr/[4(n+3)], -yr/[4(n+3)] |
| beta C_(n+1), beta H_(n+1) | xi1 r/[4(n+3)], -xi2 r/[4(n+3)] |
| (D beta) C_(n+1), (D beta) H_(n+1) | eta1 r/[4(n+3)], -eta2 r/[4(n+3)] |
| rho^2 H_n | -nr xy/(6N) |
| rho^2 C_n | r(2n+3)(x^2-y^2)/(12N) |
| rho beta H_n | -nr S/(12N) |
| rho beta C_n | r(2n+3)E0/(12N) |
| rho(D beta)H_n | -nr T2/(12N) |
| beta^2 H_n | -nr xi1 xi2/(6N) |

These follow by expanding products into sines and cosines and integrating.
For example rho^2=K/2+(x^2-y^2)cos(2theta)/2+xy sin(2theta),
which gives the two rho^2 rows from the listed cosine projections.
Bilinear polarization gives the mixed rows. This accounts for each term
of L1 and L2. The radial P,Q terms under L0 retain angular frequency n
and have zero projection, including all their s derivatives.

For every homogeneous polynomial Q0 of degree r, integration by parts
in theta gives

    P_r Delta_perp Q0=r[Q0(v1)-sigma Q0(v2)].           (4.4)

The desired ray values are minus the two lower wall shifts. Accordingly
define the complete raw residual by

    Rraw_n[A]=r[ Sigma-VB/(2(n+3))+nZop/(2(n+3))+nG/(2N)].             (4.5)

This is a smooth linear differential expression in A of order at most
two. Formulas (3.1)--(4.5) divide only by nonzero integers, never by A
or tau. In particular they define the actual forcing at s0.

The full degree n+3 response to the retained zH_(n+2) is

    -(n+2)z[a C_(n+3)+e H_(n+3)].                    (4.6)

It is harmonic and supplies both necessary quadratic-wall shifts. Write
K_j=j(j+2)/(j+1). Its contribution together with zH_j, j=n+2, to the
raw degree j+2 compatibility is exactly K_j T_j z. Indeed the C_j
coefficient of -L0(zH_j) is j(2tau z'+tau'z), whose angular projection
multiplies it by (j+2)/(2(j+1)); the two complete wall shifts add
j(j+2)delta z, with the quadratic-wall products cancelling. Thus

    K_(n+2) T_(n+2) z = -Rraw_n[A].                  (4.7)

This is the first complete forced row, including every source and wall
term. A new free function multiplying H_(n+4) also remains at degree
n+4 after (4.7) is satisfied; it has zero transverse Laplacian and both
ray values zero, so does not enter this row. The smooth unknown z was
never set to zero in the actual state. Taking z=0 in the named particular
column (3.3),(3.8) is only a coordinate choice restored by (4.6)--(4.7).

## 5. Pointwise rational reduction on a punctured arc

Here divisions are made **only where tau and A are nonzero**. Section 7
proves nonvanishing there. Set ell=A'/A, u=delta/tau, ell0=-tau'/(2tau).
By (1.1), ell=ell0-Mu. Define

    Lcal=delta(a^2-e^2)+tau(aa'-ee'),
    Vaux=(ae)'/tau+(a'x-e'y)/(2tau)+(b'-f')/(4tau)
        +(delta/tau^2)[2ae+ax-ey+(b-f)/2-xy/2]
        +3(ay+ex)/2+(x^2-y^2)/2,
    Sder=tau Vaux'+2delta Vaux.                       (5.1)

Using the B,R defined in the statement, the full rational identity is

    F_n:=Rraw_n[A]/[n(n+4)A]
       =(d_1-d_2)+n Lcal+B+R/(n+1)+(Sder-R)/(n+3).    (5.2)

This is a pointwise identity, before any integral or residue. To make
its algebra auditable, divide the smooth expressions (3.1)--(4.2) by A
and replace derivatives using

    (Az)'/A=z'+ell z,
    (Az)''/A=z''+2ell z'+(ell'+ell^2)z,
    ell'+ell^2=ell0'+ell0^2-M(u'+2ell0 u)+M^2 u^2,
    2tau ell+tau'=-2M delta,
    ell0'=-tau''/(2tau)+(tau')^2/(2tau^2),
    u'=delta'/tau-delta tau'/tau^2.                   (5.3)

Substitution in (4.5) gives the following full coefficient identity:

| Power of n in N[F_n-(d_1-d_2)] | Coefficient |
| --- | --- |
| 3 | Lcal |
| 2 | 4Lcal+B |
| 1 | 3Lcal+4B+Sder |
| 0 | 3B+2R+Sder |
| greater than 3 | 0 |

In performing this collection the apparent factor 1/n cancels because
Bn=n[v+M ae]A. Details separating all derivative terms are as follows.
The second-derivative part of Sder is

    (ae)''-(tau'/tau)(ae)'
      +(a''x+a'x'-e''y-e'y')/2
      -(tau'/tau)(a'x-e'y)/2
      +(b''-f'')/4-(tau'/tau)(b'-f')/4.

Its delta terms are tau times the derivative of
(delta/tau^2)[2ae+ax-ey+(b-f)/2-xy/2], plus 2delta times the first
four summands of Vaux. Its remaining terms are
3tau(ay+ex)'/2+3delta(ay+ex)+tau(xx'-yy')+delta(x^2-y^2).
The coefficient of the pole at n=-1 is precisely R, using
ell0'+ell0^2=-tau''/(2tau)+3(tau')^2/(4tau^2); the coefficient at
n=-3 is Sder-R. After subtracting these two rational terms, the
remaining expression is nLcal+B. Its wall-fourth-jet and cubic-product
terms are 2(ag+ec) and (-2ae+3v)(a^2+e^2)-delta(a^2-e^2)/2.
The remaining derivative, frame, and u terms are respectively

    tau(aa'-ee')-a'e'-tau(a'y+e'x),
    -ae tau^2-3delta(ay+ex)-delta(x^2-y^2)-tau^2xy/2+v tau^2,
    u^2[-2ae-ax+ey+v+xy/2]+u[-2(ae)'-a'x+e'y+v'].

These enumerate every term of B. Multiplication by
N=n^2+4n+3 gives the printed coefficient table and proves (5.2).
The k^2 part supplies a separate check: the two contributing normalized
terms are k^2[(n-1)ae+v]/[2(n+1)] and
-k^2[v+(n+1)ae]/[2(n+3)], whose sum is k^2(v-2ae)/N,
exactly the k^2 part of 2R/N. No division by n-2 occurs, so n=2 is
included, with the C_0 term already accounted for in (4.3).

This reconstructs the pointwise algebra in accepted
`5c672a0e2a039ba2` from the displayed finite rows. Its global theorem,
its periodic weights, and its assumption tau!=0 on a whole loop have
not been extended by assertion to the present zero.

## 6. The entire tower and the flatness induction

This section treats all normal degrees, not a truncation at the first
row. Let Q_a be the normal-degree-a term of the exact operator (2.1)
outside Delta_perp, for every a>=0. Thus Q_0=L0,Q_1=L1,Q_2=L2.
Each Q_a is a finite smooth differential operator in s preserving
normal degree apart from its indicated increase a. The row for a
homogeneous section of degree r is

    Delta_perp W_r=-sum_(a=0)^(r-2) Q_a W_(r-2-a).    (6.1)

For r<2 the sum is empty. All derivatives in this row are of finite
order and all coefficients are smooth even when tau=0.

For clarity, choose a fixed polynomial right inverse of Delta_perp.
If F is homogeneous of degree r-2, let I_X mean integration in X with
zero constant term. Then

    P_r F=sum_(q>=0) (-1)^q I_X^(2q+2) partial_Y^(2q)F              (6.2)

is finite, homogeneous of degree r, and Delta_perp P_r F=F.
Indeed the X second derivatives give the sum with I_X^(2q), and
the Y second derivatives give the negative of its terms q>=1.
Only its q=0 term F remains. In particular the inverse acts by a
fixed finite linear map on polynomial coefficients and preserves
flatness of those coefficient functions at s0.

The lower wall shift at degree r is a finite polynomial expression
in lower section coefficients and actual wall Taylor coefficients.
It also preserves flatness of the lower sections. The harmonic
kernel of (6.1) is span{C_r,H_r}. When r is odd, the ray values of
these two harmonics are independent, so the two wall values uniquely
fix both coefficients. When r is positive even, the first wall fixes
the C_r coefficient and leaves a free real smooth coefficient z_r
multiplying H_r; the second wall gives a compatibility of lower
sections. We use this as a decomposition of an ACTUAL tower, so its
already occurring compatibilities are satisfied, not silently assumed
solvable for arbitrary lower data.

More precisely, for each positive even j, W_j has a particular part
determined by W_0,...,W_(j-1), plus z_j H_j. Its next odd section is
a lower-state part plus

    -j z_j[a C_(j+1)+e H_(j+1)].                     (6.3)

The reason is that (6.1) for W_(j+1) involves only sections through
j-1, so a change z_j H_j has a harmonic odd response; its two quadratic
wall shifts give exactly (6.3). Its contribution to the degree j+2
compatibility is

    K_j T_j z_j,   K_j=j(j+2)/(j+1).                 (6.4)

To verify the coefficient for arbitrary j, project against H_(j+2).
The C_j source coefficient of -L0(z_j H_j) is
j(2tau z_j'+tau' z_j), and its projection is multiplied by
(j+2)/(2(j+1)). The cubic wall shifts and (6.3) contribute
j(j+2)delta z_j, while the two quadratic-wall products cancel.
The sum is precisely (6.4). This is the calculation behind (4.6)--(4.7)
with arbitrary j, and entails no division by tau. Hence the actual row
has the triangular form

    K_j T_j z_j+F_j(W_0,...,W_(j-1))=0.              (6.5)

Here F_j is the complete linear lower-state load, obtained by (6.1),
(6.2), both wall substitutions, and the displayed angular projection.
It is a finite combination of derivatives of the lower coefficients
with smooth geometric multipliers. Therefore if all lower coefficients
are flat at s0, so is F_j. No source term has been dropped.

The initial sections W_0,W_1 are zero on the curve arc: both tangent-wall
values kill the degree-zero and degree-one harmonic polynomials.
Suppose now tau has finite order h>=1 and delta has finite order
l<h-1. For a smooth z with least nonzero Taylor coefficient z_m at
degree m, write tau=t^h b0 and delta=t^l d_l, with b0(0)d_l(0)!=0.
The product (j+1)delta z has first nonzero Taylor coefficient
(j+1)d_l(0)z_m at degree l+m. The other terms tau z' and tau'z/2
have Taylor order at least h+m-1, strictly larger; for m=0 the
derivative term has at least this order as well. Thus T_j z cannot
be flat. Equivalently,

    T_j z flat implies z flat                       (6.6)

in this case. If tau is flat and delta has finite order, both terms
containing tau have zero Taylor series and multiplication by delta
is injective on nonzero formal Taylor series. Equation (6.6) remains
valid. This reasoning concerns Taylor series of smooth functions
only; it does not assume their convergence.

Apply (6.5) at j=2. The lower load is flat, so z_2 is flat by (6.6).
Its particular part and the following odd section are flat by their
explicit finite constructions. Repeating for j=4,6,... shows that
EVERY coefficient of EVERY W_r is flat at s0. Consequently the full
boundary jet of v0 is zero, contradicting the accepted finite-order
statement in Section1. This works for any nonzero v0 in V.

We have proved the necessary inequality ord_0(delta)>=h-1 whenever
ord_0(tau)=h is finite, and proved that delta is flat whenever tau
is flat. In the latter case the proof stops: if both are flat,
(6.6) is unavailable and (6.5) by itself supplies no flatness
propagation or pair exclusion.

## 7. Legitimate reduction, exact order, and indicial arithmetic

At a finite zero write tau=t^h b0, with b0 smooth and nonzero after
shrinking I. The conclusion of Section6 and smooth Taylor division
give delta=t^(h-1)d0 with d0 smooth, possibly zero at zero for now.
Equation (1.1) factors as t^(h-1) times

    t b0 A'+[h b0/2+t b0'/2+(n+1)d0]A=0.            (7.1)

All coefficients in (7.1) are smooth. The equation holds for t!=0
by division and at t=0 by continuity. Conversely it implies (1.1)
by multiplication. There is no independent point-supported smooth
solution lost by this reduction.

Put c=d0(0)/b0(0) and

    alpha_n=-h/2-(n+1)c,
    mu(t)=(d0(t)/b0(t)-c)/t,
    M(t)=integral_0^t mu(u)du.                       (7.2)

The numerator of mu is smooth and vanishes at zero, so mu is smooth.
Off zero, (7.1) is

    A'/A=alpha_n/t-b0'/(2b0)-(n+1)mu                (7.3)

whenever A is nonzero. Its full homogeneous solution on each
punctured half is a real constant times

    |t|^alpha_n |b0(t)|^(-1/2)exp(-(n+1)M(t)).       (7.4)

This expression solves the linear equation, and scalar regular ODE
uniqueness on each half shows it describes ALL solutions there,
including the zero solution. Since A is a nonzero germ, at least
one side constant is nonzero.

If alpha_n<0, a nonzero side solution is unbounded. If alpha_n>=0
is not an integer, differentiating the power through order
floor(alpha_n)+1 leaves a nonzero power of negative exponent;
the smooth unit cannot cancel its first singular derivative.
It therefore fails to be smooth. Thus a nonzero smooth germ requires
alpha_n to be a nonnegative integer. Its alpha_n-th derivative
at zero matches the two side constants with the sign of t^alpha_n.
A zero constant on one side forces the other to be zero.
Consequently the full smooth homogeneous kernel is one-dimensional:

    A=c_n h_n, h_n=t^alpha_n |b0|^(-1/2)e^(-(n+1)M),               (7.5)

with a single real constant c_n. A nonzero solution has precisely
finite order alpha_n and is nonzero on BOTH punctured halves.
This pays for every division by A in Section5.

If d0(0)=0, alpha_n=-h/2<0. Since a least nonzero section germ exists,
this is impossible. Thus ord_0(delta)=h-1 exactly. Moreover (7.2)
and alpha_n>=0 imply

    lambda=-2d0(0)/b0(0)=(2alpha_n+h)/(n+1)>0.       (7.6)

Reduce this rational number to P/Q. The denominator n+1 is odd,
so Q is odd. Cancellation is by an odd divisor and hence preserves
the parity of the numerator; P has the parity of h. Coprimality
gives Q|(n+1). Conversely, for any even n>=2 with Q|(n+1),
P congruent h modulo2, and P(n+1)/Q>=h, formula (7.5) is a
smooth nonzero homogeneous germ. This is a scalar converse only,
not realization of a physical field or complete tower.

In this notation (7.2) is precisely mu=delta/tau+lambda/(2t).
A local origin is defined by a nonzero section GERM. The proof did
not require A(s0)!=0 and in particular includes alpha_n=0 and
every positive alpha_n. It also does not say that the set of
admissible n is finite: after one admissible n, every n+2Q r,
r a nonnegative integer, is admissible with exponent alpha_n+Pr.

## 8. Full first successor, excess powers, and the necessary residue

Assume Q=1, write its numerator as P, and retain an actual origin n.
Then P>0, P congruent h modulo2, alpha_n>=0, and
alpha_(n+2)=alpha_n+P is also a nonnegative integer. Define w as in
the statement. From (7.5),

    h_n/h_(n+2)=t^(-P)e^(2M)=w,
    w'=2delta w/tau.                                (8.1)

The factor |b0|^(-1/2) in BOTH generators is essential; it cancels
in their ratio but not in either homogeneous equation. All powers
of t here are INTEGER powers, so these are identities on both
sides of zero with one common smooth unit.

Let A=c_n h_n, c_n!=0. Sections3--4 give the complete smooth raw
forcing, with every lower wall, frame, k^2 and odd-response term:

    T_(n+2)z=f_raw,
    f_raw=-Rraw_n[A]/K_(n+2).                        (8.2)

Here z is the actual coefficient of H_(n+2) after the printed
particular choice; it is a smooth real function on I. It was
never set to zero in the actual tower. Section5 and (8.1) imply,
on the two punctured halves,

    (z/h_(n+2))'
       =-c_n*n(n+3)/(n+2)*(w/tau)F_n.               (8.3)

Necessity of a residue condition follows directly from actual
smoothness: with beta=alpha_(n+2),
z/h_(n+2)=t^(-beta) times a smooth function. The derivative of a
finite Laurent-smooth function has zero t^(-1) coefficient. This
does not require any sufficiency theorem for (8.2).

For h>1 there are further, logically separate necessary conditions.
Its undivided left side is t^(h-1) times a smooth function. Thus

    f_raw^(r)(0)=0, 0<=r<h-1.                       (8.4)

Equivalently, write h_(n+2)=t^beta g, where g=|b0|^(-1/2)e^(-(n+3)M)
is a smooth nonzero unit. The function
f_raw/(tau h_(n+2))=t^(-h-beta) f_raw/(b0 g)
cannot have powers t^(-h-beta),...,t^(-beta-2), since the derivative
of t^(-beta) times a smooth function has lowest possible power
t^(-beta-1). Vanishing of these h-1 excess coefficients is
equivalent to (8.4). Even after (8.4), the coefficient at t^-1
must vanish. These are retained conditions on the COMPLETE f_raw.
We neither replace (8.4) by the residue nor claim residue sufficiency.

For the finite geometric evaluation, tau'/tau has pole order at
most1, tau''/tau at most2, and delta/tau has pole order1.
Inspection of the full B,R in the statement gives poles of order
at most2. Hence (w/tau)(d_1-d_2+B) and (w/tau)R have poles at most

    P+h+2.                                         (8.5)

The auxiliary Vaux of (5.1) has pole at most h+1, since its
delta/tau^2 term has that order; w Vaux remains Laurent-smooth
of finite integer pole order. This explicitly treats the
higher-order zero rather than using the simple-zero pole count.

If H=t^-q a with a smooth, finite Taylor expansion of a determines
all negative Laurent coefficients. Increasing q leaves the same
coefficients. Differentiation gives no t^-1 term: an integer power
t^r differentiates to r t^(r-1), whose possible r=0 contribution
is zero. The smooth remainder has no negative powers. Thus every
derivative of a finite Laurent-smooth function has zero residue
in the real definition of the statement.

Now use the COMPLETE pointwise identity (5.2). Equations(5.1),(8.1)
give exact derivative identities

    (w/tau)Lcal=[w(a^2-e^2)/2]',
    (w/tau)Sder=(w Vaux)'.                           (8.6)

They are valid on both punctured halves; both primitives have
finite integer Laurent orders across zero. Their derivative
residues vanish, but their source contributions have not been
deleted from (8.2). Taking the residue in (5.2) gives

    Res_0[(w/tau)F_n]
       =J_h+[1/(n+1)-1/(n+3)]R_h
       =J_h+2R_h/[(n+1)(n+3)].                      (8.7)

The left side is zero by (8.3), and its prefactor there is nonzero.
This proves the full first-successor NECESSARY condition, including
n=2. No negative-frequency truncation or division by n-2 occurs
in Sections3--5; the C_0 projection was included in (4.3).

A legitimate smooth particular-coordinate change at degree n+2
adds chi H_(n+2), with its entire odd response (4.6). Its raw
load changes by K_(n+2)T_(n+2)chi. After the corresponding division
its change is (chi/h_(n+2))', of zero residue. The added raw source
is also divisible by t^(h-1). Thus both (8.4) and the residue
necessity are invariant under such a coordinate change. A smooth
homogeneous multiple of h_(n+2) remains available whenever a smooth
particular solution exists; subsequent rows may restrict it. The
still higher free H_(n+4) section never enters (8.2).

The fifth-wall contribution provides a concrete nonzero coefficient
in the test, without any physical deformation:

    Res_0[(w/tau)(d_1-d_2)]
       =[t^(P+h-1)] e^(2M)(d_1-d_2)/b0.

The coefficient multiplying (d_1-d_2)^(P+h-1)(0) is exactly
1/[b0(0)(P+h-1)!], which is nonzero. Neither R_h nor the other
terms of J_h involve this fifth-wall derivative. This is only an
identity in the stated actual geometric data, not a construction
of an equal-data pair or a claim that its values are generic.

## 9. Two actual origins, including at a multiple zero

Choose two independent v_1,v_2 in V. Each has a least nonzero
transverse section germ by Section1 and an admissible even origin
by Section7. If their origins differ, label them n<m. If both
start at n, their leading coefficients are c_1 h_n,c_2 h_n with
nonzero REAL constants, on a common small arc around s0.
The field v_2-(c_2/c_1)v_1 is nonzero by independence in the actual
own exterior. Its sections through n are identically zero on that
arc, while finite boundary order at s0 supplies a finite next
origin m>n. Its amplitude again belongs to span_R{h_m}.
This yields two distinct actual origins without assuming either
leading value is nonzero at the distinguished point.

If Q=1, applying (8.7) to both gives

    J_h+2R_h/[(n+1)(n+3)]=0,
    J_h+2R_h/[(m+1)(m+3)]=0.

The two positive denominators differ strictly for n<m. Subtraction
gives R_h=0, and either equation then gives J_h=0. Therefore a
nonzero residue pair excludes the original equal-far-field pair.

Both original sources remain present. On wall1 the first coefficients
are nA and mA_m; on wall2 they are -(-1)^(n/2)nA and
-(-1)^(m/2)mA_m. Real normalizations, actual unit normals, and the
smooth gauge act triangularly in normal order. In particular these
are the two original real phases, not independent prescribed
densities. The amplitudes may vanish at s0 but have finite
tangential orders there; the accepted full finite-jet injection
is exactly what is used.

## 10. Explicit simple-zero specialization and precise boundary of scope

When h=1, lambda=P/Q has positive odd coprime numerator and denominator.
This is the accepted simple-zero arithmetic in the present coordinates.
For Q=1, P is positive odd and

    alpha_n=[P(n+1)-1]/2,
    h_n=t^alpha_n |b0|^(-1/2)e^(-(n+1)M),
    w=t^-P e^(2M), pole bound P+3.

To compare with B01's normalization, put
mu_old=(delta+(P/2)tau')/tau and M_old=int_0^t mu_old.
Then

    mu_old=mu+(P/2)b0'/b0,
    M_old=M+(P/2)log(|b0(t)|/|b0(0)|),
    tau^-P e^(2M_old)=b0(0)^(-P) w.                 (10.1)

The factor is nonzero, including when b0 is negative. The two residue
pairs differ by precisely this common nonzero factor and therefore
give the same vanishing tests on both sides. The old leading generator
tau^alpha_n e^(-(n+1)M_old) is also a nonzero real constant multiple
of (7.5). Thus the claimed simple-zero inclusion is an actual
specialization, not a change in hypotheses.

For h=1, (8.4) is empty. For h>1 its h-1 conditions are not omitted.
No sufficiency of the residue alone is asserted in either the theorem
or its physical consumer. All results are local at the selected zero;
other parts of the closed curve can contain arbitrary zeros or zero
arcs. No periodic inverse from a nowhere-zero loop is carried through
this zero.

The full proved-on-paper chain is: original equal-data pair ->
actual exposed two-wall jets and two independent real phases ->
entire-tower restriction on orders and regular-singular generators ->
complete first-successor residue equations -> contradiction if
(J_h,R_h)!=(0,0). The first arrow not supplied toward a general-CB
proof is that an arbitrary surviving pair has an applicable selected
zero with Q=1 and a nonzero residue pair, or another condition that
excludes the remaining actual two-origin towers. In particular Q>1,
both residues zero, simultaneous flat tau/delta, nonorthogonal
intersections, and the general nested branch are not resolved.

## intuition
Use every even transport row to force the entire boundary jet flat when the twist/cubic orders mismatch, then classify the regular-singular germs. In the integer-gap case the complete first inhomogeneous source has two finite geometric residues; two independent original real phases force two distinct origins and hence both residues vanish. This is a scoped finite-order twist-zero theorem, not general CB uniqueness.
