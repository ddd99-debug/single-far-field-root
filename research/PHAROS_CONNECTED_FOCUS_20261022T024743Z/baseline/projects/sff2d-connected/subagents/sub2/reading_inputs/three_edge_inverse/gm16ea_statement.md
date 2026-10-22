# Full three-edge inverse and the corrected-residual consumer

AUTHOR THEOREM — not submitted to the verifier in this assignment.

Fix a compact interval I_theta contained in (pi/6,pi/3), a number T0>0,
and lengths L_minus,L_plus in [1/32,1/16]. The following definitions are
in frequency-one coordinates. For theta in I_theta and R>0 put

    phi=theta/2, eta=cos(phi), h=sin(phi),
    n=(eta,h), t=(-h,eta), u_dir=(cos(theta),sin(theta)),
    r0=R/(1+cos(theta)), P=r0 u_dir,
    ell=sqrt(r0)/(4eta), D=2ell,
    A=P-ell t, B=P+ell t,
    e_minus=(1,-1)/sqrt(2), e_plus=(1,1)/sqrt(2),
    M_minus=L_minus R, M_plus=L_plus R,
    E_minus=A+M_minus e_minus, E_plus=B+M_plus e_plus,
    T_R=[A,B] union (A+[0,M_minus]e_minus)
                  union (B+[0,M_plus]e_plus),
    T_(R,tau)=T_R+tau n, Omega_(R,tau)=R^2\T_(R,tau), |tau|<=T0.

These are exactly the finite screens of fact 9b5f259c2bbd5308.
Every edge, both faces, both free tips, and both local sectors at each
node are retained. Let H_(R,tau) be the closure of C_c^infinity(Omega_(R,tau))
in H^1, with norm

    ||v||_H^2 = integral_Omega (|grad v|^2+|v|^2).

Let H_(R,tau)^* denote its continuous conjugate-linear energy dual,
with the operator norm. For an L^2 function f its functional is
F(v)=integral f conjugate(v). A supported force of radius CR means an
element F of this dual whose distribution on Omega has support in
the closed Euclidean ball B_(CR). Equivalently it vanishes on all
C_c^infinity tests supported outside that ball. In particular, if a
smooth real cutoff chi is one on a neighborhood of that ball, then
F(v)=F(chi v). Such cutoffs will always have compact support in a ball
of a fixed larger multiple of R and derivatives O(R^(-j)). There is no
independent functional on a tip, node, or screen face in this definition.

The equation (Delta+1)U=F with zero Dirichlet condition is interpreted as

    integral (grad U.grad conjugate(v)-U conjugate(v)) = -F(v)

for compactly supported v in H_(R,tau). Every compact localization of
U belongs to H_(R,tau). Thus this is the Friedrichs energy condition,
not a choice of singular vertex branches. Outgoing means the usual
two-dimensional Sommerfeld condition outside a ball containing the
force and screen; incoming uses the opposite sign. All norms below
are physical Sobolev norms in the displayed frequency-one coordinates,
not semiclassical norms.

Let V_(R,tau) be the common trace range of H^1(R^2) on T_(R,tau), with
its quotient norm. An inhomogeneous common trace g is interpreted by
subtracting a common H^1 lift and imposing the same zero-Dirichlet form
condition. Write D_(R,tau)[g] for its outgoing homogeneous Helmholtz
solution. This notation and the bilinear layer pairing below agree
with fact 9b5f259c2bbd5308; only the energy-dual convention above uses
complex conjugation.

The theorem asserts the following complete unit.

(1) For any fixed sufficiently large 0<C<C', there are constants
C0,R0>0, uniform in theta,L_minus,L_plus,|tau|<=T0, such that every
supported energy-dual force of radius CR has a unique full outgoing
Friedrichs solution and

    ||U||_(H^1(B_(C'R)\T_(R,tau)))
                     <= C0 R ||F||_(H_(R,tau)^*), R>=R0.       (I)

The identical bound holds for the incoming solution. The same estimate
holds with a smooth cutoff on the output and with any fixed enlargement
of the source or observation balls, changing only C0,R0. For L^2 forces
the input norm ||f||_L2 can also be used in (I). The exponent is
beta=1. No restriction on the angular content of the force, frequency
subsequence, resonance avoidance, or prescribed current is made.

For any fixed sufficiently large observation multiple C' one also has

    ||D_(R,tau)[g]||_(H^1(B_(C'R)\T_(R,tau)))
                              <= C1 R ||g||_(V_(R,tau))       (II)

for every common trace g. In particular this is a full inverse estimate
applicable to the common lifts in fact 9b5f259c2bbd5308.

(2) Use the actual sources, finite currents, and four new tails of
fact 9b5f259c2bbd5308 without alteration. In that notation set

    e_R=e_far+e_cl^(1),
    W_(R,tau)=D_(R,tau)[-e_(R,tau)].

Here e_(R,tau)(y+tau n)=exp(i eta tau)e_R(y). The cited fact gives the
whole common trace and lift estimate

    ||e_R||_V <= C R^(-3/2) sqrt(log(2+R)),

including its material derivative. For every fixed b,a,K>0 and every
preselected nonnegative integer N there are constants C_(b,a,K,N),R1
such that

    sup_(|tau|<=T0) max_(|gamma|<=N, j=0,1)
       sup_(|x|<=b) |partial_tau^j partial_x^gamma W_(R,tau)(x)|
        + ||W_R||_(C^1([-T0,T0];X_a))
        + ||W_R||_(C^1([-T0,T0];Z_K))
           <= C_(b,a,K,N) R^(-1/2) sqrt(log(2+R)).          (III)

For clarity, a regular central Helmholtz field is expanded in all signed
modes as f=sum_(j in Z)c_j psi_j, where

    psi_j(x)=2^|j| |j|! J_|j|(|x|) exp(ij arg x),
    ||f||_X_a=sum_(j in Z)|c_j| a^|j|,
    ||f||_Z_K=sup_(z in C^2,|z|<=K)|f(z)|.

The complex extension in Z_K is given by the full power series of
these modes. Both signs have independent coefficients. The constants
may depend on the stated derivative orders; there is no mode cutoff.

Let p(x)=exp(ix1), let Phi(x,y)=(i/4)H_0^(1)(|x-y|), and let A_R be
the common single-layer trace operator of the cited fact. Put
mu_(R,x)=A_R^(-1)(Phi(.,x)|T_R). Denote its exact primary finite field
by v_*, its exact finite cluster correction by F_R, and its exact two
tip traces by h_minus,h_plus. Define

    m=exp(-i pi/4)/sqrt(2pi) integral_(-1/4)^(1/4)exp(iv^2/2)dv,
    g_R(tau,x)=-m exp(i[R+2eta tau])exp(-i u_dir.x).

At tau=0, and with the identical translated meaning at other tau,

    W_R(x)=-<mu_(R,x),e_R>,
    s_T[p]-g_R = -<mu_(R,x),h_minus+h_plus> + E_R,
    E_R=(v_*-g_R)+F_R+W_R.                               (IV)

Every norm in (III) of E_R also has the bound on its right-hand side.
Thus precisely the corrected residual is harmless in the actual full
inverse identity. The paired response of h_minus+h_plus is not asserted
small. Its positive opposite-leg L^2 mass remains present. No conclusion
M_R=s_T[p]-v_* ->0, complete illumination theorem, positive-thickness
realization, or original equal-far-field obstacle pair is asserted.

(3) For any originally fixed k>0 and d in S^1, let O be the rotation
with Oe1=d and use y=k O^T x. Apply the result to the physical image
k^(-1)O T_(R,tau), the original coefficient-one plane exp(ikd.x), and
the outgoing fundamental solution (i/4)H_0^(1)(k|x-z|). Fixed physical
energy norms, central spatial derivatives, signed mode norms and complex
balls have the same R powers, with constants also depending on k.
One rigid physical translation sigma On is tau=k sigma and

    partial_sigma W^physical_(R,sigma)(x)
       = k exp(i eta tau)(i eta-n.grad_y)W_(R,0)(y-tau n).

No uniformity as k tends to zero or over all derivative orders at once
is claimed. The sole native predecessor for the complete unit is
9b5f259c2bbd5308; the full inverse (I) is newly proved in the accompanying
author proof, not imported from the different two-arm family.
