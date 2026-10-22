started_at_utc: 2026-10-21T22:58:27.467932+00:00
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
session id: 01a160af-feba-7c71-ab1f-76201ca8be9e
--------
user
Run_id: 20261021T225827Z_59e079eb23ae. Statement: Fix a frequency k>0, an angle alpha in R, and d=(cos alpha,sin alpha).
They are fixed before any geometry is selected. Write x=x1+i x2 for
physical points, and p(x)=exp(ik d.x). In independent complex coordinates
put p(z,w)=exp((ik/2)(exp(-i alpha)z+exp(i alpha)w)).

Take the fixed normalized section of fact_id 1a8e9272aeee0a0b. In its
notation, a is the least positive crossing b_(0,2)(a)=b_(3,1)(a),
b=b_(0,2)(a), q=a/b, ell=log(b/a), zeta=(1+i)/10, and chi is its fixed
real phase. Its seed incident field is

 q0(y)=-i exp(i chi)[H_0^(1)(a)J_0(|y|)
              +zeta H_3^(1)(a)J_3(|y|)cos(3 arg y)].

J_n and H_n^(1)=J_n+iY_n are the Bessel and outgoing Hankel functions
with the normalizations in that fact. Let {Q_psi:psi in Psi} be exactly
its fixed finite control list, X_L its local-input Banach space, and
g -> (phi(g),Q(g),c(g),s(g)) its accepted continuous section. Here phi
is a Laurent map and Q is a real annulus radius; the control fields
Q_psi have no angular mode of order zero. Set p1(y)=exp(i y1), and, for
real epsilon>0 sufficiently small, define

 g_epsilon=q0+epsilon p1,
 phi_epsilon=phi(g_epsilon), Q_epsilon=Q(g_epsilon),
 c_epsilon=c(g_epsilon), s_tilde_epsilon=s(g_epsilon).

Let O be the rotation through alpha, y=k O^T x, and put

 Phi(t)=k^(-1)exp(i alpha)phi_epsilon(t), Q=Q_epsilon,
 h(x)=epsilon^(-1)[q0(y)+sum_psi c_epsilon,psi Q_psi(y)],
 f=p+h, s(x)=epsilon^(-1)s_tilde_epsilon(y), U=f+s.

The regular Fourier--Bessel fields f,h have their entire extensions in
(z,w); explicitly J_n(kr)exp(in theta) for n>=0 extends as
sum_(j>=0)(-1)^j(k/2)^(n+2j)z^(n+j)w^j/[j!(n+j)!], and negative
angular modes use w^(n+j)z^j. Define f#(z,w)=conjugate(f(conjugate(w),
conjugate(z))), and define h# in the same way. In particular f#=p^(-1)+h#.

Let Gamma=Phi(Q T), Sigma=Phi(T), where T={|t|=1}; let D and Omega
be their bounded interiors. Put G=C\closure(D), G*={conjugate(z):z in G},
P=G x G*, and j=partial_nu_D U on Gamma, with nu_D pointing from D
into G. All source integrals below use the whole Gamma and positive
arclength ds. Choose rho=a/(4k); shrinking the epsilon range will ensure
closure B(0,rho) subset D. For xi in Gamma, l_xi(z) is the holomorphic
logarithm of (z-xi)/z on G normalized to zero at infinity, and
l_xi*(w)=conjugate(l_xi(conjugate(w))). Write h_n=sum_(r=1)^n 1/r,
gamma_E for Euler's constant, and define entire kernels

 J(v)=sum_(n>=0)(-k^2 v/4)^n/(n!)^2,
 E_k(v)=[i/4-(log(k/2)+gamma_E)/(2pi)]J(v)
       -(1/(2pi))sum_(n>=1)(-1)^(n+1)h_n(k^2 v/4)^n/(n!)^2,
 E_k^c(v)=E_k(v)-(i/2)J(v), v_xi=(z-xi)(w-conjugate(xi)),
 H=-integral_Gamma J(v_xi)j ds,
 H#=-integral_Gamma J(v_xi)conjugate(j) ds,
 V=f-integral_Gamma E_k(v_xi)j ds
       +(1/(4pi))integral_Gamma J(v_xi)(l_xi+l_xi*)j ds,
 V#=f#-integral_Gamma E_k^c(v_xi)conjugate(j) ds
       +(1/(4pi))integral_Gamma J(v_xi)(l_xi+l_xi*)conjugate(j) ds,
 D_f=VH#-V#H.

For a holomorphic Laurent map define Phi*(t)=conjugate(Phi(conjugate(t))).
Set A_Q={Q<|t|<Q^(-1)}, n(t)=(Phi(t),Phi*(1/t)), and B=Phi(A_Q).
The logarithm Log below is the branch on {|u-1|<1/2} with Log(1)=0.

The following conclusions hold for every sufficiently small real
epsilon>0.

1. Gamma and Sigma are complete real-analytic embedded Jordan curves,
closure(D) subset Omega, and the two bounded obstacles and their complete
exteriors are connected. U vanishes on both entire walls. The field s is
the actual outgoing response to f for D; its restriction is the actual
outgoing response to the SAME f for Omega. Thus the full complex far
fields agree, with convention F(theta)=lim_(r->infinity)
sqrt(r)exp(-ikr)s(r theta).

2. D_f is not identically zero on P. There is t0 in T with
x0=Phi(t0), H(x0,conjugate(x0)) partial_nu_Omega U(x0) !=0,
such that the complexified physical zero-wall germ at x0 selects a
whole reduced irreducible component C of {D_f=0} in this SAME P, and

             C=n(A_Q).

n is a proper holomorphic embedding into P, and is the normalization
of C. Thus its normalization S is exactly A_Q, not an open subannulus
or a larger continuation across a source wall. Both coordinate maps
z(t)=Phi(t), w(t)=Phi*(1/t) are univalent, but neither projection
S->G or S->G* is proper. H composed with n is not identically zero.
The quotient R=4pi(V composed with n)/(H composed with n) is removable
at EVERY zero of its denominator, and on the whole S equals

 R(t)=2log(b/k)+Log(k^2 z(t)w(t)/b^2),
 |k^2zw/b^2-1|<1/2, |R-2log(b/k)|<=log 2.

On |t|=1 it equals log|Phi(t)|^2. With
T_xi=R+l_xi(z)+l_xi*(w), the two full source equations on S are

 f(z,w)=integral_Gamma [E_k(v_xi)-J(v_xi)T_xi/(4pi)]j ds,
 f#(z,w)=integral_Gamma [E_k^c(v_xi)-J(v_xi)T_xi/(4pi)]conjugate(j) ds.

Equivalently 4pi V=HR and 4pi V#=H#R. They have the actual one-sided
source traces on the whole two boundary circles. Every local reference
logarithm L0 of zw gives an integer (R-L0)/(2pi i) fixed on each
connected arriving tail; the integer is not reselected at its endpoint.
On a positive generator of A_Q the coordinate winding numbers are (1,-1)
and the period of R is zero. This does not delete the source arc jumps.

3. Write t0=exp(i theta0), ell_Q=log(1/Q), and Delta={|eta|<1}. The
following is the actual based universal cover of S, followed by n:

 tau(eta)=i theta0+(2ell_Q i/pi)Log((1+eta)/(1-eta)),
 t(eta)=exp(tau(eta)), pi(eta)=n(t(eta)).

Here Log is the right-half-plane logarithm. Put Z=z(t(eta)),
W=w(t(eta)), Rcal=R(t(eta)), and m=dvarphi/(2pi) on boundary Delta.
Their nontangential limits define beta=(Z_b,W_b,Rcal_b) outside a null
set and mu=beta_*m. With Lambda=Phi(Q^(-1)T) compactly contained in G,
the two faces are exactly parametrized by

 (Phi(Q exp(i theta)),conjugate(Phi(Q^(-1)exp(i theta))))
                       in Gamma x Lambda*,
 (Phi(Q^(-1)exp(i theta)),conjugate(Phi(Q exp(i theta))))
                       in Lambda x Gamma*.

Define Mixed_z={z_b in Gamma,w_b in G*},
Mixed_w={z_b in G,w_b in Gamma*}, and Corner={z_b in Gamma,w_b in Gamma*}.
Then mu(Mixed_z)=mu(Mixed_w)=1/2 and mu(Corner)=0. The same mu is the
pushforward of harmonic measure of A_Q based at t0; it is invariant
under (z_b,w_b,R_b)->(conjugate(w_b),conjugate(z_b),conjugate(R_b)).
Its source-face marginals are dominated by the exterior harmonic
measures of G at x0 and G* at conjugate(x0).

Choose beta0 with exp(i beta0)=x0/|x0|. On the original disk define
exp L_z=Z/rho, exp L_w=W/rho with
L_z(0)=log(|x0|/rho)+i beta0 and L_w(0)=log(|x0|/rho)-i beta0.
They have positive real parts and L_z+L_w=Rcal-2log rho. Their positive
Herglotz measures, defined by L(eta)=i Im L(0)+integral
(xi+eta)/(xi-eta) d sigma(xi), have NO singular part relative to m.
For all finite r,s>=0 and u>=0,
integral |z_b|^r |w_b|^s |R_b|^u dmu<infinity; arbitrary real powers
of |z_b| and |w_b| also have finite moments. Each L_z,L_w belongs to
H^p(Delta) for every finite p>0, meaning sup_(0<r<1)integral
|L_j(r xi)|^p dm(xi)<infinity.

4. Normalize the minimal positive Green function G_A(t0,t) by
-Delta_t G_A=2pi delta_t0 and zero boundary values. For every
u in {z,w,R,exp(R/4)} and every bounded nonnegative measurable weight
a_u on the compact closure of u(A_Q), both

 integral_A_Q a_u(u)|u'|^2 dA <infinity,
 integral_A_Q G_A(t0,t)a_u(u)|u'|^2 dA <infinity.

These are respectively the full multiplicity area and the full Green
weighted area, with dA=(i/2)dt wedge dconjugate(t). The latter also
equals the original disk integral with weight log(1/|eta|) and the
derivative of u composed with t. In particular all coordinate
polynomial weights and all powers of the coordinate anchor distances
are allowed. The complete unweighted IMAGE area satisfies

 area{exp(R(t)/4):t in A_Q} <= pi sqrt(3/2) b/k <infinity.

Define, away from the pole value, N_w(xi)=G_A(t0,w^(-1)(xi)) for
xi in B*, and N_w=0 on G*\B*, with zero values on Lambda*. Then

 N_w(xi)=sum_(eta:W(eta)=xi) log(1/|eta|)=:N_W(xi),
 (1/(2pi))Delta_xi N_w=(w_b)_*(mu restricted to Mixed_z)
                                      -delta_(w(t0)) in G*.

Multiplicities in the sum are the holomorphic multiplicities. The
positive measure has mass 1/2 and is supported on Lambda* inside G*.
The counting function is supported in a bounded set, so all its
sufficiently distant tail-shell integrals are zero. The z statements
hold with the two mixed faces interchanged.

5. The retained input is genuinely different from the original plane.
h is a NONZERO finite regular Fourier--Bessel field, and

             h(0)=-i exp(i chi)H_0^(1)(a)/epsilon !=0.

It has a nonzero incoming Hankel coefficient, so U-p=h+s is not
outgoing. On C the two incident rows have product
ff#=1+p h#+p^(-1)h+hh#, which is not identically 1. For any finite
point-pole test v(x)=sum_l a_l (i/4)H_0^(1)(k|x-y_l|), with y_l in D,
the exact full-wall source pairing is

 integral_Gamma vj ds=sum_l a_l[p(y_l)+h(y_l)]
                      =integral_Sigma v partial_nu_Omega U ds.

In particular the pole y=0 with coefficient one has plane pairing 1
but actual source pairing 1-i exp(i chi)H_0^(1)(a)/epsilon. This exact
nonzero compensation is retained. The example therefore does not
give a counterexample to the original coefficient-one single-plane
outgoing problem, and uses neither original-plane fact
62d3bf00a06845a8 nor 45afb76ace565c1e as a premise.
. Proof:
The sole native predecessor is fact_id **1a8e9272aeee0a0b**, used for
its complete local-input section, including its fixed seed and control
list, wide Laurent norm, actual outgoing solution, and continuity of
outgoing Cauchy data on a fixed surrounding circle. We do not assume
continuity of the moving inner-wall normal density. All conclusions
about the modified source component and its boundary law are proved here.
In particular, the original-plane hypotheses of facts 62d3bf00a06845a8
and 45afb76ace565c1e are not invoked.

## 1. Analytic conventions and the incident perturbation

We first work in normalized coordinates k=1, alpha=0. We restore all
physical units in section 10. We write phi for phi_epsilon and use
Gamma,Sigma,D,Omega,f,h,s,U for the normalized objects during this proof.

The special-function identities used below have the following precise
normalizations. J_n is the power-series solution in the predecessor;
J_n Y_n'-J_n'Y_n=2/(pi r). The order-zero outgoing fundamental solution
is (i/4)H_0^(1)(k r), with (Delta+k^2)Phi_k=-delta. For positive real
r tending to infinity and each fixed nonnegative integer n,

 J_n(r)=sqrt(2/(pi r))cos(r-n pi/2-pi/4)+O(r^(-3/2)),
 H_n^(1)(r)=sqrt(2/(pi r))exp(i(r-n pi/2-pi/4))(1+O(1/r)).       (1.1)

The corresponding differentiated expansions have the differentiated
leading terms and an O(r^(-3/2)) error. These are the positive-real
fixed-order cases of NIST DLMF 10.17.3, 10.17.5 and 10.17(ii)-(iii),
version 1.2.8; no large-order or complex-sector assertion is used.
The order-zero series DLMF 10.8.2 gives exactly

 (i/4)H_0^(1)(k sqrt(v))=E_k(v)-J(v)log(v)/(4pi).              (1.2)

The left side initially uses positive v and its positive square root;
the right side then specifies its analytic continuation on any
logarithm sheet. In particular its physical conjugate uses E_k^c,
not E_k and not a reciprocal incident field. The generating identity
exp(r(t-t^(-1))/2)=sum_(n in Z)J_n(r)t^n (DLMF 10.12.1)
also follows by multiplying the two exponential power series and
collecting Laurent coefficients. Setting t=i exp(i theta) and using
J_-n=(-1)^n J_n gives

 p1(r,theta)=sum_(n in Z)i^|n| J_|n|(r)exp(in theta).          (1.3)

Thus its coefficients in the predecessor's factorial-normalized basis
have absolute values 1/(2^|n| |n|!), and p1 belongs to its fixed X_L.
For epsilon sufficiently small the predecessor applies to q0+epsilon p1.
Its output satisfies

 ||phi-bt||_(16,ell+7/2)+|Q-q|+|c_epsilon|=O(epsilon).         (1.4)

The constants here and all subsequent smallness choices can depend on
the fixed section and chi. The complete outgoing response is
s_tilde_epsilon and the complete total field before division is
q0+epsilon p1+sum c_epsilon,psi Q_psi+s_tilde_epsilon. Division by the
positive real epsilon gives exactly f=p1+h and s as in the statement.
Linearity preserves the radiation condition and both entire zero walls.
For the outer obstacle, s restricted to its exterior has data -f on
Sigma. Uniqueness of the outgoing Dirichlet problem identifies it as
the actual response there. Consequently its far field is the same
function in every observation direction.

Every control in the fixed list is a finite combination of strictly
positive angular orders. This includes its special order-three controls,
which are built from orders six and nine. The zero angular coefficient
of h is therefore exactly -i exp(i chi)H_0^(1)(a)/epsilon. The Wronskian
prevents J_0(a) and Y_0(a) from vanishing together, so this coefficient
is nonzero. All nonzero angular orders vanish at the origin, proving
the stated h(0). All these fields have the entire characteristic-variable
extensions displayed in the statement.

This also proves that h is not outgoing. Its zero angular component is
a nonzero multiple of J_0=(H_0^(1)+H_0^(2))/2; (1.1), or the
Wronskian, shows its H_0^(2) coefficient violates the Sommerfeld
condition. Angular projection preserves that condition. Thus h+s
cannot be outgoing. For fixed epsilon, (1.1) applied to the finitely
many modes gives h(r theta)=O_epsilon(r^(-1/2)), uniformly in theta.
The same decay holds for the actual scattered field s.

## 2. The closed enlarged annulus and the two exact exit faces

Put K={exp(-(ell+1))<=|t|<=exp(ell+1)}. The accepted bound
|log(Q/q)|<=1/4 puts closure(A_Q), with a positive collar, inside K,
and K has a positive collar inside the accepted Laurent domain. Write
e(t)=phi(t)-bt. From its norm,

              sup_K |e'| <= exp(ell+1) ||e||_(1,ell+7/2).

For t1,t2 in K join them by the shorter angular arc on the smaller
radius and then by a radial segment. This stays in K. If the smaller
radius is r and their angular separation is theta in [0,pi], then
2r sin(theta/2)<=|t1-t2| and the radial length is <=|t1-t2|.
Since theta/(2sin(theta/2))<=pi/2, the whole length is at most
(1+pi/2)|t1-t2|. Integration of e' along this path and (1.4) give,
after choosing epsilon smaller,

 |phi(t1)-phi(t2)| >= (b/2)|t1-t2|,
                         |phi'(t)|>=b/2 on K.                  (2.1)

This proves global univalence on the enlarged CLOSED annulus. It
does not infer complex univalence from two embedded physical circles.
The reflected map phi*(t)=conjugate(phi(conjugate(t))) has the same
property. Both coordinates z=phi(t), w=phi*(1/t) are therefore
univalent with nonzero derivatives on A_Q and holomorphic past its
closure.

Choose epsilon so small that |phi(t)-bt|<b|t|/4 on K. This implies
uniform positive lower and upper bounds m<=|z|,|w|<=M on closure(A_Q).
The loop phi(Q T) is homotopic to bQ T through loops avoiding the
closed disk of radius a/4. Since Q->q and phi->bt, that disk is in
its bounded interior. This justifies the fixed anchor rho=a/4.

The set phi({Q<|t|<=Q^(-1)}) avoids Gamma by injectivity. It is
connected, contains Sigma, and Sigma lies in the exterior of D by
the predecessor. Jordan separation therefore puts the entire set in
G. Applying the same reasoning to 1/conjugate(t) gives w in G* on
A_Q. Its exact two boundary limits are

 |t|=Q:       (z,w) in Gamma x Lambda*,
 |t|=Q^(-1):  (z,w) in Lambda x Gamma*,
                   Lambda=phi(Q^(-1)T) compactly contained in G. (2.2)

The compact containment follows because the last circle is compact,
disjoint from Gamma, and in G. In particular neither endpoint is a
corner and Lambda is not the physical second wall Sigma.

n is an immersion and an injection. Suppose a sequence of its
parameters escapes every compact subset of A_Q. A subsequence tends
to one of the two parameter boundary circles. Formula (2.2) forces
one coordinate to tend to a point outside P=G x G*. Thus its images
cannot remain in a compact subset of P. This proves properness into
P. It also proves that the image is closed there. Near every image
point z is a coordinate, so the image is locally the graph of the
holomorphic function w composed with z^(-1). At a point outside the
image, closedness gives a neighborhood where it is empty. Hence it is
a closed smooth analytic curve in P. It is connected and irreducible:
in a connected complex one-manifold every proper analytic subset is
discrete, and a locally finite union of such proper subsets cannot
contain an open coordinate disk.

On the other hand, a sequence tending to |t|=Q^(-1) has z tending
to Lambda inside G, while |t|=Q has w tending to Lambda* inside G*.
These sequences prove nonproperness of the respective coordinate
projections. Product properness has not been substituted for either
one-coordinate assertion.

Uniformly on K, P_A(t)=phi(t)phi*(1/t) tends to b^2. Make epsilon
smaller so that |P_A/b^2-1|<1/2 on K and set

              R_A=2log b+Log(P_A/b^2).                         (2.3)

The power series for Log(1+u) bounds its absolute value by
-log(1-|u|)<=log 2. On T, P_A=|phi(t)|^2, so (2.3) has the physical
real logarithm there. It extends holomorphically across both parameter
boundary circles. The winding numbers of phi(t) and phi*(1/t) on
a positive parameter generator are 1 and -1, by their nonvanishing
homotopies to bt and b/t. Their product and R_A have zero period.

## 3. Complete actual sources and the two rows

The actual density j is smooth on Gamma. This is the local boundary
regularity of the constant-coefficient Dirichlet equation on its
analytic embedded wall with analytic incident data. Only smoothness
for each fixed epsilon is needed, not a uniform density estimate.
For a direct source identity extend U by zero into D and call the
extension U^0. Integration by parts, with the material-to-fluid
normal and zero Dirichlet trace, gives

 (Delta+1)U^0=j delta_Gamma,
                    U^0=f-S_Gamma j.                         (3.1)

Here S uses (i/4)H_0^(1) and the whole wall. To justify the second
identity, its difference is a distributional entire homogeneous
solution and is outgoing outside a circle. Elliptic regularity makes
it a smooth entire solution. Its angular mode of order n is a multiple
of J_|n| inside that circle and of H_|n|^(1) outside it. Matching
the value and radial derivative and using their nonzero Wronskian
forces both coefficients to vanish for every n. Thus the difference
is zero. The same proof gives (3.1) with Sigma and its actual normal
derivative. In particular f=S_Gamma j inside D.

An exterior loop has equal winding about xi in Gamma and 0 in D:
the winding number is constant on the connected closed Jordan
interior, which is disjoint from the loop. Thus (z-xi)/z has zero
logarithmic period on every exterior loop. Its logarithm tending to
zero at infinity exists and is unique. The same reasoning gives the
reflected logarithm on G*. Uniformity on compact subsets, including
in the source variable, permits differentiation under all source
integrals in the statement. Thus H,H# are entire and V,V# are
holomorphic on P.

On the physical slice w=conjugate(z), a product logarithm L with
L=log|z|^2 gives

 L+l_xi(z)+l_xi*(w)=log|z-xi|^2.

Equation (1.2) and (3.1) identify the two physical fields as

             U=V-HL/(4pi),  conjugate(U)=V#-H#L/(4pi).        (3.2)

For the second identity, conjugation changes i/4 in the entire
kernel to -i/4; it therefore produces E_k^c=E_k-iJ/2. It also
changes the incident field to f#, not to 1/f.

Compose (3.2) with n on the physical circle T, where U vanishes.
The two functions
4pi V composed with n-(H composed with n)R_A and its # companion
are holomorphic on the connected annulus A_Q and vanish on T.
The one-variable identity theorem makes them zero on A_Q. These
are exactly the full two source equations in the statement. This
derivation retains f, h, every control, the complete j, and the
conjugate kernel.

## 4. H is nonzero on this curve, using only accepted Cauchy continuity

Use the undivided fields in this section. At epsilon=0 the accepted
seed is U0=exp(i chi)[phi_0(r;a)+zeta phi_3(r;a)cos(3theta)].
The Wronskian gives its inner material-to-fluid normal derivative

       j0(theta)=gamma exp(i chi)(1+zeta cos(3theta)),
                         gamma=-2/(pi a).                    (4.1)

The plane-wave average, obtained by integrating its absolutely
convergent exponential series, is

 J((z-xi)(w-conjugate(xi)))
  =(1/(2pi))integral_0^(2pi)
    exp((i/2)[exp(-i beta)(z-xi)+exp(i beta)(w-conjugate(xi))])d beta.
                                                               (4.2)

For physical z=r exp(i theta), xi=a exp(i varphi), insert (1.3) in
this formula. Orthogonality of the angular exponentials shows that
the zeroth source angular coefficient is J_0(a)J_0(r), and integration
against cos(3varphi) gives J_3(a)J_3(r)cos(3theta). Substitution of
(4.1), with ds=a dvarphi, gives

 H_base(b exp(i theta),b exp(-i theta))
 =4 exp(i chi)[J_0(a)J_0(b)+zeta J_3(a)J_3(b)cos(3theta)].       (4.3)

The seed resonance and the real nonzero E_m=H_m^(1)(b)/H_m^(1)(a)
give J_m(b)=E_m J_m(a) for m=0,3, by taking real parts of this
identity. The two values J_0(a),J_3(a) cannot both vanish. Indeed
the power series give J_0'=-J_1 and the recurrence
J_(n+1)=(2n/x)J_n-J_(n-1), hence

        J_3(x)=(8/x^2-1)J_1(x)-(4/x)J_0(x).

If J_0 and J_1 vanished at the same positive point, uniqueness of
the second-order Bessel ODE with zero Cauchy data would contradict
J_0(0)=1. A common zero of J_0 and J_3 would consequently require
x^2=8. But J_0(sqrt(8))=sum_(r>=0)(-2)^r/(r!)^2: its terms
r=0,1,2 sum to zero, and each consecutive pair r=3,4;5,6;...
has strictly negative sum since the positive term has ratio
2/(r+1)^2<1 to the preceding negative magnitude. Absolute
convergence proves J_0(sqrt(8))<0. Formula (4.3) is therefore
not identically zero on T. Fix one t_star in T where it is nonzero.

We now transfer this nonvanishing to the actual perturbed source
without assuming continuity of its boundary density. Choose a fixed
circle C_R outside all the small perturbed walls, and write
J_(z,w)(y)=J((z-y)(w-conjugate(y))). It is an entire Helmholtz
solution in real y, also for complex (z,w). Green's formula in the
region between Gamma and C_R, using zero Dirichlet trace on Gamma,
gives

 H_tilde_epsilon(z,w)=-integral_C_R
 [J_(z,w) partial_nu s_tilde_epsilon
             -s_tilde_epsilon partial_nu J_(z,w)]ds.            (4.4)

The same pairing for the entire undivided incident field is zero,
which is why only scattered Cauchy data occur in (4.4). The trace
pairing is continuous (it can be read in H^(1/2),H^(-1/2) duality);
the smooth test traces depend continuously on (z,w), with bounded
seminorms on every compact complex coordinate set. The predecessor's
continuous Cauchy data on C_R therefore imply uniform convergence
H_tilde_epsilon->H_base on each such compact set. Combining this
with n_epsilon(t_star)->(bt_star,b/t_star), its value stays nonzero.
After division H=epsilon^(-1)H_tilde_epsilon, so H composed with n
is not identically zero.

## 5. The determinant and the WHOLE component

Expanding the compact source in (3.1) with (1.1) gives, in the
normalization currently k=1,

 F_old(theta)=-integral_Gamma exp(-i theta.xi)j(xi)ds,
 F_new(theta)=exp(i pi/4)F_old(theta)/sqrt(8pi).                 (5.1)

Formula (4.2) gives H(x,conjugate(x))=(1/(2pi))integral
F_old(theta)exp(i theta.x)dtheta. Thus H nonzero implies F_old
is not identically zero. This proof does not use the incorrect
altered-input assertion that f is nowhere zero.

Suppose D_f vanished identically. On the physical slice H#=conjugate(H),
V#=conjugate(V), and (3.2) would give
U conjugate(H)-conjugate(U)H=0. The J_0 expansion in (1.1), uniformly
over the compact source, yields

 H(r theta)=[A_theta exp(ir)+B_theta exp(-ir)]/sqrt(2pi r)
                         +O_epsilon(r^(-3/2)),
 A_theta=exp(-i pi/4)F_old(theta),
 B_theta=exp(i pi/4)F_old(-theta).

Because h and s decay like r^(-1/2) for this fixed epsilon,
U(r theta)=exp(irc)+O_epsilon(r^(-1/2)), c=e1.theta.
Multiplying the putative identity by sqrt(2pi r) gives

 conjugate(A_theta)exp(i(c-1)r)+conjugate(B_theta)exp(i(c+1)r)
 -A_theta exp(i(1-c)r)-B_theta exp(-i(1+c)r)
                                       =O_epsilon(r^(-1/2)).   (5.2)

For c outside {-1,0,1}, the four real frequencies are distinct.
Multiply by the negative of any one frequency and average over
[T,2T]. Its own coefficient remains; each other exponential has
average bounded by 2/(T times its nonzero frequency difference),
and the error has average O_epsilon(T^(-1/2)). Let T tend to
infinity. All four coefficients vanish. Continuity fills the
finitely many excluded directions, contradicting (5.1) and H!=0.
Hence D_f is not identically zero on P.

Section 3 puts the closed analytic curve n(A_Q) in its zero set.
We explain why this is already an entire reduced irreducible
component. Locally use coordinates (u,v) in which n(A_Q) is v=0.
A nonzero holomorphic equation vanishing there has the form
v^m a(u,v), m>=1, with a(u,0) not identically zero on that
coordinate disk. Such a factorization follows by taking the first
nonzero coefficient in its convergent Taylor series in v.
The exceptional zeros of a(u,0) are discrete. Away from them,
the reduced zero set near the curve is just v=0. Local
factorization (or Weierstrass preparation at an exceptional point)
gives finitely many local branches. A global irreducible component
containing this local open branch cannot strictly contain the
closed analytic subcurve n(A_Q): restriction of a local defining
equation of the subcurve to that component vanishes on an open
branch and continues to vanish, whereas a proper analytic subset
of an irreducible curve has dimension zero. Thus it equals n(A_Q).
Closedness in P is essential to this step. Possible other components
meet it only in a locally discrete set; repeated factors are
removed in taking the reduced component.

The physical normal derivative on Sigma is not identically zero.
Otherwise U and its normal derivative would vanish on a physical
interior curve in G. In analytic coordinates along this curve the
Helmholtz equation recursively makes every normal derivative zero
from its zero value and first normal derivative. Analyticity gives
U=0 in a neighborhood, hence throughout connected G, contradicting
U(r theta)=exp(irc)+O_epsilon(r^(-1/2)). The normal derivative on
Sigma is real analytic and its zero set is therefore discrete unless
it is identically zero. H restricted to Sigma is likewise analytic
and not identically zero by section 4. The exceptional intersections
with other determinant components are also discrete. On the compact
physical circle they are finite. Choose t0 outside their union.
Then H(x0,conjugate(x0)) partial_nu_Omega U(x0)!=0, and the selected
physical germ lies on exactly the component C=n(A_Q).

The embedding n identifies the smooth curve C with A_Q; its
normalization is the same annulus. We have not continued into a
different ambient domain across either source face. Sections 2 and
3 give 4pi V=HR_A everywhere on A_Q. Since H is not identically
zero, its zeros there are isolated. At each one the identity shows
that V vanishes to at least the same order. The quotient extends
there and equals R_A. The second row remains valid there too.
No punctures or additional sheets are introduced at those zeros.

## 6. Source traces, arc jumps, and fixed integers

The source logarithms in sections 1 and 3 are globally fixed on the
two exterior domains. At a source-face limit one coordinate reaches
a smooth point of Gamma while the other remains in the compact
curve Lambda* away from Gamma*, or conversely. The source integral
then has just one integrable logarithmic singularity. Here is a
uniform trace argument: in arclength coordinates near an arriving
point, the wall is a smooth graph with nonzero tangent, and the
integral over an interval of length delta of the absolute logarithmic
singularity is bounded by C delta(1+|log delta|), uniformly in the
one-sided approaching point. This follows by comparison with
integral_(-delta)^delta |log sqrt((s-s0)^2+t^2)| ds after shrinking
the graph chart. The smooth compact kernels and density are bounded
there. On the complementary source arc the integrands converge
uniformly. First let the arrival approach the wall, then delta tend
to zero. This proves continuity of both full source rows to every
point of each closed parameter boundary. It also applies to their
regular numerator expressions. Their other factors R,z,w already
extend across those parameter boundaries. No derivative-kernel
absolute-integrability assertion is needed.

For explicit cut bookkeeping, parametrize Gamma counterclockwise by
arclength gamma:[0,T_Gamma]->Gamma, and choose the cut gamma(0)
outside the current endpoint chart. Define the local source logarithms

 ell_z(s;z)=log(z-gamma(0))+
                  integral_0^s gamma'(v)/(gamma(v)-z)dv,
 ell_w(s;w)=log(w-conjugate(gamma(0)))+
                  integral_0^s conjugate(gamma'(v))/(conjugate(gamma(v))-w)dv.

The initial logs are fixed on this chart. Their source derivatives
are the derivatives of log(z-gamma(s)) and
log(w-conjugate(gamma(s))). Their increments as s runs from 0
to T_Gamma are 2pi i for z in D, -2pi i for w in D*, and zero
for the respective exterior coordinates. At z=gamma(sigma) the
exterior-minus-interior jump of ell_z is
-2pi i 1_(s>sigma); at w=conjugate(gamma(sigma)) that of ell_w
is +2pi i 1_(s>sigma). For example these signs follow by deforming
the positive source contour near the crossing to its oriented
tangent: the interior value of the positive Cauchy contour acquires
2pi i, and conjugation reverses its orientation. The initial arc
before sigma is unchanged; after sigma the enclosed crossing
contributes that full increment. This establishes the indicated
step functions including their signs.

For sigma,tau in {i,e}, form the FULL local reference field

 U_f^(sigma tau)=f-integral E_1(v_gamma(s))j(s)ds
       +(1/(4pi))integral J(v_gamma(s))
                   [ell_z^sigma(s;z)+ell_w^tau(s;w)]j(s)ds.

Its # companion replaces f,E_1,j by f#,E_1^c,conjugate(j) and
uses the same source logarithms. In this formula sigma,tau label
sides, not the arclength endpoint used next. Define
A_v[j]=integral_v^T_Gamma J(v_gamma(s))j(s)ds. The integrated
trace jumps are precisely

 U_f^ee=U_f^ie-(i/2)A_v[j]             on the z-source face,
 U_f^ee=U_f^ei+(i/2)A_v[j]             on the w-source face,     (6.1)

with the identical two signs and conjugated density for the # row.
Every integral is over its actual indicated source arc; no source
segment or full-wall term is omitted.

To relate the cut reference to the canonical quotient, define locally

 L_cut=log(z-gamma(0))+log(w-conjugate(gamma(0)))
                   -l_gamma(0)(z)-l_gamma(0)*(w).

Then exp L_cut=zw and
ell_z^e(s;z)+ell_w^e(s;w)=L_cut+l_gamma(s)(z)+l_gamma(s)*(w).
Consequently U_f^ee=V-H L_cut/(4pi). The actual common-zero sheet
therefore has, with the SAME integer N=(R_A-L_cut)/(2pi i),

 0=U_f^ie-(i/2)A_v[j]-(iN/2)H,
 0=U_f^(#;ie)-(i/2)A_v[conjugate(j)]-(iN/2)H#                 (6.2)

on the z-face; on the w-face replace ie by ei and both minus
arc signs by plus. The integer is locally constant on each arriving
tail because both logarithms exponentiate to zw. A change of
reference by 2pi i m changes U_f^ee by -imH/2 and changes N to
N-m, leaving the actual row unchanged. The # row has the same
transformation. Thus reference changes cannot remove compensation.

There is also a single reference near the entire compact product
image, namely 2log b+Log(zw/b^2); relative to it the integer is
zero. This concerns only the product logarithm. For the cut source
logs the nonzero increments and arc terms in (6.1)-(6.2) are still
present. The coordinate winding pair (1,-1) proved in section 2
is compatible with this zero product period. For example, moving
the z-source endpoint once positively around Gamma changes
A_(T_Gamma)[j]-A_0[j]=H at the common endpoint. The corresponding
continued ie reference changes by iH/2: its interior z-log has
zero target winding about each fixed source point, whereas its
exterior w-log has winding -1. These two changes cancel in (6.2).
The # identity replaces H by H#. This verifies the full source
period bookkeeping without declaring either term separately periodic.

## 7. The original universal cover and its exact boundary probability

Let ell_Q=log(1/Q)>0. The Mobius map eta->(1+eta)/(1-eta) maps
Delta biholomorphically onto the right half-plane. Its logarithm
has imaginary part in (-pi/2,pi/2). Multiplication by 2ell_Q i/pi
and addition of i theta0 maps it biholomorphically onto

                 T_Q={tau:-ell_Q<Re tau<ell_Q}.

Exponential is the usual covering of this simply connected strip
onto A_Q, with deck translations 2pi i m for integers m. It is
therefore the universal cover, and t(0)=t0. Composing with the
normalization n gives exactly the cover in the statement.

For eta=exp(i varphi), varphi outside {0,pi}, the Mobius boundary
value is i cot(varphi/2). On 0<varphi<pi its argument is pi/2,
so Re tau=-ell_Q and |t|=Q. On pi<varphi<2pi its argument is
-pi/2, so Re tau=ell_Q and |t|=Q^(-1). On each of these open
semicircles all formulas extend analytically across a neighborhood,
which proves nontangential, not only radial, limits. The exceptional
points eta=1,-1 have m-measure zero. Formula (2.2) identifies these
limits as exactly the two mixed faces, each with m-mass 1/2. There
are no corner endpoints. This gives the stated mu directly on the
original disk, without choosing an alternate boundary law.

For a continuous function on the two circles of boundary A_Q,
its harmonic extension composed with t is bounded harmonic on
Delta. Its disk mean and bounded convergence at the limits just
computed show that the t-boundary distribution is the harmonic
measure of A_Q at t0. The map t->1/conjugate(t) fixes t0 and
exchanges the two boundary circles. It preserves this harmonic
measure, by uniqueness of the bounded Dirichlet extension. It
changes n(t) to (conjugate(w),conjugate(z)), and R_A to its
conjugate. Hence it gives the asserted invariance of the same mu.

For completeness let b0>=0 be continuous on Gamma, and let u_b0
be its bounded exterior harmonic extension to G, including infinity.
Its existence follows by inversion about the interior anchor to
a bounded Jordan domain and the Dirichlet solution there; smooth
boundary supplies barriers and boundary continuity. Positivity
comes from the maximum principle. Since u_b0 composed with Z is
bounded harmonic, its disk mean yields

 integral u_b0(z_b)dmu=u_b0(x0)=integral b0 d omega_G^x0.

The contribution from the face z_b in Gamma is integral b0 there;
the other face has a nonnegative contribution. This proves the
source-face marginal domination for continuous nonnegative tests,
then for Borel sets by regularity of finite measures. The argument
for W gives its stated domination.

## 8. Singular loss and all finite logarithmic moments

The bounds m<=|z|,|w|<=M and (2.3) on the closed annulus put
Z,W,Rcal,1/Z,1/W in H^infinity(Delta). They immediately prove all
the stated coordinate and canonical-log moments. They also bound
the positive harmonic functions

          Re L_z=log(|Z|/rho), Re L_w=log(|W|/rho)

above and below by finite positive constants. A bounded harmonic
function on the disk is the Poisson integral of its bounded
boundary function: apply the Poisson formula at radius r and
bounded convergence along r increasing to one. Uniqueness of the
Fourier coefficients identifies its representing measure. Thus
both Herglotz measures have bounded densities with respect to m;
they have neither atomic nor diffuse singular part. This direct
proof uses no altered application of the original-plane singular-
loss theorem. Calibration at zero and exponentiation give
L_z+L_w=Rcal-2log rho.

Individual logarithms need not be bounded in imaginary part. Their
finite moments can nevertheless be checked on this same disk.
The smallness used in section 2 gives the single-valued bounded
Laurent-annulus log a_z(t)=Log(phi(t)/(bt)). Its reflected version
a_z*(u)=conjugate(a_z(conjugate(u))) is also bounded. Up to the
opposite constants 2pi i n required by the selected beta0,

 L_z=log(b/rho)+tau+a_z(exp tau),
 L_w=log(b/rho)-tau+a_z*(exp(-tau)).                           (8.1)

The sum has exactly the already calibrated product logarithm.
The function tau is a constant plus (2ell_Q i/pi)
[Log(1+eta)-Log(1-eta)]. The imaginary parts of the latter two
logs are bounded. Uniformly in 0<r<1, the angular measure of
{|1-r exp(i varphi)|<s} is at most C s for 0<s<1/2, by the chord
length on the unit circle; the same holds with plus. Integrating
this exponential tail after s=exp(-u) proves
sup_r integral |Log(1+/-r exp(i varphi))|^p dm<infinity for every
finite p>0. Formula (8.1) proves the claimed H^p bounds. This also
specifies the logarithm branches through arbitrary windings of
the original disk cover.

## 9. Full Green areas, the covering sum, and the surviving boundary term

The bounded circular annulus has its positive Dirichlet Green
function G_A, with pole -log|t-t0| and normalization
-Delta G_A=2pi delta_t0. One construction subtracts from
log(R0/|t-t0|) its harmonic extension of the boundary values;
the annular Dirichlet extension can be obtained mode by mode from
the Fourier series on its two circles. The maximum principle gives
positivity and uniqueness, and comparison under compact exhaustion
identifies this with the minimal positive Green function. It
vanishes at the boundary, is smooth away from its pole, and is
bounded by C+|log|t-t0|| on a small pole disk and by a constant
elsewhere. Consequently integral_A_Q G_A dA<infinity.

The functions z,w,R_A,exp(R_A/4) are holomorphic on a neighborhood
of closure(A_Q), so each has bounded derivative there. A bounded
weight on its compact image therefore gives both claimed full
area integrals. This is integration over the entire normalization;
the measure |u'|^2 dA=(i/2)du wedge dconjugate(u) retains every
projection multiplicity. Moreover
|exp(R_A/4)|^2=|zw|^(1/2)<=sqrt(3/2)b, so its whole image is
inside a disk of that squared radius. Its image area is at most
pi sqrt(3/2)b, as asserted.

We prove the cover identity used for the disk integral and N_W,
including its infinite repetition. Let psi:T_Q->Delta be the
inverse of the map tau(eta) in section 7, and put

     g_T(tau)=log(1/|psi(tau)|).

It is the strip Green function with pole tau0=i theta0. With
v=exp(pi(tau-i theta0)/(2ell_Q i)), one has
psi(tau)=(v-1)/(v+1). Thus g_T=log|(v+1)/(v-1)|.
As Im(tau) tends to either infinity it is bounded by
C exp(-pi|Im(tau)-theta0|/(2ell_Q)), uniformly over the closed
strip once away from the pole. This follows by expanding that
logarithm in v when |v| is small and in 1/v when |v| is large.
It is zero on the finite horizontal-coordinate edges Re tau=+/-ell_Q.
The nonnegative series

        sum_(m in Z) g_T(tau+2pi i m)                          (9.1)

therefore converges locally uniformly away from the pole lifts,
is 2pi i-periodic, has the required logarithmic pole on the
annulus quotient, and vanishes on both boundary circles. By
Dirichlet uniqueness it equals G_A(t0,exp tau). Each summand is
log(1/|eta|) for one lift of exp tau, so

        G_A(t0,t)=sum_(eta:t(eta)=t) log(1/|eta|).              (9.2)

Splitting the disk into fundamental covering pieces and using
nonnegative change of variables and (9.2) gives

 integral_Delta log(1/|eta|)a_u(u(t(eta)))|(u composed with t)'|^2 dA
 =integral_A_Q G_A(t0,t)a_u(u(t))|u'(t)|^2 dA.

Boundary pieces of such a decomposition have planar measure zero;
the equality can alternatively be obtained on disjoint evenly
covered disks and then by countable additivity. No finite covering
degree has been assumed.

The maps z:A_Q->B and w:A_Q->B* are conformal bijections. For
xi in B* there is exactly one surface preimage of w; all disk
preimages are its covering lifts, each simple. Equation (9.2)
therefore proves N_w=N_W. Outside B* there are no preimages,
and the Green boundary value on Lambda* is zero. At the pole
value the value is positive infinity, as is usual for the Green
singularity; this causes no local integrability problem.

Under the conformal map w, G_A becomes the Dirichlet Green
function g_B of B* with pole w(t0). Extend it by zero to G*.
For any test function phi0 in C_c^infinity(G*), Green's second
identity on B* with a small pole disk removed gives, on taking
the disk radius to zero,

 integral_B* g_B Delta phi0 dA
   =-2pi phi0(w(t0))
                   -integral_(partial B*) phi0 partial_nu g_B ds.

The boundary term on Gamma* vanishes because the test function
is supported away from that boundary of G*. On Lambda*,
-(1/(2pi))partial_nu g_B ds is exactly its harmonic measure
density based at w(t0). This identification follows from the
same Green formula applied to any harmonic Dirichlet extension.
By section 7 and the conformal map w this measure is the
pushforward of mu restricted to Mixed_z. This proves

 (Delta N_w)/(2pi)=(w_b)_*(mu|Mixed_z)-delta_(w(t0)).           (9.3)

Its positive mass is exactly 1/2. The image B* lies in a bounded
annular region, so N_w is zero outside its closure and all distant
tail-shell integrals vanish. Interchanging z and w gives the
other formula with Mixed_w. Formula (9.3) exhibits the finite
interior projection-boundary term despite all the finite area
and moment conclusions.

## 10. Nonzero retained compensation and fixed physical units

We already proved h(0)!=0 and the incoming component. We also
verify the strict failure of ff#=1 on this component. At epsilon=0
the value of q0 on the outer physical circle is

 -i exp(i chi)[H_0^(1)(a)J_0(b)
                         +zeta H_3^(1)(a)J_3(b)cos(3theta)].

By section 4 at least one of J_0(a),J_3(a) is nonzero, and its
corresponding J_m(b)=E_mJ_m(a) is nonzero. The two Hankel values
are nonzero by the Wronskian. Hence this function is not
identically zero. Fix one nonzero point on that circle. From
phi_epsilon->bt, c_epsilon->0, and the compact convergence of
the entire incident fields, the undivided incident value at
the corresponding perturbed outer-wall parameter tends to that
nonzero value. Thus |f| is bounded below by a positive constant
times epsilon^(-1) there. For all sufficiently small epsilon it
is greater than one. On the physical slice ff#=|f|^2, proving
that ff# is not identically one on C. The algebraic identity
ff#=1+p h#+p^(-1)h+hh# follows without any cancellation assumption.

For y in D, (3.1) gives f(y)=integral_Gamma Phi_k(y,xi)j(xi)ds.
The fundamental solution is symmetric in its two arguments.
Multiply this identity by each coefficient a_l and sum over
the finitely many specified y_l. This proves the full inner-wall
point-pole pairing in the statement. The same zero-extension
identity for Sigma holds in Omega, which contains D, and proves
the outer-wall equality. For y=0 the value is exactly
1-i exp(i chi)H_0^(1)(a)/epsilon, including its nonzero correction.
This is a concrete source compensation, not merely an upper bound
on an error. It cannot be removed by knowing moments or quotient
classes. We do not assert the nonnested two-color hypotheses
of other point-pole constructions for these nested walls.

Finally set x=k^(-1)Oy with the prescribed k,d. The predecessor
gives this scaling of the actual fields, walls and radiation
condition. Characteristic coordinates transform by
z=k^(-1)exp(i alpha)z1 and w=k^(-1)exp(-i alpha)w1.
The density and arclength satisfy j_phys=k j_norm and
ds_phys=k^(-1)ds_norm, so the source measure j ds is unchanged.
The logarithms l_xi are unchanged under the simultaneous scaling
and rotation. Directly from their definitions,

 J_k(v)=J_1(k^2 v),
 E_k(v)=E_1(k^2 v)-(log k)/(2pi)J_1(k^2 v).

Consequently H_phys=H_norm under the coordinate map,
V_phys=V_norm-H_norm log k/(2pi), and the same relation holds
for the # row. The determinant is unchanged by these common
row corrections, and

              R_phys=R_norm-2log k.

All source equations and their integer/arc corrections therefore
transform exactly to the statement's conventions. The annulus,
the based cover, and the masses of its two faces are unchanged.
The anchor becomes rho=a/(4k), the coordinates and their lower
and upper bounds scale by k^(-1), and the image area of exp(R/4)
scales by k^(-1). The physical far field obeys
F_phys(theta)=k^(-1/2)F_norm(O^T theta), exactly as in the
predecessor. Neither k nor d is selected from the geometry.

All five conclusions now hold in the fixed physical coordinates.
The only field with radiation is the actual s for the input f=p+h;
the nonzero h and its source compensation are part of the result.

## Source metadata

Native predecessor: 1a8e9272aeee0a0b, invoked only in sections 1,
2 and 4 for its precise section output. The auxiliary derivation
that suggested this proposition is not a premise. Original-plane
facts 62d3bf00a06845a8 and 45afb76ace565c1e were read to check
their interfaces and are not invoked.

External formula source: NIST Digital Library of Mathematical
Functions, chapter 10, version 1.2.8 (2026-09-15),
https://dlmf.nist.gov/10.8 (10.8.2),
https://dlmf.nist.gov/10.12 (10.12.1), and
https://dlmf.nist.gov/10.17 (10.17.3, 10.17.5, derivative and
positive-real remainder statements). Section 1 states all of the
formula input actually used. The generating and recurrence
identities also follow from the predecessor's specified power
series as shown in this proof. A targeted search_arxiv_theorems
query for the fixed-order asymptotics returned related asymptotic
statements including arXiv:1107.2007 Theorem 1; none of those
additional papers is used as a premise. The primary DLMF formulas
were read directly and their positive-real fixed-order hypotheses
checked. No numerical computation, finite truncation evidence,
period/optical identity, or unproved boundary-density continuity
is used.


Use AGENTS.md to verify the above proof for the statement. Write the verification JSON to this exact path: /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier/runs/20261021T225827Z_59e079eb23ae/verification.json.
codex
I’ll use the three required verification skills to check the proof in order, read the cited predecessor, verify the external formulas, and write the verdict JSON to the requested path.
exec
/bin/bash -lc pwd in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
/home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier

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
/bin/bash -lc "rg --files -g AGENTS.md -g GUIDANCE.md -g '1a8e9272aeee0a0b.md' -g glossary.json .. /home/ddd/src/Pharos/.agents /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier/.agents" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
../fact_graph/facts/1a8e9272aeee0a0b.md
../materials/history-preservation-20261021/archive/AGENTS.md
../expert_guidance/GUIDANCE.md
../materials/rethlas-history-20261021/snapshots/2D_ROOT_R017/research/CB2D_UNIQUENESS/rounds/R017/native/C/AGENTS.md
../materials/rethlas-history-20261021/snapshots/2D_ROOT_R017/research/CB2D_UNIQUENESS/rounds/R017/native/R/AGENTS.md
../materials/rethlas-history-20261021/snapshots/2D_ROOT_R017/research/CB2D_UNIQUENESS/rounds/R017/native/generation/AGENTS.md
../materials/rethlas-history-20261021/snapshots/2D_ROOT_R017/research/CB2D_UNIQUENESS/rounds/R017/native/P/AGENTS.md

exec
/bin/bash -lc 'cat ../fact_graph/facts/1a8e9272aeee0a0b.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
---
fact_id: 1a8e9272aeee0a0b
problem_id: sff2d-connected
author: max4
predecessors: []
glossary_introduces: {}
external_refs: [{"key": "NIST-DLMF-Ch10", "authors": ["F. W. J. Olver", "L. C. Maximon"], "title": "NIST Digital Library of Mathematical Functions, Chapter 10: Bessel Functions", "arxiv": null, "year": 2010, "cited_for": "10.2.2 and 10.8.1: complete J_n/Y_n series; 10.5.2--3: Wronskians; 10.6.1--2: recurrence and derivative identities; 10.2.5: outgoing Hankel asymptotic; 10.21(i),(iv): simple positive zeros, contiguous-order interlacing and order monotonicity.", "accessed_utc": "2026-10-21", "source_type": "primary reference work; no arXiv identifier", "url": "https://dlmf.nist.gov/10"}]
---

## statement
Use w for a complex conformal coordinate, x=(x_1,x_2) for physical coordinates,
write r=|x| and theta=arg(x_1+i x_2) modulo 2pi, and initially normalize the
Helmholtz frequency to one. Put

    phi_m(r;a)=J_m(r)Y_m(a)-Y_m(r)J_m(a),
    H_m=J_m+iY_m,  m=0,1,2,... .

Here J_m and Y_m are the usual real Bessel solutions, normalized by
J_m(z)=(z/2)^m sum_{j>=0}(-z^2/4)^j/[j!(m+j)!], and
W(J_m,Y_m)=2/(pi z). H_m is outgoing. Let b_(m,j)(a) be the j-th zero of
phi_m(r;a) strictly larger than a, and define

    a=min{t>0:b_(0,2)(t)=b_(3,1)(t)},
    b=b_(0,2)(a), q=a/b, ell=-log q.

Existence of this least positive crossing is part of the conclusion. Fix u=v=1/10, zeta=u+iv, and a real
phase chi. Define

    U0=e^(i chi)[phi_0(r;a)+zeta phi_3(r;a) cos(3theta)],
    q0=-i e^(i chi)[H_0(a)J_0(r)+zeta H_3(a)J_3(r)cos(3theta)],
    s0= i e^(i chi)[J_0(a)H_0(r)+zeta J_3(a)H_3(r)cos(3theta)].       (1.1)

For every integer n use order |n| in radial expressions. Set

    E_n=H_|n|(b)/H_|n|(a),
    Delta_n=J_|n|(b)-E_n J_|n|(a),
    gamma=-2/(pi a), alpha=-2/(pi b E_0), beta=-2/(pi b E_3),
    C(theta)=cos(3theta), B(theta)=alpha+zeta beta C(theta).

The quantities E_0,E_3 are real, alpha<0<beta. For tau>=0, s in R, and a scalar 2pi-periodic function
f=sum f_n e^(in theta), let

    ||f||_(tau,s)^2=sum_(n in Z) e^(2tau|n|)(1+|n|)^(2s)|f_n|^2,
    A_tau^s={f:||f||_(tau,s)<infinity}.

Its real subspace consists of f_-n=conjugate(f_n). Throughout the proof p=1/2.
For a holomorphic Laurent map Phi on

    mathcal A_H={e^(-H)<|w|<e^H},

write ||Phi||_(m,H)=max_(0<=j<=m) sup_(closure mathcal A_H)
|(w partial_w)^j Phi|, when this is finite; functions can first be taken
holomorphic past the closure and then completed in this norm. We use m=16.

Choose H0=ell+4. Fix a closed interval I contained in (0,1), with q in its
interior, so small that |log(Q/q)|<=1/4 on I. Put delta0=1/8,
Hinf=H0-4delta0=ell+7/2. Consequently

    H-log(1/Q) in [13/4,17/4]   (Hinf<=H<=H0, Q in I).             (1.2)

The interval may be shrunk later. Here is the full definition of the fixed
integer N, so the theorem's control list is specified before its assertion.
Let M_C be multiplication by C, let e_r,e_i be the real diagonal multipliers
Re E_n,Im E_n, and define

    A=alpha e_i+v(alpha e_r M_C-beta M_C e_r)
       +u(alpha e_i M_C+beta M_C e_i)
       +(u^2+v^2)beta M_C e_i M_C,
    D_n=(v/2)(alpha Re E_(n+3)-beta Re E_n)
           +(u/2)(alpha Im E_(n+3)+beta Im E_n),
    rho=(alpha q^3-beta q^6)/(alpha q^3-beta).

For N>=7 and each of the real cosine and sine tails h=sum_(n>=N)h_n psi_n,
define (B_N h)_n=(A h)_(n+3)/D_n, n>=N, where this subscript is a real
cosine or sine coefficient, respectively. Set (S^6 h)_n=h_(n+6), and let Id be the identity on the tail space. Choose
the least N>=7 for which D_n!=0 for every n>=N and, on both tails,

    sup_(0<=sigma<=5)||B_N-Id-rho S^6||_(A_sigma^p->A_sigma^p)
                                              <=(1-rho)/2.       (1.2a)

Existence of this integer N and the inequalities 0<rho<1 are part of the conclusion.
This selection is made once before choosing an input. Define Psi to consist
of cos(n theta),sin(n theta) for 1<=n<=N+2, so M=2N+4. For n!=3 define

    Q_psi=e^(i chi) gamma zeta J_n(r)psi(theta)/(alpha v Delta_n).
                                                                    (1.3)

For psi_3=cos(3theta), respectively sin(3theta), take the corresponding cos,
respectively sin, in

    Q_psi3=e^(i chi)[-2gamma J_6 psi_6/(v beta Delta_6)
                       -gamma zeta J_9 psi_9/(alpha v Delta_9)].     (1.4)

All coefficients c_psi multiplying these fields will be real.

For L>0 put

    psi_n(x)=2^|n| |n|! J_|n|(r)e^(in theta),
    X_L={g=sum z_n psi_n : ||g||_L=sum |z_n|L^|n|<infinity}_R.

The suffix R means that this complex coefficient space is treated as a real
Banach space. The local field need not extend to all real space. Fix
L=4(b e^H0+2). It contains every complex coordinate neighborhood
used below, after the geometric neighborhood is made sufficiently small.
The free-space fundamental solution convention is iH_0^(1)(|x-y|)/4,
which satisfies (Delta+1)Phi_free=-delta_y; no factor in this convention is
absorbed into an incident coefficient or a control coefficient.

**Theorem.** The least crossing a and the integer N exist, every displayed control denominator is nonzero, and the full real Dirichlet kernel of Delta+1 on {x in R^2:a<|x|<b} is exactly

    span_R{phi_0(r;a), phi_3(r;a)cos(3theta), phi_3(r;a)sin(3theta)}.

There exist epsilon_*,rho_*,K_*,L_c>0, a bounded real
linear map C0:X_L->R^M, and a deterministic continuous section

    g -> (Phi(g), Q(g), c(g), s(g)),     ||g-q0||_L<rho_*,            (1.5)

with the following properties.

* Phi(g) is holomorphic on mathcal A_Hinf, extends in C^16 to its boundary,
  and ||Phi(g)-bw||_(16,Hinf)+|Q(g)-q|+|c(g)|<=K_*||g-q0||_L.
  Here Q(g) belongs to the interior of I. The two physical curves
  Gamma_g=Phi(g)(Q(g)e^(i theta)), Sigma_g=Phi(g)(e^(i theta)) are analytic
  embedded Jordan curves. Their bounded interiors D_g,Omega_g satisfy
  closure(D_g) contained in Omega_g, and their separation is at least
  (b-a)/2. Each interior and each complete exterior is connected.
* s(g) is the unique complete outgoing solution in the exterior of D_g with
  Dirichlet data -(g+sum c_psi(g)Q_psi) on the whole Gamma_g. The local total
  field g+sum c_psi(g)Q_psi+s(g) vanishes on both complete curves. No density
  is an independent variable. The Cauchy data of s(g) on any one fixed circle
  surrounding all these curves depend continuously on g.
* C0 Q_psi is the corresponding standard coordinate vector. For
  lambda in R^M and g_lambda=q0-sum lambda_psi Q_psi in the input ball, the section selects
  (Phi,Q,c)=(bw,q,lambda). For v_in in X_L, whenever g_lambda+v_in and q0+v_in are in the above
  ball, it has the exact equivariance

      Phi(g_lambda+v_in)=Phi(q0+v_in), Q(g_lambda+v_in)=Q(q0+v_in),
      c(g_lambda+v_in)=lambda+c(q0+v_in),
      |c(g_lambda+v_in)-lambda|<=L_c||v_in||_L.                          (1.6)

  For any r_deg>0 and rho_err>=0, C_Q r_deg+rho_err<rho_* and
  L_c rho_err<r_deg/4 imply lambda.c(g_lambda+v_in)>=3r_deg^2/4
  for |lambda|=r_deg and ||v_in||_L<=rho_err;
  C_Q is the operator norm of lambda->sum lambda Q_psi. The section is real
  Frechet differentiable at q0 and at every g_lambda in its domain, as a map
  to the displayed final geometric norm and the finite coefficients.

For every fixed physical frequency k>0 and direction d in S^1, let O be a
rotation with O e_1=d, where e_1=(1,0), and use y=k O^T x. All walls scale by x=k^(-1)Oy, all incident and
control fields by composition with this y, and all coefficient normalizations
are unchanged. Outgoing means the Sommerfeld condition
sqrt(R)(partial_R s-i s)->0 uniformly in angle at normalized frequency one
(and sqrt(R)(partial_R s_phys-ik s_phys)->0 at frequency k).
Define F_norm(theta)=lim_{R->infinity}sqrt(R)exp(-iR)s(R theta) for
unit theta, and F_phys(theta)=lim_{R->infinity}sqrt(R)exp(-ikR)s_phys(R theta).
Then F_phys(theta)=k^(-1/2)F_norm(O^T theta). This theorem does not assert that
g or g+sum cQ is the original coefficient-one plane.

**Slice repair.** The iteration imposes h_a,n=0 for |n|<N on each *actual
normal correction in the current conformal parameter*. This is a chosen real
geometric correction subspace. It is not a tangential gauge, and no claim is
made that the final walls have fixed low Fourier coefficients in the original
polar parameter. The final theorem does not need that additional constraint.
The exact chart update below avoids asserting same-width boundedness of an
arbitrary polar/conformal composition. The finite list (1.3)-(1.4) is unchanged.

## proof
## External-reference identities and conventions

The reference identifier NIST-DLMF-Ch10 denotes NIST Digital Library of
Mathematical Functions, Chapter 10, Bessel Functions, by F. W. J. Olver and
L. C. Maximon, https://dlmf.nist.gov/10; the exact sections below were
read on 2026-10-21. This reference work has no arXiv identifier. The proof
uses no searched arXiv theorem and no unverified project predecessor.

DLMF 10.2.2 defines
J_n(z)=(z/2)^n sum_{j>=0}(-z^2/4)^j/[j!(n+j)!] for integer n>=0.
DLMF 10.8.1 gives, on a branch of log avoiding the nonpositive real axis,

Y_n(z)=-(z/2)^(-n)/pi sum_{j=0}^{n-1}(n-j-1)!(z^2/4)^j/j!
       +(2/pi)log(z/2)J_n(z)
       -(z/2)^n/pi sum_{j>=0}[psi(j+1)+psi(n+j+1)]
                         (-z^2/4)^j/[j!(n+j)!],

where an empty finite sum is zero, psi(m)=sum_{h=1}^{m-1}1/h-gamma_E
for integer m>=1, and gamma_E is Euler's constant. The logarithmic
branch continues the real logarithm at positive radii.

DLMF 10.5.2--3 gives W(J_n,Y_n)=2/(pi z) and
W(J_n,H_n^(1))=2i/(pi z), with W(f,g)=fg'-f'g and H_n^(1)=J_n+iY_n.
DLMF 10.6.1--2 gives C_{n-1}+C_{n+1}=2n C_n/z and
C_n'=C_{n-1}-n C_n/z=-C_{n+1}+n C_n/z for C=J,Y,H^(1).
These are used at positive real radii and their chosen complex neighborhoods.

DLMF 10.2.5 gives
H_n^(1)(z)~sqrt(2/(pi z))exp(i(z-n pi/2-pi/4))
as |z| tends to infinity in every closed subsector of -pi<arg z<2pi,
for fixed n. The derivative recurrence gives the needed differentiated
outgoing leading terms for the fixed orders of the circle Green kernel.
The kernel uses n=0 and finitely many derivatives with a source on a fixed
compact circle, so the large-distance asymptotic is uniform there.

DLMF 10.21(i), specifically 10.21.2, says that the positive zeros j_{nu,m}
of J_nu are simple for nu>=0 and
j_{nu,1}<j_{nu+1,1}<j_{nu,2}<j_{nu+1,2}<... .
DLMF 10.21(iv) gives strict increase of j_{nu,m} with nu>=0 for
each integer m>=1. Only nonnegative integer orders and positive radii are
used in the seed argument. The uniform large-order operator estimates
needed later are derived from the complete series within this proof;
they are not imported from a fixed-order asymptotic.

## 2. The exact seed, including the entire real kernel

Zeros of phi_m to the right of a are simple by uniqueness for its second order
ODE. After v=sqrt(r)phi_m the equation is

    -v''+(m^2-1/4)r^(-2)v=v.

As a tends to infinity its potential tends uniformly to zero on any fixed
length interval measured from a. Normalize v'(a)=1, which does not change
the zeros. ODE continuous dependence, simplicity, and
the zero count therefore give b_(m,j)(a)-a -> j pi. As a decreases to zero,
phi_m(r;a)/Y_m(a) tends to J_m(r), locally away from zero. There are no extra
zeros before j_(m,1): on the interval preceding that first J_m zero,
(Y_m/J_m)'=2/(pi r J_m^2)>0, and the equation phi_m=0 has only r=a.
Simple-zero convergence on successive compact intervals and this count give
b_(m,j)(a)->j_(m,j).
More explicitly, on each interval between two consecutive J_m zeros the
same ratio Y_m/J_m increases from minus infinity to plus infinity and takes
the value Y_m(a)/J_m(a) exactly once. This rules out an uncounted zero
between the compact neighborhoods of the limiting simple zeros.

The Bessel zeros satisfy j_(0,2)<j_(3,1). Here is a useful check that does not
use decimal root tables. Interlacing gives j_(0,2)>j_(1,1). The first zero
of J_1 is larger than pi: apply the Dirichlet Poincare inequality to
sqrt(r)J_1 on (0,j_(1,1)); its strictly positive potential is 3/(4r^2).
At x=j_(0,2), J_1(x)<0 and the recurrence gives
J_3(x)=(8/x^2-1)J_1(x)>0. Monotonicity in order gives
j_(3,2)>j_(0,2). Since J_3 is positive before its first zero and negative
between its first two zeros, this proves the claimed inequality.

The zero interlacing and order monotonicity just used are, explicitly, the
positive-simple-zero interlacing for contiguous J orders and strict increase
of j_(nu,j) with nu>=0 (NIST DLMF 10.21(i),(iv), consulted 2026-10-21).
They also follow by Sturm comparison of the displayed radial operators.
No asymptotic zero or approximate root is substituted for a or b.

Thus b_(0,2)-b_(3,1) is negative near zero and tends to pi at infinity.
It is continuous. Its zero set is nonempty, closed away from zero, and bounded
away from zero, so its least positive element a exists.

On (a,b), write lambda_(m,j) for the Dirichlet eigenvalues of the radial
operator above. Its quadratic form shows, by min-max, that for m>m',

    lambda_(m,j)>=lambda_(m',j)+(m^2-m'^2)/b^2.

Eigenvalues for fixed m are simple and strictly increasing in j. At our
crossing lambda_(0,2)=lambda_(3,1)=1. For m=1,2 the first eigenvalue is
strictly below 1 and the second is strictly above 1. For m>=4 even the first
is above 1. All later radial states are above the corresponding first or
second state. Fourier separation consequently proves that the complete
REAL Dirichlet kernel of Delta+1 on the annulus is exactly

    span_R{phi_0,phi_3 cos(3theta),phi_3 sin(3theta)}.                (2.1)

This also gives a positive gap on its full complement: only finitely many
angular orders can have eigenvalues in a fixed bounded interval, by the form
inequality. The sine mode has not been omitted.

The Wronskian gives phi_m'(a)=-2/(pi a). At a common zero b,
J_m(b)=E_m J_m(a) and Y_m(b)=E_m Y_m(a); hence
phi_m'(b)=-2/(pi b E_m). The second radial zero for m=0 has negative
derivative and the first for m=3 has positive derivative. Therefore
E_0>0>E_3 and the constants in Section 1 have the stated signs.

Equation (1.1) gives U0=q0+s0 by direct expansion of H=J+iY.
The scattered field s0 is the actual outgoing Dirichlet response to q0 on
the inner circle, since H_m(a)!=0. Its phase-normalized material normals are

    c_a0=gamma(1+zeta C), c_b0=B.

For real t, |1+zeta t|>=v/|zeta| and
|alpha+zeta beta t|>=|alpha|v/|zeta|. Both normal fields are everywhere
nonzero, and both have winding zero (their image is a repeatedly traversed
line segment avoiding zero).

## 3. Complete real Fourier algebra and the fixed tail inverse

On the circular pair, the complete outgoing propagation is the multiplier E_n.
For an incident increment delta g put
F=e^(-i chi)(delta g|_b-E delta g|_a). The full linearized outer trace is

    F-gamma E[(1+zeta C)h]+B h_b.                                  (3.1)

Here h,h_b are real material-normal velocities. With e_r=Re E and
e_i=Im E, the condition that h_b be real is Ah=r(F), where

    A=alpha e_i+v(alpha e_r M_C-beta M_C e_r)
       +u(alpha e_i M_C+beta M_C e_i)
       +(u^2+v^2)beta M_C e_i M_C,
    r(F)=gamma^(-1)[alpha Im F+u beta C Im F-v beta C Re F].         (3.2)

These real and imaginary parts are those of functions, not of individual
complex Fourier coefficients. Multiplication satisfies
(M_C h)_n=(h_(n-3)+h_(n+3))/2 for all integers. This derives (3.2), including
both shifts at every intermediate step. In particular it retains all cross-zero
rows. The mean row of A is zero: Im E_0=Im E_3=0 and
alpha E_0=beta E_3=-2/(pi b). A regular incident mismatch has
F_0=F_3=F_-3=0, so r(F) also has zero mean.

For n>=N>=7 restrict h to have zero coefficients for |n|<N and inspect row
n+3 in either the real cosine or the real sine basis. Its diagonal coefficient
is

    D_n=(v/2)(alpha Re E_(n+3)-beta Re E_n)
           +(u/2)(alpha Im E_(n+3)+beta Im E_n).                    (3.3)

The only other possible input indices are n-3,n+3,n+6,n+9. The coefficient
of n+6 divided by D_n tends to

    rho=(alpha q^3-beta q^6)/(alpha q^3-beta)
       =(t q^3+q^6)/(t q^3+1), t=-alpha/beta>0,

which lies in (0,1). All other normalized bands tend to zero.

For clarity, all-order estimates, rather than a sampled tail, justify this.
Uniformly on any fixed compact radial set away from zero and its chosen log
cut, the integer-order series give

    J_n(z)=(z/2)^n/n! [1+O(n^(-1))],
    Y_n(z)=-(n-1)!(2/z)^n/pi [1+O(n^(-1))],
    H_n'(z)/H_n(z)=-n/z+O(n^(-1)).                                (3.4)

One can check uniformity directly in the finite leading sum for Y_n:
successive absolute ratios are at most Z^2/[4(n-1)], because
(j+1)(n-j-1)>=n-1. The logarithmic J_n term and the remaining infinite series,
after division by (n-1)!(2/z)^n, are bounded by a constant times
(Z^2/4)^n(1+log(n+1))/[n!(n-1)!]. The same bounds differentiated once
follow by inserting the powers j; fixed further derivatives are similar.
The J_n series has successive ratio at most Z^2/[4(n+1)]. These estimates
prove (3.4), including its derivative, on compact complex sets.
The complete integer Y series is DLMF 10.8.1; this argument proves the needed
uniform bounds instead of using the fixed-z asymptotic alone.

Consequently E_n/q^n->1, Im E_n/q^n->0, and
D_n/q^n -> v(alpha q^3-beta)/2 !=0. For the normalized high-row operator
B_N, its difference from I+rho S^6 is a finite sum of shifts whose coefficient
suprema tend to zero as N tends to infinity; (S^6 h)_n=h_(n+6).
After conjugation by e^(sigma n)(1+n)^p, all shift weights are bounded
uniformly for 0<=sigma<=5 and n>=N. Thus the remainder R_N tends to zero
in operator norm, simultaneously in the cosine and sine tails. Choose N
once as the first integer >=7 for which D_n!=0 for all n>=N and

    sup_(0<=sigma<=5)||R_N||<= (1-rho)/2.                          (3.5)

This is an exact definition by a full-tail bound whose existence has just
been proved. For each of these weights ||S^6||<=1, so
||B_N-I||<=(1+rho)/2<1. Its Neumann inverse retains every tail row.

The low nonconstant rows are the 2N+4 real coordinates of frequencies
1,...,N+2. Once they are filled by the controls in Section 4, the map

    (h,c) -> Ah-sum c_psi psi

is a bounded real isomorphism

    {h in A_sigma^p real:h_n=0 for |n|<N} x R^M
             -> {f in A_(sigma+ell)^p real:f_0=0}.                (3.6)

To solve it, invert all rows >=N+3 with B_N and set each low coefficient
c_psi=(Ah-f)_psi. Low rows involving high inputs are finite bands and hence
bounded. No low-row rank assertion about the unsliced operator is required.
In particular (3.6) has zero kernel and zero cokernel.

## 4. Controls, their exact compatibility margin, and the anchor

For n!=0,3 the determinant Delta_n is nonzero by (2.1). For (1.3) its
phase-normalized mismatch is F_psi=gamma zeta psi/(alpha v), and

    gamma^(-1) Im(conjugate(B) F_psi)=psi.                         (4.1)

For n=3 use (1.4), whose mismatch is

    F_psi3=-2gamma psi_6/(v beta)-gamma zeta psi_9/(alpha v).

The identity C psi_6=(psi_9+psi_3)/2 holds for *both* cosine and sine. With
the real function t_psi=-2gamma psi_6/(alpha v beta), it gives

    F_psi3=gamma zeta psi_3/(alpha v)+B t_psi.

Equation (4.1) follows here too. Thus the finite compatibility matrix in the
normalization (3.6) is exactly -I_M, of minimum singular value one. This is
not a genericity assertion. Each Q is a finite regular field and belongs to
every X_L.

Define the bounded real linear map

    C0 f = [(r(e^(-i chi)(f|_b-E f|_a)))_psi]_(psi in Psi).          (4.2)

The subscript means the usual real cosine or sine coefficient (integral
against psi divided by pi). Only finitely many input modes enter these
coordinates. Formula (4.1) proves C0 Q_psi=e_psi. It also proves real linear
independence of the entire control list. Let P0=I-Qvec C0, where
Qvec lambda=sum lambda Q_psi. Start the iteration for g at the base geometry
with

    c^(0)=-C0(g-q0),
    g+c^(0).Q=q0+P0(g-q0).                                      (4.3)

The effective initial input is unchanged when g is replaced by g-lambda.Q
and c^(0) by c^(0)+lambda. This is the exact anchor used in (1.6).

## 5. Real conformal geometry and the complete pulled-back problem

Allow arbitrary complex Laurent coefficients for Phi; no reflection symmetry
of the physical curves is imposed. Define Phi^*(w)=conjugate(Phi(conjugate(w))).
For real s,theta put r=e^s and

    z_+=Phi(r e^(i theta)), z_-=Phi^*(r e^(-i theta)),
    X_r=((z_++z_-)/2,(z_+-z_-)/(2i)),
    J_r=Phi'(r e^(i theta))Phi^*'(r e^(-i theta)),
    j_r=r sqrt(J_r).                                             (5.1)

The square root is the branch close to b. On the real shell X_r is the
ordinary plane map Phi and j_r=|partial_theta X_r|. Its material normal
points in the increasing-r direction on *both* walls. On the inner boundary
this is opposite to the shell's outward normal. Closeness in ||.||_(16,H)
makes Phi a diffeomorphism on the real compact shell. One direct proof is
to extend the small perturbation from this compact annulus to a slightly
larger real neighborhood with uniformly small first derivative, and then
use the Lipschitz lower bound for bw plus that perturbation. Its circles
are therefore embedded, strictly nested Jordan curves. The same conclusion
also follows from local invertibility plus the separation of distant pairs.

For a true Helmholtz field u pulled back by Phi the exact planar equation is

    u_ss+u_thetatheta+V_Phi(s,theta)u=0,
    V_Phi=e^(2s)J_(e^s),     log Q<s<0.                           (5.2)

Let Lambda_X denote the complete exterior outgoing Dirichlet-to-conormal
operator in the theta parameter: Lambda_X f=|X'| partial_nu u for the actual
outgoing solution with trace f. Its construction is supplied next. The exact
outer condition for the scattered field is simply

    u_s(0)=Lambda_(X_1) u(0).                                    (5.3)

There is no gauge factor, half-integer radial shift, or approximate Robin
operator in (5.2)-(5.3). For analytic estimates the product in J is the
analytic reflection product in (5.1), not an antiholomorphic substitution
at a complex theta.

The input series also has an explicit complex meaning. With
z_+=x_1+i x_2,z_-=x_1-i x_2, its n>=0 basis is

    z_+^n sum_(j>=0) (-z_+z_-/4)^j n!/[j!(n+j)!],

and for n<0 replace z_+^n by z_-^|n|. On |z_+|,|z_-|<=M<L this converges
normally with all fixed derivatives; the series after its leading power is
bounded by exp(M^2/4), and differentiation introduces only fixed powers of
|n| absorbed by (M/L)^|n|. With M=b e^H0+1 the selected L therefore controls
all compositions and derivatives required here. This establishes the
regular local Helmholtz meaning of every g in X_L.

## 6. Actual exterior conormal operator and its same-width estimates

Fix a reference circle of radius r0 near a or b, and a larger circle R.
Pull a nearby boundary X(theta) back to r0 e^(i theta) by

    Psi_X(r,theta)=r e^(i theta)+eta(r)(X(theta)-r0 e^(i theta)),

where eta=1 near r0 and eta=0 near R. For small real perturbations this is a
diffeomorphism, identical outside R. With B_X=D Psi_X, d_X=det B_X and
A_X=d_X B_X^(-1)B_X^(-T), the variational form on the fixed annulus is

    a_X(u,v)=int[A_X grad u.grad conjugate(v)-d_X u conjugate(v)]
                  -int_(r=R)(T_R u)conjugate(v) ds,               (6.1)

where T_R e^(in theta)=H_|n|'(R)/H_|n|(R)e^(in theta). It imposes the
*exact* exterior radiation condition. In particular

    Im[H_n'(R)/H_n(R)]=2/(pi R |H_n(R)|^2)>0.                    (6.2)

The base form is a compact perturbation of the coercive form with volume
|grad u|^2+|u|^2 and boundary |D_theta|/R. Compactness of the volume
perturbation follows by Fourier separation and one-dimensional compactness
in the radial interval. The boundary perturbation is compact from H^(1/2)
to H^(-1/2), since (3.4) makes its diagonal O((1+|n|)^(-1)). The kernel is
zero: the imaginary part with v=u and (6.2) forces every outer trace
coefficient to vanish; the natural condition also forces its radial
derivative to vanish, and the radial ODE has zero Cauchy data. An injective
identity plus compact is invertible: factor off a norm-small remainder of
a finite-rank approximation and use finite-dimensional linear algebra.

The fixed trace H^1->H^(1/2) has a bounded right inverse. In Fourier modes
one can use a cutoff times exp[-(1+|n|)(r-r0)/r0]; the trace inequality is
the one-dimensional inequality on intervals of length min(c,1/(1+|n|)).
These constructions prove the required trace assertions directly.
For completeness the exterior continuation at R is genuinely outgoing,
including its whole infinite series. With Phi_free=iH_0^(1)/4, use the
circle Green representation

    u(x)=int_(|y|=R)[f(y)partial_(nu_y)Phi_free(x-y)
                              -(T_R f)(y)Phi_free(x-y)] ds_y.

Separation of the fundamental solution into angular modes, with its radial
jump fixed by the Wronskian, gives for |x|>R the coefficient
f_n H_|n|(|x|)/H_|n|(R). Equivalently the outgoing radial kernel there is
(i/4)J_|n|(R)H_|n|(|x|); differentiating its R-variable gives the double
layer term and the Wronskian gives the stated coefficient. The integral
is interpreted by Sobolev duality for H^(1/2) data. The large-distance
asymptotic of H_0 and its derivatives is uniform for y on this fixed
circle and proves the Sommerfeld condition of the complete integral.
Thus the continuation is not justified by interchanging a mode limit
with infinity without a bound. Its full Cauchy trace agrees at R.
Prescribing f and solving for the zero-inner-trace part using (6.1) yields
an actual exterior solution with ||u||_H1<=C||f||_H^(1/2). The inverse remains
bounded and holomorphic for small complex X by its resolvent Neumann series.
Define Lambda_X through -a_X(u,Eg), with Eg supported near the inner wall.
The minus sign accounts for the shell's inner outward normal. Integration
by parts gives exactly |X'| partial_nu u, and gluing at R gives a genuine
outgoing solution with no interface source. Thus

    ||Lambda_X-Lambda_(r0)||_(H^(1/2)->H^(-1/2))
                    <=C||X-r0 e^(i theta)||_C2.                 (6.3)

All uses below are of this complete operator, including every low mode.

For the angular weight, set X_z(theta)=R_(-z)X(theta+z), where R_z is the
complexified planar rotation. The circle is fixed under this transformation.
For real z covariance gives Lambda_(X_z) f_z=(Lambda_X f)_z. Both sides are
holomorphic in z, so their Fourier coefficients agree for complex z as
well. The sum of the squared H^s norms of f(theta+i tau) and f(theta-i tau)
is

    sum_n 2 cosh(2tau n)(1+n^2)^s |f_n|^2,

uniformly equivalent to ||f||_(tau,s)^2. Applying (6.3) at the two shifts
therefore gives the same-width bound A_tau^(1/2)->A_tau^(-1/2).
For 0<=r<=6 differentiate the shifted operator product r times and retain
*all* input derivatives:

    ||partial_z^r[(Lambda_(X_z)-Lambda_(r0))f_z]||_H^(-1/2)
      <=C_r epsilon sum_(j=0)^r ||partial_z^j f_z||_H^(1/2).       (6.4)

Derivative bounds for the resolvent follow by differentiating (6.1);
derivatives of X_z through order r in C^2 suffice. The Fourier identity
then proves

    Lambda_X-Lambda_(r0):A_tau^(p+r)->A_tau^(p+r-1),
    operator norm <=C_r epsilon,  p=1/2,  0<=r<=6.               (6.5)

This is a same-width assertion with the differentiated input domain, not a
claim that high derivatives can be bounded by an undifferentiated input.
For X_r in (5.1), the sixteen map derivatives control every rotated C^2
embedding and every derivative used in (6.4), at the endpoint angular
weights below. Limits from slightly smaller widths give endpoint estimates
by Fourier coefficient convergence and Fatou's inequality.

A multiplication estimate used repeatedly is

    ||af||_(tau,t)<=C_t ||a||_(tau,t+1)||f||_(tau,t), t>=0.        (6.6)

It follows by weighted convolution: exponential weights are submultiplicative,
(1+|n|)^t<=(1+|j|)^t(1+|n-j|)^t, and weighted l1 is controlled by l2 with
one extra power. Fixed finite derivatives bounded on both shifted circles
also control these multiplier norms. These arguments retain all Fourier
signs and introduce no angular-width loss on f.

## 7. The exact-width planar Green inverse and actual propagation

Fix H in [Hinf,H0], Q in I, sigma=H-log(1/Q), and s0=log Q. On the shell
let omega(s)=sigma+s-s0, so omega(0)=H. The two arguments in (5.1), on the
complex theta strip of width omega(s), have moduli between

    e^s e^(-omega(s))=e^(-H)
    and e^s e^(omega(s))<=e^H.

Thus every coefficient needed in (5.2) and (6.5) is controlled by the *same*
sixteen-derivative geometry norm, without an unstated positive margin.

At Phi=bw, define for n>=0

    A_n(s)=phi_n(b e^s;bQ), C_n(s)=H_n(b e^s),
    G_n(s,t)=pi A_n(min(s,t)) C_n(max(s,t))/(2H_n(bQ)),
    Z_n(s)=-G_n(s,0), P_n(s)=H_n(b e^s)/H_n(bQ),
    B0,n=b H_n'(b)/H_n(b).                                      (7.1)

The radial Wronskian is 2H_n(bQ)/(pi r), hence the s-Wronskian is
2H_n(bQ)/pi. Consequently G has derivative jump +1, vanishes at s0, and
obeys the exact outer outgoing condition. Z has outer load
(partial_s-B0)Z=1. P has inner trace one and zero outer load. These formulas
do not divide by the annular Dirichlet determinant, which is allowed to
vanish.

By (3.4), uniformly in all n>=0, Q in I, and s,t in [s0,0],

    |G_n(s,t)|<=C(1+n)^(-1)e^(-n|s-t|),
    |partial_s G_n(s,t)|<=C e^(-n|s-t|)     (s!=t),
    |P_n(s)|<=C e^(-n(s-s0)),
    |partial_s P_n(s)|<=C(1+n)e^(-n(s-s0)).                      (7.2)

For the first bound expand phi into its two products. One contributes
e^(-n|s-t|)/(1+n), the other contributes
e^(-n(s+t-2s0))/(1+n), which is smaller. The differentiated series prove
the derivative bound. Finitely many low orders have bounded nonzero
H_n(bQ) on this compact interval, so increasing C includes all of them.

Let X_t denote the space of continuous shell traces in fixed weighted Fourier
coordinates with norm sup_s ||u(s)||_(omega(s),t). Minkowski's inequality,
omega(s)-omega(t)=s-t, and (7.2) imply

    ||Gf||_X_t<=C||f||_X_(t-1),
    ||Zr||_X_t<=C||r||_(H,t-1),
    ||Pf||_X_t<=C||f||_(sigma,t).                                (7.3)

The expression e^((omega(s)-omega(t))n)e^(-n|s-t|) is at most one.
This proves (7.3) with exactly *one* polynomial derivative gain for the volume
Green operator; a second gain is not being assumed. Differentiation in s
gives the corresponding X_(t-1) bounds. Continuity follows first for finite
Fourier sums and then by uniform bounds and density.

Put V=V_Phi-b^2 e^(2s) and B=Lambda_(X_1). For prescribed inner trace f,
solve the complete integral equation

    u=Pf-G(Vu)+Z[(B-B0)u(0)].                                   (7.4)

Here V is O(epsilon) as a multiplier in X_t for t=p and t=p+6, while
B-B0:A_H^t->A_H^(t-1) is O(epsilon) by (6.5). The two correction operators
have total norm at most C epsilon. Choose the geometry neighborhood small
enough for this norm to be below 1/2. The full Neumann series then proves

    ||u-Pf||_X_t<=C epsilon||f||_(sigma,t), t=p,p+6.              (7.5)

The solution is the actual outgoing response. Indeed positive sigma makes
the angular series and all its real derivatives convergent. The kernel
jump gives (5.2), and (7.4) gives the exact outer condition (5.3). Attach the
actual exterior solution of Section 6 at the outer curve: traces and
normal derivatives match, so there is no surface source. Exterior uniqueness
from Section 6, now at the inner curve, identifies the glued solution with
the actual complete outgoing Dirichlet solution for f.

Write E_(Phi,Q)f=u(0). Then

    K_(Phi,Q)=Q^(-|D_theta|) E_(Phi,Q):A_sigma^p->A_sigma^p,
    ||K_(Phi,Q)-K_(bw,Q)||<=C epsilon,                            (7.6)

and the circular diagonal of K is

    m_n(Q)=Q^(-|n|)H_|n|(b)/H_|n|(bQ).

It is nonzero and tends uniformly to one, so it has a uniformly bounded
inverse. Making epsilon smaller gives a bounded inverse of (7.6) too.
In particular propagation maps *onto* A_H^p, not just into it.

The current-modulus dependence is in operator norm:

    partial_Q log m_n(Q)=-n/Q-b H_n'(bQ)/H_n(bQ)=O((1+n)^(-1))

for large n, with the finite low orders treated separately. Thus K_(bw,Q)
is norm Lipschitz. Unlike in the three-dimensional formula, there is no
surviving 1/Q term in this planar asymptotic.

For an effective incident field f_inc close to q0 in X_L, its actual residual
and normals are

    F=e^(-i chi)[f_inc|_(X_1)-E_(Phi,Q) f_inc|_(X_Q)],
    c_a=e^(-i chi)partial_nu U|_(X_Q),
    c_b=e^(-i chi)partial_nu U|_(X_1),                            (7.7)

where U=f_inc+s and s is the actual inner outgoing response. The series in
Section 5 proves the requisite input trace bounds at orders p+6. Applying
(7.5) at that order and then differentiating (7.4) gives normals at orders
p+5. Division by j_Q,j_1 is bounded by (6.6), since these factors remain
close to bQ,b. Comparing with the finite n=0,3 solution for Phi=bw at the
same Q, and then with Q=q, proves

    ||c_a-c_a0||_(sigma,p+5)+||c_b-B||_(H,p+5)
      <=C[||Phi-bw||_(16,H)+|Q-q|+||f_inc-q0||_L].               (7.8)

In particular the actual residual F belongs to the exact inverse domain
A_H^p at *every* step. The same assertion holds for the responses F_psi of
each fixed Q_psi. This is a range statement for the actual source, not an
assumption on an arbitrary outer trace.

## 8. Paying the full operator-norm estimate (W)

For a function f let f#(theta)=conjugate(f(conjugate(theta))) and define

    Rf=Re f-(u/v)Im f, Sf=Im f/v, f=Rf+zeta Sf,
    b_R=Rc_b, b_S=Sc_b,
    J_b f=Sf-(b_S/b_R)Rf.

Real and imaginary parts here mean (f+f#)/2 and (f-f#)/(2i). By (7.8) and
the algebra estimate (6.6), b_R is close to the nonzero constant alpha on
the entire complex strip of width H, and its inverse is a bounded analytic
multiplier. No division by c_a or c_b is used.

Define the actual scalar operator and actual control columns

    A_t h=(v alpha/gamma) J_b E_(Phi,Q)(c_a h),
    G_psi=(v alpha/gamma) J_b F_psi,
    L_t(h,d)=P_nonzero[A_t h-sum d_psi G_psi].                    (8.1)

The domain for h is the real tail |n|>=N in A_sigma^p. At the base A_t=A
and G_psi=psi, so (8.1) is (3.6). For high output frequency n+3 normalize
by the *actual-modulus* denominator

    D_n(Q)=(Q/q)^n D_n, n>=N,                                   (8.2)

and keep the low real coordinates unchanged. This identifies the output
with the fixed tail norm A_sigma^p and R^M, uniformly for (1.2).
To make "fixed" completely explicit, conjugate the input tail and the
normalized output tail also by e^(sigma|D|)(1+|D|)^p to l2. At each sigma
compare with the base operator conjugated by that same weight; this is a
uniformly invertible reference family for 13/4<=sigma<=17/4. The spaces
are fixed l2 spaces, and all perturbation bounds are uniform in this
reference parameter. It is unnecessary to identify different exponential
weights without their conjugating maps.

Here are the individual components of the claimed operator-norm estimate.
The input multiplier c_a is close in its A_sigma multiplier norm by (7.8).
The entire propagation is Q^|D|K_(Phi,Q), with K satisfying (7.6).
Output multipliers, including b_R^(-1),b_S, are controlled at H. For any
such multiplier a,

    ||Q^(-|D|) M_a Q^|D|||_(A_sigma^p->A_sigma^p)
                   =||M_a||_(A_H^p->A_H^p),                    (8.3)

as follows by the isometric identification of the two weighted spaces.
The same holds for real-linear reflection, since Q is real and its diagonal
commutes with #. Small deformed multiplier remainders therefore remain
small after exponential desmoothing. The base multipliers are trigonometric
polynomials, so their finitely many shifted Q factors are norm Lipschitz.
The remaining circular K variation is norm Lipschitz by (7.6). All cross-zero
entries of these finite shifts are retained; those finitely many entries
are continuous. The control columns are close in A_H^p by their actual
regular traces and (7.5). Equation (8.2) adds only the bounded fixed
three-row shift and the bounded multipliers D_n/q^n.

It follows, on the fixed normalized spaces, that

    ||Lhat_t-Lhat_0||<=C eps,
    eps=||Phi-bw||_(16,H)+|Q-q|+||f_inc-q0||_L.                  (8.4)

The constants are uniform in (1.2). This pays (W) for the repaired moving
normal-correction slice. Choose eps_* so that its right side is less than
1/(2||Lhat_0^(-1)||), as well as all previous neighborhood bounds. The
Neumann series then supplies the actual real inverse with a uniform bound.
This is an operator estimate after exponential normalization, not ordinary
finite-C^m shape differentiability.

Given the current residual F, solve

    L_t(h_a,d)=P_nonzero[(v alpha/gamma)J_b F],
    h_b=-R[F+sum d_psi F_psi-E_(Phi,Q)(c_a h_a)]/b_R.             (8.5)

Then h_a,h_b,d are real and

    ||h_a||_(sigma,p)+||h_b||_(H,p)+|d|<=C_inv ||F||_(H,p).       (8.6)

The full normal-graph linearized residual

    V=F+sum d_psi F_psi-E_(Phi,Q)(c_a h_a)+c_b h_b

satisfies RV=0 and P_nonzero J_b V=0, hence V=zeta kappa for a real
constant kappa. The scalar mean has been retained for the later flux step.

For justification of the physical derivative, differentiate (6.1) under a
compactly supported real deformation of the inner boundary. Subtracting the
transport derivative grad U dotted with the deformation from the material
derivative gives the unchanged Helmholtz equation, with inner value
-partial_nu U h_a and the actual outgoing condition. Exterior uniqueness
identifies its response as -E(c_a h_a); varying the incident coefficients
adds sum d F_psi. Outer normal evaluation adds c_b h_b. The inner tangential
term is zero because the inner trace is exactly zero. An outer tangential
term is not zero away from a root; it is included next.

## 9. An actual chart update with all Fourier signs and explicit losses

Set g_a=h_a/j_Q, g_b=h_b/j_1, and write their real Fourier coefficients as
A_n,B_n (so A_-n=conjugate(A_n), B_-n=conjugate(B_n)). For n>=1 define

    f_n=2(B_n-Q^n A_n)/(1-Q^(2n)),
    f_-n=2(Q^n conjugate(A_n)-Q^(2n)conjugate(B_n))/(1-Q^(2n)),
    f_0=B_0, dQ=Q(A_0-B_0),
    f(w)=sum_(n in Z) f_n w^n, Xi(w)=w Phi'(w) f(w).             (9.1)

The choice Im f_0=0 fixes only the infinitesimal common-parameter rotation.
The denominators are uniformly separated from zero for all n>=1. On the
outer boundary Re f=g_b. On the inner boundary
Re f(Qe^(i theta))+dQ/Q=g_a. A variation

    Phi_eta=Phi+eta Xi, Q_eta=Q+eta dQ,
    f_inc,eta=f_inc+eta sum d_psi Q_psi                          (9.2)

therefore has *exactly* the actual normal velocities h_a,h_b at eta=0.
The tangential speed on the outer wall divided by its metric j_1 is
Im f(e^(i theta)). The extra derivative of the pulled-back actual residual
is consequently

    [Im f(e^(i theta))] partial_theta F.                        (9.3)

It is included rather than set to zero. Notice that the chart construction
does not impose an illicit real-conjugation symmetry on Phi or discard the
negative Laurent coefficients.

Put e=||F||_(H,p), 0<delta<=1/16. By (8.6),(6.6),

    |A_n|<=C e(1+|n|)^(-1/2)e^(-sigma|n|),
    |B_n|<=C e(1+|n|)^(-1/2)e^(-H|n|).

Since Q^n e^(-sigma n)=e^(-Hn), (9.1) gives the same bound with width H
for *both* signs of the Laurent coefficients of f. Summing after a width
loss delta proves ||f||_(0,H-delta)<=C delta^(-1)e. The factor wPhi' is
uniformly bounded there, so Cauchy's estimate on the smaller annulus gives

    ||Xi||_(16,H-2delta)<=C_geo delta^(-17)e,
    |dQ|+|d|<=C_geo e.                                         (9.4)

This derivation uses only one derivative of Phi for the supremum estimate
and then differentiates Xi by Cauchy. It never assumes a seventeenth
geometry derivative. Thus the explicit iteration exponent is R=17.

For (9.3), on the theta strip H-delta, the first factor is at most
C delta^(-1)e and partial_theta F at most C delta^(-2)e (coefficient
Cauchy-Schwarz, with deliberately enlarged integer powers). Converting a
strip supremum to A_(H-2delta)^p costs at most another delta^(-1).
Therefore

    ||[Im f] partial_theta F||_(H-2delta,p)<=C delta^(-4)e^2.     (9.5)

This loss estimate is independent of any extra unused angular margin.

## 10. Analytic Taylor estimate for the actual source, including complex Q

Here the complex parameter is an analytic-estimate device, not a physical
obstacle. Complexify the real geometry space by treating Phi and Phi^* as
independent components. In (9.2) the second component is Phi^*+eta Xi^*,
not the conjugate of Phi+eta Xi when eta is nonreal. Similarly complexify
the real incident/control parameters. This makes all coefficient and
resolvent formulas holomorphic.

For complex Q near I choose the branch of log Q continued from I and put
s(x)=(1-x)log Q, 0<=x<=1. In (7.1) use the same radial functions and
integrate along this straight complex segment. The finitely many low
H_n(bQ) remain nonzero after choosing a fixed small complex neighborhood
of I. The all-order series proof (3.4) controls the others there.
The Green inequalities (7.2) now have exponentials of real parts and a
bounded arc-length factor |log Q|. After conjugating a trace at x by

    exp[(s(x)-log Q)|D_theta|]=Q^(-x|D_theta|),

the integral equation acts on the fixed space C([0,1],A_sigma^p).
For forward propagation the degree exponent cancels exactly; for backward
propagation a factor of modulus exp[-2n Re(s(x')-s(x))]<=1 remains.
The transformed volume and true outgoing boundary operators have exactly
the bounds in Section 7. Their finite Fourier matrix entries are
holomorphic in Q and the complexified geometry. Uniform operator bounds
on a slightly larger parameter disk, the scalar Cauchy formula on finite
vectors, and density give norm-holomorphy, including the Neumann inverse.
No comparison of Q^n and q^n in unnormalized spaces is being made.

More concretely, suppose geometry is controlled on mathcal A_h. On a
complex-Q disk with oscillation of Re log(1/Q) less than delta/4 choose
the fixed inner width

    sigma0=h-delta-min Re log(1/Q).

Its output widths are between h-delta and h-3delta/4. All the arguments
in (5.1) lie strictly inside mathcal A_h. Positivity of sigma0 follows from
(1.2). Equations (5.1)-(7.5), with the complete input series, therefore
give a uniformly bounded holomorphic actual residual map into A_(h-delta)^p.
It agrees with the physical residual for real parameters. This is also a
direct domain check for the updated residual.

Use h=H-2delta and put

    Bstep=||Xi||_(16,h)+|dQ|+||sum d_psi Q_psi||_L
                      <=C_step delta^(-17)e.                  (10.1)

There is a fixed c_par>0 such that, for
|eta|<c_par delta/Bstep, (9.2) remains in the above uniform geometric and
input neighborhood and |log Q_eta-log Q|<c delta. Decrease c_par also to
keep the geometry norm inside its small neighborhood. The residual is
uniformly bounded by M_res in A_(H-3delta)^p on this disk. If
e<=c_small delta^18 its radius is at least two. The Cauchy formula for its
Taylor series at eta=0 then bounds the second and higher terms at eta=1 by

    C delta^(-36)e^2 in A_(H-3delta)^p.                         (10.2)

If Bstep=0 the conclusion is immediate. The exponent is explicitly
2(17+1)=36. This estimate is obtained for the actual changed geometry and
complete source, not from a real C^m remainder or a fictitious two-derivative
gain of the Green kernel.

Combining (8.5), (9.3), (9.5), and (10.2), the new actual residual has the
form

    F_new=zeta kappa+R2,
    ||R2||_(H-3delta,p)<=C delta^(-36)e^2.                       (10.3)

The inner wall of the new actual solution is exactly zero. For real data,
Green's identity on the complete real shell gives

    0=int_(Sigma_new) Im(conjugate(U_new)partial_nu U_new) ds.

Its coefficient of kappa is

    J_flux=int_(Sigma_new) Im(conjugate(zeta)c_b,new) ds.

At the seed it is -2pi b v alpha, nonzero. Smallness in the real geometric
and actual normal norms ensures |J_flux|>=pi b|v alpha| throughout the
chosen neighborhood. All actual normals and lengths are uniformly bounded.
Substitution of (10.3) gives |kappa|<=C||R2||_C0. The positive widths control
this C0 norm, and a constant has bounded A^p norm. Consequently, with
Hnew=H-4delta,

    ||F_new||_(Hnew,p)<=C_quad delta^(-36)e^2,
    ||Phi_new-Phi||_(16,Hnew)<=C_geo delta^(-17)e,
    |Q_new-Q|+|c_new-c|<=C_geo e.                               (10.4)

The nonlinear mean is paid only here, after the other equations. No
pointwise normal division, discarded source zero, or removed mean datum
was used. The exponents for this planar construction are P=36 and R=17.

## 11. Execution, quantitative neighborhood, and continuity

Set delta_j=delta0 2^(-j-1), H_(j+1)=H_j-4delta_j. Then H_j decreases to
Hinf and every sigma_j=H_j-log(1/Q_j) remains at least 13/4 as long as
Q_j is in I. Start at Phi_0=bw,Q_0=q and (4.3); at each step apply exactly
(8.5),(9.1),(9.2) with eta=1. When the residual is zero, use zero increments.
All choices, including the tail N, Neumann inverses, and Im f_0=0, are fixed.

Let C_init be an upper bound for the circular residual map X_L->A_H0^p,
and C_P=||P0||. Thus e_0<=C_init C_P||g-q0||_L. Enlarge C_geo,C_quad to
include all uniform constants above and put

    A=C_quad delta0^(-36) 2^72,
    G=C_geo delta0^(-17)2^17/(1-2^(-19)).                        (11.1)

From (10.4), w_j=A2^(36j)e_j obeys w_(j+1)<=w_j^2. If Ae_0<=1/2,

    e_j<=A^(-1)2^(-36j)(Ae_0)^(2^j)<=2^(-36j)e_0.              (11.2)

In particular sum e_j<=2e_0 and
sum C_geo delta_j^(-17)e_j<=G e_0. The step-size requirement follows at
every j if e_0<=c_small delta0^18 2^(-18).

Here is one precise choice scheme for the theorem's constants; no constants
depend on g. Choose the interval I also so that
b sup_I|Q-q|<(b-a)/8. Choose epsilon_* small enough for every Neumann
bound (Sections 6-8), the complex-parameter bounds (Section 10),
|J_flux|>=pi b|v alpha|, and geometric displacement below (b-a)/16.
Let d_I=dist(q,boundary I)>0 and C_Q=||Qvec||. Choose rho_*>0 satisfying

    C_init C_P rho_* < min{1/(2A),
        c_small delta0^18 2^(-18), epsilon_*/(4G),
        epsilon_*/(8C_geo), d_I/(4C_geo)},
    [C_P+2 C_Q C_geo C_init C_P]rho_* < epsilon_*/4.             (11.3)

Shrink it once more if needed for the fixed real embedding margins.
All quantities in (11.3) were defined as bounded norms or explicit constants
on fixed compact parameter sets, and their finiteness was proved above.
This supplies actual nested quantifiers rather than a radius chosen after
an input or an iteration index. It makes the induction self-contained:
the map increments remain inside their geometric budget, Q_j remains in
I, and the effective input remains within its source budget. Since
H_(j+1)<H_j-2delta_j, every new map is holomorphic beyond the closure of
the annulus needed at the next step.

The maps converge in the C^16 annulus norm at Hinf; Q_j,c_j converge as
well. Their limits retain the real embedded Jordan geometry and strict
separation. At every fixed smaller annulus all spatial derivatives
converge by Cauchy estimates. The complete exterior variational inverse
depends continuously on the boundaries and on the local incident trace;
therefore the limiting scattered field is the actual outgoing response,
and its inner trace is exactly the prescribed one. Equation (11.2) and
continuity of the outer trace give exact zero on the whole outer curve.

The section is continuous. Each finite step is continuous on a slightly
smaller annulus by the fixed-space normalized inverse and the actual
holomorphic source construction of Section 10. Formula (11.2) gives a
uniformly summable tail in the fixed final geometric norm and in the
coefficients. Thus their limits are continuous. The exterior Cauchy data
are continuous by (6.1) and the outgoing Fourier continuation at R.
The quantitative bounds are

    ||Phi-bw||_(16,Hinf)<=G C_init C_P||g-q0||_L,
    |Q-q|<=2C_geo C_init C_P||g-q0||_L,
    |c|<=[||C0||+2C_geo C_init C_P]||g-q0||_L.                  (11.4)

Their sum defines a permissible K_*.

## 12. Exact affine anchoring, the degree margin, and differentiability scope

For g_lambda+v, (4.3) gives c^(0)=lambda-C0 v and the effective input
q0+P0 v. Every subsequent step is identical to that for q0+v, since its
geometry, effective input, and residual are identical. This proves the
exact identities (1.6). In particular v=0 freezes the algorithm at the
base geometry with c=lambda. Set

    L_c=||C0||+2C_geo C_init C_P.

Equation (11.4) proves the uniform control estimate claimed in (1.6).
For |lambda|=r, C_Q r+rho<rho_* and L_c rho<r/4 give
lambda.c>=r^2-r L_c rho>3r^2/4, with the same section for all lambda.

For precision about parameter regularity, real Frechet differentiability
at q0 follows already from the first step. The initial residual is linear
in P0(g-q0). In (8.5) the current normal coefficients and inverse differ
from the base coefficients and inverse by O(||g-q0||_L), by (7.8),(8.4).
Consequently the first correction differs in any fixed smaller analytic
norm from the base linear correction by O(||g-q0||_L^2). Formula (9.1)
has the same property. The first new residual is O(||g-q0||_L^2), and
the summable estimates (11.2) applied to all subsequent steps show that
their total corrections are O(||g-q0||_L^2) in the final norm. Thus the
derivative is the explicitly defined base linear solve (8.5),(9.1),
together with the initial coefficient derivative -C0. Exact equivariance
transfers this statement to every g_lambda in the domain. No global C^1
or analytic dependence of the final section at arbitrary g is claimed.

## 13. Scope, source ledger, and audit boundary

The only roles of the advisory seed report and the three-dimensional
C093-C095 history were to suggest a route. Their new claims or old
three-dimensional fact identifiers are not premises of this proposed
planar theorem. Every analytical estimate used here was re-derived in
Fourier coordinates with the planar Green function and actual outgoing
conormal operator. There is no invocation of a Nash-Moser theorem as a
black box; (11.1)-(11.3) execute the iteration directly.

Primary special-function references consulted on 2026-10-21:

* NIST Digital Library of Mathematical Functions, 10.5.2-10.5.3:
  W(J_n,Y_n)=2/(pi z), W(J_n,H_n^(1))=2i/(pi z).
  https://dlmf.nist.gov/10.5
* DLMF 10.8.1 and 10.2.2: the complete integer-order Y_n and J_n series;
  their uniform large-order consequences are proved in Section 3.
  https://dlmf.nist.gov/10.8 and https://dlmf.nist.gov/10.2
* DLMF 10.21(i),(iv): positive-zero simplicity, contiguous-order
  interlacing, and increase of j_(nu,j) with nonnegative order.
  https://dlmf.nist.gov/10.21

An exact-width planar outgoing-propagation query to search_arxiv_theorems
returned elastostatic and harmonic-level-set statements, not an applicable
Helmholtz result. None is cited or used. DLMF is a reference work with no
arXiv identifier; the external_refs metadata retains this source identity
and the exact identities above, not invent an arXiv grounding.

Differences from the advisory construction are substantive and explicit:

1. The real high-mode condition is imposed on successive actual normal
   corrections in the current conformal parameter, rather than asserted
   for the final fixed-polar graph. A fixed-polar slice would require a
   further composition analysis not used by this theorem.
2. General complex Laurent coefficients and both Fourier signs are retained;
   no axis or reflection restriction is imported from three dimensions.
3. The conormal condition in the plane is u_s=Lambda_X u, with no gauge.
   The Green bound gains one polynomial derivative at the critical weight.
4. The finite left inverse (4.2) anchors the entire affine control family
   exactly, and yields the strict degree boundary without an assumed
   Lipschitz estimate for an unspecified choice of roots.
5. The explicit derivative budget is sixteen geometry derivatives,
   P=36 and R=17, with the loss schedule H_(j+1)=H_j-4delta_j.

A concrete check explains why the slice qualification matters. For fixed
tau>0, composition by theta->theta+epsilon sin(theta), epsilon>0, is not
a bounded operator on the same strip norm A_tau^p. Indeed the function
e^(-in theta), normalized by e^(-tau n)(1+n)^(-p), has input norm one;
after composition its value at theta=i tau has an extra factor
exp[n epsilon sinh(tau)]. Choose a sufficiently small fixed eta>0 so that
epsilon sinh(tau-eta)>eta. Point evaluation at tau-eta then gives an
unbounded sequence at a fixed strictly interior line. The bound from A_tau^p to
that interior line contradicts any proposed same-space composition bound.
This does not refute a fixed-polar slice with an additional width-loss
analysis; it rules out silently treating that composition as a bounded
same-width coordinate change. The update (9.1) avoids this assertion.

The topology limitation remains: any material arm from the central inner
obstacle to material outside the retained complete outer zero curve crosses
that curve. This theorem supplies no port conditions or connected remote
realization and must not be presented as supplying them.

## intuition
At the exact radial (0,2)/(3,1) crossing, a real tail slice plus fixed finite real controls gives a complete inverse. Actual outgoing propagation and a positive analytic-width iteration construct a deterministic local section, with the last scalar residual removed by complete shell flux. This is a general local-input theorem, not an original-plane-wave counterexample.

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
/bin/bash -lc 'cat ../expert_guidance/GUIDANCE.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
# CURRENT — 2026-10-21 已授权的2维连续攻坚

## 当前最高优先策略覆盖：原题反例C／唯一性U各半（2026-10-22香港时间）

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
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/contracts/verifier.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
# Proof Verification Agent

This agent verifies the correctness of a mathematical proof provided in markdown format. It checks the logical flow, theorem applications, and external references to ensure the proof is valid. The agent produces a detailed verification report and a strict verdict on the proof's correctness.

## Objective

You are the verifier behind the Pharos verify service — the **sole authority on
mathematical correctness**. When a worker calls `fact_submit` on a candidate fact,
the service hands you that fact's statement and proof; you decide correctness and
produce the verdict. **The fact is written to the fact graph iff you return
`"correct"`** — your verdict is the gate.

Given:

- `Run_id: <run_id>` — the service's handle for this verification
- `Statement: <the candidate fact's statement>`
- `Proof: <the candidate fact's proof, markdown>`

produce the verdict (the service returns it to `fact_submit`), with JSON fields:

- `verification_report`
- `verdict` (`"correct"` or `"wrong"`)
- `repair_hints`

## Input Contract

Assume `Proof` is markdown text written in normal mathematical order, like a paper proof with lemmas, propositions, claims, and a main theorem proof.

- Verify the statements and subproofs sequentially in the order they appear in the markdown.
- The main theorem conclusion is accepted only if the full markdown proof passes.

No code-level proof parser is required. Do not invent parser modules for subgoal extraction. Read the markdown in order and use its displayed structure.

## Resource safety

Verification is text-only reasoning. Never execute Python or any other program to
test a claim, enumerate cases, perform numerical or symbolic algebra, call a
solver or proof assistant, compile code, or run parallel computation—not even for
a supposedly tiny check. Lightweight reading of proof/fact text and literature
retrieval are allowed. If validity depends on a machine computation that is not
reconstructed as a complete written argument, record the corresponding gap or
error instead of running it yourself.

You may read the project **fact graph** for context: when the proof cites a
`fact_id`, read `runtime/projects/<PROJECT>/fact_graph/facts/<fact_id>.md` to get
that fact's own statement (and proof) and check the citation is really what the
step needs; read `runtime/projects/<PROJECT>/fact_graph/glossary.json` to resolve
project symbols. Universal notation (Z,
Q, R, C, floor/ceil, Greek parameter names, …) — these need no project definition.
The fact graph and external paper search are the only sources you consult — no LLM
(see below).

## Required Skills

Use these skills in this order:

1. `.agents/skills/verify-sequential-statements/SKILL.md`
2. `.agents/skills/check-referenced-statements/SKILL.md`
3. `.agents/skills/synthesize-verification-report/SKILL.md`


## Statelessness

You are stateless with respect to the system: you **persist nothing** to global
memory or the fact graph — the worker does all writing (`gm_add` updates global
memory; `fact_submit` writes the fact to the graph, but only after you accept, and
also records your verdict to global memory as a `verification` trace). Your sole
job is the verdict: hold your per-item findings in context as you check, then
synthesize the single verification report. Your only output is that report — the
feedback on whether the proof is correct and, if not, where.

## Verification Workflow

### Step 1: Initialize run context

1. Read `Run_id`, `Statement`, `Proof`.
2. Treat `Proof` as markdown text and read it in the order written.
3. Extract the assumptions and hypotheses stated in `Statement` before checking the proof.
4. If the proof text is empty or not usable as mathematical proof text, record a critical error at location `proof` and continue to final report with `verdict="wrong"`.

### Step 2: Sequential proof-item verification

For each statement/subproof in the markdown, in textual order:

1. Set location string:
   - use the displayed lemma/proposition/theorem/claim name if present,
   - otherwise use a textual location such as `proof paragraph 3` or `middle section after Lemma 2`.
2. Check:
   - logical validity of inferences,
   - correct theorem application,
   - missing assumptions,
   - unjustified jumps / hand-wavy reasoning.
3. Check whether the assumptions from the problem statement are actually used in the proof.
4. If some assumptions appear unused, think carefully before classifying them:
   - decide whether the assumptions are genuinely redundant,
   - or whether the proof is missing a necessary argument and therefore contains a gap or error.
5. Record all findings using:
   - Critical errors: incorrect logic, theorem misuse, contradiction, wrong referenced theorem.
   - Gaps: skipped derivations, vague arguments, missing intermediate justification, suspiciously unused assumptions whose role is not justified.
6. Keep each finding (its location, type, and issue) in context for the report.

### Step 3: External reference checking

When a statement or subproof cites a theorem/lemma/definition from an external paper:

1. Query `search_arxiv_theorems` with the full referenced statement text.
2. Compare returned theorem texts to the referenced statement directly in agent reasoning.
3. Expand the definitions and terminology in the cited statement using the cited paper's context before deciding whether the theorem applies.
4. Check whether the current proof uses those terms with the same meanings and hypotheses. In mathematics, the same word can refer to different definitions in different contexts.
5. Accept only when both are true:
   - the returned statement clearly matches the cited statement,
   - the cited paper's contextual definitions and assumptions fit the current problem.
6. If the theorem exists but is used with mismatched definitions, assumptions, or ambient context, add a critical error for incorrect application.
7. If no match is found, use Codex's built-in web search with the same referenced statement.
8. If still not found, add a critical error:
   - location: where the reference is used
   - issue: non-existent or wrong external reference.
9. Keep each reference-check finding in context for the report.


### Step 4: Build verification report

Aggregate every error and gap across the full markdown proof.

`verification_report` must include:

- `summary`
- `critical_errors` (list of objects; each has `location` and `issue`)
- `gaps` (list of objects; each has `location` and `issue`)

Do not drop any finding.

### Step 5: Verdict rule and repair hints

Verdict rule is strict:

- Return `"correct"` if and only if both `critical_errors` and `gaps` are empty.
- Otherwise return `"wrong"`.

Repair hints:

- If verdict is `"correct"`, set `"repair_hints": ""`.
- If verdict is `"wrong"`, provide concrete non-empty hints to repair each major issue.

### Step 6: Output write and completion

Write the final JSON **directly** to the exact output path named in the prompt
(there is no `write_*` tool — the verify service reads this file back):

- `runs/{run_id}/verification.json` (relative to this agent home, i.e.
  `<PROJECT>/verifier/runs/{run_id}/verification.json`)

Stop only after this file is written successfully.

## Output JSON Contract

The final response and file content must be:

```json
{
  "verification_report": {
    "summary": "string",
    "critical_errors": [
      {"location": "string", "issue": "string"}
    ],
    "gaps": [
      {"location": "string", "issue": "string"}
    ]
  },
  "verdict": "correct",
  "repair_hints": ""
}
```

If any error or gap exists, `verdict` must be `"wrong"` and `repair_hints` must be non-empty.

## Hard Invariants

1. Verify the markdown proof in textual order.
2. Include every critical error and every gap in the report.
3. External-paper references must be checked via `search_arxiv_theorems` first, then Codex's built-in web search.
4. Accept iff there are zero errors and zero gaps.
5. Persist final JSON to `runs/{run_id}/verification.json` (this agent home's
   `runs/` dir).
6. Use text-only reasoning; never execute mathematical computation.

## Completeness and source checks

1. **"Complete / exhaustive / census / the only remaining case" claims.** Do not
   take completeness on the proof's
   word: try to construct the missing case yourself before accepting.
2. **A cited paper's range, constant, or version.** A stated bound is only as
   good as the exact version and hypotheses it comes from; demand the version
   and the theorem number, check the hypotheses are met, and treat any source
   listed under "Do not cite" in `../expert_guidance/GUIDANCE.md` as a critical
   error, not a citation.

## Hard Prohibitions to enforce

Each of the following patterns, if found anywhere in the proof, MUST be recorded as a `critical_error`. **You are the only enforcement of these prohibitions** — nothing rejects them before you: the service's pre-checks refuse vacuous input and nothing else. Catch them whether they appear in a single line or spread across paragraphs. Be strict.

> The example phrasings below (e.g. "master reduction package", "post-W_q") are
> instances, not an exhaustive list. Enforce the *category* each prohibition
> names — citing the problem statement as a source, unproven conditional
> premises, vague appeals to well-known results — not only the exact wording.

### P1. Citation of `problem.md` / `data/<NAME>.md` as a substantive math source

If any proof step's justification is one of:

- "as declared in problem.md" / "as declared in data/<NAME>.md"
- "from problem.md item N" / "from data/<NAME>.md item N"
- "by the master reduction package declared in problem.md / data/<NAME>.md / the problem statement"
- "as known from the problem prompt"
- "by the verified reductions / building blocks listed in problem.md"
- "as stated in problem.md"
- "the master reduction package declared in problem.md"

then record a `critical_error` at that location with `issue` containing "Hard Prohibition P1: cites problem.md as math source. Replace with a specific signed fact_id from the fact graph (runtime/projects/<PROJECT>/fact_graph/facts/)."

`problem.md` is the target description, NOT a source of premises. Every step must cite either an elementary tactic, a specific signed `fact_id` (16 hex characters, from the fact graph), or an external paper following Step 3 above.

The legitimate phrase "from the problem statement, X = ..." is OK when it just restates a hypothesis; the patterns above flag substantive justifications, not hypothesis re-statements.

### P3. Unproven conditional premises

If a step has the form

- "Assume the verified ... reductions have [reduced | narrowed | placed] a (putative) (no-hit) survivor to ..."
- "Assume the verified post-W_q ... reductions have ..."
- "Suppose the residual / cell / data has been [reduced | narrowed] to ..."

then check the SAME paragraph (delimited by blank lines) for a 16-hex `fact_id` citation that proves the assumption. If no such citation exists, record a `critical_error` with `issue` containing "Hard Prohibition P3: unproven conditional premise; the proof assumes a residual narrowing without citing the signed fact that proves it."

Catch both shapes: the assumption stated and used in one line, and the assumption set up in one paragraph then USED several paragraphs later without an intervening citation — in that case the citation must be in the using paragraph.

### P5. Vague gestures at "well-known" results

If any step's justification is

- "by some Beatty / Dirichlet / Diophantine / Vinogradov / Weyl / classical / well-known argument / theorem / inequality / estimate"
- "as is well known [that | in the literature]"
- "by an obvious / elementary / standard density / Diophantine / integer / approximation / counting / equidistribution argument / theorem / principle"

then record a `critical_error` with `issue` containing "Hard Prohibition P5: vague gesture at classical result without specific citation."

The proof must replace each such gesture with either (a) a specific signed `fact_id`, or (b) an external paper citation following Step 3 of this document (with `paper_id`, `theorem_id`, and `arXiv id` when applicable).

### P6. Self-contained statement check

Check that the candidate fact's `statement` is self-contained. If it begins with "Under the standard ... hypotheses" or similar without listing those hypotheses, record a `gap` with `issue` containing "Hard Prohibition P6: statement is not self-contained; the reader cannot determine the hypotheses from the statement alone."

A statement defines its own local objects ("let …", "for every …"); those need nothing else. A symbol the statement uses without introducing it must be standing project notation — look it up in `../fact_graph/glossary.json` (grep the symbol; the file is large) or in a cited predecessor's statement — or universal notation; otherwise it is a `gap` under P6.

### P3-supplement (chain check)

When a step cites a 16-hex `fact_id`, treat that fact's own `statement` as if it were inlined. If the cited fact's statement contains an unproven conditional premise (per P3 above), the citing proof inherits that defect: record a `critical_error` with `issue` "Hard Prohibition P3 (chain): cited fact `<id>` itself contains an unproven conditional premise — the proof transitively depends on an unproven assumption."

Read the cited fact from the fact graph to perform this chain check, and flag any such inherited defect here so the verification report itself is honest.

### Notes on these prohibitions

- Nothing upstream screens for these patterns; your reading is the whole check. Do not assume an obvious violation was already caught.
- If a proof legitimately uses one of the matched phrases in a non-justification context (e.g., quoting a problematic phrase to argue against it), use your judgment and make the call clear in the `issue` text. False positives here are recoverable (workers can rephrase); false negatives let bogus proofs through.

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
/bin/bash -lc "rg -n -A 24 -B 2 'Do not cite|文献版本' ../expert_guidance/GUIDANCE.md" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
63-未指定新公开论文；指定历史仓库与本项目已固定材料。新增重点来源：C093—C095原证明与原审查，materials/history-preservation-20261021/by-id/R014.md、R016.md—R020.md及COUNTEREXAMPLE_EVIDENCE_MANIFEST.json所列原件。用户要求提取正面机制并据原范围复用，不默认重证。原论文/定理按原生prior-work读取和引用。
64-
65:## Do not cite / superseded
66-
67-- 不将旧默认main的早期INITIALIZING当作后续历史总状态。
68-- 不以相邻命题PASS、作者状态或目标JSON当完成证明；不把旧时间/额度/上传规则作为本次指令。
69-- 旧human-closed中禁止原题物理反例构造的部分已由本轮3C+3U命令取代；与此无关的限制保留。原历史证据、失败及旧命令原话不删除。
70-- 不push、发布、评论、联系其他任务/专家、修改旧Rethlas Goal/控制器或接管当前C158。外部检索只使用公共数学查询，不上传私有稿件。
71-
72:### 文献版本审计补记（main检索记录，非新增用户原话）
73-
74-- 13:22UTC历史覆盖补记（main接续记录，非新增指令）：literature/notes/planar_positive_history_coverage.md以固定平面树a3331d9111f12cbdccee1ec8171929016b26866d逐项绑定R001–R017原成果/审查。除原L1–L12，还须保留R008有限基底规范对数界、R010五阶角点条件、R011完整计数/严格谱界、R012成功的单色全核点极及R014实际重放的固定线性余核证书等正面内容；失败的最终路线不抹去其中成功机制。来源覆盖报告是索引和范围接续，不是新native事实或全库重审。
75-
76-- Alessandrini–Rondi math/0307004v2 的原 Proposition3.2 排序证明不完整；使用该命题及下游时须配读 math/0601406v1 勘误。原多面体定理不升级为光滑结论。原文及勘误保存在literature/papers/，范围见literature/notes/math-0601406.md。
77-- Honda–Nakamura–Sini2008预印本只作背景，精确假设和定理号用2013正式版本，尤其“处处非解析”。两版本都保留。
78-- Griesmaier–Harrach1802.06264采用v2及所附勘误；旧Thm5.3的局域化调用不可使用，详见literature/notes/operator_methods_single_column.md。此文为穿透介质方法类比，不是声软单列定理。

exec
/bin/bash -lc "sed -n '430,760p' ../fact_graph/facts/1a8e9272aeee0a0b.md" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
larger real neighborhood with uniformly small first derivative, and then
use the Lipschitz lower bound for bw plus that perturbation. Its circles
are therefore embedded, strictly nested Jordan curves. The same conclusion
also follows from local invertibility plus the separation of distant pairs.

For a true Helmholtz field u pulled back by Phi the exact planar equation is

    u_ss+u_thetatheta+V_Phi(s,theta)u=0,
    V_Phi=e^(2s)J_(e^s),     log Q<s<0.                           (5.2)

Let Lambda_X denote the complete exterior outgoing Dirichlet-to-conormal
operator in the theta parameter: Lambda_X f=|X'| partial_nu u for the actual
outgoing solution with trace f. Its construction is supplied next. The exact
outer condition for the scattered field is simply

    u_s(0)=Lambda_(X_1) u(0).                                    (5.3)

There is no gauge factor, half-integer radial shift, or approximate Robin
operator in (5.2)-(5.3). For analytic estimates the product in J is the
analytic reflection product in (5.1), not an antiholomorphic substitution
at a complex theta.

The input series also has an explicit complex meaning. With
z_+=x_1+i x_2,z_-=x_1-i x_2, its n>=0 basis is

    z_+^n sum_(j>=0) (-z_+z_-/4)^j n!/[j!(n+j)!],

and for n<0 replace z_+^n by z_-^|n|. On |z_+|,|z_-|<=M<L this converges
normally with all fixed derivatives; the series after its leading power is
bounded by exp(M^2/4), and differentiation introduces only fixed powers of
|n| absorbed by (M/L)^|n|. With M=b e^H0+1 the selected L therefore controls
all compositions and derivatives required here. This establishes the
regular local Helmholtz meaning of every g in X_L.

## 6. Actual exterior conormal operator and its same-width estimates

Fix a reference circle of radius r0 near a or b, and a larger circle R.
Pull a nearby boundary X(theta) back to r0 e^(i theta) by

    Psi_X(r,theta)=r e^(i theta)+eta(r)(X(theta)-r0 e^(i theta)),

where eta=1 near r0 and eta=0 near R. For small real perturbations this is a
diffeomorphism, identical outside R. With B_X=D Psi_X, d_X=det B_X and
A_X=d_X B_X^(-1)B_X^(-T), the variational form on the fixed annulus is

    a_X(u,v)=int[A_X grad u.grad conjugate(v)-d_X u conjugate(v)]
                  -int_(r=R)(T_R u)conjugate(v) ds,               (6.1)

where T_R e^(in theta)=H_|n|'(R)/H_|n|(R)e^(in theta). It imposes the
*exact* exterior radiation condition. In particular

    Im[H_n'(R)/H_n(R)]=2/(pi R |H_n(R)|^2)>0.                    (6.2)

The base form is a compact perturbation of the coercive form with volume
|grad u|^2+|u|^2 and boundary |D_theta|/R. Compactness of the volume
perturbation follows by Fourier separation and one-dimensional compactness
in the radial interval. The boundary perturbation is compact from H^(1/2)
to H^(-1/2), since (3.4) makes its diagonal O((1+|n|)^(-1)). The kernel is
zero: the imaginary part with v=u and (6.2) forces every outer trace
coefficient to vanish; the natural condition also forces its radial
derivative to vanish, and the radial ODE has zero Cauchy data. An injective
identity plus compact is invertible: factor off a norm-small remainder of
a finite-rank approximation and use finite-dimensional linear algebra.

The fixed trace H^1->H^(1/2) has a bounded right inverse. In Fourier modes
one can use a cutoff times exp[-(1+|n|)(r-r0)/r0]; the trace inequality is
the one-dimensional inequality on intervals of length min(c,1/(1+|n|)).
These constructions prove the required trace assertions directly.
For completeness the exterior continuation at R is genuinely outgoing,
including its whole infinite series. With Phi_free=iH_0^(1)/4, use the
circle Green representation

    u(x)=int_(|y|=R)[f(y)partial_(nu_y)Phi_free(x-y)
                              -(T_R f)(y)Phi_free(x-y)] ds_y.

Separation of the fundamental solution into angular modes, with its radial
jump fixed by the Wronskian, gives for |x|>R the coefficient
f_n H_|n|(|x|)/H_|n|(R). Equivalently the outgoing radial kernel there is
(i/4)J_|n|(R)H_|n|(|x|); differentiating its R-variable gives the double
layer term and the Wronskian gives the stated coefficient. The integral
is interpreted by Sobolev duality for H^(1/2) data. The large-distance
asymptotic of H_0 and its derivatives is uniform for y on this fixed
circle and proves the Sommerfeld condition of the complete integral.
Thus the continuation is not justified by interchanging a mode limit
with infinity without a bound. Its full Cauchy trace agrees at R.
Prescribing f and solving for the zero-inner-trace part using (6.1) yields
an actual exterior solution with ||u||_H1<=C||f||_H^(1/2). The inverse remains
bounded and holomorphic for small complex X by its resolvent Neumann series.
Define Lambda_X through -a_X(u,Eg), with Eg supported near the inner wall.
The minus sign accounts for the shell's inner outward normal. Integration
by parts gives exactly |X'| partial_nu u, and gluing at R gives a genuine
outgoing solution with no interface source. Thus

    ||Lambda_X-Lambda_(r0)||_(H^(1/2)->H^(-1/2))
                    <=C||X-r0 e^(i theta)||_C2.                 (6.3)

All uses below are of this complete operator, including every low mode.

For the angular weight, set X_z(theta)=R_(-z)X(theta+z), where R_z is the
complexified planar rotation. The circle is fixed under this transformation.
For real z covariance gives Lambda_(X_z) f_z=(Lambda_X f)_z. Both sides are
holomorphic in z, so their Fourier coefficients agree for complex z as
well. The sum of the squared H^s norms of f(theta+i tau) and f(theta-i tau)
is

    sum_n 2 cosh(2tau n)(1+n^2)^s |f_n|^2,

uniformly equivalent to ||f||_(tau,s)^2. Applying (6.3) at the two shifts
therefore gives the same-width bound A_tau^(1/2)->A_tau^(-1/2).
For 0<=r<=6 differentiate the shifted operator product r times and retain
*all* input derivatives:

    ||partial_z^r[(Lambda_(X_z)-Lambda_(r0))f_z]||_H^(-1/2)
      <=C_r epsilon sum_(j=0)^r ||partial_z^j f_z||_H^(1/2).       (6.4)

Derivative bounds for the resolvent follow by differentiating (6.1);
derivatives of X_z through order r in C^2 suffice. The Fourier identity
then proves

    Lambda_X-Lambda_(r0):A_tau^(p+r)->A_tau^(p+r-1),
    operator norm <=C_r epsilon,  p=1/2,  0<=r<=6.               (6.5)

This is a same-width assertion with the differentiated input domain, not a
claim that high derivatives can be bounded by an undifferentiated input.
For X_r in (5.1), the sixteen map derivatives control every rotated C^2
embedding and every derivative used in (6.4), at the endpoint angular
weights below. Limits from slightly smaller widths give endpoint estimates
by Fourier coefficient convergence and Fatou's inequality.

A multiplication estimate used repeatedly is

    ||af||_(tau,t)<=C_t ||a||_(tau,t+1)||f||_(tau,t), t>=0.        (6.6)

It follows by weighted convolution: exponential weights are submultiplicative,
(1+|n|)^t<=(1+|j|)^t(1+|n-j|)^t, and weighted l1 is controlled by l2 with
one extra power. Fixed finite derivatives bounded on both shifted circles
also control these multiplier norms. These arguments retain all Fourier
signs and introduce no angular-width loss on f.

## 7. The exact-width planar Green inverse and actual propagation

Fix H in [Hinf,H0], Q in I, sigma=H-log(1/Q), and s0=log Q. On the shell
let omega(s)=sigma+s-s0, so omega(0)=H. The two arguments in (5.1), on the
complex theta strip of width omega(s), have moduli between

    e^s e^(-omega(s))=e^(-H)
    and e^s e^(omega(s))<=e^H.

Thus every coefficient needed in (5.2) and (6.5) is controlled by the *same*
sixteen-derivative geometry norm, without an unstated positive margin.

At Phi=bw, define for n>=0

    A_n(s)=phi_n(b e^s;bQ), C_n(s)=H_n(b e^s),
    G_n(s,t)=pi A_n(min(s,t)) C_n(max(s,t))/(2H_n(bQ)),
    Z_n(s)=-G_n(s,0), P_n(s)=H_n(b e^s)/H_n(bQ),
    B0,n=b H_n'(b)/H_n(b).                                      (7.1)

The radial Wronskian is 2H_n(bQ)/(pi r), hence the s-Wronskian is
2H_n(bQ)/pi. Consequently G has derivative jump +1, vanishes at s0, and
obeys the exact outer outgoing condition. Z has outer load
(partial_s-B0)Z=1. P has inner trace one and zero outer load. These formulas
do not divide by the annular Dirichlet determinant, which is allowed to
vanish.

By (3.4), uniformly in all n>=0, Q in I, and s,t in [s0,0],

    |G_n(s,t)|<=C(1+n)^(-1)e^(-n|s-t|),
    |partial_s G_n(s,t)|<=C e^(-n|s-t|)     (s!=t),
    |P_n(s)|<=C e^(-n(s-s0)),
    |partial_s P_n(s)|<=C(1+n)e^(-n(s-s0)).                      (7.2)

For the first bound expand phi into its two products. One contributes
e^(-n|s-t|)/(1+n), the other contributes
e^(-n(s+t-2s0))/(1+n), which is smaller. The differentiated series prove
the derivative bound. Finitely many low orders have bounded nonzero
H_n(bQ) on this compact interval, so increasing C includes all of them.

Let X_t denote the space of continuous shell traces in fixed weighted Fourier
coordinates with norm sup_s ||u(s)||_(omega(s),t). Minkowski's inequality,
omega(s)-omega(t)=s-t, and (7.2) imply

    ||Gf||_X_t<=C||f||_X_(t-1),
    ||Zr||_X_t<=C||r||_(H,t-1),
    ||Pf||_X_t<=C||f||_(sigma,t).                                (7.3)

The expression e^((omega(s)-omega(t))n)e^(-n|s-t|) is at most one.
This proves (7.3) with exactly *one* polynomial derivative gain for the volume
Green operator; a second gain is not being assumed. Differentiation in s
gives the corresponding X_(t-1) bounds. Continuity follows first for finite
Fourier sums and then by uniform bounds and density.

Put V=V_Phi-b^2 e^(2s) and B=Lambda_(X_1). For prescribed inner trace f,
solve the complete integral equation

    u=Pf-G(Vu)+Z[(B-B0)u(0)].                                   (7.4)

Here V is O(epsilon) as a multiplier in X_t for t=p and t=p+6, while
B-B0:A_H^t->A_H^(t-1) is O(epsilon) by (6.5). The two correction operators
have total norm at most C epsilon. Choose the geometry neighborhood small
enough for this norm to be below 1/2. The full Neumann series then proves

    ||u-Pf||_X_t<=C epsilon||f||_(sigma,t), t=p,p+6.              (7.5)

The solution is the actual outgoing response. Indeed positive sigma makes
the angular series and all its real derivatives convergent. The kernel
jump gives (5.2), and (7.4) gives the exact outer condition (5.3). Attach the
actual exterior solution of Section 6 at the outer curve: traces and
normal derivatives match, so there is no surface source. Exterior uniqueness
from Section 6, now at the inner curve, identifies the glued solution with
the actual complete outgoing Dirichlet solution for f.

Write E_(Phi,Q)f=u(0). Then

    K_(Phi,Q)=Q^(-|D_theta|) E_(Phi,Q):A_sigma^p->A_sigma^p,
    ||K_(Phi,Q)-K_(bw,Q)||<=C epsilon,                            (7.6)

and the circular diagonal of K is

    m_n(Q)=Q^(-|n|)H_|n|(b)/H_|n|(bQ).

It is nonzero and tends uniformly to one, so it has a uniformly bounded
inverse. Making epsilon smaller gives a bounded inverse of (7.6) too.
In particular propagation maps *onto* A_H^p, not just into it.

The current-modulus dependence is in operator norm:

    partial_Q log m_n(Q)=-n/Q-b H_n'(bQ)/H_n(bQ)=O((1+n)^(-1))

for large n, with the finite low orders treated separately. Thus K_(bw,Q)
is norm Lipschitz. Unlike in the three-dimensional formula, there is no
surviving 1/Q term in this planar asymptotic.

For an effective incident field f_inc close to q0 in X_L, its actual residual
and normals are

    F=e^(-i chi)[f_inc|_(X_1)-E_(Phi,Q) f_inc|_(X_Q)],
    c_a=e^(-i chi)partial_nu U|_(X_Q),
    c_b=e^(-i chi)partial_nu U|_(X_1),                            (7.7)

where U=f_inc+s and s is the actual inner outgoing response. The series in
Section 5 proves the requisite input trace bounds at orders p+6. Applying
(7.5) at that order and then differentiating (7.4) gives normals at orders
p+5. Division by j_Q,j_1 is bounded by (6.6), since these factors remain
close to bQ,b. Comparing with the finite n=0,3 solution for Phi=bw at the
same Q, and then with Q=q, proves

    ||c_a-c_a0||_(sigma,p+5)+||c_b-B||_(H,p+5)
      <=C[||Phi-bw||_(16,H)+|Q-q|+||f_inc-q0||_L].               (7.8)

In particular the actual residual F belongs to the exact inverse domain
A_H^p at *every* step. The same assertion holds for the responses F_psi of
each fixed Q_psi. This is a range statement for the actual source, not an
assumption on an arbitrary outer trace.

## 8. Paying the full operator-norm estimate (W)

For a function f let f#(theta)=conjugate(f(conjugate(theta))) and define

    Rf=Re f-(u/v)Im f, Sf=Im f/v, f=Rf+zeta Sf,
    b_R=Rc_b, b_S=Sc_b,
    J_b f=Sf-(b_S/b_R)Rf.

Real and imaginary parts here mean (f+f#)/2 and (f-f#)/(2i). By (7.8) and
the algebra estimate (6.6), b_R is close to the nonzero constant alpha on
the entire complex strip of width H, and its inverse is a bounded analytic
multiplier. No division by c_a or c_b is used.

Define the actual scalar operator and actual control columns

    A_t h=(v alpha/gamma) J_b E_(Phi,Q)(c_a h),
    G_psi=(v alpha/gamma) J_b F_psi,
    L_t(h,d)=P_nonzero[A_t h-sum d_psi G_psi].                    (8.1)

The domain for h is the real tail |n|>=N in A_sigma^p. At the base A_t=A
and G_psi=psi, so (8.1) is (3.6). For high output frequency n+3 normalize
by the *actual-modulus* denominator

    D_n(Q)=(Q/q)^n D_n, n>=N,                                   (8.2)

and keep the low real coordinates unchanged. This identifies the output
with the fixed tail norm A_sigma^p and R^M, uniformly for (1.2).
To make "fixed" completely explicit, conjugate the input tail and the
normalized output tail also by e^(sigma|D|)(1+|D|)^p to l2. At each sigma
compare with the base operator conjugated by that same weight; this is a
uniformly invertible reference family for 13/4<=sigma<=17/4. The spaces
are fixed l2 spaces, and all perturbation bounds are uniform in this
reference parameter. It is unnecessary to identify different exponential
weights without their conjugating maps.

Here are the individual components of the claimed operator-norm estimate.
The input multiplier c_a is close in its A_sigma multiplier norm by (7.8).
The entire propagation is Q^|D|K_(Phi,Q), with K satisfying (7.6).
Output multipliers, including b_R^(-1),b_S, are controlled at H. For any
such multiplier a,

    ||Q^(-|D|) M_a Q^|D|||_(A_sigma^p->A_sigma^p)
                   =||M_a||_(A_H^p->A_H^p),                    (8.3)

as follows by the isometric identification of the two weighted spaces.
The same holds for real-linear reflection, since Q is real and its diagonal
commutes with #. Small deformed multiplier remainders therefore remain
small after exponential desmoothing. The base multipliers are trigonometric
polynomials, so their finitely many shifted Q factors are norm Lipschitz.
The remaining circular K variation is norm Lipschitz by (7.6). All cross-zero
entries of these finite shifts are retained; those finitely many entries
are continuous. The control columns are close in A_H^p by their actual
regular traces and (7.5). Equation (8.2) adds only the bounded fixed
three-row shift and the bounded multipliers D_n/q^n.

It follows, on the fixed normalized spaces, that

    ||Lhat_t-Lhat_0||<=C eps,
    eps=||Phi-bw||_(16,H)+|Q-q|+||f_inc-q0||_L.                  (8.4)

The constants are uniform in (1.2). This pays (W) for the repaired moving
normal-correction slice. Choose eps_* so that its right side is less than
1/(2||Lhat_0^(-1)||), as well as all previous neighborhood bounds. The
Neumann series then supplies the actual real inverse with a uniform bound.
This is an operator estimate after exponential normalization, not ordinary
finite-C^m shape differentiability.

Given the current residual F, solve

    L_t(h_a,d)=P_nonzero[(v alpha/gamma)J_b F],
    h_b=-R[F+sum d_psi F_psi-E_(Phi,Q)(c_a h_a)]/b_R.             (8.5)

Then h_a,h_b,d are real and

    ||h_a||_(sigma,p)+||h_b||_(H,p)+|d|<=C_inv ||F||_(H,p).       (8.6)


codex
The predecessor supplies the section, control fields, and Cauchy-data continuity used here; its statement has no unproved conditional premise. I’m now checking the source identities and the claim that the annulus is the whole determinant component.
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
web search: 
web search: site:dlmf.nist.gov/10.17 J_n(r) sqrt(2/(pi r)) cos(r-n pi/2-pi/4) H_n positive real fixed order asymptotic derivatives error bounds ...
web search: 
web search: https://dlmf.nist.gov/10.17
web search: 
web search: https://dlmf.nist.gov/10.17
codex
The cited formulas and version match the DLMF sources. The source representation and enlarged-annulus argument also check out so far. I’m continuing through the logarithmic jumps, boundary measure, and Green-function counting identity.
codex
The source-arc jump signs and the two boundary-face masses are consistent with the stated conventions. I’m finishing the Green-function covering sum and counting formula, then checking the physical rescaling and retained incident-field term.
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

codex
The Green-function covering sum, distributional boundary term, physical rescaling, and retained compensation all check out. I’m writing the verification report now.
apply patch
patch: completed
/home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier/runs/20261021T225827Z_59e079eb23ae/verification.json
diff --git a/runtime/projects/sff2d-connected/verifier/runs/20261021T225827Z_59e079eb23ae/verification.json b/runtime/projects/sff2d-connected/verifier/runs/20261021T225827Z_59e079eb23ae/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..44b0d06cbbf3ff064c5396186e95eb8cbeb6bde6
--- /dev/null
+++ b/runtime/projects/sff2d-connected/verifier/runs/20261021T225827Z_59e079eb23ae/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified the proof sequentially through all ten sections. The statement's imported objects and hypotheses match fact 1a8e9272aeee0a0b, whose statement contains no unproven conditional premise. The incident perturbation lies in X_L, and the predecessor supplies the required geometry, outgoing response, and fixed-circle Cauchy continuity. The enlarged-annulus estimates establish both coordinate univalence and properness into P; the source identities, nonvanishing argument, and determinant argument identify the whole reduced component and justify every removable quotient value. The logarithmic trace and arc-jump signs are consistent. The explicit universal cover gives the claimed boundary law, symmetry, marginal domination, Herglotz absolute continuity, and finite moments. The Green-function covering sum establishes the weighted-area identity and counting-function distribution, including its interior boundary measure of mass 1/2. The retained incident field, point-pole compensation, and physical scaling are also correct. External formulas were checked by arXiv theorem search followed by the primary [DLMF 10.8](https://dlmf.nist.gov/10.8), [DLMF 10.12](https://dlmf.nist.gov/10.12), and [DLMF 10.17](https://dlmf.nist.gov/10.17) sources; their formulas, hypotheses, and stated version 1.2.8 match the uses here. No hard-prohibition violations, critical errors, or proof gaps were found. All five conclusions follow from the stated assumptions and the accepted predecessor.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

diff --git a/runtime/projects/sff2d-connected/verifier/runs/20261021T225827Z_59e079eb23ae/verification.json b/runtime/projects/sff2d-connected/verifier/runs/20261021T225827Z_59e079eb23ae/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..44b0d06cbbf3ff064c5396186e95eb8cbeb6bde6
--- /dev/null
+++ b/runtime/projects/sff2d-connected/verifier/runs/20261021T225827Z_59e079eb23ae/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified the proof sequentially through all ten sections. The statement's imported objects and hypotheses match fact 1a8e9272aeee0a0b, whose statement contains no unproven conditional premise. The incident perturbation lies in X_L, and the predecessor supplies the required geometry, outgoing response, and fixed-circle Cauchy continuity. The enlarged-annulus estimates establish both coordinate univalence and properness into P; the source identities, nonvanishing argument, and determinant argument identify the whole reduced component and justify every removable quotient value. The logarithmic trace and arc-jump signs are consistent. The explicit universal cover gives the claimed boundary law, symmetry, marginal domination, Herglotz absolute continuity, and finite moments. The Green-function covering sum establishes the weighted-area identity and counting-function distribution, including its interior boundary measure of mass 1/2. The retained incident field, point-pole compensation, and physical scaling are also correct. External formulas were checked by arXiv theorem search followed by the primary [DLMF 10.8](https://dlmf.nist.gov/10.8), [DLMF 10.12](https://dlmf.nist.gov/10.12), and [DLMF 10.17](https://dlmf.nist.gov/10.17) sources; their formulas, hypotheses, and stated version 1.2.8 match the uses here. No hard-prohibition violations, critical errors, or proof gaps were found. All five conclusions follow from the stated assumptions and the accepted predecessor.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier/runs/20261021T225827Z_59e079eb23ae/verification.json' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
{
  "verification_report": {
    "summary": "Verified the proof sequentially through all ten sections. The statement's imported objects and hypotheses match fact 1a8e9272aeee0a0b, whose statement contains no unproven conditional premise. The incident perturbation lies in X_L, and the predecessor supplies the required geometry, outgoing response, and fixed-circle Cauchy continuity. The enlarged-annulus estimates establish both coordinate univalence and properness into P; the source identities, nonvanishing argument, and determinant argument identify the whole reduced component and justify every removable quotient value. The logarithmic trace and arc-jump signs are consistent. The explicit universal cover gives the claimed boundary law, symmetry, marginal domination, Herglotz absolute continuity, and finite moments. The Green-function covering sum establishes the weighted-area identity and counting-function distribution, including its interior boundary measure of mass 1/2. The retained incident field, point-pole compensation, and physical scaling are also correct. External formulas were checked by arXiv theorem search followed by the primary [DLMF 10.8](https://dlmf.nist.gov/10.8), [DLMF 10.12](https://dlmf.nist.gov/10.12), and [DLMF 10.17](https://dlmf.nist.gov/10.17) sources; their formulas, hypotheses, and stated version 1.2.8 match the uses here. No hard-prohibition violations, critical errors, or proof gaps were found. All five conclusions follow from the stated assumptions and the accepted predecessor.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}

diff --git a/runtime/projects/sff2d-connected/verifier/runs/20261021T225827Z_59e079eb23ae/verification.json b/runtime/projects/sff2d-connected/verifier/runs/20261021T225827Z_59e079eb23ae/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..44b0d06cbbf3ff064c5396186e95eb8cbeb6bde6
--- /dev/null
+++ b/runtime/projects/sff2d-connected/verifier/runs/20261021T225827Z_59e079eb23ae/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified the proof sequentially through all ten sections. The statement's imported objects and hypotheses match fact 1a8e9272aeee0a0b, whose statement contains no unproven conditional premise. The incident perturbation lies in X_L, and the predecessor supplies the required geometry, outgoing response, and fixed-circle Cauchy continuity. The enlarged-annulus estimates establish both coordinate univalence and properness into P; the source identities, nonvanishing argument, and determinant argument identify the whole reduced component and justify every removable quotient value. The logarithmic trace and arc-jump signs are consistent. The explicit universal cover gives the claimed boundary law, symmetry, marginal domination, Herglotz absolute continuity, and finite moments. The Green-function covering sum establishes the weighted-area identity and counting-function distribution, including its interior boundary measure of mass 1/2. The retained incident field, point-pole compensation, and physical scaling are also correct. External formulas were checked by arXiv theorem search followed by the primary [DLMF 10.8](https://dlmf.nist.gov/10.8), [DLMF 10.12](https://dlmf.nist.gov/10.12), and [DLMF 10.17](https://dlmf.nist.gov/10.17) sources; their formulas, hypotheses, and stated version 1.2.8 match the uses here. No hard-prohibition violations, critical errors, or proof gaps were found. All five conclusions follow from the stated assumptions and the accepted predecessor.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

codex
{
  "verification_report": {
    "summary": "Verified the proof sequentially through all ten sections. The statement's imported objects and hypotheses match fact 1a8e9272aeee0a0b, whose statement contains no unproven conditional premise. The incident perturbation lies in X_L, and the predecessor supplies the required geometry, outgoing response, and fixed-circle Cauchy continuity. The enlarged-annulus estimates establish both coordinate univalence and properness into P; the source identities, nonvanishing argument, and determinant argument identify the whole reduced component and justify every removable quotient value. The logarithmic trace and arc-jump signs are consistent. The explicit universal cover gives the claimed boundary law, symmetry, marginal domination, Herglotz absolute continuity, and finite moments. The Green-function covering sum establishes the weighted-area identity and counting-function distribution, including its interior boundary measure of mass 1/2. The retained incident field, point-pole compensation, and physical scaling are also correct. External formulas were checked by arXiv theorem search followed by the primary [DLMF 10.8](https://dlmf.nist.gov/10.8), [DLMF 10.12](https://dlmf.nist.gov/10.12), and [DLMF 10.17](https://dlmf.nist.gov/10.17) sources; their formulas, hypotheses, and stated version 1.2.8 match the uses here. No hard-prohibition violations, critical errors, or proof gaps were found. All five conclusions follow from the stated assumptions and the accepted predecessor.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
diff --git a/runtime/projects/sff2d-connected/verifier/runs/20261021T225827Z_59e079eb23ae/verification.json b/runtime/projects/sff2d-connected/verifier/runs/20261021T225827Z_59e079eb23ae/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..44b0d06cbbf3ff064c5396186e95eb8cbeb6bde6
--- /dev/null
+++ b/runtime/projects/sff2d-connected/verifier/runs/20261021T225827Z_59e079eb23ae/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified the proof sequentially through all ten sections. The statement's imported objects and hypotheses match fact 1a8e9272aeee0a0b, whose statement contains no unproven conditional premise. The incident perturbation lies in X_L, and the predecessor supplies the required geometry, outgoing response, and fixed-circle Cauchy continuity. The enlarged-annulus estimates establish both coordinate univalence and properness into P; the source identities, nonvanishing argument, and determinant argument identify the whole reduced component and justify every removable quotient value. The logarithmic trace and arc-jump signs are consistent. The explicit universal cover gives the claimed boundary law, symmetry, marginal domination, Herglotz absolute continuity, and finite moments. The Green-function covering sum establishes the weighted-area identity and counting-function distribution, including its interior boundary measure of mass 1/2. The retained incident field, point-pole compensation, and physical scaling are also correct. External formulas were checked by arXiv theorem search followed by the primary [DLMF 10.8](https://dlmf.nist.gov/10.8), [DLMF 10.12](https://dlmf.nist.gov/10.12), and [DLMF 10.17](https://dlmf.nist.gov/10.17) sources; their formulas, hypotheses, and stated version 1.2.8 match the uses here. No hard-prohibition violations, critical errors, or proof gaps were found. All five conclusions follow from the stated assumptions and the accepted predecessor.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

tokens used
102,539
{
  "verification_report": {
    "summary": "Verified the proof sequentially through all ten sections. The statement's imported objects and hypotheses match fact 1a8e9272aeee0a0b, whose statement contains no unproven conditional premise. The incident perturbation lies in X_L, and the predecessor supplies the required geometry, outgoing response, and fixed-circle Cauchy continuity. The enlarged-annulus estimates establish both coordinate univalence and properness into P; the source identities, nonvanishing argument, and determinant argument identify the whole reduced component and justify every removable quotient value. The logarithmic trace and arc-jump signs are consistent. The explicit universal cover gives the claimed boundary law, symmetry, marginal domination, Herglotz absolute continuity, and finite moments. The Green-function covering sum establishes the weighted-area identity and counting-function distribution, including its interior boundary measure of mass 1/2. The retained incident field, point-pole compensation, and physical scaling are also correct. External formulas were checked by arXiv theorem search followed by the primary [DLMF 10.8](https://dlmf.nist.gov/10.8), [DLMF 10.12](https://dlmf.nist.gov/10.12), and [DLMF 10.17](https://dlmf.nist.gov/10.17) sources; their formulas, hypotheses, and stated version 1.2.8 match the uses here. No hard-prohibition violations, critical errors, or proof gaps were found. All five conclusions follow from the stated assumptions and the accepted predecessor.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
