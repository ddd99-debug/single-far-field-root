# Exact tuned actual-plane resonators and their complete target-wall test

Fix arbitrary k>0 and d in S^2 once and for all. The incident field throughout this statement is exactly p_d(x)=exp(ik x dot d), with coefficient one. Far fields use s(r omega)=exp(ikr)F(omega)/r+O(r^-2) and ordinary area measure on S^2, of total area 4pi.

(A) There exist 0<a<b<h<L<R, with b=a+pi/k and h=a+2pi/k, a fixed smooth radial diffeomorphism family T_sigma equal to (1+sigma)x near closure(B_h) and to the identity near and outside S_L, numbers epsilon_0,sigma_0>0, and choices sigma_epsilon in(-sigma_0,sigma_0) tending to zero and rotations O_epsilon, for every 0<epsilon<epsilon_0, as follows. Set
 C_epsilon={x:h<r<L, (r-h)(L-r)(1-x_3/r)>epsilon^2},
 C'_epsilon=O_epsilon T_(sigma_epsilon)(C_epsilon),
 D_epsilon=B_(a(1+sigma_epsilon)) union C'_epsilon,
 E_epsilon=B_(b(1+sigma_epsilon)) union C'_epsilon.
Both D_epsilon and E_epsilon are bounded open one-sided C-infinity obstacles, contained in the fixed B_L, with connected exteriors. Their volume difference stays bounded below by a positive number. Let U_epsilon be the ACTUAL total scattering solution for D_epsilon with that fixed p_d. There are nonzero complex numbers alpha_epsilon with |alpha_epsilon| tending to infinity such that the zero extensions, pulled back by O_epsilon T_(sigma_epsilon), satisfy
 U_epsilon(O_epsilon T_(sigma_epsilon)x)/alpha_epsilon -> phi(x) strongly in H1(B_R).
Here phi is zero off Omega={a<r<h} and equals N sin(k(r-a))/r there, N=sqrt(k)/(2pi), so ||phi||_L2=1; k^2 is a SIMPLE eigenvalue of the FULL Dirichlet cavity operator, not merely of its radial restriction. In particular phi has the complete internal nodal sphere r=b.

(B) With M_epsilon=integral_(a(1+sigma_epsilon)<r<b(1+sigma_epsilon)) |U_epsilon|^2 dx and J_epsilon=integral_(r=b(1+sigma_epsilon)) |U_epsilon|^2 dS, one has
 M_epsilon/|alpha_epsilon|^2 -> 1/2,  M_epsilon -> infinity,  J_epsilon/M_epsilon -> 0.
Nonetheless J_epsilon>0 for EVERY positive epsilon in this construction and D_epsilon,E_epsilon have unequal full complex far fields. No claim that J_epsilon itself tends to zero is made. Let F_epsilon be the actual scattered far field of D_epsilon, and F_L that of the filled ball B_L for the same fixed p_d. The choices can be made so that
 liminf_(epsilon->0) ||F_epsilon-F_L||_L2(S^2) >= 2sqrt(pi)/k.
Thus actual excitation and a small relative full target trace do not give an exact target wall or convergence to the filled-ball datum.

(C) The choices in(A) arise from the ACTUAL exterior variational operator at the fixed real k, not a model pole or an arbitrary forcing. In the reference zero-extension space V_epsilon, put ell(v)=integral_Omega phi v and W_epsilon=ker(ell) intersect V_epsilon. The full outgoing bilinear form B_sigma is defined in the proof. There is a uniformly bounded inverse on W_epsilon for small epsilon and |sigma|<=sigma_0. Define w=phi+v, v in W_epsilon, by B_sigma(w,t)=0 for all t in W_epsilon, and z=B_sigma(w,phi). The physical outgoing extension of w has far field f_(epsilon,sigma). The exact identities are
 Im z=-k||f_(epsilon,sigma)||_2^2,
 z -> k^2[(1+sigma)-(1+sigma)^3] uniformly on this sigma interval,
 ell(U_(epsilon,sigma;e))=4pi f_(epsilon,sigma)(-e)/z.
Here U_(epsilon,sigma;e) is the pulled-back ACTUAL total solution for incident p_e before rotating the obstacle. For each epsilon a real sigma_epsilon with Re z=0 exists and tends to zero; z is never zero there. A maximizing direction e_epsilon and a rotation O_epsilon e_epsilon=d give(A). These identities retain the entire outgoing DtN, including every angular degree and low mode. The compressed outgoing w has a cavity volume forcing and is not asserted to be a homogeneous physical total field.

Scope: this is an actual tuned fixed-plane excitation theorem and a hostile complete-target test, not an original same-data counterpair or full-class uniqueness. The exact positive-aperture concentric-wall exclusion is an antecedent supplied with its full proof. No continuous selection of sigma_epsilon or O_epsilon is required. No global continuation, amplitude-normalized incident wave, disappearing source, or admissible limiting shield is claimed.


(D) In addition, there is a fixed delta_*>0 such that for all sufficiently small positive epsilon the ACTUAL U_epsilon does not vanish on the WHOLE radial graph r=b(1+sigma_epsilon)+rho(omega) for any real smooth rho with ||rho||_C1<delta_*. These graphs define admissible target obstacles with the same outside shield. Thus no C1-small real wall correction of this limiting internal nodal sphere yields a physical same-data pair. This is a uniform nonround endpoint test of the construction, not full-class uniqueness. The proof uses the complete Dirichlet second-eigenvalue gap of the inner subshell and the actual plane asymptotics.

