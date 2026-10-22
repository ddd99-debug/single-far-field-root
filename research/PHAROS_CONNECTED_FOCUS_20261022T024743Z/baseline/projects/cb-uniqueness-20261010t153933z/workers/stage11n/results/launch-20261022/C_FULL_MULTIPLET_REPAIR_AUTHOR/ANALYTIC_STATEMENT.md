## F. Complete analytic propagation and fixed-wall restriction

Set L=L_l. All complex dot products below are bilinear; |.| is the
Hermitian Euclidean norm. For every a>=0 choose a real area-orthonormal
basis Y_(a,m), -a<=m<=a, of V_a and extend its homogeneous harmonic
polynomial to C^3. For a real rho>L, let A_(rho,tau,s) be the complete
weighted l1-of-l2 coefficient space with norm

    ||g||_(rho,tau,s)=sum_(a>=0) e^(tau a)(1+a)^s
                           (sum_(m=-a)^a |g_(a,m)|^2)^(1/2),       (F1)

where tau>0, s>=0 and g_(a,m)=int_S² g(rho omega)Y_(a,m)(omega)domega.
The column and response limits hold in this whole space whenever
0<tau<log(rho/L), with no angular truncation.

Here are precise stronger collar and wall versions. Fix a compact radial
interval I=[r_-,r_+] with L<r_-<r_+<infinity, numbers
0<delta_-<delta_+<r_--L, 0<sigma_-<sigma_+, tau>0, epsilon>0, and s>=0
satisfying

    max(tau,sigma_+)+epsilon < log((r_--delta_+)/L).                  (F2)

Put a_*=r_--delta_+, D_(I,delta)={z in C:dist(z,I)<delta},
Q_sigma={omega in C^3:omega·omega=1, |Im omega|<sinh(sigma)}, and

    Omega_(I,delta,sigma)={z omega:z in D_(I,delta), omega in Q_sigma}.
    X_+=H^infinity(D_(I,delta_+) times Q_(sigma_+)),                   (F3)

with the supremum norm. This is a Banach space of bounded jointly
holomorphic functions; the compatible physical realization on Omega is
under the map (z,omega)->z omega. Its inverse uses the principal square
root r(x)=sqrt(x·x), Re r(x)>0, and omega(x)=x/r(x). On this range
x·x avoids the nonpositive real axis. Every kernel uses this branch.

For y=L xi, xi in S², the continuation of the outgoing Poisson kernel is
the COMPLETE series

    P_(Lxi)(z omega)=L^(-2) sum_(a>=0,m=-a..a)
          [h_a^(1)(kz)/h_a^(1)(kL)]Y_(a,m)(omega)Y_(a,m)(xi).         (F4)

The real denominators are nonzero. Let

    M_a(L)=sup_(z in D_(I,delta_+))
                     |h_a^(1)(kz)/h_a^(1)(kL)|,
    K_+=L^(-2) sum_(a>=0) M_a(L) (2a+1)e^(sigma_+ a)/(4pi),
    K'_+=L^(-3) sum_(a>=0) M_a(L)
                            sqrt(a(a+1))(2a+1)e^(sigma_+ a)/(4pi).
                                                                    (F5)

These are finite specified constants. The kernel map from finite complex
Borel measures nu on S_L, with total variation norm, into X_+ has norm
at most K_+; its physical source-tangential derivative has bound K'_+.
No distance-to-Dirac convergence in total variation is asserted.

The complex distance to each real source point also has an unambiguous
branch on F3: for u=omega·xi and q=L/z, define
D(q,u)=sqrt(1-2qu+q^2) by its analytic germ D(0,u)=1 on |q|<e^(-sigma_+).
The distance is zD(L/z,u), positive for real z>L and real omega.
Condition (F2) keeps this branch away from zero. The full kernel series,
rather than an unspecified continuation of separate germs, defines F4.

For every integer j>=0 define the complete radial-derivative norm by

    ||u||_(I,tau,s;j)=sum_(a>=0) e^(tau a)(1+a)^s
       sum_(q=0)^j sup_(r in I)
                   (sum_m |partial_r^q u_(a,m)(r)|^2)^(1/2).        (F6)

The ambient target is the complete weighted l1 sum of the spaces
C^j(I;C^(2a+1)), with the displayed sum of derivative norms.
The norm is finite for the fields in this theorem. The measure-to-F6 constant is

    K_j=L^(-2) sum_(a>=0) e^(tau a)(1+a)^s
       sum_(q=0)^j sup_(r in I)
          |partial_r^q[h_a^(1)(kr)/h_a^(1)(kL)]| sqrt((2a+1)/(4pi)).
                                                                    (F7)

Define K'_j by replacing L^(-2)sqrt((2a+1)/(4pi)) by
L^(-3)sqrt(a(a+1)(2a+1)/(4pi)) in F7. Both series converge by (F2).
Cauchy on the radial delta_+ neighborhood gives the bound
sup_I |partial_r^q ratio|<=q! delta_+^(-q) M_a(L), so the
sum through order j costs sum_(q=0)^j q! delta_+^(-q).
All orders j are allowed, separately; no uniformity in j is asserted.

For clarity, continuation from a spherical analytic trace is also a
bounded map with an explicit loss. Given rho>L and a trace in
A_(rho,tau_0,s_0), tau_0>0, s_0>=0, its outgoing extension to F3 is

    E_rho g(z,omega)=sum_(a,m) g_(a,m)
                    h_a^(1)(kz)Y_(a,m)(omega)/h_a^(1)(krho).         (F8)

It is bounded into X_+ if, for some epsilon_0>0,

    sigma_+ + max(0,log(rho/a_*)) + epsilon_0 < tau_0.                (F9)

The norm is at most
sup_a [M_a(rho)e^(sigma_+ a)sqrt((2a+1)/(4pi))/
                                      (e^(tau_0 a)(1+a)^(s_0))],
where M_a(rho) is F5 with L in its denominator replaced by rho.
Radial derivatives on D_(I,delta_-) cost at most
j!/(delta_+-delta_-)^j times this constant. Thus an inward continuation
to a smaller radial collar spends the explicit logarithmic margin in F9.

Now fix a COMPLETE legal real analytic enclosing wall Sigma in the real
annulus {r_-<|x|<r_+}. The following finite atlas is part of the target
data. For nu=1,...,N choose 0<t_nu<r_nu<R_nu and a holomorphic map
Psi_nu, a holomorphic embedding on a neighborhood of the closed polydisc
D^2_(R_nu)={zeta in C²: |zeta_1|<R_nu, |zeta_2|<R_nu}
into C³, real on its real part. Its real part is an
embedded chart of Sigma, and the images of [-t_nu,t_nu]^2 cover Sigma.
Require on the entire closed polydisc

    r(Psi_nu(zeta)) in D_(I,delta_-),
    |Im(Psi_nu(zeta)/r(Psi_nu(zeta)))| <= sinh(sigma_-).             (F10)

The square root in F10 is the F3 branch; the requirement includes its
existence. Consequently every complex chart has its entire image in
the SAME larger domain Omega_(I,delta_+,sigma_+), with positive radial
and angular margins delta_+-delta_- and sigma_+-sigma_-.

Define A_(Sigma,atlas) to be the closed subspace of
product_(nu=1)^N H^infinity(D^2_(r_nu)) consisting of tuples (g_nu)
such that g_nu(zeta)=g_mu(eta) whenever
Psi_nu(zeta)=Psi_mu(eta) for zeta in D^2_(r_nu) and eta in D^2_(r_mu).
This includes every real overlap and makes the complex chart data
single-valued on their union.
Its norm is max_nu sup_(D^2_(r_nu)) |g_nu|. This is a complete analytic
wall space: each tuple defines the whole complex trace on Sigma through
the covering smaller real patches. Restriction R_Sigma from X_+ is
the tuple u(r(Psi_nu),Psi_nu/r(Psi_nu)); it is bounded with norm <=1.
It even extends to each D^2_(R_nu), and for every multi-index alpha,

    sup_(D^2_(r_nu)) |partial_zeta^alpha(R_Sigma u)_nu|
       <= alpha! (R_nu-r_nu)^(-|alpha|) ||u||_(X_+).                 (F11)

Every fixed compact legal analytic wall separated from B_L admits some
I, margins and finite atlas of this kind, after choosing and then
shrinking its chart widths. The constants and widths depend on that
wall and atlas; there is no uniform assertion over arbitrary analytic
walls. Smooth walls may instead use the complete Sobolev trace spaces.

The actual column convergence (D3) and response convergence (E6) hold
in X_+, in every F6, and after R_Sigma in A_(Sigma,atlas), with the
above FIXED data. More quantitatively, write the normalized actual
aperture measures as nu_(h,j)=t_h^(-1)Tr_(S_L)w_j^phys dS.
Precisely, aperture p is the component E_(p,h) of S_L intersected
with the actual fluid R³ minus closure(D_(h,f)) near y_p, with its
rim included when taking support or maximum distance. These n sets
are in disjoint fixed neighborhoods of the y_p, and the trace is zero
on the rest of S_L. The map T_f is identity there. All source distances
below are the physical geodesic distances on S_L.
Let M_TV be a common bound for max_j ||nu_(h,j)||_TV, let d_h be the
maximum spherical geodesic distance of a point of any aperture from its
center y_p, and put

    epsilon_mass(h)=max_(1<=j<=n) sum_(p=1)^n
       |nu_(h,j)(aperture p)-gamma_l w_pY_j(xi_p)| ->0.
    e_H(h)=sqrt(n)[K_+ epsilon_mass(h)+d_h K'_+ M_TV].               (F12)

Here d_h<=C_l h/k. Then ||t_h^(-1)w^phys-H||_(C^n->X_+)<=e_H(h).
The same bound with K_j,K'_j holds into F6. Use the indicated Banach
operator norms, not Frobenius norms of arrays of functions.

For the complement choose any fixed intermediate radius
L<b<a_* exp[-max(tau,sigma_+)-epsilon/2], possible by F2.
The full outgoing propagation of its sphere trace gives
||v_(h,e)-V_e||_(X_+)<=C_bg h^(3/2), and the corresponding F6 bound.
The constant is finite: multiply the fixed ambient H¹-to-L²(S_b,domega)
trace constant, the full-complement H¹ error constant, and the complete
series bound given in P §7A.
All angular modes of the background are retained. V_e itself is
p_e minus the outgoing Poisson extension of p_e on S_L, so also has
the asserted analytic realization.

Let g=lambda_min G, eta_G=||t_h^(-2)G_h-G||_op and
eta_b=||t_h^(-1)b_h-b||_2. For eta_G<=g/2 the coefficient and full-field
errors obey

    ||t_h alpha_h-c||_2
         <= 2/(kg)[eta_b+k eta_G||c||_2]=:e_c(h),
    ||U_(h,e)-(V_e+Hc)||_(X_+)
         <= C_bg h^(3/2)+e_H(h)||c||_2
                                   +(||H||_(C^n->X_+)+e_H(h))e_c(h).
                                                                    (F13)

The right side tends to zero. Restriction to the whole analytic wall
has norm <=1, so this SAME right side bounds the complete wall error.
No claim exchanges these limits with arbitrary new wall variations.

Every constant is fixed before h: k,l, the finite ports and their
separation, the compact beta box, the smoothing and cutoffs, T and the
full complementary inverse enter C_l, M_TV and the aperture modulus;
k,L,I,delta_+,sigma_+,tau,s and j enter the displayed series and radial
bounds; b and the fixed ambient trace constant enter C_bg; c,A,e and
g enter F13; the chosen wall atlas and its gaps enter F10--F11.
Uniformity on compact beta boxes and bounded Frobenius A sets is only
at this fixed l. No constant here is asserted uniform in l, in shrinking
propagation margins, in degenerating wall atlases or in passive phase
conditioning.

## G. The original-pair gap and final synthesis assertion

There is no l->infinity construction: R_l->infinity, Delta_l->0, and
for fixed physical gap delta the spherical width is at most
log(1+delta/L_l)->0. Taking rho_l>=exp(tau+epsilon)L_l preserves width
only by changing the physical support and observation geometry. The
full complement and aperture-error thresholds have no joint l/h bound.

For a fixed complete wall satisfying F10, the remaining residual is
the ENTIRE element Tr_Sigma(V_e+Hc) of A_(Sigma,atlas), with (E2).
No such residual has been proved zero or within a supplied real
nonlinear repair margin. A finite matrix inverse is not a right inverse
onto all complex wall traces. Changing geometries across l also prevents
a non-density conclusion from the proper passive sphere at one fixed
configuration. R019's historical disconnected construction retains its
exact credit and is not used as a source of a wall inverse here.

For the conditional final consumer, the ACTUAL U_(h,e) at some positive h
must vanish exactly on the ENTIRE boundary Sigma of a legal enclosing
outer obstacle containing closure(D_(h,f)) with positive separation.
Only then does exterior uniqueness give the same coefficient-one plane
and exact full complex FF4 for two distinct legal obstacles. Neither a
model zero wall nor convergence to a model zero wall supplies this premise.

With all preceding definitions, the complete author synthesis assertion
is: for every preassigned k>0,d in S², every fixed finite l (including
the stated l=0 endpoint), every allowed square port profile and direction
e, and every c satisfying (E2), choose a finite real symmetric A with
(A-ikG)c=b and a fixed proper rotation Oe=d. All sufficiently small
positive h give the legal bodies O D_(h,f_h(t_h²A)) and their ACTUAL
coefficient-one responses. Their body-coordinate fields converge to
V_e+Hc in every specified F1, and in every fixed F3, F6 and complete
wall target satisfying F2 and F10. The normalized coefficients converge
to c, the exact identities D1, the same-root limits D3 and full-Gram
bound D4 all hold. This is one complete source theorem candidate;
it is AUTHOR_UNVERIFIED and does not construct the original pair.
