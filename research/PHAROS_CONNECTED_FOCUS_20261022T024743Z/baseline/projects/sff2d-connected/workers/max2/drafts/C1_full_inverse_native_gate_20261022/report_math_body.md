# C1 whole inverse and actual residual: complete submitted mathematics

This is a report-body working file, prepared while the single native gate is pending. It is not a verification verdict. The final timestamped round report will prepend the actual outcome, readback checks, and scope.

## Whole statement, exactly as submitted

The historical AUTHOR labels below are preserved from the frozen payload. They record its pre-submission provenance; the final report's actual native verdict controls its current status.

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

## Whole proof, exactly as submitted

# Author proof of the complete inverse and residual theorem

The only fact-graph predecessor is 9b5f259c2bbd5308. It supplies finite-R
existence and uniqueness of the actual common-trace problem, the exact
source identity, the common lift, and its stated residual and finite-field
bounds. No estimate for the different two-arm screen is used as a
premise. All new arguments below form one author theorem; they have not
been promoted to the fact graph.

For attribution, the differential identity and outgoing-sphere inequality
used below are the frequency-one, dimension-two cases of Lemmas 2.1 and
2.4 of [CWGSS]: S. N. Chandler-Wilde, E. A. Spence, A. Gibbs and
V. P. Smyshlyaev, High-frequency bounds for the Helmholtz equation under
parabolic trapping and applications in numerical analysis,
arXiv:1708.08415v5 (3 December 2019), SIAM J. Math. Anal. 52 (2020),
845–893, DOI 10.1137/18M1234916. The complete local forms needed here
and their proofs are given in section 3 below. We do not apply that
paper's obstacle theorem to this screen, or assume its normal derivatives
are globally L^2 at a crack tip. Section 2 treats the actual tip defect.

1. Exact geometry and a vector field on the full cut plane.

It suffices initially to take tau=0. Set

    a=(eta+h)/sqrt(2), b=(eta-h)/sqrt(2).

Then a,b>0, a^2+b^2=1, and

    t=-a e_minus+b e_plus, n=b e_minus+a e_plus.

Both a and b are uniformly bounded away from zero on I_theta. Define
the intersection Q of the two complete leg lines, and a second center
Q', by

    Q=A-aD e_minus=B-bD e_plus,
    c=aD e_minus+bD e_plus, Q'=Q+c.                       (1)

The equality for Q follows from B-A=D t. In orthonormal coordinates
x-Q=s e_minus+t2 e_plus the two nodes have coordinates (aD,0),(0,bD).
Introduce the closed convex unbounded set

    K={s>=0, t2>=0, s/(aD)+t2/(bD)>=1}.                 (2)

Its boundary is precisely the short panel followed by both complete
outward leg rays. The actual screen stops those rays at E_minus,E_plus.
The second center Q' has coordinates (aD,bD), lies in the interior of K,
and satisfies |Q'-Q|=D. The first center is in the truncated corner
outside K. The panel is given by

    n.(x-Q)=abD,       n.c=2abD.                         (3)

Also D is comparable to sqrt(R), |Q|<=C_Q R for a fixed C_Q, and

    E_minus-Q=(aD+M_minus)e_minus,
    E_plus-Q=(bD+M_plus)e_plus.                          (4)

Choose once a real smooth nonincreasing function chi0 on [0,infinity),
equal to one on [0,1], zero on [2,infinity), and between zero and one.
Fix epsilon=1/512 and put

    chi(x)=chi0(|x-Q|/(epsilon R)).

For all sufficiently large R, both nodes and the panel lie in chi=1,
and the complete support of chi ends before either actual free tip.
Indeed every panel point is at distance at most D from Q, whereas the
tip distances in (4) are at least R/32 and 2epsilon R<R/32.
Now define, on the actual open set Omega_R,

    X(x)=x-Q                         if x is in the interior of K,
    X(x)=x-Q-c chi(x)                if x is outside K.   (5)

Where a point of boundary K is not on the finite screen, chi vanishes
in a neighborhood, so the two formulas agree with x-Q. Thus X is
smooth as a vector field on Omega_R, including around and beyond the
free tips. Its different one-sided values occur only across the actual
Dirichlet screen. There is no interior interface distribution. One may
equally regard X as a smooth field on the cut completion up to each
open face, with its explicitly retained corner limits. No Euclidean
Lipschitz extension across the screen is being asserted or used.

Away from the screen its derivative is either I or

    DX=I-c tensor grad chi,  |DX-I|<=C_chi D/(epsilon R). (6)

Here the convention is (DX)_(j i)=partial_i X_j. The bound tends to
zero uniformly as R grows. The vector field equals x-Q near both tips
and near infinity, and |X|<=|x-Q|+D everywhere.

Let nu be the outward normal of the fluid on the indicated face, so
it points into the excluded screen from that fluid side. Every face
has the required sign, as follows. The words inner and outer mean
the side in K and the side outside K, respectively:

    face                 nu                    X.nu
    panel, inner         -n                    -abD
    panel, outer          n                    -abD
    lower leg, inner     -e_plus                 0
    lower leg, outer      e_plus               -bD chi
    upper leg, inner     -e_minus                0
    upper leg, outer      e_minus              -aD chi. (7)

For the panel this follows from (3) and chi=1. On either leg x-Q is
parallel to that leg; the other values follow directly from c in (1).
Thus the sign holds on all of both finite leg faces, including their
cutoff-transition portions. It is not an illumination-side condition.

This construction incorporates the two scales directly. The correction
to a dilation has size D but changes only over distance comparable to R.
No fixed-separation family theorem, finite reflection expansion, or
truncation of a returning wave is needed.

2. Local domains and the complete vertex fluxes.

For the initial argument take f in C_c^infinity(Omega_R). The outgoing
solution U exists: the free field -integral Phi(x,y)f(y)dy solves
(Delta+1)V=f, and V+D_T[-V|T] gives U by the finite-R part of native9b.
It is homogeneous near all screen vertices and has the Friedrichs
condition there. Ordinary boundary reflection gives smoothness up to
an open face away from the vertices.

Here is the local expansion needed to justify removal of the vertices.
In a sector 0<vartheta<omega with homogeneous Helmholtz equation and
zero traces, expand in the angular Dirichlet functions
sin(m pi vartheta/omega), m>=1. Their radial equations have regular
solutions J_(m pi/omega)(rho). The other independent radial solution
has a rho^(-m pi/omega) leading term and is excluded by finite gradient
energy. Choosing a sufficiently small circle on which the H^1 solution
has an L^2 trace determines the regular coefficients. On a smaller
concentric sector, the Bessel power series gives convergence of the
series with first derivatives. To see the relevant convergence bound,
the regular radial factor of order nu has ratio bounded by
C(rho/rho0)^nu for 0<rho<rho0/2, with the corresponding factor nu/rho
after differentiation; the angular L^2 coefficients on rho0 are square
summable and this geometric factor sums all orders. A smaller rho0
can avoid zeros of every radial denominator, using the power series
for the large orders and continuity for the finitely many small ones.
Consequently, if lambda=pi/omega,

    U=O(rho^lambda), grad U=O(rho^(lambda-1))             (8)

at a node. Constants in this local expansion may depend on the given
solution and fixed R; only the limiting flux is being taken here.

At A the two sector angles are 5pi/4-phi and 3pi/4+phi. At B they are
5pi/4+phi and 3pi/4-phi. All four are strictly less than 2pi; their
smallest exponent is at least 12/17>1/2 on the whole allowed open
angle range, and therefore also on the chosen compact subinterval.
The one-sided values of X at each node are finite. In any Rellich flux
quadratic in grad U with a bounded vector coefficient, integration on
a circle of radius delta costs at most C delta^(2lambda-1), which
tends to zero. Terms containing U grad U or U^2 tend to zero as well.
Every local sector is included separately; their common physical vertex
is not an identification of the two fluid sectors.

At a free tip E, take polar coordinates centered at E, with the screen
ray pointing along vartheta=0 and vartheta=2pi. Let e be the outward
leg direction, so the screen ray points along -e. The same expansion
now gives

    U=A_E sqrt(rho)sin(vartheta/2)+V_E,
    V_E=O(rho), grad V_E=O(1).                           (9)

The coefficient A_E is the coefficient of the actual leading term,
so it includes the normalization of J_(1/2). In the punctured domain
the normal on the small circle is -e_rho. By (4)--(5),

    X(E)=lambda_E e,   lambda_E=|E-Q|>0,
    X(x)=X(E)+(x-E) near E.                             (10)

Use the local Cartesian axis pointing along the slit ray -e, so the
constant part in (10) is -lambda_E times that axis. For
U0=A_E sqrt(rho)sin(vartheta/2), direct differentiation gives

    |grad U0|^2=|A_E|^2/(4rho),
    partial_nu U0=-A_E sin(vartheta/2)/(2sqrt(rho)),
    X(E).grad U0=lambda_E A_E sin(vartheta/2)/(2sqrt(rho)),
    X(E).nu=lambda_E cos(vartheta).

The leading small-circle flux is therefore

    2 Re[(X(E).grad conjugate(U0)) partial_nu U0]
                  -(X(E).nu)|grad U0|^2
             =-lambda_E |A_E|^2/(4rho).

Integrating over 0<vartheta<2pi yields exactly

    -pi lambda_E |A_E|^2/2 <=0.                         (11)

All remainder and mixed terms from (9) tend to zero: their largest
integrated mixed order is O(sqrt(rho)). The O(rho) part of X, the
mass term, and terms U partial_nu U also tend to zero. This includes
a fixed constant imaginary phase in the multiplier, regardless of
its size for fixed R. The limit is nonzero in general; it is not
discarded by a false normal-L^2 assertion. On either open face near
a tip, X.nu is exactly zero, so the face integrand X.nu|partial_nu U|^2
is identically zero there even though the normal derivative can behave
like rho^(-1/2). Near the nodes it is integrable by lambda>1/2.

It follows that integrating the classical identity on the cut domain
with small circles removed is legitimate. Its face terms have the
sign (7), its node circles tend to zero, and its two tip circles have
the nonpositive limits (11). If one cuts further along boundary K
beyond the actual tips to create ordinary Lipschitz pieces, all such
artificial interface fluxes cancel, since X=x-Q and U is smooth across
those interfaces. No extra physical boundary is introduced.

3. Interior positivity and the full outgoing exterior.

Write L=Delta+1. For a real smooth vector field X, a real constant beta,
and alpha=1/2 define

    M U=X.grad U+alpha U-i beta U,
    J=2 Re[(X.grad conjugate(U)+alpha conjugate(U)
                        +i beta conjugate(U)) grad U]
                       +X(|U|^2-|grad U|^2),
    B_X(U)=2 Re sum_(i,j)(partial_i X_j)(partial_i U)
                                             (partial_j conjugate(U))
             +(1-div X)|grad U|^2+(div X-1)|U|^2.

Differentiating each product, with mixed second derivatives canceling,
gives the exact identity

    2 Re(conjugate(M U) L U)=div J-B_X(U).               (12)

For example, differentiating the X.grad term gives the displayed
2 Re derivative-of-X term, and its second-derivative contribution is
X.grad |grad U|^2, which cancels the corresponding derivative of
-X|grad U|^2. Differentiating X|U|^2 and the alpha term gives the
divergence coefficients in B_X. The constant beta contributes only
the current divergence. This proves the complete form of [CWGSS,
Lemma 2.1] that is used in the interior.

On the inner region B_X(U)=|grad U|^2+|U|^2. On the outer region put
g=grad chi. Formula (6) gives exactly

    B_X(U)=(1+c.g)|grad U|^2
             -2 Re[(c.grad U)(g.grad conjugate(U))]
             +(1-c.g)|U|^2.

In particular

    B_X(U)>=(1-3D|g|)|grad U|^2+(1-D|g|)|U|^2.

Increasing R0 once ensures 3D||grad chi||_infinity<=1/2, and hence

    B_X(U)>=(|grad U|^2+|U|^2)/2                         (13)

everywhere on the full cut domain, uniformly in all the parameters.

Choose S=H R so that the sphere |x-Q|=S encloses the screen, the force,
and the desired observation ball. H is fixed after the source and
observation multiples. At this sphere X=x-Q. Take beta=S in (12).
The outward sphere flux is

    J.nu=S(|partial_r U-iU|^2-|grad_tan U|^2)
                                  +Re(conjugate(U)partial_r U),        (14)

where r=|x-Q| and grad_tan is the Euclidean tangential gradient on
the sphere. Its integral is nonpositive for any outgoing solution
homogeneous outside that sphere. Here is a proof retaining the entire
two-dimensional tail. On the exterior use X=x-Q and beta=r in the
same differentiated identity. Differentiating beta introduces
2 grad beta.Im(conjugate(U)grad U) on the divergence side of (12),
so for L U=0 the resulting identity is

    div J_ext=|partial_r U-iU|^2+|grad_tan U|^2 >=0.      (15)

Its sphere flux at radius S is (14). For an outgoing homogeneous field
outside a ball, Green's formula on a fixed enclosing circle, or its
full outgoing Fourier-Hankel expansion, gives

    U(r,vartheta)=r^(-1/2)exp(ir)(a(vartheta)+O(r^(-1)))

with the differentiated estimates needed in (14), and smooth angular
amplitude a. These estimates can also be obtained by putting the
compact circle Cauchy data into the free Hankel representation and
differentiating its uniformly separated kernel expansion. Thus the
integral of J_ext.nu at radius T tends to zero as T tends to infinity.
The two squared terms in (15) are integrable there: each is O(r^(-3)).
Integrate (15) on S<r<T and pass to infinity to obtain the exact sign

    integral_(r=S) J.nu
       =-integral_(r>S)(|partial_r U-iU|^2+|grad_tan U|^2) <=0.          (16)

This is precisely [CWGSS, Lemma 2.4] with d=2,k=1,alpha=1/2,
and its complete proof from their Lemma 2.3 is reproduced here.
It contains the whole outgoing field, including both Cauchy components
and its infinite spatial tail. There is no finite-time or ray truncation.

On an open Dirichlet face U and its tangential derivative vanish, so
the flux from (12) is X.nu|partial_nu U|^2. Integrating (12) on r<S
with the four vertices removed, and then using (7), (11), (13), and
(16), gives

    (1/2)||U||_(H^1({r<S}\T_R))^2
        <=2 |integral_(r<S) conjugate(M U) f|.

Since |X|<=S+D and beta=S,

    ||M U||_L2 <= (2S+D+1/2)||U||_H1.

It follows that

    ||U||_(H^1({r<S}\T_R)) <= C S ||f||_L2.             (17)

The constants are uniform for large R because D/S is bounded and
tends to zero. Every source and observation ball of fixed multiples
of R fits into such a circle with H fixed, since |Q|<=C_Q R.
Complex conjugation proves the identical incoming estimate. The
calculation applies to the full finite-screen solution; repeated
diffraction or reflection paths cannot add an omitted term to it.

4. Exact extension to the supported energy dual.

First extend (17) to compactly supported L^2 forces by approximation
with C_c^infinity(Omega_R) forces. Their solutions are Cauchy in H^1
on every fixed multiple of the R-ball by (17). The limits have the
weak equation and the zero-Dirichlet form condition. Their outgoing
condition is retained as follows. Take a compact spatial cutoff zeta
equal to one on the screen and force. On its smooth exterior transition
annulus the solutions are homogeneous, and

    L[(1-zeta)U_j]=-[Delta,zeta]U_j.                     (18)

Because zeta is one on a neighborhood of the whole screen, the left
side extends by zero across the screen to a whole-plane locally H^1
field. Thus (18) is a whole-plane identity without a boundary source.
The right-hand sides converge in L^2 on that annulus. The whole-plane
outgoing free inverse applied to these compact loads reconstructs the
left side; this follows from free outgoing uniqueness. Its local
continuity follows directly from the local L^1 integrability of the
Hankel kernel and its first derivatives, whose singularities are
logarithmic and O(1/|x-y|), respectively. It preserves the outgoing exterior
of the limit. Equivalently the Cauchy data on an enclosing circle
converge in H^(1/2) and H^(-1/2) and retain the outgoing DtN relation.
The same reasoning will apply below to energy-dual approximations.

To obtain the negative-input estimate without applying a gradient
multiplier to an H^(-1) load, use incoming adjoint duality first. Let
f and g initially be smooth compact loads, with u=R_+ f outgoing and
v=R_- g incoming. Green's formula gives

    integral u conjugate(g)=integral f conjugate(v).     (19)

There are no inner face terms because both traces vanish. At a node
the small-circle Wronskian tends to zero by (8), and at a tip it tends
to zero by (9). At infinity u and conjugate(v) are both outgoing;
their leading radial Wronskian cancels and the integral tends to zero.
This proves (19) directly on the actual domain, with no assumed
resolvent mapping on higher operator-power domains.

Fix an observation ball B_(H1 R), and let g be an arbitrary smooth L^2
test supported there. Let lambda_R be a real compact cutoff equal to
one near the support of f, with derivatives O(R^(-j)), supported in
a fixed larger R-ball. The multiplier estimate (17) for v gives

    ||lambda_R v||_H <= C R ||g||_L2.

Using (19) and the energy-dual norm of f, and then density in the
observation L^2 space, yields

    ||u||_(L^2(B_(H1 R)\T_R)) <= C R ||f||_(H_R^*).      (20)

All source and observation radii can be enlarged by fixed factors;
thus the estimate is available on the nested balls needed next.

For completeness, this dual norm controls every supported element of
H_R^*, not only forces presented by one convenient decomposition.
The space C_c^infinity(Omega_R) is dense in H_R^*: by the Riesz map,
F(v)=(w,v)_H for w in H_R; approximating w in H_R by smooth compact
w_j makes (1-Delta)w_j smooth compact loads converging in H_R^*.
For a supported F multiply these approximants as distributions by a
real cutoff lambda_R equal to one on a neighborhood of its support.
They then have support in a fixed larger R-ball and still converge to F,
because multiplication by lambda_R is uniformly bounded on H_R and
F(lambda_R v)=F(v). The last equality follows first on test functions
from distributional support and then by density. In particular their
dual norms converge to ||F||; no support-dependent representation is
being silently substituted for the specified dual norm.

We upgrade (20) by a weak energy test. For a smooth real cutoff xi_R
equal to one on the target ball and supported in a larger R-ball,
let w=xi_R u. The test xi_R^2 u is a compact zero-Dirichlet form vector.
Integration of the weak equation gives the exact real identity

    ||grad w||_2^2-||w||_2^2
         =-Re F(xi_R^2 u)+||u grad xi_R||_2^2.           (21)

Multiplication by xi_R is uniformly bounded on H_R, so

    |F(xi_R^2 u)|<=C ||F||_(H_R^*) ||w||_H.

Applying Young's inequality in (21), and using (20) on the larger
ball, proves

    ||xi_R u||_H <= C(||u||_(L^2(support xi_R))+||F||_(H_R^*))
                              <= C R ||F||_(H_R^*).     (22)

Initially this applies to the smooth supported approximants just
constructed, with their full dual norms. Their differences satisfy
the same bound. They converge in H^1 on all required compact regions
to a solution for F. The argument (18), on an annulus outside all
supports, proves it is outgoing. Every compact localization remains
in H_R by closure. Uniqueness is the homogeneous outgoing uniqueness
from native9b. Incoming forces are handled by conjugation. This proves
(I), including its cutoff formulation. No H^2 estimate at a tip or
unbounded smoothing of the full resolvent occurs in this argument.

Translate Q and K by tau n in (1)--(5). The entire construction, its
tip coefficients, and its derivative bounds are unchanged. The bounded
translation only changes |Q|<=C_Q R by a uniform harmless amount for
large R. This proves the stated uniformity in tau without assuming a
shape derivative for arbitrary forces.

5. The whole common-trace inverse, and the actual residual.

Let g be any element of V_(R,tau). By the quotient definition choose
a common global H^1 lift L0 with ||L0||_H1<=2||g||_V. The case g=0
is immediate. All screens are contained in a fixed annulus
c_*R<=|x|<=C_*R for large R, uniformly in the parameters; this is
also part of native9b's actual geometry. Choose a smooth annular
cutoff eta_R equal to one on a neighborhood of every allowed screen,
supported in a slightly larger annulus, with derivatives O(R^(-j)).
Set Lg=eta_R L0. Then

    Tr_T Lg=g,  ||Lg||_H1<=C||g||_V,
    F_g=(Delta+1)Lg,
    F_g(v)=-integral grad Lg.grad conjugate(v)
                              +integral Lg conjugate(v),
    ||F_g||_(H_R^*)<=||Lg||_H1.                         (23)

This force is supported in a fixed R-ball and is a legitimate energy
functional even though Lg itself has a nonzero boundary trace. If
U_g=R_+ F_g, then U_g-Lg is outgoing, solves the homogeneous Helmholtz
equation in Omega, and has common trace -g. Its zero-trace condition
after adding the lift is exactly the Friedrichs form condition.
Finite-R uniqueness therefore gives

    D_T[-g]=U_g-Lg.                                    (24)

Equations (22)--(24) prove (II). In a fixed central ball Lg vanishes
for all sufficiently large R, so that (24) also gives its central
H^1 estimate without inserting any artificial boundary control.

For the specified actual residual e_R=e_far+e_cl^(1), native fact
9b5f259c2bbd5308 gives

    ||e_R||_V <= C R^(-3/2)sqrt(log(2+R)).                (25)

This is the full common lift estimate, including all four new tails
and all original far-leg tails. It includes their common values at the
two nodes. Apply (23)--(24) to g=e_R. The actual field

    W_R=D_T[-e_R]=R_+[(Delta+1)L_(e_R)]-L_(e_R)          (26)

therefore satisfies, on any fixed central real ball B_b,

    ||W_R||_(H^1(B_b))<=C_b R^(-1/2)sqrt(log(2+R)).      (27)

All ingredients in (26) are on the actual whole domain. The force
can meet any portion of the screen, and no particular outgoing symbol
or angular bandwidth is assumed for the inverse used there.

The field W_R solves homogeneous Helmholtz on central balls of any
prescribed fixed radius for large R. Interior estimates on nested balls
give the same bound for every preselected finite number of its spatial
derivatives, including their suprema. One elementary derivation begins
by testing with a squared compact cutoff to bound grad W by its L^2
norm on a larger ball. Difference quotients commute with Delta+1 in
the interior, so iteration gives every integer local Sobolev order;
Sobolev embedding then gives the claimed derivative suprema. The balls
and the number of iterations are fixed before R grows.

The native trace covariance and uniqueness imply the exact relation

    W_(R,tau)(x)=exp(i eta tau)W_(R,0)(x-tau n),
    partial_tau W_(R,tau)
          =exp(i eta tau)(i eta-n.grad)W_(R,0)(x-tau n). (28)

This retains the variation of the full inverse under translation.
Enlarging each central ball by T0+2 in (27) controls the value, the
first translation derivative, and any prescribed fixed spatial
derivatives in (III). There is no differentiation of a frozen current.

6. Full signed modes, complex balls, and the physical source interface.

We include the norm argument to specify precisely what the central
estimate controls. If a regular frequency-one Helmholtz field f is
defined on B_B, angular separation and finite energy at zero give the
full signed expansion f=sum c_j psi_j. Write q=|j|. On the real disk
the Bessel power series gives

    psi_j(r,vartheta)=r^q exp(ij vartheta)(1+epsilon_q(r)),
    |epsilon_q(r)|<=exp(B^2/(4(q+1)))-1.

For all sufficiently large q this is at most 1/2 uniformly on r<=B.
Angular orthogonality followed by integration on B/2<r<B yields

    |c_j|<=C_B sqrt(q+1) B^(-q-1)||f||_(L^2(B_B)).       (29)

For the remaining finite orders the radial integral of |psi_j|^2 is
strictly positive and gives a finite constant of the same required
type. Thus for every a<B the complete sum in X_a is bounded by
C_(a,B)||f||_L2. No positive or negative coefficient is omitted.

In independent complex coordinates z1,z2 the power series of psi_j
has leading factor (z1+i z2)^q for j>=0 and (z1-i z2)^q for j<0,
and subsequent factors of z1^2+z2^2. For |z|<=K this implies

    |psi_j(z)|<=exp(K^2/4)(sqrt(2)K)^q.                 (30)

Indeed q!/(q+l)!<=1 in the absolute lth term of the radial factor,
so its sum is at most exp(|z1^2+z2^2|/4)<=exp(K^2/4).
Taking B>sqrt(2)K in (29) makes the entire series uniformly absolutely
convergent on the complex ball. It agrees with the real solution and
defines its holomorphic extension there, with Z_K norm bounded by the
same central L^2 norm. The identical argument applies to each real
derivative, since it still solves Helmholtz on a slightly smaller disk.
Choose B>max(a,sqrt(2)K)+T0+3 and use (27)--(28). This proves all
the full-mode and complex-ball claims in (III).

It remains to identify the controlled field in the actual physical
source equality. The bilinear inverse identity of native9b gives

    D_T[-e_R](x)=-<A_R^(-1)Phi_x,e_R>.

Its complete finite-source identity is

    s_T[p]-g_R=(v_*-g_R)+F_R
                    -<A_R^(-1)Phi_x,h_minus+h_plus+e_R>.               (31)

Substituting the controlled actual field (26) into (31) proves (IV).
The predecessor gives O(R^(-1/2)) for v_*-g_R and O(R^(-5/4)) for
F_R, including the indicated derivatives and full norms. Adding (III)
therefore bounds E_R as asserted. The exact tip pair is still the
first term on the right of (IV). Nothing in (25)--(27) applies to
that pair: native9b exhibits a strictly positive limiting unweighted
L^2 mass of h_minus on an opposite-leg window where h_plus vanishes.
It has neither been omitted nor absorbed into e_R.

Finally under y=k O^T x the Laplacian transforms by
Delta_x+k^2=k^2(Delta_y+1). For fixed k, dilation and rotation identify
the local energy and supported-dual spaces with fixed multiplicative
norm factors; an arbitrary fixed physical multiple of R corresponds
to another fixed normalized multiple of R. The input plane is exactly
exp(ikd.x), and the single-layer normalization is the one in native9b.
Every fixed physical spatial derivative contributes only powers of k
and rotation entries. Equation (28) with tau=k sigma gives the
displayed physical translation derivative. Physical regular modes
(2/k)^q q!J_q(k|x|)exp(ij arg x) correspond to normalized modes with
weight ka and unit-modulus rotation factors. A fixed physical complex
ball maps to a fixed normalized complex ball. The powers of R in all
assertions therefore remain unchanged.

The full supported-force exponent beta=1 and its corrected-residual
consumer are now established at author-proof level as one complete
unit. This proof does not assert that the unpaid actual tip response
is small or that the original obstacle problem has been solved.

## Exact structured references

```json
[
  {
    "key": "CWGSS20",
    "authors": [
      "Simon N. Chandler-Wilde",
      "Euan A. Spence",
      "Andrew Gibbs",
      "Valery P. Smyshlyaev"
    ],
    "title": "High-frequency bounds for the Helmholtz equation under parabolic trapping and applications in numerical analysis",
    "arxiv": "1708.08415v5",
    "year": 2020,
    "cited_for": "Lemmas 2.1, 2.3 and 2.4: local multiplier identity and the d=2, k=1, alpha=1/2 full outgoing-sphere inequality; needed forms re-derived. No obstacle resolvent theorem is imported."
  }
]
```

