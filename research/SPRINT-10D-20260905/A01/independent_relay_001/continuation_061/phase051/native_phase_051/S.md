# Actual pressure-order test for the original unit-plane problem

Fix the SAME k>0,d in S2 and incident plane p_d(x)=exp(ik x dot d), with coefficient one. All obstacles are bounded open one-sided C-infinity sets in R3 with connected exteriors; components are permitted. Write U_D=p_d+s_D and s_D(r omega)=exp(ikr)F_D(omega)/r+O(r^-2). Let nu point from the obstacle into its exterior, and set

T_d(D)=integral_S2 (1-omega dot d)|F_D(omega)|^2 d omega.

(A) For every such D the exact normalized momentum identity is

-(1/(2k^2)) integral_boundaryD nu |partial_nu U_D|^2 dS
 = integral_S2 (d-omega)|F_D(omega)|^2 d omega.

In particular its d component is T_d(D), strictly positive for every NONEMPTY D. This classical stress/optical identity is supplied as a complete foundation, not claimed as a new inverse theorem.

(B) For every fixed NONEMPTY D and every prescribed L>0, there exist centers z_dec,z_inc outside B_L and outside a ball containing D such that, for all sufficiently small positive radii epsilon (with center-dependent thresholds), the ACTUAL original-admissible obstacles D union B_epsilon(z_dec) and D union B_epsilon(z_inc) obey respectively

T_d(D union B_epsilon(z_dec))<T_d(D),
T_d(D union B_epsilon(z_inc))>T_d(D).

The same unit incident plane is retained. These are exact finite-radius inequalities, not Born replacements or arbitrary active sources. The proof retains the full outgoing background reaction. There is no uniform radius threshold as the centers go to infinity.

(C) Consequently for every such NONEMPTY D there exist original-admissible E_dec and E_inc with closure(D) compactly contained in each, and T_d(E_dec)<T_d(D)<T_d(E_inc). They may have additional components. Thus the proposed strict-inclusion monotonicity of T_d is FALSE in the original class, even for strictly nested pairs. These pairs have DIFFERENT full far fields; they are not counterexamples to original uniqueness.

(D) If, conditionally, D_-,D_+ are an actual original same-data pair with closure(D_-) compactly contained in D_+, put Omega=D_+ minus closure(D_-), U=U_(D_-)|Omega and h_j=partial_nu_j U on its two walls. Then both WHOLE wall conditions and all sources give

integral_boundaryD+ nu_+ |h_+|^2 = integral_boundaryD- nu_- |h_-|^2,

integral_boundaryD+ (x dot nu_+)|h_+|^2 - integral_boundaryD- (x dot nu_-)|h_-|^2
 = 2k^2 integral_Omega |U|^2 >0.

No actual same-data pair is asserted to exist. These identities do not make either pressure distribution positive as a VECTOR, order the two walls, or identify the two dilation moments from one datum. They are the executed full-shell test of the proposed repair, not a contradiction or a reduction of arbitrary competitors to strict nesting.

Scope: this complete object refutes a proposed physical order mechanism using actual admissible fixed-plane scattering and gives its exact two-wall stress accounting. It does NOT prove full original uniqueness, construct an original same-data pair, give an attained zero or a physical continuation. Original Goal remains unresolved; no formalization or final original audit is claimed.
