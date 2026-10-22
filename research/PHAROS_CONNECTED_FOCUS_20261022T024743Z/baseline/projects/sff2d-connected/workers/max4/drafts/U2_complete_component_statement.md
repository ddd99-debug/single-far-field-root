Fix a frequency k>0, an angle alpha in R, and d=(cos alpha,sin alpha).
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
