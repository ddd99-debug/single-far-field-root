# N55 — a complete correlated-strain tangent discriminator

execution_backend: PHAROS. AUTHOR_UNVERIFIED. One bounded probe.
No native submission is authorized or made. The new assertions below
are candidates proved internally in P.md, not accepted predecessors.

## Fixed initial object and notation

Fix k>0, an orthonormal frame (e1,e2,e3) with e3=d, and the sole
incident field p(x)=exp(ikx3), with coefficient one. Use ONE jointly
selected initial member of accepted affc6ad13adab66d at its parameter
tau=0. Write n for its finite even grid size, s=2pi/n, and h>0 for
its initially selected channel parameter. No previously frozen
R27 or N54 numerical instance is substituted. The original outer
material is

 B={ (sqrt(x1^2+x2^2)-R0)^2+x3^2<a^2 },
 R0=32/k, a=8/k.

Its initial inner housing C has minor radius b=a-delta, where
delta>0 is the accepted fixed inward gap. The complete inner
material D_h, including its cavity, every channel and all rounded
junctions, is the literal affc initial construction. Write Dhat_h
for its untuned dimensionless body, so D_h=T_u_h(k^-1 Dhat_h).
Let W be the accepted continuation of the ORIGINAL U_B to G_C,
g=W|partial C, and phi the usual azimuthal angle about e3. Define
H^0=(P_C Re g,P_C Im g,P_C cos phi), F^0=(H^0)^infinity and
G^0=(F^0)^*F^0. The notation H0,G0 in P means these continuum
objects, not a different finite design. The reference cavity is
K0=B_R(x0), x0=R0 e1, R=z1/k, with z1 the first positive
zero of j1. Its real orthonormal reference modes are

 phi_j(x0+r omega)=N j1(kr)Y_j(omega),
 Y_j=sqrt(3/(4pi)) omega_j, j=1,2,3,

extended by zero. Keep the SAME reference moments ell_j(w)=int_K0
phi_j w, the full infinite-dimensional nullspace of these moments,
and the SAME six protected real cavity controls T_u as in affc.
Their six profiles are f_a(omega)=chi_cav(omega)Y(omega)^T T_a Y(omega),
where (T_a) is Frobenius-orthonormal in Sym_3(R). All use the same
protected cutoff chi_cav and are disjoint from the mouths and routes.

Put theta_h=h^3 exp(-mu/h), where mu is the full disk ground
frequency in affc. This theta_h is an aperture scale, not the strain
parameter t. Let A_n be the actual affc real symmetric target at
tau=0, and let u_h be its small real root. Define the limiting
three-column map and its linked data by

 H_n=sum_p P_C,y_p r_p^T, F_n=H_n^infinity,
 G_n=F_n^*F_n, b_n=4pi F_n(-d),
 M_n=A_n-ikG_n, c_n=M_n^-1 b_n=rho_n(1,i,0)^T.

All rows r_p, routes, endpoints, the feedback row and rho_n are
the actual initial affc data; 3/4<rho_n<5/4. Superscript infinity
means ORDINARY far field. The norms below always use COMPLETE FF4,
which is 4pi times ordinary far field. No third coefficient, Gram
cross term, or complementary background is omitted.

Use the exact squared-sum master norms

 X=H^2({50/k<|x|<52/k};C) direct-sum H^2(S^2;C),
 Y_plus=H^2({46/k<|x|<54/k};C) direct-sum H^2(S^2;C).

The second component is full complex FF4. The annular norms include
all Cartesian weak derivatives through order two; the sphere norm
includes the function and covariant derivatives through order two
with area 4pi. Let L0 be the nonzero leading initial signed residual
field L in affc (S5)-(S6), and put ell0=||L0||_X>0. Thus ell0 is
fixed before n and h; the accepted initial selection can ensure
||U_B-U_Dh-s^2 L0||_X<=s^2 ell0/32.

Fix a smooth real radial cutoff chi that equals one on |x|<=41/k
and zero on |x|>=44/k, and set

 V(x)=chi(x)x1 e1, Phi_t=I+tV,
 B_t=Phi_t(B), D_h,t=Phi_t(D_h).

Choose T>0 before n,h with T||DV||_infinity<1/2 and T<=1/100.
Use 0<=t<=T. Every point of both complete initial bodies lies in
the affine core. Normals nu_E point from material into its own
fluid, q_E=partial_nu_E U_E is the ACTUAL conormal, and E_E denotes
the full outgoing Dirichlet solver on that complete own fluid.

## Candidate conclusions

1. This is a geometrically nontrivial legal motion. Both bodies,
all connectedness conditions, positive gap and positive channels
are transported by the same diffeomorphism. For t>0 the outer B_t
is not a rigid image of a circular torus: its volume covariance has
three distinct eigenvalues. P1 supplies full geometry, normal,
area and finite C^j costs. This does not certify escape from every
exact-endpoint exclusion or from any paid field-continuation class.

2. The derivative of the complete physical residual at the unchanged
observer exists in Y_plus and is exactly

 Z_h=d/dt (U_Bt-U_Dh,t)|_0
     =E_Dh(q_Dh V.nu_Dh)-E_B(q_B V.nu_B).             (N55.1)

The cutoff preserves p pointwise, but does not preserve Helmholtz.
No interior continuation of a new U_Bt is used in (N55.1).

3. Define Q_str=-(2k^2/5)diag(3,1,1). For each fixed final n and
its actual finite routes, as h decreases through eligible INITIAL
affc members,

 theta_h^2 Z_h --> K_n:=H_n M_n^-1 Q_str c_n
                         in Y_plus.                 (N55.2)

This limit follows from bounded UNNORMALIZED complementary
derivatives and accepted zeroth-order normalized transfer, not
from differentiating that transfer. K_n is nonzero. More strongly,
there is an explicit k/initial-source constant kappa_*>0, fixed
before large n and positive h, such that ||K_n||_X>=kappa_* for
all sufficiently large eligible n. Its value is specified in P4.
Consequently, after a further design-dependent initial h threshold,

 ||Z_h||_Y_plus >= ||Z_h||_X >= kappa_*/(2 theta_h^2). (N55.3)

For any proposed finite C_pair fixed before n,h, and each such
fixed n, all sufficiently small eligible h violate
||Z_h||_Y_plus<=C_pair s^2 ell0. This refutes a small-h uniform
relative tangent certificate for THIS literal prescribed strain.
It does not exclude an isolated larger h, every possible initial
scale selection, compensated motion, or general two-wall controls.
The claim is a leading-term lower bound, not an inference from a
large inverse upper bound.

4. There is a distinct, explicitly defined six-control compensation.
On the SAME untuned reference domain use the physical map
Psi_t,u=Phi_t composed with T_u. Let S_h(t,u) be its complete
three-moment Schur matrix, with the reference moments frozen as
defined above. Preserve the actual real normalized Schur target:

 Re S_h(t,u_h(t))=theta_h^2 A_n, u_h(0)=u_h.           (N55.4)

The six-dimensional derivative J_h=D_u Re S_h(0,u_h) is invertible.
The uniquely determined REAL initial velocity is

 u_dot_h=-J_h^-1 Re(partial_t S_h(0,u_h)).             (N55.5)

P5 supplies a quantitative local root interval and costs from the
actual root equations. In particular its velocity is bounded by
4||Q_str||_F/sigma_n for small h, where sigma_n>0 is the smallest
singular value of the explicit closed quadratic-profile Gram map.
It tends to -J_0^-1 Q_str, which is nonzero. The cost is generally
order one at fixed design, not O(theta_h^2) or O(h^3).

The compensated body is D_h,t^comp=Phi_t(T_u_h(t)(Dhat_h/k)).
It is NOT the literal affine image of D_h. Its velocity includes
the six actual cavity displacements in (N55.5), in addition to V.
They are already used by (N55.4), not six unused extra controls.

5. Write w_h, v_h, S_h, F_h and b_h for its full physical lifts,
complementary field, Schur matrix, ordinary far-field columns and
original-plane load. At the base, put

 Hhat_h=w_h/theta_h, Fhat_h=F_h/theta_h,
 Ghat_h=Fhat_h^*Fhat_h, bhat_h=4pi Fhat_h(-d),
 Mhat_h=A_n-ikGhat_h, c_h=Mhat_h^-1 bhat_h.

A dot in the following formula is the derivative along the
compensated ACTUAL path, with fixed theta_h. Exactly,

 Z_h^comp=U_dot_B-v_dot_h-Hhat_dot_h c_h
   -Hhat_h Mhat_h^-1(bhat_dot_h+ik Ghat_dot_h c_h),     (N55.6)
 bhat_dot_h=4pi Fhat_dot_h(-d),
 Ghat_dot_h=Fhat_dot_h^*Fhat_h+Fhat_h^*Fhat_dot_h,
 U_dot_B=-E_B(q_B V.nu_B).

All these are finite-h physical derivatives. P5 proves the finite
upper bound ||Z_h^comp||_Y_plus<=C_n/theta_h, with C_n independent
of small h but allowed to depend on the fixed design and control
patch. Thus theta_h^2 Z_h^comp-->0: the specific leading term in
(N55.2) is canceled. This upper bound is NOT a lower bound, and
does not decide whether (N55.6) is residual-relative. No normalized
common-strain derivative estimate paying (N55.6) is established.

The exact remaining question and the linked real row/entry/route
requirements are in RESULT.md and P6. Accepted 428d11a65fe08077
is a one-path C0 transfer theorem, with fixed reference cavity and
literal circular tubes; it supplies no derivative of this affine
cavity/elliptical-channel family. N52 is not used as a predecessor.
Neither tangent outcome implies a finite escape, H, a no-go for
all controls, or an exact equal-FF4 pair.
