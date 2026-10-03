# Full mirror-wall phase test — lead draft

AUTHOR_RESEARCH. Not frozen for independent review, not service submitted.
This is a strict candidate-specific physical exclusion under derivation. It
does not exclude general axisymmetric materials and supplies no new attained
state or continuation cost beyond the old section.

## Candidate precise scope

Use the exact T008 a,b=a+2pi, phi_l=j_l(r)y_l(a)-y_l(r)j_l(a),
H_l=j_l+i y_l, u in [2/25,9/100], v=1/10, chi mod 2pi, real z, and

 q_z(y)=e^(i chi-iz)[-i H0(a)j0(|y+ze3|)
              -i(u+i/10)H3(a)j3(|y+ze3|)P3((y3+z)/|y+ze3|)],
 g=(1-t)q_z+t exp(iy3), 0<t<=1.

Both material boundaries are arbitrary smooth axisymmetric radial graphs
r=a+rho_A(theta), r=b+rho_B(theta), where rho_i is even under
S(y1,y2,y3)=(y1,y2,-y3). No harmonic cutoff is imposed. For sufficiently
small delta>0 depending only on these seed data, the tentative assertion is:

 ||rho_A||C2+||rho_B||C2+|z|<delta
 implies U=g+P_A[-g|A] cannot vanish on the entire outer wall.

The materials are distinct strictly nested embedded smooth balls with a
positive gap. Symmetry makes the true inner barycenter zero. The original
data are restored by x=Oy/k, Oe3=d. No arbitrary incidence is added; t<1 is
auxiliary illumination and t=1 is exactly the fixed coefficient-one plane.

## Complete mechanism

1. The round shell has eigenvalue1 only at angular degrees 0 and 3. The
exact algebra proves both resonances; the directed radial source/payload
excludes 1,2,4,5,6; for l>=7, angular energy l(l+1)>b^2 excludes resonance.
Inside the AXISYMMETRIC subspace, its even eigenspace is one-dimensional
(phi0) and its odd eigenspace is one-dimensional (phi3 P3). This is not an
assertion of simplicity on the full nonaxisymmetric shell: degree3 has all
its usual azimuthal multiplicity there.

2. Each parity eigenspace at eigenvalue1 has dimension at most one for all
sufficiently small C2 axisymmetric/even graph perturbations. Here is the
needed argument rather than a transplanted inverse. Interpolate radially
between the two moving walls to pull every shell back to the fixed round
annulus, preserving rotations and S. The pulled Dirichlet weak forms have
uniform positive ellipticity and coefficients/Jacobians converging uniformly
to the Euclidean ones. If a parity eigenspace had dimension>=2 along a
sequence tending to the seed, pull back two L2-orthonormal eigenfunctions.
Their energy equations bound H0^1 uniformly. Compactness in L2 gives two
limits, still orthonormal, still of that parity, satisfying the seed weak
eigenfunction equation. This contradicts step1. Compactness here can be
proved by zero extension into a cube: bounded H1 energy gives uniformly
small high sine-frequency tails, and finitely many coefficients are compact.
This treats all angular orders; no finite truncation of the field is used.

3. Suppose a perturbed pair is a complete zero state. Outgoing uniqueness
and axial symmetry make U axisymmetric. Its even and odd parts U_e,U_o
vanish on BOTH entire walls and belong to the respective complex parity
eigenspaces of the shell. These spaces are complexifications of real
eigenspaces of dimension<=1. Any nonzero member is therefore a constant
complex multiple of a real eigenfunction. Its corresponding constant-phase
property extends to the whole connected exterior of A by unique continuation
for the real Helmholtz operator. No continuation into material is used.

4. Both parity components are nonzero, and their phases are FIXED when t>0.
For every fixed finite source center, q_z=O(1/|y|) as |y| tends to infinity;
the actual scattered field has the same bound. Thus

 U_e(y)=t cos(y3)+O(1/|y|),
 U_o(y)=i t sin(y3)+O(1/|y|).

The remainder is evaluated only in the exterior. Along y=(R,0,0), U_e tends
to t. Along y=(R,0,pi/2), U_o tends to i t. Neither can be identically zero.
Their constant-phase property forces U_e to be real-valued and U_o to be
purely imaginary throughout the exterior. This argument keeps the actual
plane source and needs no incoming-distribution manipulation or L2 pairing.

5. To prove a uniform delta, suppose contrary pairs approach the seed in
C2, z_n->0, with 0<t_n<=1 and all compact lambda parameters. Pass to a
subsequence t_n->t_*, u_n->u_*, chi_n->chi_*. Complete forward continuity of
the actual exterior Dirichlet solver on separated observation surfaces
gives U_n -> U_* for the limiting incident. At the round outer sphere,

       M0 g_*=t_* M0 p,

since M0q0=0. The degree1 coefficient of M0p is nonzero: it is 3i times
j1(b)-H1(b)j1(a)/H1(a)=3i times i phi1(b)/H1(a), and phi1(b)!=0.
No other angular coefficients are deleted. Hence the complete outer zero
forces t_*=0. The limit on every compact subset of a<r<b is exactly

       U0=e^(i chi_*)[phi0+(u_*+i/10)phi3 P3].

Step4 and convergence imply that its even part is real and its odd part
is purely imaginary. Since phi0 and phi3 P3 are nonzero real functions,

       sin chi_*=0, Re[e^(i chi_*)(u_*+i/10)]=0.

The second expression is then +/-u_*, whereas u_*>=2/25. Contradiction.
This establishes the asserted neighborhood if all supporting interfaces
survive the hostile reconstruction and exact dependency check.

## Why this matters, and what it does not do

All nearby positive-t old SECTION zero-control states, if they lie in this
small neighborhood, must break the equatorial reflection of at least one
wall. This is an actual full-wall source-specific restriction, not a formal
minor or a finite-inner-space argument. Source z is allowed and finite;
smallness is used only in the seed limit. No value of delta is claimed.

The original selected class permits reflection-breaking walls. Thus this
test does not close its first missing arrow: a protected attained full
zero-control state set beyond the old section with all tail/core and
cumulative geometry margins. It does not imply global CB/SC uniqueness.

Historical comparison read: C097 author B's exact finite cyclic theorem
requires oblique incidence and the high-character bound floor(N/2)>kR_L;
its nonsymmetric work identity has a different unproved low-sector sign.
The present proposed test uses axial incidence, two low parity spaces,
their local spectral multiplicities and exact auxiliary source phases.
It uses standard symmetry/spectral ideas and makes no worldwide-novelty
claim. C101 finite-inner exclusion permits no arbitrary inner tail, unlike
this test's unrestricted but reflection-symmetric walls. Neither old
verdict nor model agreement is a premise.
