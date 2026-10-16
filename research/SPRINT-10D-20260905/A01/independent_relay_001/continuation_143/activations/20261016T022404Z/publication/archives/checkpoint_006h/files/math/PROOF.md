Current readable view of immutable006. ACTUAL scoped correct per ACCEPTANCE_PACKET_006.json, not T_Q1 or later research. Frozen pre-review wording below remains historically unchanged. Journal031 is separate AUTHOR_RESEARCH calibration.

# Complete proof: three countertests on the actual quartic

AUTHOR_RESEARCH; CHECKPOINT. Review target T_three_method_countertests_Q1.
This proof does not borrow any prior verdict. It proves the three precise
method tests in STATEMENT_PACKET_006.md and no inverse uniqueness theorem.
The old journals and all frozen001-005 bytes remain unchanged.

## 0. Definitions, actual physical foundation and source signs

Let P(y)=sum_i(y_i^2+y_i^4)-1 and K={P<0}. Its real boundary is compact and
smooth: grad P=0 on the real space only at0, where P=-1. Its positive
definite Hessian makes K convex, so its exterior is connected. For a physical
reference c+a O K set y=O^T(x-c)/a, kappa=ka, delta=O^T d and
u(y)=exp(-ik d.c)U(c+aOy). The incident field is EXACTLY
p(y)=exp(i kappa delta.y), with coefficient1. No new incident field is
selected. The normalized far field is

 F_norm(theta)=a^-1 exp(ik(O theta-d).c) F_phys(O theta).

All claims below are in these normalized variables; kappa is any positive
real number. The additional real orthogonal X change used in partsA/C is
X1=y1, X2=(y2-y3)/sqrt(2), X3=(y2+y3)/sqrt(2); its incident direction changes
by that SAME real rotation and its coefficient remains1. The operator Q4
in partB is defined in the original y axes, not substituted by sum partial_Xi^4.

For any fixed admissible smooth obstacle E, let u=p+s be its actual total
field, gamma=partial_nu u with material-to-fluid normal. The complete C048
Appendix F is reproduced below and the whole source file is bound. It gives
the unique outgoing problem at every kappa>0, smooth real traces, all
differentiated radiation expansions and Rellich. No interior nonresonance,
analytic E, or uniform family resolvent bound is used.

Write Phi_+(y-v)=exp(i kappa|y-v|)/(4pi|y-v|) on real separated points,
Sg=integral_Gamma Phi_+ g, Df=integral_Gamma partial_(nu_v)Phi_+ f.
For a general outgoing solution v with BOTH traces f=v|Gamma and
g=partial_nu v, Green's identity and its outer radiation term give

 v=Df-Sg in the real exterior,
 F_v(theta)=(1/(4pi)) integral_Gamma
       [f partial_nu exp(-i kappa theta.v)-g exp(-i kappa theta.v)]. (G1)

Both original sources are present. In particular for s=u-p, f_s=-p and
g_s=gamma-partial_nu p, so

 s=-Dp-Sgamma+S partial_nu p.                                (G2)

The whole-plane Green identity, paid by integrating over the material with
L Phi_+=-delta, is

 Dp-S partial_nu p=0 in the real exterior,
 Dp-S partial_nu p=-p in the material interior.               (G3)

Only after its exterior cancellation does(G2) become

 s=-Sgamma,  F(theta)=-(1/(4pi)) integral_Gamma
                                  gamma(v)exp(-i kappa theta.v). (G4)

No evaluation of a real-source integral inside E is identified with the
analytic continuation of its exterior germ. In particular the two cases
in(G3) must not be interchanged. Compact real Gamma and smooth gamma make
the transform in(G4) entire in the three components of theta and hence
real analytic on S2. This retains the complete actual density and all modes.

Where a full complex fluid germ is defined, u^sharp(y)=conjugate(u(conjugate(y)))
is defined BEFORE any curve restriction. It has incident exp(-i kappa delta.y)
and incoming, conjugated scattered data; it is not a newly chosen physical
illumination. The present countertests do not assert a new continued sharp
germ. Complex bilinear products throughout are not Hermitian norms.

For any outgoing v, Green's identity in B_R minus E, using u=0 on the
WHOLE original wall, gives

 integral_S_R(conjugate(u)partial_r v-v partial_r conjugate(u))
               =-integral_Gamma v conjugate(gamma).           (G5)

The plane part of the left side equals -4pi F_v(delta), by(G1) applied to
the same exterior solution and exp(-i kappa delta.y). This equality can be
obtained at any enclosing sphere; no stationary-phase normalization is
guessed. The scattered part tends to
2i kappa integral_S2 conjugate(F)F_v by the complete differentiated
radiation expansion. Consequently

 integral_Gamma conjugate(gamma)v
      =4pi F_v(delta)-2i kappa integral_S2 conjugate(F)F_v.     (G6)

This fixes the signed full-wall pairing used below. If E=D has the same
far field as K, each wall identity is still computed for its OWN complete
physical solution. Rellich comparisons are confined to the infinity-connected
common fluid. No hidden wall or source has been dropped.

Finally in X coordinates put Y=(z,b,ib), b^4=(z^4+z^2-1)/2, z>rho.
Direct substitution gives P_X(Y)=0 and

 N=grad P_X(Y)=(n,m,i ell),
 n=2z+4z^3, m=2b-4b^3, ell=2b+4b^3,
 chi=N.N=n^2-32b^4=4(4-3z^2+4z^6)
     =12+4(z^2+1)(2z^2-1)^2>=12.                            (G7)

This is a target normal symbol, not the source characteristic value at an
incident real point. Positivity of(G7) alone is never used as continuation
or ellipticity of a complete three-variable pullback.

# Part A. Exact later glancing and the exterior closed rim

The proposed thin-step inference is the assertion that a later bad glancing
source must leave the closed exterior past rim if its time step is small.
The following actual-quartic geometry disproves that inference. A negative
first derivative would put the rim in P_M<0; no such strict inequality is
available at this later glancing point. No first-contact theorem is used
as a premise of the following computation.

The target remains Y=(z,b,i b), b^4=(z^4+z^2-1)/2, in the real orthogonal
coordinates defined in section0. Write its real Wick version as Y_M=(z,b,b). Then

    P_M(x,s,T)=x^2+s^2-T^2+x^4+(s^4-6s^2T^2+T^4)/2-1,
    n=2z+4z^3, m=2b-4b^3, ell=2b+4b^3,
    N=(n,m,i ell), chi=n^2-32b^4.

The exact real null-source circle and negative glancing parameter are

    a=(x,s,0), x=z+2b theta/(1+theta^2),
    s=2b/(1+theta^2),
    theta_- = -(n+sqrt(chi))/(8b^3).                    (F1)

Thus q_Y(a)=0 and N.(a-Y)=0, with no limiting interpretation.

## 2. A strictly inside-K glancing source at z=3/2

Fix z=3/2. All constants are exact:

    b^4=101/32, n=33/2, chi=685/4,
    t=-theta_-=(33+sqrt(685))/(16b^3)>0.                (F2)

The following rational bounds follow by squaring or taking fourth powers
of positive rational endpoints and cross multiplication:

    133/100 < b < 267/200,
    2617/100 < sqrt(685) < 1309/50,
    b^3 < 119/50,
    31/20 < t < 79/50.                                (F3)

For the lower bound on t use
(33+2617/100)/(16(119/50))>31/20. For its upper bound use
(33+1309/50)/(16(133/100)^3)<79/50.

Put r=x-z and e=s-b. Since t>1, monotonicity of
t/(1+t^2), (t^2-1)/(1+t^2), and 1/(1+t^2) gives

    6/5 < -r=2bt/(1+t^2) < 61/50,
    0 < -e=b(t^2-1)/(1+t^2) < 29/50,
    0 < s=2b/(1+t^2) < 4/5,
    7/25 < x < 3/10.                                  (F4)

For example the lower bound on -r is verified at b=133/100,t=79/50;
the upper at b=267/200,t=31/20. Every inequality uses the correct
monotonicity direction. In the real source plane,

    P(a)=x^2+x^4+s^2+s^4/2-1
        < (3/10)^2+(3/10)^4+(4/5)^2+(4/5)^4/2-1
        = -571/10000 <0.                              (F5)

The source is strictly inside the actual reference K, not merely inside
its circumscribed ball. The target chi(Y) and any source characteristic value chi(a) are
different objects; only chi(Y)=685/4 was used here.

## 3. Exact exterior-side Taylor certificate

In Wick variables the null direction from Y_M to a is v=(r,e,-b), with
r^2+e^2=b^2. The first derivative of P_M in this direction is zero by
(F1). Direct expansion of the COMPLETE quartic gives

    P_M(Y_M+h v)=H h^2+J h^3+K4 h^4,                  (F6)
    H=6z^2 r^2+12b^3 e,
    J=4z r^3+2b e^3+6b^2 e^2-6b^3 e-2b^4,
    K4=r^4+e^4/2-3b^2 e^2+b^4/2.

The quadratic linear-Laplacian contribution cancels because v is null;
omitting that cancellation or changing the Wick spatial/temporal sign would change
the calculation. At (F2)-(F4),

    H > (27/2)(6/5)^2-12(119/50)(29/50)
       =1797/625.

Also b<27/20, b^2<9/5 and b^4<16/5. Therefore

    |J| < 6(61/50)^3+2(27/20)(29/50)^3
          +6(9/5)(29/50)^2+6(119/50)(29/50)+2(16/5)<31,
    |K4| < (61/50)^4+(29/50)^4/2
            +3(9/5)(29/50)^2+(16/5)/2 <6.

In particular the exact positive bound is

    P_M(Y_M+h v) > (5/2)h^2 >0,  0<h<=1/100.         (F7)

These are exterior points, not interior points that can be discarded
from the mixed problem's initial footprint.

For every real source v0 the same null-rim identity used in005 remains

    q_(y_h(a))(v0)=(1-h)q_Y(v0)+h|a-v0|^2.            (F8)

At v0=a it equals ZERO for every h. Consequently this single bad source
stays on the exterior closed past rim for every sufficiently small time
step tau=b h. No choice of a thinner time step repairs this obstruction.
F7 is a local statement about arbitrarily short rim segments; it does not
claim that a particular remote spacelike part of the Wick wall lies in
the causal lens.

## 4. This is an exit contact, not a first-contact counterexample

With a held fixed, the source derivative is

    partial_z q_(Y(z))(a)=-2s(theta_-+b')
                         =s sqrt(chi)/(4b^3)>0.        (F9)

It cannot occur as a first root reached from strictly positive q: at
such a first root the derivative must be nonpositive. Thus it is not a
counterexample to the first-contact construction. One can also control all
real crossings of an individual fixed source on this same curve, without
any source-density hypothesis. For a=(x,s,h0), the imaginary part of q is
-2b h0. Hence real-z incidence requires h0=0. For s<0 there are no roots;
for s=0, q=(z-x)^2. For s>0 put

    f(z)=(z-x)^2+s^2-2s b(z),
    b''(z)=(2z^4-13z^2-2)/(16b(z)^7).                 (F10)

Since b(z)<z, f(z)>0 for rho<z<=s/2. On the remaining interval
z>max(rho,s/2), f''=2-2s b'' is strictly positive. If b''<=0 this is
immediate. Otherwise z>1 and b^4>=z^4/2, whence

    b'' <= 2^(-5/4) z^(-3),
    s b'' < 2^(-1/4) z^(-2) <1.

Thus f has at most two real roots on z>rho. A double root is its minimum;
two simple roots are respectively entry and exit. In the example (F2),
f(rho)=|rho e1-a|^2>0, (F9)>0, and f is negative just before3/2.
There is exactly one earlier entry root and this glancing root is the exit.

The assertion concerns EACH fixed source. It does not make the contact
set of a smooth two-dimensional actual source wall finite, isolated, or
nondegenerate. In particular it does not justify a finite list of scalar
root crossings for the full source integral.

To check the glancing equation explicitly, put theta=(x-z)/s on the null
circle. Direct substitution gives
N.(a-Y)=s(4b^3 theta^2+n theta+2b). Its quadratic discriminant is chi;
theta_- in(F1) is its negative root. Differentiating b^4 gives b'=n/(8b^3),
which proves(F9) with the source held fixed. The exact identity(F8) follows
by expanding the quadratic q and using q_Y(a)=0; the term
-h(1-h)q_Y(a) is exactly zero. It holds for every real v0, not only one
source coordinate or one scalar field restriction.

PartA is a geometric countertest. It does not say that an actual equal-data
D has this point on its source wall. If its later representation still
uses this real point, the old thin-rim argument has an unpaid contact.
An already transported cycle need not contain it. A full Green deformation
would retain its transported VALUE trace as well as its normal trace;
the original zero sound-soft value cannot be assigned to a moved source.
These distinctions prevent a geometry failure from becoming a physical
singularity or nonuniqueness assertion.

# Part B. Complete quartic ladder and its actual original-plane defect

## 1. Boundary-tangent first-order operators do not close the PDE

Put P_i=2y_i+4y_i^3 and T_ij=P_i partial_j-P_j partial_i. Then

    T_ij P=0,
    [L,T_ij]=24(y_i partial_j-y_j partial_i)
                +24(y_i^2-y_j^2)partial_i partial_j.             (Q1)

Indeed Delta P_i=24y_i and partial_i P_i=2+12y_i^2; applying the
Leibniz rule gives both terms, including the mixed second derivative.
Although T_ij u has zero trace on the reference wall, its equation retains the generally nonzero
volume operator in(Q1). On an additional smooth zero wall of the same actual
field its trace is

    (T_ij u)|Gamma_D=(P_i nu_(D,j)-P_j nu_(D,i))gamma_D.          (Q2)

This term cannot be discarded. The original incident term is
i kappa(P_i delta_j-P_j delta_i)p, not a coefficient-one plane wave.

Conversely R_ij=y_i partial_j-y_j partial_i commutes with L but

    R_ij P=4y_i y_j(y_j^2-y_i^2),                               (Q3)

so it does not preserve the quartic zero boundary.

In fact no nonzero Euclidean Killing field V=a+B y, B skew, is tangent to
the entire real quartic. At the two axial points +/-rho e_i the tangency
equations give a_i=0. At a boundary point with only y_i=t,y_j=s nonzero,
t,s>0 and t!=s, the remaining equation is
4B_ij ts(t^2-s^2)=0, whence B_ij=0. Such points exist since t^2+t^4+s^2+s^4=1
has unequal positive solutions. Thus a=B=0. This excludes only a universal
first-order Euclidean symmetry mechanism, not higher operators or an
identity peculiar to the actual density.

## 2. Exact quartic multiplication ladder

Define C_1=[L,P] and C_(j+1)=[L,C_j]. Direct Leibniz differentiation gives

    C_1=2 sum_i P_i partial_i +6+12|y|^2,
    C_2=4 sum_i(2+12y_i^2)partial_i^2+96 y.grad+72,
    C_3=288 Delta+192 sum_i y_i partial_i^3,
    C_4=384 sum_i partial_i^4,
    C_5=0.                                                     (Q4)

The notation |y|^2 in this polynomial identity means sum y_i^2. These
identities hold on arbitrary smooth functions; no boundary equation was
used. For example [Delta,a(y_i)partial_i^2]=a''partial_i^2+2a'partial_i^3.
The two contributions to the Delta coefficient in C_3 are96 and192.

The terminal operator Q_4=sum_i partial_i^4 commutes with L. That algebraic
fact does NOT imply preservation of the actual boundary condition. Already

    (C_1 u)|Gamma_K=2 grad P.grad u=2 sqrt(chi) gamma_K          (Q5)

is not identically zero. If gamma_K vanished everywhere, the zero Cauchy
data and local uniqueness, followed by unique continuation, would make the
actual total field zero in its exterior, contradicting its incident wave.

## 3. A nonzero defect for the SAME actual reference field

Let c_delta=sum_i delta_i^4 and

    B_delta=Q_4-kappa^4 c_delta,
    v=B_delta u=B_delta s,
    m_delta(theta)=kappa^4(sum_i theta_i^4-c_delta).              (Q6)

The equality v=B_delta s uses exactly the original p: B_delta p=0.
Constant-coefficient differentiation preserves the Helmholtz equation and
the differentiated outgoing radiation expansion. Consequently v is outgoing
and its far field is

    F_v(theta)=m_delta(theta) F(theta).                         (Q7)

The actual F is real analytic on S^2, from the integral of the compact real
source gamma_K against exp(-i kappa theta.y). It is not identically zero:
otherwise Rellich would give s=0, whereas the nonvanishing plane p cannot
have the zero boundary trace required of u. The polynomial sum theta_i^4
is not constant on S^2 (its axial and diagonal values are1 and1/3).
Thus m_delta is nonzero on a nonempty open subset, and analytic uniqueness
implies m_delta F is not identically zero for EVERY real unit delta.

If f_K=(B_delta u)|Gamma_K were zero, outgoing Dirichlet uniqueness for the
actual smooth exterior would imply v=0, contradicting(Q7). Therefore

    f_K is not identically zero, for every kappa>0 and delta.   (Q8)

This is an actual-field countertest of the proposed boundary-preserving
commutator ladder. It is not a counterexample to inverse uniqueness. The
same argument works for other nonconstant constant-coefficient symbols;
the quartic input is the explicit ladder(Q4), not a new general principle.

For completeness the trace can be written without asserting holomorphic
regularity. Smooth real one-sided division gives u=P A in the exterior
collar, with A smooth up to Gamma_K. Then

    f_K=72 A+96 y.grad A
          +6 sum_i(2+12y_i^2)partial_i^2 A
          +4 sum_i P_i partial_i^3 A, on Gamma_K.              (Q9)

These are one-sided smooth jets, fixed by the actual outgoing problem.
There is no claim that(Q9) closes a tangential equation for A_0. In
particular Q8 prevents replacing its right side by zero.

## 4. Full-wall pairing and the retained second-wall term

The signs can be calibrated directly on a large real sphere. For ANY
smooth sound-soft obstacle with actual total field u=p+s, gamma=partial_nu u,
and the outgoing v=B_delta u with trace f, Green's identity gives

    integral_Gamma conjugate(gamma) f
       =4 pi F_v(delta)-2i kappa integral_S2 conjugate(F) F_v
       =-2i kappa integral_S2 m_delta(theta)|F(theta)|^2.       (Q10)

Normals on Gamma point material-to-fluid. To check the sign, the outer
Wronskian of conjugate(u),v is minus the left side. Its plane contribution
is -4pi F_v(delta) and its scattered contribution is
2i kappa integral conjugate(F)F_v. Also m_delta(delta)=0. This derivation
retains the actual outgoing/incoming pairing; replacing v by its value
trace alone in a source representation would lose its normal source.

For axial delta the integrand m_delta is strictly negative off the six
axes, so the right side is nonzero. For diagonal delta it is strictly
positive off the eight diagonals, again nonzero. At other delta its sign
need not be fixed. Q8 remains valid even when the particular pairing Q10
vanishes. No implication from one zero integral to f=0 is made.

For an equal-data D, Q10 gives equality of the two full-wall pairings on
Gamma_K and Gamma_D. It does NOT give f_D=0. On D the fourth-order trace
contains its actual geometry and normal/tangential jets; the sound-soft
condition alone supplies no such fourth-order preservation. The equality
is an automatic actual-field Green identity, not a new exclusion. This is
the concrete retained boundary term that blocks finite-eigenspace closure.

The real smooth division used in(Q9) requires no analytic-boundary theorem:
P is a smooth defining function with nonzero real gradient, and in a real
collar coordinate tau=P one has u(tau,t)=tau integral_0^1
partial_tau u(r tau,t)dr on the fluid side. The resulting A and its stated
one-sided jets are smooth by the actual positive-problem regularity. This
is not holomorphic division or a quotient-pole assertion. Expanding each
partial_i^4(PA) at P=0 gives exactly(Q9).

For(Q5), if the whole normal trace gamma vanished, zero extension across
the smooth real wall would solve the same constant-coefficient elliptic
equation distributionally, since both Dirichlet and normal jumps vanish.
Interior analyticity would force it to be zero near the wall and then in
the connected exterior. This contradicts its coefficient-one incident wave.
For(Q8), however, only outgoing uniqueness of v and nonzero m_delta F are
needed; no Cauchy problem at a complex wall is invoked.

Equation(Q10) is(G6) with v=B_delta u: its incident term is annihilated
exactly, its far multiplier is m_delta, and m_delta(delta)=0. This supplies
the explicit source/radiation proof of its sign and factor. Equality of
two such pairings for equal far fields is automatic, not an additional
necessary condition claimed as uniqueness. The nonzero f_K is precisely
the retained boundary defect that makes the proposed invariant-eigenfield
closing step false even at the actual reference wall.

# Part C. Complete tangent-flow principal form and Sobolev obstruction

## 1. Exact flow and the actual comparison in which it was proposed

Use the real orthogonal coordinates X defined in section0 and put
x=X1, eta=X2+iX3, zeta=X2-iX3. Then, in all THREE variables,

    P=x^2+eta*zeta+x^4+(-eta^4+6eta^2*zeta^2-zeta^4)/8-1,
    L=partial_x^2+4partial_eta partial_zeta+kappa^2,
    V=(zeta^3-3eta^2*zeta-2eta)partial_x
                       +(4x+8x^3)partial_zeta.                (T1)

Thus VP=0, Veta=0, div V=0. The complete commutator is

    [L,V]=48x partial_zeta-24eta partial_x
       +(48x^2-24eta*zeta)partial_x partial_zeta
       +12(zeta^2-eta^2)partial_x partial_eta.                 (T2)

The last term is retained on eta=0. It is not a scalar evolution for the
actual quotient. These formulas follow by differentiating the displayed
polynomials; they do not invoke a symmetry of the Helmholtz equation.

Let q0=(rho,0,0) in real X coordinates, n0=2rho+4rho^3=2rho sqrt(5).
The holomorphic flow Phi_s of V, starting at q0, is

    Phi_s(q0)=(z,b,ib),  b^4=(z^4+z^2-1)/2,
    dx/ds=8b^3, db/ds=n=2z+4z^3,
    s(z)=integral_rho^z dt/(8b(t)^3).                          (T3)

Near rho, b^3 is comparable to (z-rho)^(3/4), and at infinity to z^3.
Consequently s(2) is finite and strictly less than the finite escape time.
For every fixed finite z the polynomial ODE has a holomorphic flow on a
full neighborhood of q0 through s(z). Its Jacobian determinant is1. This
is local ODE existence along a finite compact trajectory, not completeness
of a global deformation of the real exterior.

For the proposed actual-field use, assume ONLY within this test that
closure(D) is strictly inside K and the two actual far fields agree.
Then q0 is an interior point of the actual fluid G_D, and u_D=u_K near
the exterior side of Gamma_K, hence u_D=0 on Gamma_K. Real tangent coordinate
deformations of the same actual u_D are legitimate locally. A smooth
reference cutoff can be1 near q0/K and0 near D and infinity; it is evaluated
at the real reference point, not at a complex argument. The question is
whether continuing that coordinate family to the complex flow(T3) gives a
uniform elliptic/Fredholm inverse for the SAME actual problem. We test its
full principal part before claiming any such inverse.

## 2. Full variational system, including the transverse column

In (x,eta,zeta) order write the differential of Phi_s at q0 as

                   [ A  C  B ]
    J_c(s) =        [ 0  1  0 ],       A E-B D=1.
                   [ D  F  E ]

All six entries are real on this trajectory. With primes denoting s
derivatives, the variational equations are

    A'=3 zeta^2 D,       D'=(4+24z^2)A,
    B'=3 zeta^2 E,       E'=(4+24z^2)B,
    C'=3 zeta^2 F-2,     F'=(4+24z^2)C,                        (T4)

with A(0)=E(0)=1 and the other four entries initially0. In particular
C<0 and F<0 for s>0, by the cooperative system with its negative forcing.
The time-flow variation gives

    B=4b^3/n0,               E=n/n0.                          (T5)

Differentiating P(Phi_s(q))=P(q) in the initial eta direction, or using
(T4), gives the additional exact identity

    E C-B F=-2b/n0.                                          (T6)

Define U=B-C>0 and W=E-F>0. Equations(T5)-(T6) imply

    U>=B=4b^3/n0,
    n U-4b^3 W=2b,
    W=(n U-2b)/(4b^3).                                      (T7)

These identities use the FULL transverse variation C,F. Setting that
variation to zero would change the conclusion and the operator.

In the original real reference coordinates X, the full complex Jacobian is

    J = [ A       B+C             i(C-B)          ]
        [ D/2     (1+E+F)/2       i(1+F-E)/2      ]
        [ iD/2    i(E+F-1)/2      (1+E-F)/2       ].           (T8)

It has determinant1. In particular its third column is

    (-i U, i(1-W)/2, (1+W)/2)^T,

whose COMPLEX BILINEAR square is

    beta=W-U^2.                                              (T9)

## 3. Principal symbol and an explicit real characteristic covector

For a pulled-back function f=u composed with Phi_s, the principal matrix
of the full operator L_s is

    g=J^(-1)J^(-T),        det g=1.                           (T10)

The mass and all lower-order Jacobian terms remain in L_s but cannot
restore ellipticity if its principal symbol vanishes. The matrix entries
g11,g12,g22,g33 are real, and g13,g23 are purely imaginary, by(T8).
The first inverse row in (x,eta,zeta) coordinates is
(E, -(EC-BF), -B). Therefore

    g11=E^2+4B(EC-BF)
       =(n^2-32b^4)/n0^2=chi(Y)/n0^2>0.                     (T11)

This is the same noncharacteristic normal coefficient as before. However
the cofactor identity applied to(T10) yields

    g11*g22-g12^2=(g^(-1))33=(J^T J)33=beta.                (T12)

At z=2, b^4=19/2, n=36, chi=992. The elementary exact bounds b^3>5
and n0<4 give U>5 by(T7). The first bound follows from
(19/2)^3=6859/8>625=5^4. For the second, rho<4/5 and sqrt(5)<9/4 give
n0<18/5<4. Also (T7) gives

    W < n U/(4b^3) < (9/5) U.

Hence at this finite point on the SAME escape curve,

    beta < U(9/5-U) < -16.                                  (T13)

Since g11>0, the full three-variable symbol is zero at either nonzero REAL
covector

    xi=( (-g12+sqrt(-beta))/g11, 1, 0 ),
    or xi=( (-g12-sqrt(-beta))/g11, 1, 0 ).                    (T14)

Indeed g11 xi1^2+2g12 xi1+g22=0 and xi3=0. This is not a scalar-curve
restriction of L: all three flow variations were used to compute its
inverse principal matrix. The same real covectors annihilate the conjugate
principal form. Initially beta=1. Thus a degeneracy occurs already at some
finite s<=s(2), despite det J=1 and the strictly positive target chi.
No numerical flow integration, root optimization or geometry search is used.

## 4. Consequence for the proposed actual-source inverse method

The loss is more than absence of a convenient positive real-part estimate.
At s(2) it rules out the local elliptic estimate in ordinary real Sobolev
spaces, even with the additional reference zero-wall constraint retained.

Fix a real covector xi from(T14) and a nonzero smooth compactly supported
cutoff a in a small unit ball. Let epsilon tend to0, h=epsilon^2, and take

    w_epsilon(X)=h^2 epsilon^(-3/2)
       a((X-q0-2epsilon e1)/epsilon)
       exp(i xi.(X-q0)/h).                                  (T15)

Choose the fixed cutoff support radius less than1/2. For small epsilon the
support lies in G_D and on the exterior side of Gamma_K: x>rho implies
P>0 for real X. It is disjoint from D, K's boundary and any outer boundary.
Thus these test functions satisfy zero traces on BOTH original walls and
any homogeneous radiation boundary condition at a remote truncation.

After division by a bounded positive normalization factor,

    ||w_epsilon||H2=1,
    ||w_epsilon||H1=O(h),
    ||L_s(2) w_epsilon||L2=O(epsilon).                       (T16)

To verify the last estimate, the leading h^-2 term has its symbol zero at
q0 and differs by O(epsilon) on the support. Derivatives of the cutoff give
relative bounds h/epsilon=epsilon and h^2/epsilon^2=epsilon^2; all
first- and zeroth-order terms are O(h) or smaller. Coefficients are smooth
on the full local flow neighborhood, so every constant here is finite for
this fixed local construction. No unknown actual density norm is used.

It follows that no estimate

    ||w||H2 <= C(||L_s(2)w||L2+||w||H1)                      (T17)

can hold on these compactly supported tests. In particular, if a global
smooth nonsingular cutoff deformation extending this exact local flow
exists at s(2), its usual bounded-domain H2-to-L2 realization with inner
Dirichlet and exact exterior radiation boundary conditions is not Fredholm.
A Fredholm realization would imply(T17) by its finite-dimensional kernel,
closed range and compact H2-to-H1 embedding. Equivalently, (T15) is a weakly
zero H2 singular sequence. If the global map fails earlier, the proposed
coordinate construction has already stopped for that separate reason.

This argument still applies if the realization additionally restricts its
domain to functions zero on Gamma_K: the tests(T15) have support strictly
on one side and already meet that constraint. It does not construct a
nonzero homogeneous outgoing solution or a resonant actual right-hand side.

Here s in(T3)-(T17) is the flow-time parameter, also denoted sigma in the
statement, not the second source coordinate in partA. The endpoint is
TARGET x=z=2, where b^4=19/2 and zeta=2b. Coordinator036 instead tests
zeta=2, which has x^2=(sqrt(13)-1)/2; eta remains0 in both. That separate
calculation and its certificate are not premises of(T13).

For clarity the Fredholm assertion in partC has an explicit domain. Let
Omega_R=B_R minus closure(D), with K inside B_R and a real obstacle-free
outer collar. If a global smooth cutoff deformation with invertible complex
Jacobian extends the specified local flow at sigma(2) and is the identity
near D and S_R, its pulled-back differential operator has smooth bounded
coefficients on this bounded domain. Let X be the closed H2 subspace with
zero Dirichlet trace on Gamma_D and (partial_r-T_kappa)w=0 on S_R, where
T_kappa is the genuine outgoing spherical DtN from Appendix F. Its higher
Sobolev trace action follows directly from the same diagonal O(l) formula.
One may further intersect X with the closed subspace of zero trace on
Gamma_K. In either domain, all w_epsilon in(T15) belong to X.

Every derivative through order2 of w_epsilon has bounded L2 norm and
support shrinking to q0, while its H1 norm tends0. Thus w_epsilon converges
weakly to0 in H2: pair each derivative against an arbitrary fixed L2
function and use absolute continuity of its squared integral on the
shrinking support. If A=L_(sigma(2)):X->L2 were Fredholm, its finite kernel
would have a bounded orthogonal projection Pi and its closed range would
give ||(I-Pi)w||H2<=C||Aw||L2. Weak convergence implies Pi w_epsilon->0
strongly, while(T16) makes the right side tend0, contradicting norm1.
This proves non-Fredholmness directly, including the optional second-wall
trace constraint; it is not an appeal to a general analytic-family theorem.

No solution of the homogeneous actual problem is constructed by this
sequence. Its members are test functions for the inverse estimate, not
physical scattered fields or arbitrary replacements for the actual trace.
If a global deformation fails to exist before sigma(2), this particular
coordinate route stops for that independent reason. A special actual
right-hand side may still admit continuation beyond the loss of a bounded
inverse on the full Sobolev space. No other contour or function space is
excluded by this local calculation.

# Combined conclusion and exact remaining arrow

PartsA-C prove the three assertions in the statement. Their conclusions
are respectively: a concrete later closed-rim step is false; the quartic
commutator ladder has a nonzero actual full-wall defect; and one specified
complete flow cannot provide an everywhere-elliptic ordinary-Sobolev
pullback route to its escape tail. The first part is not an actual source
realization, the second retains the original field and its full Green
pairing, and the third does not imply failure of that field's continuation.

No old tangency application, finite-kernel interface or confocal preservation
is counted anew. Correctness, novelty and terminal CB contribution remain
separate. No analytic D, free actual density, ignored wall, scalar-to-full
germ inference, untracked period or all-Q continuation enters this proof.
The same original plane, all source terms and all modes have been retained.

First open arrow for T_Q1: the actual full zero-wall germ after the paid
first source contact -> a paid later source-cycle/branch law with its own
original-plane-wave far estimate. Hidden starts are also unresolved.
Neither a local verdict nor this packet closes the activation. T_Q1 and
general CB remain UNRESOLVED.

# Reproduction and exact predecessor proof

PartA's rational inequalities are displayed and additionally checked by
the preserved BigInteger version2 script and its original15-pass log.
The failed original script and alias-error record remain unchanged. The
old record's mention of an empty output is retained there; no such file was
located in the current workspace inventory, as recorded separately in
FAILURE_PROVENANCE_NOTE_006.md. No replacement empty file is manufactured.
PartsB/C use exact differentiation and analytic estimates, with no floating
scattering, geometry search or interval scan. This assembly script is only
text preparation. The complete carrying Appendix F follows verbatim, apart
from newline normalization; its entire original file is independently bound
by bytes and SHA256. The subsequent confocal sections of that file are not
used. No native response or previous correct label substitutes for this proof.

# Appendix F: actual outgoing foundation (complete frozen text)

## 2. Actual analytic dependence for a fixed smooth obstacle

Here are the outgoing and variational foundations needed for differentiating the ACTUAL fields. Let R enclose the closure of a fixed obstacle D with positive distance, set X=B_R minus closure(D), and let V be the H1(X) functions with zero trace on the whole inner boundary. For the empty obstacle use V=H1(B_R). Smooth boundary charts and the one-dimensional trace inequality give the bounded trace V->H^(1/2)(S_R). Compactness H1(X)->L2(X) follows by a finite smooth-chart extension to a fixed cube and truncating the cube Fourier modes: the squared high-frequency L2 norm is bounded by M^-2 times the H1 norm squared. The same Fourier construction on the sphere gives its trace spaces. A local extension is obtained by flattening a boundary graph, reflecting across the flat face and multiplying by a finite partition of unity; bounded first chart derivatives preserve H1. Thus these compactness assertions do not assume compactness of a family of moving geometries.

The nonnegative reference form
 a_0(v,v)=integral_X |grad v|^2+sum_lm (l+1)/R |gamma v_lm|^2
is equivalent to the H1(X) norm. For its lower bound, otherwise normalized v_n would have gradients and outer traces tending0. Compactness gives an L2 limit constant on X and with zero outer trace, hence zero, a contradiction. X is connected: a path in the connected full exterior can have its excursions outside B_R replaced by arcs in the obstacle-free spherical collar. The usual upper trace bound gives the other inequality. This also covers the empty obstacle.

For completeness the full radial outgoing operator, including low modes, is as follows. For l>=0,
 h_l(z)=exp(iz) sum_{j=0}^l i^(j-l-1)(l+j)!/[2^j j!(l-j)!] z^(-j-1).
It is obtained by substituting an outgoing finite inverse-power ansatz into
 h''+2h'/z+[1-l(l+1)/z^2]h=0;
the leading coefficient is (-i)^(l+1), and the recursion fixes every coefficient. Equivalently
 h_l(z)=-i(2l-1)!! z^(-l-1)exp(iz) B_l(z),
 B_l(z)=sum_{m=0}^l (-iz)^m/m! product_{h=0}^{m-1} 2(l-h)/(2l-h),
where (-1)!!=1 and B_0=1. For a fixed complex disk |z|<=M the products are in[0,1]. Their difference from1 is at most m(m-1)/(2l) for m<=l, by 1-product(1-a_h)<=sum a_h and 2l-h>=l. For m>l the missing coefficient is bounded by m^2/l. Summing m^2 M^m/m! shows
 B_l(z)=exp(-iz)+O_M(1/l).
Cauchy's integral formula on the disk of radius M+1 gives this estimate for every fixed number of derivatives on |z|<=M as well. In particular B_l'/B_l=-i+O_M(1/l) for all sufficiently large l.

For positive real lambda the outgoing h_l(lambda R) never vanishes. One can either use the positive amplitude identity proved in section5 or the following Wronskian: the real and imaginary parts j_l,y_l have j_l y_l'-j_l' y_l=1/z^2, fixed from l=0 and preserved by the radial recursion. Consequently they cannot vanish together. Near any fixed k>0, finitely many low denominators therefore remain nonzero on a common complex neighborhood, while the preceding B_l estimate handles every higher mode. The exterior outgoing DtN is the analytic diagonal operator
 T_lambda,l=lambda h_l'(lambda R)/h_l(lambda R)
     =-(l+1)/R+lambda[i+B_l'(lambda R)/B_l(lambda R)].
It is bounded H^(1/2)->H^(-1/2), analytic in that operator norm near k, and T_lambda-T_0 has entries O(1/l) at large l. It is compact between these trace spaces, because its tail operator norm is bounded by a constant times (l+1)^-2. No small-frequency assumption is made.

The form on V
 a_lambda(v,w)=integral_X(grad v dot grad conjugate(w)-lambda^2 v conjugate(w))
                  -<T_lambda gamma v,gamma w>
is an analytic compact perturbation of the coercive form a_0. Identifying V with its dual by a_0, this is I plus a compact operator. The elementary Fredholm alternative for such an operator follows, for example, by contradiction on the orthogonal complement of its finite-dimensional kernel: an approximate null sequence has a convergent subsequence because its compact image converges; its range is closed, and applying the same fact to its adjoint gives the range orthogonal complement. Finite-rank approximation gives index zero, stable under norm-small changes from I plus finite-rank operators.

At real k the kernel is zero. Extend a homogeneous solution by its full outgoing harmonic series outside S_R. Its imaginary Green identity on X gives Im<T_k gamma v,gamma v>=0, whereas
 Im T_k,l=1/[k R^2 |h_l(kR)|^2]>0.
Every outer trace coefficient is therefore zero; the solution is zero in the collar and then in the connected exterior. Unique continuation here follows from interior analyticity of the constant-coefficient Helmholtz equation: exp(kt)v(x) is harmonic in one extra real variable, and harmonic mean-value derivative estimates imply analyticity. Thus a_k is invertible. The inverse near k is analytic by the ordinary Neumann series for a_k^-1(a_lambda-a_k), not by a hypothetical uniform global resolvent bound.

The total solution is precisely the solution in V to
 a_lambda(U_lambda,w)=<partial_r p_lambda-T_lambda p_lambda,gamma w>.
It is analytic in H1(X), has zero whole inner trace, and U_lambda-p_lambda satisfies the exact outgoing boundary relation on S_R. Smoothness up to the fixed inner boundary, and analytic dependence in each fixed Sobolev order locally there, follow by local elliptic estimates. To spell out the needed mechanism: in flattened smooth charts the Dirichlet trace is homogeneous; testing tangential difference quotients of a cutoff solution gives one extra tangential derivative and the elliptic equation gives the second normal derivative. Iteration, with the fixed chart coefficients and parameter in a compact neighborhood, bounds H^(m+2) on smaller charts by the H^m forcing and H1 solution. Interior charts use the same cutoff Fourier estimate. Apply these estimates also to each parameter-difference equation, or to the analytic H1 Cauchy integral, to obtain the asserted derivative convergence. No chart degeneration or moving-boundary estimate is being claimed.

All harmonic series used here are the genuine outgoing fields. The reciprocal of h_l(lambda R) decays factorially at fixed R, uniformly near real k, by the B_l bound. Hence a trace in H^(1/2) gives an absolutely convergent far-field series with every angular derivative; the finite outgoing radial polynomials give the asymptotic expansion and its derivatives. Equivalently the same expansion follows by Green representation with smooth Cauchy data on a larger sphere. This proves that F_D(lambda) is analytic into C^m(S^2) for every fixed m, and in particular L2. It also proves the Rellich implication used below: an outgoing field with zero full far field has all its harmonic coefficients zero outside a sphere, and then is zero in its connected domain.
