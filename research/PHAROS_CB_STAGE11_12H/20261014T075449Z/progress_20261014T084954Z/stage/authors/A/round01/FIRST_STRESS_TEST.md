# Complete first stress test: the matching bulk term is the same scalar

Stage11r2 A01. AUTHOR_UNVERIFIED. This file preserves the first candidate
and its concrete failure. It is not a new exclusion or an accepted fact.

Use the original physical setting and accepted actual leading phase
of ca96da6a801f83a9. On Gamma_1 let (s,t) be the actual signed graph
coordinates near gamma, and z>=0 the outward normal Fermi coordinate
in G_1. Let chi be a smooth even nonnegative compact cutoff in t/epsilon,
and let psi be smooth compactly supported in z/epsilon with psi(0)=1.
Put C_n=int_R chi(x)x^(2n-2)dx>0.

For any smooth real periodic beta(s), define the compact ambient
vector field in this collar

    X_epsilon=beta(s)chi(t/epsilon)psi(z/epsilon)nu_1(s,t),

with a smooth extension by zero outside. It may be extended through
the wall as a mathematical vector field; the physical U_1 is only
used on z>=0. The exact stress identity is

    int_Gamma1 (X_epsilon.nu_1)|q_1|^2
       =int_G1 [(div X_epsilon)(|grad U_1|^2-k^2|U_1|^2)
           -2 Re sum_(a,b)(partial_a X_epsilon,b)
                               partial_a U_1 conjugate(partial_b U_1)].
                                                               (S.1)

To check the sign, set
T(U)=2Re(grad U tensor grad conjugate(U))
                       -( |grad U|^2-k^2|U|^2 )Id.
Then div T=0 for a Helmholtz solution, and the own-fluid normal
is -nu_1. Since grad U_1=nu_1 q_1 on its zero wall,
(T X).(-nu_1)=-(X.nu_1)|q_1|^2. Integration proves (S.1).

The integral is over the COMPLETE own wall. Its localized weight is
zero on the complement. To retain a nonzero complement explicitly,
apply the same divergence identity first to b_0+X_epsilon for a fixed
constant vector b_0 and to b_0 separately, on one enclosing sphere.
Both identities include the entire complementary-wall term
int_(Gamma1 minus collar)(b_0.nu_1)|q_1|^2 and the same full sphere
stress. Subtraction cancels these exact common terms and gives (S.1).
They have not been assigned a favorable sign or discarded.

After the one constant phase rotation used to identify the real
origin n, the leading own-fluid field is
alpha h_n(s)H_n(t,z), H_n(t,z)=Im(t+iz)^n. The imaginary phase has
strictly larger origin m. Therefore the boundary side of (S.1) is

    alpha^2 n^2 C_n epsilon^(2n-1) int beta h_n^2
                                  +O(epsilon^(2n)).            (S.2)

Choose beta=rho_1 R J_nm/h_n^2, which is smooth because h_n>0.
The normalized boundary limit is precisely
p_nm=int rho_1 R J_nm.

The FULL leading bulk side is just as explicit. Scale t=epsilon x,
z=epsilon y. Keeping every cutoff derivative gives

    alpha^2 epsilon^(2n-1) int beta h_n^2 ds * Q_n,

    Q_n=int_(R times R_+)
        [chi(x)psi'(y)(H_x^2-H_y^2)
                           -2chi'(x)psi(y)H_x H_y]dxdy,        (S.3)

where H=Im(x+iy)^n. Curvature, longitudinal multiplier derivatives,
k^2, and later actual field coefficients contribute to the bounded
remainder at this normalization; they remain in the exact (S.1).

No asymptotic positivity is hidden in Q_n. Since H is harmonic,

    partial_y(H_x^2-H_y^2)=2partial_x(H_x H_y).

Integrate the first term of (S.3) once in y and then in x. The two
interior terms cancel EXACTLY, and the boundary y=0 contributes

    Q_n=-int chi(x)[H_x(x,0)^2-H_y(x,0)^2]dx=n^2 C_n.          (S.4)

The bulk limit in (S.1) is consequently the same p_nm with the
same coefficient as (S.2). The annular derivative term containing
chi' is of the SAME leading order and is essential in (S.4).
Deleting it would manufacture a false extra relation.

This completely computes the chosen stress test. It is compatible
with either sign of the inserted real beta. Even if beta has one sign,
(S.1)--(S.4) still reproduce the chosen weighted density and do not
compare it with the remaining terms R_nm in MAIN26.

The accepted complete signed current is different:
int_Gamma_i(d.nu_i)Im(conjugate(q_i)d_Ti.grad q_i)=-k^2Fgap.
Its smooth signed collar is O(epsilon^(n+m-1)); after the stress
normalization epsilon^(2n-1) it tends to zero because m>n.
Its ENTIRE complementary wall tends to -k^2Fgap. Thus it cannot
be silently identified with the stress limit p_nm.

Outcome: this stress test is dependent, with its entire matching
bulk coefficient computed. It is not the earlier A06 off-diagonal
formal Green row. The later real-kernel source pairing in
WHOLE_NEARFIELD_PAIRING.md was chosen to obtain a different and
explicit actual-source interface.

