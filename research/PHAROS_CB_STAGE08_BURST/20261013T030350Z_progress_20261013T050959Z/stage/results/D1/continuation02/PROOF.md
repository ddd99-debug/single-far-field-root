# D1 continuation02 — fixed-source resolvent derivative and spectral residue

AUTHOR / UNVERIFIED completed derivation. Same Stage08, original D1 helper
home and quota override. No native submission, descendants, mathematical
computation, or new physical incident data. Earlier bodies are preserved.

## First actual formulas

Fix one original own exterior G_j and its actual filled source
f_j=1_(O_j) U_j, extended by zero into G_j minus O_j. Write
M_j=||f_j||^2 and a=k^2. The source and its coefficient-one plane
p=exp(ik d.x) remain FIXED as the mathematical parameter varies.
Let A_j be the nonnegative self-adjoint Dirichlet Laplacian on the whole
G_j. For z outside [0,infinity), set

    Z_j(z)=(A_j-z)^(-1) f_j,
    Sigma_j(z)=(f_j,Z_j(z))
              =integral_[0,infinity) dmu_j(t)/(t-z).

The inner product is conjugate-linear in the first entry. The complete
filled-shell eigencondition gives f_j in H_0^1(G_j) and the two exact
moments

    integral dmu_j=M_j,
    integral t dmu_j=||grad f_j||^2=a M_j.

For wave parameter kappa=i tau, tau>0, put s=tau^2. Then

    Sigma_j(-s)>M_j/(a+s),
    Sigma_j'(-s)=||Z_j(-s)||^2> M_j/(a+s)^2

when M_j>0. The exact first comparison residue is

    Sigma_j(-s)-M_j/(a+s)
      =1/(a+s)^2 integral (t-a)^2/(t+s) dmu_j(t).       (I)

In the upper ENERGY half-plane the derivative is instead

    Sigma_j'(z)=(Z_j(conjugate(z)),Z_j(z)),
    Im Sigma_j(z)/(Im z)=||Z_j(z)||^2.                 (II)

Thus the derivative is not the positive norm in (II) off the negative
real energy axis. At the original real frequency the outgoing limit has

    Im Sigma_j(a+i0)=k/(16 pi^2) ||B_j||^2,
    M_j=B_j(d)-i k/(8 pi^2) integral B_j conjugate(F_j).(III)

B_j is the far field of the NEW forced test at k; (III) retains the
original unit-plane term. Equality of F_1 and F_2 does not identify B_1
and B_2. The complete derivation and resonance audit follow. Every new
assertion remains author-unverified.

## 1. Fixed source, operators, and exact inherited scope

Use the fixed original problem and FF4 convention. For each own exterior
G_j set O_j=G_j minus closure(E), where E is the unbounded common
exterior. Accepted fact 4cd51a75ed22d09d, statement part 1 and proof
Section 1, gives u_j=U_j|O_j in H_0^1(O_j), nonzero for nonempty O_j,
and A_(O_j)u_j=a u_j. Every bounded hidden fluid component is included.
No boundary regularity of O_j or finite number of its components is
assumed. Zero extension therefore gives

    f_j in H_0^1(G_j),
    ||f_j||^2=M_j,  ||grad f_j||^2=a M_j.              (1.1)

The zero extension is justified by extending approximating functions
in C_c^infinity(O_j); their H^1 limits give (1.1) on G_j. It is NOT an
assertion that f_j belongs to Dom(A_j). The latter distinction is
essential at the new interface.

The nonnegative self-adjoint A_j is the operator associated with the
closed form integral_Gj |grad v|^2 on H_0^1(G_j). Let R_j(z)=(A_j-z)^-1.
For z outside [0,infinity) choose kappa=sqrt(z) with Im kappa>0. This
branch is positive on the upper boundary of the positive real axis.
For this section and Sections 2--5, j can be either side of any original
pair. Empty O_j gives identically zero formulas. We often omit j.

The actual source is always

    f=1_O (p-S_k q),  p=exp(ik d.x).                  (1.2)

Neither p nor q nor O changes with z. No derivative of measured
scattering data with respect to physical frequency is supplied or used.

The spectral theorem for this nonnegative self-adjoint operator gives
the finite positive measure mu(J)=(f,1_J(A)f). Its mass and first moment
are (1.1). Exact standard reference: G. Teschl, Mathematical Methods in
Quantum Mechanics, second edition, Theorem 3.6 and (3.42)--(3.53),
printed pp.107--109, and the closed-form representation Theorem 2.14,
printed p.81. These yield the
resolvent representation and form-domain moment under exactly the
self-adjointness and H_0^1 hypotheses just verified.

## 2. Whole inner-wall response and regular outgoing boundary values

For compact L2 f let R_free(z)f=Phi_kappa*f, with f zero extended
through the material and Phi_kappa(x)=exp(i kappa|x|)/(4pi|x|). On the
COMPLETE original wall let P_G(kappa) be the decaying/outgoing exterior
Dirichlet solution map. Then

    Z(z)=R_free(z)f-P_G(kappa)[gamma_G R_free(z)f].     (2.1)

Thus (A-z)Z=f and Z=0 on all Gamma. For Im kappa>0 this coincides with
the Hilbert-space resolvent by its uniqueness. At any real ell>0 it
has the outgoing continuation Z_+(ell^2); call its FF4 far field
B_f(ell,omega). In particular B=B_f(k,.) is the previous actual test.

Here is a local parameter argument which does not exclude any interior
Dirichlet eigenvalue. Fix a positive real ell. The full combined-layer
trace operator for DL_kappa-i eta SL_kappa, with one FIXED real
eta>0, is invertible at kappa=ell on H^(1/2)(Gamma). The relevant
standard input is Chandler-Wilde--Graham--Langdon--Spence (2012),
Theorem 2.27, printed p.126, with s=0 and Re eta nonzero; Corollary
2.28(i), p.127, supplies the exterior solution. Complete smooth compact
boundaries and connected own exterior satisfy its Lipschitz assumptions.
The jump operators and potentials are holomorphic in kappa near ell:
their differentiated kernel differences have the usual weaker diagonal
singularities, and the exponential series converges in the indicated
bounded-operator norms on a compact smooth wall. The inverse is then
holomorphic by a Neumann series about its invertible value at ell.
Free volume convolution is also holomorphic from compact L2 to local
H2. Equation (2.1), local elliptic regularity and the full far-field
formula show that Z, its wall traces and B_f continue holomorphically
near ell. Sigma_+ below denotes this upper-boundary continuation, which
need not equal the physical lower-half-plane Hilbert resolvent.
This is local continuation of a MATHEMATICAL forced response.
It does not continue the original measured F in frequency.

An equivalent full-source display, with nu out of the material, is

    b_f(kappa)=partial_nu R_free(z)f
                   -Lambda_G(kappa) gamma_G R_free(z)f,
    Z(z)=R_free(z)f-SL_kappa b_f(kappa) in G,
    SL_kappa b_f(kappa)=R_free(z)f throughout D.       (2.2)

The last equation follows by zero filling Z into D: its distributional
(Delta+z)-source is -f+b_f delta_Gamma. It is a full interior Cauchy
row, not just an invertible single-layer-trace assertion. All induced
inner-wall response and all original material resonances are retained.

In particular Sigma(z)=(f,Z(z)) has a finite, locally analytic outgoing
continuation Sigma_+(t) for every t>0. Complete Green on G gives

    Im Sigma_+(ell^2)=ell/(16pi^2) ||B_f(ell,.)||^2.   (2.3)

The sign follows from (Delta+ell^2)Z=-f and the outward radiation
flux; the full wall term is zero because Z has zero full trace.

## 3. Complete imaginary-axis representation and its genuine sign

Spectral calculus gives, with no omitted spectral part,

    Sigma(z)=integral dmu(t)/(t-z),
    Sigma'(z)=integral dmu(t)/(t-z)^2,
    Im Sigma(z)=Im(z) integral dmu(t)/|t-z|^2.         (3.1)

The last integral equals ||Z(z)||^2, whereas
Sigma'(z)=(Z(conjugate z),Z(z)). This distinction already prevents
identifying the complex-parameter derivative with positive work.

Stieltjes inversion and the regular boundary values in Section 2 give
mu a smooth density on each compact subinterval of (0,infinity):

    rho(t)=1/pi Im Sigma_+(t)
          =sqrt(t)/(16pi^3)||B_f(sqrt(t),.)||^2.       (3.2)

There is no omitted atom at zero: a vector in ker A has zero gradient
by the form identity and hence vanishes in L2(G). Nonnegativity excludes
negative spectral mass. Local inversion covers all positive energies,
so (3.2) accounts for the entire measure. All geometric resonances are
encoded in this full response, rather than removed by an interior
nonresonance assumption.

Consequently the complete positive imaginary WAVENUMBER formula is

    Sigma(-tau^2)
      =1/(8pi^3) integral_0^infinity
            ell^2 ||B_f(ell,.)||^2/(ell^2+tau^2) dell,
    Sigma'(-tau^2)
      =1/(8pi^3) integral_0^infinity
            ell^2 ||B_f(ell,.)||^2/(ell^2+tau^2)^2 dell. (3.3)

These integrals involve test responses to ONE frozen forcing (1.2),
not incident data at new frequencies. Their two exact sum rules are

    1/(8pi^3) integral ell^2||B_f(ell)||^2 dell=M,
    1/(8pi^3) integral ell^4||B_f(ell)||^2 dell=aM.     (3.4)

No second spectral moment is asserted: f need not lie in Dom(A).
For completeness, if 'imaginary axis' means the ENERGY parameter
z=i eta instead, the exact two components are

    Re Sigma(i eta)=integral t/(t^2+eta^2) dmu(t),
    Im Sigma(i eta)=eta integral 1/(t^2+eta^2) dmu(t).  (3.5)

Both are positive for nonzero f. They are distinct from (3.3).

Put s=tau^2. Applying the elementary identity

    1/(t+s)=1/(a+s)-(t-a)/(a+s)^2
                      +(t-a)^2/[(a+s)^2(t+s)]

and using the two moments gives the exact positive residue

    D(s):=Sigma(-s)-M/(a+s)
        =1/(a+s)^2 integral (t-a)^2/(t+s) dmu(t).     (3.6)

The integral is finite by the first moment. It is strictly positive
when M>0: equality would put all mu at a, so Af=af; such a compactly
supported Helmholtz solution on the connected G vanishes by unique
continuation. More generally D is completely monotone in s>0.
Indeed the right side is an integral of products of (a+s)^-2 and
(t+s)^-1, whose alternating derivatives are positive; differentiating
under the integral on compact s intervals is dominated by the first
moment. In particular

    Sigma(-s)>M/(a+s),
    Sigma'(-s)>M/(a+s)^2,
    -(1/(2tau)) d_tau Sigma(-tau^2)=||Z(-tau^2)||^2.   (3.7)

These are genuine sign comparisons, but only on negative real energy.
They are not upper bounds on B_f(k,d).

The fixed plane is present before every spectral pairing. With
f_p=1_O p and f_q=1_O S_k q, the exact expansion is

    Sigma(z)=(f_p,R(z)f_p)-(f_p,R(z)f_q)
                   -(f_q,R(z)f_p)+(f_q,R(z)f_q).      (3.8)

At z=-s the middle terms combine to minus twice a real part. Off that
axis they are separate terms; replacing them by a positive quadratic
or discarding them loses the original source.

## 4. Fixed-plane Abel pole, from the imaginary axis to the real k

For Im kappa>0 the full integral

    I(z)=integral_G conjugate(U(x)) Z(z,x) dx

is absolutely convergent at infinity. Apply Green to the FIXED physical
U, satisfying (-Delta-a)U=0 in the differential sense, and Z,
satisfying (A-z)Z=f. U is not placed in the Hilbert operator domain.
Both full original
wall traces vanish. Exponential decay removes the infinity flux.
Since (U,f)=M, the exact result is

    M+(z-a)I(z)=0,  I(z)=M/(a-z).                    (4.1)

This identity uses the original U=p+s_k, not a new U_kappa. At
kappa with Im kappa>0 it may also be differentiated, since the
exponential tail dominates the additional polynomial factor. Thus

    integral_G conjugate(U) partial_z Z(z)=M/(a-z)^2. (4.1a)

At z=a+i epsilon its right-hand side is -M/epsilon^2, despite its
positive value at z=-s. The derivative's full plane pairing is retained.
At kappa=k+i eta, eta down to zero, the separate tail limits are

    lim (a-z) integral_G conjugate(p)Z(z)=B(d),
    lim (a-z) integral_G conjugate(s_k)Z(z)
              =-i k/(8pi^2) integral_S2 B conjugate(F). (4.2)

One can verify the limits explicitly. Outside a fixed sphere,
Z=e^(i kappa R)B_f(kappa,omega)/(4pi R)+O(e^(-eta R)/R^2),
uniformly with angular derivatives near k. The angular stationary
phase formula for the plane is

    integral_S2 e^(-ikR d.omega)b(omega)domega
       =2pi/(ikR)[e^(ikR)b(-d)-e^(-ikR)b(d)]+O(R^-2).

Only e^(i(kappa-k)R) has a pole at kappa=k, with radial integral
i/(kappa-k). Multiplication by a-z=-(kappa-k)(kappa+k)
gives the first limit. The outgoing-scattered product gives
i integral B conjugate(F)/[16pi^2(kappa-k)], which gives the second.
All omitted terms have at most logarithmic Abel growth; multiplied by
a-z they tend to zero. Compact-region integrals stay bounded.
Thus the complete boundary limit of (4.1) is

    M=B(d)-2i gamma integral B conjugate(F),
    gamma=k/(16pi^2).                                 (4.3)

This independently reconstructs the original forward-plane fee. In
particular B cannot vanish when M>0, so

    E_f:=Im Sigma_+(a)=gamma||B||^2>0.                 (4.4)

The finite-multiplicity bounded-shell pole at a is not the
pole in (4.1): (4.1) is an infinite-volume pairing with the FIXED
non-L2 incident field. Confusing these would discard the plane term.

The same computation for either j gives (4.1)--(4.4) separately. No
step equates the two new source responses under F_1=F_2.

## 5. Real-axis derivative: the finite spectral residue, not a norm

Let z=a+i epsilon. The exact positive norm satisfies

    epsilon ||Z(a+i epsilon)||^2
             =Im Sigma(a+i epsilon) -> E_f>0.         (5.1)

Hence it diverges as E_f/epsilon. On the wave path kappa=k+i eta,
the equivalent leading coefficient is ||B||^2/(32pi^2 eta).
There is no finite positive norm to pass to the real frequency.

By contrast Sigma'_+(a) is finite, by Section 2. Its kernel is

    Re Sigma'(a+i epsilon)
       =integral [(t-a)^2-epsilon^2]
                    /[(t-a)^2+epsilon^2]^2 dmu(t).    (5.2)

The numerator changes sign across the spectral peak. Choose any
0<h<a. With rho smooth near [a-h,a+h], exact boundary values are

    Sigma_+(a)=PV integral dmu(t)/(t-a)+i pi rho(a),
    Sigma'_+(a)=F.p. integral dmu(t)/(t-a)^2+i pi rho'(a), (5.3)

where the real finite part is the fully convergent expression

    R_h=integral_|t-a|>=h dmu(t)/(t-a)^2
       +integral_-h^h [rho(a+x)-rho(a)-x rho'(a)]/x^2 dx
       -2 rho(a)/h.                                   (5.4)

The pole subtraction is obtained by deleting |t-a|<epsilon and
subtracting 2rho(a)/epsilon before taking the limit. Differentiating
the local Cauchy transform yields (5.3); the measure away from the
interval contributes an ordinary holomorphic integral. Thus neither
the local curvature integral nor the final negative term can be
dropped. Formula (5.4), together with rho'(a), is the precise spectral
residue left by the proposed positive-derivative test.

A minimal check of the alleged moment-to-sign implication uses only
abstract scalar measures, not physical obstacles. The measure with
density M/(2h) on [a-h,a+h] has the required mass and mean a. Near a,
its outgoing Cauchy transform has real part

    M/(2h) log[(h-(t-a))/(h+(t-a))],

whose derivative at a is -M/h^2. The moment hypotheses therefore do
not imply a nonnegative real boundary derivative. Likewise a two-atom
measure with masses Mr/(l+r), Ml/(l+r) at a-l,a+r (0<l<a,r>0)
has those same moments and real value M(l-r)/(lr) at a, of either
sign. Adding a small positive multiple of the symmetric uniform
measure, while keeping total mass M, also makes rho(a)>0 without
changing either sign of that real value. These scalar checks refute
only a spectral-moment shortcut; they are not realizability claims,
wall constructions or counterpairs.

There is a field-level explanation of the lost norm. Differentiation
with respect to kappa gives

    partial_kappa Z(kappa^2)=2kappa R(kappa^2)^2 f,
    (A-kappa^2)partial_kappa Z=2kappa Z.

At the real k it has the leading asymptotic

    partial_kappa Z(k^2,Romega)
            =i e^(ikR)B(omega)/(4pi)+O(R^-1).         (5.5)

This parameter derivative is not an ordinary FF4 outgoing field with
compact forcing. Its nondecaying leading term and noncompact forcing
must be included in any Green test. The next R^-1 coefficient also
contains the derivative of the next far-zone coefficient; no truncated
FF4 formula is asserted for it. Applying the old positive radiation
identity directly to this derivative would be invalid.

## 6. The N shell's exact original-source sheet and its Taylor residue

Now specialize to the original strictly nested pair D_- compactly
contained in D_+, with Omega=D_+ minus closure(D_-). Keep both full
walls. Let u=U_-|Omega, f=1_Omega u, M=||u||^2>0 and
r=partial_nu+ U_- on Gamma_+. Here r is the ORIGINAL outer-wall
normal source (also that of U_+); it is not the induced b_f in (2.2).

In the form dual H^(-1)(G_-), direct integration by parts gives

    w:=(A_--a)f=r delta_Gamma+.                       (6.1)

The inner boundary term has the complete Dirichlet test trace zero.
On all R3 zero extension would instead give
(A-a)f=r delta_Gamma+ -q_- delta_Gamma-; the inner source has not
been removed physically, but is enforced by the operator A_-.

Let T(z)=R_-(z)w, interpreted weakly or via the entire inner-exterior
Dirichlet Green function. Then

    T(z)=f+(z-a)Z(z).                                 (6.2)

This follows by applying A_--z to both sides, so it requires neither
an interior inverse nor a truncation of a resonant eigenspace. Let
g(z)=Z(z)|Gamma_+. Green on the full shell gives

    (r,g(z))_Gamma+=M+(z-a)Sigma(z).                   (6.3)

Indeed (u,(A-z)Z)+(z-a)(u,Z)=M+(z-a)Sigma; the
boundary difference is (r,g), with inner trace zero. In particular

    (r,g_0)=M, (r,g_1)=Sigma_+(a),
    (r,g_2)=2Sigma'_+(a),
    g_m=partial_z^m g_+(a).                           (6.4)

The original sheet's scalar self-pairing is therefore

    Q(z):=integral_Gamma+ conjugate(r) T(z)|Gamma+
         =(z-a)M+(z-a)^2 Sigma(z)
         =integral (t-a)^2/(t-z) dmu(t).              (6.5)

The integral converges by the first moment; no finite second moment
is required. Its imaginary part is nonnegative in the upper energy
half-plane. On the imaginary wave axis Q(-s)=(a+s)^2D(s)>0.
At the physical boundary,

    Q_+(a)=0, Q'_+(a)=M,
    Q''_+(a)=2Sigma_+(a),  Im Q''_+(a)=2gamma||B||^2>0. (6.6)

Thus a positive boundary first derivative DOES survive for the
nonradiating sheet, but it gives precisely the already nonzero shell
mass. Its second-order spectral residue is the new forced response.
Outside D_+ equation (6.2) gives the exact far-field relation

    B_T(ell,.)=(ell^2-a)B_f(ell,.).                    (6.7)

The original sheet is nonradiating at k. Its first energy derivative
has far field B_f(k,.) nonzero, and
Im Q_+(t)=(t-a)^2 Im Sigma_+(t). No differentiation of a presumed
identity B_T(ell)=0 for all ell is allowed: only ell=k is a zero.

Equation (4.1) also splits on the ACTUAL nested geometry into

    integral_G+ conjugate(U_+) Z(z)=M/(a-z)-Sigma(z).  (6.8)

At z=-s this pairing is strictly negative, namely -D(s). At
z=a+i epsilon it has pole iM/epsilon and finite residue -Sigma_+(a).
Its derivative has pole M/(a-z)^2 and finite residue -Sigma'_+(a).
The full exterior response therefore pays exactly the term which
would be lost by substituting the bounded-shell inverse for A_-.

## 7. All shell resonances and the regular boundary operator left over

Here Omega has two disjoint smooth complete walls, but no assumption
on the multiplicity or location of its Dirichlet spectrum. Let
(psi_n,lambda_n) be a complete orthonormal Dirichlet eigenbasis on
ALL Omega. Write t_n=partial_nu+ psi_n on Gamma_+ and
c_n=(psi_n,u). Thus c_n=0 unless lambda_n=a. The exact coefficients
of Z(z)|Omega satisfy

    (lambda_n-z)(psi_n,Z(z))=c_n-(t_n,g(z)).          (7.1)

This is the full Green formula, not a nonresonant approximation. At
EVERY index with lambda_n=a its removable-pole condition is

    (t_n,g_0)=c_n,
    (psi_n,Z_+(a))=(t_n,g_1).                         (7.2)

All complementary coefficients at a are
-(t_n,g_0)/(lambda_n-a). They stay in the full solution; no convergence
of a differentiated boundary series is being presumed. The ordinary
L2 eigenexpansion of the actual H2 shell restriction is sufficient
for (7.1)--(7.2).

The following operator form makes the unused input concrete. Enumerate
ALL m eigenfunctions at a; let c=(c_1,...,c_m), and let T_b c=sum c_n t_n.
Thus r=T_b c, and T_b^*g=((t_n,g))_n. Let N_Omega(z) be the shell
Dirichlet-to-Neumann map on Gamma_+, imposing zero trace on the
complete Gamma_-, and let Lambda_+(z) be the full own-exterior DtN
map for D_+, using the same nu_+. Then near a

    N_Omega(z)=T_b T_b^*/(z-a)+N_reg(z),
    C(z)=N_reg(z)-Lambda_+(z).                        (7.3)

The finite-rank pole follows by writing a smooth extension of boundary
data and applying the full bounded Dirichlet resolvent; its residue
also follows from (7.1) for a homogeneous solution. The complement
resolvent is holomorphic in a neighborhood excluding the other
eigenvalues, while retaining every one of their contributions to
N_reg. There is no uniform gap assumption. At real a the finite part
N_reg(a) is self-adjoint under the trace/conormal duality, because
N_Omega(t) is so for nearby real t away from its poles and the pole
residue is self-adjoint.

The source solution inside the shell equals u/(a-z)+P_Omega(z)g;
outside it equals P_+(z)g. Matching the full normal derivative gives

    [T_b T_b^*+(z-a)C(z)]g(z)=r.                     (7.4)

This equation has ALL resonant and complementary rows. At orders
zero and one it gives

    T_b^*g_0=c,
    T_b T_b^*g_1+C(a)g_0=0.                          (7.5)

The first equality is exactly the full compatibility equations (7.2),
and the second is the first-order coefficient in (7.4). Thus no
topological assertion about shell components or injectivity of a
partial-wall trace map is needed for (7.5).

Pair the second equation in (7.5) against g_0. Using the first and
(6.4) yields the exact remaining boundary form

    Sigma_+(a)=-(g_0,C(a)g_0)_Gamma+,
    Re Sigma_+(a)=(g_0,[Re Lambda_+(a)-N_reg(a)]g_0),
    Im Sigma_+(a)=Im(g_0,Lambda_+(a)g_0)
                   =gamma||B||^2.                    (7.6)

Here Re Lambda=(Lambda+Lambda^*)/2. All trace pairings are understood
in H^(1/2)/H^(-1/2) duality; the present traces also allow the displayed
surface integrals. The shell pole's
positive residue T_b T_b^* does NOT give a sign for its regular
finite part N_reg(a). The inner wall remains in N_reg, and the
outer radiation remains in Lambda_+.

At second order (7.4) gives the equally exact derivative residue

    (1/2)T_b T_b^*g_2+C(a)g_1+C'(a)g_0=0,
    Sigma'_+(a)=-(g_0,C(a)g_1+C'(a)g_0).              (7.7)

Equations (7.6)--(7.7) are the boundary counterparts of the spectral
finite part (5.4). They are not positive norms. They identify the
actual complete gluing operator that a new comparison would have to
control, instead of leaving an unspecified 'resonance issue'.

## 8. What has been obtained and the exact first unpaid implication

The fixed-source positive-axis comparison is strict and completely
monotone, (3.6)--(3.7). The boundary-to-real-k limit retains both the
unit-plane pole and the common original F term, (4.2)--(4.3). The
spectral derivative has the finite signed residue (5.4); its positive
resolvent norm diverges as (5.1). In N the complete original-shell
eigencondition produces the sheet Taylor law (6.5)--(6.7), and the
full resonant/regular gluing rows are (7.4)--(7.7).

None of these formulas supplies a sign or an upper comparison for
the NEW forward test amplitude B_j(d) sufficient to contradict
the original matching pair. The original plane identity is the
compatibility row (r,g_0)=M, not an additional zero row. Positivity
of Im Sigma controls total test radiation, not the complex forward
value; its old Cauchy bound still retains B_j(d).

FIRST UNPAID IMPLICATION: use the original coefficient-one physical
source r=partial_nu+ U_+ and the complete equation (7.4) to bound its
actual solution g_0 (or the mixed derivative g_1) strongly enough
to constrain B_f(k,d) beyond (4.3). Neither the shell eigencondition,
the two spectral moments, nor Herglotz positivity supplies this step.

CONCRETE UNUSED NEXT INPUT: on the full affine compatibility space
T_b^*g_0=c, estimate the regular gluing form C(a)=N_reg(a)-Lambda_+(a)
with its complementary equation Q_b C(a)g_0=0, where Q_b is the
orthogonal projection off span{t_1,...,t_m}. A useful next assignment
would have to bound the actual cross term in (7.7) or the original
forward functional of P_+(a)g_0 from these BOTH rows, retaining the
physical source c and all of N_reg. Its numerical value or sign has
not been bounded here. This is a specified unused boundary input,
not a claim that an arbitrary inverse is stable.

General N/X/CB/SC remain OPEN. The result is a complete new test
calculation with a precise spectral and boundary obstruction, not
an accepted fact, an impossibility theorem for all sign methods, or
a physical counterexample. No submission or review of max2/34 occurred.
