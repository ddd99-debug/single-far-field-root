# Full tangent-flow principal form: a finite-path obstruction

AUTHOR_RESEARCH; CHECKPOINT. Same activation and original quartic. This
tests the concrete proposed complex coordinate method in coordinator034,
read in full. It is not a continuation theorem, physical singularity claim,
or equal-data counterexample. No fresh review or packet006 is requested.
The actual plane-wave commutator test is preserved separately in029.

## 1. Exact flow and the actual comparison in which it was proposed

Use the real orthogonal coordinates X of packet005 and put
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

## Scope, first unproved arrow, and physical distinction

This refutes the proposed inference "a quartic-preserving volume flow with
chi(Y)>0 supplies an elliptic analytic-family inverse up to the escape
tail" for THIS explicit flow. The obstruction is on a full real target
neighborhood of an actual fluid point in a strictly nested comparison,
before the finite escape time. It is independent of kappa and the original
delta because the principal form is. The actual prescribed incident wave
and its correlated right-hand side have not been replaced or solved here.

The conclusion is NOT that the actual u_D germ cannot continue. A special
actual solution may pass a nonelliptic parameter even when a bounded inverse
on the full Sobolev data space does not exist. Alternative complex maps,
spaces, or actual-data estimates have not been excluded. No second wall
class is ruled out. The full two-source Green cycle and the later branch
identification remain unpaid, as in005 and028.

For a repair, the first missing arrow would be a SPECIFIC estimate on the
actual correlated right-hand side through this failure, or a different
globally controlled deformation. A local analytic-family formula, the
Jacobian determinant, or only the normal coefficient(T11) cannot supply
it. This journal does not propose freezing such a conditional repair.

## Dependencies and reproduction

The flow is the explicit candidate in COORDINATOR_TANGENT_FLOW_DISCOVERY_034.md;
all used algebra, full variational equations and inequalities are proved
above. The quartic normalization and chi identity are those in001/005;
no scope beyond their actual statements is imported. T15-T17 are direct
local differentiations and a compactness argument, not an external theorem
about analytic continuation. No predecessor proof, downloaded theorem,
numerical calculation or independent acceptance is claimed for this test.
