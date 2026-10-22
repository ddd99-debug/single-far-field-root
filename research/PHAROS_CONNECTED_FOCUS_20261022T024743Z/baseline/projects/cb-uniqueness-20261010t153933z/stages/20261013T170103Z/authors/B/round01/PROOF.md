# Full proof candidate: local residue from the complete first forced row

Author stage11b; PHAROS; AUTHOR_UNVERIFIED; not submitted.
Every symbol for the geometric statement is defined in STATEMENT.md.
Additional temporary symbols are defined below before use. All expansions
are finite smooth Taylor expansions. Sections 1--8 prove the candidate
statement; Section 9 records the optional whole-loop matching extension.

## 1. Physical entrance, orientation, and finite local origins

Assume the two complete complex far fields agree. By accepted
`e134fee5ad2d6fa8` and `2c98210dc59fde04(4)`, the fields agree on E and
have the same full one-sided Cartesian jet on the exposed transverse
curve. In detail, the two fluid defining functions and a curve coordinate
give a connected local positive quadrant. Exposure makes that quadrant
meet E, so it is in E. Equality of all interior derivatives and their
continuous one-sided limits identifies the two jets. Both original zero
wall traces may therefore be substituted in this joint jet. A smooth
extension may name its coefficients, but no extended function is asserted
to solve a PDE in material. Hidden common-fluid components are unused.

Set V=span_R{Re U_1,Im U_1}. Every nonzero real combination is a nonzero
constant multiple of Im(exp(-i theta)U_1) for a real theta, and is nonzero:
on the ray R d the incident real sine is oscillatory with nonzero
amplitude, while the scattered contribution is O(R^-1). Thus dim_R V=2.
Fact `2c98210dc59fde04(1)` gives a nonzero finite boundary jet for every
nonzero element of V at every wall point.

Fix a small connected arc I about s0 with no other twist zero. For any
nonzero v0 in V, its normal homogeneous Taylor sections cannot all
vanish identically on I. Otherwise their tangential derivatives vanish,
making the full one-sided jet zero at a point of I, contrary to that fact.
There is a least transverse degree n on I. Its leading equation is the
two-dimensional harmonic equation and it vanishes on both tangent axes.
The homogeneous harmonic polynomials are real combinations of
C_n=Re(X+iY)^n and H_n=Im(X+iY)^n. The first axis kills C_n, the second
requires even n, and n=0,1 give zero. Therefore n>=2 is even and the
section is A(s)H_n, with A real smooth, not identically zero on I.

For clarity, the coordinate conversion to `e134fee5ad2d6fa8` is
u=Y,v=X, tau_old=-tau, beta_1=6b,beta_2=-6f. If sigma=(-1)^(n/2),
Im(u+iv)^n=-sigma H_n. Its un-divided transport consequently becomes

    T_n A := tau A'+[tau'/2+(n+1)delta]A=0.             (1.1)

This conversion uses only the predecessor's general un-divided equation,
not its nowhere-zero corollary. Sections 2--3 also derive (1.1) from the
two complete walls.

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

Here divisions are made **only where tau and A are nonzero**. Section 6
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

## 6. Simple-zero homogeneous and forced matching

Write t=s-s0 and tau=t b0(t), where b0 is smooth and nonzero on I.
For any even n, the coefficient equation (1.1) has the form

    A'=[alpha_n/t+c_n(t)]A,
    alpha_n=-1/2-(n+1)delta(s0)/tau'(s0),               (6.1)

where c_n is smooth. Subtract the residue from
-tau'/(2tau)-(n+1)delta/tau to see this: after multiplication by t
the numerator is smooth and vanishes at zero, so division by t is
removable. On each punctured half the solutions are
C_plus |t|^alpha_n exp(integral_0^t c_n) and
C_minus |t|^alpha_n exp(integral_0^t c_n).
For a nonzero one-sided solution to be smooth at zero, alpha_n must
be a nonnegative integer: negative powers diverge, and a noninteger
power has a divergent derivative after finitely many derivatives.
The alpha_n-th derivative forces C_minus=(-1)^alpha_n C_plus.
If one constant were zero, the same derivative forces the other zero.
Thus no nonzero solution is flat or supported on just one half, and
the real smooth kernel across the zero is one-dimensional.

Under the statement's ratio, alpha_n=[p_odd(n+1)-1]/2 is a positive
integer for every even n>=2. The quotient
mu=(delta+(p_odd/2)tau')/tau is smooth since its numerator vanishes
at zero and tau has a simple zero. Direct differentiation shows that

    h_n=tau^alpha_n exp(-(n+1)M), M'=mu,               (6.2)

solves (1.1) and has exactly that finite vanishing order. Every smooth
solution is a constant times h_n on the entire arc, by (6.1). In
particular a nonzero A is nonzero on both punctured halves, justifying
the divisions in Section 5. Also

    h_n/h_(n+2)=w0=tau^(-p_odd)exp(2M),
    w0'=2delta w0/tau.                               (6.3)

For completeness, if tau z'+[tau'/2+(j+1)delta]z=f0 is a smooth
inhomogeneous equation and its homogeneous exponent ell is a
nonnegative integer, take a smooth generator h_j=t^ell g0(t), with
g0 nonzero. Then on the punctured arc

    (z/h_j)'=f0/(tau h_j).                            (6.4)

The right side is t^(-ell-1) times a smooth function. Smooth solvability
is equivalent to vanishing of its real Laurent residue. Necessity
follows because z/h_j is t^-ell times a smooth function and the
derivative of such a function has zero t^-1 coefficient. To prove
sufficiency, Taylor expand the smooth numerator through degree ell.
Every monomial other than degree ell has an antiderivative which is
a power t^(r-ell)/(r-ell); after multiplication by h_j it is smooth.
The degree ell monomial is absent by the residue condition. The
remaining right side is smooth, hence has a smooth primitive, which
is also smooth after multiplication by h_j. An arbitrary constant
times h_j remains. This gives one smooth solution across both sides,
and the homogeneous classification shows there is just one global
constant on I, not independent constants on its halves.

## 7. The new finite local residues

Let A=c0 h_n, c0 real and nonzero. Equations (4.7), (5.2), and (6.3)
give the **full** local forced equation on the punctured arc:

    (z/h_(n+2))'
       =-c0*n(n+3)/(n+2) * (w0/tau)F_n.              (7.1)

The forcing before division is the smooth expression
-Rraw_n[A]/K_(n+2). Therefore the residue criterion in Section 6
applies; every original solution has a smooth z across the zero.

Each of B and R has a pole of order at most two at s0. The weight
w0/tau has pole order p_odd+1. Thus the residues Jloc and Rloc in
the statement use at most pole order p_odd+3 and finitely many
ordinary derivatives, uniformly in the unknown origin n. The real
residue definition is valid for all the functions below: if H=t^-q h
with h smooth, finite Taylor expansion gives its uniquely determined
negative powers. Replacing q by a larger integer leaves the t^-1
coefficient unchanged. Differentiating gives zero residue, since a
constant differentiates to zero and no other integer power can give
t^-1.

The two terms in (5.2) which might otherwise contaminate the residue
are complete derivatives, not discarded loads. Equations (5.1) and
(6.3) give exactly

    (w0/tau)Lcal=[w0(a^2-e^2)/2]',
    (w0/tau)Sder=(w0 Vaux)'.                          (7.2)

Both primitives are Laurent-smooth of finite pole order. Their residues
after differentiation are zero. Taking the residue in (5.2) therefore
gives

    Res_(s0)[(w0/tau)F_n]
       =Jloc+[1/(n+1)-1/(n+3)]Rloc
       =Jloc+2Rloc/[(n+1)(n+3)].                     (7.3)

The left side must vanish by (7.1) and smoothness of z. Its prefactor
-c0*n(n+3)/(n+2) is nonzero. This proves the claimed restriction for
every actual origin, including n=2. If it vanishes, Section 6 proves
local smooth solvability of this row, with its full free homogeneous
constant; this is not a sufficiency assertion for any higher jet or
physical field. In small n cases some apparent highest poles cancel,
because Rraw_n[A] is smooth; the stated pole bound is only an upper
bound and no nonexistent term is used.

A different smooth particular section at degree n+2 differs by
chi(s)H_(n+2), with its entire response (4.6). The raw forcing changes
by K_(n+2)T_(n+2)chi. In (7.1) this is the derivative of
chi/h_(n+2), whose residue is zero. Thus the compatibility is invariant
under this legitimate particular-coordinate change. The unknown z and
the higher free harmonic were retained throughout.

The nondegeneracy is not an algebraic identity in the fifth-wall
coefficient. Write tau=t b0(t). The contribution of D5=d_1-d_2 to
Jloc is the t^p_odd coefficient of
b0^(-p_odd-1) exp(2M) D5. Its coefficient of
D5^(p_odd)(s0) is b0(0)^(-p_odd-1)/p_odd!, which is nonzero.
This observation only checks that the printed finite test has a real
highest-wall input. It does not alter the given walls or construct a
matching pair.

## 8. Two actual real phases force both local residues to vanish

Choose two independent elements v1_0,v2_0 of V. Each has a finite least
transverse degree on I by Section 1. If their degrees differ, call them
n<m. If both start at n, Section 6 makes their leading amplitudes
c1 h_n and c2 h_n, with nonzero real constants. The real combination
v2_0-(c2/c1)v1_0 is nonzero by their independence and all its sections
through degree n vanish on I. The accepted finite boundary-order fact
again forces a finite next degree m>n. It is even and its leading
amplitude lies in the corresponding span of h_m. Thus two distinct
positive even local origins are supplied by the actual field, not by
constructing abstract solutions of the scalar equations.

Apply (7.3) to these two original real projections:

    Jloc+2Rloc/[(n+1)(n+3)]=0,
    Jloc+2Rloc/[(m+1)(m+3)]=0.

For 2<=n<m the two positive denominators differ. Subtracting forces
Rloc=0, and either equation forces Jloc=0. This proves the candidate
scoped exclusion. No conclusion from a per-order kernel dimension
alone has been used.

The wall sources are still the complete physical sources. At leading
order their coefficients on the two walls are nA and
-(-1)^(n/2)nA. The real unit h^-1/2, true unit normals, and actual wall
substitutions act triangularly on their higher coefficients. No density
was freely prescribed or suppressed. The two real projections are
components of the same incident plane, not additional measurements.

## 9. Whole-loop simple-zero matching and its precise limitation

This section is a separate internal extension for the original assigned
geometry; the exclusion in Section 8 only needed one isolated simple
zero. Suppose the entire zero set of tau on the closed curve is a finite
nonempty set {s_1,...,s_J} of simple zeros. For any even n>=2 set

    alpha_(n,j)=-1/2-(n+1)delta(s_j)/tau'(s_j),
    Ipv=PV integral_0^L delta/tau ds,

using symmetric arclength deletions at all zeros. The principal value
exists because each quotient is a constant times 1/(s-s_j) plus a
smooth function. The complete periodic homogeneous solution criterion is

    every alpha_(n,j) is a nonnegative integer,
    sum_j alpha_(n,j) is even, and Ipv=0.              (9.1)

To prove it, solve the regular scalar equation on the intervening arcs.
At each zero Section 6 fixes the next interval constant from the previous
one, with sign (-1)^alpha and the smooth local factor. Zero propagation
shows a nonzero global solution is nonzero on all regular arcs and has
exactly the stated vanishing order at each zero. The whole real kernel
has dimension at most one. With symmetric cutoffs of size epsilon, each
local crossing multiplier tends to (-1)^alpha as epsilon tends to zero,
while the regular-arc multipliers tend to

    exp(PV integral[-tau'/(2tau)-(n+1)delta/tau] ds).

The principal value of tau'/tau is zero: integrating (log|tau|)' on
the deleted circle leaves only endpoint log ratios, and near each zero
|tau(s_j+epsilon)|/|tau(s_j-epsilon)| tends to one. Hence the full
return multiplier is (-1)^(sum alpha) exp(-(n+1)Ipv).
It equals one precisely under (9.1), proving necessity and sufficiency.
This construction also proves that no extra independent constants or
flat sections can appear at the zeros.

Nevertheless the set of positive even n satisfying (9.1) is empty or
infinite. If n is one such index and h0 is any nonnegative integer,
let N0=(4h0+1)(n+1)-1. Then N0 is positive and even and

    alpha_(N0,j)=(4h0+1)alpha_(n,j)+2h0.

Thus all integrality, nonnegativity and parity conditions persist, and
Ipv=0 is unchanged. Distinct h0 give distinct admissible origins. A
ratio-only leading argument therefore cannot isolate exactly one origin.
For example the scalar identity delta=-tau'/2 gives A=tau^(n/2)
for every positive even n; this tests the logical scalar claim only and
is not a physical counterpair. The new residue row in Sections 4--8 is
what supplies the at-most-one actual-origin consumer under its explicit
local nondegeneracy condition.
