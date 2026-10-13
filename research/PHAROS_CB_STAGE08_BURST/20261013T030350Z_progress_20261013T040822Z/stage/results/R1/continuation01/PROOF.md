# R1 continuation01: complete real-Green reconstruction

This is exposed-source helper advice, not a verified fact. The old R1 body is
preserved. The direct human override and both requested control sources have
actually been read; the old absolute stop is superseded, with no replacement
wallclock. C1 native review is outside this continuation.

## First saved carrying formulas

Fix the original strict nested pair, shell Omega, unit plane p, and
L=Delta+k^2. Both nu_- and nu_+ point from their own material into fluid.
Put u=U_-|Omega, r=partial_nu+ u, T=partial_d-ik, e=p^2 conjugate(u)-u,
f=4ik p^2 conjugate(Tu), and kappa=p^2 conjugate(r)-r.
The shell outer normal equals nu_+ on the outer wall and -nu_- on the inner.
In the OPEN original inner exterior, extension by zero gives

    L(1_Omega e)=1_Omega f-kappa delta_Gamma+.

For the original outgoing Dirichlet Green kernel L_x G(x,y)=-delta_y,
write V=G*(1_Omega f), W=G*(kappa delta_Gamma+). Thus

    1_Omega e=W-V,     w=W|Gamma+=V|Gamma+.

With (a,b)=integral conjugate(a)b, the paired complete response is

    (V,f)-(W,f)=4k^2 ||u||^2,
    (W,f)=(w,kappa)=(S kappa,kappa).

Let H=Re G on G_- times G_-, and beta=Im(conjugate(p)r).
Since kappa=-2i p beta and beta is real, the same mixed work is

    Re (W,f)=4 integral integral H(x,z) cos(k d.(z-x)) beta(x)beta(z).

Its source mean is integral beta=-gamma ||F||^2, gamma=k/(16pi^2).
Reality and this nonzero mean do not give a sign for the real Helmholtz
quadratic. The completed proof, operator domains and comparison with A1/D1/D2
appear below, reconstructed from the actual accepted source proofs.

The eventual consumer must control the COMPLETE difference

    integral integral_Omega H(x,y) Re(conjugate(f(y))f(x))
      -4 integral integral_Gamma+ H(x,z) cos(k d.(z-x)) beta(x)beta(z).

The exact identity makes it 4k^2 ||u||^2>0. A nonpositive upper bound would
exclude the original nested pair; it is not supplied by radiation positivity.

## 1. Geometry, inner products, and the operators actually used

Sections 1--7 and 9 concern the hypothetical ORIGINAL strict nested pair;
Section 8 identifies separately the broader D1 and one-exterior scopes.
The nested hypotheses are: fixed k>0 and d in S^2, p=exp(ik d.x) with coefficient one,
closure(D_-) compactly contained in D_+, both original complete smooth
one-sided walls and connected own exteriors, and the same complete complex
FF4 far field F. The original CB material/boundary assumptions are retained;
no further topological, spectral or geometric restriction is added.
Let Omega=D_+ minus closure(D_-), U=U_- on its complete exterior G_-,
u=U|Omega, q=partial_nu- U and r=partial_nu+ U. Exterior uniqueness
identifies U with U_+ on G_+, so r is the ACTUAL outer-obstacle source.
Smoothness and zero trace put u in the complete Dirichlet eigenspace E.
It is nonzero, since otherwise continuation in connected G_- contradicts
the prescribed plane at infinity.

Throughout (a,b)=integral conjugate(a)b is linear in its SECOND slot.
We distinguish the surface trace operator S from its potential Pcal:

    Pcal sigma(x)=integral_Gamma+ G(x,z) sigma(z) dS_z,
    S sigma=trace_Gamma+ Pcal sigma,
    Gcal f(x)=integral_Omega G(x,y) f(y) dy.                 (1.1)

Here G is the outgoing Dirichlet Green kernel of the COMPLETE G_-, with
L_x G(x,y)=-delta_y and G(x,y)=G(y,x). No Green kernel is obtained from
the single measured incident column; it is a mathematical operator of the
given geometry. Accepted ccec proof Sections 0.1, 0.2, 0.5, 1 and 2 supply
and justify this fixed outgoing inverse, including the full spherical DtN
construction at every k>0.

The domains needed here are concrete:

* On X_R=G_- intersect B_R, with both original obstacles strictly inside
  the sphere, X={z in H^1(X_R): trace_Gamma- z=0}. The complete outgoing
  variational operator X -> X' is an isomorphism, where X' is the continuous
  anti-dual tested by conjugate(z). It is an exterior inverse,
  not a resonant shell inverse.
* A volume f in L^2(Omega), extended by zero, and a density sigma in
  L^2(Gamma+) both define bounded functionals on X by the volume and trace
  inequalities. Therefore Gcal and Pcal map to H^1(X_R), with zero inner
  trace. Their sphere traces and far fields depend continuously on these
  data. The constants depend on the fixed geometry and k.
* The single layer has one H^{1/2} trace, so S:L^2(Gamma+)->H^{1/2}(Gamma+)
  is bounded, hence is a compact L^2 operator. Its normal jump is
  partial_nu+^ext Pcal sigma-partial_nu+^int Pcal sigma=-sigma in H^{-1/2}.
  The volume potential is locally H^2 across Gamma+ and has no normal jump.
  At Gamma- it is H^2 by zero-Dirichlet boundary regularity for L^2 forcing.
* On the smooth bounded shell, L_D=k^2-A, with A=-Delta_D and
  Dom(A)=H^2(Omega) intersect H_0^1(Omega). Pi projects onto ALL of
  E=ker L_D, Q=I-Pi, and R_Omega=(L_D|E-perp)^(-1)Q maps L^2 to Dom(A).
  The inverse has the actual spectral gap and every lower/upper eigenvalue.
  No geometry-uniform norm or sign is assigned to it.

For L^2 surface data, these statements follow directly from ccec's weak
inverse and layer construction. Local H^2 of the volume potential follows
from its L^2 distributional Laplacian, using the interior difference-quotient
estimate in that proof; there is no sheet forcing. Every actual u,q,r,f,
kappa below is smooth on its own closed shell/wall. For smooth densities
the weak formulas coincide with the classical one-sided formulas. We do
not assign a quadratic self-pairing or finite energy to arbitrary wall
distributions. Only L^2 extensions and the actual smooth data are used.

Surface double integrals below are absolutely defined for the actual smooth
data: |x-z|^{-1} is locally integrable in surface dimension two, and the
Dirichlet correction is smooth near Gamma+ times Gamma+ because Gamma+
is separated from Gamma-. Surface L^2 quadratic forms extend by local
Schur bounds, equivalently by the bounded trace operator. Volume double
integrals are defined by (Gcal f,f), or by the limit of smooth compact
volume approximations converging in L^2(Omega). The bounded outgoing
inverse proves convergence of these pairings. We do not need an unproved
pointwise bound on G when both volume variables approach Gamma-. Mixed
volume/wall work is defined by the same bounded potential maps and Green's
formula. These conventions preserve the entire response and all wall limits.

## 2. The complete modulation and every boundary sign

Set T=partial_d-ik, Jz=p^2 conjugate(z), e=Ju-u and

    f=Le=4ik JTu,       kappa_-=p^2 conjugate(q)-q,
    kappa=kappa_+=p^2 conjugate(r)-r.                       (2.1)

Indeed Delta(p^2 conjugate(u))=-4k^2p^2 conjugate(u)
+4ikp^2 partial_d conjugate(u)+p^2 Delta conjugate(u).
Combining with Lu=0 gives 4ik p^2[partial_d conjugate(u)+ik conjugate(u)],
which is 4ik JTu. Since u=0 on both walls, e=0 there and the derivatives
of p do not contribute to its wall conormal. For any homogeneous smooth Z
on the closed shell, bilinear Green is therefore

    integral_Gamma+ Z kappa - integral_Gamma- Z kappa_-
       =integral_Omega Z f.                                 (2.2)

The minus inner sign is the shell normal -nu_-. Let e_0 be e on Omega
and zero on G_+. Its zero outer trace gives e_0 in H^1 locally on G_-,
with zero inner trace, and distributionally IN THE OPEN SET G_-

    L e_0=1_Omega f-kappa delta_Gamma+.                      (2.3)

There is no inner-wall distribution in this open set; kappa_- remains its
boundary conormal. With W=Pcal kappa and V=Gcal f, the right sides of
their equations give L(W-V)=L e_0, and both have the same zero inner trace
and outgoing behavior. The complete exterior inverse yields

    e_0=W-V.                                                (2.4)

Thus W=V everywhere in G_+, not only at infinity. Their outer traces w
agree; the volume derivative is continuous while the surface derivative
has jump -kappa. Hence

    partial_nu+^int W-partial_nu+ V=kappa,
    partial_nu+^ext W-partial_nu+ V=0,
    partial_nu- W-partial_nu- V=kappa_-.                     (2.5)

Testing (2.2) by the outgoing Poisson extension of an arbitrary smooth
inner trace g gives precisely A2.3 in the weak conormal sense:

    kappa_-(y)=integral_Gamma+ P(x,y) kappa(x) dS_x
                 -integral_Omega P(x,y) f(x) dx,
    P(x,y)=partial_nu_y G(x,y).                              (2.6)

This is first an equality in H^{-1/2}(Gamma-); actual smoothness makes the
conormal smooth. Its volume normal derivative is understood weakly rather
than as an unjustified pointwise integral at the inner wall.

To compute the energy, multiplication by ell=d.x preserves Dom(A) and
L_D(ell u)=2partial_d u. Self-adjointness against every E vector gives
Pi partial_d u=0, in particular (u,partial_d u)=0. Consequently

    (Ju,JTu)=(Tu,u)=ik ||u||^2,
    (Ju,f)=-4k^2||u||^2,       (u,f)=0,
    (e,f)=-4k^2||u||^2.                                    (2.7)

The scalar 4ik belongs in the second slot; losing its conjugation when it
is moved to the first slot changes this sign. With

    c=Pi Ju-u in E,       h=QJu=R_Omega f,
    e=c+h,

one has (c,f)=0 and (h,f)=-4k^2||u||^2. The complete expansion is

    h=sum_(lambda_l != k^2) (phi_l,f)/(k^2-lambda_l) phi_l,
    (h,f)=sum_(lambda_l != k^2) |(phi_l,f)|^2/(k^2-lambda_l)
         =-4k^2||u||^2.                                    (2.8)

It converges in Dom(A)'s graph norm, hence H^2 on this smooth shell;
its conormal converges in H^{1/2}, in particular H^{-1/2}. The scalar
series is absolutely convergent, since the spectral gap from k^2 on
the entire complement is positive. BOTH denominator signs remain.
The nonzero c is not discarded: accepted 4cd's proved compression gives
||c|| >= (1-1/sqrt(2))||u||. Its paired energy vanishes, not its conormal.

## 3. Surface kernel, mixed work, and the sign of radiation

Define mathcal C=(W,f)_Omega and mathcal V=(V,f)_Omega. Equation (2.4)
and (2.7) give the COMPLEX equality

    mathcal V-mathcal C=4k^2||u||^2=:E_0>0.                 (3.1)

Green on the shell between W and e uses LW=0 there, W=0 at Gamma-,
and e=0 at both walls. It gives

    mathcal C=(w,kappa)_Gamma+=(S kappa,kappa).             (3.2)

For any e_E in E, extension by zero into G_+ has source
-r_E delta_Gamma+, where r_E=partial_nu+ e_E. Therefore

    Pcal r_E=1_Omega e_E,       S r_E=0.                    (3.3)

Conversely, if sigma in L^2(Gamma+) has S sigma=0, outgoing Dirichlet
uniqueness on G_+ makes Pcal sigma zero there. Its shell restriction lies
in E; the jump then gives sigma=r_E. Smooth shell regularity also shows
that this L^2 kernel consists of smooth densities. Thus

    ker_(L2) S={partial_nu+ e_E:e_E in E}.                  (3.4)

All multiplicities are retained. In particular Sr=S conjugate(r)=0.
The L^2 adjoint has kernel conjugate(G(x,z)) by symmetry; conjugation of
S conjugate(r)=0 gives S* r=0, and likewise S* conjugate(r)=0. Write

    H_G=(S+S*)/2,       K_G=(S-S*)/(2i).

Their kernels are respectively Re G and Im G, both real symmetric; both
annihilate r and conjugate(r). The actual-source orthogonality
(S sigma,r)=(S sigma,conjugate(r))=0 follows, without asserting S sigma=0.
Set tau=p^2 conjugate(r), so kappa=tau-r. Then

    w=S tau=[S,M]conjugate(r),       M sigma=p^2 sigma,
    mathcal C=(S tau,tau)=(S kappa,kappa).                  (3.5)

The commutator kernel is G(x,z)[p(z)^2-p(x)^2]. Its multiplier difference
is O(|x-z|), removing the leading 1/|x-z| surface singularity. It is bounded
near the diagonal, though its directional limiting value need not be smooth.
No small norm follows as k or the original geometry varies.

Let mathfrak F be the common FF4 far field of W and V. The complete
zero-inner-trace weak energy identity for LZ=-rho gives

    Im integral_S_R conjugate(Z)partial_r Z
       =-Im (Z,rho).

For W this rho is kappa delta_Gamma+; for V it is 1_Omega f. Passing to
the outgoing limit yields, with gamma=k/(16pi^2),

    Im mathcal C=Im mathcal V=-gamma||mathfrak F||^2.       (3.6)

Equivalently (sigma,K_G sigma)=gamma||F_(Pcal sigma)||^2>=0,
whereas Im(S sigma,sigma) has the NEGATIVE sign. There is no sign claim
for H_G. Radiation cancels completely from (3.1).

## 4. Full real-Green phase commutator and the beta formula

For this section put H(x,z)=Re G(x,z) and

    t=d.(z-x),       B(x,z)=r(x)conjugate(r(z)).

Since K_G is real symmetric, its quadratic contribution to mathcal C
is purely imaginary. Hence (3.5) gives

    Re mathcal C=integral integral H(x,z)
                  Re[conjugate(tau(x))tau(z)] dS_z dS_x.

But conjugate(tau(x))tau(z)=exp(2ikt)B(x,z), and
integral integral H Re B=0 by H_G r=0. Therefore EXACTLY

    Re mathcal C=integral integral H(x,z) Bcal(x,z),
    Bcal=(cos(2kt)-1)Re B-sin(2kt)Im B.                    (4.1)

The sine and Im B both reverse sign on swapping x,z, so their product
is symmetric and survives. This is not an odd integral. Actual r does
not have a globally chosen real phase.

Now define the real smooth sources alpha=Re(conjugate(p)r) and
beta=Im(conjugate(p)r). Then

    r=p(alpha+i beta),       kappa=-2ip beta.               (4.2)

Substitute (4.2) into (3.2), using the real symmetric kernel H. The
imaginary part of exp(ikt) cancels against the real symmetric product
beta(x)beta(z), giving the equivalent FULL quadratic

    Re mathcal C=4 integral integral H(x,z)cos(kt)
                                      beta(x)beta(z) dS_z dS_x.
                                                                  (4.3)

Thus (4.1) and (4.3) are the same scalar, not independent restrictions.
Their integrands have different diagonal appearances: (4.1) is O(|x-z|),
whereas the unsubtracted beta representation retains an integrable
beta(x)beta(z)/|x-z| singularity. The cancellation converting one to the
other is a WHOLE-WALL kernel identity; it cannot be imposed separately
on a small disk. This distinction matters for any localization estimate.

The original physical representation gives F(d)=-integral conjugate(p)r.
For the actual scattered field, complete Green supplies
conjugate(F(d))=F(d)-2i gamma||F||^2. Therefore

    integral beta=-Im F(d)=-gamma||F||^2<0,
    integral conjugate(p)kappa=2i gamma||F||^2.             (4.4)

Cauchy--Schwarz and |p|=1 consequently give the actual defect lower
bound ||kappa||_L2 >= 2gamma||F||^2/|Gamma+|^(1/2)>0. This is A2.20's
complete-wall lower bound, not a source-separating upper estimate.

No positivity of H cos(kt) follows from this negative mean. Pointwise
beta may change sign. The corresponding inner-wall defect has the same
nonzero moment, while

    integral_Omega conjugate(p) f
       =4ik integral_Omega partial_d(p conjugate(u))=0.     (4.5)

The zero trace of u pays the last equality. This verifies the full
two-wall balance (2.2) for Z=conjugate(p); it does not set either wall
defect to zero.

Here is an additional real-operator resolution of exactly this functional.
Let P multiply by p on Gamma+, and decompose

    P* H_G P=K+i A,
    K(x,z)=H(x,z)cos(kt),       A(x,z)=H(x,z)sin(kt).

On real L^2, K is self-adjoint and A is skew-adjoint. The full null
equation H_G r=0 becomes two correlated real equations

    K alpha=A beta,       K beta=-A alpha.                 (4.6)

Consequently

    (alpha,K alpha)_R=(beta,K beta)_R=(alpha,A beta)_R,
    (alpha,K beta)_R=(beta,K alpha)_R=0.                   (4.7)

The real inner product here is the ordinary real integral. Thus the
cosine quadratic has the same value on alpha and beta, but no sign is
created; the retained skew kernel fixes their correlation. This is a
direct real reformulation of the actual-source kernel equation, not a
positivity premise on freely prescribed alpha,beta.

## 5. Diagonal expansion, its integration, and what it does not control

Let d_T=d-delta nu_+, delta=d.nu_+, and

    j_r=Im(conjugate(r)grad_Gamma+ r),
    j_a=j_(r/p)=j_r-k|r|^2 d_T.                            (5.1)

The symbol a=r/p in j_a is only a nonvanishing-plane demodulation; no
division by r or its zeros occurs. In smooth tangent coordinates
z=x+xi+O(|xi|^2),

    t=d_T.xi+O(|xi|^2),
    Im B=-j_r.xi+O(|xi|^2),       Re B=|r|^2+O(|xi|).

Expansion of (4.1) yields

    Bcal(x,z)=2k(d_T.xi)(j_a.xi)+O(|xi|^3).                (5.2)

The leading coefficient is PLUS: the two minus signs from -sin(2kt)
and Im B cancel. The -2k^2 term from cos(2kt)-1 changes j_r to j_a.
Since H(x,z)=1/(4pi|xi|)+O(1), the real commutator integrand is

    H Bcal=k(d_T.xi)(j_a.xi)/(2pi|xi|)+O(|xi|^2).          (5.3)

Use geodesic normal coordinates on the compact surface, with a radius
below its injectivity radius. The induced area is (1+O(|xi|^2))d xi.
In A2's more general tangent charts the weaker area factor 1+O(|xi|)
already suffices for the same leading coefficient and O(epsilon^4)
remainder. At a fixed x, integration over |xi|<epsilon gives

    D_epsilon(x):=integral_(dist_Gamma(x,z)<epsilon) H Bcal dS_z
       =(k epsilon^3/6)d_T.j_a(x)+O(epsilon^4).             (5.4)

Indeed integral_0^(2pi)(d_T.theta)(j_a.theta)dtheta=pi d_T.j_a
and integral_0^epsilon rho^2 drho=epsilon^3/3. Compact smoothness
makes the remainder uniform in x, so it may be integrated over the
whole wall. All zeros of r and points d_T=0 remain; their leading
coefficient is zero and the same remainder estimate applies.

Define the COMPLETE off-diagonal remainder

    O_epsilon=integral integral_(dist_Gamma(x,z)>=epsilon) H Bcal dS_z dS_x.

Then the exact unweighted scalar relevant to (3.1) obeys

    Re mathcal C=O_epsilon+(k epsilon^3/6)J_0+O(epsilon^4),
    J_0=integral_Gamma+ d_T.j_a.                            (5.5)

The error constant depends on the unchanged smooth geometry and source.
Neither O_epsilon nor J_0 has been controlled by a sign. In particular
the later delta-WEIGHTED disk identity computes a different moment;
it cannot be substituted for J_0 in (5.5). One must not divide by delta:
it vanishes on genuine wall loci and changes sign on a bounded obstacle.

There is a quantitatively different diagonal term in the beta realization.
Define its local contribution, including the factor four in (4.3), by

    D_epsilon^beta(x)=4 integral_(dist_Gamma(x,z)<epsilon)
           H(x,z)cos(k d.(z-x))beta(x)beta(z)dS_z.

Since beta(z)=beta(x)+O(|xi|), cos(kt)=1+O(|xi|^2), and
H=1/(4pi|xi|)+O(1), direct radial integration gives uniformly

    D_epsilon^beta(x)=2epsilon beta(x)^2+O(epsilon^2),
    integral D_epsilon^beta=2epsilon||beta||^2+O(epsilon^2).
                                                                  (5.6)

For the leading constant, 4/(4pi) times integral_disk |xi|^{-1}d xi
=2epsilon. The first-order beta error and bounded Green remainder each
integrate to O(epsilon^2); no stronger cancellation is needed. The mean
identity (4.4) gives ||beta||^2 >= gamma^2||F||^4/|Gamma+|>0.

Let O_epsilon^beta be the complementary off-diagonal beta integral.
The EXACT equality of the two full-wall representations forces

    O_epsilon-O_epsilon^beta
       =integral(D_epsilon^beta-D_epsilon)
       =2epsilon||beta||^2+O(epsilon^2).                  (5.7)

Thus the positive order-epsilon beta diagonal is paid by a change of
off-diagonal response. It is not the order-epsilon^3 phase-current
diagonal in (5.4), and no contradiction between the two expansions exists.
This comparison is derived from the full kernel equations and the actual
smooth source; it uses no free-density or physical counterpair example.

## 6. Derivative radiation and the retained cubic pressure tensor

For the ACTUAL complete outer exterior take v=T U_+=T s_+. At Gamma+,

    v=delta r,
    partial_nu+ v=d_T.grad_Gamma+ r-H_mean delta r-ik r,
    H_mean=div_Gamma+ nu_+.                                (6.1)

To derive this, grad U=nu r on the zero wall, the mixed normal-tangent
Hessian is the tangent derivative of r, and the Helmholtz equation on
the zero wall gives partial_nu^2 U=-H_mean r. A constant vector d has
no derivative-of-vector contribution. Its outgoing far field is
A_d=ik(d.omega-1)F. Green with the negative inner fluid normal gives

    E_D=gamma||A_d||^2
       =Im integral_Gamma+ conjugate(v)partial_nu+ v
       =integral delta d_T.j_r-k integral delta|r|^2.      (6.2)

The curvature term is real. The full original-source Green pairing
with v, whose forward far-field value is zero, gives

    integral delta|r|^2=-Fwd,
    Fwd=2gamma k integral_(S^2)(1-d.omega)|F|^2.            (6.3)

Both quantities are strictly positive where named: Fwd>0 and
Fgap=Fwd-E_D/k=gamma k integral[1-(d.omega)^2]|F|^2>0,
because the original F is smooth and nonzero. Combining (6.2)--(6.3),

    integral delta d_T.j_r=E_D-k Fwd=-k Fgap<0.             (6.4)

This is the current BEFORE demodulation. After (5.1), one instead has

    integral delta d_T.j_a
       =E_D-k Fwd-k integral delta(1-delta^2)|r|^2
       =E_D+k M_3,
    M_3=integral_Gamma+ delta^3 |r|^2.                      (6.5)

The two linear force contributions cancel; the cubic one remains.
Thus the weighted version of (5.4) is exactly

    integral_Gamma+ delta(x)D_epsilon(x)dS_x
       =(k epsilon^3/6)(E_D+k M_3)+O(epsilon^4).            (6.6)

This checks A2.29--A2.31 including the signs, but supplies neither the
sign of (6.5) nor the missing unweighted/global estimate in (5.5).

The comparison with D2 can be made fully tensorial. For real constant
vectors b,c, put v_b=(b.grad-ik b.d)U_+, alpha_b=b.nu_+,
b_T=b-alpha_b nu_+. Its whole-wall Cauchy data are (6.1) with d replaced
by b in the differential terms and ik by ik(b.d). The outgoing mixed
Green form equals 2i gamma integral F_c conjugate(F_b), where
F_b=ik[b.(omega-d)]F. The real derivative term integrates to zero:

    div_Gamma(alpha_b c_T-alpha_c b_T)=0.                   (6.7)

For (6.7), grad_Gamma alpha_b is the shape operator applied to b_T;
symmetry of the shape operator cancels the crossed products, and
div_Gamma b_T=-H_mean alpha_b cancels the remaining curvature terms.
The imaginary part then gives the exact phase tensor identity

    integral sym(nu_+ tensor j_r)
       =gamma k^2 integral_(S^2)(omega tensor omega-d tensor d)|F|^2.
                                                                  (6.8)

The vector force used in the reduction is
Q=integral nu_+|r|^2=2gamma k integral(omega-d)|F|^2, derived from
the same original-source pairing with v_b for every b.
Subtracting k sym(nu_+ tensor d_T)|r|^2 from (6.8) gives

    integral sym(nu_+ tensor j_a)=R_F+k P_3,
    R_F=gamma k^2 integral_(S^2)(omega-d) tensor (omega-d)|F|^2,
    P_3=integral_Gamma+ delta nu_+ tensor nu_+ |r|^2.        (6.9)

This is a useful full-source synthesis of A2 and D2, derived here from
their carrying Green identities. Its d,d contraction is precisely (6.5).
Its trace provides a stringent sign check:

    trace(left)=0,
    trace R_F=k Fwd,
    trace(k P_3)=k integral delta|r|^2=-k Fwd.              (6.10)

The pressure tensor is indispensable even at trace level. Deleting it
would give 0=k Fwd>0 spuriously. R_F is positive definite for every
nonzero actual F: for a nonzero b, b.(omega-d) cannot vanish on an open
spherical patch. P_3 is signed and has negative trace; no semidefinite
bound on it follows from its trace or CB connectedness. Equal data give
the same R_F on both walls, so subtracting (6.9) retains the DIFFERENCE
of their complete pressure tensors and phase tensors. It does not make
either one vanish.

## 7. Exact alignment with the A1 complement test

A2's f is in the full E-perp, since f=L_D e. Because E is invariant
under conjugation, this is also the BILINEAR compatibility
integral_Omega e_E f=0 for EVERY e_E in E. It lies in the complete
compatible-volume-test class of A1.22. Put h=R_Omega f, b_h=partial_nu+ h.
The full shell split e=c+h and (3.3) give the potential identities

    W=1_Omega c+Pcal b_h,
    V=Pcal b_h-1_Omega h,
    w=S b_h,
    mathcal C=(S b_h,b_h).                                (7.1)

The last identity uses the orthogonality of the range of S to all
outer shell conormals, together with (c,f)=0. This is not deletion of c:
its compact layer is the first term of W and its complete conormal is
part of kappa. It drops out of THIS tested work by an exact identity.
The entire complementary b_h still remains. Its zero-extension formula
follows here directly from h in H_0^1 with Lh=f, exactly as in (2.3).
This is the same conormal accounting audited against cebb proof Section 8;
the special crossing-collar hypotheses of cebb are not imported into N.

For any such f, form the free-space test eta=Phi_k*(1_Omega f), the
homogeneous outgoing inner-wall correction H_-(eta|Gamma-), and their
difference V. Transposing the full original source U=p-S_-q gives

    F_eta(-d)=integral_Omega p f,
    F_(H_-(eta|Gamma-))(-d)
       =integral_Gamma- eta q
       =integral_Omega(p-u)f=integral_Omega p f,
    F_V(-d)=integral_Omega u f=0.                          (7.2)

The material identity S_+r=p on all D_+ gives the same individual outer
wall pairing integral_Gamma+ eta r=integral p f. Both original source
rows are retained. No physical field U_+ is extended into its material.

In A1's special choice T_0=Qp, f=conjugate(T_0), the common value in
(7.2) is C_p=||Qp||^2>0. Nonzero follows because p cannot have zero
Dirichlet trace. The complete conormal of z=R_Omega T_0 gives exactly

    integral_Gamma+ conjugate(p)partial_nu+ z
       -integral_Gamma- conjugate(p)partial_nu- z=C_p.      (7.3)

For A2's different forcing f, the zero moment (4.5) concerns the
FORWARD free-space coefficient. Its backward coefficient is instead

    F_eta(d)=integral conjugate(p)f=0,
    F_eta(-d)=integral p f=8k^2 integral_Omega p^3 conjugate(u).
                                                                  (7.4)

To obtain the second equality, integrate p^3 partial_d conjugate(u)
by parts using zero trace: it is -3ik integral p^3 conjugate(u).
The additional +ik term in conjugate(Tu) leaves -2ik, and multiplication
by 4ik gives +8k^2. The expression need not be a positive scalar or
zero. The inner-wall correction consumes it exactly as in (7.2).
Thus A2's forward zero and A1's corrected backward zero are distinct
statements, with different source bookkeeping.

Even V's forward far field need not vanish. Complete original-source
Green, with W having zero inner trace and source on U=0 at Gamma+,
gives the two conditions

    mathfrak F(-d)=0,
    mathfrak F(d)=2i gamma integral_(S^2)mathfrak F conjugate(F).
                                                                  (7.5)

The first is (7.2), and the second is the sesquilinear outer flux of
U against W. Neither implies zero auxiliary radiation or controls
Re mathcal C. Imposing the original inner wall can alter the forward
zero in (7.4), even while it forces the backward zero in (7.2).

## 8. Exact alignment with D1 and D2 retained response

For a GENERAL original equal-data pair define the zero-material extensions
U_tilde_j, H_0=U_tilde_1-U_tilde_2, and
mu=q_1 delta_Gamma1-q_2 delta_Gamma2=L H_0. Then H_0 is compact H^1.
For any compact L^2 g, let psi_g=Phi_k*g. Distributional Green gives

    mu(psi_g)=-integral H_0 g,
    mu(psi_conjugate(H_0))=-||H_0||^2.                     (8.1)

The two separate original-source equations provide more information
than just the difference:

    integral_Gamma_j q_j psi_g
       =integral p g-integral U_tilde_j g.                 (8.2)

The identical plane term cancels in (8.1); it has not been separated.
For g=conjugate(H_0), let h_j=H_j(psi_g|Gamma_j) be the two complete
homogeneous outgoing wall corrections. Their backward coefficients are
the individual left sides of (8.2), so

    F_(h_2-h_1)(-d)=||H_0||^2.                            (8.3)

The left side is a response to NEW MATHEMATICAL test traces, not the
measured response to -p. Equal original far fields do not make it zero.
All hidden common fluid contributes |U_1-U_2|^2 to the mass; it is not
set to zero. In the nested case H_0=1_Omega u, so (8.3) is ||u||^2.
If g is made compatible with every shell resonance, integral u g=0
and D1's plane-separating mass disappears, exactly as in A1's class.

D1's final explicit kernel version checks the same sign. At the fixed
k, with the actual densities held fixed, set

    Xi_k(x-y)=partial_(k^2) Phi_k(x-y)=i exp(ik|x-y|)/(8pi k).

This is a mathematical derivative of the kernel, not a frequency
derivative of measured data. L Xi_k=-Phi_k. Since H_0 is compact,

    Xi_k*conjugate(mu)=-Phi_k*conjugate(H_0),
    mu(Xi_k*conjugate(mu))=||H_0||^2.                     (8.4)

The kernel is bounded, so for smooth actual wall densities the signed
double integral is absolutely defined, including overlapping wall pieces.
Writing sigma_1=1, sigma_2=-1 and exchanging both point/label pairs
shows that each real symmetric cosine/sine quadratic is real. Therefore

    sum_(i,j) sigma_i sigma_j integral integral
        q_i(x)conjugate(q_j(y)) cos(k|x-y|)=0,
    sum_(i,j) sigma_i sigma_j integral integral
        q_i(x)conjugate(q_j(y)) sin(k|x-y|)
            =-8pi k ||H_0||^2.                            (8.5)

This explicitly evaluates D1's retained response; it is not a second
sign capable of overturning (3.1). Its proof used only compact
nonradiation and the full source, not a new CB-specific inequality.

For D2, return to N and let Lambda_R be the full outgoing sphere DtN.
Use the form linear in its FIRST slot

    a_R(z,y)=integral_X_R(grad z.grad conjugate(y)-k^2z conjugate(y))
                 -integral_S_R Lambda_R z conjugate(y).

The sphere integral is the H^{-1/2},H^{1/2} dual pairing on the whole
space X; for the actual fields, smooth near S_R, it is an ordinary integral.

The same W,V from Sections 2--3 then have the EXACT response matrix

    [a_R(Z_i,Z_j)]_(Z_1=W,Z_2=V)
       = [[mathcal C,mathcal C],[mathcal C,mathcal C+E_0]]. (8.6)

Indeed the two W source rows both see the common trace w. The V,W
row is (W,f)=mathcal C; the V,V increment is -(e,f)=E_0.
If Lambda_R=A_R+iB_R, every spherical channel remains and

    Herm(a_R)=Re mathcal C [[1,1],[1,1]]+E_0 [[0,0],[0,1]],
    Skew(a_R)=-gamma||mathfrak F||^2 [[1,1],[1,1]].        (8.7)

The compact direction V-W has no radiation and real energy E_0. Hence
radiation positivity cannot compare the two diagonal real works. This
is the exact same residual as A2, with no additional inequality.

The original coefficient-one sphere source has also been kept. With
Y_lm orthonormal on the unit sphere and h_l the outgoing spherical
Hankel function, its complete coefficients are

    lambda_l=k h_l'(kR)/h_l(kR),
    Im lambda_l=1/(kR^2|h_l(kR)|^2)>0,
    b_R=(partial_r-Lambda_R)p,
    (b_R)_lm=-4pi i^(l+1)conjugate(Y_lm(d))/(kR^2 h_l(kR)).
                                                                  (8.8)

These follow from j_l h_l'-j_l' h_l=i/(kR)^2; no j_l zero is divided
out. In the skew total-field pairing the source is instead
a_R^src=(partial_r-Lambda_R*)p, with conjugate(h_l) and the positive
sign in (8.8). If B_R=Im Lambda_R, then

    ||B_R^(-1/2)P_N b_R||^2
     =||B_R^(-1/2)P_N a_R^src||^2
     =(4pi/k)(N+1)^2.                                    (8.9)

For each coefficient, use B_R^(-1)=kR^2|h_l|^2 and sphere area R^2;
then sum |Y_lm(d)|^2=(2l+1)/(4pi). This proves (8.9) on finite sums
and its divergence, so there is no finite radiation-norm square
completion for the full plane source. Actual smooth boundary traces
remain legitimate; no unbounded point evaluation has been replaced
by an L^2-bounded functional.

D2's mixed derivative row supplies a further exact comparison, not a
real-Green bound. For b real, let v_b=(b.grad-ik b.d)U_- and
alpha_-=b.nu_-, alpha_+=b.nu_+. Direct Green gives

    K_b=integral_Gamma- alpha_- conjugate(q)partial_nu- W
              -integral_Gamma+ alpha_+ conjugate(r)kappa
        =2i gamma integral_(S^2)mathfrak F conjugate(F_b),
    |K_b|^2<=4E_b E_mathfrakF.                             (8.10)

The inner conormal is mandatory. The V version replaces the outer
surface term by integral_Omega conjugate(v_b)f; subtracting is exactly
(2.2). In direction b=d, (7.5) excludes equality in Cauchy--Schwarz
when mathfrak F is nonzero: proportionality to F_d would set its
forward value to zero but make integral F_d conjugate(F)
=-ik integral(1-d.omega)|F|^2 nonzero. This qualitative strictness
does not estimate Re mathcal C, which is the Hermitian part in (8.7).
Neither (8.9) nor these angular constraints supplies a quantitative
uniform gap on the actual source class.

## 9. A concrete remaining inequality, with no hidden response

Define two REAL functionals on the actual ORIGINAL sources only:

    A[f]=Re(Gcal f,f)_Omega,
    B[beta]=4 integral integral_Gamma+ H(x,z)
                    cos(k d.(z-x)) beta(x)beta(z) dS_z dS_x,
    f=-4ik p^2 conjugate(T S_-q),
    beta=Im(conjugate(p)[ik(d.nu_+)p-partial_nu+ S_-q]).     (9.1)

The volume functional has the weak full-kernel meaning fixed in Section 1;
the surface double integral is absolutely defined. No arbitrary densities,
missing eigenmodes, unmeasured incident derivatives or extra physical
Green data occur. All fields are uniquely determined by the original
geometry and its coefficient-one incident field.

The carrying equality is

    A[f]-B[beta]=4k^2 integral_Omega |p-S_-q|^2>0.          (9.2)

The specific source inequality whose independent proof would exclude
this original nested pair is

    A[f] <= B[beta].                                      (OPEN-N)

This is not claimed, and is not an estimate for arbitrary sources.
It must come from a genuinely additional consequence of the TWO original
walls. The actual integral kernel, source, domains and all normal terms
are given in (9.1), so this is a checkable mathematical target rather
than an unspecified separator. A proof of Re mathcal C alone having
either sign would still not pay (OPEN-N): its FULL volume comparator is
Re mathcal C+E_0 by (3.1)/(8.6).

In the complete spectral variables the same missing assertion is
(R_Omega f,f)>=0 for this actual source, while its independently
calculated value is -E_0. Thus any attempt to obtain it just by assigning
positivity to the complementary inverse is already ruled out by (2.8).
It could only be a contradiction derived from further original-pair
information, not a new universal property of R_Omega.

For a proposed local sign implementation, the explicitly retained debt is

    A[f] <= O_epsilon+(k epsilon^3/6)J_0+R_epsilon,
    |R_epsilon|<=C epsilon^4,                             (9.3)

where O_epsilon,J_0 are defined in (5.5) and R_epsilon is its ACTUAL
remainder, not a freely chosen error. Replacing J_0 by E_D+kM_3 changes
the integral: that flux controls only the delta-weighted local term
(6.6). Replacing either by the beta-kernel local disk also changes the
integral: the nullspace subtraction in (4.1) was global. These are two
distinct unpaid steps in using a diagonal sign to reach (OPEN-N).

The reconstruction finds no sign error in A2.1--A2.31 at their stated
actual smooth nested scope. It confirms the retained A1 and D1/D2
responses and adds the explicit forward/backward distinction (7.4),
the coupled real-operator equations (4.6)--(4.7), and the pressure-tensor
check (6.9)--(6.10), together with the quantitative localization difference
(5.6)--(5.7). These are candidate derivations in this helper body,
not newly accepted facts. N remains open; the strictly nested part
does not cover general X, CB or SC. No C1 review or native submission
has been undertaken.
