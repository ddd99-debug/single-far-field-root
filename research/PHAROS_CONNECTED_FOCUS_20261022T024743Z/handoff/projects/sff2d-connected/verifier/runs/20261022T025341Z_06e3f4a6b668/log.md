started_at_utc: 2026-10-22T02:53:41.166595+00:00
command: /home/ddd/src/Pharos/runtime/venv/bin/codex exec --model gpt-6-astra --config 'model_reasoning_effort="max"' -C /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier --skip-git-repo-check -c 'mcp_servers.pharos={command="python3",args=["-m","pharos.gateway"],env={PHAROS_ROLE="verifier"}}' --dangerously-bypass-approvals-and-sandbox -

OpenAI Codex v0.153.4
--------
workdir: /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
model: gpt-6-astra
provider: openai
approval: never
sandbox: danger-full-access
reasoning effort: max
reasoning summaries: none
session id: 01a16187-5ce1-7362-8760-f4964f797ac0
--------
user
Run_id: 20261022T025341Z_06e3f4a6b668. Statement: # Full three-edge inverse and the corrected-residual consumer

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
. Proof:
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


Use AGENTS.md to verify the above proof for the statement. Write the verification JSON to this exact path: /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier/runs/20261022T025341Z_06e3f4a6b668/verification.json.
codex
I’ll use the three required verification skills to check the proof in order, validate its cited sources, and write the verdict JSON to the specified path.
exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/verify-sequential-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
---
name: verify-sequential-statements
description: Verify a markdown proof in the order it is written. Use when the task is to check local correctness, theorem applicability, and reasoning gaps statement by statement through a paper-style proof.
---

# Verify Sequential Statements

Check each statement and subproof in order and log all local issues.

## Input Contract

Assume:

- `Proof` is markdown text.
- The proof is written in good mathematical order.
- `Statement` contains the target theorem statement and its hypotheses.

Do not split the proof with utility code. Read the markdown in order and use its own structure.

## Procedure

1. Extract the assumptions and hypotheses from `Statement` before checking the proof.
2. Iterate through the statements/subproofs in the order they appear in the markdown.
3. For each item, determine a location key:
   - use the displayed theorem/lemma/claim heading if present,
   - otherwise use a local textual locator such as `proof paragraph 2`.
4. Check local reasoning:
   - Is the inference valid?
   - Are assumptions stated and sufficient?
   - Is each theorem application valid in context?
   - Are there skipped or hand-wavy steps?
5. Pay special attention to assumptions that an object exists or satisfies a property — sometimes such an object has not been constructed, or it exists but has not been proved to satisfy the claimed property.
6. Audit whether the assumptions from `Statement` are actually used in the proof.
7. If some assumptions seem unused, do not assume they are harmless. Reason carefully about whether:
   - the assumption is truly redundant, or
   - the proof is silently omitting a necessary use of it and therefore has a gap or error.
8. Classify findings:
   - `critical_error`: logical contradiction, invalid theorem use, false implication.
   - `gap`: missing derivation, vague justification, unsupported step, or suspiciously unused assumptions whose role is not justified.
9. Also apply the **Hard Prohibitions** defined in the verifier contract (`agents/contracts/verifier.md`, "Hard Prohibitions to enforce"): P1 (citing `problem.md` / `data/<NAME>.md` as a substantive math source), P3 (an unproven conditional premise with no same-paragraph `fact_id` citation), P5 (a vague gesture at a "well-known"/"classical" result without a specific citation), and P6 (a statement that is not self-contained). Do not restate or fork the prohibition wording here — read and apply it from the contract so there is a single source of truth. These prohibitions are strictly additive: they only ever add findings (reject more), never remove them.
10. Keep each checked item in context for the synthesis step. You persist nothing —
   the verifier is stateless; the worker does all writing.

## Output Contract

Produce one record per checked item, kept in context for synthesis:

```json
{
  "location": "Lemma 3",
  "status": "checked",
  "critical_errors": [
    {"location": "Lemma 3", "issue": "Incorrect implication from A to B."}
  ],
  "gaps": [
    {"location": "Lemma 3", "issue": "Missing justification of boundedness."}
  ]
}
```

## Tools

- None — pure reasoning over the proof; findings stay in context.

exec
/bin/bash -lc "pwd && rg --files -g AGENTS.md -g GUIDANCE.md -g '9b5f259c2bbd5308.md' -g glossary.json .." in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
/home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
../expert_guidance/GUIDANCE.md
../materials/history-preservation-20261021/archive/AGENTS.md
../fact_graph/facts/9b5f259c2bbd5308.md
../materials/rethlas-history-20261021/snapshots/2D_ROOT_R017/research/CB2D_UNIQUENESS/rounds/R017/native/C/AGENTS.md
../materials/rethlas-history-20261021/snapshots/2D_ROOT_R017/research/CB2D_UNIQUENESS/rounds/R017/native/generation/AGENTS.md
../materials/rethlas-history-20261021/snapshots/2D_ROOT_R017/research/CB2D_UNIQUENESS/rounds/R017/native/P/AGENTS.md
../materials/rethlas-history-20261021/snapshots/2D_ROOT_R017/research/CB2D_UNIQUENESS/rounds/R017/native/R/AGENTS.md

exec
/bin/bash -lc 'cat ../fact_graph/facts/9b5f259c2bbd5308.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
---
fact_id: 9b5f259c2bbd5308
problem_id: sff2d-connected
author: max
predecessors: []
glossary_introduces: {}
external_refs: [{"key": "NAA19", "authors": ["Matthew A. Nethercote", "Raphael C. Assier", "I. David Abrahams"], "title": "Analytical methods for perfect wedge diffraction: a review", "arxiv": "1905.10562", "year": 2019, "doi": "10.1016/j.wavemoti.2019.102479", "cited_for": "Exact coefficient-one Dirichlet wedge Sommerfeld contour and convergent plane series, full slit Fresnel solution, and line-source Bessel Green series. Full formulas and time/source/normal/finite-energy conventions are expanded in the proof. No uniform finite-screen theorem or GTD/UTD estimate is imported.", "grounding": "Two search_arxiv_theorems queries, for the complete wedge Green assertion and the exact author/title/Macdonald mechanism, returned unrelated results; no Matlas theorem ID is invented. The specified primary PDF and TXT were read directly, and the official arXiv page confirmed v1 is the listed version.", "journal": "Wave Motion 93 (2020), 102479", "paper_id": "arXiv:1905.10562v1", "source_pdf_sha256": "56e9ae2a4dcbe4a09b79fbebb7906fac6f557c44da8fa9a6ae254401fe2a20f0", "theorem_id": "Equations (2.13)-(2.14), (5.1)-(5.16), Appendix A (A.1)-(A.11)", "url": "https://arxiv.org/abs/1905.10562v1", "version": "v1"}, {"key": "DLMF-Bessel", "authors": ["NIST Digital Library of Mathematical Functions"], "title": "Bessel Functions, Chapter 10", "cited_for": "10.32.4: the exact two-integral representation of I_l for real positive argument, displayed in the cone-kernel derivation; 10.6.1: C_(l-1)+C_(l+1)=2l C_l/z for J and H; 10.16.1: J_(1/2)=sqrt(2/(pi z))sin z and J_(-1/2)=sqrt(2/(pi z))cos z with the corresponding Y formulas; 10.17.5 and 10.17(ii)-(iii): fixed-order outgoing Hankel expansion and differentiated remainders giving e^(-ir)Phi and e^(-ir)Phi' symbols of order -1/2 on r>=c>0. Uses are restricted to these displayed scalar identities, not angular-order-uniform estimates.", "url": "https://dlmf.nist.gov/10", "urls": ["https://dlmf.nist.gov/10.32.E4", "https://dlmf.nist.gov/10.6.E1", "https://dlmf.nist.gov/10.16.E1", "https://dlmf.nist.gov/10.17.E5", "https://dlmf.nist.gov/10.17.ii", "https://dlmf.nist.gov/10.17.iii"]}]
---

## statement
Fix k>0, d in S^1, T0>0, and a closed interval I_theta contained in
(pi/6,pi/3). Let O be the rotation with O(1,0)=d. The definitions below
are in normalized coordinates y=k O^T x, at frequency one; the physical
objects are their images under k^(-1)O. Choose theta in I_theta and
L_minus,L_plus in [1/32,1/16]. All constants below can be chosen uniformly
in these choices and in |tau|<=T0. Put

 phi=theta/2, eta=cos(phi), h=sin(phi),
 n=(eta,h), t=(-h,eta), u=(cos(theta),sin(theta)),
 r=R/(1+cos(theta)), P=r u, ell=sqrt(r)/(4eta), D=2ell,
 A=P-ell t, B=P+ell t,
 e_minus=(1,-1)/sqrt(2), e_plus=(1,1)/sqrt(2),
 M_e=L_e R, V_minus=A, V_plus=B, E_e=V_e+M_e e_e.

Here e ranges over minus,plus, and R is a sufficiently large positive
parameter. Define the complete three-edge arc

 Gamma0=[A,B], Gamma_e=V_e+[0,M_e]e_e,
 T_R=Gamma0 union Gamma_minus union Gamma_plus,
 T_(R,tau)=T_R+tau n, Omega_R=R^2\T_R.

The incident field is p(y)=exp(iy1), with coefficient one. Set
Phi(x,y)=i H_0^(1)(|x-y|)/4, so (Delta_x+1)Phi=-delta_y.
J_l, Y_l, H_l^(1)=J_l+iY_l denote the usual Bessel and outgoing Hankel
functions. For an arclength density q on an arc or ray E, write
S_E q(x)=integral_E Phi(x,y)q(y)ds_y, using the dual pairing for a
distributional density and the outgoing improper/Abel limit on infinite rays.

The common trace space V_R is the range of Tr_T:H^1(R^2)->Tr_T H^1(R^2),
with its quotient norm inf{||v||_H1(R2):Tr_T v=f}. Write V_R' for its
continuous complex-linear dual, with bilinear pairing <q,f> and no
complex conjugation. The single-layer trace map is
A_R:V_R'->V_R, A_R q=Tr_T S_T q. The Dirichlet problem uses the Friedrichs
energy condition: after subtracting a local common H^1 lift, a solution
has zero trace on both faces and, after compact localization, lies in the
closure of C_c^infinity(Omega_R) in H^1(Omega_R). At the nodes and tips
the locally finite-energy branch is required. Outgoing means the
two-dimensional Sommerfeld radiation condition. D_T[f] denotes the
outgoing homogeneous Helmholtz solution with common trace f, and
s_T[p]=D_T[-p]. The existence and uniqueness of these objects for each
finite R, and invertibility of A_R, are included in the assertion below;
no uniform estimate of A_R^(-1) as R grows is asserted. For x off T set
Phi_x=Phi(.,x)|T and mu_(R,x)=A_R^(-1)Phi_x.

Here are the exact canonical fields used to specify the finite source.
At V=A,B define the fluid angular interval (mu_V-a_V,mu_V+a_V) by

 mu_A=9pi/8+phi/2, a_A=5pi/8-phi/2, I_A=-pi/8-phi/2,
 mu_B=7pi/8+phi/2, a_B=5pi/8+phi/2, I_B= pi/8-phi/2,
 nu_V=pi/(2a_V), Omega_V=2a_V.

On that sector, in coordinates s=|x-V| and vartheta=arg(x-V)-mu_V, let

 U_V(x)=4nu_V p(V) sum_(m>=1) exp(-i pi nu_V m/2) J_(nu_V m)(s)
       sin(nu_V m(vartheta-a_V)) sin(nu_V m(I_V-a_V)).

The series converges locally in s. Set U_V=0 in the complementary
sector. It is the exact Dirichlet incoming-plane wedge total field,
including its geometric waves. The rays at A are +t,e_minus and at B
are -t,e_plus. Its current j_V,v(s) is the derivative into its nonzero
fluid sector on the ray V+s v. The shadow-side normals of the panel,
lower leg and upper leg are respectively N0=n,N_minus=e_plus,N_plus=e_minus.
On the corresponding supporting line put j0=-2i(e1.N)p, e1=(1,0), and
define the ray defects

 b_V,v(s)=p(V)^(-1)exp(-is)[j_V,v(s)-j0(V+s v)].

In particular b_A=b_A,t and b_B=b_B,-t.

At a free tip E_e put X=(-e_e).(x-E_e), Y=(-N_e).(x-E_e),
rho=sqrt(X^2+Y^2), and omega=arg(X+iY) in (0,2pi). The two choices
of (X,Y) can have opposite orientation in the global plane. Put

 C_F=exp(-i pi/4)/sqrt(pi),
 F(z)=1/2+C_F integral_0^z exp(iv^2)dv, alpha0=pi/4,
 a_-=sqrt(2rho)cos((omega-alpha0)/2),
 a_+=sqrt(2rho)cos((omega+alpha0)/2),
 U_He(x)=p(E_e)[exp(-i rho cos(omega-alpha0))F(a_-)
                  -exp(-i rho cos(omega+alpha0))F(a_+)].

It is the exact slit total field for the ray H_e=E_e-[0,infinity)e_e.
Its current j_He is the sum of the derivatives into the two fluid sides
of the ray. With c=-1/sqrt(2), beta=1/sqrt(2), it is

 j_He(s)=p(E_e)exp(ics){-2i beta[2F(sqrt((1-c)s))-1]
              +2C_F sqrt((1+c)/s)exp(i(1-c)s)}.

Define b_He(s)=p(E_e)^(-1)exp(-is)[j_He(s)-j0(E_e-s e_e)].
For each of the three full supporting lines L, U_L denotes zero on
its shadow side N.(x-V)>0, and p minus its reflection in L on its
exposed side. The reflected plane is p(x-2[N.(x-V)]N).
Write h_e=(U_He-U_Le)|T_R, where L_e supports Gamma_e.

Define a finite current j_* and field v_*=-S_T j_* by

 j_*(A+s t)=j0(A+s t)+p(A)exp(is)b_A(s)
                          +p(B)exp(i(D-s))b_B(D-s), 0<s<D,
 j_*(V_e+s e_e)=j0(V_e+s e_e)+p(V_e)exp(is)b_Ve,e_e(s)
                     +p(E_e)exp(i(M_e-s))b_He(M_e-s), 0<s<M_e.

Define the two original short-panel continuation potentials and their trace

 E_A(x)=p(A)exp(iD) integral_0^infinity Phi(x,B+w t)exp(iw)b_A(D+w)dw,
 E_B(x)=p(B)exp(iD) integral_0^infinity Phi(x,A-w t)exp(iw)b_B(D+w)dw,
 e_cl=(E_A+E_B)|T_R,

and define the four original leg tails by

 e_far=sum_(e=minus,plus) [
   integral_Me^infinity Phi(.,V_e+s e_e)p(V_e)exp(is)b_Ve,e_e(s)ds
  +integral_Me^infinity Phi(.,E_e-s e_e)p(E_e)exp(is)b_He(s)ds ]|T_R.

We also specify the canonical transfer operator independently of this geometry.
For pi<Omega<2pi set nu=pi/Omega and let W_Omega be the wedge
{s>0,0<vartheta<Omega}. Its Friedrichs outgoing Dirichlet Green kernel is

 G_Omega(s,vartheta;w,beta)
   =i nu sum_(m>=1) J_(nu m)(min(s,w))H_(nu m)^(1)(max(s,w))
                              sin(nu m vartheta)sin(nu m beta),

with the distributional or Abel value when necessary. Put
Q_0(s,w)=s^(-1)partial_vartheta G_Omega(s,0;w,pi) and
Q_Omega(s,w)=-s^(-1)partial_vartheta G_Omega(s,Omega;w,pi).
For D>=1, b in C^infinity([D,infinity)), and nonnegative integer m define

 B_m(b)=max_(0<=l<=m) sup_(v>=D) v^(3/2+l)|b^(l)(v)|,
 f_D(w)=exp(iw)b(D+w),
 q_j(s)=integral_0^infinity Q_j(s,w)f_D(w)dw, j=0,Omega,
 J_N(q)=integral_0^1 |q(s)|ds
    +max_(0<=l<=N) sup_(s>=1) s^(3/2+l)|partial_s^l(exp(-is)q(s))|.

Only B_(N+3)<infinity is needed for the Nth estimate. Constants for this
operator are uniform when Omega ranges in any fixed compact subinterval
of (pi,2pi).

Apply the transfer at B in the orientation whose panel face is -t,
source direction is +t and other face is e_plus, multiplying the two
currents by p(A)exp(iD) and using b_A. Denote the resulting currents by
q_B,0 and q_B,+. Apply it at A with panel +t, source -t, other face
e_minus, multiplier p(B)exp(iD) and b_B; call its currents q_A,0 and q_A,-.
The fluid angular orientation is chosen into the exposed sector at each
node; these two local orientations are opposite. Define the finite correction

 F_R(x)=-integral_0^D Phi(x,B-s t)q_B,0(s)ds
        -integral_0^Mplus Phi(x,B+s e_plus)q_B,+(s)ds
        -integral_0^D Phi(x,A+s t)q_A,0(s)ds
        -integral_0^Mminus Phi(x,A+s e_minus)q_A,-(s)ds.

The new residual e_cl^(1) is the restriction to T_R of the sum of exactly
the following four positive tail potentials:

 integral_D^infinity Phi(.,B-s t)q_B,0(s)ds,
 integral_Mplus^infinity Phi(.,B+s e_plus)q_B,+(s)ds,
 integral_D^infinity Phi(.,A+s t)q_A,0(s)ds,
 integral_Mminus^infinity Phi(.,A+s e_minus)q_A,-(s)ds.

These four tails are additional to, and distinct from, e_far.

For a common continuous edge trace f, ||f||_H1(T)^2 denotes the sum of
integral_edge (|f|^2+|partial_s f|^2)ds over the three edges; finite norm
requires common values at the two nodes. For a regular Helmholtz solution
on a central ball, write its full signed expansion

 f=sum_(j in Z) c_j psi_j, psi_j=2^|j| |j|! J_|j|(|x|)exp(ij arg x),
 ||f||_X_a=sum_(j in Z)|c_j|a^|j|, a>0.

Positive and negative coefficients are independent complex numbers.
Let ||f||_Z_K=sup_(z in C^2, |z|<=K)|f(z)| for the holomorphic extension
given by that series, where |z|^2=|z1|^2+|z2|^2 and K>0 is fixed.
The C^1 norm in tau is the supremum of the value norm plus the first
derivative norm. Set

 m=exp(-i pi/4)/sqrt(2pi) integral_(-1/4)^(1/4) exp(iv^2/2)dv,
 g_R(tau,x)=-m exp(i[R+2eta tau])exp(-iu.x),
 M_R=s_T[p]-v_*.

All plane-generated fields, traces and currents at tau are obtained by
translating their arguments by tau n and multiplying by exp(i eta tau).
The layer operator pulls back to A_R without a phase; specifically
mu_(R,tau,x)(y+tau n)=mu_(R,0,x-tau n)(y).

The exact grazing-source correction theorem is the following.

(i) The canonical sources and finite-screen objects just defined exist
in their stated energy/trace classes. Each primary ray defect is locally
integrable, with |b^(l)(s)|<=C_l s^(-3/2-l) for s>=1. For every fixed
N>=0 the entire two-face transfer satisfies

 J_N(q_0)+J_N(q_Omega)<=C_N D^(-3/2)B_(N+3)(b),
 |q_j(s)|<=C D^(-3/2)B_3(b)s^(-2/3), 0<s<=1.

(ii) The exact complete physical trace and correction identities are

 (p+v_*)|T_R=h_minus+h_plus+e_far+e_cl,
 e_cl+F_R|T_R=e_cl^(1),
 M_R(x)=F_R(x)-<A_R^(-1)Phi_x,h_minus+h_plus+e_far+e_cl^(1)>.

More generally, for every H in V_R,
 -<mu_(R,x),H+e_cl>=F_R(x)-<mu_(R,x),H+e_cl^(1)>.
The inverse in these formulas is on the whole finite three-edge screen.

(iii) For every b>0 and every preselected integer N>=0 there are constants
C_(b,N),R_(b,N) such that, for R>=R_(b,N),

 max_(|gamma|<=N) sup_(|x|<=b)|partial_x^gamma F_R(x)|<=C_(b,N)R^(-5/4),
 ||e_cl^(1)||_H1(T_R)<=C D^(-3/2)(D^(-3/2)+R^(-3/2))sqrt(log(2+R)),
 ||e_far||_H1(T_R)<=C R^(-3/2)sqrt(log(2+R)).

There is a common H^1(R^2) lift with norm at most C||f||_H1(T_R),
uniformly for this family. In particular the second bound controls
||e_cl^(1)||_V_R and is O(R^(-3/2)sqrt(log(2+R))). The material trace
derivative for rigid translation is exactly i eta times the trace after
pullback, so the same trace and lift bounds hold with one such derivative.

(iv) Exactly F_(R,tau)(x)=exp(i eta tau)F_R(x-tau n), and
partial_tau F_(R,tau)=exp(i eta tau)(i eta-n.grad)F_R(x-tau n).
For every fixed a,K>0 these imply

 ||F_R||_C1([-T0,T0];X_a)+||F_R||_C1([-T0,T0];Z_K)<=C_(a,K)R^(-5/4).

There is no mode cutoff. The original primary finite source also satisfies
||v_*-g_R||_C1(X_a)+||v_*-g_R||_C1(Z_K)=O(R^(-1/2)). Consequently

 s_T[p]-g_R=(v_*-g_R)+F_R
              -<A_R^(-1)Phi_x,h_minus+h_plus+e_far+e_cl^(1)>.

M_R is s_T[p]-v_*, not s_T[p]-g_R. It has the same exact translation
covariance as F_R, without an asserted smallness estimate.

(v) All conclusions hold at the originally fixed physical k,d under
y=kO^T x. The physical unit plane remains exp(ikd.x), the physical
fundamental solution is (i/4)H_0^(1)(k|x-z|), and physical densities are
k times their normalized counterparts. Physical displacement is
sigma=tau/k along On; differentiating a field gives
k exp(i eta tau)(i eta-n.grad_y) times its untranslated normalized field.
Every fixed number of physical spatial derivatives, and all fixed
physical X_a or complex-ball observation norms, obey the same powers of R,
with constants also depending on k. No uniformity in k->0, in all derivative
orders at once, or at the excluded angle endpoints is asserted.

This is one finite correction with a three-symbol-derivative loss. It
asserts no contraction on an arbitrary trace Banach space, no O(R) bound
for the full three-edge inverse, no estimate forcing the actual paired
response of h_minus+h_plus to zero, and no limit M_R->0. Those inverse
and tip-response estimates, positive thickness, and a pair of physical
smooth obstacles satisfying the original full-far-field problem are
separate, unpaid conclusions.

## proof
This proof has no fact-graph predecessors. All geometric, current and
residual inputs are proved inside this unit. The external canonical
formulas used below are from [NAA]: M. A. Nethercote, R. C. Assier and
I. D. Abrahams, Analytical methods for perfect wedge diffraction: a review,
arXiv:1905.10562v1 (2019), Wave Motion 93 (2020), 102479,
DOI 10.1016/j.wavemoti.2019.102479, Sections 1, 2.1, 5.1--5.2 and
Appendix A. That exact version is the sole version listed on the arXiv
page checked for this proof. Its source convention is expanded below.
Only exact one-vertex formulas are imported, not a finite-screen estimate
or a GTD/UTD approximation. [DLMF] denotes NIST Digital Library of
Mathematical Functions, the exact Bessel identities quoted where used.

1. The finite screen, common traces, and the actual inverse.

Traverse T from E_minus to E_plus. Its graph x1=f(x2) has successive
slopes -1,-tan(phi),1. Thus f is convex and Lipschitz with constant at
most one. It is an embedded arc. The two open graph sides connect around
its endpoints, so its complement is connected. In particular this finite
screen encloses no bounded fluid component. Its points lie at distances
between cR and CR from each fixed central ball, for all sufficiently
large R: the panel center is r u, the panel length is O(sqrt(R)), and
the two legs have positive first component and length at most R/16.
All constants in this paragraph are uniform on I_theta and the stated
length intervals. The three finite lengths tend to infinity.

The following finite-R argument supplies the meaning of the inverse;
none of its operator constants is claimed uniform in R. A common trace
in V_R has a global H^1 lift by its definition. Traces on the two sides
agree. For a solution with that trace, subtracting the lift leaves the
zero-trace Friedrichs form condition in the statement. The local sector
description of a polygonal arc has the same condition: extend by zero
across a zero face, use the half-plane trace criterion there, and near
vertices first truncate the function to be bounded, then use polar
cutoffs of arbitrarily small energy and smooth away from the faces.
Take a diagonal limit after removing the truncation. A point has zero H^1 capacity in two
dimensions, as is seen by the cutoff which is linear in log r on an
annulus; its squared gradient integral is 2pi/|log epsilon|. This does
not permit logarithmically singular solutions, whose gradient energy
is infinite. It supplies the density characterization of the form
condition at the finitely many endpoints and nodes.

For clarity one can obtain A_R by a compact perturbation of the modified
Helmholtz layer. Let A_i be the trace of (-Delta+1)^(-1) applied to
a source supported on T. The quotient Hilbert norm on V_R identifies
V_R' isometrically with the H^1-minimal lift through this Riesz map.
Equivalently, for q in V_R', solve

 integral (grad u.grad conjugate(v)+u conjugate(v))
                   =<q,Tr_T conjugate(v)> for all v in H^1(R^2).

The trace A_i q is the Riesz inverse on the trace quotient. Thus A_i is
an isomorphism V_R'->V_R. Complex conjugation in this energy argument
does not change the bilinear convention for the subsequent layer pairing.

A_R-A_i is compact in these spaces. Here is a local verification of
the smoothing needed for this assertion. A trace-dual source supported
on the compact T is an H^(-1)(R^2) distribution. At high Fourier
frequencies, the difference of the free multipliers
(|xi|^2-1)^(-1) and (|xi|^2+1)^(-1) is of order -4. It therefore maps
H^(-1) to H^3 locally after fixed cutoffs. Near the frequency circle
|xi|=1 the outgoing prescription is the distributional boundary value
(|xi|^2-1-i0)^(-1). The Fourier transform of a compactly supported
H^(-1) distribution is smooth, with every fixed derivative bounded on
compact frequency sets by its H^(-1) norm times a constant depending
on the source support. Pairing this smooth transform with the compact
frequency distribution gives a smooth kernel, with every fixed local
derivative bounded. Consequently the localized difference maps bounded
sets of V_R' to bounded sets of H^3 near T. A further cutoff and the
compact inclusion H^3 into H^1 on a bounded ball make its trace compact
in the quotient V_R. The same description, using the common logarithmic
singularity of the two kernels, gives S_T q in H^1_loc for every q.

It remains to check injectivity. If A_R q=0, u=S_T q has zero common
trace, finite local energy and is outgoing. Testing its weak equation
with a radial cutoff times conjugate(u) gives zero imaginary flux
through every sufficiently large circle. The inner faces contribute
zero because of the Friedrichs condition; the test follows by density
without a vertex boundary term. Outside such a circle u has a convergent
outgoing Fourier-Hankel expansion. Its flux is a positive constant times
the sum of the squared modal coefficients: this follows from
J_n Y_n'-J_n'Y_n=2/(pi r), angular orthogonality and passage from finite
partial sums in the circle energy norms. Zero flux therefore makes all
coefficients zero. The constant-coefficient Helmholtz equation makes u
real analytic in the complement (local separation in a disk retains
only the regular Bessel modes and their convergent power series);
continuation along its connected
complement gives u=0 there. Since u is H^1_loc, it is zero as a whole-plane
distribution. Finally (-Delta-1)S_T q=q as a supported distribution,
so q=0. Fredholm index zero now proves that A_R is an isomorphism.

It follows that D_T[f]=S_T A_R^(-1)f exists, has exactly the prescribed
common trace, and is the unique outgoing energy solution. The same
flux argument proves uniqueness without assuming a layer representation.
Symmetry Phi(x,y)=Phi(y,x), first for smooth sources and then by dual
continuity, implies the bilinear transpose symmetry of A_R and its inverse.
Thus

 D_T[-f](x)=-<A_R^(-1)Phi_x,f>.                         (P1)

No full resolvent smoothing of arbitrary domain indices has been used.
Only a localized difference of two free kernels gained extra regularity
in the compactness argument, not the full Helmholtz resolvent itself.

2. Canonical source and normal conventions, with complete primary residual.

In [NAA] the time factor is exp(-i omega t), the fluid region is
-a<vartheta<a, and its incident plane is exp[-is cos(vartheta-I)].
The total field obeys the finite-energy vertex branch and the outgoing
condition after its geometric waves are removed. For Dirichlet faces,
the exact residue-one spectral function and solution, equations
(2.13)--(2.14), are

 S(z)=nu cos(nu I)/(sin(nu z)-sin(nu I)), nu=pi/(2a),
 U=p(V)/(2pi i) integral_(gamma_++gamma_-)
                        exp(-is cos z)S(vartheta+z)dz.    (P2)

The Sommerfeld contours lie in the decay half-strips of exp(-is cos z),
pass on the incoming-residue side of the single pole at I, and deform
to the two outgoing steepest contours through -pi and pi. The equivalent
locally convergent formula from Appendix A is exactly the U_V series
in the statement. Its coefficient is 4nu and its radial phase coefficient
is exp(-i pi nu m/2). These conditions or that series specify the contour
solution without an arbitrary added incident component.

These formulas also show the locally convergent radial branch is the
Friedrichs branch, not a solution with an added singular vertex source.

The angular intervals in the statement have endpoints
pi/2+phi,7pi/4 at A and pi/4,3pi/2+phi at B. They are the exposed
sectors between their actual rays. In each case mu_V+I_V=pi, so the
unit-vertex solution has incident field p(x)/p(V), and the factor p(V)
in (P2) restores exactly p(x). Also |I_V|<pi-a_V, uniformly
away from equality in this compact parameter set. Both faces are strictly
illuminated. On each exposed side the residue is p minus its reflected
plane. Its derivative into that fluid side, namely in direction -N,
is -2i(e1.N)p. The other sector has zero total field. Therefore the
distributional normal-current source is positive j delta_ray, and the
layer representation has the sign U=p-Sj because (Delta+1)Phi=-delta.

For later use, here is the exact remainder estimate behind the primary
symbols, rather than only a far-field diffraction coefficient. Removing
the geometric residues in (P2) and setting
z=v+i log(sec v-tan v), -pi/2<v<pi/2, gives [NAA (5.1)--(5.5)]

 p(V)exp(is)/(2pi i) integral_(-pi/2)^(pi/2)
  exp[-s sin v tan v]
  [S(vartheta+pi+z)-S(vartheta-pi+z)](1-i sec v)dv.        (P3)

In a fixed neighborhood of either face the remaining spectral factors
and their angular derivatives are pole-free. Normal differentiation
introduces 1/s. On |v|<=s^(-2/5), expand the analytic factor and rescale
v=s^(-1/2)t; sin v tan v=v^2+O(v^4). Gaussian moment integrals bound
each Taylor remainder and its fixed s derivatives. On the complement,
sin v tan v>=c s^(-4/5); the exponential bounds the endpoint growth of
the spectral factor and sec v. Derivatives with respect to s insert
powers of sin v tan v, hence each costs precisely s^(-1). After removing
exp(is) this proves, for every fixed l,

 |b_V,v^(l)(s)|<=C_l s^(-3/2-l), s>=1.                 (P4)

The Bessel series at zero gives U_V=O(s^nu_V) and current
O(s^(nu_V-1)); consequently its defect is locally integrable and lies
in L^p near zero for some p>1. Each whole primary defect has bounded L^1
norm, uniformly in the fixed geometric parameters.

The exact source identity U_V=p-S_WV j_V holds on both sectors, using
zero extension on the complementary sector. One way to justify the
infinite-ray meaning is Green's formula on the wedge with inner radius
epsilon and outer radius H, or first at outgoing complex frequency.
At epsilon the finite-energy Bessel branch makes the Green term tend to
zero. At infinity the single incoming stationary ray has residue one;
the outgoing terms cancel in the Green difference. The pole part of
(P2) must be retained across a geometric transition. Equivalently use
the wedge point-source Green function below and send its source to
infinity in direction I, dividing by its free incident amplitude as
in [NAA Appendix A (A.10)]. This produces (P2), its currents and the
same whole-plane layer identity. For the ray tails in that passage the
combined phase speed is bounded below by 1+e1.v>0, where v is the
ray direction; its range here is a compact subset of (-1,1) after
taking e1.v. A cutoff at ray length H followed by integration in that
combined phase makes the discarded Green tails tend to zero. Thus the
identity is an Abel/improper identity of complete sources, not an identity
for a plane wave cut off on only part of an infinite boundary.

At a tip, [NAA Section 5.1, (5.8)--(5.13)] gives the exact Fresnel
solution in the statement after shifting its slit from angles +-pi
to 0,2pi. In its (X,Y) frame e1=c(-e_e)-beta(-N_e), so the incident
factor is p(E_e)exp[-i rho cos(omega-pi/4)], as required. The two
face values are zero. Direct differentiation using F'=C_F exp(iz^2)
gives the stated sum j_He of the two inward normal derivatives. The
identity F''=2izF' verifies the Helmholtz equation in parabolic
coordinates, and the difference of the two terms is O(sqrt(rho)) at
the tip. Its full incoming source has coefficient one, either by the
same contour residue or by the slit case of the preceding Green formula.
In particular U_He=p-S_He j_He as a complete ray identity.

The Fresnel tail, derived by integration by parts with an Abel factor,
is

 1-F(z)=-C_F exp(iz^2)/(2iz)+exp(iz^2)O(z^(-3)), z->+infinity,

with a differentiated asymptotic expansion to every fixed order. In
j_He-j0 the two s^(-1/2) terms cancel because
beta/sqrt(1-c)=sqrt(1+c). The remaining demodulated term and its lth
derivative have bounds C_l s^(-3/2-l). At zero it is O(s^(-1/2)).
This proves the asserted tip-defect estimates and its bounded whole-ray
L^1 norm. A full line has identity U_L=p-S_Lj0, verified by solving
the one-dimensional normal equation at tangential frequency e1.v:
on the shadow side the layer is p, and on the other side it is the
reflected plane. The sign agrees with the preceding current convention.

There is a crucial actual-geometry cancellation. Put
a=(eta+h)/sqrt(2), b0=(eta-h)/sqrt(2), both in (0,1).
Then t.e_minus=-a, t.e_plus=b0 and e_minus.e_plus=0.
At B, the opposite-leg vector is -D t+s e_minus, s>=0.
Since
 e_minus=(1/a)(-t)+(b0/a)e_plus,
it is in the positive cone between -t and e_plus, which is the
complementary zero sector of U_B. At A the opposite-leg vector is
D t+s e_plus, and
 e_plus=(1/b0)t+(a/b0)e_minus,
so it is in the zero sector of U_A. At the nodes the boundary value is
zero. Both legs also lie on the shadow side of the panel line, since
n.e_minus>0 and n.e_plus>0.

Add the four full canonical source identities at A,B,E_minus,E_plus
and subtract the three full-line identities. On each finite edge their
current is exactly j_* as defined in the statement. Beyond its finite
ends, the geometric line-current parts cancel. What remain are exactly
the two panel defect tails E_A,E_B and the four displayed tails e_far.
Counting the incoming coefficients gives 4-3=1. Consequently, as a
field identity wherever the layers are evaluated (in this line e_far
means its full potential before taking the trace),

 p+v_*=U_A+U_B+U_Hminus+U_Hplus
                  -U_L0-U_Lminus-U_Lplus+E_A+E_B+e_far.  (P5)

On the panel U_A,U_B,U_L0 vanish. On either leg its own node field,
tip field and line field vanish; the other node field and the panel
line field vanish by the proved zero-sector geometry. Taking common
traces in (P5) therefore gives

 (p+v_*)|T=h_minus+h_plus+e_far+e_cl.                    (P6)

These are legitimate common energy traces. The primary densities are
locally L^p for some p>1, hence define the common trace dual by the
one-dimensional H^(1/2) embeddings into each finite L^q. Their finite
layers are H^1_loc by part 1. The h_e are restrictions of the locally
finite-energy canonical fields with their zero face traces, and the
tail traces are proved H^1 below. The source definitions do not introduce
an independent value or point source at a node.

3. Exact two-face transfer and its full finite-regularity estimate.

The proof of the transfer estimate follows. Symbols and numbered
formulas (8)--(19) in this part are local to this part; they will not be
used to cite any other manuscript.

Fix pi<Omega<2pi with Omega in a compact subinterval and put nu=pi/Omega.
In polar coordinates let the fluid wedge be 0<vartheta<Omega, let its
panel face be vartheta=0, and put the source ray at vartheta=pi. Thus the
source ray is the continuation opposite the panel face; it lies in the
fluid sector. The other face is at angle Omega. Write alpha=Omega-pi.

Let G_Omega(x,y) be the outgoing Dirichlet Green kernel, normalized by
(Delta_x+1)G_Omega=-delta_y and the Friedrichs condition at the vertex.
With s_< =min(s,w), s_> =max(s,w), its exact series is

    G_Omega(s,vartheta;w,beta)
       =i nu sum_(m>=1) J_(nu m)(s_<)H_(nu m)^(1)(s_>)
                         sin(nu m vartheta)sin(nu m beta). (8)

The coefficient follows by angular orthogonality and
J_l H_l'-J_l'H_l=2i/(pi s). The radial derivative jump is -1 after
the angular delta is inserted. This is Appendix A (A.8) of [NAA] with its source strength A=-1, in coordinates (0,Omega).

Let Q_0(s,w) and Q_Omega(s,w) be its inward normal derivatives on the
two faces, with source (w,pi). For D>=1 and a smooth b on [D,infinity)
set

    f_D(w)=e^(iw)b(D+w),
    q_j(s)=integral_0^infinity Q_j(s,w)f_D(w)dw,
                           j in {0,Omega}.                (9)

The source amplitude has norm

    B_m(b)=max_(0<=j<=m) sup_(v>=D) v^(3/2+j)|b^(j)(v)|.

For an outgoing current q on a ray define

    J_N(q)=integral_0^1 |q(s)|ds
           +max_(0<=j<=N) sup_(s>=1)
                     s^(3/2+j)|partial_s^j(e^(-is)q(s))|.

The transfer estimate proved below is

    J_N(q_0)+J_N(q_Omega)<=C_N D^(-3/2) B_(N+3)(b),
    |q_j(s)|<=C D^(-3/2)B_3(b)s^(-2/3), 0<s<=1.           (10)

It controls the whole source ray and both complete receiving rays.
The constants are uniform on the stated compact interval of Omega.
They do not depend on an artificial cutoff of either long ray.

3a. Exact grazing kernel, complete geometric term, and zero moments.

Write Phi(r)=i H0^(1)(r)/4 and

    rho_+(s,w,v)=sqrt(s^2+w^2+2sw cosh v),
    C_nu(v)=cosh(nu v),
    H_nu(beta,v)=[cos(nu beta)C_nu(v)-1]
                        /[C_nu(v)-cos(nu beta)]^2.

Define two smooth functions on v>=0 by

    c_0(v)=(1/pi){nu^2[H_nu(2pi,v)-1/(C_nu(v)-1)]
          -(1/4)[H_(1/2)(2pi,v)-1/(cosh(v/2)-1)]},
    c_1(v)=(nu^2/pi)[H_nu(pi+alpha,v)-H_nu(pi-alpha,v)].    (11)

The apparent singularity of c_0 at zero is removable: each subtracted
bracket after multiplication by its squared frequency has principal
part -2/v^2. Both functions and every fixed number of derivatives decay
exponentially. One may use |c_j(v)|<=C exp(-v/2).
Moreover

                  integral_0^infinity c_j(v)dv=0.         (12)

For c_1, use
integral_0^infinity sin(beta)/(cosh x-cos beta)dx=pi-beta
for 0<beta<2pi and differentiate in beta. Its two H integrals are equal.
For c_0, integrate first over [epsilon,infinity). The integral of H_nu(2pi,v) from zero to infinity is -1/nu;
with lower limit epsilon it is -1/nu+O(epsilon). Meanwhile

    integral_epsilon^infinity 1/(cosh(nu v)-1)dv
                       =[coth(nu epsilon/2)-1]/nu.

Each squared-frequency bracket integrates to -2/epsilon+O(epsilon).
Their difference tends to zero. These computations also establish (12)
without separating two divergent integrals at zero.

The exact boundary kernels are

    Q_0(s,w)=sqrt(w)/(2pi sqrt(s)(s+w)) exp(i(s+w))
                 +(1/s) integral_0^infinity
                            c_0(v)Phi(rho_+(s,w,v))dv,     (13)

    Q_Omega(s,w)=-2w sin(alpha)Phi'(rho_-)/rho_-
                 +(1/s) integral_0^infinity
                            c_1(v)Phi(rho_+(s,w,v))dv,
    rho_-=sqrt(s^2+w^2-2sw cos(alpha)).                    (14)

In (13) the first term is the exact one-face slit kernel, not its
large-distance asymptotic. It retains the geometric transition at the
common face. In (14) the first term is the complete direct-plus-reflected
geometric normal derivative. Dropping it would not give the transfer.

Here is a derivation, including the grazing normalization. The heat kernel
of the cone of circumference 2Omega has angular series

    exp[-(s^2+w^2)/(4t)]/(4Omega t)
       [I_0(sw/(2t))+2 sum_(m>=1)I_(nu m)(sw/(2t))cos(nu m delta)].

Insert the integral representation [DLMF 10.32.4, real z>0]

    I_l(z)=(1/pi) integral_0^pi exp(z cos a)cos(l a)da
        -(sin(pi l)/pi) integral_0^infinity exp(-z cosh v-lv)dv.

Summing the second term by the geometric series gives the cone correction

    -(nu/(2pi)) integral_0^infinity B_nu(delta,v)Phi(rho_+)dv,
    B_nu(delta,v)=sin(nu(pi+delta))/(C_nu(v)-cos(nu(pi+delta)))
                +sin(nu(pi-delta))/(C_nu(v)-cos(nu(pi-delta))).

The first integral gives the free geometric images whose angular
separation is less than pi. This identity can first be integrated against
exp(-kappa^2 t), kappa>0, so all heat integrals converge; continuation from
k=i kappa to k=1+i0 selects the outgoing kernel. The last v integrals
converge also at the limiting real frequency.

Odd reflection in a face gives the Dirichlet wedge kernel as the cone
kernel at vartheta-beta minus that at vartheta+beta. Its inward derivative
at zero is (nu/(pi s)) integral B_nu'(beta,v)Phi(rho_+)dv, plus geometric
terms. Since B_nu'=nu[H_nu(pi+beta)-H_nu(pi-beta)], this proves (14).

At beta=pi subtract the same formula for Omega=2pi before taking the
limit. The grazing image terms are identical and cancel. In variables
beta=pi+epsilon and v near zero the singular part of the angular
derivative nu B_nu' is -2(v^2-epsilon^2)/(v^2+epsilon^2)^2,
independent of nu. The unsigned H term alone has the positive sign.
The difference has a smooth limit. This yields c_0 in (13), with no
unpaid grazing pole or residue.

For completeness, the remaining slit kernel follows directly from (8).
At Omega=2pi and beta=pi only m=2l+1 survive in its boundary derivative.
For w<s, put lambda=l+1/2 and

    F_l=J_(lambda-1)(w)H_lambda^(1)(s)
                              +J_lambda(w)H_(lambda-1)^(1)(s).

The Bessel recurrence C_(lambda-1)(x)+C_(lambda+1)(x)
=2lambda C_lambda(x)/x for C=J,H^(1) [DLMF 10.6.1] gives

    [2lambda(s+w)/(sw)]J_lambda(w)H_lambda^(1)(s)=F_l+F_(l+1).

The alternating sum telescopes. Its limiting upper term vanishes when
w<s. The half-order sine/cosine formulas [DLMF 10.16.1] give
F_0=-2i exp(i(s+w))/(pi sqrt(sw)). Substitution into the derivative
of (8) gives sqrt(w)exp(i(s+w))/(2pi sqrt(s)(s+w)). The case w>s
uses the same identity with the smaller argument in J. Continuity at
w=s follows by the Abel limit of (8), or by taking either adjacent
limit; source and target are distinct there. This proves the first term
of (13) entirely in the two-dimensional normalization.

3b. Bounds on the full transfer, with every preselected derivative.

Put A_b=D^(-3/2)B_(N+3)(b). Then
|b^(j)(D+w)|<=A_b(D+w)^(-j) for j<=N+3. Constants below multiply A_b.

First take s>=1. The slit part of e^(-is)q_0 is

    (1/(2pi sqrt(s))) integral_0^infinity
                 exp(2iw)sqrt(w)b(D+w)/(s+w)dw.            (15)

Integrate directly on w<=1. On w>=1 use a smooth split and integrate
twice in exp(2iw). Each differentiated amplitude is bounded by
C A_b s^(-1-j)w^(1/2-l), where j is the number of s derivatives on
1/(s+w) and l is the number of w derivatives. With l=2 this is integrable.
The smooth split supplies bounded terms on [1,2]. Differentiating
s^(-1/2) as well proves the claimed s^(-3/2-N) symbol bounds.

The two remaining kernels have an exact phase substitution. For any
A>0 write

    rho=sqrt(s^2+w^2+2sw(A-1)), z=w+rho-s,
    w=W(s,z,A)=z(2s+z)/[2(As+z)], rho=s+z-W.              (16)

For the diffuse integral A=1+cosh v>=2. Here
0<W_z<=1/2 and (s+z)/2<=rho<=s+z. For the geometric term in (14),
A=1-cos(alpha) is in a fixed positive compact interval; then W_z is
bounded above and below by positive constants, W is comparable to z,
and rho is comparable to s+z. All these comparisons are uniform in
the applicable parameter set.

The rational formula (16) gives, for j>=0 and l>=0,

    |partial_s^j W|<=C_j W s^(-j)             (j>=1),
    |partial_s^j partial_z^l W_z|
                           <=C_(j,l) W_z s^(-j)(s+z)^(-l),
    |partial_s^j partial_z^l rho|
                           <=C_(j,l) rho s^(-j)(s+z)^(-l)
                                  (j+l>=1),              (17)

with the last inequality interpreted only for derivatives of positive
order. Also |partial_z^l W|<=C_l W z^(-l) for l>=1,z>0.
For example W_s=-(A-2)z^2/[2(As+z)^2], and
|W_s|/W=|A-2|z/[(As+z)(2s+z)]<=C/s. For a direct all-order check put
P=z^2+2Asz+2As^2. Then W_z=P/[2(As+z)^2] and
rho=P/[2(As+z)]. Every s derivative of a monomial of P costs
at most C/s. Every l-th z derivative of P has size at most
C_l P/(s+z)^l: for l=1 multiply 2z+2As by s+z and compare
termwise with P, for l=2 compare 2(s+z)^2 with P, and for l>2
the derivative is zero. Derivatives of the denominator cost
A/(As+z)<=1/s or 1/(As+z)<=1/(s+z).
Leibniz's rule therefore proves the W_z and rho bounds, including
mixed derivatives, with constants independent of A>=2.
For W itself use its numerator z(2s+z), so a z derivative costs
1/z and an s derivative costs 1/s. On a positive compact interval
of A the identical comparisons hold with constants depending on that
interval. These relations show explicitly
why a large cosh v does not cost an uncontrolled angular factor.

Write H(rho)=exp(-i rho)Phi(rho). For rho>=c_*>0 its fixed-order symbol
bounds are |H^(l)(rho)|<=C_l rho^(-1/2-l), and the same holds for
exp(-i rho)Phi'(rho). These follow from the differentiated fixed-order
Hankel expansion [DLMF 10.17.5 and Section 10.17(ii)]; on a fixed compact
positive radial interval they follow by smoothness. For the diffuse
kernel rho>=s>=1. For the geometric kernel choose c_*>0 using its
fixed compact alpha interval; rho>=c_*s for all w>=0. Thus this
symbol use does not assume rho>=1/2 at a small but fixed geometric angle.
The diffuse part of the
inner w integral, with its exp(is) removed, becomes

    integral_0^infinity exp(iz)
           b(D+W) H(s+z-W) W_z dz.                        (18)

On 0<=z<=2 the j-th s derivative of its amplitude is bounded by
C A_b s^(-1/2-j). On z>=1 its additional l-th z derivative is
bounded by C A_b s^(-1/2-j)z^(-l), using (17) and the symbol bounds
on b. Twice integrating in exp(iz) therefore bounds (18), together
with j s derivatives, by C A_b s^(-1/2-j). The factor 1/s in
(13)--(14) gives the desired current bounds. Integrate c_j(v) afterwards;
its L1 norm is uniform. This controls the entire v integral, including
arbitrarily large v, and not only a saddle neighborhood.

For the geometric term replace H by exp(-i rho)Phi'(rho), another
symbol of order -1/2, and insert -2sin(alpha)W/rho. Its amplitude in
(18) is bounded, after j s derivatives and l z derivatives, by

    C A_b s^(-3/2-j) z^(1-l), z>=1,

and by C A_b s^(-3/2-j) on z<=2. Three integrations by parts in
exp(iz) give the required s^(-3/2-j) bound. This is the source of the
three-derivative loss in (10); no derivative of an unknown inverse is used.
All boundary terms at infinity vanish by the decaying Hankel amplitude
and b. The estimates use at most j+3 derivatives of b for j<=N;
constants may depend on N, never on D or on an unbounded diffuse A. A smooth split at z=1 keeps the integrations free of endpoint
regularity assertions about sqrt(w).

For the near-vertex estimate set N=0, so A_b=D^(-3/2)B_3(b).
For 0<s<=1, (15) has modulus at most C A_b s^(-1/2): integrate
w<=1 absolutely and w>=1 once by parts. The geometric term in (14)
is bounded by C A_b(1+|log s|), since rho_- is comparable to s+w,
|Phi'(rho_-)|<=C/rho_- near zero, and its large-w part is treated by
the same nonstationary phase substitution.

For the diffuse terms define

    E(s,A)=integral_0^infinity exp(iw)b(D+w)Phi(rho)dw,
    E(0,A)=integral_0^infinity exp(iw)b(D+w)Phi(w)dw=E_0.

For w<=1, rho>=w bounds |Phi(rho)| by C(1+|log w|), uniformly
even when A is large; this has a finite integral. On w>=1 use (16).
There z>=2w>=2, rho is comparable to s+z, and W_z/W<=C/z.
A smooth cutoff at w=1 becomes a cutoff in W; its z derivatives
are bounded by corresponding powers of 1/z on its support.
The amplitude and its first two z derivatives are bounded by
C A_b z^(-1/2-l), l=0,1,2, using (17) with j=0.
Two integrations in exp(iz) therefore give
|E(s,A)|+|E_0|<=C A_b uniformly for s<=1,A>=2.
If delta=sA<=1, split at w=sqrt(delta).
On the lower interval the integrated logarithmic kernels contribute at
most C A_b sqrt(delta)(1+|log delta|). Between sqrt(delta) and 1,
|rho-w|<=C delta and |Phi'|<=C/w give C A_b delta |log delta|.
For w>=1, write Phi(rho)-Phi(w) as exp(iw) times a symbol of size
C delta w^(-1/2); its first two derivatives have the corresponding
symbol bounds. An integration in exp(2iw) gives C A_b delta.
Consequently

    |E(s,A)-E_0|<=C A_b min(1,(sA)^(1/3)).                (19)

Use (12) to subtract E_0 in the v integral. Since
A=1+cosh v<=2exp(v) and |c_j(v)|<=C exp(-v/2), (19) gives

    (1/s)|integral c_j(v)E(s,1+cosh v)dv|
                                  <=C A_b s^(-2/3).

This is integrable at zero and proves all of (10). It also keeps the
current in the local dual trace class: s^(-2/3) belongs to L^p(0,1)
for some p>1, and one-dimensional H^(1/2) embeds in every finite L^q.
Thus the estimates apply to the common finite-energy trace problem,
not an independently prescribed value on each wedge face.

4. Whole-ray cancellation, then the actual finite restriction.

The estimates in part 3 imply ||q_j||_L1(0,infinity)<=C D^(-3/2)B_3.
They also put the local current in L^p for each 1<p<3/2. Apply this
operator to b_A at B and b_B at A, with the precise orientations and
multipliers in the statement. Their B_m norms are uniformly bounded
by (P4), so all four currents have these estimates. The source rays
are at local angle pi, strictly inside their receiving fluid sectors.
At B the panel is the upper global angular face; choosing the local
angle into the fluid reverses global orientation. At A it preserves
orientation. The inward normals and both Q_j formulas are unchanged
by this orthogonal change of coordinates.

Let V_B be the Dirichlet Green field in the exposed B wedge with source
density p(A)exp(iD)f_D(w) on B+w t, and let V_B=0 in the other sector.
There is an exact identity

 V_B-E_A=-S_(B-[0,infinity)t)q_B,0
                     -S_(B+[0,infinity)e_plus)q_B,+.     (P7)

Here is a limit justification that keeps the whole source. Take a smooth
cutoff chi equal to one on [0,1] and zero on [2,infinity), and first
replace f_D(w) by chi(w/L)f_D(w), L>=D. This is a compact source in
the wedge, locally an H^(-1) line source. Green's formula for its
Friedrichs solution, extended by zero, gives its free source plus the
positive boundary-current source. Subtract the corresponding free
potential: the compact line sources cancel, leaving just those boundary
currents. Applying the outgoing free fundamental solution yields (P7)
for the compact source with its complete, still infinite, boundary
currents. To justify the formula at infinity one may first use frequency
1+i epsilon. The global energy solution and exponential kernel then
give the identity without a term at infinity; outgoing continuation
gives the real-frequency identity. Equivalently the outgoing Green
flux at a large circle tends to zero. The fixed-compact-source estimates
of part 3 hold uniformly under this limiting continuation, since the
combined oscillatory speeds remain bounded below and the imaginary
part adds decay.

The cutoff can now be removed without assuming a truncated physical
screen. For b_tail(v)=(1-chi((v-D)/L))b(v), the proof in part 3 uses
only the bounds

 |b_tail^(j)(D+w)|<=C_j B_(N+3)(D+L)^(-3/2)(D+w)^(-j),

for w in its support, and zero below it. They hold because L>=D and
cutoff derivatives occur only on L<=w<=2L. Repeating the very same
estimates therefore makes its transferred currents O((D+L)^(-3/2))
in J_N and in the vertex bound. The compact-source currents converge
in L^1 and in the local trace-dual topology to the full currents.
The free source integrals converge locally, including their integrable
logarithms; their remote tails have size controlled by an integral
of w^(-2). The wedge Green integrals converge locally by the same
separated outgoing kernel estimate or its exact angular representation.
Thus (P7) passes to the full f_D. The cutoff is only a proof of the
limit; no part of the final source or receiving rays is discarded.

The zero extension is locally H^1 because its face trace is zero and
the source is locally an H^(-1) line source. A vertex point mass is
impossible: the distributional equation of an H^1 function is H^(-1),
the displayed line and current terms are H^(-1), and no nonzero
point-supported distribution in dimension two belongs to H^(-1).
In particular a logarithmic point pole has infinite gradient energy.
This verifies the no-point-source assertion in (P7). The identical
argument at A gives its complete two-ray formula with E_B.

Part 2 proved that the opposite actual leg lies in each wedge's zero
sector. Therefore V_A=V_B=0 on ALL three actual edges, with common
node limits, not merely on their respective two faces. From (P7) and
its A counterpart the sum of the two infinite negative layers has
trace -e_cl on the entire T. Restricting the B currents to lengths
D,M_plus and the A currents to D,M_minus produces exactly F_R.
A finite negative layer equals the full negative layer plus the positive
discarded tail. These discarded integrals are precisely the four new
tails defining e_cl^(1). Hence

 e_cl+Tr_T F_R=e_cl^(1).                                (P8)

Every restricted current defines V_R' by the local L^p observation in
part 3, so F_R is an outgoing homogeneous Helmholtz solution on the
actual screen complement. Uniqueness from part 1 and (P8) yield
D_T[-e_cl]=F_R+D_T[-e_cl^(1)]. Adding D_T[-H] and using (P1) proves
the general bilinear inverse identity for every H in V_R. Taking
H=h_minus+h_plus+e_far and using (P6) gives the asserted identity
for M_R=s_T[p]-v_*. It has exactly the same entire finite-screen inverse
on its right. It does not replace that inverse by one more reflection.

5. All new tails, the common lift, and the central correction.

We prove a tail estimate in a form that applies to both the old leg
tails and the four new ones. Suppose a continuation density is
exp(is)c(s), s>=S>=1, with
|c^(j)(s)|<=C_j A0 s^(-3/2-j). Write w=s-S and its position as
Q+w z, where z is its outgoing unit ray direction. The phase is
w+|Q+w z-x|. Its w derivative is nondecreasing. For the four NEW
tails, lower bounds on the three actual target edges in the order
panel,lower,upper are

 (Q,z)=(A,-t):                  (2,1-a,1),
 (Q,z)=(B,t):                   (2,1,1-b0),
 (Q,z)=(E_plus,e_plus):         (1,1,2),
 (Q,z)=(E_minus,e_minus):       (1,2,1),                  (P9)

where a=(eta+h)/sqrt(2)<1 and b0=(eta-h)/sqrt(2)<1.
The four OLD leg tails use the last two rows and

 (Q,z)=(A,-e_minus):            (1-a,2,1-a),
 (Q,z)=(B,-e_plus):             (1-b0,1-b0,2).            (P10)

These inequalities include every nonadjacent pair. To verify them, at
w=0 use 1+z.(Q-x)/|Q-x| and the scalar products
t.e_minus=-a, t.e_plus=b0, e_minus.e_plus=0. For example at Q=A,
z=-e_minus, x=B+s e_plus, the numerator z.(Q-x)=-aD
and |Q-x|=|Dt+s e_plus|>=D, proving the bound 1-a.
At Q=A,z=-t,x=A+s e_minus it is -as and the bound is again 1-a.
On the panel opposite its continuation it is exactly 2; for cross
legs with an endpoint beyond the finite leg all remaining signed
components are nonnegative, giving 1. The upper-node cases use b0.
Convexity of distance along w extends every initial bound to all w>=0.
At a touching endpoint the row is interpreted by its edge limit.
The common positive lower bound is uniform in I_theta.

Let v measure distance along a target edge from a neighboring endpoint
or the nearest vertex to Q. For nonadjacent pairs, the Euclidean
distance |Q-x| is bounded below by a fixed positive multiple of
that distance plus the initial separation. These comparisons follow
from the fixed nonzero angles and the positive scalar-product formulas
just used. For |Q-x|>=1, write
Phi(rho)=exp(i rho)H(rho), |H^(j)(rho)|<=C_j rho^(-1/2-j).
One integration by parts in the full phase gives

 |tail(x)|+|partial_edge tail(x)|
                 <=C A0 S^(-3/2)(1+v)^(-1/2).           (P11)

For completeness the boundary amplitude is bounded by
A0 S^(-3/2)|Q-x|^(-1/2). In the integrated derivative, c' is bounded
by A0(S+w)^(-5/2), H' gains (|Q-x|+w)^(-1), and differentiating the
inverse phase speed gains the same factor because the distance Hessian
is bounded by C/(|Q-x|+w). Each integral is bounded by the boundary
order. A target tangential derivative first introduces a bounded
phase factor and an H' term; their w derivatives have these same
bounds. This proves (P11) with the tangential derivative included.
The distance comparisons hold because no source ray points into an
actual target edge; (P9)--(P10) give a positive angular margin.

When 0<v<1 at a touching start, split w at 1. On the local interval
rho is comparable to w+v. The logarithmic bound
|Phi(rho)|<=C(1+|log rho|) and |Phi'(rho)|<=C/rho give

 |tail(x)|<=C A0 S^(-3/2),
 |partial_edge tail(x)|<=C A0 S^(-3/2)(1+|log v|).        (P12)

The part w>=1 has the preceding phase estimate. The square of
1+|log v| is integrable at zero. Integrating (P11) over the actual
edge lengths, all at most CR, contributes at most log(2+R).
Consequently each tail has H^1(T) norm at most
C A0 S^(-3/2)sqrt(log(2+R)). The potential is continuous at a node:
the same integrable logarithmic kernel gives its value from each
incident edge. Thus this is the common H^1 space, not a direct sum
with independent node values.

For the new tails A0=C D^(-3/2) and S=D,M_plus,D,M_minus, by part 3.
Since M_e is comparable to R, summing their bounds gives exactly

 ||e_cl^(1)||_H1(T)<=C D^(-3/2)(D^(-3/2)+R^(-3/2))sqrt(log(2+R)).

For the old leg tails A0=C and S=M_e, giving the claimed bound for
e_far. The same argument for the two old panel tails gives
||e_cl||_H1(T)<=C D^(-3/2)sqrt(log(2+R)); it also verifies the trace
regularity used before (P8).

Here is the uniform common lift. Extend the graph f past its endpoints
with the terminal slopes. Reflect each trace across an endpoint for
unit arclength and multiply by a fixed smooth cutoff there. The endpoint
trace inequality on a unit interval bounds this extension in H^1
uniformly. Reparametrize by x2; the arclength Jacobian is between 1
and sqrt(2). The shear (x1,x2)->(x1-f(x2),x2) and its inverse have
uniform Lipschitz constants. For the extended flat trace g, the Fourier
multiplier exp(-|x1|sqrt(1+xi^2)) supplies an H^1(R^2) lift with
squared norm C integral sqrt(1+xi^2)|g_hat(xi)|^2 dxi. This is bounded
by C||g||_H1(R)^2. Undoing the shear proves
||f||_V_R<=C||f||_H1(T). This construction treats the common node
values as part of the single trace and adds no boundary controls.

The total L^1 size of the four finite currents in F_R is O(D^(-3/2)).
Each of their finite source points is at distance comparable to R
from any fixed central ball. The separated Hankel kernel and every
preselected finite number of physical target derivatives are O(R^(-1/2)).
Therefore

 ||F_R||_C^N(B_b)<=C_(b,N)R^(-1/2)D^(-3/2)=O(R^(-5/4)). (P13)

This uses only the actual finite sources. Some infinite supporting
lines may approach the central region; no R-distance bound was imposed
on their full continuations.

6. Primary coefficient, translations and all modes.

Each primary defect has bounded L^1 norm by part 2, so their finite
central potentials, with any fixed target derivatives, are O(R^(-1/2)).
For the panel line current use y=P+tau n+s t, |s|<=ell. Uniformly
on a fixed target ball and with every prescribed finite target derivative,

 y1+|y-x|=R+2eta tau-u.x+eta^2 s^2/(2r)+O(R^(-1/2)).

This follows by Taylor expanding the distance around r u; the linear
s terms cancel since u.t=h and e1.t=-h, and u.n=e1.n=eta.
The quadratic transverse term has coefficient eta^2. In
-S j0=2i eta integral Phi(x,y)p(y)ds insert
H_0^(1)(rho)=sqrt(2/(pi rho))exp(i[rho-pi/4])(1+O(rho^(-1))).
The change v=eta s/sqrt(r) has endpoints -1/4,1/4 and yields
precisely -m exp(i[R+2eta tau])exp(-iu.x). The remainders integrate
to O(R^(-1/2)). On either leg the phase derivative is
e1.e_e+(y-x).e_e/|y-x|. At its initial point the lower value is
(1+cos(theta)-sin(theta))/sqrt(2)+O(R^(-1/2))>c>0;
the upper value is positive as well. It increases along the leg.
One integration by parts bounds each whole finite leg integral and
its fixed target derivatives by O(R^(-1/2)). Thus

 ||v_*-g_R||_C^N(B_b)=O(R^(-1/2)).                       (P14)

The coefficient m is unchanged by (P13); the different two-arm
coefficient (1+m)/2 has no role in this geometry.

Translation by tau n preserves all lengths and kernels. The incoming
unit plane multiplies by exp(i eta tau). Uniqueness of the actual
Dirichlet problem, and directly the canonical source formulas, give
for every constructed or actual error field f in use here

 f_tau(x)=exp(i eta tau)f_0(x-tau n),
 partial_tau f_tau=exp(i eta tau)(i eta-n.grad)f_0(x-tau n). (P15)

This applies to F_R, v_*, g_R, M_R and the full equality defining
s_T[p]-g_R. The material pullback of each trace or density is merely
multiplied by exp(i eta tau), so its derivative is i eta times itself.
After pullback the entire finite inverse is fixed. No arbitrary shape
derivative or omitted inverse variation is needed for this rigid motion.

To pass to all signed modes, let f solve Helmholtz in a fixed real ball
B_b and put q=|j|. The defining Bessel power series gives

 psi_j(r,theta)=r^q exp(ij theta)(1+epsilon_q(r)),
 |epsilon_q(r)|<=exp(b^2/[4(q+1)])-1<=1/2

for all sufficiently large q. Angular orthogonality and integration on
b/2<r<b then give

 |c_j|<=C_b sqrt(q+1)b^(-q-1)||f||_L2(B_b).              (P16)

Each remaining finite order has strictly positive radial L^2 integral
and satisfies its own fixed coefficient bound. Summing (P16) shows
||f||_X_a<=C_(a,b)||f||_L2(B_b) for every a<b, with both signs and
all modes included. In independent complex coordinates the same power
series has leading factor (z1+i z2)^q or (z1-i z2)^q and radial factor
z1^2+z2^2. Consequently

 |psi_j(z)|<=exp(K^2/2)(sqrt(2)K)^q for |z|<=K.

Taking b>sqrt(2)K makes the full series absolutely and uniformly
convergent on that complex ball, so it is the required holomorphic
extension and has the analogous norm bound. For one real derivative,
multiply (Delta+1)f=0 by chi^2 conjugate(f), integrate and absorb the
cross term by Cauchy--Schwarz. This gives
||grad f||_L2(B_b)<=C||f||_L2(B_(b+1)). Apply (P16) to its derivatives.
Choose a fixed larger b>max(a,sqrt(2)K)+T0+2 in (P13)--(P15).
This proves both claimed C^1(X_a) and C^1(Z_K) bounds for F_R and
v_*-g_R, without a finite-order Fourier truncation.

Under y=kO^T x, Delta_x+k^2=k^2(Delta_y+1), and arclength in y
is k times physical arclength. Thus the physical density is k times
the normalized density; the layer potential itself has no extra
factor. The input becomes exactly exp(ikd.x). Spatial derivatives
introduce fixed factors of k and rotation entries. A physical shift
sigma On is tau=k sigma, yielding the physical derivative in the
statement. Physical modes (2/k)^q q!J_q(k|x|)exp(ij arg x) correspond
to normalized modes with weights ka and unit-modulus rotation factors.
Fixed physical complex balls become fixed normalized complex balls.
All quantitative conclusions therefore retain their stated R powers.

7. Scope checks at the first unpaid consumers.

The theorem estimates the new residual trace, not its whole inverse
response. If one later proves a supported-common-trace-to-central
bound O(R) for THIS three-edge family, the already proved lift would
make the response to e_far+e_cl^(1) O(R^(-1/2)sqrt(log(2+R))).
No such hypothesis is used in this proof. In particular a bound for
a different fixed-shape two-arm family is not a predecessor here.

The actual tip trace is a distinct consumer. Its nonvanishing unweighted
mass can be seen directly, without extending a cylindrical approximation
across a transition. On the upper leg x=B+s e_plus, in the lower-tip
coordinates of the statement,

 X=M_minus+aD, Y=-(s+b0D),
 rho=sqrt(X^2+Y^2), gamma=arctan((s+b0D)/(M_minus+aD)),
 omega=2pi-gamma.

For s=Rv, L_plus/4<=v<=L_plus/2, both Fresnel arguments are negative
and bounded away from zero by c sqrt(R). In this sector U_Lminus=0.
The two exact Fresnel tails give uniformly

 h_minus(B+s e_plus)=p(E_minus)exp(i rho)rho^(-1/2)D_H(gamma)
                         +O(R^(-3/2)),
 D_H(gamma)=exp(i pi/4)/(2sqrt(2pi))
       [sec((gamma+pi/4)/2)-sec((gamma-pi/4)/2)].

The bracket is positive for 0<gamma<pi/2. Hence its squared L^2 mass
on that actual O(R) window tends to

 integral_(L_plus/4)^(L_plus/2)
 |D_H(arctan(v/L_minus))|^2/sqrt(L_minus^2+v^2)dv>0.

The own-tip h_plus is zero there. This calculation does not preclude
smallness of an oscillatory full inverse pairing, but prevents replacing
that issue by a claim of vanishing full unweighted tip trace. The tip
field has other geometric sectors; part 3 was not applied to a fictitious
global outgoing-symbol replacement of that field.

The outgoing phase restriction is essential even in the exact slit
kernel. Replacing exp(iw)b(D+w) by exp(-iw)(D+w)^(-3/2) in the slit
part removes its w oscillation and gives

 exp(is)/(2pi sqrt(s)) integral_0^infinity
               sqrt(w)(D+w)^(-3/2)/(s+w)dw.

On D<=s<=2D, restricting the positive integral to D<=w<=2D gives
modulus at least cD^(-3/2), hence L^1 mass at least cD^(-1/2).
This is incompatible with a phase-independent D^(-3/2) estimate.
It is not a counterexample to the actual outgoing transfer proved here.
Finally the Nth transfer bound loses three derivatives of its source
symbol. It supplies one finite correction, with every new tail retained;
it supplies no Neumann contraction on one arbitrary trace space.

The complete unit is therefore the finite correction and the exact
remaining whole inverse identity in the statement. The full inverse,
the actual two-tip paired response, and the later physical smooth-obstacle
construction remain unpaid.

## intuition
The exact opposite-face transfer preserves the outgoing symbol class with an extra D^(-3/2) factor; retain both full receiving rays until their zero extensions cancel the actual source, then expose all four tails of the finite correction in the complete inverse identity.

exec
/bin/bash -lc 'cat ../expert_guidance/GUIDANCE.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
# CURRENT — 2026-10-21 已授权的2维连续攻坚

资源咨询记录（非调整指令）：用户标准为“原题的完整证明或严格反例，接受阶段性没有新定理”。指定本维备忘已写human_report/RESOURCE_DECISION_20261022_1028.md；事实判断是不足以有据排序两侧原题成功可能性，有限额度下的建议另列且未执行。部分定理价值次级，当前3C3U／模型／Goal／在途任务不变，无为咨询新增角色、计算、验证或探索。原话已逐字追加INSTRUCTIONS；用户稍后决策。

main执行补记2026-10-22 02:28UTC（非新人类原话）：自然交接后当前C=sub2/xhigh3/sub6，U=sub7/max4/sub1，实际3C3U（2工人＋4原生助手）。max2/xhigh2及旧sub1/sub5均已结束，不计在途；各整稿审读／全局路线复审任务与实际时间见control/MACRO_20261022T0228.md及HALF。max4整件绕数定理唯一fact_submit已实际启动，未有verdict。main完整读完1994报告＋393审读；其他完整报告门禁保留。四小时审计本次收束，下一控制02:45:51、宏06:15:51UTC，固定原题／30事实／历史正面机制及单gate不变。


main执行补记2026-10-22 02:09UTC（非新人类原话）：当前实际C=max2/xhigh3/sub6，U=xhigh2/sub5/sub1，3工人＋3原生助手，实际3C3U；旧max/max4/sub7/sub2/xhigh已自然结束，不计在途。C1/max2全逆与C2/xhigh3真实端点响应为同一已接受9b物理实现的不同消费者；C3整件边界提升审读；U1整件各阶局部一维性明确复用已审R001平坦零排除；U2整件实际绕数审读；U3原平面特有自由边界文献接口。完整428/259/395行返回已读，具体启动/完整报告门禁/未用容量0见control/EVENT_20261022T0209.md和HALF顶部。gate归main且无在途验证；总6/单gate/固定原题/历史基线不变。下一控制与宏审计均02:15:51UTC。


main执行补记2026-10-22 01:38UTC（非新人类原话）：四份完整451/575/258/448行助手返回已读并自然结束；当前C=max/sub2/xhigh，U=sub7/max4/sub1，3证明工人＋3原生助手，实际3C3U。xhigh首任务于09:31:12.347单个assign/cmp/start修复实际短边seam源域；sub7/sub1于09:34:23接续有限阶局部障碍和双障碍原源架构，sub2于09:35:23接续非嵌套完整构造。C1/max实际验证已启动，其他无gate；自然交接与具体数学见control/EVENT_20261022T0138.md及HALF顶部。旧小扰动回路的全源失配只关闭该消费者；完整历史正面机制、固定原题和29接受事实不变。下一控制01:45:51、宏02:15:51UTC。

main执行补记2026-10-22 01:20UTC（非新人类原话）：sub5完整565行补弧转移已读并自然结束；已读完整257行最新工人报告后，09:19:05.606单个assign/cmp/start max4 round8，承担整体无条件实际源绕数定理的证明，内部采用完整555／743／565单元，只有f5/209可作原生前驱。当前C=max/sub2/sub6，U=sub7/max4/sub1，2工人＋4助手，实际3C3U；max4现在U2而非旧U3，sub5不计在途。C1/max唯一gate不变。29事实刷新，01:15控制完成，下一01:45:51／宏02:15:51UTC，0116检查点只读不改。

main执行补记2026-10-22 01:15UTC（非新人类原话）：max3 U1自然完成，完整915行固定非零epsilon候选交sub7整稿审读；main当前读完整188行交接／清单及初始定义，未伪称1372行全读。当前C=max/sub2/sub6，U=sub7/sub5/sub1，1工人＋5原生助手，实际3C3U；唯一gate仍C1/max。新局部障碍为AUTHOR，不是一般唯一性或原题C。原题、历史、29事实及预算保持，下一控制01:15:51照常执行。

main执行补记2026-10-22 01:11UTC（非新人类原话）：max4 U3完整257行报告已读且自然结束；新743行完整Fock实轴非消失候选交sub1整体独立审读。当前C=max/sub2/sub6，U=max3/sub5/sub1，2工人＋4原生助手，仍实际3C3U；唯一gate仍C1/max。新热迹正性机制为AUTHOR，未当接受或全壁实际绕数。旧max4不计在途，具体时间见HALF顶部。

main执行补记2026-10-22 01:07UTC（非新人类原话）：C1完整350行审读与C3完整933行工人报告已读，均自然完成后接续。当前C=max/sub2/sub6，U=max3/sub5/max4，3工人＋3原生助手。max现在C1完整grazing修正采用／唯一gate，sub6现在C3完整固定时间窗传播审读，不能沿用旧侧别。实际09:04:30／09:06:49启动及门禁见HALF顶部。C3新整稿为AUTHOR，固定局部时间窗不等于全图长时返回；29接受事实、历史、原题及预算不变。

main执行补记2026-10-22 00:57UTC（不是新人类原话）：当前实际C=sub6/sub2/max，U=max3/sub5/max4，3工人＋3原生助手。旧max2的整体原plane照射／正厚度单元已原生接受b878930cfbe3181a，00:50:52明确释放gate并自然结束；不再把它列为在途。新任务分别为C1完整grazing修正审读、C2原题全局传播通道基点探针、C3短边完整传播证明，U1固定非零epsilon两壁障碍、U2完整实际补弧转移、U3完整Fock实轴定理。自然结束和完整报告门禁后逐个native启动，详见HALF08:57及ROUTES。29事实已刷新；历史基线、固定原题、各半与总6不变。无在途验证，gate归main；未接受候选不当事实。下一控制09:15:51、宏审计10:15:51香港时间。

main执行补记2026-10-22 00:38UTC（非新增人类原话）：max3 U2自然完成后，完整555行实际源零点度候选交sub5整体独立审读。当前C=max4/max2/max；U=sub1/sub5/sub7，3工人＋3原生助手。C2max2唯一验证已实际启动run20261022T003714Z_0049b62290ee，未推断结果；28事实刷新不变。完整任务/实际时间/读取范围见HALF08:38与ROUTES，不沿用结束的旧角色标签。

main执行补记2026-10-22 00:34UTC（非新增人类原话）：完整564行C3和1149行U1返回已读，自然结束后C3交max单个assign/cmp/start短边过渡证明，U1交sub1整体独立审读。当前C=max4/max2/max；U=sub1/max3/sub7，4工人＋2助手，唯一gate仍C2max2。max不再按旧U1归属计数；具体08:34回执。新接口仍AUTHOR/ADVICE，历史/28事实/固定目标/各半/总6不变。

main执行补记2026-10-22 00:28UTC（非新增人类原话）：完整924行max2报告、native483bc1 statement/proof/verdict/release和实际payload已读/核对，旧U3自然结束；完整148行C2独立审读/自然结束后接续。当前C=max4/max2/sub6，U=max/max3/sub7，4工人＋2助手。max2现在是C2整体plane/thickness唯一gate，不沿用旧U3侧别；sub7于08:25:07接续U3精确glancing源接口。全部28事实刷新；历史高可信基线、原题、各半/总6/单gate不变。完整任务、实际进程和研究边界见HALF08:28/ROUTES顶部。

## 当前最高优先策略覆盖：原题反例C／唯一性U各半（2026-10-22香港时间）

main执行补记00:17UTC（非新增人类原话）：完整新126/236/348/508行返回已读，当前C=max4/sub5/sub6；U=max/max3/max2，4工人＋2助手。max和max3现在分别是U1/U2，不沿用旧C侧home标签；实际native启动、round/PID和自然交接见HALF08:17。max2唯一gate实际在途，其余无提交权。C2的新501行整体稿以已接受7408为唯一前驱，交独立完整审读；新U1线性解析邻域与U2实际源零度均是各自原唯一性路线的较小探针，不算原题C。各半/总6/历史复用/固定目标不变。

main执行补记2026-10-22 00:03UTC（非新增人类原话）：当前实际C=max4/max3/sub6，U=sub2/sub7/max2，3工人＋3原生助手，旧自然结束名单不沿用。C3完整返回已接受7408e92180c4a7e1，完整报告/payload/verdict核对后max释放gate并停止；max2最新755行报告及362行独立审读完整读取，08:01:26香港时间单个assign/cmp/start整体一阶变分障碍nativegate。其余任务为C1短面板实际照射、C2倾斜树整体照射、C3多面板全返回、U1固定扰动完整匹配、U2真实法向源绕数。每项历史已付/新缺口/兄弟边界写在TASK，具体进程见HALF回执。当前原题、3C3U、总6研究、单gate不变；出射W_a不可冒充plane/regular incoming，局部U障碍不算原题C。

main执行补记23:31UTC（不是新的人类原话）：当前实际C=sub5/max3/max，U=sub2/sub7/max2，3工人＋3原生助手。自然结束的200/391/331/308行助手报告已完整读取；max2最新830行报告门禁后07:26:47香港时间单个assign/cmp/start。所有新任务含历史已付／新缺口／兄弟边界。C1真实M控制几何、C2实际原plane交叉波、C3完整返回gate，与U1角点坐标、U2精确单原子全源、U3完整一阶匹配分工见HALF回执和ROUTES顶部；旧home侧别和旧在途名单不沿用。唯一gate是C3/max，native64已接受不重证。原题与各半策略不变，未经gate的建议不升级事实。

用户明确原话：“三维和二维都分配一半力量开始找原题反例。”完整本轮命令已逐字追加INSTRUCTIONS.md。已读 materials/half-original-counterexamples-20261022/USER_REQUEST.txt、POLICY.json、HANDOFF.txt，及ops新增PROBLEM/OPERATOR顶部覆盖。

- 现有6研究份额按 **3原题反例构造C＋3唯一性U** 实际安排；每侧工人/原生助手组合由main决定，C侧至少一名实际承担构造证明的工人。main1和至多1在途verifier另计，总模型上限8，不扩容。
- 本条明确取代下文及旧TASK/历史中的 **UNIQUENESS_ONLY、只证明、禁止原题物理反例构造的human-closed**，不再请求开启许可。其他无关限制保留。旧禁令仅作历史，不再控制新的构造任务。
- 原题全部数学条件不变：二维、预先固定k/d、同一系数严格为1的平面波；两个不同非空有界连通障碍，各有完整一侧嵌入C∞连通边界与连通完整外域，所有观测方向的完整复远场严格相等。此类完整反例也是原命题的解决出口。不得把有限模态、数值近根、辅助压力/引理反例或分离材料版本当作完成。
- 立即滚动调整，保护有价值在途完整工作至自然边界，逐个native assign/回读TASK/start；助手只用pharos sub，不整批恢复。HALF_ORIGINAL_COUNTEREXAMPLES_ACK_20261022.md持续记录每席实际侧别、任务、进程/round、待交接交付物和实际3C+3U达成时间。
- 20:37/20:43UTC后续核对：首个真实空闲份额即先启动C证明工人，不等三个助手/任务一齐完成；以本地原生状态及完整返回为准。实际max C1于20:39:05、sub2 C2于20:40:02、sub4 C3于20:42:51启动；sub5已结束不算在途U，20:47:08实际3C+3U已落实，max3旧W完整接受后自然结束，不以W替代原题C；详见根HALF回执。
- 完整且有原审查的Rethlas成果仍为高可信基线，尤其C093—C095一般局部解析输入逆、同一原平面有限真实远材料照射、联合反馈/度数闭合；二维需重建公式/辐射/拓扑，真正新缺口是原题连通条件与完整实际闭合。原二维R001–R017特殊类排除保留为构造范围检查，不能因此预判一般目标必真。
- main执行补记22:24UTC（非新增人类原话）：当前C=max/max3两证明工人与sub6原生助手，U=sub2/sub5两原生助手与max2证明工人。max4完整SECTION已接受1a8e9272aeee0a0b、报告/release读后自然结束；其释放C3份额交sub6研究新共同零切口/完整连通端口机制。sub5自然结束计数审读后转入新接受SECTION的完整曲面反检验，仍属U而非原题C。单gate已交回main，不增加第7研究角色。首次3C+3U时间不变；当前任务、round/进程和完整报告门禁见HALF回执顶部，旧在途名单仅作历史，不跨自然结束沿用。
- 继续同一持续Goal、既有模型和桌面账号、单在途验证；无外部发布/消息、接管其他项目/Rethlas/C158或新项目/automation授权。此项目main只执行本二维项目，另一项目由其原生main执行。
- main执行补记22:49UTC（非新增人类原话）：实际C=max/max3/sub6，U=max4/sub2/max2。sub6完整切口报告后转入新的C2实际返回整体审读；sub5完整改动输入曲面报告后自然结束，其U2席位由max4于22:48:21接续完整命题证明及唯一nativegate。max4当前是U2，不再按旧C3归属计数。改动输入例绝不算原题C；25项接受事实/历史正面机制保留。自然结束和新启动以HALF回执顶部为准。
- main执行补记23:03UTC（非新增人类原话）：max26/max2_25已自然结束，完整290/830行报告读后，23:02:10释放份额分别交C1sub5全局原出射场基点架构与U3sub1精确Moutard匹配接口。当前C=sub5/max3/sub6，U=sub2/max4/sub1，共6研究，max3为实际C证明工人；组合2工人＋4助手，未增加预算。U1于22:57:08转审新实际Hessian；max4独占单gate。任务始终按问题侧别计数，不沿用home旧标签。

用户本次已明确要求配置并启动；原话逐字登记在INSTRUCTIONS.md及materials/launch-20261021/USER_AUTHORIZATION.md。本项目的数学目标为固定PROBLEM.md。

2026-10-21 main-session 明确指令已登记：读取 AGENTS.md 并开始执行；当前持续研究授权生效。

## 当前并行预算：用户明确扩容（2026-10-21 12:02UTC）

用户原话与完整执行指令已追加INSTRUCTIONS.md；本项目入口materials/parallel-expansion-20261021/USER_REQUEST.md、POLICY.json、START_HERE.md已读。此条**显式取代**此前先两名研究角色、最多四个模型角色以及历史补充中的不扩并行限制。

- 本项目目标且最多同时6名研究角色，证明工人和原生pharos sub助手合计；参考3工人＋3助手，main按独立问题调整。加main1名、在途verifier至多1名，总模型角色上限8。数字为运维实施预算，不冒充用户逐字指定。
- 在当前自然控制点立即实际启动多条非重复任务，不等下一心跳；保留有价值在途工作。工人逐个完整TASK后assign/start，助手只用原生pharos sub，不能批量恢复旧任务。已在途角色计入6名。
- 每个新增任务标出具体历史来源、已付结论、正面机制、已失败路径、新缺口和兄弟任务边界；历史完整原审查仍为高可信基线，无默认整库重证。只对实际新证明依赖作必要gate。
- 同一Goal/PROBLEM/模型/账号、单在途验证与共享计算限额不变；原human-closed物理构造限制现已由顶部3C+3U明确命令取代。main实际安排并写PARALLEL_EXPANSION_ACK_20261021.md。只有真实限流/资源/后端故障才据证据调整，不能沿用旧上限永久退回2名。

## 最新补充：高可信历史基线与正面机制复用（2026-10-21 11:18UTC）

用户强调Rethlas历史成果的投入、重要性和可信度，并指出有限分离障碍反例正是受历史成果启发的突破。原话及本次完整指令已逐字追加INSTRUCTIONS.md。入口：materials/history-preservation-20261021/README.zh-CN.md与USER_CONTEXT.md。

- 对完整且有原审查的旧成果，以原陈述和已知勘误作为**高可信研究基线**。未在本项目登记不等于数学不成立；不默认整库重证。新承重前提按实际调用做必要的本项目gate，仅有具体疑点才定向复查，并说明疑点及影响范围。
- 49项输入的固定提交/Git blob/SHA256核对与18个缺失建议路径修复，以及12份C093/C095原始证明/审查/绑定/修订材料，都是保全来源；不伪称本次重证，也不因此忽略原审查的价值。
- 优先提炼C093—C095的一般局部解析输入双壁逆、同一原单位平面波下有限共同远环面实现局部照射、联合自洽/度数闭合等正面机制。记录当前二维M/W/P及完整比较域路线如何使用、受其启发，或暂不能使用的具体原因与再访条件。不可只写“不直接证明连通边界版本”。
- 既有三维有限分离反例是新普适断言的反检验基准：必须指出连通性/完整边界在哪一步使用，保留共同远材料的完整源。二维只迁移方法并逐项检查维数，不能导入三维反例作为二维事实；二维R001—R017的已完成成果继续保留。
- 写HISTORY_REUSE_ACK_20261021.md，列已读入口、正面机制、纳入记录和还需定向读的原件。此项已完成完整原件阅读与机制接续。不打断在途验证、不新建Goal仍有效；原不增加角色限制已由12:02UTC新指令取代，原不重开物理反例构造已由顶部3C+3U明确命令取代。

## 当前入口与连续性

1. 先读materials/launch-20261021/START_HERE.md及materials/rethlas-history-20261021/START_HERE.md。恢复承重数学而非旧排队/时钟。这是独立二维项目，原生事实图在本次启动时为空、现已产生事实，当前状态以fact graph与ROUTES为准；Rethlas二维R001—R017数学历史始终保留。先从R017精确断点接续，不把三维名称当二维分类。核对Jordan拓扑、全比较域隐藏流体和远场常数。legacy-3d-facts-source仅是可审的三维来源，不是二维接受。
2. 本次是本项目的连续研究授权，没有新设固定研究截止时刻或固定修复次数。旧GUIDANCE已完整保存在HISTORY_BEFORE_20261021.md；旧LIVE_STAGE/stages/OPERATOR中的阶段期限、actor数、旧Goal操作、上传/watchdog指令及旧“停止/只准备”均只是历史，不支配当前启动。
3. 按原生main合同维护本会话的持续Goal、即时恢复控制、30分钟控制与4小时策略审计；不把审计间隔当停止门槛。真实额度/后端故障须保存断点并如实报告，不切换账户、付费API或重置旧记录。

## 历史使用与适用范围

4. 材料是来源，不是原生接受。逐项记录精确陈述、维数、几何/数据/频率、前件、原证明和真实审查范围、证据等级、第一未证箭头。已固定174个分支；默认main不是全部历史。
5. 新的可用前提须走合法本项目fact_submit。三维原项目未变的既有事实按其准确范围复用，无须形式性重复送审；二维不得继承三维fact_id。ops未手改任何事实图或全局/工人私有记忆。
6. R017仅有限子类排除与限定重建，不是完整N2[2]/N2/X2/原题。新增作者附录不继承原检查者自己的PASS；浮点下降不是近根认证。C157仅指定盒的条件数值证书；C158仍在别处运行，不能当完成或重复派同一A158工作。
7. 二维新旧远场归一化有固定非零因子，所有范数/能量/Green常数先核对；三维保留FF4。泛型、小尺寸、局部、特殊对称/位似族、有限频带/模态均按实际范围报告，不升级为一般唯一性。

## 研究方向（采用用户已批准方案的运维摘要，非伪造用户原话）

8. 当前以原题反例构造C和唯一性证明U各半持续研究，原UNIQUENESS_ONLY及禁止原题物理构造的human-closed由20:30本轮明确指令取代。旧二维TERMINAL_DUAL_TRACK或C001历史不能自动充当本次原题完成；固定数学类别和完整数据仍须逐项满足。允许反检验候选引理并保留错误/开放桥梁，不能预判主命题必真或必假。
9. main持续做全局数学综合。每条路线有原物理入口、完整承重命题、历史失败机制和通向最终结论的出口；主代理决定具体数学分工。新颖性看是否消去实际缺口，不看文件/事实数量。
10. 当前并行采用上述12:02扩容：目标/上限6研究角色、总模型上限8、每项目最多1在途验证。原2研究/4模型配置已被明确取代。工人与原生pharos sub的组合由main依据承重问题决定；逐个更新任务后启动，禁止整批恢复旧任务、过期deadline或旧roundcap。未用容量须写具体原因，不能因为旧限制而空置。
11. 保持现有gpt-6-astra与桌面当前账户，main为原生ultra，工人按其原角色，验证器沿用现有配置。所有数学计算走pharos compute及共享资源上限。除Pharos原生持续Goal与服务维护外，不创建外部automation/定时任务。
12. 启动回执LAUNCH_ACK_20261021.md保留为历史；当前扩容另写PARALLEL_EXPANSION_ACK_20261021.md，列实际角色/问题、历史入口与未用容量的具体原因。回执不是数学结果；随后持续研究，不因完成回执结束。每次实质报告列出新增精确数学、证据、首未证箭头和下游作用。

## Papers the expert named

未指定新公开论文；指定历史仓库与本项目已固定材料。新增重点来源：C093—C095原证明与原审查，materials/history-preservation-20261021/by-id/R014.md、R016.md—R020.md及COUNTEREXAMPLE_EVIDENCE_MANIFEST.json所列原件。用户要求提取正面机制并据原范围复用，不默认重证。原论文/定理按原生prior-work读取和引用。

## Do not cite / superseded

- 不将旧默认main的早期INITIALIZING当作后续历史总状态。
- 不以相邻命题PASS、作者状态或目标JSON当完成证明；不把旧时间/额度/上传规则作为本次指令。
- 旧human-closed中禁止原题物理反例构造的部分已由本轮3C+3U命令取代；与此无关的限制保留。原历史证据、失败及旧命令原话不删除。
- 不push、发布、评论、联系其他任务/专家、修改旧Rethlas Goal/控制器或接管当前C158。外部检索只使用公共数学查询，不上传私有稿件。

### 文献版本审计补记（main检索记录，非新增用户原话）

- 13:22UTC历史覆盖补记（main接续记录，非新增指令）：literature/notes/planar_positive_history_coverage.md以固定平面树a3331d9111f12cbdccee1ec8171929016b26866d逐项绑定R001–R017原成果/审查。除原L1–L12，还须保留R008有限基底规范对数界、R010五阶角点条件、R011完整计数/严格谱界、R012成功的单色全核点极及R014实际重放的固定线性余核证书等正面内容；失败的最终路线不抹去其中成功机制。来源覆盖报告是索引和范围接续，不是新native事实或全库重审。

- Alessandrini–Rondi math/0307004v2 的原 Proposition3.2 排序证明不完整；使用该命题及下游时须配读 math/0601406v1 勘误。原多面体定理不升级为光滑结论。原文及勘误保存在literature/papers/，范围见literature/notes/math-0601406.md。
- Honda–Nakamura–Sini2008预印本只作背景，精确假设和定理号用2013正式版本，尤其“处处非解析”。两版本都保留。
- Griesmaier–Harrach1802.06264采用v2及所附勘误；旧Thm5.3的局域化调用不可使用，详见literature/notes/operator_methods_single_column.md。此文为穿透介质方法类比，不是声软单列定理。

exec
/bin/bash -lc "rg --files ../fact_graph -g '*glossary*' && rg --files . -g AGENTS.md" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 exited 1 in 0ms:
exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/check-referenced-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
---
name: check-referenced-statements
description: Validate externally referenced theorems by querying arXiv theorem search first and Codex's built-in web search second. Use when a markdown proof cites statements from external papers.
---

# Check Referenced Statements

Validate every external-paper reference used in the proof.

## Input Contract

For each cited external theorem/lemma/definition:

- location where it is used,
- the full referenced statement text.

## Procedure

1. Query `search_arxiv_theorems` using the full referenced statement as `query`.
2. Inspect returned results and compare theorem text directly to the referenced statement in reasoning.
3. Expand the definitions and terminology appearing in the cited statement using the cited paper's context before deciding whether the theorem applies.
4. Check whether the same words in the current proof mean the same thing as they do in the cited paper. In mathematics, identical words can carry different definitions in different contexts. Distinguish similar-looking definitions: compare their exact formulas, notation, and quantifiers; do not collapse two just because the names or formulas look close.
5. Accept as matched and applicable only when both are true:
   - the result clearly corresponds to the cited statement,
   - the contextual definitions and hypotheses align with the current problem.
6. If the theorem exists but the current proof uses different definitions, hypotheses, ambient objects, or a subtly different defining formula, record a critical error for incorrect application.
7. If the proof uses the cited statement to derive further conclusions, verify that transition too: a hand-wavy specialization or instantiation is a `gap`; a logically invalid transition is a `critical_error`; if it deduces one property from another, compare their exact defining formulas before accepting.
8. If no match is found, use Codex's built-in web search with the same statement text.
9. If still not found, emit a critical error:
   - location: where the citation is used,
   - issue: referenced theorem appears non-existent or incorrectly cited.
10. When a step cites an internal `fact_id` (16 hex characters) rather than an external paper, apply the verifier contract's P3-supplement **chain check** (`agents/contracts/verifier.md`): read the cited fact from the project fact graph and, if its own statement carries an unproven conditional premise, record the inherited defect as a `critical_error`. Read and apply the wording from the contract; do not fork it here.
11. Keep each reference check in context for the synthesis step (you persist nothing —
   the verifier is stateless).

Do not rely on dedicated comparison utility code; perform comparison through careful reasoning.

## Output Contract

Produce one record per reference check, kept in context for synthesis:

```json
{
  "location": "Lemma 2",
  "referenced_statement": "Exact statement text",
  "context_expansion": "In the cited paper, 'regular' means regular with respect to the valuation topology.",
  "arxiv_match_found": false,
  "web_match_found": false,
  "critical_error": {
    "location": "Lemma 2",
    "issue": "Referenced external theorem was not found in arXiv search or Codex built-in web search."
  }
}
```

## Tools

- `search_arxiv_theorems`
- Codex's built-in web search

(Findings stay in context for synthesis — nothing is persisted.)

exec
/bin/bash -lc "sed -n '300,435p' ../fact_graph/facts/9b5f259c2bbd5308.md" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
exec
/bin/bash -lc "rg -n 'positive|opposite|mass|primary|v_\\*|"'^-|Do not cite'"' ../fact_graph/facts/9b5f259c2bbd5308.md ../expert_guidance/GUIDANCE.md" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:

For clarity one can obtain A_R by a compact perturbation of the modified
Helmholtz layer. Let A_i be the trace of (-Delta+1)^(-1) applied to
a source supported on T. The quotient Hilbert norm on V_R identifies
V_R' isometrically with the H^1-minimal lift through this Riesz map.
Equivalently, for q in V_R', solve

 integral (grad u.grad conjugate(v)+u conjugate(v))
                   =<q,Tr_T conjugate(v)> for all v in H^1(R^2).

The trace A_i q is the Riesz inverse on the trace quotient. Thus A_i is
an isomorphism V_R'->V_R. Complex conjugation in this energy argument
does not change the bilinear convention for the subsequent layer pairing.

A_R-A_i is compact in these spaces. Here is a local verification of
the smoothing needed for this assertion. A trace-dual source supported
on the compact T is an H^(-1)(R^2) distribution. At high Fourier
frequencies, the difference of the free multipliers
(|xi|^2-1)^(-1) and (|xi|^2+1)^(-1) is of order -4. It therefore maps
H^(-1) to H^3 locally after fixed cutoffs. Near the frequency circle
|xi|=1 the outgoing prescription is the distributional boundary value
(|xi|^2-1-i0)^(-1). The Fourier transform of a compactly supported
H^(-1) distribution is smooth, with every fixed derivative bounded on
compact frequency sets by its H^(-1) norm times a constant depending
on the source support. Pairing this smooth transform with the compact
frequency distribution gives a smooth kernel, with every fixed local
derivative bounded. Consequently the localized difference maps bounded
sets of V_R' to bounded sets of H^3 near T. A further cutoff and the
compact inclusion H^3 into H^1 on a bounded ball make its trace compact
in the quotient V_R. The same description, using the common logarithmic
singularity of the two kernels, gives S_T q in H^1_loc for every q.

It remains to check injectivity. If A_R q=0, u=S_T q has zero common
trace, finite local energy and is outgoing. Testing its weak equation
with a radial cutoff times conjugate(u) gives zero imaginary flux
through every sufficiently large circle. The inner faces contribute
zero because of the Friedrichs condition; the test follows by density
without a vertex boundary term. Outside such a circle u has a convergent
outgoing Fourier-Hankel expansion. Its flux is a positive constant times
the sum of the squared modal coefficients: this follows from
J_n Y_n'-J_n'Y_n=2/(pi r), angular orthogonality and passage from finite
partial sums in the circle energy norms. Zero flux therefore makes all
coefficients zero. The constant-coefficient Helmholtz equation makes u
real analytic in the complement (local separation in a disk retains
only the regular Bessel modes and their convergent power series);
continuation along its connected
complement gives u=0 there. Since u is H^1_loc, it is zero as a whole-plane
distribution. Finally (-Delta-1)S_T q=q as a supported distribution,
so q=0. Fredholm index zero now proves that A_R is an isomorphism.

It follows that D_T[f]=S_T A_R^(-1)f exists, has exactly the prescribed
common trace, and is the unique outgoing energy solution. The same
flux argument proves uniqueness without assuming a layer representation.
Symmetry Phi(x,y)=Phi(y,x), first for smooth sources and then by dual
continuity, implies the bilinear transpose symmetry of A_R and its inverse.
Thus

 D_T[-f](x)=-<A_R^(-1)Phi_x,f>.                         (P1)

No full resolvent smoothing of arbitrary domain indices has been used.
Only a localized difference of two free kernels gained extra regularity
in the compactness argument, not the full Helmholtz resolvent itself.

2. Canonical source and normal conventions, with complete primary residual.

In [NAA] the time factor is exp(-i omega t), the fluid region is
-a<vartheta<a, and its incident plane is exp[-is cos(vartheta-I)].
The total field obeys the finite-energy vertex branch and the outgoing
condition after its geometric waves are removed. For Dirichlet faces,
the exact residue-one spectral function and solution, equations
(2.13)--(2.14), are

 S(z)=nu cos(nu I)/(sin(nu z)-sin(nu I)), nu=pi/(2a),
 U=p(V)/(2pi i) integral_(gamma_++gamma_-)
                        exp(-is cos z)S(vartheta+z)dz.    (P2)

The Sommerfeld contours lie in the decay half-strips of exp(-is cos z),
pass on the incoming-residue side of the single pole at I, and deform
to the two outgoing steepest contours through -pi and pi. The equivalent
locally convergent formula from Appendix A is exactly the U_V series
in the statement. Its coefficient is 4nu and its radial phase coefficient
is exp(-i pi nu m/2). These conditions or that series specify the contour
solution without an arbitrary added incident component.

These formulas also show the locally convergent radial branch is the
Friedrichs branch, not a solution with an added singular vertex source.

The angular intervals in the statement have endpoints
pi/2+phi,7pi/4 at A and pi/4,3pi/2+phi at B. They are the exposed
sectors between their actual rays. In each case mu_V+I_V=pi, so the
unit-vertex solution has incident field p(x)/p(V), and the factor p(V)
in (P2) restores exactly p(x). Also |I_V|<pi-a_V, uniformly
away from equality in this compact parameter set. Both faces are strictly
illuminated. On each exposed side the residue is p minus its reflected
plane. Its derivative into that fluid side, namely in direction -N,
is -2i(e1.N)p. The other sector has zero total field. Therefore the
distributional normal-current source is positive j delta_ray, and the
layer representation has the sign U=p-Sj because (Delta+1)Phi=-delta.

For later use, here is the exact remainder estimate behind the primary
symbols, rather than only a far-field diffraction coefficient. Removing
the geometric residues in (P2) and setting
z=v+i log(sec v-tan v), -pi/2<v<pi/2, gives [NAA (5.1)--(5.5)]

 p(V)exp(is)/(2pi i) integral_(-pi/2)^(pi/2)
  exp[-s sin v tan v]
  [S(vartheta+pi+z)-S(vartheta-pi+z)](1-i sec v)dv.        (P3)

In a fixed neighborhood of either face the remaining spectral factors
and their angular derivatives are pole-free. Normal differentiation
introduces 1/s. On |v|<=s^(-2/5), expand the analytic factor and rescale
v=s^(-1/2)t; sin v tan v=v^2+O(v^4). Gaussian moment integrals bound
each Taylor remainder and its fixed s derivatives. On the complement,
sin v tan v>=c s^(-4/5); the exponential bounds the endpoint growth of
the spectral factor and sec v. Derivatives with respect to s insert
powers of sin v tan v, hence each costs precisely s^(-1). After removing
exp(is) this proves, for every fixed l,

 |b_V,v^(l)(s)|<=C_l s^(-3/2-l), s>=1.                 (P4)

The Bessel series at zero gives U_V=O(s^nu_V) and current
O(s^(nu_V-1)); consequently its defect is locally integrable and lies
in L^p near zero for some p>1. Each whole primary defect has bounded L^1
norm, uniformly in the fixed geometric parameters.

The exact source identity U_V=p-S_WV j_V holds on both sectors, using
zero extension on the complementary sector. One way to justify the
infinite-ray meaning is Green's formula on the wedge with inner radius
epsilon and outer radius H, or first at outgoing complex frequency.
At epsilon the finite-energy Bessel branch makes the Green term tend to
zero. At infinity the single incoming stationary ray has residue one;
the outgoing terms cancel in the Green difference. The pole part of
(P2) must be retained across a geometric transition. Equivalently use
the wedge point-source Green function below and send its source to
infinity in direction I, dividing by its free incident amplitude as
in [NAA Appendix A (A.10)]. This produces (P2), its currents and the

 succeeded in 0ms:
../expert_guidance/GUIDANCE.md:39:- 现有6研究份额按 **3原题反例构造C＋3唯一性U** 实际安排；每侧工人/原生助手组合由main决定，C侧至少一名实际承担构造证明的工人。main1和至多1在途verifier另计，总模型上限8，不扩容。
../expert_guidance/GUIDANCE.md:40:- 本条明确取代下文及旧TASK/历史中的 **UNIQUENESS_ONLY、只证明、禁止原题物理反例构造的human-closed**，不再请求开启许可。其他无关限制保留。旧禁令仅作历史，不再控制新的构造任务。
../expert_guidance/GUIDANCE.md:41:- 原题全部数学条件不变：二维、预先固定k/d、同一系数严格为1的平面波；两个不同非空有界连通障碍，各有完整一侧嵌入C∞连通边界与连通完整外域，所有观测方向的完整复远场严格相等。此类完整反例也是原命题的解决出口。不得把有限模态、数值近根、辅助压力/引理反例或分离材料版本当作完成。
../expert_guidance/GUIDANCE.md:42:- 立即滚动调整，保护有价值在途完整工作至自然边界，逐个native assign/回读TASK/start；助手只用pharos sub，不整批恢复。HALF_ORIGINAL_COUNTEREXAMPLES_ACK_20261022.md持续记录每席实际侧别、任务、进程/round、待交接交付物和实际3C+3U达成时间。
../expert_guidance/GUIDANCE.md:43:- 20:37/20:43UTC后续核对：首个真实空闲份额即先启动C证明工人，不等三个助手/任务一齐完成；以本地原生状态及完整返回为准。实际max C1于20:39:05、sub2 C2于20:40:02、sub4 C3于20:42:51启动；sub5已结束不算在途U，20:47:08实际3C+3U已落实，max3旧W完整接受后自然结束，不以W替代原题C；详见根HALF回执。
../expert_guidance/GUIDANCE.md:44:- 完整且有原审查的Rethlas成果仍为高可信基线，尤其C093—C095一般局部解析输入逆、同一原平面有限真实远材料照射、联合反馈/度数闭合；二维需重建公式/辐射/拓扑，真正新缺口是原题连通条件与完整实际闭合。原二维R001–R017特殊类排除保留为构造范围检查，不能因此预判一般目标必真。
../expert_guidance/GUIDANCE.md:45:- main执行补记22:24UTC（非新增人类原话）：当前C=max/max3两证明工人与sub6原生助手，U=sub2/sub5两原生助手与max2证明工人。max4完整SECTION已接受1a8e9272aeee0a0b、报告/release读后自然结束；其释放C3份额交sub6研究新共同零切口/完整连通端口机制。sub5自然结束计数审读后转入新接受SECTION的完整曲面反检验，仍属U而非原题C。单gate已交回main，不增加第7研究角色。首次3C+3U时间不变；当前任务、round/进程和完整报告门禁见HALF回执顶部，旧在途名单仅作历史，不跨自然结束沿用。
../expert_guidance/GUIDANCE.md:46:- 继续同一持续Goal、既有模型和桌面账号、单在途验证；无外部发布/消息、接管其他项目/Rethlas/C158或新项目/automation授权。此项目main只执行本二维项目，另一项目由其原生main执行。
../expert_guidance/GUIDANCE.md:47:- main执行补记22:49UTC（非新增人类原话）：实际C=max/max3/sub6，U=max4/sub2/max2。sub6完整切口报告后转入新的C2实际返回整体审读；sub5完整改动输入曲面报告后自然结束，其U2席位由max4于22:48:21接续完整命题证明及唯一nativegate。max4当前是U2，不再按旧C3归属计数。改动输入例绝不算原题C；25项接受事实/历史正面机制保留。自然结束和新启动以HALF回执顶部为准。
../expert_guidance/GUIDANCE.md:48:- main执行补记23:03UTC（非新增人类原话）：max26/max2_25已自然结束，完整290/830行报告读后，23:02:10释放份额分别交C1sub5全局原出射场基点架构与U3sub1精确Moutard匹配接口。当前C=sub5/max3/sub6，U=sub2/max4/sub1，共6研究，max3为实际C证明工人；组合2工人＋4助手，未增加预算。U1于22:57:08转审新实际Hessian；max4独占单gate。任务始终按问题侧别计数，不沿用home旧标签。
../expert_guidance/GUIDANCE.md:58:- 本项目目标且最多同时6名研究角色，证明工人和原生pharos sub助手合计；参考3工人＋3助手，main按独立问题调整。加main1名、在途verifier至多1名，总模型角色上限8。数字为运维实施预算，不冒充用户逐字指定。
../expert_guidance/GUIDANCE.md:59:- 在当前自然控制点立即实际启动多条非重复任务，不等下一心跳；保留有价值在途工作。工人逐个完整TASK后assign/start，助手只用原生pharos sub，不能批量恢复旧任务。已在途角色计入6名。
../expert_guidance/GUIDANCE.md:60:- 每个新增任务标出具体历史来源、已付结论、正面机制、已失败路径、新缺口和兄弟任务边界；历史完整原审查仍为高可信基线，无默认整库重证。只对实际新证明依赖作必要gate。
../expert_guidance/GUIDANCE.md:61:- 同一Goal/PROBLEM/模型/账号、单在途验证与共享计算限额不变；原human-closed物理构造限制现已由顶部3C+3U明确命令取代。main实际安排并写PARALLEL_EXPANSION_ACK_20261021.md。只有真实限流/资源/后端故障才据证据调整，不能沿用旧上限永久退回2名。
../expert_guidance/GUIDANCE.md:67:- 对完整且有原审查的旧成果，以原陈述和已知勘误作为**高可信研究基线**。未在本项目登记不等于数学不成立；不默认整库重证。新承重前提按实际调用做必要的本项目gate，仅有具体疑点才定向复查，并说明疑点及影响范围。
../expert_guidance/GUIDANCE.md:68:- 49项输入的固定提交/Git blob/SHA256核对与18个缺失建议路径修复，以及12份C093/C095原始证明/审查/绑定/修订材料，都是保全来源；不伪称本次重证，也不因此忽略原审查的价值。
../expert_guidance/GUIDANCE.md:69:- 优先提炼C093—C095的一般局部解析输入双壁逆、同一原单位平面波下有限共同远环面实现局部照射、联合自洽/度数闭合等正面机制。记录当前二维M/W/P及完整比较域路线如何使用、受其启发，或暂不能使用的具体原因与再访条件。不可只写“不直接证明连通边界版本”。
../expert_guidance/GUIDANCE.md:70:- 既有三维有限分离反例是新普适断言的反检验基准：必须指出连通性/完整边界在哪一步使用，保留共同远材料的完整源。二维只迁移方法并逐项检查维数，不能导入三维反例作为二维事实；二维R001—R017的已完成成果继续保留。
../expert_guidance/GUIDANCE.md:71:- 写HISTORY_REUSE_ACK_20261021.md，列已读入口、正面机制、纳入记录和还需定向读的原件。此项已完成完整原件阅读与机制接续。不打断在途验证、不新建Goal仍有效；原不增加角色限制已由12:02UTC新指令取代，原不重开物理反例构造已由顶部3C+3U明确命令取代。
../expert_guidance/GUIDANCE.md:98:## Do not cite / superseded
../expert_guidance/GUIDANCE.md:100:- 不将旧默认main的早期INITIALIZING当作后续历史总状态。
../expert_guidance/GUIDANCE.md:101:- 不以相邻命题PASS、作者状态或目标JSON当完成证明；不把旧时间/额度/上传规则作为本次指令。
../expert_guidance/GUIDANCE.md:102:- 旧human-closed中禁止原题物理反例构造的部分已由本轮3C+3U命令取代；与此无关的限制保留。原历史证据、失败及旧命令原话不删除。
../expert_guidance/GUIDANCE.md:103:- 不push、发布、评论、联系其他任务/专家、修改旧Rethlas Goal/控制器或接管当前C158。外部检索只使用公共数学查询，不上传私有稿件。
../expert_guidance/GUIDANCE.md:107:- 13:22UTC历史覆盖补记（main接续记录，非新增指令）：literature/notes/planar_positive_history_coverage.md以固定平面树a3331d9111f12cbdccee1ec8171929016b26866d逐项绑定R001–R017原成果/审查。除原L1–L12，还须保留R008有限基底规范对数界、R010五阶角点条件、R011完整计数/严格谱界、R012成功的单色全核点极及R014实际重放的固定线性余核证书等正面内容；失败的最终路线不抹去其中成功机制。来源覆盖报告是索引和范围接续，不是新native事实或全库重审。
../expert_guidance/GUIDANCE.md:109:- Alessandrini–Rondi math/0307004v2 的原 Proposition3.2 排序证明不完整；使用该命题及下游时须配读 math/0601406v1 勘误。原多面体定理不升级为光滑结论。原文及勘误保存在literature/papers/，范围见literature/notes/math-0601406.md。
../expert_guidance/GUIDANCE.md:110:- Honda–Nakamura–Sini2008预印本只作背景，精确假设和定理号用2013正式版本，尤其“处处非解析”。两版本都保留。
../expert_guidance/GUIDANCE.md:111:- Griesmaier–Harrach1802.06264采用v2及所附勘误；旧Thm5.3的局域化调用不可使用，详见literature/notes/operator_methods_single_column.md。此文为穿透介质方法类比，不是声软单列定理。
../fact_graph/facts/9b5f259c2bbd5308.md:1:---
../fact_graph/facts/9b5f259c2bbd5308.md:7:external_refs: [{"key": "NAA19", "authors": ["Matthew A. Nethercote", "Raphael C. Assier", "I. David Abrahams"], "title": "Analytical methods for perfect wedge diffraction: a review", "arxiv": "1905.10562", "year": 2019, "doi": "10.1016/j.wavemoti.2019.102479", "cited_for": "Exact coefficient-one Dirichlet wedge Sommerfeld contour and convergent plane series, full slit Fresnel solution, and line-source Bessel Green series. Full formulas and time/source/normal/finite-energy conventions are expanded in the proof. No uniform finite-screen theorem or GTD/UTD estimate is imported.", "grounding": "Two search_arxiv_theorems queries, for the complete wedge Green assertion and the exact author/title/Macdonald mechanism, returned unrelated results; no Matlas theorem ID is invented. The specified primary PDF and TXT were read directly, and the official arXiv page confirmed v1 is the listed version.", "journal": "Wave Motion 93 (2020), 102479", "paper_id": "arXiv:1905.10562v1", "source_pdf_sha256": "56e9ae2a4dcbe4a09b79fbebb7906fac6f557c44da8fa9a6ae254401fe2a20f0", "theorem_id": "Equations (2.13)-(2.14), (5.1)-(5.16), Appendix A (A.1)-(A.11)", "url": "https://arxiv.org/abs/1905.10562v1", "version": "v1"}, {"key": "DLMF-Bessel", "authors": ["NIST Digital Library of Mathematical Functions"], "title": "Bessel Functions, Chapter 10", "cited_for": "10.32.4: the exact two-integral representation of I_l for real positive argument, displayed in the cone-kernel derivation; 10.6.1: C_(l-1)+C_(l+1)=2l C_l/z for J and H; 10.16.1: J_(1/2)=sqrt(2/(pi z))sin z and J_(-1/2)=sqrt(2/(pi z))cos z with the corresponding Y formulas; 10.17.5 and 10.17(ii)-(iii): fixed-order outgoing Hankel expansion and differentiated remainders giving e^(-ir)Phi and e^(-ir)Phi' symbols of order -1/2 on r>=c>0. Uses are restricted to these displayed scalar identities, not angular-order-uniform estimates.", "url": "https://dlmf.nist.gov/10", "urls": ["https://dlmf.nist.gov/10.32.E4", "https://dlmf.nist.gov/10.6.E1", "https://dlmf.nist.gov/10.16.E1", "https://dlmf.nist.gov/10.17.E5", "https://dlmf.nist.gov/10.17.ii", "https://dlmf.nist.gov/10.17.iii"]}]
../fact_graph/facts/9b5f259c2bbd5308.md:8:---
../fact_graph/facts/9b5f259c2bbd5308.md:25:Here e ranges over minus,plus, and R is a sufficiently large positive
../fact_graph/facts/9b5f259c2bbd5308.md:82:of (X,Y) can have opposite orientation in the global plane. Put
../fact_graph/facts/9b5f259c2bbd5308.md:104:Define a finite current j_* and field v_*=-S_T j_* by
../fact_graph/facts/9b5f259c2bbd5308.md:152:node; these two local orientations are opposite. Define the finite correction
../fact_graph/facts/9b5f259c2bbd5308.md:160:the following four positive tail potentials:
../fact_graph/facts/9b5f259c2bbd5308.md:185: M_R=s_T[p]-v_*.
../fact_graph/facts/9b5f259c2bbd5308.md:195:in their stated energy/trace classes. Each primary ray defect is locally
../fact_graph/facts/9b5f259c2bbd5308.md:204: (p+v_*)|T_R=h_minus+h_plus+e_far+e_cl,
../fact_graph/facts/9b5f259c2bbd5308.md:231:There is no mode cutoff. The original primary finite source also satisfies
../fact_graph/facts/9b5f259c2bbd5308.md:232:||v_*-g_R||_C1(X_a)+||v_*-g_R||_C1(Z_K)=O(R^(-1/2)). Consequently
../fact_graph/facts/9b5f259c2bbd5308.md:234: s_T[p]-g_R=(v_*-g_R)+F_R
../fact_graph/facts/9b5f259c2bbd5308.md:237:M_R is s_T[p]-v_*, not s_T[p]-g_R. It has the same exact translation
../fact_graph/facts/9b5f259c2bbd5308.md:255:and tip-response estimates, positive thickness, and a pair of physical
../fact_graph/facts/9b5f259c2bbd5308.md:281:the two legs have positive first component and length at most R/16.
../fact_graph/facts/9b5f259c2bbd5308.md:338:outgoing Fourier-Hankel expansion. Its flux is a positive constant times
../fact_graph/facts/9b5f259c2bbd5308.md:363:2. Canonical source and normal conventions, with complete primary residual.
../fact_graph/facts/9b5f259c2bbd5308.md:366:-a<vartheta<a, and its incident plane is exp[-is cos(vartheta-I)].
../fact_graph/facts/9b5f259c2bbd5308.md:396:distributional normal-current source is positive j delta_ray, and the
../fact_graph/facts/9b5f259c2bbd5308.md:399:For later use, here is the exact remainder estimate behind the primary
../fact_graph/facts/9b5f259c2bbd5308.md:422:in L^p near zero for some p>1. Each whole primary defect has bounded L^1
../fact_graph/facts/9b5f259c2bbd5308.md:474:At B, the opposite-leg vector is -D t+s e_minus, s>=0.
../fact_graph/facts/9b5f259c2bbd5308.md:477:it is in the positive cone between -t and e_plus, which is the
../fact_graph/facts/9b5f259c2bbd5308.md:478:complementary zero sector of U_B. At A the opposite-leg vector is
../fact_graph/facts/9b5f259c2bbd5308.md:494: p+v_*=U_A+U_B+U_Hminus+U_Hplus
../fact_graph/facts/9b5f259c2bbd5308.md:502: (p+v_*)|T=h_minus+h_plus+e_far+e_cl.                    (P6)
../fact_graph/facts/9b5f259c2bbd5308.md:504:These are legitimate common energy traces. The primary densities are
../fact_graph/facts/9b5f259c2bbd5308.md:521:source ray is the continuation opposite the panel face; it lies in the
../fact_graph/facts/9b5f259c2bbd5308.md:647:independent of nu. The unsigned H term alone has the positive sign.
../fact_graph/facts/9b5f259c2bbd5308.md:697:A=1-cos(alpha) is in a fixed positive compact interval; then W_z is
../fact_graph/facts/9b5f259c2bbd5308.md:698:bounded above and below by positive constants, W is comparable to z,
../fact_graph/facts/9b5f259c2bbd5308.md:711:with the last inequality interpreted only for derivatives of positive
../fact_graph/facts/9b5f259c2bbd5308.md:725:1/z and an s derivative costs 1/s. On a positive compact interval
../fact_graph/facts/9b5f259c2bbd5308.md:734:positive radial interval they follow by smoothness. For the diffuse
../fact_graph/facts/9b5f259c2bbd5308.md:836:positive boundary-current source. Subtract the corresponding free
../fact_graph/facts/9b5f259c2bbd5308.md:868:the source is locally an H^(-1) line source. A vertex point mass is
../fact_graph/facts/9b5f259c2bbd5308.md:876:Part 2 proved that the opposite actual leg lies in each wedge's zero
../fact_graph/facts/9b5f259c2bbd5308.md:882:A finite negative layer equals the full negative layer plus the positive
../fact_graph/facts/9b5f259c2bbd5308.md:894:for M_R=s_T[p]-v_*. It has exactly the same entire finite-screen inverse
../fact_graph/facts/9b5f259c2bbd5308.md:925:On the panel opposite its continuation it is exactly 2; for cross
../fact_graph/facts/9b5f259c2bbd5308.md:930:The common positive lower bound is uniform in I_theta.
../fact_graph/facts/9b5f259c2bbd5308.md:934:distance |Q-x| is bounded below by a fixed positive multiple of
../fact_graph/facts/9b5f259c2bbd5308.md:936:from the fixed nonzero angles and the positive scalar-product formulas
../fact_graph/facts/9b5f259c2bbd5308.md:953:actual target edge; (P9)--(P10) give a positive angular margin.
../fact_graph/facts/9b5f259c2bbd5308.md:1008:Each primary defect has bounded L^1 norm by part 2, so their finite
../fact_graph/facts/9b5f259c2bbd5308.md:1018:-S j0=2i eta integral Phi(x,y)p(y)ds insert
../fact_graph/facts/9b5f259c2bbd5308.md:1025:the upper value is positive as well. It increases along the leg.
../fact_graph/facts/9b5f259c2bbd5308.md:1029: ||v_*-g_R||_C^N(B_b)=O(R^(-1/2)).                       (P14)
../fact_graph/facts/9b5f259c2bbd5308.md:1042:This applies to F_R, v_*, g_R, M_R and the full equality defining
../fact_graph/facts/9b5f259c2bbd5308.md:1059:Each remaining finite order has strictly positive radial L^2 integral
../fact_graph/facts/9b5f259c2bbd5308.md:1076:v_*-g_R, without a finite-order Fourier truncation.
../fact_graph/facts/9b5f259c2bbd5308.md:1099:mass can be seen directly, without extending a cylindrical approximation
../fact_graph/facts/9b5f259c2bbd5308.md:1116:The bracket is positive for 0<gamma<pi/2. Hence its squared L^2 mass
../fact_graph/facts/9b5f259c2bbd5308.md:1135:On D<=s<=2D, restricting the positive integral to D<=w<=2D gives
../fact_graph/facts/9b5f259c2bbd5308.md:1136:modulus at least cD^(-3/2), hence L^1 mass at least cD^(-1/2).
../fact_graph/facts/9b5f259c2bbd5308.md:1149:The exact opposite-face transfer preserves the outgoing symbol class with an extra D^(-3/2) factor; retain both full receiving rays until their zero extensions cancel the actual source, then expose all four tails of the finite correction in the complete inverse identity.

codex
The predecessor defines the same screen, trace space, residual, and finite fields, and its statement passes the conditional-premise check. I’m checking the new inverse argument, particularly the crack-tip flux signs and the extension to energy-dual forces.
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
exec
/bin/bash -lc "sed -n '1000,1130p' ../fact_graph/facts/9b5f259c2bbd5308.md" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
 ||F_R||_C^N(B_b)<=C_(b,N)R^(-1/2)D^(-3/2)=O(R^(-5/4)). (P13)

This uses only the actual finite sources. Some infinite supporting
lines may approach the central region; no R-distance bound was imposed
on their full continuations.

6. Primary coefficient, translations and all modes.

Each primary defect has bounded L^1 norm by part 2, so their finite
central potentials, with any fixed target derivatives, are O(R^(-1/2)).
For the panel line current use y=P+tau n+s t, |s|<=ell. Uniformly
on a fixed target ball and with every prescribed finite target derivative,

 y1+|y-x|=R+2eta tau-u.x+eta^2 s^2/(2r)+O(R^(-1/2)).

This follows by Taylor expanding the distance around r u; the linear
s terms cancel since u.t=h and e1.t=-h, and u.n=e1.n=eta.
The quadratic transverse term has coefficient eta^2. In
-S j0=2i eta integral Phi(x,y)p(y)ds insert
H_0^(1)(rho)=sqrt(2/(pi rho))exp(i[rho-pi/4])(1+O(rho^(-1))).
The change v=eta s/sqrt(r) has endpoints -1/4,1/4 and yields
precisely -m exp(i[R+2eta tau])exp(-iu.x). The remainders integrate
to O(R^(-1/2)). On either leg the phase derivative is
e1.e_e+(y-x).e_e/|y-x|. At its initial point the lower value is
(1+cos(theta)-sin(theta))/sqrt(2)+O(R^(-1/2))>c>0;
the upper value is positive as well. It increases along the leg.
One integration by parts bounds each whole finite leg integral and
its fixed target derivatives by O(R^(-1/2)). Thus

 ||v_*-g_R||_C^N(B_b)=O(R^(-1/2)).                       (P14)

The coefficient m is unchanged by (P13); the different two-arm
coefficient (1+m)/2 has no role in this geometry.

Translation by tau n preserves all lengths and kernels. The incoming
unit plane multiplies by exp(i eta tau). Uniqueness of the actual
Dirichlet problem, and directly the canonical source formulas, give
for every constructed or actual error field f in use here

 f_tau(x)=exp(i eta tau)f_0(x-tau n),
 partial_tau f_tau=exp(i eta tau)(i eta-n.grad)f_0(x-tau n). (P15)

This applies to F_R, v_*, g_R, M_R and the full equality defining
s_T[p]-g_R. The material pullback of each trace or density is merely
multiplied by exp(i eta tau), so its derivative is i eta times itself.
After pullback the entire finite inverse is fixed. No arbitrary shape
derivative or omitted inverse variation is needed for this rigid motion.

To pass to all signed modes, let f solve Helmholtz in a fixed real ball
B_b and put q=|j|. The defining Bessel power series gives

 psi_j(r,theta)=r^q exp(ij theta)(1+epsilon_q(r)),
 |epsilon_q(r)|<=exp(b^2/[4(q+1)])-1<=1/2

for all sufficiently large q. Angular orthogonality and integration on
b/2<r<b then give

 |c_j|<=C_b sqrt(q+1)b^(-q-1)||f||_L2(B_b).              (P16)

Each remaining finite order has strictly positive radial L^2 integral
and satisfies its own fixed coefficient bound. Summing (P16) shows
||f||_X_a<=C_(a,b)||f||_L2(B_b) for every a<b, with both signs and
all modes included. In independent complex coordinates the same power
series has leading factor (z1+i z2)^q or (z1-i z2)^q and radial factor
z1^2+z2^2. Consequently

 |psi_j(z)|<=exp(K^2/2)(sqrt(2)K)^q for |z|<=K.

Taking b>sqrt(2)K makes the full series absolutely and uniformly
convergent on that complex ball, so it is the required holomorphic
extension and has the analogous norm bound. For one real derivative,
multiply (Delta+1)f=0 by chi^2 conjugate(f), integrate and absorb the
cross term by Cauchy--Schwarz. This gives
||grad f||_L2(B_b)<=C||f||_L2(B_(b+1)). Apply (P16) to its derivatives.
Choose a fixed larger b>max(a,sqrt(2)K)+T0+2 in (P13)--(P15).
This proves both claimed C^1(X_a) and C^1(Z_K) bounds for F_R and
v_*-g_R, without a finite-order Fourier truncation.

Under y=kO^T x, Delta_x+k^2=k^2(Delta_y+1), and arclength in y
is k times physical arclength. Thus the physical density is k times
the normalized density; the layer potential itself has no extra
factor. The input becomes exactly exp(ikd.x). Spatial derivatives
introduce fixed factors of k and rotation entries. A physical shift
sigma On is tau=k sigma, yielding the physical derivative in the
statement. Physical modes (2/k)^q q!J_q(k|x|)exp(ij arg x) correspond
to normalized modes with weights ka and unit-modulus rotation factors.
Fixed physical complex balls become fixed normalized complex balls.
All quantitative conclusions therefore retain their stated R powers.

7. Scope checks at the first unpaid consumers.

The theorem estimates the new residual trace, not its whole inverse
response. If one later proves a supported-common-trace-to-central
bound O(R) for THIS three-edge family, the already proved lift would
make the response to e_far+e_cl^(1) O(R^(-1/2)sqrt(log(2+R))).
No such hypothesis is used in this proof. In particular a bound for
a different fixed-shape two-arm family is not a predecessor here.

The actual tip trace is a distinct consumer. Its nonvanishing unweighted
mass can be seen directly, without extending a cylindrical approximation
across a transition. On the upper leg x=B+s e_plus, in the lower-tip
coordinates of the statement,

 X=M_minus+aD, Y=-(s+b0D),
 rho=sqrt(X^2+Y^2), gamma=arctan((s+b0D)/(M_minus+aD)),
 omega=2pi-gamma.

For s=Rv, L_plus/4<=v<=L_plus/2, both Fresnel arguments are negative
and bounded away from zero by c sqrt(R). In this sector U_Lminus=0.
The two exact Fresnel tails give uniformly

 h_minus(B+s e_plus)=p(E_minus)exp(i rho)rho^(-1/2)D_H(gamma)
                         +O(R^(-3/2)),
 D_H(gamma)=exp(i pi/4)/(2sqrt(2pi))
       [sec((gamma+pi/4)/2)-sec((gamma-pi/4)/2)].

The bracket is positive for 0<gamma<pi/2. Hence its squared L^2 mass
on that actual O(R) window tends to

 integral_(L_plus/4)^(L_plus/2)
 |D_H(arctan(v/L_minus))|^2/sqrt(L_minus^2+v^2)dv>0.

The own-tip h_plus is zero there. This calculation does not preclude
smallness of an oscillatory full inverse pairing, but prevents replacing
that issue by a claim of vanishing full unweighted tip trace. The tip
field has other geometric sectors; part 3 was not applied to a fictitious
global outgoing-symbol replacement of that field.

The outgoing phase restriction is essential even in the exact slit
kernel. Replacing exp(iw)b(D+w) by exp(-iw)(D+w)^(-3/2) in the slit
part removes its w oscillation and gives

mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
web search: 
web search: Chandler-Wilde Spence Gibbs Smyshlyaev 1708.08415 Lemma 2.1 Morawetz identity real vector field Z alpha beta 2 Re Mv Lv divergence ...
web search: 
web search: 'Lemma 2.1'
codex
The face signs and explicit crack-tip calculation give the nonpositive boundary fluxes the estimate needs. The cited arXiv version also contains the stated multiplier identity and exterior-sphere inequality. I’m now checking the functional-analytic extension and the residual estimates.
web search: 
web search: 
codex
The energy-dual extension preserves the stated norm and the outgoing condition. The trace lift, translation formula, and full signed-mode estimates then give the claimed residual bound. I found no errors or gaps in these steps and am completing the final report.
exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/synthesize-verification-report/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
---
name: synthesize-verification-report
description: Aggregate all detected errors and gaps into the final verification report, apply strict accept/reject logic, and produce repair hints when rejected.
---

# Synthesize Verification Report

Produce the final verification output JSON and verdict.

## Input Contract

Aggregate all findings you produced earlier in this verification session — the
per-item records from the sequential check and the reference check, held in
context. Each issue must include `location` and `issue`.

## Procedure

1. Collect all critical errors and all gaps from previous checks.
2. Build a complete `verification_report` object with:
   - `summary`
   - `critical_errors`
   - `gaps`
3. Apply strict verdict rule:
   - `correct` iff `critical_errors=[]` and `gaps=[]`.
   - otherwise `wrong`.
4. If verdict is `wrong`, produce concrete non-empty `repair_hints`.
5. Self-check the JSON against its schema before emitting — do this by reasoning, not by calling a tool:
   - `verdict` is exactly `"correct"` or `"wrong"`,
   - `repair_hints` is non-empty **iff** `verdict == "wrong"` (empty string when `"correct"`),
   - every entry of `critical_errors` and `gaps` has both `location` and `issue`,
   - the verdict is consistent with the rule in step 3 (any critical error or gap forces `"wrong"`).
   If the self-check fails, correct the object before continuing.
6. Write the final JSON to the run's result file and emit it as your final message.
   Use the exact absolute output path supplied in the launch prompt
   (by default `runs/{run_id}/verification.json` in the verifier home).
   The verify service reads this file
   back and returns it verbatim as the HTTP `/verify` response; you invoke no MCP
   tool to persist it. Stop only after the file is written and the same JSON is
   your final message.

## Output Contract

Final output JSON:

```json
{
  "verification_report": {
    "summary": "string",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
```

If there is any error or gap, verdict must be `"wrong"` and `repair_hints` must be non-empty.

## Tools

- None — you build, self-check, and write the report by reasoning. The final JSON
  is written to the output path supplied in the launch prompt; the verify service returns it
  as the `/verify` response.

(The verdict is the verifier's only output — no memory is written; the worker does
all writing to global memory and the fact graph.)

exec
/bin/bash -lc 'ls -ld /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier/runs/20261022T025341Z_06e3f4a6b668' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
drwxr-xr-x 2 ddd ddd 4096 Oct 22 10:53 /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier/runs/20261022T025341Z_06e3f4a6b668

apply patch
patch: completed
/home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier/runs/20261022T025341Z_06e3f4a6b668/verification.json
diff --git a/runtime/projects/sff2d-connected/verifier/runs/20261022T025341Z_06e3f4a6b668/verification.json b/runtime/projects/sff2d-connected/verifier/runs/20261022T025341Z_06e3f4a6b668/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..6fc8c72a02fa1e705c2f8ba844286a3c3c36d340
--- /dev/null
+++ b/runtime/projects/sff2d-connected/verifier/runs/20261022T025341Z_06e3f4a6b668/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The statement and all six proof sections pass sequential verification. The hypotheses and notation are sufficiently specified, including the energy-dual convention and the predecessor-defined sources. Fact 9b5f259c2bbd5308 supplies the claimed finite-screen solvability, common lifts, exact identities, residual bounds, and finite-field estimates; its statement contains no prohibited conditional premise. No hard-prohibition violation was found. In Section 1, the geometry, cutoff placement, derivative bound, and signs on all six faces are correct. In Section 2, the sector expansions exclude the singular branches by finite energy, all four node sectors have exponent greater than one half, and each free-tip circle contributes exactly the stated nonpositive flux. Thus no vertex contribution is omitted. In Section 3, the differentiated identity, uniform bulk positivity, and outgoing exterior identity yield the asserted O(R) estimate for smooth compact loads. The external theorem search returned no matching statements; the subsequent primary-source check verified the exact version and applicable formulas in [CWGSS, arXiv:1708.08415v5, Lemmas 2.1, 2.3 and 2.4](https://arxiv.org/pdf/1708.08415v5). The proof uses these local identities with their correct hypotheses, without importing the paper's obstacle theorem. In Section 4, incoming adjoint duality gives the local L2 estimate with the specified energy-dual norm. The weak cutoff energy identity upgrades it to H1, and the supported approximation and exterior commutator argument establish existence, the Friedrichs condition, and outgoingness for every allowed dual force. Uniqueness and translation uniformity follow as stated. Section 5 correctly converts the common trace lift into an admissible supported force and obtains the residual bound and its translation derivative. Section 6 controls both signs and every angular order, justifies the complex extension on each fixed ball, and preserves the exact tip pairing in the inverse identity. The predecessor's remaining finite-field bounds give the asserted estimate for E_R. Fixed-frequency physical scaling preserves the powers of R and gives the displayed translation derivative. Consequently all claimed estimates and identities are established, with no conclusion of smallness for the actual tip response.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

diff --git a/runtime/projects/sff2d-connected/verifier/runs/20261022T025341Z_06e3f4a6b668/verification.json b/runtime/projects/sff2d-connected/verifier/runs/20261022T025341Z_06e3f4a6b668/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..6fc8c72a02fa1e705c2f8ba844286a3c3c36d340
--- /dev/null
+++ b/runtime/projects/sff2d-connected/verifier/runs/20261022T025341Z_06e3f4a6b668/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The statement and all six proof sections pass sequential verification. The hypotheses and notation are sufficiently specified, including the energy-dual convention and the predecessor-defined sources. Fact 9b5f259c2bbd5308 supplies the claimed finite-screen solvability, common lifts, exact identities, residual bounds, and finite-field estimates; its statement contains no prohibited conditional premise. No hard-prohibition violation was found. In Section 1, the geometry, cutoff placement, derivative bound, and signs on all six faces are correct. In Section 2, the sector expansions exclude the singular branches by finite energy, all four node sectors have exponent greater than one half, and each free-tip circle contributes exactly the stated nonpositive flux. Thus no vertex contribution is omitted. In Section 3, the differentiated identity, uniform bulk positivity, and outgoing exterior identity yield the asserted O(R) estimate for smooth compact loads. The external theorem search returned no matching statements; the subsequent primary-source check verified the exact version and applicable formulas in [CWGSS, arXiv:1708.08415v5, Lemmas 2.1, 2.3 and 2.4](https://arxiv.org/pdf/1708.08415v5). The proof uses these local identities with their correct hypotheses, without importing the paper's obstacle theorem. In Section 4, incoming adjoint duality gives the local L2 estimate with the specified energy-dual norm. The weak cutoff energy identity upgrades it to H1, and the supported approximation and exterior commutator argument establish existence, the Friedrichs condition, and outgoingness for every allowed dual force. Uniqueness and translation uniformity follow as stated. Section 5 correctly converts the common trace lift into an admissible supported force and obtains the residual bound and its translation derivative. Section 6 controls both signs and every angular order, justifies the complex extension on each fixed ball, and preserves the exact tip pairing in the inverse identity. The predecessor's remaining finite-field bounds give the asserted estimate for E_R. Fixed-frequency physical scaling preserves the powers of R and gives the displayed translation derivative. Consequently all claimed estimates and identities are established, with no conclusion of smallness for the actual tip response.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier/runs/20261022T025341Z_06e3f4a6b668/verification.json' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
{
  "verification_report": {
    "summary": "The statement and all six proof sections pass sequential verification. The hypotheses and notation are sufficiently specified, including the energy-dual convention and the predecessor-defined sources. Fact 9b5f259c2bbd5308 supplies the claimed finite-screen solvability, common lifts, exact identities, residual bounds, and finite-field estimates; its statement contains no prohibited conditional premise. No hard-prohibition violation was found. In Section 1, the geometry, cutoff placement, derivative bound, and signs on all six faces are correct. In Section 2, the sector expansions exclude the singular branches by finite energy, all four node sectors have exponent greater than one half, and each free-tip circle contributes exactly the stated nonpositive flux. Thus no vertex contribution is omitted. In Section 3, the differentiated identity, uniform bulk positivity, and outgoing exterior identity yield the asserted O(R) estimate for smooth compact loads. The external theorem search returned no matching statements; the subsequent primary-source check verified the exact version and applicable formulas in [CWGSS, arXiv:1708.08415v5, Lemmas 2.1, 2.3 and 2.4](https://arxiv.org/pdf/1708.08415v5). The proof uses these local identities with their correct hypotheses, without importing the paper's obstacle theorem. In Section 4, incoming adjoint duality gives the local L2 estimate with the specified energy-dual norm. The weak cutoff energy identity upgrades it to H1, and the supported approximation and exterior commutator argument establish existence, the Friedrichs condition, and outgoingness for every allowed dual force. Uniqueness and translation uniformity follow as stated. Section 5 correctly converts the common trace lift into an admissible supported force and obtains the residual bound and its translation derivative. Section 6 controls both signs and every angular order, justifies the complex extension on each fixed ball, and preserves the exact tip pairing in the inverse identity. The predecessor's remaining finite-field bounds give the asserted estimate for E_R. Fixed-frequency physical scaling preserves the powers of R and gives the displayed translation derivative. Consequently all claimed estimates and identities are established, with no conclusion of smallness for the actual tip response.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}

diff --git a/runtime/projects/sff2d-connected/verifier/runs/20261022T025341Z_06e3f4a6b668/verification.json b/runtime/projects/sff2d-connected/verifier/runs/20261022T025341Z_06e3f4a6b668/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..6fc8c72a02fa1e705c2f8ba844286a3c3c36d340
--- /dev/null
+++ b/runtime/projects/sff2d-connected/verifier/runs/20261022T025341Z_06e3f4a6b668/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The statement and all six proof sections pass sequential verification. The hypotheses and notation are sufficiently specified, including the energy-dual convention and the predecessor-defined sources. Fact 9b5f259c2bbd5308 supplies the claimed finite-screen solvability, common lifts, exact identities, residual bounds, and finite-field estimates; its statement contains no prohibited conditional premise. No hard-prohibition violation was found. In Section 1, the geometry, cutoff placement, derivative bound, and signs on all six faces are correct. In Section 2, the sector expansions exclude the singular branches by finite energy, all four node sectors have exponent greater than one half, and each free-tip circle contributes exactly the stated nonpositive flux. Thus no vertex contribution is omitted. In Section 3, the differentiated identity, uniform bulk positivity, and outgoing exterior identity yield the asserted O(R) estimate for smooth compact loads. The external theorem search returned no matching statements; the subsequent primary-source check verified the exact version and applicable formulas in [CWGSS, arXiv:1708.08415v5, Lemmas 2.1, 2.3 and 2.4](https://arxiv.org/pdf/1708.08415v5). The proof uses these local identities with their correct hypotheses, without importing the paper's obstacle theorem. In Section 4, incoming adjoint duality gives the local L2 estimate with the specified energy-dual norm. The weak cutoff energy identity upgrades it to H1, and the supported approximation and exterior commutator argument establish existence, the Friedrichs condition, and outgoingness for every allowed dual force. Uniqueness and translation uniformity follow as stated. Section 5 correctly converts the common trace lift into an admissible supported force and obtains the residual bound and its translation derivative. Section 6 controls both signs and every angular order, justifies the complex extension on each fixed ball, and preserves the exact tip pairing in the inverse identity. The predecessor's remaining finite-field bounds give the asserted estimate for E_R. Fixed-frequency physical scaling preserves the powers of R and gives the displayed translation derivative. Consequently all claimed estimates and identities are established, with no conclusion of smallness for the actual tip response.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

codex
{
  "verification_report": {
    "summary": "The statement and all six proof sections pass sequential verification. The hypotheses and notation are sufficiently specified, including the energy-dual convention and the predecessor-defined sources. Fact 9b5f259c2bbd5308 supplies the claimed finite-screen solvability, common lifts, exact identities, residual bounds, and finite-field estimates; its statement contains no prohibited conditional premise. No hard-prohibition violation was found. In Section 1, the geometry, cutoff placement, derivative bound, and signs on all six faces are correct. In Section 2, the sector expansions exclude the singular branches by finite energy, all four node sectors have exponent greater than one half, and each free-tip circle contributes exactly the stated nonpositive flux. Thus no vertex contribution is omitted. In Section 3, the differentiated identity, uniform bulk positivity, and outgoing exterior identity yield the asserted O(R) estimate for smooth compact loads. The external theorem search returned no matching statements; the subsequent primary-source check verified the exact version and applicable formulas in [CWGSS, arXiv:1708.08415v5, Lemmas 2.1, 2.3 and 2.4](https://arxiv.org/pdf/1708.08415v5). The proof uses these local identities with their correct hypotheses, without importing the paper's obstacle theorem. In Section 4, incoming adjoint duality gives the local L2 estimate with the specified energy-dual norm. The weak cutoff energy identity upgrades it to H1, and the supported approximation and exterior commutator argument establish existence, the Friedrichs condition, and outgoingness for every allowed dual force. Uniqueness and translation uniformity follow as stated. Section 5 correctly converts the common trace lift into an admissible supported force and obtains the residual bound and its translation derivative. Section 6 controls both signs and every angular order, justifies the complex extension on each fixed ball, and preserves the exact tip pairing in the inverse identity. The predecessor's remaining finite-field bounds give the asserted estimate for E_R. Fixed-frequency physical scaling preserves the powers of R and gives the displayed translation derivative. Consequently all claimed estimates and identities are established, with no conclusion of smallness for the actual tip response.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
diff --git a/runtime/projects/sff2d-connected/verifier/runs/20261022T025341Z_06e3f4a6b668/verification.json b/runtime/projects/sff2d-connected/verifier/runs/20261022T025341Z_06e3f4a6b668/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..6fc8c72a02fa1e705c2f8ba844286a3c3c36d340
--- /dev/null
+++ b/runtime/projects/sff2d-connected/verifier/runs/20261022T025341Z_06e3f4a6b668/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The statement and all six proof sections pass sequential verification. The hypotheses and notation are sufficiently specified, including the energy-dual convention and the predecessor-defined sources. Fact 9b5f259c2bbd5308 supplies the claimed finite-screen solvability, common lifts, exact identities, residual bounds, and finite-field estimates; its statement contains no prohibited conditional premise. No hard-prohibition violation was found. In Section 1, the geometry, cutoff placement, derivative bound, and signs on all six faces are correct. In Section 2, the sector expansions exclude the singular branches by finite energy, all four node sectors have exponent greater than one half, and each free-tip circle contributes exactly the stated nonpositive flux. Thus no vertex contribution is omitted. In Section 3, the differentiated identity, uniform bulk positivity, and outgoing exterior identity yield the asserted O(R) estimate for smooth compact loads. The external theorem search returned no matching statements; the subsequent primary-source check verified the exact version and applicable formulas in [CWGSS, arXiv:1708.08415v5, Lemmas 2.1, 2.3 and 2.4](https://arxiv.org/pdf/1708.08415v5). The proof uses these local identities with their correct hypotheses, without importing the paper's obstacle theorem. In Section 4, incoming adjoint duality gives the local L2 estimate with the specified energy-dual norm. The weak cutoff energy identity upgrades it to H1, and the supported approximation and exterior commutator argument establish existence, the Friedrichs condition, and outgoingness for every allowed dual force. Uniqueness and translation uniformity follow as stated. Section 5 correctly converts the common trace lift into an admissible supported force and obtains the residual bound and its translation derivative. Section 6 controls both signs and every angular order, justifies the complex extension on each fixed ball, and preserves the exact tip pairing in the inverse identity. The predecessor's remaining finite-field bounds give the asserted estimate for E_R. Fixed-frequency physical scaling preserves the powers of R and gives the displayed translation derivative. Consequently all claimed estimates and identities are established, with no conclusion of smallness for the actual tip response.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

tokens used
96,645
{
  "verification_report": {
    "summary": "The statement and all six proof sections pass sequential verification. The hypotheses and notation are sufficiently specified, including the energy-dual convention and the predecessor-defined sources. Fact 9b5f259c2bbd5308 supplies the claimed finite-screen solvability, common lifts, exact identities, residual bounds, and finite-field estimates; its statement contains no prohibited conditional premise. No hard-prohibition violation was found. In Section 1, the geometry, cutoff placement, derivative bound, and signs on all six faces are correct. In Section 2, the sector expansions exclude the singular branches by finite energy, all four node sectors have exponent greater than one half, and each free-tip circle contributes exactly the stated nonpositive flux. Thus no vertex contribution is omitted. In Section 3, the differentiated identity, uniform bulk positivity, and outgoing exterior identity yield the asserted O(R) estimate for smooth compact loads. The external theorem search returned no matching statements; the subsequent primary-source check verified the exact version and applicable formulas in [CWGSS, arXiv:1708.08415v5, Lemmas 2.1, 2.3 and 2.4](https://arxiv.org/pdf/1708.08415v5). The proof uses these local identities with their correct hypotheses, without importing the paper's obstacle theorem. In Section 4, incoming adjoint duality gives the local L2 estimate with the specified energy-dual norm. The weak cutoff energy identity upgrades it to H1, and the supported approximation and exterior commutator argument establish existence, the Friedrichs condition, and outgoingness for every allowed dual force. Uniqueness and translation uniformity follow as stated. Section 5 correctly converts the common trace lift into an admissible supported force and obtains the residual bound and its translation derivative. Section 6 controls both signs and every angular order, justifies the complex extension on each fixed ball, and preserves the exact tip pairing in the inverse identity. The predecessor's remaining finite-field bounds give the asserted estimate for E_R. Fixed-frequency physical scaling preserves the powers of R and gives the displayed translation derivative. Consequently all claimed estimates and identities are established, with no conclusion of smallness for the actual tip response.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
