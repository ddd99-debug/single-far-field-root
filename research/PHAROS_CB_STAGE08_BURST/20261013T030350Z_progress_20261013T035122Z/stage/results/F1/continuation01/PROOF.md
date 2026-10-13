# F1 continuation01 — complete signed rows and the phase-rank question

AUTHOR CANDIDATE ONLY. No native submission or acceptance. The previous
F1/PROOF.md is preserved. The direct quota-continuation override, LIVE_STAGE
and CONTINUATION_01_TASK have actually been read; the old stop is superseded.

## 1. Exact complete rows, saved before the continuation is complete

Use precisely the exact cosine scope and notation in the preserved parent
proof and accepted fact 24e75b775030b033. Let the EXISTING analytic field be
V=sum_(d>=n) V_d(theta,X,Y), where V_d is homogeneous of transverse degree d.
Put V_d=0 for d<n. No lower coefficient of an actual field is projected away.
The full equation gives, for every d>=0,

    Delta_perp V_(d+2) = -k^2 V_d
      -kappa^2 sum_(s=0)^d (s+1)kappa^s X^s
                                    (partial_theta^2+1/4)V_(d-s).   (C1.1)

Set g_1=0 and g_2=epsilon cos(r theta). The coefficient of t^N on either
EXACT wall, without omission of repeated compositions, is

    sum_[d,a,b>=0; a+b<=d; d+3a+4b=N]
       a_i^a g_i(theta)^b/(a! b!)
       (partial_(w_i)^(a+b) V_d)(theta,v_i) = 0.                (C1.2)

Indeed Taylor expansion at t v_i contributes t^(d-a-b), while the
a factors of a_i t^4 and b factors of g_i t^5 contribute t^(4a+5b).
These formulas include all old radial/PDE, angular and wall sources.
They are finite sums at each N and apply to the one convergent field;
they assert no convergence of separately normalized formal seeds.

The scalar resonant equations obtained by complete elimination have the
form A_q''+mu(q)^2 A_q=f_q with the ENTIRE actual lower-row forcing f_q.
For any such complex A_q one has the exact local determinant equation

    partial_theta Im(conj(A_q) A_q')=Im(conj(A_q) f_q).         (C1.3)

Hence its full-period compatibility retains the forcing:

    integral_T Im(conj(A_q) f_q)=0.                            (C1.4)

These equations do not make a later row homogeneous. At the first actual
nonzero row q, f_q=0 and A_q=c_+ e^(im theta)+c_- e^(-im theta), m=mu(q).
Its determinant is exactly

    Im(conj(A_q) A_q')=m(|c_+|^2-|c_-|^2).                    (C1.5)

In particular the parent proof's reflection-conjugation condition J V=V
does NOT mean constant physical phase: it says the signed Fourier
coefficients are real, whereas the constant-phase condition requires
conjugate relations BETWEEN the two signs (up to a common scalar).
The compatible formal first row e^(im theta) is J-real and has nonzero
determinant m. This is only a finite-row logical test, not a constructed
analytic germ or a physical counterpair. Both signs stay admissible.

Here is the exact normalization of the scalar forcing, from the COMPLETE
triangular block in accepted c3b12ad171482057. For l in 3N put

    sigma_l=cos(l alpha),
    K_l=sigma_l kappa zeta l/[8(l+1)(l+2)],
    T_l=kappa^2(partial_theta^2+mu(l)^2).

Compute the canonical mixed inverse, both nonresonant coefficients, and
both full wall rows (C1.1)-(C1.2), keeping A_l=0 only when defining the
complete old residual R_l^0 at degree l+3. Then the actual equation is

    K_l T_l A_l=-R_l^0,  f_l=-R_l^0/(kappa^2 K_l).            (C1.6)

K_l, including its sign and its order 1/l, is retained. R_l^0 is the
actual lower-state functional, not an independent source. For two real
solutions with l-th amplitudes a_l,b_l, the exact forced determinant is

    (a_l b_l'-b_l a_l')'
      =-[a_l R_l^0[b]-b_l R_l^0[a]]/(kappa^2 K_l).            (C1.7)

On an arc [theta_0,theta_1], integration leaves BOTH endpoint values
of a_l b_l'-b_l a_l'. On the full circle it gives a zero integral of
the right side. Neither conclusion sets the determinant itself to zero.
For unequal rows l,p the corresponding formula is

    (a_l b_p'-a_l' b_p)'
      =(mu(l)^2-mu(p)^2)a_l b_p+a_l f_p[b]-f_l[a]b_p.        (C1.8)

The real row-energy identity on the full circle is

    mu(l)^2 ||A_l||_2^2-||A_l'||_2^2
       =-Re integral_T conj(A_l)R_l^0/(kappa^2 K_l).          (C1.9)

On an arc one must add -[Re(conj(A_l)A_l')] to the right side.
The free modes at +/-mu(l) have zero row energy. The strict slope gives
positive multipliers on all lower-origin forcing frequencies, but does
not remove either free mode or make the cross-source on the right
nonpositive. Any weighted finite sum of (C1.9) retains the complete sum
of those cross-sources. The period compatibility in (C1.7) is already
satisfied by the full formal family with arbitrary signed seeds.

## 2. Polarized positive wall load: full matrix identity

Work on the designated actual common-fluid sector, not a substituted
material sector. Let s_2 be its outward sign relative to grad F_2,
sigma_t the sign of its wall-2 t branch, and delta=s_2 sigma_t. Integrate
that wall with positive dt measure over the interval between 0 and its
signed endpoint t_2(theta,rho). For a real solution u set

    Q_u=(w_2 dot grad_perp u)|wall2,
    beta_2=1+f_(2,t)^2+a(gamma_(2,X))f_(2,theta)^2,
    a(X)=kappa^2/(1-kappa X)^2.

For any two EXISTING real analytic solutions u,v define

    G_rho(u,v)=integral_wall2 (g')^2 |t|^5 beta_2 Q_u Q_v,
    B_f(u,v)=integral_Omega_rho a[2f' u_theta v_theta-f'''uv/2],
    M_f(u,v)=rho integral_cut
       [f(u_theta v_rho+v_theta u_rho)
                     +(f'/2)(u v_rho+v u_rho)].              (C1.10)

The exact two-wall identity is

    G_rho(u,v)=delta B_(-g')(u,v)-M_(-delta g')(u,v).           (C1.11)

There is no discarded source or endpoint. For completeness, the finite
partner D_f u=f u_theta+f'u/2 obeys

    P D_f u=a(2f'u_theta theta+2f''u_theta+f'''u/2),
    D_f u|wall_i=-f f_(i,theta)Q_(u,i).

Green's identity, followed by integration in theta, gives (C1.11).
The moving-cut endpoint terms vanish because BOTH actual traces u,v
are zero there. The first-wall contribution is zero because f_(1,theta)=0.
The inner-cut limit is zero since both fields vanish to positive order.
Polarizing the parent proof's exact quadratic identity gives precisely
the coefficients in (C1.10). In particular the f'' terms cancel only
after integration; D_f u is generally a FORCED field.

The matrix form is especially useful. For u_1=Re V,u_2=Im V put
G_ab=G_rho(u_a,u_b), and define B,M in the same way. Then

    G=delta B-M.                                            (C1.12)

Thus the whole two-phase matrix, and not just its trace, is paid by the
full bulk/cut terms. No equality case in a scalar Cauchy--Schwarz bound
has been obtained.

## 3. Exact phase-rank detector on the existing full field

For each small rho>0, G_rho is a strictly positive bilinear form on the
REAL analytic two-wall solution space: G_rho(u,u)>0 whenever u!=0.
This is strict positivity, not a uniform norm estimate on an infinite
dimensional analytic domain.

Proof. Its integrand is nonnegative. If the integral is zero, then Q_u=0
on an open part of wall2 on which t!=0 and g'!=0. The actual Dirichlet
trace is also zero. On this analytic noncharacteristic wall, the Cauchy
recursion for the elliptic analytic PDE makes all normal derivatives zero:
solve for the second normal derivative, differentiate, and use the zero
tangential derivatives at each step. Analyticity then gives u=0 in an
open neighborhood, and connected analytic continuation gives u=0 in the
whole germ. This is a local uniqueness argument about the already existing
field; it constructs no new physical response.

Writing w=(g')^2 |t|^5 beta_2 and q_a=Q_(u_a), the matrix determinant is
exactly

    det G = (1/2) integral_wall2 integral_wall2
        w(x)w(y)[q_1(x)q_2(y)-q_2(x)q_1(y)]^2 dx dy.          (C1.13)

Expansion of the square proves this identity. Consequently

    det G=0  iff  Re V and Im V are real-linearly dependent
             iff V is a constant complex scalar times a real solution.
                                                                  (C1.14)

To prove the first equivalence in the zero case, the positive semidefinite
2 by 2 matrix has a nonzero real null vector. Strict positivity applied to
that real combination of the two fields makes the combination identically
zero. The converse is immediate. No division by V or by a wall source at
its zeros is used.

For an actual original unit-plane outgoing field, the two real components
are independent on EVERY nonempty open physical set. Otherwise some
constant phase makes its imaginary part zero there. This real Helmholtz
solution is analytic on its connected own exterior, hence zero everywhere
there. Along the exterior ray x=t d_inc for all sufficiently large t,
this would assert

    sin(kt-phi)+O(1/t)=0,

which fails along a sequence on which the sine has absolute value one.
The original coefficient-one plane and the entire outgoing term have
both been retained. Therefore, for the actual source in this exact collar,

    det G_rho>0 for every sufficiently small rho>0.            (C1.15)

This is a finite-radius version of the full rank-two requirement sought
by B2. It is proved here from analytic entrance and the original far-field
asymptotic; the unverified B2 body is not a premise.

There is also a direct original-wall source expression. With u_a now
denoting the real components of the PHYSICAL U in this display only,

    G_ab=kappa integral_Gamma2(segment)
          (g')^2 |t|^5/sqrt(beta_2)
                       (partial_nu u_a)(partial_nu u_b) dS. (C1.16)

Indeed V=sqrt(1-kappa X)U, its conjugating factor is real, the physical
wall area is (R-X)sqrt(beta_2)dtheta dt, and
beta_2 Q_(V_a)Q_(V_b)=(1-kappa X)(partial_nu u_a)(partial_nu u_b).
Either consistent unit normal has the same product. Thus (C1.13) detects
the two actual normal sources; it is not an arbitrary-density form.

## 4. First nonzero determinant, including a later independent phase

Let u,v be any two real-linearly independent existing solutions. Choose
a constant real basis in their two-dimensional span as follows. If their
leading rows have the same transverse degree and independent angular
amplitudes, keep them. If the amplitudes are proportional, subtract the
appropriate constant multiple of one full field from the other. The
remainder has a strictly later finite leading degree by analyticity and
independence. If their orders were already different, keep them.
For Re V,Im V this can equivalently be effected by a constant phase
rotation and a real change of basis. These are mathematical tests on the
same field, not new incident data. A phase rotation preserves det G.

Write the resulting actual first rows as

    u_q=A(theta)H_q, v_p=B(theta)H_p, p>=q,
    A=a cos(mu(q)theta)+b sin(mu(q)theta),
    B=c cos(mu(p)theta)+d sin(mu(p)theta).

Both first orders belong to A_n. If p=q, the two printed real amplitudes
are independent. If p>q, no imaginary lower state was deleted: the real
PDE and complete wall equations imply that the new field with lower jet
zero has its own homogeneous first equation at p. All its subsequent
forced rows and resonant origins remain in the analytic remainder.

Set I_A=integral_T (g')^2 A^2, I_B=integral_T (g')^2 B^2 and
I_AB=integral_T (g')^2 AB. Each of I_A,I_B is strictly positive. Since
mu(q),mu(p)>r,

    I_A=(pi epsilon^2 r^2/2)(a^2+b^2),
    I_B=(pi epsilon^2 r^2/2)(c^2+d^2).                       (C1.17)

Let e_qp=cos(q alpha)cos(p alpha)sigma_t^(q+p-2), so e_qp^2=1.
The FULL analytic wall traces give

    G(u,u)=q^2 I_A rho^(2q+4)/(2q+4)+O(rho^(2q+6)),
    G(v,v)=p^2 I_B rho^(2p+4)/(2p+4)+O(rho^(2p+6)),
    G(u,v)=e_qp q p I_AB rho^(q+p+4)/(q+p+4)
                                      +O(rho^(q+p+6)).     (C1.18)

Here Q_u=q cos(q alpha)A t^(q-1)+O(t^(q+1)), and similarly for v.
There is no next-degree row; beta_2=1+O(t^6), and |t_2|=rho+O(rho^7).
These give the stated errors uniformly in theta for this fixed actual
pair of germs. They do not give uniform estimates across all K.

Therefore

    det G=rho^(2q+2p+8)(D_qp+O(rho^2)),
    D_qp=q^2p^2 [ I_A I_B/((2q+4)(2p+4))
                            -I_AB^2/(q+p+4)^2 ].            (C1.19)

If p>q, weighted Cauchy--Schwarz and the exact arithmetic identity
(q+p+4)^2-(2q+4)(2p+4)=(p-q)^2 give

    D_qp >= q^2p^2 I_A I_B (p-q)^2 /
                 [(2q+4)(2p+4)(q+p+4)^2] >0.                (C1.20)

If p=q, (C1.17) and the same trigonometric orthogonality give

    D_qq=q^4/(2q+4)^2 (pi epsilon^2 r^2/2)^2(ad-bc)^2>0.    (C1.21)

This treats a second phase at EVERY later actual origin, rather than
assuming that the first row already has rank two. The determinant of
the entire corrected cut matrix delta B-M equals the positive quantity
in (C1.19) EXACTLY by (C1.12). Thus the positive two-phase load is fully
compensated; it does not supply the missing rank-one conclusion.

## 5. A conserved angular circulation is allowed, not forced to zero

For any two existing real solutions u,v put
j_perp=u grad_perp v-v grad_perp u and j_theta=u v_theta-v u_theta.
The PDE gives div_perp j_perp+partial_theta(a j_theta)=0.
Both currents have zero trace on each zero wall. If D_rho(theta) is
the actual transverse sector at fixed theta, define

    I_rho(theta)=integral_D_rho(theta) a j_theta dX dY,
    N_rho(theta)=rho integral_I(theta,rho)
                                      (u v_rho-v u_rho)dphi.

The EXACT section identity is

    partial_theta I_rho+N_rho=0,
    integral_T N_rho=0.                                     (C1.22)

Reynolds differentiation introduces moving-wall terms involving j_theta,
which vanish since u=v=0 there. The transverse divergence theorem has
zero wall flux for the same reason. No transverse cut was discarded.

If both leading orders are q and the tangent sector opening is beta,
then, with their leading real amplitudes A,B,

    I_rho(theta)=kappa^2 beta/[4(q+1)]
        (A B'-B A')rho^(2q+2)+O(rho^(2q+3)).                (C1.23)

The coefficient follows from integral_sector sin(q phi)^2 dphi=beta/2.
The leading Wronskian is constant by its homogeneous first row, and is
mu(q)(ad-bc) when A=a cos(m theta)+b sin(m theta),
B=c cos(m theta)+d sin(m theta). A nonzero constant circulation is
consistent with the full-circle identity (C1.22). Periodicity supplies
no zero value for this constant. Later forced rows obey (C1.7), with
their radial cut carrying the derivative of the accumulated current.
