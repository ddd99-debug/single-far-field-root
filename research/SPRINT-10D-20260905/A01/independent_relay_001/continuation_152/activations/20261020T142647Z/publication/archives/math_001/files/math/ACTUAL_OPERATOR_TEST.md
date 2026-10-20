# Actual density-space test: time reversal, invariance, and the missing arrow

AUTHOR_RESEARCH after review001 freeze; outside its accepted scope.
This is a test of linear consequences of the original collision, not
replacement of the coefficient-one incident plane by chosen illumination.
All generated smooth densities below are fixed by the actual scattering
operator of K applied to the original atomic orbit.

## 1. Complete incident and collision spaces

For a finite complex Borel measure mu on S^2 write

    H mu(x)=int_S2 exp(ik theta.x) dmu(theta).

It is an entire Helmholtz solution bounded on real space. Let F_B mu
be the complete actual outgoing far field for this incident field and
obstacle B, defined by linearity of the fixed real Dirichlet problem.
The map has a smooth angular output. A point mass delta_delta gives the
ORIGINAL coefficient-one plane; no equality for arbitrary mu is assumed.

Define the linear collision space

    C={mu: F_D mu=F_K mu}, D=rho_* K.

For mu in C the common exterior field restricts to a shell eigenfunction.
The map from C into the COMPLETE E is injective. Indeed, if its restriction
were zero, UCP makes the total field zero in the connected D exterior.
Then H mu equals minus an outgoing field there. Since H mu is entire,
Green's identity on a ball and the all-mode radiation argument force it
to be zero: an entire outgoing homogeneous Helmholtz solution is zero.
Uniqueness of the Fourier transform of the finite sphere measure gives
mu=0. Hence dim_C C<=dim E<infinity.

The physical collision premise supplies delta_e in C for e in H delta.
It does not by itself supply arbitrary derivatives, conjugates, rotations,
or other measures as collision inputs.

## 2. Exact physical time-reversal map

Let J mu be reflected conjugation, so H(J mu)=conjugate(H mu):
J mu(E)=conjugate(mu(-E)). Set c=ik/(2pi).
For a smooth angular density b, stationary phase on the sphere gives

    H b(r omega)=(2pi/(ikr))
        [exp(ikr)b(omega)-exp(-ikr)b(-omega)]+O(r^-2).

The same expansion follows directly by integrating in polar latitude;
its differentiated form is valid for smooth b. If A=F_B mu, put

    b=-c J A,    tau_B mu=J mu-c J(F_B mu).             (O1)

Here A is treated as a smooth density with respect to surface area.
The incoming leading coefficient of H b is exactly conjugate(A).
Consequently conjugate(u_B^s)-H b is outgoing: the incoming coefficient
cancels, and the differentiated expansion verifies Sommerfeld.
Thus conjugate(U_B) is the actual outgoing TOTAL field corresponding
to incident H(tau_B mu). Uniqueness identifies it, and its far field is

    F_B(tau_B mu)=J(F_B mu).                            (O2)

There are no omitted radiation modes; the incoming/outgoing separation
is for the full fields. Conjugating this total field twice, or substituting
(O2) in (O1), yields

    tau_B^2 mu=mu.                                     (O3)

The factors of i matter: J(c A)=-c J A. This is an antilinear involution,
not a new independent outgoing wave at each iteration.

For mu in C, the right side of(O1) is the SAME for D and K because
their actual far fields agree. Thus tau_D mu=tau_K mu=:tau mu is in C.
It commutes with the signed-permutation action, and tau^2=I on C.
Starting from the original finite atomic orbit, repeated H actions and
tau produce only the span of that orbit and its single tau image.

Since -e is also in H delta, subtracting delta_-e from tau delta_e
shows that the actual smooth densities

    -c J(F_K delta_e)

also belong to C. Their independence follows from the finite-atomic
non-scattering lemma already proved. This recovers the genuine doubled
module, but iterations of(O1) create no third copy.

## 3. The tempting stronger operator route

Write S_B=I+c F_B, so tau_B=J S_B. Since tau(C)=C, invariance

    S_K C subset C                                     (O4)

would be equivalent to J C=C. The geometry gives invariance under
antipodal REFLECTION, but not ordinary coefficient conjugation of
incident densities. The real PDE gives tau, with its necessary actual
far-field correction, rather than J alone.

Why(O4) would be powerful is precise. The stronger bounded-entire wall
rigidity statement in the fully read C143 packet007 implies injectivity
of F_K on finite measures: zero scattered field would leave an entire
real-bounded incident field vanishing on partial K. If(O4) also held,
then S_K-I=cF_K would be an injective endomorphism of finite-dimensional
C, hence surjective on C. But its output is always a smooth density.
It would follow that every element of C is smooth, contradicting the
original atomic delta_delta in C.

This is a CONDITIONAL mechanism, not a proof of(O4). The old bounded-entire
rigidity body was read, but it does not contain this invariance assertion.
The precise new unpaid line is preservation of C by ordinary reflected
conjugation J (equivalently by S_K). Merely knowing tau(C)=C does not
pay it.

## 4. Unitarity and reciprocity do not supply the missing invariance

On smooth densities the physical S operators are unitary with the usual
far-field normalization; reciprocity and central symmetry make their
kernels complex symmetric. Even these abstract properties, together
with absence of eigenvalue1, cannot imply(O4). The following exact
finite-dimensional countertest isolates that inference.

In C^3 with its ordinary Hermitian inner product put

    e=(1,0,0), v=(0,1,i)/sqrt(2), w=conjugate(v),
    u1=(e+w)/sqrt(2), u2=i(e-w)/sqrt(2),
    V=[u1,u2,v], zeta=exp(i pi/3), eta=i,
    S1=zeta V V^T,
    S2=zeta V diag(1,1,eta) V^T.

The columns of V are orthonormal, so both matrices are unitary and
complex symmetric. Their difference is zeta(eta-1)v v^T, hence

    C_model=ker(S1-S2)={a:v^T a=0}=span_C{e,v}.

In particular the real vector e is a common input with equal outputs.
Yet S1 e=zeta w is outside C_model, and ordinary conjugation also
does not preserve C_model. Neither matrix has eigenvalue1:
S1 cycles e->zeta w->zeta^2 v->zeta^3 e, so S1^3=-I;
S2 has the same cycle with the extra factor eta, so S2^3=-iI.
The conjugate time-reversal map a->conjugate(S1 a) exchanges the two
lines in C_model and squares to the identity there, exactly as the
actual involution does.

This is NOT a scattering realization, a counterexample to P152, an
alternative obstacle, or a freely chosen physical density. It only
refutes the attempted deduction of(O4) from unitarity, reciprocity,
no-eigenvalue1, and equality on one real input. Additional actual
geometry/normal-density structure would have to prove(O4).

## 5. Frequency scaling and a second operator trap

The original exact homothetic collision also gives, as distributions,

    S_K(k) delta_delta = S_K(rho k) delta_delta,          (O5)

because the factor k in c cancels the physical far-field scaling rho.
This is one equality at two frequency arguments, not an iterable
functional equation.

A proposed Cayley-transform comparison would use
i(I+S_K)(I-S_K)^-1 and a positive frequency/shape generator.
Even absence of eigenvalue1 does not make I-S_K boundedly invertible:
F_K is compact on L^2(S^2), and its singular values tend to zero.
Its injective inverse is unbounded on its range. The common-range vector
from(O5) is not proved to stay in the required inverse domains through
every intermediate frequency. Interior spectral crossings cannot be
discarded. Thus a bounded finite-matrix Cayley argument cannot simply
be applied to these actual infinite-dimensional operators.

This is a concrete domain failure, not a claim that a better compensated
operator comparison is impossible. No such comparison has been proved
here. The main surviving trace value therefore remains unpaid.
