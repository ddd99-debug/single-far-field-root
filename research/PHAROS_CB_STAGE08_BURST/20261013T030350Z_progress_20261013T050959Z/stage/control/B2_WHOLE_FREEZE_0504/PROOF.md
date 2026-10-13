# B2 continuation02 — complete next orthogonal obstruction

COMPLETE SCOPED AUTHOR CANDIDATE, author-unverified. Same Stage08, original T0 and current
subscription-only stop. No native submission, review of max2/34, descendants,
new model/account, or physical construction. Previous bodies are untouched.

## First saved formulas

Use the continuation01 periodic wall-adapted frame, alpha=pi/2 and nowhere
zero twist tau. Write rho=kappa1 X+kappa2 Y, h=1-rho,
D=partial_s-tau(-Y partial_X+X partial_Y), beta=D rho,
K=kappa1^2+kappa2^2. The real unit W=h^(1/2)U obeys the exact jet equation

    [Delta_perp + D(h^-2 D) + k^2+K/(4h^2)
                   +(D beta)/(2h^3)+5beta^2/(4h^4)]W=0.

Its transverse-degree-preserving and degree-one/two pieces are

    L0=D^2+k^2+K/4,
    L1=2rho D^2+2beta D+K rho/2+(D beta)/2,
    L2=3rho^2 D^2+6rho beta D+3K rho^2/4
                                      +3rho(D beta)/2+5beta^2/4.

For an origin n in 2*N, all four required equations are therefore

    W_n=A H_n,
    Delta W_(n+1)=0,
    Delta W_(n+2)=-L0 W_n,
    Delta W_(n+3)=-L0 W_(n+1)-L1 W_n,
    Delta W_(n+4)=-L0 W_(n+2)-L1 W_(n+1)-L2 W_n.

Each section also retains its COMPLETE original-wall Taylor substitution.
In particular W_(n+3) contributes to the final boundary row when quadratic
wall jets do not vanish, even though it does not occur in its PDE source.

Let f_(1,2)=a, f_(2,2)=e. The entire first correction is

    W_(n+1)=-n A[a C_(n+1)+e H_(n+1)].

Put b=f_(1,3), f=f_(2,3), u=(b+f)/tau,
psi(s)=integral_0^s u, t0=tau'/(2tau). When psi(L)=0,

    A=h_n=sqrt(|tau(0)|/|tau|)exp[-(n+1)psi],
    A'/A=-t0-(n+1)u,
    A''/A=(-t0-(n+1)u)^2-t0'-(n+1)u'.

The target below is the fully evaluated integral
O_n divided by n(n+3)/(n+2), retaining all a,e,b,f and fourth jets.
The full evaluation and its all-degree comparison follow below.

## 1. Exact scope and closed formula

Fix the original k>0 and unit incident direction, with coefficient-one plane
wave and the two complete original smooth Dirichlet obstacles and their
connected own exteriors. Suppose their equal complete far fields give an
exposed smooth closed orthogonal intersection curve. We use exactly the
periodic wall-adapted coordinates of continuation01:

    gamma'=T, e1=nu2, e2=nu1,
    T'=x e1+y e2,
    e1'=-x T+tau e2, e2'=-y T-tau e1,
    Phi(s,X,Y)=gamma(s)+X e1(s)+Y e2(s).

Here x=kappa1 and y=kappa2 are CURVATURE FUNCTIONS, not transverse
coordinates. All primes below mean arclength derivatives. The parameter has
period L and tau is nowhere zero. The two actual wall graphs are

    wall1: (X,Y)=(t,f1(s,t)),
    wall2: (X,Y)=(-f2(s,t),t),
    f1=a t^2+b t^3+c t^4+d1 t^5+O(t^6),
    f2=e t^2+f t^3+g t^4+d2 t^5+O(t^6).                (1.1)

These are Taylor coefficients, including factorial denominators. Every
coefficient is a real smooth periodic function. No coefficient a through g
is required to vanish. All higher wall jets and all actual later amplitudes
remain; nothing here asserts a physical field on the material side.

Define

    delta=b+f, v=(f-b)/2, Kc=x^2+y^2,
    psi(s)=integral_0^s delta/tau, w=exp(2psi),
    V0=k^2+Kc/4, ell0=-tau'/(2tau),
    xi1=x'-tau y, xi2=y'+tau x,
    eta1=xi1'-tau xi2, eta2=xi2'+tau xi1,
    S=x xi2+y xi1, E=x xi1-y xi2, T2=x eta2+y eta1.    (1.2)

The accepted leading compatibility requires psi(L)=0. In the rest of the
statement impose that requirement, so w is smooth, positive and periodic.
If it fails, accepted e134fee5ad2d6fa8 already excludes the pair.

The following three functions are explicit and independent of n:

    Vstar=V0-tau^2-tau''/(2tau)+3(tau')^2/(4tau^2),
    J(z)=z''-2(tau'/tau)z'
             +[Kc-9tau^2-2tau''/tau+3(tau'/tau)^2]z,
    Gminus=x y(ell0'+ell0^2-tau^2)+S ell0+tau E
                            +Kc x y/4+T2/4+5xi1 xi2/12. (1.3)

Define the COMPLETE residue function

    R=(v/2-a e)Vstar+[-a J(x)+e J(y)]/8
          +3tau(a y'+e x')/4-tau'(a y+e x)/8+Gminus/4, (1.4)

and the COMPLETE constant function

    B=2(a g+e c)+(-2a e+3v)(a^2+e^2)
       -delta(a^2-e^2)/2+tau(a a'-e e')
       -a e tau^2-a'e'-tau(a' y+e' x)
       -3delta(a y+e x)-delta(x^2-y^2)-tau^2 x y/2
       +(delta^2/tau^2)[-2a e-a x+e y+v+x y/2]
       +(delta/tau)[-2(a e)'-a' x+e' y+v']+v tau^2.    (1.5)

Finally put

    J5=integral_0^L (w/tau)(d1-d2) ds,
    Z=integral_0^L (w/tau) B ds,
    Knew=4 integral_0^L (w/tau) R ds.                 (1.6)

All three are finite real numbers explicitly determined by the original
geometry and k. In particular the full cubic-period gauge appears in w,
quadratic jets enter both B and R, and fourth jets enter 2(ag+ec). The
complete k terms survive in R through Vstar; those in B cancel only after
the potential part of W_(n+3)'s boundary derivative is included.

**Complete author candidate.** For every positive even n the next forced
period obstruction in the normalization of continuation01 is exactly

    O_n/[n(n+3)/(n+2)]
             =J5+Z+Knew/[2(n+1)(n+3)].                (1.7)

Equivalently, the FULL old response and the requested comparison sequence are

    R_n=[n(n+3)/(n+2)] [Z+Knew/(2(n+1)(n+3))],
    lambda_n=-Z-Knew/[2(n+1)(n+3)].                   (1.8)

Thus for even m>n,

    lambda_m-lambda_n=(Knew/2)
        [1/((n+1)(n+3))-1/((m+1)(m+3))].              (1.9)

Knew!=0 makes this sequence strictly monotone for ALL even n. In all cases,
two distinct surviving origins require the explicit pair of identities

    Knew=0,                 J5+Z=0.                   (1.10)

If either identity fails, the real vector space of complete compatible
periodic towers has dimension at most one; this excludes the actual equal-
data pair. This is an additional, checkable geometric exclusion. The proof
does not show that arbitrary orthogonal geometry violates (1.10).

All of (1.3)--(1.10) is AUTHOR/UNVERIFIED. The only native fact used in the
physical consumer is e134fee5ad2d6fa8 in its exact printed orthogonal scope.
The pending max2/34 finite-source candidate is not used or reviewed.

## 2. Lawful jet equation and the complete four-step column

The metric in these coordinates is

    h^2 ds^2+(dX-tau Y ds)^2+(dY+tau X ds)^2,
    h=1-rho, rho=xX+yY, D=partial_s-tau Jrot,
    Jrot=-Y partial_X+X partial_Y.

The divergence formula gives

    Delta=Delta_perp-h^-1(x partial_X+y partial_Y)
                          +h^-2 D^2+h^-3 beta D,
    beta=D rho=xi1 X+xi2 Y.

Product differentiation for U=h^(-1/2)W gives exactly the gauged operator
printed in the first saved formulas. Expanding h^-j through degree two
gives L0,L1,L2 there, with D beta=eta1 X+eta2 Y. The real unit h^(1/2)
preserves both zero wall substitutions and actual phase spans.

Every step here is an identity of finite one-sided jets in the actual common
fluid entrance. There is no normal-series convergence assumption. The
common jet and the two independent physical real projections are supplied
by native e134. In its axes the twist is -tau and
(beta1-beta2)/6=delta, so its exact equation becomes

    tau A'+[tau'/2+(n+1)delta]A=0.                     (2.1)

For a nonzero first origin n, normalize A=h_n with A(0)=1. Then

    A=sqrt(|tau(0)|/|tau|)exp[-(n+1)psi],
    ell=A'/A=ell0-(n+1)delta/tau,
    Ctau=2tau ell+tau'=-2(n+1)delta.                   (2.2)

Multiplying A by any nonzero real or complex constant simply multiplies the
entire column. Put M=n+1, r=n+4, N=(n+1)(n+3), and define H_j,C_j as the
imaginary and real parts of (X+iY)^j; let r2=X^2+Y^2. The complete sections
through the first resonant correction, with the next free harmonic set
aside explicitly, are

    W_n=A H_n,
    W_(n+1)=-n A[a C_(n+1)+e H_(n+1)],
    W_(n+2)=A[r2(p H_n+q C_n)+B_n C_(n+2)]
                                           +z(s)H_(n+2),               (2.3)
    FH=ell'+ell^2-n^2 tau^2,
    FC=-n Ctau,
    p=-(FH+V0)/(4M), q=n Ctau/(4M)=-n delta/2,
    B_n=n[v+M a e].                                                    (2.4)

The scalar z(s) is the actual next resonant amplitude, NOT discarded. For
computing the forcing column we take z=0; its full contribution is restored
as L_(n+2)z in section 5. A periodic alternative particular section merely
changes z by a periodic real differential expression in A.

To verify (2.3), use Delta(r2 H_n)=4M H_n and the analogous C identity.
On wall1 the degree n+2 value required is -n b+nM ae; on wall2 its value
divided by sigma=(-1)^(n/2) is -n f-nM ae. The polynomial r2 q C_n+B_n
C_(n+2) has precisely q+B_n and q-B_n, respectively. This also checks
the first compatibility (2.1); no quadratic wall term is omitted.

## 3. The entire W_(n+3) boundary contribution

For a scalar z define nabla z=z'+ell z. Set

    Da=nabla a-M tau e,       De=nabla e+M tau a,
    Ua=nabla^2 a-M^2 tau^2 a-M(2tau nabla e+tau'e),
    Ue=nabla^2 e-M^2 tau^2 e+M(2tau nabla a+tau'a).       (3.1)

These are the complete C/H coefficients of D and D^2 on W_(n+1)/(-nA).
The source -L0 W_(n+1)-L1 W_n, divided by A, has precisely four angular
coefficients:

    SplusC=n(Ua+V0 a)+y FH-x FC+xi2 ell+n tau xi1+(Kc y+eta2)/4,
    SplusH=n(Ue+V0 e)-x FH-y FC-xi1 ell+n tau xi2-(Kc x+eta1)/4,
    SminusC=-y FH-x FC-xi2 ell+n tau xi1-(Kc y+eta2)/4,
    SminusH=-x FH+y FC-xi1 ell-n tau xi2-(Kc x+eta1)/4.  (3.2)

The plus modes have frequency n+1 and the minus modes n-1. These formulas
follow by cos(theta)cos(n theta), sin(theta)sin(n theta), and their mixed
product-to-sum identities. A particular W_(n+3)/A is

    r2[SplusC C_(n+1)+SplusH H_(n+1)]/[4(n+2)]
     +r2^2[SminusC C_(n-1)+SminusH H_(n-1)]/[8(n+1)].  (3.3)

The two harmonic coefficients of degree n+3 are uniquely fixed by its
two required ray values. Define Ac=(n^2+3n-1)/3. Those complete values are

    T1=W_(n+3)(v1)/A=n[-c+M e b-a p-Ac a^3],
    T2wall=W_(n+3)(v2)/(sigma A)
                           =n[-g-M a f-e p-Ac e^3].   (3.4)

For example the a^3 coefficient combines the third derivative of H_n and
the second derivative of W_(n+1):

    n(n-1)(n-2)/6-n^2(n+1)/2=-n(n^2+3n-1)/3.

This is why a quadratic-wall calculation cannot keep only the fifth jet.
From (3.3), adding its uniquely determined C_(n+3),H_(n+3) corrections
gives the exact derivatives needed at the final boundary row:

    Z1=(partial_w1 W_(n+3))(v1)/A
          =SplusH/2-SminusH/(2M)-(n+3)T2wall,
    Z2=(partial_w2 W_(n+3))(v2)/(sigma A)
          =(n+3)T1-SplusC/2-SminusC/(2M).              (3.5)

For an explicit check, the plus-mode derivative multiplier is
2(n+2)/[4(n+2)]=1/2; the minus multiplier is
4/[8(n+1)]=1/[2(n+1)]. The signs of the sine values on the second ray
are sigma for n+1 and -sigma for n-1 and n+3. Formula (3.5) follows
without inversion of any periodic transport or omission of any amplitude.

## 4. The final residual before integration

Write Sigma for the difference of all degree n+4 wall-shift contributions,
divided by A, with the second one also divided by sigma. Direct substitution
of (2.3)--(3.5) gives the ENTIRE expression

    Sigma=n(d1-d2)
       +n(n^2+5n-2)(a^2 b-e^2 f)/2-nM(e c+a g)
       +n^2 M(n-1)ae(a^2+e^2)/6+n p(b-f)
       -M[(n-2)q(a^2-e^2)+(n+2)B_n(a^2+e^2)]/2
       +a Z1-e Z2.                                      (4.1)

The terms come respectively from: W_n's fifth/third normal shifts;
W_(n+1)'s first, second and third shifts; W_(n+2)'s first and second
shifts; and W_(n+3)'s first shift. The fourth normal derivative of H_n
vanishes on both rays. Thus (4.1) accounts for every possible composition
of positive wall-shift orders adding up to this degree.

For any angular F put

    P(F)=integral_0^(pi/2) sin((n+4)theta)F(theta)dtheta.

The degree n+2 PDE source is exactly

    F_(n+2)=-L0 W_(n+2)-L1 W_(n+1)-L2 W_n.             (4.2)

There is no W_(n+3) PDE term, since the real gauged operator has no
degree-lowering-one term; its contribution to the boundary is (3.5).
The projection factors are

    P(H_n)=P(C_n)=P(H_(n+2))=0,
    P(C_(n+2))=(n+4)/[2(n+3)],
    P(C_(n-2))=(n+4)/[6(n+1)].                         (4.3)

They hold also at n=2. In particular the whole radial p,q part of
L0 W_(n+2), including its fourth s derivatives of A, has zero projection.
Define

    Zop=x Ua-y Ue+xi1 Da-xi2 De
                         +[(Kc x+eta1)a-(Kc y+eta2)e]/4,
    VB=(nabla^2+V0-(n+2)^2 tau^2) B_n,
    G=x y FH+S ell+(2n+3)tau E+Kc x y/4+T2/4+5xi1 xi2/12
                         +(2n+3)Ctau(x^2-y^2)/2.      (4.4)

Applying (4.3) and product-to-sum to (4.2) gives

    P(F_(n+2))/A
       =-(n+4)VB/[2(n+3)]
         +n(n+4)Zop/[2(n+3)]+n(n+4)G/(2N).           (4.5)

The final term of G is essential when delta!=0: D^2(AH_n) has the
C_n coefficient -n Ctau, and

    P(rho^2 C_n)=(n+4)(2n+3)(x^2-y^2)/(12N).

Its omission would give an incorrect cubic-gauge comparison. The boundary
part of the angular Green residual is +(n+4)A Sigma. Therefore the full
local residual divided by n(n+4)A is

    F_n=Sigma/n-VB/[2n(n+3)]+Zop/[2(n+3)]+G/(2N).     (4.6)

At this point every lower forced coefficient has been explicitly evaluated:
(2.4),(3.1)--(3.5),(4.1),(4.4) are finite displayed formulas. The next
section reduces their complete combination to its actual degree dependence.

## 5. Exact all-degree cancellation, with the full cubic-period gauge

Define the following degree-independent periodic functions:

    Lcal=delta(a^2-e^2)+tau(a a'-e e'),
    V=(ae)'/tau+(a'x-e'y)/(2tau)+(b'-f')/(4tau)
       +(delta/tau^2)[2ae+a x-e y+(b-f)/2-x y/2]
       +3(a y+e x)/2+(x^2-y^2)/2,
    Sder=tau V'+2delta V.                              (5.1)

Substitute ell=ell0-(n+1)delta/tau into (4.6), including its derivative in
every nabla^2. Algebraic collection gives the exact rational identity

    F_n=(d1-d2)+n Lcal+B+R/(n+1)+(Sder-R)/(n+3),       (5.2)

with precisely B and R from (1.4)--(1.5). For checkability, the complete
coefficient identity after multiplying by N is

    N[F_n-(d1-d2)]
       =Lcal n^3+(4Lcal+B)n^2
           +(3Lcal+4B+Sder)n+(3B+2R+Sder).             (5.3)

One way to verify the collection without a large expansion is first to
isolate the two simple denominators n+1,n+3 in (2.4),(3.5),(4.6). Their
residues are R and Sder-R. Their sum has exactly the primitive V in (5.1).
For example its second-derivative terms are

    (ae)''-(tau'/tau)(ae)'
      +(a''x+a'x'-e''y-e'y')/2
      -(tau'/tau)(a'x-e'y)/2
      +(b''-f'')/4-(tau'/tau)(b'-f')/4,

which are the derivative part of the first three terms of tau V'. The
remaining delta-dependent terms are produced by the derivative of the
fourth term of V plus 2delta times those first three terms. Its purely
geometric part is

    3tau(a y+e x)'/2+3delta(a y+e x)
       +tau(x x'-y y')+delta(x^2-y^2),

exactly the derivative and weight terms of the final two terms of V. The
polynomial coefficients left after removing both residues are Lcal and B;
the cubic products and fourth wall coefficients are precisely those in
(1.5). In particular n V0 a and n V0 e in (3.2) contribute +ae V0 to
F_n through (3.5), cancelling the apparent -ae V0 constant from the other
terms. These identities establish (5.2) by polynomial
coefficient comparison, not by interpolation in finitely many n.

The symbolic checks in computation/B2_continuation02 are supporting
checks of the displayed identities. The proof obligations are the explicit
algebraic equalities (2.3)--(5.3); no computer-only existence claim enters.

For the original ungauged normalization, the first-row coefficient is

    L_j z=j(j+2)/(j+1) [tau z'+(tau'/2+(j+1)delta)z].   (5.4)

At the next row, the arbitrary actual z in (2.3) contributes L_(n+2)z.
Its leading coefficient is c_(n+2,1)=(n+2)(n+4)tau/(n+3). Variation of
constants shows that a periodic z can solve the full forced row precisely
when its nonzero origin coefficient times O_n vanishes, where

    O_n/[n(n+3)/(n+2)] = integral_0^L (w/tau)F_n ds.    (5.5)

Indeed h_n/h_(n+2)=w and
c_(n+2,1)*[n(n+3)/(n+2)]=n(n+4)tau, yielding (5.5) from the full angular
residual. The free homogeneous constant in z remains completely arbitrary
at this step and will be constrained only by subsequent rows.

The use of W instead of U does not change this first unsolved residual.
Multiplying by the real unit adds a known degree n+4 homogeneous polynomial
Q from lower sections. Its PDE-source change is Delta_perp Q and its
wall-value change is Q on each ray, because all lower PDE/wall residuals
already vanish. The angular Green identity

    P(Delta_perp Q)=(n+4)[Q(v1)-sigma Q(v2)]

makes their difference zero. A different periodic particular z changes
the obstruction by the integral of (z/h_(n+2))', also zero. This pays for
the exact normalization relative to the originally requested R_n.

Finally w'=2delta w/tau gives the two crucial PERIODIC identities

    (w/tau)Lcal=[w(a^2-e^2)/2]',
    (w/tau)Sder=(w V)'.                               (5.6)

Their integrals vanish; this uses the full cubic period psi(L)=0, not
delta=0. Integrate (5.2) and use
1/(n+1)-1/(n+3)=2/N. Equations (1.6)--(1.8) follow. In particular there
is no leftover n-dependent term from a lower state or from the cubic gauge.

## 6. Full source-rank and physical consumer

For a complete compatible periodic tower, every possible first origin n
has the one-dimensional real leading kernel span{h_n} by (2.1). Its
ENTIRE next row must satisfy O_n=0 by (5.5). No later harmonic coordinate
can change this necessity. Consequently if at most one even n has O_n=0,
the entire real tower space has dimension at most one: given two independent
towers, cancel their identical first leading scalar if their first orders
coincide; the nonzero difference then has a later first order, which would
be a second admissible n. Well-ordering of degree suffices here; convergence
of the jet series is irrelevant.

Native e134fee5ad2d6fa8 gives two independent real projections of the actual
physical field, with distinct first even orders n<m. Its finite-boundary-
order and own-exterior arguments ensure neither projection can be the zero
tower: at infinity every nontrivial real phase of the coefficient-one plane
is oscillatory and cannot be cancelled by an outgoing O(1/r) field.

The source rank remains visible. In our axes the full original unit-normal
source on wall1 has leading coefficient n A_n; on wall2 it is
-n cos(n pi/2) A_n. All changes from W to U, original graph substitution,
and unit-normal normalization are real and triangular in degree. After a
constant phase rotation, let the real first profile be A h_n and the first
imaginary profile B h_m, with nonzero real A,B. Then on wall1

    [t^(n+m-3)] Im(conj(q1) partial_t q1)
                      =nm(m-n) A B h_n h_m !=0.         (6.1)

Every lower imaginary profile is identically zero; all real forced lower
profiles are retained. Their products occur only at higher transverse
degree and cannot cancel (6.1). Thus full source rank two is preserved
through the computation; the argument never assumes that the leading
constant phase alone locks the actual source tower.

Both physical origins must obey (1.7). Subtracting their equations yields
Knew=0 by (1.9), and either row then yields J5+Z=0. Conversely, failure of
either equality means at most one possible origin and contradicts the two
actual phases. This proves the claimed CONDITIONAL pair exclusion. It does
not construct or assert any actual field when both equalities hold.

## 7. Consistency, exact remaining implication, and unused input

When a=e=b=f=c=g=0, the full formulas reduce to

    w=1, B=-tau^2 x y/2, Z=-I/2, I=integral tau x y,
    R=Gminus/4,
    Knew=integral Gminus/tau=C0-3I,

where C0 is exactly the curve/frame integral in continuation01(8.3).
For the last equality use E=(x^2-y^2)'/2-2tau xy. Thus (1.7) recovers the
previous completely evaluated subclass, with its signs and factors intact.
The present Knew generally includes the extra quadratic-wall and k terms
in (1.4), while Z also retains every cubic and fourth-wall contribution.

The first unpaid general implication is now the simultaneous-zero case

    psi(L)=0, Knew=0, J5+Z=0.

No sign argument in this proof excludes that case for arbitrary original
orthogonal geometry. It is NOT evidence for a physical counterpair. The
concrete unused next input is the degree n+6 forced row, involving wall
jets six and seven, after solving the degree n+4 row periodically with its
free homogeneous constant retained. That next row must be compared across
both physical first origins; it cannot be replaced by only its seventh-jet
term. Nonorthogonal and zero-twist geometry also remain outside this scope.

No native submission, descendant, physical search, material-side PDE,
protected-body revision, or external publication has been performed.

## 8. Recorded algebra checks and correction

All mathematical executables ran only through pharos compute, default tier,
with scripts and outputs in the project's computation/B2_continuation02.
The generic symbolic calculation checks (5.2), both compact functions
(1.4)--(1.5), and both weighted derivative identities exactly as rational
expressions in n and independent geometric jets. All five differences are
zero in compact_identity_checks.txt.

A separate Cartesian implementation reconstructs polynomials from the
Laplacian coefficient recurrence, composes BOTH original wall graphs, and
projects by exact monomial beta integrals. With every relevant type of
lower jet nonzero and varying, it checks n=2,4,6, including the lowest-degree
edge. The exact local residuals were respectively

    -3751/480, 12449/1120, 20611/672,

and the closed formula agrees exactly in each case. These finite checks
are not the all-n proof, which is the algebraic identity (5.3).

That separate implementation initially detected a real omission in the
working draft of (3.2): n V0 a and n V0 e had not been included in the
W_(n+3) source. Their boundary contribution is +ae V0, so the corrected
B in (1.5) has -ae tau^2, not -ae(V0+tau^2). The draft computation's
failure is preserved in cartesian_check_initial_missing_V0.log. After
correcting both carrying source coefficients, the general rational checks
and all Cartesian checks passed. No correction was made to previous
continuation bodies or the frozen native packet. This is an author audit,
not independent human review or native acceptance.
