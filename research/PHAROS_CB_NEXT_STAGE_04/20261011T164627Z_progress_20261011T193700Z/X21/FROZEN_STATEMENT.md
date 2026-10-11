# Full angular Goursat logarithms and a uniform analytic boundary map for supplied cone data

Let k,kappa>0, alpha in {pi/3,2pi/3}, eta=cos(3alpha),
zeta=sin(alpha)=sqrt(3)/2, and omega=exp(-2i alpha). Let a,a2,epsilon
be real, r>=1 an integer, and theta in T=R/(2pi Z). Set

    D=a2-eta a<0, b=-8D/(kappa^3 zeta)>0,
    g(theta)=epsilon cos(r theta),
    mu(t)=sqrt(1/4+b(t+1)(t+2)),
    L=kappa^2(partial_theta^2+1/4),
    lambda_p=-kappa^2 b(p+1)(p+2), T_p=L-lambda_p.

Fix an existing n in {3,6,9,...} with mu(n) a positive integer, and
delta>0 such that mu'(t)>=r/3+delta for every real t>=n. Write
A_n={q>=n:q in 3N and mu(q) is a positive integer}. An origin below
means q in A_n, sigma in {+1,-1}, m=mu(q), and
F(theta)=exp(i sigma m theta)/(2i). No infinitude of A_n is assumed.

All formal coefficients are complex trigonometric polynomials. In
independent transverse variables z,w the complete model is

    4V_zw+[k^2+(1-kappa(z+w)/2)^(-2)L]V=0,
    V(theta,t+i a t^4,t-i a t^4)=0,
    V(theta,e^(i alpha)(t+i a2 t^4+i g t^5),
            e^(-i alpha)(t-i a2 t^4-i g t^5))=0.

The canonical column at an origin is the formal solution with leading
F(z^q-w^q), zero lower coefficients, and degree-d Fourier support
|ell-sigma m|<=r floor((d-q)/3). Its existence and uniqueness, and
the independent two kernel coordinates at every later origin in the
full solution space, are those of fact c3b12ad171482057. These kernel
coordinates are not divided. Every canonical column is treated
separately when taking logarithms.

Define the exact first-wall coordinates and full coefficients

    Phi_+(x)=x+i a x^4, Phi_-(y)=y-i a y^4,
    Psi_+=Phi_+^(-1), Psi_-=Phi_-^(-1),
    JPhi=Phi_+'(x)Phi_-'(y), A=k^2 JPhi,
    B=JPhi[1-kappa(Phi_+(x)+Phi_-(y))/2]^(-2),
    W(theta,x,y)=V(theta,Phi_+(x),Phi_-(y)),
    xi(theta,t)=Psi_+(e^(i alpha)(t+i a2 t^4+i g t^5)),
    ups(theta,t)=Psi_-(e^(-i alpha)(t-i a2 t^4-i g t^5)),
    a_+=xi/(e^(i alpha)t), a_-=ups/(e^(-i alpha)t).

The inverse germs have their tangent-to-identity branches. Thus a_+,
a_- have constant term 1. Let

    I0 C=(1/4) integral_0^x ds integral_0^y dt C(theta,s,t),
    R0 C=(1/4) integral_y^x ds integral_0^y dt C(theta,s,t),
    G H=sum_(j>=0)[-I0(A+B L)]^j H,
    S h=sum_(j>=0)[-R0(A+B L)]^j[h(theta,x)-h(theta,y)],
    M_a h(theta,y)=-[S h](theta,0,y).

All products involving L are ordered differential composition before
wall substitution. These sums are coefficientwise finite.

For a series C=sum C_(u,v,ell)x^u y^v exp(i ell theta) define

    ||C||_(rho,tau)=sum |C_(u,v,ell)|rho^(u+v)exp(tau|ell|)

for rho>0,tau>=0. Use the same definition with the unused exponent
omitted for axis and wall series; ||C||_tau is the Fourier coefficient
l1 norm. A formal unit logarithm always means
Log(1+C)=sum_(j>=1)(-1)^(j+1)C^j/j for C of positive transverse
degree. No analytic nonvanishing premise is needed for a formal log.

The following conclusions constitute one result about this full model.

1. Complete two-branch equations and the one-axis reduction.

For a canonical column put h_+=W(theta,x,0), h_-=-W(theta,0,y),
Y_+=G h_+, Y_-=G h_-, and

    chi_+=q^(-1)Log(Y_+/(F x^q)),
    chi_-=q^(-1)Log(Y_-/(F y^q)).

Then W=Y_+-Y_-=F[x^q exp(q chi_+)-y^q exp(q chi_-)],
chi_+(theta,0,y)=chi_-(theta,x,0)=0, and, with

    Q_q(chi)=chi_theta^2+2i sigma(m/q)chi_theta
               +chi_thetatheta/q-b(1+3/q+2/q^2),

the full finite-q equations are

    4(1+x(chi_+)_x)(chi_+)_y+(4x/q)(chi_+)_(xy)
       +kappa^2 x B Q_q(chi_+)+x A/q^2=0,
    4(1+y(chi_-)_y)(chi_-)_x+(4y/q)(chi_-)_(xy)
       +kappa^2 y B Q_q(chi_-)+y A/q^2=0.

A and B have the same ordered arguments (x,y) in both equations.
The two complete wall equations are

    chi_+(theta,t,t)=chi_-(theta,t,t),
    Log a_+-Log a_-+chi_+(theta,xi,ups)-chi_-(theta,xi,ups)=0.

Together with the origin cone and leading normalization these equations
are equivalent to the canonical column. In particular both nonresonant
degree characters remain. In either branch

    [xy]chi_+=[xy]chi_-
      =[kappa^2 b(q+1)(q+2)-k^2]/[4q(q+1)].

Here the canonical pure coefficients at q+1,q+2 are zero; arbitrary
supplied axis data in assertion 4 need not have this vanishing.
In general
A(x,y)-A(y,x)=8i a k^2(x^3-y^3) and
B(x,y)-B(y,x)=8i a(x^3-y^3)+O(total degree 4).
For a=0, and only as the stated symmetric-case reduction, M_a=I and
chi_-(theta,x,y)=chi_+(theta,y,x) when the two axes are related by
the first wall. Epsilon need not vanish for this reduction.

For any H(theta,x,y), differentiation of its second-wall restriction
obeys the full rules

    (H|wall)_theta=H_theta+xi_theta H_x+ups_theta H_y,
    (H|wall)_thetatheta=H_thetatheta+2xi_theta H_thetax
       +2ups_theta H_thetay+xi_theta^2 H_xx
       +2xi_theta ups_theta H_xy+ups_theta^2 H_yy
       +xi_thetatheta H_x+ups_thetatheta H_y,

with all derivatives on the right evaluated at (theta,xi,ups).
For Z2=e^(i alpha)(t+i a2t^4+i g t^5),
xi_theta=Psi_+'(Z2)i e^(i alpha)g't^5 and
xi_thetatheta=Psi_+''(Z2)(i e^(i alpha)g't^5)^2
                  +Psi_+'(Z2)i e^(i alpha)g''t^5.
For ups the respective expressions use
W2=e^(-i alpha)(t-i a2t^4-i g t^5), Psi_-, and -i e^(-i alpha).
On the first wall the wall coordinates are theta independent.

For any positive-degree axis log f define h=F x^q exp(q f),
h_-=M_a h, and construct the two branches just specified. The expression

    B_(q,sigma)(f)=Log a_+-Log a_-
         +chi_+[f](theta,xi,ups)-chi_-[f](theta,xi,ups)

is a closed formal equation B_(q,sigma)(f)=0 for the single complete
canonical axis f. It does not assert an analytic inverse for this map.

2. Exact coordinate, derivative, and source identities.

Define the fixed joint change from fact 11da2d95328e9c19 by

    C0=kappa^3(b-1)/8-20eta zeta a,
    u=-C0/6-2epsilon(6b-r^2)cos(r theta)/[kappa eta zeta(9b-r^2)],
    v=2epsilon r sin(r theta)/[kappa eta zeta(9b-r^2)],
    phi(theta,z)=(theta+v(theta)z^3,z+u(theta)z^4), T h=h composed with phi.

The denominator is positive by the slope hypothesis. The exact log of
T(F z^q exp(q f)), after removing F z^q and dividing by q, is

    f_phi=Log(1+u z^3)+i sigma(m/q)v z^3
                      +f(theta+v z^3,z+u z^4).

Uniform bounds for f and f_phi on positive radii and strips imply one
another after fixed positive losses, uniformly in q,sigma; zero-strip
cone data first acquire a positive strip by a fixed radial loss.
The coefficient [z^3]f_phi is O(1/q) on every fixed angular strip for
canonical inputs. This is a first-coefficient statement only.

At a formal canonical solution f, for every positive-degree variation
varphi,

    D B_(q,sigma)[f](varphi)
       =[S(h varphi)](theta,xi,ups)/Y_-(theta,xi,ups).

The quotient is well-defined formally after extracting its common
leading factor F e^(-i q alpha)t^q. Away from a zero, the derivative
is the difference of the two separate branch ratios instead.
For an excess degree s>=1, the unshifted coefficient diagonal on a
variation varphi_s(theta)z^s is 2i sin(s alpha)varphi_s. For s=3j>0,
after eliminating both intervening nonresonant equations with all
lower coefficient equations retained, its delayed diagonal at degree
s+3 is, with p=q+s,

    -i e^(i s alpha) kappa zeta p/[4(p+1)(p+2)]
       *kappa^2[partial_theta^2+2i sigma m partial_theta
                          +b s(2q+s+3)].

On offsets |ell|<=rj the inverse of this diagonal has Fourier l1 norm
at most 20/[9kappa^3 zeta delta sqrt(b)j]. This includes s=3. The
diagonal controls no unspecified lower-degree load by itself.

For clarity the source operators in this assertion are defined as
follows. Put beta_wall=ups(theta,xi(theta,.)^(-1)(z)),
Cwall h=h(theta,beta_wall),
Jwall h=[R0(A+B L)S h](theta,z,beta_wall), E=I-Cwall-Jwall.
Let P keep degrees divisible by 3, Q=I-P keep both other characters,
and work on axes vanishing below n. Set

    U=(QEQ)^(-1)Q, H=P-UEP, Gamma=P-PEU, Sigma=PEH,
    gind_p=i eta kappa zeta p/[4(p+1)(p+2)],
    N=-gind(z partial_z)^(-1)z^(-3), Dcal=diag(T_p),
    E'=TET^(-1), U'=TUT^(-1), H'=THT_P^(-1),
    Gamma'=T_P Gamma T^(-1), Sigma'=T_P Sigma T_P^(-1),
    Dcal-Braw'=N Sigma'.

T_P is T restricted to P; (QEQ)^(-1) is its formal triangular inverse.
N acts only on the three-degree shifted resonant range. The exact
unit lower right-division factorization
Dcal-Braw'=(I-Z')(Dcal-R') is the one of fact d4f96bc7e23da36d:
each angular differential entry is divided on the right by T_p in
decreasing earlier p, passing its quotient through the entire earlier
equation; R' has order at most one in theta in each entry.
Thus for arbitrary complete forcing w' vanishing below n, E'h'=w'
is equivalent to all bottom conditions [Gamma'w']_d=0 for d<n+3 and

    (Dcal-R')a'=(I-Z')^(-1)N Pi_shift Gamma'w',
    h'=H'a'+U'w', a'=Ph'.

Pi_shift keeps resonant degrees at least n+3. A final normalized row
of degree M_cut needs the actual residual through M_cut+3. Before the
joint change w'=T w. Before reparametrizing the wall, w(theta,z) is
the actual second-wall forcing expressed using z=xi(theta,t). In
particular when factorization is available its full equation is
F[xi^q exp(q chi_+)-ups^q exp(q chi_-)]=w(theta,xi); it is zero only
for homogeneous canonical columns. No logarithm of an arbitrary
nonunit forcing or an arbitrary superposition of origins is asserted.

3. Two method tests, at precisely their stated scope.

Let c_q=2q(q+4)/[kappa eta zeta(q+3)], gamma_q=4c_q/(q+1), and for
s in {r,-r} put

    Delta_(q,s)=kappa^2[6b(q+3)-2sigma m s-s^2]>0,
    N_(q,s)=c_q kappa^2(-s^2-2sigma m s)
                  -gamma_q[k^2-kappa^2b(q+1)(q+2)].

The exp(i s theta) coefficient of the complete unprimed [z^3]f is
epsilon N_(q,s)/(2q Delta_(q,s)). Since
N_(q,r)-N_(q,-r)=-4c_q kappa^2 sigma m r is nonzero, epsilon!=0
makes this coefficient function nonconstant for every existing q and
both signs. Scalar angular separation after removing F therefore fails.

On the axis cone |ell|<=r floor(s/3), the operator
q^(-1)partial_theta^2 is unbounded in the same fixed ||.||_(rho,tau)
norm, even for a fixed existing q: the unit-norm monomials
rho^(-3j)e^(-tau rj)z^(3j)e^(i rj theta) have output norm r^2 j^2/q.
For 0<loss<tau, its norm from strip tau to tau-loss is at most
4/(e^2 q loss^2). For 0<rho'<rho and tau>=0 its cone norm with
that radial loss is at most 4r^2/[9e^2 q log(rho/rho')^2]. These are
operator tests; no divergence of a canonical column follows from them.

4. Uniform analytic Goursat logs and the full paired boundary map for
supplied data.

Let c=r/3. For R>0 and tau>=0 let X_(R,tau) be the closed complex
Banach space of axis series f=sum_(u>=1,ell) f_(u,ell)z^u exp(iell theta)
with |ell|<=c u on the support and finite norm ||f||_(R,tau).
In particular every f has zero transverse constant term. For every
M>=0 there are rho>0 and C<infinity, depending only on the fixed
model data n,delta,k,kappa,a,a2,epsilon,r, R,tau,M, such that for any
origin and any f_+ in this space of norm at most M the formal branch
G(F x^q exp(q f_+)) has normalized log chi_+ with

    supp chi_(+,u,v) subset {|ell|<=c u},
    ||chi_+||_(rho,tau)<=C.

For independently supplied f_- of norm at most M the branch
G(F y^q exp(q f_-)) has |ell|<=c v and the same bound. These are
common positive radii, uniform in the actual origins, signs, data and
all Taylor cutoffs. The actual analytic branches are zero-free after
division by F x^q or F y^q, and equal exp(q chi_+) or exp(q chi_-).

Here is an explicit q-independent majorant furnishing the constants.
For nonnegative variables x,y set

    J#=(1+4|a|x^3)(1+4|a|y^3), A#=k^2 J#,
    B#=J#[1-(kappa/2)(x+y+|a|(x^4+y^4))]^(-2),
    beta=sqrt(b), c_b=3beta/2+1/2, M_m=beta+c_b/n,
    b_*=b(1+3/n+2/n^2),
    Fmaj(x,y,p)=x[A#/n^2+kappa^2 B#
                  (b_*+(2c M_m+c^2)p+c^2p^2)]/[4(1-p)].

The unique formal solution with nonnegative coefficients of

    H_y=Fmaj(x,y,xH_x), H(x,0)=M x/(R-x)

is analytic on a positive polydisc depending only on these fixed
quantities. It coefficientwise majorizes the Fourier l1 coefficients
of chi_+; H(y,x) does so for chi_-. One may choose any sufficiently
small rho in this polydisc and C=H(rho,rho). The mixed derivative
in the exact equation is essential: with D_x=x partial_x and
L_q=1+D_x/q, on the directional cone the coefficientwise estimate is

    [L_q^(-1)(x B chi_thetatheta/q)]#
                         <=c^2 x B# D_x H.

The inverse acts on the entire product: its coefficient from an input
x^u0 with angular index ell and output exponent u>=u0+1 is
ell^2/(q+u)<=c^2 u0. The minus-branch assertion exchanges the
distinguished exponent only, not the ordered coefficients A,B.

For a supplied pair of sum norm at most M, form both independent
branches and define

    C1(f_+,f_-)=chi_+(theta,t,t)-chi_-(theta,t,t),
    C2(f_+,f_-)=Log a_+-Log a_-
                    +chi_+(theta,xi,ups)-chi_-(theta,xi,ups).

There are a common wall radius s0>0, a finite bound C_out, and a
finite Lipschitz constant L_out depending only on the displayed fixed
data and R,tau,M, for which this pair-valued map is complex Banach
analytic on an open neighborhood of that closed input ball and

    ||C1||_(s0,tau)+||C2||_(s0,tau)<=C_out,
    ||C(f)-C(g)||_(s0,tau;sum)<=L_out||f-g||_(R,tau;sum)

for all supplied pairs f,g in the ball, uniformly in q,sigma and
the coefficient cutoffs. One obtains such constants by applying the
majorant with M+2, taking strict positive output radius margins,
and choosing s0 so that the coefficient norms of xi,ups are strictly
smaller than the resulting rho and ||a_+-1||,||a_--1||<1/2.
No infinite sequence of losses is used. The finite transverse cutoffs
are continuous polynomials in finitely many input coefficients, their
tails converge uniformly on the enlarged ball on this same smaller
output domain, and their Cauchy integrals give the convergent Banach
Taylor expansion and the uniform derivative estimate.

When tau=0, for any fixed t0>0 the directional support gives positive
angular strip t0 after the further fixed distinguished radial loss
rho -> rho exp(-c t0). For the paired wall map shrink both transverse
radii this way before selecting s0, and use ||g||_(t0)=|epsilon|e^(r t0)
in the wall bound. Thus the analytic interpretation never uses a
negative strip. For a=0 the same supplied f on both axes gives the
closed one-axis map B_(q,sigma) with these analytic estimates. For
general a, the analytic assertion here concerns the supplied pair;
it does not infer a bound for Log(M_a h/(F y^q))/q from a field bound.

5. Conditional relation to the canonical target.

If the particular canonical plus-axis logs satisfy
||f||_(R,tau)<=M at common R>0,tau>=0 uniformly in q,sigma, then
||h||_(R,tau)<=R^q exp(qM+tau m)/2. The cone buys a positive strip
when necessary. The fixed-loss S, coordinate inverses, joint change
and physical multiplier (1-kappa X)^(-1/2), where X=(z+w)/2 in the
original coordinates, then give uniform bounds for both complete pure
columns and their full PDE reconstruction. Equivalently they give
the sufficient complete signed-column estimate of fact 652aba28e912217b
with all signs and later independent origins retained; finite input
arrays are handled by linearity after the complete signed columns are
summed. The log bound is sufficient, not claimed necessary.

Assertion 4 does not put the canonical formal zero of (C1,C2) into
any common analytic input ball and supplies no analytic inverse for
its delayed boundary equation. The full lower-degree nonlinear load
remains to be bounded. These statements are local to the exact model,
and assert no general N/X/CB/SC uniqueness theorem, scattering field,
new origin, or physical counterexample.
