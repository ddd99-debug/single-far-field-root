# A2 continuation01: inner matching and the real two-wall quadratic

Advice/source-author candidate only. No native submission or acceptance.
The latest direct human override and its two named control records have
actually been read. The former absolute stop is superseded; no replacement
deadline is imposed. The original A2 body is preserved unchanged.

We retain its original strictly nested CB hypotheses and notation. Put
L=Delta+k^2, u=U_- on Omega, p=exp(ik d.x), T=partial_d-ik,
e=p^2 conjugate(u)-u, f=4ik p^2 conjugate(Tu), and
kappa_+=p^2 conjugate(r)-r. The full outgoing Dirichlet Green kernel of
G_- is G_-. Write S for its complete outer-wall single-layer trace.

The starting identities, which are candidates in the preserved A2 body,
are

    S r = S conjugate(r) = 0,
    W=G_-(kappa_+ delta_Gamma+),  V=G_-(1_Omega f),
    1_Omega e=W-V,
    Re(V,f)-Re(W,f)=4 k^2 ||u||_Omega^2.

In particular with H=Re G_-, beta=Im(conjugate(p) r),

    Re(W,f)=4 integral_Gamma+^2 H(x,z)
                    cos(k d.(z-x)) beta(x) beta(z),
    integral_Gamma+ beta = -k/(16 pi^2) ||F||_S2^2 < 0.

For B=r(x)conjugate(r(z)), t=d.(z-x), the same full boundary work is

    integral_Gamma+^2 H [(cos(2kt)-1) Re B - sin(2kt) Im B].

Both factors in the sine product reverse under x/z exchange, so that
term is symmetric and will be retained. Also, with delta=d.nu_+,
j_(r/p)=Im(conjugate(r) grad_Gamma+ r)-k|r|^2 d_T,

    integral_Gamma+ delta d_T.j_(r/p)
       =E_D+k integral_Gamma+ delta^3 |r|^2.

The continuation will test concrete sign implementations against the
complete inner-wall response, then derive a different estimate. These
starting identities alone establish no contradictory inequality.

## 1. A particular universal sign implementation fails

One possible implementation would assert that the real outgoing
inner-Dirichlet volume Green form is nonpositive after imposing ALL
shell compatibility conditions. That statement is false, with the
original geometry and k held fixed. This is a test of an operator claim,
not a new physical source or counterpair.

Take a nonzero real smooth w compactly supported in a small ball in
Omega and let g=Lw. Green against every shell eigenfunction gives
Pi g=0. The outgoing Dirichlet Green potential of g on G_- is exactly
-w, since its equation is L(-w)=-g and it vanishes near BOTH walls and
near infinity. Therefore

    Re(G_- g,g)=||grad w||^2-k^2||w||^2.             (C1.1)

Choose w(x)=psi((x-x0)/epsilon), for any fixed nonzero real compact
smooth psi supported in a unit ball. The right side is

    epsilon ||grad psi||^2-k^2 epsilon^3||psi||^2>0

for sufficiently small positive epsilon. This is an analytic scaling
argument, not computation or a physical radius/root search. The test
has zero complete Cauchy data near both walls, includes the ENTIRE
shell kernel, and has zero far field. Thus kernel compatibility,+inner matching and radiation alone cannot justify that universal
nonpositive volume-form step. It does not refute a statement restricted
to the actual f=4ik JTu, and does not settle its sign.

## 2. A different estimate: positive kernel with both inner and outer costs

Fix any ball B_R containing closure(D_+) in its interior, and set
X=B_R minus closure(D_-). This is only an auxiliary bounded domain;
no artificial boundary condition is placed on the physical field.
Let R_0=(-Delta_D,X)^(-1), with ZERO trace on Gamma_- and S_R.
It exists by the positive Dirichlet form and Poincare inequality.
Its real symmetric kernel is denoted K_0. Every constant below depends
on this fixed original geometry and chosen R; no uniform smallness is
asserted. No Helmholtz resonance is inverted by R_0.

Set g=p^-1 u=a+ib, with a,b real, and extend a,b by zero from Omega
into X, denoting the extensions a_0,b_0. They belong to H_0^1(X).
Define the ACTUAL complete outer-wall source components

    alpha=Re(conjugate(p) r), beta=Im(conjugate(p) r).

Their exact equations, including every outer-wall point, are

    -Delta a_0=-2k partial_d b_0+alpha delta_Gamma+,
    -Delta b_0= 2k partial_d a_0+ beta delta_Gamma+.   (C1.2)

The inner-wall conormals remain boundary conormals of X; they are not
interior deltas. The derivatives on the right are L2 functions, since
the zero traces make the extensions H1. The signs follow from
Delta a=2k partial_d b and Delta b=-2k partial_d a, and from
Delta(1_Omega b)=1_Omega Delta b-beta delta_Gamma+ in the open set X.

For a real surface density sigma define

    Y_sigma=R_0(sigma delta_Gamma+),
    Q_0(sigma,tau)=integral_X grad Y_sigma . grad Y_tau,
    Q_0(sigma)=Q_0(sigma,sigma).

The surface source is a bounded H_0^1(X) dual functional by the trace
bound, so these definitions apply directly to the actual smooth
alpha,beta. Also put

    Z_a=R_0(2k partial_d a_0),
    Z_b=R_0(2k partial_d b_0).

Equation (C1.2) is the exact full-domain representation

    a_0=Y_alpha-Z_b,       b_0=Y_beta+Z_a.           (C1.3)

Because a_0 and b_0 have zero trace on Gamma_+,

    integral_X grad a_0 . grad Y_sigma
      =integral_X grad b_0 . grad Y_sigma=0          (C1.4)

for EVERY such sigma. In particular the entire wall response is
orthogonal, in this POSITIVE auxiliary energy, to the compact actual
quadratures. This is not orthogonality in the outgoing Helmholtz form.

The full shell eigen-equation gives

    ||grad a||^2=||grad b||^2=k^2 N,
    integral_Omega grad a . grad b=0,
    N=||u||^2=||a||^2+||b||^2.                       (C1.5)

To check this without a phase or simplicity assumption, the gauge
equation is Delta g+2ik partial_d g=0 and g has zero complete trace.
Its bilinear test against g gives integral grad g.grad g=0. Also
(u,partial_d u)=0 follows from L((d.x)u)=2 partial_d u and Green with
u. Hence integral|grad g|^2=2k^2 N, proving all of (C1.5).

Let P be the orthogonal projection in real L2(X;R3) onto
{grad z:z in H_0^1(X)}. That subspace is closed by Poincare. Put

    S_a=||(I-P)(a_0 d)||^2,
    S_b=||(I-P)(b_0 d)||^2.

The weak equations for Z_a,Z_b give

    grad Z_a=-2k P(a_0 d),
    grad Z_b=-2k P(b_0 d).

Combining this with (C1.3)--(C1.5) yields the exact actual-source costs

    Q_0(beta)+k^2 N=4k^2(||a||^2-S_a),
    Q_0(alpha)+k^2 N=4k^2(||b||^2-S_b).              (C1.6)

Thus, in particular,

    0<=Q_0(beta)<=k^2(3||a||^2-||b||^2),
    0<=Q_0(alpha)<=k^2(3||b||^2-||a||^2).           (C1.7)

The nonnegative remainders S_a,S_b are specified projections of the
ACTUAL fields. They have not been discarded in (C1.6).

## 3. The original plane pays a strictly positive capacity cost

Let eta be the unique minimizer of integral_X |grad eta|^2 among real
H_0^1(X) functions with trace one on the WHOLE Gamma_+. The admissible
set is nonempty by a smooth cutoff and closed by the trace theorem.
Projection in the Dirichlet Hilbert space gives the minimizer. Define

    Cap=integral_X |grad eta|^2>0.

This is a condenser capacity with zero potential on both Gamma_- and
S_R. It contains the full original inner-wall response. It is neither
the free-space capacity nor a new physical experiment. Since

    integral_Gamma+ sigma
       =integral_X grad eta . grad Y_sigma,

Cauchy--Schwarz gives Q_0(sigma)>=(integral sigma)^2/Cap for every
real sigma. Original-source FF4 representation gives

    integral alpha=-Re F(d),
    integral beta=-Im F(d)=-gamma ||F||_S2^2<0.

Consequently the new complete inequalities are

    (Im F(d))^2/Cap
      <=Q_0(beta)=k^2(3||a||^2-||b||^2)-4k^2 S_a,
    (Re F(d))^2/Cap
      <=Q_0(alpha)=k^2(3||b||^2-||a||^2)-4k^2 S_b. (C1.8)

In particular

    |F(d)|^2/Cap+4k^2(S_a+S_b)<=2k^2 N.            (C1.9)

This controls both actual source quadratures, with the nonzero optical
term retained. It is a necessary original-pair inequality; no upper
bound on N making it contradictory has yet been proved.
