# F1 continuation01 — complete signed rows and the phase-rank question

AUTHOR CANDIDATE ONLY. No native submission or acceptance. The previous
F1/PROOF.md is preserved. The direct quota-continuation override, LIVE_STAGE
and CONTINUATION_01_TASK have actually been read; the old stop is superseded.

## 0. Fixed local hypotheses and complete field

Fix k,R>0, kappa=1/R, theta in R/(2pi Z), alpha in {pi/3,2pi/3},
eta=cos(3alpha), zeta=sin(alpha), v_1=(1,0), v_2=(cos(alpha),sin(alpha)),
and w_i the positive quarter-turn of v_i. The EXACT sheets are

    gamma_i(theta,t)=t v_i+f_i(theta,t)w_i,
    f_1=a_1t^4, f_2=a_2t^4+g(theta)t^5,
    g(theta)=epsilon cos(r theta), epsilon!=0, r a positive integer.

Here a_1,a_2 are real, D=a_2-eta a_1<0,
b=-8D/(kappa^3 zeta)>0 and mu(x)=sqrt(1/4+b(x+1)(x+2)).
There is an EXISTING n in {3,6,9,...} with mu(n) an integer, and
mu'(x)>=r/3+delta_slope for all x>=n, with delta_slope>0. Put
A_n={q>=n:q in 3N, mu(q) a positive integer}.

Every field used below is ALREADY jointly real analytic on a full-circle
real tube, with positive analytic radius after shrinking, and satisfies
both entire sheet equations and actual zero transverse jet below n.
The conjugated field V=sqrt(1-kappa X)U obeys

    P V=V_XX+V_YY+a(X)V_theta theta+c(X)V=0,
    a(X)=kappa^2/(1-kappa X)^2, c(X)=k^2+a(X)/4.

For the original-source application, use exactly the accepted X25
analytic entrance: the two original own-wall portions are these sheets
with their actual material/fluid sides, the full-circle designated
common-fluid collar lies in the unbounded common exterior, no other
original wall enters it, and the actual lower-jet condition holds.
No general smooth wall is assumed analytic. The common field is the
original U=p+s with p(x)=exp(ik d_inc dot x), coefficient ONE, and its
whole outgoing response s. Analytic extension inside material is only a
mathematical germ. Every identity below retains the full existing field.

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

For each small rho>0 in a fixed common collar, G_rho is a strictly
positive bilinear form on the REAL analytic two-wall solutions defined
on that collar: G_rho(u,u)>0 whenever u!=0.
This is strict positivity, not a uniform norm estimate on an infinite
dimensional analytic domain.

Proof. Its integrand is nonnegative. If the integral is zero, then Q_u=0
on an open part of wall2 on which t!=0 and g'!=0. The actual Dirichlet
trace is also zero. Its coordinate conormal is beta_2 Q_u, because all
tangential derivatives of that zero trace vanish; thus the full Cauchy
data are zero. On this analytic noncharacteristic wall, the Cauchy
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

There is a sharper whole-circle estimate in this exact cosine model.
If p>q, the only possible nonzero mixed integral is

    I_AB=-(pi epsilon^2 r^2/4)(ac+bd)
       when mu(p)-mu(q)=2r; otherwise I_AB=0.                (C1.21a)

This follows by expanding (g')^2=(epsilon^2 r^2/2)(1-cos(2r theta)).
The carrier sum is larger than 2r, while their difference is positive;
only the difference 2r can survive. By the strict slope and p-q in 3N,
the surviving case can occur only when p=q+3. Both cosine and sine
components occur in (ac+bd); neither Fourier sign is omitted.

In particular |I_AB|<=sqrt(I_A I_B)/2 when p>q, and

    D_qp >= (3/4)q^2p^2 I_A I_B/[(2q+4)(2p+4)]>0.          (C1.21b)

For a useful finite-dimensional form, put
d_u=q sqrt(I_A/(2q+4))rho^(q+2),
d_v=p sqrt(I_B/(2p+4))rho^(p+2). The matrix
diag(d_u,d_v)^-1 G diag(d_u,d_v)^-1 has diagonal 1+O(rho^2)
and off-diagonal of absolute value <=1/2+O(rho^2). Thus for some
positive radius depending on these two actual fields, and ALL real x,y,

    G_rho(xu+yv,xu+yv)
          >=(d_u^2 x^2+d_v^2 y^2)/4.                       (C1.21c)

The same-order case admits a constant real change of basis making the
two leading amplitudes orthogonal under the whole-circle weight. Its
normalized leading matrix is then the identity, and (C1.21c) also holds
after reducing the field-dependent radius. This is a concrete coercive
estimate on the TWO actual real phases, with degree-scaled norms.
It is not an estimate on arbitrary finite sums of meridian traces,
not a short-arc restriction bound, and not uniform over the full kernel.
Its entire left side remains delta B-M by (C1.11).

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

## 6. Exact discrete symmetries and the real-dimension question

Let K_R be the real vector space of EXISTING real analytic germs in the
printed exact model, with their actual lower-order vanishing. Work on a
common smaller symmetric radius/strip whenever finitely many germs are
combined. Let K_C be its complexification, equivalently the complex
analytic solutions of the real equations. No formal column is presumed
to belong to K_C.

There are three exact operations on the actual convergent fields:

    (T V)(theta,X,Y)=V(theta+2pi/r,X,Y),
    (R V)(theta,X,Y)=V(-theta,X,Y),
    (C V)(theta,X,Y)=conj(V(theta,X,Y)).                      (C1.24)

The last operation is on real coordinates and extends analytically.
All three preserve P, both complete walls, and actual vanishing order;
T^r=I, R^2=I, RTR=T^-1. The finite character projections

    Pi_j V=(1/r) sum_(s=0)^(r-1)
            exp(-2pi i j s/r) T^s V, 0<=j<r,                (C1.25)

therefore preserve the actual analytic kernel EXACTLY. This is a lawful
finite discrete symmetry, unlike treating an arbitrary angular Fourier
projection or theta differentiation as preserving the second wall.
It is only a local mathematical operation, not an additional physical
scattering field on an original unrotated exterior.
The real-space statements concern analytic fields/germs, and allow the
already stated common smaller domain. They do not assert that naive
conjugation of first-axis data preserves one arbitrarily fixed input
Banach radius. The finite theta-only projections themselves require no
new transverse analytic extension.

Pi_j retains exactly Fourier indices congruent to j modulo r. Both C
and R exchange characters j and -j; J=CR preserves each character.
If j is not congruent to -j and 0!=Z in Pi_j K_C, then Re Z and Im Z
are real-linearly independent. Otherwise Z would have constant phase,
so C Z would be a scalar multiple of Z; their distinct T eigenvalues
would force Z=0. In fact the first actual row of such Z contains only
ONE of the signs +/-mu(q), since the two residues are distinct. Its
leading angular determinant is consequently

    Im(conj(A_q)A_q')=+/-mu(q)|c_(q,+/-)|^2 !=0.             (C1.26)

There is no loss of a sign from the complete space: the conjugate
character carries the opposite sign and is also present. The statement
concerns an exact invariant component of an already existing field.

It follows that a bound dim_R K_R<=1, if true and nonvacuous, has the
following NECESSARY conditions:

* every nonselfconjugate character Pi_j K_C must be zero;
* T on the remaining real line must be +1, or -1 when r is even;
* R on that line must have one fixed parity;
* its actual first frequency must satisfy 2mu(q)=0 modulo r;
* no independent later-origin field in the same allowed character/parity
  may survive analytically.

The first four follow from the real one-dimensional representations of
T^r=R^2=I; the last follows from the proposed dimension itself. For odd
r the only possible character is j=0; for even r it is j=0 or r/2.
None of these vanishing assertions is supplied by the exact-cosine
hypotheses. In particular real coefficients, angular periodicity, and
J-realness do not imply real dimension at most one.

Within a selfconjugate character and fixed reflection parity, the first
row can indeed have constant phase: it is a scalar times a cosine or
sine. Independent later origins still carry independent phases, and
(C1.19)-(C1.20) detect them at their true later order. Suppressing them
would require a new analytic argument. This is a reduction of what the
dimension bound would have to prove, not a proof that K is nonzero or
that the desired bound is false for every admissible parameter set.

## 7. Full finite-truncation errors and all endpoint terms

Here are explicit safeguards for summing the rows or using their finite
jets in a multiplier argument. They also quantify exactly why a finite
row cannot be treated as a homogeneous full two-wall solution.

For arbitrary real smooth u,v put E_u=P u, E_v=P v and

    D_f u=f u_theta+f'u/2,
    C_f u=a(2f'u_theta theta+2f''u_theta+f'''u/2),
    J_f(u,v)=(1/2)[(D_f v) A grad u+(D_f u) A grad v
                            -u A grad(D_f v)-v A grad(D_f u)],
    A=diag(a,1,1) in coordinates (theta,X,Y),
    H_f(u,v)=a f'(u v_theta+v u_theta),
    S_f(u,v)=(1/2)[(D_f v)E_u+(D_f u)E_v
                                      -u D_f E_v-v D_f E_u].

The pointwise identities P D_f u=D_f E_u+C_f u and

    div[J_f(u,v)+e_theta H_f(u,v)]
       =a[2f'u_theta v_theta-f'''uv/2]+S_f(u,v)             (C1.27)

follow by direct differentiation. In deriving the second one, the entire
commutator is accounted for by

    -(u C_f v+v C_f u)/2
       =a[2f'u_theta v_theta-f'''uv/2]-partial_theta H_f.

Thus for a sector truncated in rho and, if wanted, in theta,

    integral_boundary [J_f+e_theta H_f] dot n
       =B_f(u,v)+integral_volume S_f(u,v).                  (C1.28)

The boundary here means the outer cut, inner cut if nonzero, BOTH true
walls, and BOTH angular caps if theta is restricted. On angular caps
the entire contribution is the endpoint difference of

    integral_D_rho(theta) a[
       f u_theta v_theta-f(u v_theta theta+v u_theta theta)/2
       +f'(u v_theta+v u_theta)/2-f''uv/2 ] dX dY.           (C1.29)

For a full period the cap terms cancel. They must be kept on an arc.

The raw cut flux also has its own exact conversion to (C1.10). Put
Z_f=f(u v_rho+v u_rho)/2, and let phi_-(theta),phi_+(theta) be the
actual cut endpoints. Over a theta interval [a_0,b_0],

    rho integral_cut J_f dot e_rho
      =M_f(u,v)-rho [integral_(phi_-)^(phi_+) Z_f dphi]_(a_0)^(b_0)
        +rho integral_(a_0)^(b_0)
              [Z_f(phi_+)phi_+'-Z_f(phi_-)phi_-']dtheta.     (C1.30)

Here the left side's integral uses dphi dtheta, without another factor
rho. The notation in (C1.30) explicitly supplies that area factor once.
For exact zero-wall fields the moving-endpoint products Z_f vanish.
They need not vanish for truncated fields. Even for exact fields the
angular-cap term on a proper interval need not vanish.

On either wall i write its actual trace defect b_u=u(theta,gamma_i)
and similarly b_v. The exact coordinate conormal is

    N_i u=(w_i-f_(i,t)v_i) dot grad_perp u-a f_(i,theta)u_theta
         =beta_i Q_(u,i)-f_(i,t) partial_t b_u
                                      -a f_(i,theta)partial_theta b_u,
    (D_f u)|wall_i=D_f b_u-f f_(i,theta)Q_(u,i).             (C1.31)

Consequently the COMPLETE wall density in (C1.28), with positive
dtheta dt and outward sign s_i, is

    s_i{ [(D_f v)N_i u+(D_f u)N_i v
                            -b_u N_i(D_f v)-b_v N_i(D_f u)]/2
                           -f_(i,theta)H_f(u,v) }|wall_i.  (C1.32)

Equations (C1.31)-(C1.32) include every trace-defect and conormal term.
When b_u=b_v=0 they reduce to -s_i f f_(i,theta)beta_i Q_u Q_v,
the wall term used in (C1.11). For a polynomial truncation one must not
make that reduction before bounding its defects.

For the one actual analytic field V, let V^[N]=sum_(d<=N)V_d.
Uniformly on a smaller fixed angular strip and real sector,

    V-V^[N]=O(rho^(N+1)),
    partial_theta^j(V-V^[N])=O(rho^(N+1)) for each fixed j,
    grad_perp(V-V^[N])=O(rho^N),
    E_N=P V^[N]=O(rho^(N-1)),
    b_N|wall_i=O(|t|^(N+1)),
    partial_t b_N=O(|t|^N), partial_theta b_N=O(|t|^(N+1)). (C1.33)

The PDE error has no terms of degree <=N-2 by the complete recurrence;
the missing degree-N+1 transverse coefficient can contribute at N-1.
This explains its exact order. Constants can depend on N, the actual
field and smaller domains. No unjustified uniformity in N is asserted.

For fields of first orders q,p, truncated at N_u,N_v, respectively,
the integrated volume error S_f and the error in the full wall/cut
identity relative to the exact fields are bounded by

    O(rho^(N_u+p+1))+O(rho^(N_v+q+1)).                     (C1.34)

This follows directly from (C1.33): the source is of orders N_u-1 and
N_v-1, while transverse volume supplies two powers of rho. Boundary
products have one transverse derivative and one power from their
measure. The explicit moving-endpoint products in (C1.30) are retained;
on a full period in this model phi_+'=O(rho^4), phi_-'=0 when the
first wall is the lower endpoint, so their bound is even smaller by
four powers than the estimate in (C1.34). Other sector labels give the
same estimate with the nonconstant endpoint in the corresponding slot.
These estimates are for a fixed finite truncation. Passing N to infinity
with a radius depending on N would need a new uniform estimate.

## 8. Why finite complete rows cannot force phase rank one

The accepted complete formal classification supplies, at any EXISTING
admissible q, the positive signed formal origin V^(q,+). Its real and
imaginary coefficientwise parts have leading rows cos(mu(q)theta)H_q
and sin(mu(q)theta)H_q. They are independent real formal solutions of
ALL PDE and both full wall equations. This is a pre-existing formal
test of a proposed implication, not a search for a physical example.

At any chosen finite order N these two polynomial jets satisfy exactly
the rows up to that order and have precisely the PDE-residual and wall
defect estimates in (C1.33). The analytic-tail estimates in the first
three lines of (C1.33) are NOT asserted for these formal objects. Their
first two-phase determinant is the nonzero
coefficient (C1.21), with a=d=1,b=c=0. All finite integrated Green and
forced angular identities above hold, with the printed residual terms.

Thus the finite complete angular rows impose no rank-one condition on
the first two signed amplitudes. A valid argument proving real dimension
at most one for the ACTUAL analytic kernel would have to use analytic
tail control or the original full physical source beyond these finite
identities. This says neither that the formal pair converges nor that
an actual nonzero kernel exists. The exact-cosine analytic-kernel
dimension bound remains UNPROVED.

## 9. Matrix monotonicity, with its complete nonconserved cut

There is one further exact identity for the actual field, useful when
connecting to a global physical consumer. On the wall let t=t_2(theta,rho)
be its signed radial endpoint and let Q=(Q_u,Q_v)^T. Differentiating the
positive wall integral gives the full matrix equation

    dG/d rho = integral_T (g')^2 |t|^5 beta_2
                   rho/|t+f_2 f_(2,t)| Q Q^T dtheta >=0.     (C1.35)

The denominator is nonzero for small nonzero rho since f_2=O(t^4).
The sign uses positive wall measure on either t branch. No bulk term
was discarded: the same formula is the derivative of delta B-M by
(C1.12), not the derivative of -M alone.

For the basis in §4,

    (G')_11=q^2 I_A rho^(2q+3)+O(rho^(2q+5)),
    (G')_22=p^2 I_B rho^(2p+3)+O(rho^(2p+5)),
    (G')_12=e_qp q p I_AB rho^(q+p+3)+O(rho^(q+p+5)),
    det G'=q^2p^2(I_A I_B-I_AB^2)rho^(2q+2p+6)
                                      +O(rho^(2q+2p+8)).   (C1.36)

The bracket is positive. For p=q this is the independent leading
angular pair. For p>q the two nonzero real harmonics have distinct
frequencies mu(p)>mu(q) and cannot be proportional on an interval;
weighted Cauchy--Schwarz is strict because (g')^2 is positive on open
intervals. Consequently G' is positive definite at sufficiently small
rho for the two independent real fields. Also (C1.19) gives

    d/d rho log det G=(2q+2p+8)/rho+O(rho).                  (C1.37)

These are exact local growth laws with controlled actual-field leading
terms. They do not set an outer value to zero, and neither a closed
angular loop nor two zero walls supplies that missing value.

## 10. Whole-candidate conclusion and first unpaid arrow

The integrated candidate comprises the complete signed angular rows
(C1.1)-(C1.9), the positive two-phase Gram/bulk/cut identity
(C1.10)-(C1.16), its explicit all-later-origin first determinant
(C1.17)-(C1.21), the circulation and exact character restrictions
(C1.22)-(C1.26), complete error/endpoint accounting (C1.27)-(C1.34),
and matrix monotonicity (C1.35)-(C1.37).

The original physical source forces the full rank-two alternative.
The local signed Green and angular equations accommodate it through
their exact transverse cut and forced lower-state loads. Therefore
this continuation does NOT establish dim_R K_R<=1 or K=0. The two
remaining sufficient routes must be distinguished: a kernel-wide bound
reducing K_R to one real line, with ALL character/parity/later-origin
exclusions in §6 paid; or an original-source estimate forcing
det(delta B-M)=0 for the one original field. The latter need not prove
a dimension bound for all local analytic germs. Neither route is paid.
Simply
discarding M, R_l^0, angular-cap terms, or finite-truncation defects
would contradict the displayed exact identities.

No arbitrary finite-sum short-arc lower bound was used; no independent
formal seed was assumed analytic; no actual source or original wall
was replaced. The full general X, N, CB and SC targets remain OPEN.
Every new assertion here is a helper candidate until native acceptance.
