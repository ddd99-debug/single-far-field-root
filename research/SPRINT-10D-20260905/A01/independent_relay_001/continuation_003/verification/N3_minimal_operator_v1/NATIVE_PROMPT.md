Run_id: 20260908T143815Z_1f5a956a3189. Statement: # An exact reciprocal-unitary pair with the minimal common distributional inputs

Fix k>0, d in S^2 and alpha=k/(2*pi). Put H=L^2(S^2,dS), with inner
product (h,v)=integral h*conjugate(v), linear in its first argument.
Let (Jh)(theta)=conjugate(h(-theta)), extended to distributions, and
let delta_d denote the Dirac distribution at d.

There exist two distinct operators F_1,F_2 on H with kernels K_1,K_2
and the following properties.

1. Each F_j is compact, normal and injective with dense range.
   Each K_j extends to an entire function on C^3 cross C^3 and obeys
   K_j(theta,eta)=K_j(-eta,-theta) for real unit vectors.
2. S_j=I+i*alpha*F_j is unitary and S_j^*=J*S_j*J. In particular
   F_j-F_j^*=i*alpha*F_j^*F_j=i*alpha*F_j*F_j^*.
3. The Hermitian real part Re F_j=(F_j+F_j^*)/2 is strictly negative:
   (Re F_j h,h)<0 for every nonzero h in H.
4. The prescribed d-columns agree and are nonzero:
   F_1 delta_d=F_2 delta_d=a!=0. Their (-d)-columns differ.
5. The common-input equality kernel on all distributions is exactly

       ker_(D'(S^2))(F_2-F_1)
           =span_C{delta_d, J*S_1*delta_d}
           =span_C{delta_d, delta_-d-i*alpha*Ja}.

   Consequently F_2-F_1 is injective on H: no nonzero L^2 incident
   density has the same response for both operators.

The construction is auxiliary. No F_j is asserted to be the scattering
operator of any sound-soft obstacle. It shows that the listed full
operator identities, kernel analyticity, injectivity, dense range and
negative real part do not force any additional common input beyond
the two distributional inputs required by reciprocity and unitarity.
The original physical uniqueness/counterexample problem is unresolved.
. Proof:
# Exact Cayley countertest with a two-dimensional distributional equality kernel

RH_MODE=RETHLAS_ONLY. Complete scoped construction; no native verifier
called by this helper. The earlier operator candidate remains frozen.
Every object below is auxiliary; obstacle realization is not asserted.

## Definitions and dependency boundary

Use the H, J, k, d and alpha conventions in statement.md. For a
distribution u and smooth test function v, write (u,v)=u(conjugate(v)).
Thus the pairing is linear in u and conjugate-linear in v. A smooth
kernel acts on distributions by the usual distributional pairing in
its second variable.

Let H_R={h in H:Jh=h}, a real Hilbert space. Its inner products are real,
and H=H_R+i*H_R. A J-real polynomial means a polynomial restricted to
the sphere that lies in H_R. We choose its ambient polynomial using
real coefficients on even monomials and imaginary coefficients on
odd monomials; such a representative satisfies J-reality identically.

The proof uses no partial inverse-scattering theorem. The operator
normalization is consistent with the physical convention
u^s(r*theta;eta)=exp(ikr)A(theta,eta)/r+O(r^-2), for which
S=I+i*k*F/(2*pi). The earlier source audit read the complete proofs of
the physical reciprocity/unitarity identities in David Colton,
Inverse Acoustic and Electromagnetic Scattering Theory, MSRI
Publications47 (2003), paper_id=Colton-MSRI-47-2003,
theorem_id=reciprocity(3-1), Lemma3.3, Theorem3.4 and its following
unitarity formula, arXiv id=not applicable. Those physical results are
motivation only: every operator identity used here is proved directly.

# lemma lem:polynomial-approximation

## statement

Spherical polynomials are dense in C-infinity(S^2) for its usual smooth
topology and in H. J-real spherical polynomials are correspondingly
dense in the J-real subspaces.

## proof

For N>=0 use the normalized polynomial kernel

    Q_N(theta,eta)=(N+1)/(4*pi)*((1+theta dot eta)/2)^N.

It is nonnegative on real unit vectors and its integral in eta equals
one, by direct integration of t=theta dot eta over [-1,1]. Outside any
fixed neighborhood of theta its mass tends uniformly to zero:
if |theta-eta|>=rho>0, the powered factor is at most
(1-rho^2/4)^N. Thus T_N h=integral Q_N h converges uniformly to h for
every continuous h, by uniform continuity. T_N h is a spherical
polynomial.

This rotationally invariant convolution commutes with all rotations
and their infinitesimal tangential derivatives. Applied to any word
of rotation vector fields acting on a smooth h, the same uniform
approximation proves convergence of that derivative. Rotation vector
fields span each tangent plane; local coordinate derivatives are
smooth combinations of them. A finite chart cover therefore proves
T_N h -> h in C-infinity. The real kernel also commutes with J, so
it preserves J-real functions. Smooth functions are dense in L^2,
as follows from ordinary smooth approximation in a finite chart
cover, and the uniform polynomial approximation proves H-density.
QED.

# lemma lem:entire-smoothing-cayley

## statement

Suppose A on H is self-adjoint, compact, injective, J-real (JAJ=A),
strictly negative in quadratic form, has norm less than one, and has
a kernel extending to an entire function of (z,w) in C^3 cross C^3.
Then

    R=(I-i*A)^(-1),  S=(I+i*A)R,  F=(S-I)/(i*alpha)=(2/alpha)A*R

have these properties: F is compact, normal and injective with dense
range, has an entire kernel, and Re F is strictly negative. S is
unitary and S^*=JSJ, so F has a reciprocal kernel and satisfies the
full optical operator identity in the final theorem. R extends to a
continuous automorphism of D'(S^2), with inverse I-i*A.

## proof

The norm-convergent Neumann series gives R on H and shows that it
commutes with A. Its adjoint is R^*=(I+i*A)^(-1). These resolvents
commute with each other. Direct multiplication gives S^*S=SS^*=I.
Since J is antilinear and JAJ=A, JRJ=R^*, and JSJ=S^*.

The operator F=(2/alpha)A*R is compact and commutes with its adjoint,
so it is normal. It and its adjoint are injective, since A is
injective and R,R^* are invertible. The orthogonal complement of
ran F is ker F^*={0}; hence the range is dense. Furthermore

    Re F=(2/alpha)*A*(I+A^2)^(-1)=(2/alpha)*R^* A R.

For h!=0 the vector Rh is nonzero, so the last quadratic form is
strictly negative. Expanding S^*S=SS^*=I gives

    F-F^*=i*alpha*F^*F=i*alpha*FF^*.

It remains to justify analyticity of the kernel and distributional
inverses; a bounded operator alone need not preserve analyticity.
The identity AR=A+i*ARA resolves that issue. Write K_A for the
entire kernel. The kernel of ARA is

    L(z,w)=integral_S2 K_A(z,t) [R(K_A(.,w))](t) dS_t.       (1)

Both K_A(z,.) and K_A(.,w) are entire H-valued functions. This follows
by uniform convergence of their local power series for t on the
compact real sphere. The bilinear map
(b,c) -> integral b(t)[Rc](t)dS_t is continuous on H cross H, with
absolute value at most ||b||*||R||*||c||. Inserting the two local
H-valued power series proves that (1) is jointly entire. Its
restriction to the real sphere is the kernel of ARA, by Fubini and
boundedness of R. Consequently AR=A+i*ARA and F have entire kernels.

Also R-I=i*A-ARA is smoothing and has an entire kernel. This formula
extends R to distributions. On H both products
(I-i*A)R and R(I-i*A) equal I. Their residuals on distributions are
smooth-kernel operators: compositions with R-I or A are well defined.
A smooth-kernel operator zero on all H has identically zero kernel,
so the same identities hold on distributions. This proves the
claimed automorphism.

Finally, from JSJ=S^* and anti-linearity one gets F^*=JFJ.
If K is the smooth kernel of F, the kernels of F^* and JFJ are
conjugate(K(eta,theta)) and conjugate(K(-theta,-eta)), respectively.
Their equality gives K(theta,eta)=K(-eta,-theta). QED.

# lemma lem:base-operator

## statement

Let Pi_l be the degree-l spherical-harmonic orthogonal projection.
Put epsilon_l=exp(-(l+1)^2) and

    A_1=-sum_(l>=0) epsilon_l*Pi_l,
    R_1=(I-i*A_1)^(-1),    f=R_1*delta_d.

Then A_1 meets the preceding lemma's assumptions. The distribution
f equals delta_d plus a smooth function, and Jf equals delta_-d plus
a smooth function. These two distributions are linearly independent.

## proof

The spherical harmonic spaces give an orthogonal decomposition of H:
polynomials decompose into finitely many spherical harmonics, and
their density follows from polynomial-approximation. A_1 is bounded,
self-adjoint, compact, injective and strictly negative, with norm
epsilon_0=exp(-1)<1/2. Each harmonic space is J-invariant, and the
eigenvalues are real, so JA_1J=A_1.

The projection addition formula is

    K_(Pi_l)(theta,eta)=(2*l+1)/(4*pi)*P_l(theta dot eta),

where P_l is the Legendre polynomial. Rotational invariance makes the
projection kernel a constant times the zonal degree-l harmonic P_l;
integrating its diagonal, whose trace is 2*l+1, fixes this constant.
Thus an entire extension of the A_1 kernel is

    -sum_(l>=0) epsilon_l*(2*l+1)/(4*pi)*P_l(z dot w).       (2)

For complex |s|<=M, M>=1, the Legendre recurrence implies
|P_l(s)|<=(2*M+1)^l by induction. The Gaussian epsilon_l therefore
makes (2) locally uniformly convergent on C^3 cross C^3; the sum is
entire. The preceding lemma gives the distributional resolvent and
shows R_1-I is smoothing. Thus f=delta_d+smooth. Applying J gives
Jf=delta_-d+smooth. Since the two Dirac singularities have distinct
supports, these distributions are independent. QED.

# lemma lem:two-annihilator-density

## statement

Let f be as above and let

    P_R={J-real spherical polynomials},
    lambda(p)=(f,p) for p in P_R,
    N_R={p in P_R:lambda(p)=0}.

Then N_R is dense in H_R. Its complexification N_C=N_R+i*N_R is
dense in the smooth subspace

    N={h in C-infinity(S^2):(f,h)=(Jf,h)=0}                (3)

for the C-infinity topology. There is a sequence of J-real
orthonormal spherical polynomials (phi_n) which is a complete
orthonormal basis of H and whose complex algebraic span is exactly
N_C.

## proof

Choose the normalized real zonal harmonic about d

    z_l(theta)=c_l*P_l(theta dot d),  c_l=sqrt((2*l+1)/(4*pi)).

For even e and odd o, the norm-one polynomials z_e and i*z_o are
J-real and orthogonal. Directly from the diagonal resolvent,

    lambda(z_e)=c_e/(1+i*epsilon_e),
    lambda(i*z_o)=-i*c_o/(1+i*epsilon_o).                 (4)

The second sign follows from the conjugate-linearity of the test
argument in (f,p). The real matrix of these two complex values has
determinant

    -c_e*c_o*(1+epsilon_e*epsilon_o)
      /((1+epsilon_e^2)*(1+epsilon_o^2)),                (5)

which is nonzero. For lambda(p)=u+i*v, the real coefficients solving
x*lambda(z_e)+y*lambda(i*z_o)=lambda(p) are

    x=(1+epsilon_e^2)/c_e * (u-epsilon_o*v)
                         /(1+epsilon_e*epsilon_o),
    y=-(1+epsilon_o^2)/c_o * (v+epsilon_e*u)
                          /(1+epsilon_e*epsilon_o).     (6)

Since epsilon_l<1/2, these satisfy
|x|<=2*|lambda(p)|/c_e and |y|<=2*|lambda(p)|/c_o.
Choose e,o tending to infinity. Then

    p-x*z_e-y*i*z_o belongs to N_R

and its distance to p is at most
2*|lambda(p)|*sqrt(c_e^(-2)+c_o^(-2)), which tends to zero.
Every J-real polynomial is therefore in the H-closure of N_R.
Polynomial-approximation proves density in H_R.

For the smooth topology, use instead the fixed choices e=0 and o=1
in (6). These define a continuous real-linear projection Pi from
the J-real smooth functions to ker lambda by
Pi p=p-x(p)*z_0-y(p)*i*z_1. It preserves polynomials and equals the
identity when lambda(p)=0. Here lambda extends continuously to smooth
functions since f is a distribution. Polynomial-approximation,
followed by Pi, proves that N_R is C-infinity dense in the J-real
smooth lambda-kernel.

For completeness, this is exactly the real form of (3).
For J-real p, (Jf,p)=conjugate((f,p)).
Every smooth complex h uniquely equals p+i*q with p,q J-real.
Then (f,h)=lambda(p)-i*lambda(q) and
(Jf,h)=conjugate(lambda(p))-i*conjugate(lambda(q)).
Both are zero if and only if lambda(p)=lambda(q)=0.
This proves the claimed complex smooth density.

Choose any usual J-real spherical harmonic basis, with real
harmonics in even degrees and i times real harmonics in odd degrees.
Enumerate it as psi_1,psi_2,..., choosing z_0 and i*z_1 among its
members. Apply the fixed projection Pi to each psi_j and perform
real Gram--Schmidt, discarding zero residuals. Every resulting phi_n
is a J-real polynomial in N_R. Gram--Schmidt preserves the algebraic
span of the input list, and that span is exactly N_R: every element
p of N_R is a finite real combination of the psi_j and equals Pi p.
The previously established H-density makes the resulting sequence
a complete orthonormal basis of H_R, and thus a complex orthonormal
basis of H. Its complex algebraic span is N_C. QED.

# lemma lem:negative-analytic-annihilator

## statement

There exists a strictly negative compact self-adjoint injective J-real
operator B on H, of norm at most 1/8 and with entire kernel, such that

    ker_(D'(S^2)) B=span_C{f,Jf}.                         (7)

## proof

Take the basis phi_n from two-annihilator-density and choose the
ambient polynomial representatives described in the definitions.
Write phi_n(z)=sum_gamma c_(n,gamma)*z^gamma, with finitely many terms.
For n>=1 define explicit positive constants

    C_n=1+sum_gamma |c_(n,gamma)|*n^|gamma|,
    beta_n=2^(-n-2)/C_n^2,

and define B phi_n=-beta_n*phi_n. Since beta_n>0 and beta_n<=2^(-n-2),
the complete orthonormal expansion proves compactness, self-adjointness,
injectivity, strict negativity and ||B||<=1/8. Its basis is J-real
and the eigenvalues are real, so JBJ=B.

Let phi_n^sharp(w) be the polynomial obtained by conjugating the
coefficients of phi_n, without conjugating w. Define

    K_B(z,w)=-sum_(n>=1) beta_n*phi_n(z)*phi_n^sharp(w).   (8)

For coordinatewise |z_j|,|w_j|<=r and n>=max(1,ceil(r)),
both polynomial magnitudes are at most C_n. The nth summand of (8)
is therefore at most 2^(-n-2). Its series converges uniformly on every
complex compact set, hence is entire and restricts to the B kernel.
Local uniform convergence on larger complex polydiscs also gives
convergence of all derivatives. Thus B acts continuously from
distributions to smooth functions.

For any distribution u, self-adjointness and the eigenfunction
identity give

    (Bu,phi_n)=(u,B phi_n)=-beta_n*(u,phi_n).             (9)

Consequently Bu=0 if and only if (u,phi_n)=0 for every n. For the
reverse implication, Bu is smooth and hence lies in H; its vanishing
coefficients in the complete H basis force Bu=0. The complex span
of the phi_n is C-infinity dense in N by the previous lemma.
Continuity of u therefore shows

    Bu=0 if and only if u annihilates N.

The two independent distributions f,Jf define a codimension-two
smooth subspace N. A distribution annihilating their joint kernel
is their complex linear combination. Explicitly, the map
h -> ((f,h),(Jf,h)) has rank two: its matrix on z_0,i*z_1 is
invertible by (5). Subtracting an appropriate combination of those
two test functions from any h places it in N. Evaluating u on this
decomposition expresses its functional as a fixed linear combination
of the f and Jf functionals. This proves (7). QED.

# lemma lem:exact-common-inputs

## statement

Set A_2=A_1+B. For j=1,2 define R_j,S_j,F_j by the Cayley formulas.
Then both F_j have all operator, analyticity and sign properties in
the final theorem, and their difference has distributional kernel

    ker_(D') (F_2-F_1)=span_C{delta_d, J*S_1*delta_d}.    (10)

Their common d-column a is nonzero and their (-d)-columns differ.
The difference is injective on H.

## proof

A_2 is compact, self-adjoint, J-real and strictly negative. It is
injective because its quadratic form is strictly negative away
from zero. It has an entire kernel and
||A_2||<=exp(-1)+1/8<1. Thus entire-smoothing-cayley applies to both
A_1 and A_2.

The resolvent identity, initially on H and then on distributions,
gives

    R_2-R_1=i*R_2*B*R_1,
    F_2-F_1=(2/alpha)*R_2*B*R_1.                        (11)

The extension is legitimate because R_j are distributional
automorphisms, B is smoothing, and the identities' smooth residual
kernels vanish already on H. Equation (7) gives

    ker_(D') (F_2-F_1)
      =(I-i*A_1) span_C{f,Jf}
      =span_C{delta_d, (I-i*A_1)Jf}.

Because JA_1J=A_1,

    Jf=(I+i*A_1)^(-1)*delta_-d.

Thus the second spanning vector equals
(I-i*A_1)(I+i*A_1)^(-1)*delta_-d=S_1^* delta_-d.
The identity JS_1J=S_1^* makes it J*S_1*delta_d, proving (10).

The first vector in (10) gives a common d-column a. The degree-zero
coefficient of F_1 delta_d is

    (2/alpha)*[-epsilon_0/(1+i*epsilon_0)]*c_0,

which is nonzero. Therefore a!=0. Also

    J*S_1*delta_d=delta_-d-i*alpha*Ja.                   (12)

The two singularities in delta_d and (12) occur at distinct points;
the correction term is smooth. Their span contains no nonzero H
vector. This proves the claimed H-injectivity. It also follows
directly from (11), since B is H-injective and R_j are H-invertible.

If delta_-d belonged to the span in (10), comparison of its Dirac
coefficients would force its representation to be exactly (12).
That would imply Ja=0, contrary to a!=0. Hence (11) does not kill
delta_-d, proving that the opposite columns differ.

A direct additional check uses f_-:=R_1 delta_-d. The resolvent
calculation gives

    f_- - Jf=2*i*A_1*(I+A_1^2)^(-1)*delta_-d.

This is a nonzero smooth function, as its degree-zero coefficient
is nonzero. B is injective on H and BJf=0, so B f_-!=0; (11) again
gives the opposite-column difference. QED.

## Scope, failure point and reproducibility

This construction does not assert a spatial sound-soft boundary
realization. It therefore is not a physical equal-data pair. It is
a complete countertest to an operator-only inference: the listed
identities, negative real part and analyticity cannot force any
additional common distributional incident input beyond the
reciprocity/unitarity two-cycle. In particular they cannot force
a nonzero common L^2 density.

The initial positive-operator seed was replaced by negative A_1 and B;
no sign obstruction is used to obtain the countertest. The key
topology distinction is essential: the constraint-polynomial span
is dense in L^2 but is codimension two in the smooth-test topology.
There is no contradiction between B being H-injective and killing
the two singular distributions f,Jf.

Every object is specified by exact formulas: the harmonic diagonal
epsilon_l, the fixed degree0/1 projection (6), real Gram--Schmidt of
the projected harmonic list, polynomial coefficient bounds C_n,
positive beta_n, and the Cayley transform. No finite numerical
truncation or tolerance is part of the proof. The summable bound in
(8) and the entire-kernel resolvent formula (1) give explicit
reconstruction and convergence control. The source audit and hostile
tests are separate artifacts; parent controls native verification.

The single first open physical arrow is: same-column equality plus
complete sound-soft obstacle realization excludes a distinct original
admissible obstacle. No assertion about this remaining implication
is made by the auxiliary construction.

# theorem thm:minimal-common-distributional-inputs

## statement

Fix k>0, d in S^2 and alpha=k/(2*pi). Put H=L^2(S^2,dS), with inner
product (h,v)=integral h*conjugate(v), linear in its first argument.
Let (Jh)(theta)=conjugate(h(-theta)), extended to distributions, and
let delta_d denote the Dirac distribution at d.

There exist two distinct operators F_1,F_2 on H with kernels K_1,K_2
and the following properties.

1. Each F_j is compact, normal and injective with dense range.
   Each K_j extends to an entire function on C^3 cross C^3 and obeys
   K_j(theta,eta)=K_j(-eta,-theta) for real unit vectors.
2. S_j=I+i*alpha*F_j is unitary and S_j^*=J*S_j*J. In particular
   F_j-F_j^*=i*alpha*F_j^*F_j=i*alpha*F_j*F_j^*.
3. The Hermitian real part Re F_j=(F_j+F_j^*)/2 is strictly negative:
   (Re F_j h,h)<0 for every nonzero h in H.
4. The prescribed d-columns agree and are nonzero:
   F_1 delta_d=F_2 delta_d=a!=0. Their (-d)-columns differ.
5. The common-input equality kernel on all distributions is exactly

       ker_(D'(S^2))(F_2-F_1)
           =span_C{delta_d, J*S_1*delta_d}
           =span_C{delta_d, delta_-d-i*alpha*Ja}.

   Consequently F_2-F_1 is injective on H: no nonzero L^2 incident
   density has the same response for both operators.

The construction is auxiliary. No F_j is asserted to be the scattering
operator of any sound-soft obstacle. It shows that the listed full
operator identities, kernel analyticity, injectivity, dense range and
negative real part do not force any additional common input beyond
the two distributional inputs required by reciprocity and unitarity.
The original physical uniqueness/counterexample problem is unresolved.

## proof

Construct A_1 and f by base-operator. Use two-annihilator-density and
negative-analytic-annihilator to construct B with its exact
distributional kernel. Set A_2=A_1+B and apply exact-common-inputs,
whose Cayley properties follow from entire-smoothing-cayley. This
supplies every stated identity, sign, regularity and exact kernel.
The construction contains no obstacle-realization assertion, so it
has precisely the auxiliary scope stated. QED.


Use AGENTS.md to verify the above proof for the statement.