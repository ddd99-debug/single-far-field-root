started_at_utc: 2026-10-11T19:26:45.535157+00:00
command: /home/ddd/src/Pharos/runtime/venv/bin/codex exec --model gpt-6-astra --config 'model_reasoning_effort="max"' -C /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier --skip-git-repo-check -c 'mcp_servers.pharos={command="python3",args=["-m","pharos.gateway"],env={PHAROS_ROLE="verifier"}}' --dangerously-bypass-approvals-and-sandbox -

OpenAI Codex v0.153.4
--------
workdir: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
model: gpt-6-astra
provider: openai
approval: never
sandbox: danger-full-access
reasoning effort: max
reasoning summaries: none
session id: 01a12c6e-931d-7d01-bb09-113a345c7c09
--------
user
Run_id: 20261011T192645Z_542195ea0aac. Statement: # Full angular Goursat logarithms and a uniform analytic boundary map for supplied cone data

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
. Proof:
# Proof of the full angular supplied-data theorem

This is one whole candidate, with no claim of acceptance before the native
verifier returns. Its dependencies are the actual accepted facts
acf7acdfa8c9fb8b, 652aba28e912217b, c3b12ad171482057,
11da2d95328e9c19, and d4f96bc7e23da36d. No unverified advice is a premise.
No external theorem is imported.

The complete preceding author manuscript is embedded below, byte for byte.
Its opening status and round20 submission-limit sentences describe its
historical creation; they do not assert the current review's outcome.
Its mathematical arguments are part of this proof. The supplements after
the source make the norm, coefficient-cutoff, analytic dependence, and
delayed-current-row details explicit. All its mathematical conclusions are
retained at their stated scope. No source bytes have been edited.

Interpretation conventions, fixed before reading the source:
* The F in its sections1--8 is exp(i sigma mu(q)theta)/(2i), whereas
  Fmaj in section9 is the nonnegative scalar majorant.
* The source's f' in equation(20) means the normalized axis log f_phi.
  Its f'wall means w', the complete primed forcing in the statement.
* Its single inverse N is applied only after Pi_shift and after every
  bottom compatibility condition. Dcal and R' have the definitions in
  the statement and accepted d4f96bc7e23da36d.
* Its phrase comparing the theta-independent scalar system with fact
  d4f96bc7e23da36d means their common subfamily a=0,epsilon=0,
  alpha=2pi/3, with the rescaling printed in that fact. It imports no
  unproved scalar identification outside that subfamily.
* MAIN06 is only the name of a motivating bound. The displayed
  inequality C0+C1q and its equivalence to a normalized bound are proved
  by division by q>=n; no advice file is a mathematical premise.
* In analytic conclusions all evaluated radii lie strictly inside a
  larger convergence domain. Replacing a displayed non-strict radius
  bound by a smaller positive radius is allowed, uses fixed losses
  independent of q, and is made quantitative below.
* A canonical branch has its canonical zero lower pure coefficients.
  The separate supplied-data theorem permits any zero-constant cone
  axis datum and makes no such additional vanishing assumption.

===== BEGIN BYTE-EXACT SOURCE MANUSCRIPT =====
# Full angular branch/log system for the complete circular model

Author max2, round20 continuation AFTER the terminal whole review.
AUTHOR DERIVATION, UNVERIFIED, NOT IN THE ACCEPTED PAYLOAD.
The only round20 native fact is d4f96bc7e23da36d. Its allocated turn
has been released. There is no authorization for another submission.

This is one self-contained continuation toward the COMPLETE signed
canonical-column estimate, not a proof of that estimate. Accepted inputs:
acf7acdfa8c9fb8b (full two-axis Goursat reconstruction),
652aba28e912217b (first-wall S and full E, with fixed-loss estimates),
c3b12ad171482057 (existing origins and full formal cone classification),
11da2d95328e9c19 (joint analytic map, full forced conjugacy).
The already accepted scalar organization in d4f96bc7e23da36d is a
consistency check; the angular equations below are derived directly.

## 1. Entire model and two different branch axes

Fix precisely the original model parameters:
k,kappa>0, alpha in{pi/3,2pi/3}, eta=cos(3alpha),
zeta=sin(alpha), real a,a2,epsilon, integer r>=1,
D=a2-eta a<0, b=-8D/(kappa^3 zeta)>0,
g(theta)=epsilon cos(r theta), theta in R/(2pi Z).
Let n in3N be an EXISTING origin with mu(n) a positive integer,
mu(x)=sqrt(1/4+b(x+1)(x+2)), and assume
mu'(x)>=r/3+delta for all x>=n, delta>0.
For q in A_n={q>=n:q in3N,mu(q) a positive integer}, put
m=mu(q), sigma in{+1,-1}, F(theta)=exp(i sigma m theta)/(2i).

No new q or frequency is chosen. q labels an existing canonical column,
whose later independent kernels are zero; in the full solution space
those later kernels remain the other independent input columns.
The arguments below apply to EVERY such q and BOTH sigma.

Use the accepted exact first-wall coordinates

    Phi_+(x)=x+i a x^4, Phi_-(y)=y-i a y^4,
    JPhi=Phi_+'(x)Phi_-'(y),
    A(x,y)=k^2 JPhi,
    B(x,y)=JPhi[1-kappa(Phi_+(x)+Phi_-(y))/2]^(-2).

The full first-wall field W obeys

    4 W_xy+(A+B L)W=0, L=kappa^2(partial_theta^2+1/4),
    W(theta,t,t)=0.                                      (1)

This includes the entire metric/conjugated curvature potential; it is
not the principal symbol. The physical field is recovered by the exact
inverse Phi coordinates and multiplier (1-kappa X)^(-1/2), as in the
accepted facts. No transverse coefficient of A or B is discarded.

Its second wall is the ENTIRE graph

    xi(theta,t)=Psi_+(exp(i alpha)(t+i a2 t^4+i g(theta)t^5)),
    ups(theta,t)=Psi_-(exp(-i alpha)(t-i a2 t^4-i g(theta)t^5)), (2)

where Psi_+,Psi_- are the inverse Phi germs.

Let h_+(theta,x)=W(theta,x,0) and h_-(theta,y)=-W(theta,0,y).
Both have leading F times their qth power. The sign in h_- is part
of this definition. These two full pure axes are NOT assumed equal.
For a!=0 the functions A and B are generally not symmetric under
x<->y. For example,

    A(x,y)-A(y,x)=8i a k^2(x^3-y^3),
    B(x,y)-B(y,x)=8i a(x^3-y^3)+O(total degree4).           (3)

Thus transposing a solution need not preserve (1). A single scalar
branch and its transpose cannot simply be assumed in the general case.

Let I0 C=(1/4) integral_0^x ds integral_0^y dt C(theta,s,t).
Define the FULL Goursat operator

    Gcal H=sum_(j>=0)[-I0(A+B L)]^j H,
    Y_+=Gcal h_+(theta,x), Y_-=Gcal h_-(theta,y).           (4)

Every angular derivative acts on all coefficients to its right before
any wall evaluation. I0 raises each transverse exponent by at least1;
the sums are finite in every coefficient. The same integration proof
as in fact acf7acdfa8c9fb8b gives

    W=Y_+-Y_-,                                         (5)

because both sides have the same two axes and solve the full PDE (1).
No separation in theta is asserted: g couples Fourier modes through
the complete wall equations, and those modes occur in h_+,h_- and Y_±.

I0 and multiplication by A,B never reduce a transverse exponent, and
theta derivatives do not change either exponent. Hence
Y_+ is divisible by x^q and Y_- by y^q. Their quotients by F x^q,
F y^q have constant term1, respectively. Define the FORMAL scalar logs

    chi_+=(1/q)Log(Y_+/(F x^q)),
    chi_-=(1/q)Log(Y_-/(F y^q)).                          (6)

The coefficients belong to the commutative algebra of periodic
trigonometric polynomials; Log(1+C)=sum_(j>=1)(-1)^(j+1)C^j/j.
Each coefficient is a finite sum. Since all integrated corrections
have one additional x in the plus branch or y in the minus branch,

    chi_+(theta,0,y)=0, chi_-(theta,x,0)=0.               (7)

No zero-free analytic neighborhood is presumed in this formal argument.
The complete field is now an IDENTITY, not a WKB ansatz:

    W=F[x^q exp(q chi_+)-y^q exp(q chi_-)].              (8)

## 2. Exact angular equations, including the finite-q terms

Define, for any scalar formal chi,

    Q_(q,sigma)(chi)=
       chi_theta^2+2i sigma(m/q)chi_theta
       +(1/q)chi_thetatheta-b(1+3/q+2/q^2).              (9)

Then the two full PDEs equivalent to the Goursat branches are

    4(1+x(chi_+)_x)(chi_+)_y
       +(4x/q)(chi_+)_(xy)
       +kappa^2 x B Q_(q,sigma)(chi_+)+x A/q^2=0,       (10+)

    4(1+y(chi_-)_y)(chi_-)_x
       +(4y/q)(chi_-)_(xy)
       +kappa^2 y B Q_(q,sigma)(chi_-)+y A/q^2=0.       (10-)

The functions A,B in BOTH equations have the SAME ordered arguments
(x,y). They are not silently transposed.

Here is a direct derivation fixing every coefficient and sign.
For Y_+=F x^q exp(q chi), one has

    Y_xy/Y=q^2(1/x+chi_x)chi_y+q chi_xy,
    (partial_theta^2+1/4)Y/Y
       =q^2 chi_theta^2+2i sigma m q chi_theta
          +q chi_thetatheta-m^2+1/4.

Use m^2-1/4=b(q+1)(q+2) and multiply the PDE by x/q^2.
The possible 1/x has canceled in (10+). The minus equation follows by
differentiating y^q explicitly; this interchanges only the displayed
transverse derivative factors, not A or B. Every term at finite q
remains, including A/q^2, -3b/q, -2b/q^2 and chi_thetatheta/q.

An equivalent equation BEFORE taking logarithms, useful for auditing
angular order, is obtained by U_+=Y_+/(F x^q):

    4(q+x partial_x)partial_y U_+
      +x[A+B kappa^2((partial_theta+i sigma m)^2+1/4)]U_+=0. (11)

The products in (4) and (11) are differential composition, not evaluation
of L at the initial frequency. Replacing L by its initial eigenvalue
would lose the chi_theta terms in (9), even though the PDE coefficients
themselves are independent of theta.

As an initial coefficient check, use the accepted vanishing of the
canonical pure coefficients at q+1 and q+2. Together with (7), this
removes linear terms in chi_+; (10+) alone would NOT exclude an
arbitrarily prescribed linear pure-axis datum. The mixed coefficient is

    [xy]chi_+=[kappa^2 b(q+1)(q+2)-k^2]/[4q(q+1)].      (12)

The same value holds for chi_-. This follows by inserting chi=c xy
and A(0,0)=k^2,B(0,0)=1 into (10+); the terms linear in x have
4c x+(4c/q)x+[k^2-kappa^2b(q+1)(q+2)]x/q^2=0.
It reduces to the accepted dimensionless scalar coefficient after
Z=kappa x,W=kappa y. Angular contributions first involve the actual
higher coefficients; they are not put to zero by (12).

## 3. Both complete wall equations

At the straight first wall, (8) gives the exact log identity

    chi_+(theta,t,t)=chi_-(theta,t,t).                  (13)

For the second wall define its two units

    a_+(theta,t)=xi(theta,t)/(exp(i alpha)t),
    a_-(theta,t)=ups(theta,t)/(exp(-i alpha)t).

They both have constant term1. Because q in3N and
alpha in{pi/3,2pi/3}, exp(2i q alpha)=1. Dividing the second-wall
equality in (8) by its nonzero leading formal factor and applying
the formal logarithm gives EXACTLY

    Log a_+-Log a_-
       +chi_+(theta,xi,ups)-chi_-(theta,xi,ups)=0.       (14)

All g(theta) terms and all inverse-Phi coefficients are in (2),(14).
The two nonresonant degree characters are in the full axes inside
(6); neither character has been projected away in taking this log.

Conversely, suppose chi_± are formal positive-degree series satisfying
(7),(10±),(13),(14) with the canonical leading term and origin cone.
The two fields in (8) solve (1), and the exponential versions of
(13),(14) impose both full zero wall traces. The origin-cone uniqueness
of fact c3b12ad171482057 then identifies their difference with the
given canonical field, with no later true kernel divided.
Uniqueness of the individual Goursat problems identifies the branches
once their axes are specified. This is an exact formal presentation
of the canonical column; it asserts no analytic solution of this
new nonlinear boundary system.

For theta-dependent wall evaluation, the angular derivatives in (10±)
MUST be applied before evaluation. If H(theta,x,y) is any branch
coefficient function, the chain rule is

    partial_theta H(theta,xi,ups)
      =H_theta+xi_theta H_x+ups_theta H_y,
    partial_theta^2 H(theta,xi,ups)
      =H_thetatheta+2xi_theta H_thetax+2ups_theta H_thetay
       +xi_theta^2 H_xx+2xi_theta ups_theta H_xy
       +ups_theta^2 H_yy+xi_thetatheta H_x
       +ups_thetatheta H_y,                            (15)

where every H derivative on the right is evaluated at(theta,xi,ups).
For Z2=exp(i alpha)(t+i a2t^4+i g t^5),

    xi_theta=Psi_+'(Z2) i exp(i alpha)g' t^5,
    xi_thetatheta=Psi_+''(Z2)[i exp(i alpha)g't^5]^2
                   +Psi_+'(Z2)i exp(i alpha)g''t^5.    (16)

For ups replace Psi_+,Z2,i exp(i alpha) by
Psi_-,W2,-i exp(-i alpha), respectively. Thus retaining theta
derivatives of the wall produces the full g',g'' and mixed derivatives,
with no commuting of a wall substitution past L.

## 4. A closed equation on ONE complete axis, without an extra bulk obligation

The accepted S solves the entire first-wall problem for any plus
axis h. Define the linear pure-axis map

    M_a h(theta,y)=-[S h](theta,0,y).                   (17)

It has identity leading diagonal and retains all theta derivatives
from the full S. It is determined by the stated coefficients A,B;
it is not a freely chosen minus input. Given a single formal axis
log f(theta,x) with positive degree, put

    h_+=F x^q exp(q f), h_-=M_a h_+,
    Y_+=Gcal h_+, Y_-=Gcal h_-,
    chi_± as in(6).                                   (18)

The exact first-wall identities and Goursat uniqueness imply
Y_+-Y_-=S h_+, so (13) holds identically. Equations(4),(17),(18)
are a coefficientwise finite prescription in f; no unknown bulk
function remains outside this prescription. Therefore

    B_(q,sigma)(f)=Log a_+-Log a_-
         +chi_+[f](theta,xi,ups)-chi_-[f](theta,xi,ups)=0 (19)

is an exact CLOSED nonlinear equation for the ONE complete pure axis
log f. The operator Gcal and M_a are full operators, not a finite
Taylor approximation. The coefficientwise definition of B does not
give a uniform bound for an analytic inverse.

The target is: fixed rho,tau>0 and M<infinity independent of q,sigma
such that the particular complete canonical f satisfies
||f||_(rho,tau)<=M. This implies
||h_+||_(rho,tau)<=rho^q exp(qM+tau m)/2.
Then the accepted first-wall S, joint map/inverse and physical
coordinate estimates control the whole field and both axes with
fixed losses. No separate estimate on chi_± away from the pure axis,
or on h_-, is needed after this complete plus-axis bound.

The nonlinear system (19) is per canonical column. An arbitrary sum
of different origin columns can have a vanishing leading angular
coefficient and need not possess this logarithm. We do NOT take the
logarithm of that sum. Once the uniform column bounds hold, the
weighted l1 estimate for all finite input arrays follows by linearity
and the triangle inequality. All later origins and both signs remain.

## 5. Exact passage to the accepted primed axis and preservation of sources

Let u,v be the fixed functions in accepted11da2d95328e9c19 and
phi(theta,z)=(theta+v(theta)z^3,z+u(theta)z^4). For
h_+=F z^q exp(q f(theta,z)), direct substitution yields the EXACT identity

    f'(theta,z)=Log(1+u(theta)z^3)
       +i sigma(m/q)v(theta)z^3
       +f(theta+v(theta)z^3,z+u(theta)z^4),             (20)
    Tphi h_+=F z^q exp(q f').

There is no q-independent phase assumption. The identity follows
by multiplying three formal units and using their scalar logarithms.
At the first pure excess degree3, the accepted normalized coefficient
gives [z^3]f'=O(1/q), uniformly in both signs and existing origins;
no extension of this one coefficient to all degrees is assumed.

The bounded ratio m/q<=sqrt(b)+(3sqrt(b)/2+1/2)/n and the accepted
fixed-loss coordinate estimates imply: a uniform positive-radius,
positive-strip bound on f yields such a bound on f', and conversely,
after fixed losses. For the inverse map
psi(theta,z)=(theta+Ainv(theta,z),z(1+Binv(theta,z))),
the inverse formula is
f=Log(1+Binv)+i sigma(m/q)Ainv+f' composed with psi.
Take a radius where ||Binv||<1 to bound its logarithm by the convergent
scalar sum. The analogous forward bound uses ||u z^3||<1.
Thus MAIN06's sufficient bound on the complete unscaled log q f'
by C0+C1q is the same sufficient route as a uniform normalized f
bound, up to fixed losses, since q>=n.

For nonzero forcing the already verified source transformations are
unchanged: E'h'=f'wall, a'=Ph',
h'=H'a'+U'f'wall,
(Dcal-R')a'=(I-Z')^-1 N Pi_shift Gamma'f'wall,
with EVERY bottom compatibility condition retained before N and the
last unnormalized residual three degrees higher. Here f'wall is a
forcing, distinct from the primed logarithm f' in (20).

The homogeneous logarithmic wall equality (14) is used only for
canonical zero-source columns. If an arbitrary compatible forcing
still permits the same leading factorization, its exact wall equation
is instead the exponential difference
F[xi^q exp(q chi_+)-ups^q exp(q chi_-)]=fwall(theta,xi);
it is not set to zero. If the leading coefficient is not a formal
unit after extraction, no such scalar log is asserted. This preserves
the complete forced E/J organization without inventing a logarithm
for an arbitrary forcing.

## 6. What the new equations establish and what still needs proof

Equations(4),(6),(10±),(13),(14),(17)--(20) supply the requested
full angular-dependent branch organization with exact operator order,
every finite-q term, both characters and both signs. For a=0 the
coefficients A,B are symmetric, M_a is the identity and
chi_-(theta,x,y)=chi_+(theta,y,x). This follows from transposing
the Goursat solution and first-wall uniqueness; epsilon need not be
zero. For general a the two distinct branches are required by(3).
The theta-independent scalar subcase of (10),(14) is precisely
the accepted d4f96bc7e23da36d logarithmic system after rescaling.

The analytic question has NOT disappeared. The first specific term
missed by replacing the scalar eigenvalue in the new equation is

    kappa^2 x B[
       2i sigma(m/q)chi_theta+(1/q)chi_thetatheta+chi_theta^2]. (21)

It is accompanied on the boundary by every term in (15), not just
theta derivatives at fixed transverse coordinates. The accepted
forward Goursat/S estimates bound a field for supplied analytic
axis data; they do not bound the unknown f selected by (19).
A proof of a fixed-radius analytic inverse/solution estimate for the
complete (19), uniform over existing q and both signs, remains unpaid.

This is a more precise boundary problem, not yet an analytic closure.
Further testing below will retain all these terms instead of replacing
them by a limiting q phase, a row majorant, or absolute paths.


## 7. Exact linearization of the full boundary-log equation

This gives a useful source/derivative audit, rather than assuming a
Banach-space inverse. Let f be a canonical solution of (19), and let
varphi be any formal axis variation of positive transverse degree.
Then delta h_+=q h_+ varphi, and by linearity of M_a,Gcal,S,

    delta W=q S(h_+ varphi).
    D B_(q,sigma)[f](varphi)
      =[S(h_+ varphi)](theta,xi,ups)/Y_-(theta,xi,ups).  (22)

To prove (22), differentiate q^(-1)Log(Y_+/Y_-) at fixed geometry.
On the zero-wall solution Y_+=Y_- at that wall; the difference of
their variations is delta W. The factor q cancels. The quotient
is formal: Y_- has leading F exp(-i q alpha)t^q times a unit, and
the numerator has at least the same transverse order. No analytic
lower bound on the denominator is inserted. Away from a solution,
the derivative is the difference of two branchwise ratios; the
replacement by a single denominator in (22) requires B(f)=0.

Thus the linearized log boundary problem is the COMPLETE accepted
wall operator, conjugated by multiplication by the COMPLETE axis and
division by the COMPLETE common branch trace. Logarithms do not erase
the old J or its angular derivatives. Conversely a finite-norm scalar
log would control the inverse of its axis unit by exp(q||f||), at an
origin-dependent exponential cost already allowed by the target norm.
One cannot use this conditional bound to assume the unknown log is
analytic in the first place.

There is a precise coefficient-level diagonal. Let s>=1 be an excess
degree and suppose all smaller coefficient equations are retained.
A variation delta f_s(theta)z^s has leading
delta h_+=F q delta f_s z^(q+s). The leading coefficient of delta B
at degree s is

    2i sin(s alpha) delta f_s.                         (23)

This determines each nonresonant character directly, retaining BOTH
of them. If s=3j>0, first solve the intervening nonresonant equations
at degrees s+1,s+2. The first resonant diagonal is then at degree s+3.
Put p=q+s. From the accepted Schur diagonal -gind_p T_p, and the
leading output parameter xi=exp(i alpha)t, it is

    -i exp(i s alpha) kappa zeta p/[4(p+1)(p+2)]
       *kappa^2[
          partial_theta^2+2i sigma m partial_theta
                       +b s(2q+s+3)] delta f_s.        (24)

Here no later clean-origin eigenvalue was substituted for the old
state. To check the scalar multiplier, the wall residual is
-gind_p exp(i(p+3)alpha) F q (F^-1 T_p F)delta f_s,
whereas its log residual is multiplied back by
F exp(-i q alpha)t^q q. Their phase ratio is
exp(i(s+3)alpha)=eta exp(i s alpha), and
gind_p=i eta kappa zeta p/[4(p+1)(p+2)].
The q and F factors cancel, giving (24).
Variations of the previously determined data at s+1,s+2 are included
via their nonresonant equations; this is the Schur diagonal, not a
claim about raw equations at a shifted parameter.

For offset frequency l in |l|<=rj, the bracket in (24) has multiplier

    mu(p)^2-(sigma m+l)^2
       =b s(2q+s+3)-2sigma m l-l^2.                    (25)

The accepted strict-cone estimate bounds the corresponding T_p
multiplier below by 3kappa^2 delta sqrt(b) j(p+1).
Multiplying by the absolute scalar in (24) gives at least

    [3kappa^3 zeta delta sqrt(b)/4] j p/(p+2)
        >=[9kappa^3 zeta delta sqrt(b)/20]j             (26)

because p>=3. Hence the inverse of this leading logarithmic diagonal
costs at most a fixed constant/j. This is a consequence of the
ALREADY ACCEPTED resonance inverse, here connected to the exact
nonlinear boundary equation. It is not itself a new analytic estimate:
the entire lower-degree right side of (19) still requires a bound.
In particular no independent later origin is divided by (25);
it concerns only the offset frequencies of the fixed earlier origin.

## 8. Two direct closure attempts and minimal falsification tests

### 8a. Scalar angular separation fails at the actual first nontrivial axis term

The claim tested is that the complete branch could stay theta independent
after only the leading F factor is removed, for epsilon!=0. It fails on
the actual existing-origin column, without choosing another mode.
Use the exact first-origin formula from fact11da2d95328e9c19.
For s in{r,-r} put

    c_q=2q(q+4)/[kappa eta zeta(q+3)],
    gamma_q=4c_q/(q+1),
    Delta_(q,s)=kappa^2[6b(q+3)-2sigma m s-s^2]>0,
    N_(q,s)=c_q kappa^2(-s^2-2sigma m s)
                 -gamma_q(k^2-kappa^2b(q+1)(q+2)).

The coefficient of exp(i s theta) in [z^3]f is exactly

    epsilon N_(q,s)/(2q Delta_(q,s)).                  (27)

There are no lower pure coefficients whose logarithmic products could
alter this degree. Both shifted numerators cannot vanish, since

    N_(q,r)-N_(q,-r)=-4c_q kappa^2 sigma m r !=0.        (28)

Thus for EVERY existing q and either sign, epsilon!=0 makes f_3
nonconstant. This uses the same original parameters, m>0,r>=1 and
c_q!=0. No resonance search or physical construction occurs.
It refutes the proposed scalar angular separation in this subfamily;
it does not refute a genuinely angular log solution.
After the accepted phi the first correction becomes O(1/q), but the
coordinate change does not license deleting all theta derivatives.

### 8b. The finite-q angular second derivative is not a bounded small perturbation
of the fixed analytic coefficient norm

The precise auxiliary claim tested is that multiplication by 1/q
makes partial_theta^2 bounded by a uniform constant on the entire
origin-cone axis algebra at a fixed positive radius/strip. Fix any
EXISTING q and fixed rho>0,tau>=0. For integers j>=1 set

    varphi_j(theta,z)=rho^(-3j)exp(-tau rj)
                         z^(3j)exp(i rj theta).

This is one allowed offset monomial, with
||varphi_j||_(rho,tau)=1 and offset rj at excess degree3j.
But

    ||q^(-1)partial_theta^2 varphi_j||_(rho,tau)
                          =r^2 j^2/q -> infinity.      (29)

Thus a contraction argument that calls chi_thetatheta/q a bounded
small error in THIS same norm is invalid, even at a fixed existing
origin. This is a countertest to an operator estimate on cone data;
these independently varied monomials are NOT asserted to be complete
compatible canonical coefficients, and (29) is NOT a divergence claim.

With a smaller strip tau-sigma0, 0<sigma0<tau, the elementary bound is

    ||q^(-1)partial_theta^2 f||_(rho,tau-sigma0)
       <=4/[e^2 q sigma0^2] ||f||_(rho,tau),             (30)

because sup_(x>=0)x^2 exp(-sigma0 x)=4/(e^2 sigma0^2).
For 0<rho'<rho and tau>=0, the exact offset cone gives instead
||q^(-1)partial_theta^2 f||_(rho',tau)
 <=4r^2/[9e^2 q log(rho/rho')^2] ||f||_(rho,tau).
Indeed the excess-degree-s frequency is at most rs/3, and the radial
factor is exp(-s log(rho/rho')). This also handles a zero input strip
without using a negative strip width.
Neither estimate can be iterated indefinitely while spending a fresh
fixed margin at each coefficient. A successful analytic-scale argument
would have to combine these derivatives with the FULL integral factors,
the delayed boundary diagonal (24), and every signed lower-degree
contribution. Equation(26) alone is insufficient for that purpose.

### 8c. Cauchy solution for supplied data does not solve boundary determination

Treating (10+) as a nonlinear Goursat/Cauchy equation would start with
the arbitrary axis f=chi_+(theta,x,0); (17) then fixes the other axis.
The full S estimates bound the field for supplied analytic f, but leave
(19) as an additional boundary equation with diagonal zero on degrees3j
until the delayed row. The good inverse (26) is only its indicial part.
The next unpaid analytic term is the complete nonlinear lower-degree
right side, including (21), angular wall derivatives (15), and every
nonresonant coefficient needed to reach the delayed row. Dropping those
terms does not produce an estimate for the actual f.

These tests leave the angular boundary-log route worth continuing.
They reject two shortcuts and localize the remaining all-order estimate;
they do not establish that the estimate is false for complete columns.


## 9. A positive uniform bulk-log estimate for SUPPLIED cone-axis data

This is an auxiliary result within this author proof, not a new graph
fact and not an extra obligation after the target axis bound. It tests
whether the full mixed derivative in (10) can repair the isolated loss
in (29). The answer at this supplied-data scope is affirmative.

### 9a. Statement and sharper branch support

Fix the same model, n and an angular strip tau>=0. Let R>0,0<=M<infinity.
For every existing(q,sigma), prescribe a formal plus-axis log

    f(theta,x)=sum_(u>=1,l) f_(u,l)x^u exp(i l theta),
    |l|<=c u whenever f_(u,l)!=0, c=r/3,
    sum_(u,l)|f_(u,l)|R^u exp(tau|l|)<=M.              (31)

This is the OFFSET frequency after removing F, not the physical
frequency sigma m+l. Define the FULL Goursat plus branch using the
axis F x^q exp(q f), the exact A,B of (1), and zero minus-axis datum.
Let chi be its formal normalized log as in (6).

There are rho>0,C<infinity depending only on the displayed fixed data
and R,M, but NOT on q,sigma or the particular f in this ball, such that

    sum_(u>=1,v>=0,l)|chi_(u,v,l)|rho^(u+v)exp(tau|l|)
       <=C.                                         (32)

In particular the normalized Goursat unit has a zero-free analytic
representation exp(q chi) on one common positive polydisc after the
usual smaller domains for differentiation. The identical assertion
holds for the minus branch with y replacing x and its supplied
minus-axis log. It does NOT assume that an unknown canonical axis
already satisfies (31).

The stronger support behind this estimate is

    chi_(u,v,l)!=0 implies |l|<=c u.                  (33)

To prove it, exp(q f) preserves the inequality |l|<=c u by addition
of Fourier indices and x exponents. The conjugated angular operator
(partial_theta+i sigma m)^2+1/4 changes coefficients but not their
offset indices. Multiplication by A,B introduces no angular shift
and adds nonnegative x,y exponents. Every Goursat integration adds
one to each exponent. After division by x^q, its coefficient at
x^u y^v still satisfies (33). Finally the scalar log is a sum of
products of positive-degree terms satisfying the same additive
inequality. This proves (33) for the FULL branch, at every order.
For the minus branch the corresponding bound is |l|<=c v.
The bound is stronger than the previously used total-degree cone.

### 9b. Retaining the mixed derivative reduces the angular loss

Let D_x=x partial_x, L_q=1+D_x/q.
Its formal inverse divides the x^u coefficient by 1+u/q.
Rewrite (10+) EXACTLY as

    L_q chi_y
      =-(D_x chi)chi_y
       -(kappa^2/4)xB[
          chi_theta^2+2i sigma(m/q)chi_theta
             +chi_thetatheta/q-b_q]
       -xA/(4q^2),
    b_q=b(1+3/q+2/q^2).                               (34)

This inversion retains the finite-q mixed derivative chi_xy; dropping
it before estimating would lose the next bound.

For a formal scalar series with periodic coefficients write C# for
the nonnegative series obtained by taking its coefficient Fourier l1
norm with weight exp(tau|l|), coefficient by coefficient in x,y.
Let H majorize chi#. Use nonnegative analytic coefficient majorants

    J#=(1+4|a|x^3)(1+4|a|y^3),
    A#=k^2 J#,
    B#=J# [1-(kappa/2)(x+y+|a|(x^4+y^4))]^(-2).       (35)

They majorize every coefficient of the exact A and B. The binomial
series and the triangle inequality verify this directly.

By (33), |partial_theta chi|# is majorized by c D_x H.
More decisively, retain the multiplier of L_q^-1 in the second
angular derivative term. A coefficient of xB chi_thetatheta/q
coming from chi_(u0,v0,l) has output x exponent u>=u0+1 and
its multiplier after L_q^-1 is l^2/(q+u). Consequently

    [L_q^-1(xB chi_thetatheta/q)]#
                  is majorized by c^2 x B# D_x H,     (36)

because l^2/(q+u)<=c^2 u0^2/(q+u)<=c^2 u0.
This is an exact coefficient inequality on the stronger cone, not
a same-norm bound for the isolated derivative in (29).

Put beta=sqrt(b), c_b=3beta/2+1/2,
M_m=beta+c_b/n and b_*=b(1+3/n+2/n^2).
Then m/q<=M_m and b_q<=b_* for q>=n. The remaining ordered terms
in (34) have the coefficient majorants

    [L_q^-1((D_x chi)chi_y)]# <= (D_x H)H_y,
    [L_q^-1(xB chi_theta^2)]# <=c^2 x B#(D_x H)^2,
    [L_q^-1(2i sigma m xB chi_theta/q)]#
                                  <=2c M_m xB# D_x H,
    [L_q^-1(xB b_q)]# <=b_* xB#,
    [L_q^-1(xA/q^2)]# <=xA#/n^2.                      (37)

For the drift, its multiplier is 2m/(q+u)<=2M_m; for all other
printed terms the multiplier q/(q+u) is at most1. Products use
the Fourier norm algebra inequality. No angular derivative of B
is suppressed: B is theta independent in the EXACT first-wall
coordinates being used here. The full theta-dependent wall is
imposed later, not inside this inversion.

### 9c. An analytic scalar majorant proved by characteristics

Choose the initial majorant

    H(x,0)=h0(x)=M x/(R-x).

Each axis coefficient in (31) is at most M R^(-u), so h0 majorizes it.
For a scalar p define the analytic nonnegative function

    Fmaj(x,y,p)
      =x [A#/n^2+kappa^2 B#
          (b_*+(2c M_m+c^2)p+c^2 p^2)]/[4(1-p)].

Consider the scalar equation

    H_y=Fmaj(x,y,xH_x), H(x,0)=h0(x).                  (38)

This is one q-independent majorant. Its formal Taylor coefficients
are nonnegative: expand (1-p)^-1, and solve successively in y.
All derivatives of a nonnegative Taylor series and all products in
this equation preserve nonnegative coefficients. Its formal solution
is unique by that recursion. Equivalently,
(1-D_xH)H_y equals exactly the sum of the right majorants in(36)--(37).

Here is an explicit local analytic existence argument, so no external
analytic Cauchy theorem is used. For initial parameter s, solve the
three ordinary equations in the complex variable y,

    X_y=-X (Fmaj)_p(X,y,P),
    P_y= X (Fmaj)_x(X,y,P),
    U_y= Fmaj(X,y,P)-P(Fmaj)_p(X,y,P),                 (39)
    X(s,0)=s, P(s,0)=s h0'(s), U(s,0)=h0(s).

Choose a sufficiently small positive a0<R/4 so that
|s h0'(s)|<1/8 for |s|<=2a0. Choose a preliminary positive y disk
on which the fixed majorants (35) are analytic for |X|<=3a0.
On the closed smaller domain |X|<=3a0,|P|<=1/4, the right side
of (39) and its first derivatives are bounded by finite constants.
The U variable does not occur in that right side.

On a sufficiently small y disk, Picard's integral map for (39)
maps the ball with |X-s|<=a0/4, |P-s h0'(s)|<=1/16
and a fixed positive U margin into itself. Shrink the y radius so
its Lipschitz constant in the corresponding scaled sup norm is at
most1/2. These inequalities follow by multiplying the bounded
vector field, and respectively its bounded derivative, by the y
radius; every needed margin is positive. Iteration starting from
the analytic initial data converges geometrically and uniformly
on the product of the closed s and y disks. Each iterate is
holomorphic (the integral is along the segment from0 to y);
the limit is holomorphic on their interiors and solves (39).
All choices use only Fmaj,h0 and not q or sigma.

After one further shrink in y, the displacement X(s,y)-s is as
small as needed on |s|<=2a0. Its s derivative on |s|<=a0 is then
less than1/4 by the coefficient/Cauchy derivative bound. For
|x|<=a0/2 the iteration

    s_(new)=x-[X(s_(old),y)-s_(old)]

is a contraction on |s|<=a0, with image there after the same
displacement bound. Its limit s=s(x,y) is jointly holomorphic
and solves X(s(x,y),y)=x. This constructs the needed inverse
rather than assuming it.

Set H(x,y)=U(s(x,y),y). To check that this solves (38), note
X is s times a nonzero analytic unit (its first equation in(39)
has the factor X), and P is also divisible by s. Hence P/X is
analytic near s=0. Differentiation of (39) gives

    partial_y[U_s-(P/X)X_s]=0.

Indeed (P/X)_y=(Fmaj)_x+(P/X)(Fmaj)_p; substituting X_sy and
U_sy cancels all terms, including both p derivatives of Fmaj.
At y=0 the bracket is h0'(s)-(s h0'(s)/s)=0.
It follows that H_x=P/X. Holding x fixed and using X_y from(39)
then gives H_y=Fmaj. Its analytic Taylor coefficients equal the
unique nonnegative formal coefficients of (38).

Choose a fixed rho>0 inside both obtained disks, small enough
that the nonnegative Taylor series of H converges at(rho,rho).
Then C=H(rho,rho) is finite. All constants depend only on the
fixed data and R,M.

### 9d. Comparison and exact scope

Compare chi# with H by total transverse degree, retaining the
given v=0 axis coefficients. For v>=1, the coefficient of
chi_(u,v) in L_q chi_y is v(1+u/q), which is positive.
Every nonlinear occurrence of chi on the other side of (34)
has smaller total degree when that coefficient is solved:
D_x chi has positive degree, and the other differentiated
unknown is multiplied by it; every potential/angle term has
the extra factor x and is then integrated once in y.
Thus (36)--(38) give coefficientwise induction chi#<=H.
The induction also covers all finite Taylor cutoffs consistently.
Summing at(rho,rho) proves (32).

When tau=0, (33) also supplies an actual positive angular strip after
one fixed transverse loss: for any t0>0, replace the distinguished
radius rho by rho exp(-c t0), and exp(t0|l|) is absorbed termwise.
Thus no negative strip width or assumed Fourier analyticity is used
in the analytic interpretation of (32).

This proves, internally, a q-independent normalized Goursat-log
estimate from supplied analytic cone-axis logs. In particular it
does not repeatedly spend a new strip or radius at every coefficient.
The positive first-order majorant carries all orders at once.

For a=0 the first-wall map M_a is the identity, so the SAME supplied
axis f controls both branches. Consequently (31) makes the full
nonlinear second-wall expression (19) analytic and uniformly bounded
on a sufficiently small positive wall radius, for all q,sigma.
Use |xi|,|ups| bounded by
|t|+|a2||t|^4+|epsilon|exp(r tau)|t|^5 in that subcase and choose
this smaller than rho. The geometric log units are analytic after
their norms are made less than1. This gives an actual analytic
boundary operator on a scale of radii for supplied data, not just
a formal notation.

For general a, (32) applies separately to each supplied axis log.
It does not assert an independent uniform bound for the unknown
minus-axis log obtained from M_a, nor introduce such a bound as a
new requirement after the primary complete plus-axis target.
The already accepted S still gives the entire FIELD once that
primary target holds. The new lemma is a positive tool for studying
the boundary equation, and in the flat-first-wall subfamily it
controls both branch logs directly.

The remaining step, even for a=0, is to show that the particular
canonical f selected by (19) lies in a ball (31) with common R,M.
Uniform boundedness of the boundary operator on supplied analytic
data is NOT a right inverse estimate for its resonant equation.
The nonlinear lower-degree boundary loads and their signed
cancellations still need a uniform analytic estimate.


### 9e. The full TWO-axis boundary-log map is analytic on supplied-data balls

The preceding estimate applies to the general curved first wall without
needing to estimate M_a. Keep TWO supplied axis logs f_+,f_- in the
cone algebra (31), with the sum of their norms at most M. Construct
their full branches by (4),(6). On fixed smaller positive wall radius,
define the paired boundary operator

    C1_(q,sigma)(f_+,f_-)
       =chi_+(theta,t,t)-chi_-(theta,t,t),
    C2_(q,sigma)(f_+,f_-)
       =Log a_+-Log a_-
          +chi_+(theta,xi,ups)-chi_-(theta,xi,ups).     (40)

There is a fixed positive output radius and a finite bound for BOTH
outputs, independent of q,sigma and the supplied pair in the ball.
This retains arbitrary a, not just a=0.

Indeed the majorants A#,B# in (35) are symmetric in x,y even though
the exact A,B are not. The same rho,C in (32) controls the plus
branch and the transposed estimate for the minus branch. The fixed
analytic inverse Phi maps and complete g(theta) have finite coefficient
norms on sufficiently small domains. Choose one wall radius so the
norms of xi,ups are at most rho and the norms of a_+-1,a_--1 are
at most1/2. Coefficient substitution and the Fourier norm algebra
then bound each evaluated chi by C, and each unit logarithm by
sum_(j>=1)(1/2)^j/j. The first wall has even simpler substitution.
No angular derivative is moved through these substitutions.

The dependence on the pair of supplied logs is analytic with a
uniform Lipschitz bound after the SAME fixed losses. Here is an
explicit argument for the bound, not an assumption about an inverse.
Apply (32),(40) with the enlarged input bound M+2. For a center in
the M ball and a cone direction v of norm1, each coefficient of
chi[f+z v] is a polynomial in z: at a fixed degree both the
exponential, the Goursat recurrence and the formal logarithm have
only finitely many terms. All these coefficients converge to an
output of norm at most the same fixed C for |z|<=1.
Coefficientwise Cauchy integration on |z|=1 therefore gives a
directional derivative of output norm at most C, on any still
smaller fixed output domain if needed for absolute convergence
of all coefficient sums. Uniform convergence justifies passing
from the polynomial cutoffs to this integral. Apply this bound
along the line segment between two inputs in the M ball to obtain
a Lipschitz constant independent of q and sigma. Repeated Cauchy
integration gives the corresponding convergent local power series
in finite collections of input directions. More explicitly, the universal
H majorant bounds the entire output tail beyond any transverse cutoff
uniformly on this enlarged input ball. The cutoff outputs are continuous
polynomials in finitely many input coefficients. Their Cauchy integrals
therefore converge in output norm to continuous homogeneous Taylor
coefficients. The order-j coefficient in a direction v is bounded by
C||v||^j; for ||v||<1 the remainder is at most
C||v||^(N+1)/(1-||v||). This proves local Banach-space analyticity
directly, as well as consistency at every cutoff.

This proves a positive analytic estimate for the actual COMPLETE
boundary-log operator on supplied data, including the two distinct
branches, the full original geometry and finite-q terms. The
canonical log pair is the particular formal zero of (40) with the
given origin convention. The proof does NOT show that this zero
belongs to the supplied analytic ball, nor give a uniformly bounded
right inverse of (40). On the solution its derivative retains the
complete wall operator as in (22). A bound on an operator for
supplied data is not a bound on its formal kernel parametrization.

This last distinction is the precise remaining step: construct or
bound the particular signed canonical zero of (40), rather than
assume an analytic ball before proving the axis norm. One may
equivalently use the closed one-axis form (19), with M_a kept exact.
The paired formulation introduces no additional bulk-log obligation
after that axis norm; it is an analytic formulation for determining
the data before the already accepted field reconstruction.

===== END BYTE-EXACT SOURCE MANUSCRIPT =====

# Supplements completing the stand-alone proof

## A. Application of the accepted predecessors

Fact c3b12ad171482057 applies with a_1=a, the identical a2,alpha,k,kappa,
epsilon,r,b,n,delta. The assumed derivative inequality holds for every
existing q>=n. Thus its formal canonical columns and uniqueness apply
to both leading signs, and its cone bound excludes every later actual
kernel from an earlier origin's forced cone. In particular at
p=q+3j, j>=1, and |ell|<=rj,
\[
 \mu(p)-|\sigma m+\ell|\ge3\delta j,\qquad
 \kappa^2(\mu(p)^2-(\sigma m+\ell)^2)
 \ge3\kappa^2\delta\sqrt b\,j(p+1).
\]
The second inequality uses mu(p)>=sqrt(b)(p+1). No angular inverse
appears outside this cone. The uniqueness argument also works for
the whole interval of integer offsets in this display: if a first
nonzero difference occurred, its next delayed compatibility would be
T_p times its harmonic coefficient, with a strictly positive multiplier.
The constructed canonical column has the finer r-lattice support.

Fact 652aba28e912217b gives precisely the coordinate germs, full S,
M_a, E=I-Cwall-Jwall, Schur diagonal, and analytic fixed-loss
reconstruction in the statement. Their variables x,y here are that
fact's xi,ups. Its equations(4)--(7) include both pure coordinates
and the complete field; using them makes no separate analytic assumption
on the unknown minus log. The Goursat uniqueness used in the source
is the double-integration argument of fact acf7acdfa8c9fb8b, also
repeated in source sections1--2 for the present coefficients A,B.
The original potential is simply replaced by its exact transformed
A+B L and both integrations still raise both transverse exponents.

Fact 11da2d95328e9c19 supplies the particular common phi, its analytic
inverse and fixed-loss bounds, its first response, and the full forced
Schur conjugacy. The slope hypothesis implies sqrt(b)>=r/3+delta by
letting the real variable tend to infinity in mu', so 9b-r^2>0.
The exact first shifted numerators in source(27) follow by dividing
that fact's first-axis response by Fq. The quartic pure-coordinate
correction has zero angular shift and does not change these two
shifted numerators.

Fact d4f96bc7e23da36d supplies the complete all-gap differential right
factorization and its actual forcing transformation, used here only
as a retained source identity. Its bottom range is exactly degrees
below n+3 after Gamma'; N shifts by three and divides by gind_p only
for positive resonant p. None of these facts is being resubmitted.
The new conclusion is the complete angular logarithmic organization
and its uniform supplied-data analytic estimate.

## B. Delayed indexing and the exact derivative, including s=3

The derivative source(22) is computed before any Taylor elimination.
Indeed delta h=q h varphi, delta(Y_+-Y_-)=q S(h varphi), and
delta B=q^(-1)(delta Y_+/Y_+-delta Y_-/Y_-).
At a homogeneous solution the two denominators on the wall coincide,
which proves the formula. The denominator is a formal unit after
its displayed leading power and frequency have been extracted.

For completeness fix s>=1 and vary f_s alone at the first changed
degree, also varying subsequent nonresonant coefficients as required
by their own equations. Let p=q+s. The initial axis variation is
qF varphi_s z^p. Its leading first-wall field is
qF varphi_s(x^p-y^p). Dividing its leading second-wall trace by the
common leading qF e^(-iq alpha)t^q gives
\[
 e^{iq\alpha}(e^{ip\alpha}-e^{-ip\alpha})\varphi_s
 =2i\sin(s\alpha)\varphi_s.
\]
This proves the unshifted nonresonant diagonal, with both characters.

Now take s=3j>0. Use the actual Schur diagonal of E, at input degree
p and output degree p+3: it is -gind_p T_p. The earlier output
coefficients are all retained; its two intervening nonresonant rows
are solved before this delayed row is normalized. In the parameter t
the leading output substitution is z=e^(i alpha)t, so this coefficient
is multiplied by e^(i(p+3)alpha). Since
\[
 F^{-1}T_pF
 =\kappa^2[\partial_\theta^2+2i\sigma m\partial_\theta
                       +b s(2q+s+3)]
\]
and e^(i(s+3)alpha)=eta e^(is alpha), division by the leading trace
gives exactly source(24) and the statement.

Here is why the complete background multiplications do not change
this diagonal. The canonical f has f_1=f_2=0. Multiplying by exp(qf)
can change the first axis variation at degree p+3 only by an additional
resonant axis coefficient, whose unshifted wall diagonal is zero.
All other added axis terms have degree greater than p+3 or are the
two nonresonant coefficients already retained in the Schur elimination.
When converting delta W into delta B, a nonconstant term of the inverse
common trace can affect the first delayed coefficient only through a
smaller output coefficient. Those outputs vanish after the preceding
equations have been retained. The same reasoning handles the lower
terms of the wall reparametrization. Thus the normalization has used
the actual current row, not a new clean-origin row.

For s=3 specifically, p=q+3 and the row is excess degree6.
The nonresonant equations used are excess degrees4 and5; the
excess-degree3 origin compatibility is already retained and zero,
because T_qF=0. Degree6 does not determine a new f_6 through its
unshifted diagonal, which is again zero; it determines f_3 through
the delayed diagonal. This is the first instance of the stated
triangular convention. In general the row s+3 determines f_s while
the new resonant coefficient at s+3 is left for its later row.

On the permitted cone the diagonal's norm is bounded below by
\[
 {3\kappa^3\zeta\delta\sqrt b\over4}j\,{p\over p+2}
 \ge {9\kappa^3\zeta\delta\sqrt b\over20}j .
\]
Its diagonal Fourier inverse has precisely the reciprocal upper
bound on every Fourier l1 strip norm. This estimates the indicial
operator only; the full right side still contains all lower rows.

## C. Common constants and a complete construction of the majorant

In source section9, the symbol C# for a series means taking the
Fourier l1 norm coefficient by coefficient, with weight e^(tau|ell|).
The positive majorants A#,B# do not use q,sigma or the datum.
Products obey the coefficientwise Fourier convolution inequality.
The source's directional support induction applies first to the
exponential, then to the full double integration, and then to the
formal logarithm; it therefore holds without an analytic assumption.

For L_q^(-1)(x B chi_thetatheta/q), each coefficient contribution has
factor ell^2/(q+u), where u is the exponent of the entire output
product. The input has exponent u0 and |ell|<=c u0, whereas u>=u0+1.
Hence ell^2/(q+u)<=c^2 u0, including u0=0. For the other terms
q/(q+u)<=1 and 2m/(q+u)<=2M_m. These are estimates of the ordered
whole products; L_q^(-1) is not commuted through B. The resulting
single first-order majorant is exactly Fmaj in the statement.

Here are explicit choices behind its analytic construction. Fix an
input bound M0 (use M0=M for the branch bound, M0=M+2 for the map).
Let h0(x)=M0 x/(R-x). Choose a0>0 with 3a0<R and with
|s h0'(s)|<=1/8 for |s|<=2a0. Decrease a0 until the denominator
of B# stays nonzero on |X|<=3a0 and |y|<=3a0; these choices are
possible as a0 tends to zero. Choose a closed smaller positive
y-disk and |P|<=1/4. The analytic vector field
\[
 (-X F_p,\ X F_x,\ F-PF_p)
\]
and its first derivatives have finite bounds on this compact domain;
F here is Fmaj. Give X,P,U the positive margins a0/4,1/16,1
around s,s h0'(s),h0(s), respectively. A sufficiently small
positive y-radius makes the integrated vector-field bounds smaller
than these margins and its Lipschitz bound in this scaled sup norm
less than 1/2. The straight complex integration path has length at
most this radius. Picard iteration is therefore a contraction, and
its iterates are jointly holomorphic in s,y. Geometric uniform
convergence, or the coefficient Cauchy formula on smaller circles,
makes its limit jointly holomorphic.

The first ODE gives X=s times an analytic nonzero unit, explicitly
the exponential of -integral F_p dy. The second and initial P show
P is divisible by s. Thus Q=P/X is analytic. Differentiating gives
\[
 Q_y=F_x+QF_p,\quad
 (X_s)_y=-X_sF_p-X(F_{px}X_s+F_{pp}P_s),
\]
\[
 (U_s)_y=(F_x-PF_{px})X_s-PF_{pp}P_s=(QX_s)_y.
\]
The identity U_s=QX_s holds initially and hence throughout.
On |s|<=a0, the derivative of X-s is at most 1/4 after shrinking
the y-radius: the Cauchy derivative bound follows from its arbitrarily
small uniform displacement on the larger |s|<=2a0 disk. Also make
that displacement at most a0/4. For |x|<=a0/2, the iteration
s=x-(X(s,y)-s) preserves |s|<=a0 and contracts by at most 1/4.
Its analytic limit s(x,y) is the required inverse. Set H=U(s(x,y),y).
Then H_x=P/X and, at fixed x, H_y=Fmaj(x,y,xH_x).
This proves analytic existence internally.

The formal coefficients of H are determined successively by y
degree over the formal x-series algebra. The unit 1-D_xH is
invertible there because H(0,y)=0. All coefficients are nonnegative:
h0 is nonnegative, differentiation and multiplication preserve this,
and (1-D_xH)^(-1) has the positive geometric expansion.
The analytic and formal solutions coincide by that recursion.
A smaller closed polydisc therefore gives a finite value H(rho,rho).
All choices depend on the stated fixed quantities and M0, not on q,
sigma, or an individual supplied datum. Zero M0 causes no exception.

For chi the coefficient of x^u y^v with v>=1 is solved with the
positive denominator v(1+u/q). Every nonlinear occurrence on the
other side has lower total degree: the product (D_x chi)chi_y
has two positive-degree inputs; the angle and potential terms
gain x before y integration. This proves the coefficientwise
comparison by total degree and also at every finite cutoff.
The exact minus equation repeats this argument with D_y and x
integration, using the symmetric A#,B# as majorants but retaining
the original A(x,y),B(x,y). There is no transposition assumption
about the actual PDE.

Since chi converges, exp(q chi) converges for each actual q and
has no zeros. Its formal coefficients are those of the Goursat
quotient, so it is its analytic representative. On smaller transverse
domains and strips, termwise differentiation is justified by geometric
and exponential coefficient margins. If tau=0, the proved support
gives that positive strip after a single distinguished radial loss.
It follows that this representative satisfies the complete PDE,
rather than only its integrated formal identity.

## D. Uniform boundary tails and Banach analyticity in detail

Fix tau>=0 and use the H obtained with input bound M+2. Choose
rho1>rho>0 inside its convergence polydisc. The elementary inverse
coordinate coefficient formula of fact 652aba28e912217b, assertion1
with p=1, gives the nonnegative majorant
\[
 \psi_*(z)=\sum_{j\ge0}{1\over 3j+1}{4j\choose j}|a|^j z^{3j+1}
\]
for both Psi_+ and Psi_-. It converges at some positive radius,
by the inverse-coordinate bound of that fact (or by
binom(4j,j)<=16^j). Set
\[
 X_*(t)=\psi_*(t+|a2|t^4+|\epsilon|e^{r\tau}t^5),\qquad
 A_*(t)=X_*(t)/t-1 .
\]
These have nonnegative coefficients. Both wall coordinate coefficient
norms are dominated by X_*, and both unit deviations a_+-1,a_--1
by A_*. Choose s1>0 so that X_*(s1)<rho and A_*(s1)<1/2; also
s1<rho. This is possible because X_*(t)=t+O(t^4) and A_*(0)=0.

The scalar series
\[
 Z(t)=2H(t,t)+2H(X_*(t),X_*(t))
                   +2\sum_{j\ge1} A_*(t)^j/j
\]
is a coefficientwise majorant for the sum of the Fourier l1
coefficients of the two boundary outputs, uniformly for every
supplied pair in the M+2 ball and all q,sigma. Every substitution
used here raises total degree, since X_*(0)=0. Z(s1) is finite.
Taking s0=s1/2, the output tail above transverse degree N has
norm at most 2^(-N)Z(s1). This explicitly proves the uniform
tail statement in the source, including the full analytic wall
composition and the geometric logarithms.

At a fixed transverse cutoff N, each output depends polynomially
on only the input coefficients of degrees at most N; there are
finitely many of them because |ell|<=cu. Exponentials and logarithms
of positive-degree series have finite coefficient expansions.
The ordered Goursat recurrence has finitely many integrations at
that cutoff. All these coordinate evaluations are continuous on
X_(R,tau). The cutoff output is therefore a continuous polynomial
map into the finite-dimensional cutoff output space. Its degree
can depend on N and q; neither needs to be bounded in this argument.

Consider any center f in the pair ball of radius M and any direction
v of pair norm 1. For |z|<=1 the input f+zv belongs to the M+1 ball
and hence the M+2 ball on which the common majorant holds.
The finite-cutoff polynomial maps converge uniformly in output
norm on this z-disk by the tail bound. Their coefficient Cauchy
integrals on |z|=1 converge in output norm. In particular the
first derivative has norm at most Z(s1), uniformly in f,q,sigma.
Integrating that derivative along the segment between two inputs
in the convex M ball proves the stated Lipschitz bound.

For full Banach analyticity, the j-th Cauchy coefficient at a center
is a continuous j-homogeneous polynomial in the direction, being
the uniform limit on the unit direction ball of those of the
cutoff maps. Continuity and the polynomial identity follow either
by passing the finite polarization formula to the uniform limit
or by taking the same finite multivariable Cauchy integrals.
Its diagonal value at v has norm at most Z(s1)||v||^j.
The sum converges uniformly for ||v||<=eta0<1, and its remainder
beyond order J is at most
Z(s1)||v||^(J+1)/(1-||v||).
This proves a norm-convergent local Banach power series and equality
to the boundary map. The same construction with centers in the
open M+1 ball uses a direction circle smaller than 1 when needed,
still inside M+2. Thus it supplies an open neighborhood of the
closed M ball, all at the same output radius s0 and width tau.

For tau=0, first replace both transverse radii rho1,rho by smaller
ones multiplied by exp(-c t0), for any fixed t0>0. For chi_+,
e^(t0|ell|)<=e^(c t0 u) is paid by that x-radius loss; for chi_-
the y-radius pays it. Shrinking both pays both. Carry out the
preceding wall-majorant construction with |epsilon|e^(r t0).
It proves joint analytic outputs on a positive strip without
requiring strip analyticity of the original zero-strip datum.
Every loss here is fixed once; none is iterated with coefficient
degree or origin q.

## E. Conditional canonical reconstruction and scope

For a canonical f, exp(q f) has norm at most exp(q||f||) in the
coefficient Banach algebra, while ||F z^q||=R^q e^(tau m)/2.
This proves the stated conditional axis bound. A zero-strip
canonical f has |ell|<=c s at excess degree s, so the same radial
argument first supplies a positive strip with no q-dependent
constant. The original axis h also satisfies the physical cone
|frequency|<=mu(degree), by the slope inequality.

The fixed-radius first-wall estimates of fact 652aba28e912217b
then bound S h and its minus-axis restriction. Its coordinate
inverse estimates and the analytic physical multiplier recover
the original field, with fixed losses only. If necessary the
factor e^(tau m) is absorbed in the allowed origin weight, or
in a larger exponential base using m<=sqrt(b)q+c_b. Fact
11da2d95328e9c19 supplies the same statement in the primed
coordinates. This is exactly the sufficient complete-column
norm of the statement. Linearity extends those complete signed
column bounds to finite origin arrays; no logarithm of a sum
is used. All later independent origin coordinates remain inputs.

Nothing in the Picard argument, the boundary-map Cauchy argument,
or the indicial estimate asserts that the canonical formal log
is a supplied datum in a common norm ball. The full nonlinear
lower-degree boundary load is still required for that conclusion.
This is the only conditional arrow asserted here, and no positive
statement about convergence of the canonical zero or the global
uniqueness target is part of this theorem.



Use AGENTS.md to verify the above proof for the statement. Write the verification JSON to this exact path: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T192645Z_542195ea0aac/verification.json.
codex
I’ll use the sequential verification, reference-checking, and report-synthesis skills to check the proof and its cited facts, then write the verdict to the requested JSON path.
exec
/bin/bash -lc pwd in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/verify-sequential-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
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
/bin/bash -lc 'rg --files -g AGENTS.md -g GUIDANCE.md -g SKILL.md .agents ../expert_guidance' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
../expert_guidance/GUIDANCE.md

exec
/bin/bash -lc 'cat ../expert_guidance/GUIDANCE.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
# Current human-authorized STAGE04 — 20261011T164627Z

The human explicitly authorized this NEW four-hour stage on the SAME original
main/thread/Goal/project. LIVE_STAGE.json and stage control/STAGE04_MAIN_INSTRUCTIONS.md
are authoritative. T0=2026-10-11T16:50:15.982444+00:00;
reserve20:47:15.982444UTC; absolute stop20:50:15.982444UTC;
no new long round after20:35:15.982444UTC. Stage03 is CLOSED; its deadline and
stop instructions below are historical, not current controls. No clock/budget reset.
Task commit5f44b92d484bd55c9767bfe890c8a58299c46727 is fully locally available.
Main read TASK, REVIEW, NEXT_STAGE_PLAN, HISTORY_AND_COVERAGE, all SOURCE_INDEX,
both complete specialist reviews, mandatory prior-final status/interface/handoff,
and historical FOUNDATIONS/COVERAGE. Proof reading is individually ledgered.
X is prioritized: genuine joint angle/transverse analytic normalization, both signs,
full source/PDE/J/nonresonant and later kernels, full signed column bound.
N first60–90minutes must target fixed ORIGINAL PAIR=>P and a new physical estimate=>notP;
H0/derivative rigidity is not global uniqueness. R may be empty. Reuse C006 periods/Haar.
One newly authorized whole N16 retry only after old interrupted run/free queue check.
Fifteen existing accepted facts were freshly fetched with proof by main and exact
S/P/predecessors match stage baseline. No resubmission of those facts.
Current18:50UTC: total18 accepted facts. N16 accepted184062570f94c998;
X18 accepted11da2d95328e9c19; WHOLE X19 acceptedd4f96bc7e23da36d.
All three have independent main native S/P/predecessor/full-log binding.
Xd4 establishes the full right reduction/source covariance, cubic RIGHT-row
method obstruction in its exact subfamily and complete scalar log identity;
no full signed-column estimate or general geometry follows. Existing max2_20
continues the full angular-dependent branch/log question with NO second call.
N21 naturally returned183952; main read full v2/audit/source ledger/report.
The complete cap/rim method result is AUTHOR-UNVERIFIED and quantifies loss of
source-gap decay after the actual compact restriction. Existing max22 now has
ONE whole native review, cap22, no fragment/retry or added MAIN10 consequence.
X20 terminal/released and completed native helper sub15 leave one verifier
slot; no helper overlaps it. Sub15 advice GM35f1f8616d4473c9 is not a fresh review.
MAIN06 sufficient axis-log estimate, MAIN09 general-a TWO branch equations,
MAIN10 generic-rim consequence and MAIN08 conormal-rank consumer remain advice.
Ops1821 relay read and ACKed, including later N21 recommendation. Its angular
PDE/rank check did not expand the frozen X20 review or duplicate N21.
No author receipt of a late file is inferred without evidence.
Ops1851 relay fully read19:01UTC, with X20 new section9 supplied-cone-axis
majorant. Its signed Hessian and conditional a=0 fixed-loss parameter derivative
bound are exposed UNVERIFIED advice for existing X20 only; no duplicate task
or review. Actual canonical-axis containment and inverse stay unpaid. N22
single frozen call began18:55:01UTC and remains pending at this reading.
Ops1851 triangular supplement fully read19:04 with X20 section9e. Main must
check delayed row indexing, including s=3, within current continuation.
Fixed-degree t=1/q compactification is not uniform control in degree; no
new task/review or enlargement of N22. The paired general-a supplied-data
map bound in9e is likewise not canonical-axis containment or an inverse.
Four model actors/one call maximum; preserve models/current desktop account.
Main synthesizes actual original-pair/geometry consumers. Ops owns existing independent
watchdog and stage04rootbranch publication/readback; no duplicate controls. Every formal
mathematical report links fixed published bodies/receipt first. No next stage.

## Current19:18UTC control update (supersedes earlier live statuses above)
N22 is accepted d3f5f9ce49d040a2 at complete cap/rim METHOD scope; main independently bound native S/P/pred/graph/full203452-byte log. Total19 accepted facts. The19:07 graph-copy false was a filename-selection error, transparently corrected in a separate record while the published original remains. No resubmission. Existing max23 now tests the whole-shell positive-part/actual-source sign with ZERO calls. Existing max2_21 has ONE whole new angular/supplied-axis/paired-boundary result review, after main read full190527 report and complete841-line manuscript. Actual PRE_X21 snapshot shows no pending verifier/helper. No d4 repeat or fragment. Canonical-axis containment/all-degree signed column estimate remain unproved. After terminal review, the same controlled round may test its precise lower-degree load; no second call. Main11 coefficientwise compactification and Main12 full-source cancellation remain advice. All original stage04 deadlines and cap persist.

---
# Historical stage03 guidance (preserved verbatim below)

# Current authorized foundations continuation — 20261011T061631Z

The human explicitly authorizes exactly ONE eight-hour continuation stage under fixed task commit cb3d24a12ba770941f11dcb6dbf1c13a84d0815f. The complete binding execution packet is stages/20261011T061631Z/materials/task_packet/TASK.md. Fully read its four required companion files and appropriate history/catalog/original sources before mathematical use. This current instruction supersedes all old 90-minute gate, no-submission, early NO_MATURE_BRIDGE stop and old expiry instructions. Those were prior-stage controls only. All other genuine scope/protection rules remain.

Reuse project cb-uniqueness-20261010t153933z, native main thread 01a1267c-131b-7d33-9e53-147512812cca and existing sole Goal 3712c2c3-7ab1-4a24-b48a-c9389dbb0bdf. NEVER create another project/main/Goal. Do not alter PROBLEM.md. Actual launch times and identical absolute stop are in stages/20261011T061631Z/control/STAGE.json (also LIVE_STAGE.json). Follow the clock, never reset it. The independent project-scoped watchdog pauses through the tested native API and shuts down owned actors/services at cutoff, with a three-minute shutdown reserve.

General CB uniqueness is the main target. General N/X/CB/SC status stays separate. Full fixed arbitrary k,d, unit plane, complex far fields, all original walls and physical sources, hidden fluid and resonant kernels. Target counterexample construction, fixed-family optimization/new roots/donors, C064, other forks, canonical/control and PR91 remain protected. The old withdrew-paper warning remains: Liu arXiv1610.03237v8 is withdrawn; do not use v7 as a valid general uniqueness dependency.

Main must do actual mathematical synthesis, not only operational dispatch. Start N with complete two-wall P(E_C) and conjugation/radiation defect; start X with actual restriction/convergence/elimination propagation, inheriting C075 and learning precise C076/C084 mechanisms. No mature bridge is NOT a reason to stop exploration. If both choices stall, compare C029/C043/C054/C125 and select a concrete new object within this stage. No optional standalone spectral-lemma detour by default.

Native main plus all workers/helper/verifier at most FOUR active model tasks. Preserve current gpt-6-astra configuration (main ultra, workers/helpers/verifier max), and installed binaries. Only native pharos sub for helpers; no built-in collaboration agents. Only one fact_submit in flight; main explicitly allocates submission slots and releases helper capacity before verifier. Native main NEVER fact_submit. Existing verified scope-matching facts are reused directly. Historical accepted proofs without current IDs are submitted/imported only when actually needed.

Read latest completed native worker reports before any reassignment. Current latest before launch: max/20261010T200309Z.md and max2/20261010T200430Z.md. Use official pharos assign, finite per-round timeouts bounded by remaining time, .run_deadline, and pharos compute for mathematical computation. Every worker/helper/reviewer assignment includes identical absolute T_stop, this one-stage scope and explicit no-auto-continuation instruction. Workers may take meaningful follow-ups WITHIN this same remaining stage; no premature early-stage ending merely because a report finished. Main control beats at least every30min; global audit at4h; use actual clock.

Complete intermediate lemmas may enter native verifier immediately. Only a mature KEY new bridge requires two fresh nonauthor reconstructions: give statement and necessary accepted premises first; preserve reconstruction before author comparison. Save actual exposure limits. No ceremonial double full review without a complete candidate. Acceptance requires actual nonempty fact_id, correct response, successful graph write and fact_get proof readback. Service/approval/write errors are not mathematical wrong and not acceptance. No expert-final or formalized claim without actual evidence.

Write all new outputs under stages/20261011T061631Z/. Live ROUTES.md and guidance may update; frozen old snapshots/stages stay untouched. Save BASELINE_USE, both actual frontier derivations, exact scope/first unpaid arrow, candidates/reviews/readbacks if any, RESULT, STATE_DELTA, DEPENDENCY_GRAPH, immutable official checkpoint. Root existing FINAL_READY/delivery belong to earlier stages; create stage-local readiness only. Use official .agents/skills/operation/checkpoint/scripts/publish_checkpoint.py and copy new published snapshot into this stage. Save timely partial reasoning and actual native reports before cutoff.

Ops handles separate new branch/archive and remote publication/readback; main does not modify Git remotes/worktrees. At absolute cutoff pause the existing Goal (never mark general goal complete/blocked just for checkpoint) and stop this stage's work. Shutdown does NOT wait for readiness, theorem, expert audit or upload. No next stage is authorized.

## Actual interruption state
The first model request of stage20261011T061631Z failed with revoked original credentials. Goal was actually paused and project stopped at2026-10-11T06:32:37Z; eight-hour research was not completed. No current new fact or native author round. Account-specific recovery awaits the human choice; no automatic restart. Read this stage RESULT and latest checkpoint. Original cutoff remains2026-10-11T14:21:05.888300+00:00.

## Account choice resolved — same-stage recovery
User explicitly authorizes always using the desktop current account and retaining the model, without asking again. Shared Pharos auth now points to that current desktop credential; model/config bytes unchanged. Resume SAME stage, SAME Goal and native main. The interruption checkpoint is historical, not a new stop instruction. Original absolute cutoff remains2026-10-11T14:21:05.888300+00:00. No budget reset and no next stage. Finish required source-cone reading and actual N/X author probes now.

## Source correction received in resumed main, 2026-10-11
C087 has FOUR distinct correct packets; REQ3 statement/proof (especially §§2–5) is the complete-shell radical theorem. REQ4 is a distinct two-monopole/nonnested-spectrum diagnostic and does not supersede REQ3. Main has now read the REQ3 statement and §§1–5; its appendix is not yet newly read. Operator reports full C076 including appendices and MATH003/004; do not credit those reads to main. The same absolute cutoff remains binding.

## Response-commutator caution, 2026-10-11T06:53Z
Derivative closure of I=P(E_ent) gives an annihilator only of incident fields. A total-field relation additionally requires control of every physical-response commutator C_b=partial_b R-R partial_b. Its outgoing complete-wall trace is (b·nu)q; for a nonzero response it cannot vanish identically for nonzero real b. This is unverified operator/main algebra and not a new fact. MAIN_01 now records the additional unpaid transfer arrow explicitly.

## Delivery continuity and optional localization cost, 2026-10-11T07:05Z
Prepare this stage's delivery/RESULT.md, STATE_DELTA.json, BASELINE_USE.md, N_FRONTIER.md, X_FRONTIER.md, ROUTES.md, DEPENDENCY_GRAPH.mmd and actual candidate/receipt/checkpoint material. Names/readiness never trigger early stop. Native main owns mathematical beats and macro audit; ops owns stop audit, new-branch push and remote byte readback. Same absolute cutoff.
Operator's QUANTITATIVE_LOCALIZATION_COST note is an UNVERIFIED fixed-geometry consumer/method bound. It does not require C125 support connectedness, does not produce an N bridge, and should only be used if it sharpens a concrete localization proposal; search overlap before submission.

## Operator status steering07:32UTC
Continue same Goal/stage/cutoff. After max2's natural final report, assess its complete formal/local intermediate candidate for worker-native verification; no general bridge prerequisite. Release advice-helper capacity first, one in-flight submission. sub13 is author-exposed advice, not a fresh reconstruction. Operator's reading of round7 files is not main reading credit or acceptance.

## Same-stage supplement86c5e018 and authentication recovery — 10:44UTC
Main finished full TASK/MATH_REVIEW/N_AUDIT/X_AUDIT and operator two-block note reading. Latest natural reports max102718 and max2_102814 were fully read before reassignment; both released/no active call. Native assign/start launched existing max round10 and max2 round13 at10:43UTC with absolute round caps10/13 and hard timeout5400. Current native status confirms both working. No helper or fact_submit turn; fourth actor slot reserved. N9777 and Xc3b already accepted, no duplicate calls. Main get_goal confirms original thread Goal active after auth reload. The previous turn made progress by completing packet reading and issuing both actual assignments.
N10: actual complete-source primitive-factor remainders, both transpose conditions, separate global consumer. X13: directly check off-compatibility recurrence, two residual blocks with ALLlowerstate, expand first noncanceling old-state term and actual reconstruction. Existing analytic/cyclic candidates stay frozen whole/unverified. Operator note is exposed advice, not independent reconstruction.
Substantive macro completed10:21--10:24 and immutable checkpoint1023 retained. Next beat10:51:05.888300UTC; then each original half-hour boundary. Every substantive progress delivery first needs fixed GitHub bodies/dependencies/receipts/readback; unchanged archived bodies may be linked, new work gets an incremental snapshot by ops. Do not create a duplicate automation. T0 unchanged06:21:05.888300UTC, reserve14:18:05.888300UTC, STOP14:21:05.888300UTC, no next stage.

exec
/bin/bash -lc 'wc -l ../fact_graph/facts/acf7acdfa8c9fb8b.md ../fact_graph/facts/652aba28e912217b.md ../fact_graph/facts/c3b12ad171482057.md ../fact_graph/facts/11da2d95328e9c19.md ../fact_graph/facts/d4f96bc7e23da36d.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/check-referenced-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
   468 ../fact_graph/facts/acf7acdfa8c9fb8b.md
  2757 ../fact_graph/facts/652aba28e912217b.md
   506 ../fact_graph/facts/c3b12ad171482057.md
  1191 ../fact_graph/facts/11da2d95328e9c19.md
  1506 ../fact_graph/facts/d4f96bc7e23da36d.md
  6428 total

exec
/bin/bash -lc 'cat AGENTS.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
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
/bin/bash -lc "sed -n '1,280p' ../fact_graph/facts/acf7acdfa8c9fb8b.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: acf7acdfa8c9fb8b
problem_id: cb-uniqueness-20261010t153933z
author: max2
predecessors: [9186596065d1c965, c3b12ad171482057]
glossary_introduces: {}
external_refs: []
---

## statement
Let k,kappa>0, let theta belong to T=R/(2pi Z), and regard z=X+iY and
w=X-iY as independent complex variables. Put

 P V=4 partial_z partial_w V+
 [k^2+kappa^2(1-kappa(z+w)/2)^(-2)(partial_theta^2+1/4)]V.

A formal transverse series has smooth complex periodic coefficients in
theta. Its pure projection pi keeps exactly the monomials for which
at least one of the z,w exponents is zero, counting the constant once.
Write its pure data as

 H=h_0(theta)+sum_(q>=1)[h_q^+(theta)z^q+h_q^-(theta)w^q].

For a Taylor/Fourier series F=sum f_(a,b,ell)z^a w^b exp(iell theta),
with a,b nonnegative integers and ell an integer, define

 ||F||_(rho,tau)=sum |f_(a,b,ell)| rho^(a+b) exp(tau|ell|),
 rho>0, tau>=0.

A finite norm defines the corresponding coefficient l1 Banach space;
its pure subspace is closed. Let

 I(z^a w^b)=z^(a+1)w^(b+1)/[4(a+1)(b+1)],
 c_ell=k^2+kappa^2(1/4-ell^2)(1-kappa(z+w)/2)^(-2),
 K_ell F=I(c_ell F),
 (T H)_ell=sum_(j>=0)(-K_ell)^j H_ell.                 (1)

The notation T in (1) is a synthesis operator, not the theta circle.
For 0<rho<1/kappa set

 A_rho=(1-kappa rho)^(-2),
 sigma_rho=kappa rho/(1-kappa rho).

The following assertions hold.

1. The sum (1) is well-defined formally, pi T H=H, and P T H=0.
Every formal solution of P V=0 equals T(pi V). For tau>sigma_rho,

 ||T H||_(rho,tau-sigma_rho)
 <=exp(k rho+sigma_rho/2)||H||_(rho,tau).               (2)

The constants are independent of any leading transverse order and of
all truncation degrees. The two variables are both integrated at every
step; no wall-preserving projection is used. A formal PDE solution
converges as a jointly holomorphic germ along T times {(0,0)} if and
only if its pure data do, after smaller positive radii and strip widths.
Here a germ along the circle means one represented on a product of a
positive theta strip and a positive transverse polydisc.

2. Fix alpha in {pi/3,2pi/3}, real a_1,a_2,epsilon, and a positive
integer r. Set g(theta)=epsilon cos(r theta), phi_1=0, phi_2=alpha,
g_1=0, g_2=g, and f_i(theta,t)=a_i t^4+g_i(theta)t^5. The complete
local walls in complex coordinates are

 z_i=e^(i phi_i)(t+i f_i), w_i=e^(-i phi_i)(t-i f_i), i=1,2.

If tau'=tau-sigma_rho>0 and s>0 satisfies

 s+|a_1|s^4<=rho,
 s+|a_2|s^4+|epsilon| exp(r tau')s^5<=rho,              (3)

then the exact wall maps M_i H=(T H)(theta,z_i,w_i) satisfy

 ||M_i H||_(s,tau')<=exp(k rho+sigma_rho/2)||H||_(rho,tau). (4)

Their simultaneous kernel is closed in the specified pure-data Banach
space. At the level of germs, this kernel parametrizes exactly the
analytic full-PDE germs with both complete zero wall traces, with the
radii chosen as above. At the formal level the same equations are
exactly equivalent, without deleting any later compatibility equation
or homogeneous periodic kernel. The explicit coefficient equations are
(9)-(10) below.

3. Now impose precisely the additional hypotheses of fact
c3b12ad171482057. Namely eta=cos(3alpha), zeta=sin(alpha),
D=a_2-eta a_1<0, b=-8D/(kappa^3 zeta)>0,
mu(x)=sqrt(1/4+b(x+1)(x+2)), and n is a positive multiple of three
such that mu(n) is a positive integer. Suppose delta>0 and
mu'(x)>=r/3+delta for every x>=n. Let V be ANY complete compatible
formal solution vanishing below degree n, including arbitrary later
seed coefficients of both signs. Let H=pi V. For every degree d>=n,
all angular frequencies in V_d, and hence in h_d^+,h_d^-, obey

                         |ell|<=mu(d).                 (5)

Put beta=sqrt(b), c_b=3beta/2+1/2, and

 chi_rho=b sigma_rho^2/4,
 D_(rho,n)=k^2 rho^2/[4(n+1)]+sigma_rho^2/[8(n+1)]+2chi_rho.

For every tau>=0 and 0<rho<1/kappa, whenever its right side is finite,

 ||T H||_(rho,tau)
 <=exp(D_(rho,n)+c_b tau)
       ||H||_(rho exp(chi_rho+beta tau),0).             (6)

In fact (6) holds for arbitrary pure data vanishing below n whose
degree-q frequencies obey |ell|<=mu(q), whether or not those data
satisfy the wall equations. Applying it to the wall kernel uses (5).
Thus on the reachable data space, exponential transverse coefficient
growth at real theta already controls positive angular strips; no
separate a priori Fourier analyticity assumption is needed. The effective
transverse radius change is rho -> rho exp(chi_rho+beta tau).

4. Here is a quantitative short-arc consequence. Retain all hypotheses
of assertion 3 and let J be a closed angular interval of length
0<L<=pi, contained in a nonempty open arc of the real circle. Suppose
there are M,R>0 such that, for every d>=n,

 sup_(theta in J)|h_d^+(theta)|+
 sup_(theta in J)|h_d^-(theta)|<=M R^(-d).              (7)

Define A_J=2pi exp(1)/L, Q_J=A_J^(2beta). For any rho,tau satisfying
0<rho<1/kappa, tau>=0 and

 x=Q_J rho exp(chi_rho+beta tau)/R<1,

the full solution converges and obeys the explicit estimate

 ||V||_(rho,tau)
 <=M A_J^(2c_b) exp(D_(rho,n)+c_b tau) x^n
   [(2beta n+2c_b+1)/(1-x)+2beta x/(1-x)^2].           (8)

There always exist rho>0 and tau>0 satisfying this inequality.
Consequently a complete formal jet in this strict-cone regime that has
an analytic pure-data representative on ANY nonempty angular arc has
a jointly analytic representative around the entire circle, at a
smaller transverse radius. A full analytic PDE representative on an
arc is sufficient, because its pure data satisfy (7) on a smaller arc
and polydisc. The global representative agrees with that local one
where both are defined. The bound applies to the entire compatible
series, retaining every seed parameter; it does not assume finitely
many resonances or Fourier modes overall.

If an actual analytic PDE field is given on a connected, safe full-circle
fluid sector and already agrees with the arc representative on a nonempty
open part of that sector, its equality with the constructed germ extends
through their connected common sector. This is an equality only on that
explicit common fluid set; no values in material or hidden fluid are
identified by the assertion.

5. In assertion 4 the interval J may be replaced by ANY compact set E
contained in a closed interval of length at most pi and having positive
Lebesgue measure |E|. In (7) take the two suprema over E; in (8) replace
L by |E|, A_J by A_E=2pi exp(1)/|E|, and Q_J by A_E^(2beta).

In particular define the pointwise pure-data convergence set

 C(H)={theta in T: both sum_(d>=n)h_d^+(theta)z^d and
                    sum_(d>=n)h_d^-(theta)w^d
                    have a positive ordinary radius of convergence}.

This set is measurable. There is a dichotomy: either the full compatible
formal solution V has a jointly analytic full-circle germ, in which case
C(H)=T, or C(H) has Lebesgue measure zero. Positive radii need not be
uniform in theta in the hypothesis; positive measure of C(H) suffices.
This is a restriction on the convergence of the complete reachable data,
not a proof that either alternative holds for an individual normalized
seed. It also does not prescribe the coefficients of any physical field.

This is a radius-losing analytic lifting result. It is NOT a fixed
L2 short-arc lower bound, a closed restriction range in L2, automatic
convergence of every normalized formal seed, a common radius for an
uncontrolled infinite family, or a relation on general smooth X geometry.
The required initial arc estimate (7) has not been deduced from the
physical hypotheses of general CB uniqueness.

## proof
### A. Formal synthesis and exact all-order wall constraints

On every monomial 4 partial_z partial_w I is the identity. Each K_ell
raises BOTH exponents by at least one. Its j-th iterate raises total
degree at least 2j. Hence every coefficient in (1) is a finite sum,
with only finitely many angular derivatives of smooth coefficients.
The geometric-series identity gives V=H-I(c V), frequency by frequency.
The pure projection of the second term is zero. Applying 4partial_z
partial_w and using partial_z partial_w H=0 proves P V=0.
Conversely, integrating P V=0 gives V=pi V-I(c V); coefficient
induction gives the unique solution (1). No analytic convergence has
been invoked here.

For explicit coefficient use, write v_(a,b,ell) for the coefficient of
z^a w^b exp(iell theta). The pure coefficients are prescribed by H.
For A,B>=1 the mixed coefficients obey

 4AB v_(A,B,ell)=-k^2 v_(A-1,B-1,ell)
 -kappa^2(1/4-ell^2)
  *sum_(u=0)^(A-1)sum_(v=0)^(B-1)
   (u+v+1)binom(u+v,u)(kappa/2)^(u+v)
        v_(A-1-u,B-1-v,ell).                           (9)

The index v in these finite sums is an integer, while v with a tuple
subscript denotes the series coefficient. Formula (9) comes from
(1-t)^(-2)=sum_(h>=0)(h+1)t^h and the binomial expansion of (z+w)^h.
Each right-hand coefficient has smaller total degree.

For nonnegative integers a,b,p define

 E_(a,b,p)=i^p sum_(h=0)^p (-1)^(p-h)binom(a,h)binom(b,p-h),

with binomial coefficients zero outside their integer range. Put
v_(a,b)(theta)=sum_ell v_(a,b,ell)exp(iell theta). The COMPLETE
coefficient of t^N on wall i is

 sum_(a,b,p,u: a+b+3p+u=N, 0<=u<=p<=a+b)
  e^(i(a-b)phi_i) E_(a,b,p)binom(p,u)
             a_i^(p-u)g_i(theta)^u v_(a,b)(theta).       (10)

It must equal zero for every N>=0 and both i. The convention 0^0=1
in polynomial expansions is used. To verify (10), substitute the wall
in z^a w^b, factor t^(a+b), and expand
(1+i f_i/t)^a(1-i f_i/t)^b. The coefficient of (f_i/t)^p is E_(a,b,p),
and (f_i/t)^p=sum_(u=0)^p binom(p,u)a_i^(p-u)g_i^u t^(3p+u).
Every sum is finite at a fixed N. For i=2 the coefficient of exp(iell theta)
in g^u v_(a,b) is exactly

 (epsilon/2)^u sum_(h=0)^u binom(u,h)
                      v_(a,b,ell-(u-2h)r).

For i=1 only u=0 contributes. Thus (9)-(10) explicitly retain every
Fourier convolution, repeated wall displacement, and transverse order.
They are not equations with arbitrary independently prescribed forcing.

Because (9) is the same full PDE recursion, and (10) is the same full
wall extraction, their harmonic decomposition is exactly the triangular
system in fact c3b12ad171482057, proof (P2)-(P9). In particular its
resonant degree l+3 equation retains

 K_l T_l A_l=-R_l^0,
 K_l=cos(l alpha)kappa zeta l/[8(l+1)(l+2)],
 T_l=kappa^2(partial_theta^2+mu(l)^2),

with the entire residual and all actual zero-mode compatibility equations.
This comparison uses the accepted fact in its stated strict-cone setting;
the general formal equivalence of (9)-(10) does not require that setting.

### B. The two-factorial estimate for the full variable coefficient

For a fixed frequency ell and rho<1/kappa, absolute coefficient summation
gives exactly

 ||(1-kappa(z+w)/2)^(-2)||_rho
   =sum_(h>=0)(h+1)(kappa rho)^h=A_rho.

Consequently ||c_ell||_rho<=M_ell, where
M_ell=k^2+kappa^2(ell^2+1/4)A_rho.

Consider a coefficient convolution path starting from z^a w^b and
using j factors of c_ell. Multiplication adds nonnegative exponents.
Before the h-th integration the exponents are at least a+h-1 and
b+h-1. The product of integration denominators is therefore at least
4^j(a+1)_j(b+1)_j, where (s)_j=s(s+1)...(s+j-1), with (s)_0=1.
Take absolute coefficients, sum over all j coefficient choices of c_ell,
and use their product l1 norm M_ell^j. This proves

 ||K_ell^j(z^a w^b)||_rho
 <=rho^(a+b)(M_ell rho^2/4)^j/[(a+1)_j(b+1)_j].       (11)

For arbitrary H_ell, since each rising factorial is at least j!,

 ||K_ell^j H_ell||_rho
 <=(M_ell rho^2)^j ||H_ell||_rho/[4^j(j!)^2].          (12)

The inequality binom(2j,j)<=4^j gives
sum_(j>=0) x^(2j)/[4^j(j!)^2]<=cosh(x)<=exp(x).
Also, by squaring or the triangle inequality for square roots of
nonnegative sums,

 rho sqrt(M_ell)<=k rho+sigma_rho/2+sigma_rho|ell|.


exec
/bin/bash -lc "sed -n '1,275p' ../fact_graph/facts/c3b12ad171482057.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: c3b12ad171482057
problem_id: cb-uniqueness-20261010t153933z
author: max2
predecessors: [9186596065d1c965]
glossary_introduces: {}
external_refs: []
---

## statement
# Complete formal solution space above a separated resonance

Let k,kappa>0, alpha in {pi/3,2pi/3}, eta=cos(3alpha),
zeta=sin(alpha), theta in T=R/(2pi Z), and let v_1=(1,0),
v_2=(cos(alpha),sin(alpha)). Let w_i be v_i rotated by pi/2.
Let a_1,a_2,epsilon be real constants and r a positive integer. Set

  f_1(theta,t)=a_1 t^4,
  f_2(theta,t)=a_2 t^4+epsilon cos(r theta)t^5,
  D=a_2-eta a_1<0,
  b=-8D/(kappa^3 zeta)>0,
  mu(x)=sqrt(1/4+b(x+1)(x+2)), x>=0,
  L=kappa^2(partial_theta^2+1/4).

Fix n in {3,6,9,...} such that m=mu(n) is a positive integer.
Suppose there is delta>0 such that mu'(x)>=r/3+delta for every x>=n.
Let X,Y be real transverse coordinates and t a real wall parameter.
For nonnegative integers d write H_d(X,Y)=Im(X+iY)^d and
C_d(X,Y)=Re(X+iY)^d.

Then the coefficientwise system

  (partial_X^2+partial_Y^2)V+k^2 V+(1-kappa X)^(-2)L V=0,
  V(theta,t v_i+f_i(theta,t)w_i)=0, i=1,2,

has exactly one formal solution V=sum_{d>=n}V_d satisfying

  V_n=e^(im theta)H_n,
  supp Fourier(V_{n+s}) subset {m+q r: q in Z, |q|<=floor(s/3)}
  for every integer s>=0.

Here V_d is a homogeneous polynomial of degree d in X,Y with smooth
complex periodic coefficients, and its Fourier support means the union
of the supports of those scalar coefficients. Uniqueness is within the
printed support cone. No uniqueness among formal series outside it is
asserted. Negative leading frequency gives the conjugate solution.

Every scalar coefficient is a trigonometric polynomial. The construction
retains every actual periodic kernel: at each later harmonic degree
l=n+3j, j>=1, the entire forcing lies in the stated cone, whereas all
periodic zero modes of

  T_l=L-8(l+1)(l+2)D/(kappa zeta)

lie outside it. Their forcing is identically zero before their amplitudes
are set to zero. On the retained frequencies ell the multiplier obeys

  kappa^2(mu(l)^2-ell^2)>=3 kappa^2 delta j mu(l).

There is also a complete, but nonanalytic, growth bound. Put z=X+iY,
w=X-iY. For a homogeneous polynomial
P=sum_{a+c=d,ell in Z}p_{a,c,ell}e^(iell theta)z^a w^c,
where a,c are nonnegative integers, define

  ||P||_{tau,m}=sum |p_{a,c,ell}| exp(tau |ell-m|), tau>=0.

For each tau>=0 there is C_tau>0, depending only on
k,kappa,a_1,a_2,epsilon,r,delta,tau (not on n when these data and delta
are fixed), such that

  ||V_{n+s}||_{tau,m} <= [C_tau (n+1)^2]^s s!, s>=0.

This is a Gevrey-one upper bound in excess transverse degree, in the
explicit coefficient convention just defined. It does NOT establish
either convergence or divergence of V. In particular it supplies no
positive transverse radius for an actual full-circle fluid sector.

The complete higher-order formal solution space can also be described.
For the same fixed data set

  A_n={q in {3,6,9,...}: q>=n and mu(q) is a positive integer}.

For each q in A_n, let V^{q,+} be the normalized solution just constructed
with leading degree q and positive leading frequency mu(q), and let
V^{q,-} be its conjugate. Then EVERY formal solution of the two-wall/PDE
system vanishing in degrees below n has the unique form

  sum_{q in A_n}(c_{q,+} V^{q,+}+c_{q,-} V^{q,-}),

where the complex numbers c_{q,+},c_{q,-} are arbitrary. This sum is
interpreted coefficientwise: only finitely many summands contribute at
any fixed transverse degree. In particular, all actual later periodic
kernels are retained as independent formal seed parameters. At degree q
the Fourier coefficient at +/-mu(q) is exactly c_{q,+/-}H_q; lower seeds
have no component at either frequency.

If A_n is infinite, some of these complete compatible formal series
diverge: choosing c_{n,+}=1 and, for q>n in A_n,
c_{q,+}=exp(q^2), with all c_{q,-}=0, gives no uniformly convergent normal Taylor
series on any positive-radius full-circle transverse sector. This does
not establish divergence of an individual normalized V^{q,+}.
Arithmetic infinitude is a separate hypothesis, not proved here.

Conditional consequence, using native fact 9186596065d1c965: define

  S_b={ell in Z: ell^2=1/4+b(q+1)(q+2) for some q in {3,6,9,...}},

and let H_{S_b} be the closed span in L2(T) of exp(iell theta), ell in S_b.
If A_n is infinite and epsilon!=0, no closed complex linear subspace M
of L2(T) containing every angular coefficient of all the normalized seeds
V^{q,+/-}, q in A_n, can have the form

  M=(iota+K)H_{S_b},

where iota is inclusion in L2(T) and K:H_{S_b}->L2(T) is a compact
linear operator. The actual-germ version of this obstruction still
requires actual germs and a common full-circle fluid sector.

These are local formal statements for the two exact analytic wall graphs.
They construct no physical scattering field, obstacle pair, additional
source, open-fluid relation, or general X/CB/SC uniqueness theorem.

## proof
# Complete formal construction and its growth estimate

## 1. Canonical transverse inversion and both wall equations

Use the notation of the statement. In independent complex polynomial
variables z=X+iY,w=X-iY, Delta_perp=4 partial_z partial_w. For a
homogeneous polynomial of degree d-2 define

  I_d(z^a w^c)=z^(a+1)w^(c+1)/[4(a+1)(c+1)].                 (P1)

Then Delta_perp I_d is the identity, and I_d has no pure z^d or w^d
monomials. All homogeneous solutions of the prescribed Laplacian differ
from I_d of the right-hand side by u C_d+v H_d. This follows by applying
partial_z partial_w to the monomial expansion: its kernel consists of
the two pure monomials. This also fixes a convention for every free
harmonic amplitude.

We use the exact recurrence (9)--(11) of fact 9186596065d1c965:

  P_d=I_d[-k^2 V_{d-2}
        -sum_{h=0}^{d-n-2}(h+1)kappa^h X^h L V_{d-2-h}],    (P2)
  b_{i,d}=-[t^d]sum_{q<d}V_q(theta,t v_i+f_i(theta,t)w_i).  (P3)

Set c=b_{1,d}-P_d(v_1). If sin(d alpha)!=0, then

  V_d=P_d+c C_d+
      [b_{2,d}-P_d(v_2)-c cos(d alpha)]H_d/sin(d alpha).    (P4)

The absolute value of the sine is zeta at every such degree. If d is
a positive multiple of three, define W_d=P_d+c C_d. The compatibility
condition is

  R_d=b_{2,d}-cos(d alpha)b_{1,d}
       -P_d(v_2)+cos(d alpha)P_d(v_1)=0.                  (P5)

When it holds, V_d=W_d+A_d H_d, where A_d is an as yet undetermined
smooth periodic function. No kernel has been divided in (P4) or (P5).

## 2. The complete triangular block

Set V_d=0 for d<n and V_n=e^(im theta)H_n. The accepted recurrence
gives V_{n+1}=0, V_{n+2}=-(k^2+L)e^(im theta)(X^2+Y^2)H_n/[4(n+1)].
At degree n+3, (P5) is zero precisely because m^2=mu(n)^2.

Now fix l=n+3j, j>=1. Suppose all coefficients below l have been fixed
and compatibility at degree l has already been satisfied by the preceding
block. Calculate W_l by (P2)--(P5) and leave V_l=W_l+A_l H_l.
The coefficient V_{l+1} is independent of A_l: its PDE uses degrees
at most l-1, and every nonconstant wall substitution costs at least
three degrees. Calculate it by (P4). The coefficient V_{l+2} can be
calculated after A_l is fixed. Its variation is

  delta V_{l+2}=-(k^2+L)A_l (X^2+Y^2)H_l/[4(l+1)].        (P6)

Indeed its changed wall values are zero, and this particular polynomial
also has zero values on both rays. Degree l+3 compatibility uses degrees
at most l+1 in the PDE and at most l in the wall values. Consequently
neither V_{l+2} nor any later free coefficient enters it.

Let sigma_l=cos(l alpha). Vary A_l alone, keeping lower coefficients
fixed. At degree l+3 the changed PDE right-hand side is
-2 kappa X(L A_l)H_l. Its canonical inverse is

  -kappa(L A_l)[(X^2+Y^2)H_{l+1}/(4(l+2))
            +(X^2+Y^2)^2 H_{l-1}/(8(l+1))].              (P7)

To verify (P7), use 2XH_l=H_{l+1}+(X^2+Y^2)H_{l-1} and
Delta_perp((X^2+Y^2)^a H_q)=4a(q+a)(X^2+Y^2)^(a-1)H_q.
At v_1 it is zero and at v_2 it is
-kappa sigma_l zeta l (L A_l)/[8(l+1)(l+2)]. The required wall
values vary by -l a_1 A_l and -l sigma_l a_2 A_l. Thus (P5) at l+3
changes by

  K_l T_l A_l,
  K_l=sigma_l kappa zeta l/[8(l+1)(l+2)].                (P8)

The fifth-wall term acts on V_l first at l+4. All higher powers of the
wall displacements cost still more. Let R_l^0 be the complete residual
(P5) at degree l+3 with A_l=0. Then its exact equation is

  K_l T_l A_l=-R_l^0.                                  (P9)

This defines R_l^0 by finite coefficient extraction and includes every
background, fifth-wall and nonlinear wall-substitution contribution.
It is not a prescribed independent forcing.

After solving (P9), fix V_l, compute V_{l+2}, and compute W_{l+3}.
The compatibility for W_{l+3} is now paid. This advances the induction
by three degrees. The described order verifies all PDE coefficients and
both complete formal wall identities, with no circular dependence.

## 3. Support induction and all actual kernels

Denote E_s={m+q r: |q|<=floor(s/3)}, for s>=0. All transverse inversions,
ray evaluations and theta derivatives preserve theta frequencies.

A contribution to a wall coefficient from V_{n+t} using p>=1 normal
displacements, of which a are fifth-wall factors, has degree
n+t+3p+a and shifts theta frequency by at most ar. Here 0<=a<=p;
on the first wall a=0. The binomial expansion of a homogeneous
polynomial gives exactly these possibilities and finitely many at each
degree, including mixed powers and repeated fifth coefficients.

If the final degree is n+s, the shift count from the leading m is at
most

  floor((s-3p-a)/3)+a=floor((s-a)/3)-p+a<=floor(s/3).      (P10)

At a resonant compatibility degree s=3j+3 it is at most j, because

  j+1-p-ceil(a/3)+a<=j.                                  (P11)

For a=0 this uses p>=1; for a>=1 use p>=a and ceil(a/3)>=1.
The PDE for degree l+3 uses coefficients of degree at most l+1,
which have shift count at most j. For W_l alone the count is at most
j-1, by the same calculation with s=3j. Formula (P4) consequently
also gives the required count for V_{l+1} before A_l has been fixed.
These observations prove inductively that the complete R_l^0 in (P9)
is supported in E_{3j}.

By integration of the derivative hypothesis,

  mu(l)>=m+rj+3delta j.

Every ell in E_{3j} satisfies |ell|<=m+rj. Hence

  kappa^2(mu(l)^2-ell^2)
    >=3kappa^2 delta j mu(l)>0.                          (P12)

Define A_l at each ell in E_{3j} by (P9) and set all its other Fourier
coefficients to zero. If mu(l) is an integer, both of the actual periodic
zero modes +/-mu(l) lie outside E_{3j}. The residual there is zero by
(P10)--(P11), before either free amplitude is set to zero. Thus (P9)
is solved at every Fourier frequency. This proves existence.

For uniqueness within the cone, the first degree at which two normalized
solutions differ is harmonic and has degree l in 3N. It has form A_l H_l;
the lower coefficients of the difference are zero. Its next resonant
compatibility is T_l A_l=0 by (P8). Its support is in E_{l-n}, on
which (P12) is nonzero. Therefore A_l=0, a contradiction. Real coefficients
in all equations prove the assertion about complex conjugation.

## 4. A simultaneous coefficient majorant

Write u_d=||V_d||_{tau,m}. Evaluation on either unit ray and multiplication
by X have norm at most one in this norm. From (P1),

  ||I_d F||_{tau,m} <= ||F||_{tau,m}/[4(d-1)],            (P13)

since (a+1)(c+1)>=a+c+1=d-1. For coefficients already inside the cone,

  ||L V_q||_{tau,m}<=M_q u_q,

exec
/bin/bash -lc "rg -n '"'^#|''^Statement|''^Proof|''^```|Assume|Suppose|under the|Under the|reduced|narrowed'"' ../fact_graph/facts/acf7acdfa8c9fb8b.md ../fact_graph/facts/652aba28e912217b.md ../fact_graph/facts/c3b12ad171482057.md ../fact_graph/facts/11da2d95328e9c19.md ../fact_graph/facts/d4f96bc7e23da36d.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
../fact_graph/facts/d4f96bc7e23da36d.md:10:## statement
../fact_graph/facts/d4f96bc7e23da36d.md:11:# Complete right reduction, its cubic method obstruction, and exact scalar branch organization
../fact_graph/facts/d4f96bc7e23da36d.md:23:Assume an EXISTING positive integer n divisible by3 has mu(n) a positive
../fact_graph/facts/d4f96bc7e23da36d.md:93:Then the following is one proposition about the exact reduced system.
../fact_graph/facts/d4f96bc7e23da36d.md:115:has to be conjugated and right-reduced. Every derivative of every
../fact_graph/facts/d4f96bc7e23da36d.md:140:2. **A cubic obstruction in the ACTUAL right-reduced rows.**
../fact_graph/facts/d4f96bc7e23da36d.md:169:existing origin of either sign, the absolute sum of reduced path weights
../fact_graph/facts/d4f96bc7e23da36d.md:258:## proof
../fact_graph/facts/d4f96bc7e23da36d.md:259:# Whole proof of the complete right-reduction proposition
../fact_graph/facts/d4f96bc7e23da36d.md:278:# All-gap right reduction: a new cubic obstruction and the complete-column remainder
../fact_graph/facts/d4f96bc7e23da36d.md:290:## 1. The full system and the actual closure question
../fact_graph/facts/d4f96bc7e23da36d.md:327:For a general source with these bottom conditions retained, the reduced
../fact_graph/facts/d4f96bc7e23da36d.md:347:in epsilon in the stated subfamily. This is a reduced-row obstruction,
../fact_graph/facts/d4f96bc7e23da36d.md:350:## 2. The exact noncommutative recursion, at every gap
../fact_graph/facts/d4f96bc7e23da36d.md:420:## 3. Scope of the scalar test
../fact_graph/facts/d4f96bc7e23da36d.md:444:The unique right-reduced matrix in these amplitude coordinates is
../fact_graph/facts/d4f96bc7e23da36d.md:449:## 4. Finite exact coefficient prescription for the first superquadratic row
../fact_graph/facts/d4f96bc7e23da36d.md:520:The first two reduced scalar rows obtained from(12)--(16) agree with
../fact_graph/facts/d4f96bc7e23da36d.md:579:## 5. Why the actual analytic normalization does not remove this term
../fact_graph/facts/d4f96bc7e23da36d.md:586:The reduced system is already scalar in theta. Thus conjugating it
../fact_graph/facts/d4f96bc7e23da36d.md:587:introduces no positive angular differential orders to be reduced.
../fact_graph/facts/d4f96bc7e23da36d.md:624:same fully reduced system.
../fact_graph/facts/d4f96bc7e23da36d.md:634:## 6. This is an obstruction to a genuinely reachable absolute path sum
../fact_graph/facts/d4f96bc7e23da36d.md:637:canonical reduced recurrence from(4) in the scalar case(10).
../fact_graph/facts/d4f96bc7e23da36d.md:655:weights of the COMPLETE reduced path family diverges at every
../fact_graph/facts/d4f96bc7e23da36d.md:665:## 7. Generic nonzero cosine coefficients: an exact degree/parity extension
../fact_graph/facts/d4f96bc7e23da36d.md:694:third reduced row is a scalar rational function of p, independent
../fact_graph/facts/d4f96bc7e23da36d.md:713:subfamily, the actual same-frequency third reduced row grows with
../fact_graph/facts/d4f96bc7e23da36d.md:727:## 8. Why the signed full-column route remains credible
../fact_graph/facts/d4f96bc7e23da36d.md:761:which reproduces(18). Thus the cubic reduced row has also been
../fact_graph/facts/d4f96bc7e23da36d.md:776:column obstruction from the reduced positive-path obstruction.
../fact_graph/facts/d4f96bc7e23da36d.md:785:## 9. Exact current frontier
../fact_graph/facts/d4f96bc7e23da36d.md:787:The proposed quadratic all-gap RIGHT-reduced-row strategy is refuted
../fact_graph/facts/d4f96bc7e23da36d.md:803:quadratic reduced-row envelope or an unsigned path estimate. The
../fact_graph/facts/d4f96bc7e23da36d.md:811:## 10. Computation and literature ledger
../fact_graph/facts/d4f96bc7e23da36d.md:840:## 11. An exact all-order full-branch logarithmic equation in the scalar subcase
../fact_graph/facts/d4f96bc7e23da36d.md:974:## 12. The obstruction holds for every fixed k,kappa>0 in this subfamily
../fact_graph/facts/d4f96bc7e23da36d.md:1036:## Submission clarifications and checkable finite arithmetic
../fact_graph/facts/d4f96bc7e23da36d.md:1055:and hence leaves every reduced row unchanged.
../fact_graph/facts/d4f96bc7e23da36d.md:1136:### Complete arbitrary-fixed-K rational data
../fact_graph/facts/d4f96bc7e23da36d.md:1138:```json
../fact_graph/facts/d4f96bc7e23da36d.md:1293:```
../fact_graph/facts/d4f96bc7e23da36d.md:1295:### Supplementary implementation of that finite recipe
../fact_graph/facts/d4f96bc7e23da36d.md:1304:```python
../fact_graph/facts/d4f96bc7e23da36d.md:1305:"""Exact scalar test of the actual fully reduced system; evidence, not proof.
../fact_graph/facts/d4f96bc7e23da36d.md:1413:    print("reduced_row",j,"elapsed",round(time.monotonic()-t0,3),flush=True)
../fact_graph/facts/d4f96bc7e23da36d.md:1469:# Independent full canonical-column recurrence, before any polynomial right division.
../fact_graph/facts/d4f96bc7e23da36d.md:1497:```
../fact_graph/facts/d4f96bc7e23da36d.md:1505:## intuition
../fact_graph/facts/d4f96bc7e23da36d.md:1506:The unique fully reduced rows still have a cubic obstruction; the complete signed columns retain cancellations involving both nonresonant characters. An exact scalar Goursat logarithm organizes the surviving analytic question without assuming its solution.
../fact_graph/facts/c3b12ad171482057.md:10:## statement
../fact_graph/facts/c3b12ad171482057.md:11:# Complete formal solution space above a separated resonance
../fact_graph/facts/c3b12ad171482057.md:26:Suppose there is delta>0 such that mu'(x)>=r/3+delta for every x>=n.
../fact_graph/facts/c3b12ad171482057.md:123:## proof
../fact_graph/facts/c3b12ad171482057.md:124:# Complete formal construction and its growth estimate
../fact_graph/facts/c3b12ad171482057.md:126:## 1. Canonical transverse inversion and both wall equations
../fact_graph/facts/c3b12ad171482057.md:162:## 2. The complete triangular block
../fact_graph/facts/c3b12ad171482057.md:168:Now fix l=n+3j, j>=1. Suppose all coefficients below l have been fixed
../fact_graph/facts/c3b12ad171482057.md:215:## 3. Support induction and all actual kernels
../fact_graph/facts/c3b12ad171482057.md:266:## 4. A simultaneous coefficient majorant
../fact_graph/facts/c3b12ad171482057.md:318:## 5. Closing a factorial bound
../fact_graph/facts/c3b12ad171482057.md:336:Suppose inductively that u_{n+t}<=B^t t! for the already fixed t<s.
../fact_graph/facts/c3b12ad171482057.md:421:## 6. Completeness of the formal seed family and a conditional divergence
../fact_graph/facts/c3b12ad171482057.md:456:Suppose now that A_n is infinite. Choose c_{n,+}=1, c_{q,+}=exp(q^2)
../fact_graph/facts/c3b12ad171482057.md:486:## 7. Scope and the formal conditional consequence
../fact_graph/facts/c3b12ad171482057.md:505:## intuition
../fact_graph/facts/11da2d95328e9c19.md:10:## statement
../fact_graph/facts/11da2d95328e9c19.md:11:# Joint analytic normalization and an invariant obstruction in the full Schur rows
../fact_graph/facts/11da2d95328e9c19.md:19:## Definitions and hypotheses
../fact_graph/facts/11da2d95328e9c19.md:31:Assume that an integer n>=3 divisible by3 satisfies mu(n) in the
../fact_graph/facts/11da2d95328e9c19.md:97:## Proposed conclusion
../fact_graph/facts/11da2d95328e9c19.md:202:**4. The first fully right-reduced transformed row nevertheless has
../fact_graph/facts/11da2d95328e9c19.md:273:## proof
../fact_graph/facts/11da2d95328e9c19.md:274:# Joint axis normalization with a fixed analytic inverse
../fact_graph/facts/11da2d95328e9c19.md:282:## 1. Fixed model and the assertion being audited
../fact_graph/facts/11da2d95328e9c19.md:293:Assume an EXISTING n in {3,6,...} has mu(n) a positive integer and
../fact_graph/facts/11da2d95328e9c19.md:310:## 2. Exact first row, including background and g''
../fact_graph/facts/11da2d95328e9c19.md:356:## 3. Uniform leading coefficient and signs
../fact_graph/facts/11da2d95328e9c19.md:420:## 4. The original amplitude is not initially the straightened axis
../fact_graph/facts/11da2d95328e9c19.md:434:These two terms cancel EXACTLY. Mixed terms stay mixed under the
../fact_graph/facts/11da2d95328e9c19.md:445:## 5. A real analytic joint map and an explicit inverse estimate
../fact_graph/facts/11da2d95328e9c19.md:544:## 6. Grading, rotation, and all later true kernels
../fact_graph/facts/11da2d95328e9c19.md:578:## 7. Zero input strip is treated by bandwidth, not negative widths
../fact_graph/facts/11da2d95328e9c19.md:594:## 8. Exact scope of the first cancellation
../fact_graph/facts/11da2d95328e9c19.md:620:# Complete conjugacy and an all-gap obstruction that it preserves
../fact_graph/facts/11da2d95328e9c19.md:635:## 1. Complete objects and exact direction
../fact_graph/facts/11da2d95328e9c19.md:697:## 2. Exact forced Schur covariance, including both nonresonant characters
../fact_graph/facts/11da2d95328e9c19.md:754:## 3. The all-gap statement
../fact_graph/facts/11da2d95328e9c19.md:780:## 4. Proof of the full principal coefficient before conjugacy
../fact_graph/facts/11da2d95328e9c19.md:832:## 5. The substitution's principal coefficients and their cancellation
../fact_graph/facts/11da2d95328e9c19.md:903:## 5a. The obstruction persists under higher analytic coordinate corrections
../fact_graph/facts/11da2d95328e9c19.md:948:## 6. Cones, actual kernels, and what the obstruction does not say
../fact_graph/facts/11da2d95328e9c19.md:986:a further, genuinely reduced state, and does NOT lower-bound (19).
../fact_graph/facts/11da2d95328e9c19.md:995:## 6a. A positive joint-order result on the complete first reduced row
../fact_graph/facts/11da2d95328e9c19.md:1044:This proves Bscr_(p+3,p)F=Hcal_p F under the symbolic test, with no
../fact_graph/facts/11da2d95328e9c19.md:1054:the quotient on the full earlier row, yields the first fully reduced
../fact_graph/facts/11da2d95328e9c19.md:1102:linear, rather than quadratic, growth for the complete first reduced
../fact_graph/facts/11da2d95328e9c19.md:1132:longer gap and does not establish (20). No bound for a reduced amplitude
../fact_graph/facts/11da2d95328e9c19.md:1135:## 7. Exact analytic target and already-paid field reconstruction
../fact_graph/facts/11da2d95328e9c19.md:1174:## 8. Result of the proposed normalization test
../fact_graph/facts/11da2d95328e9c19.md:1190:## intuition
../fact_graph/facts/11da2d95328e9c19.md:1191:A single analytic angle/transverse substitution normalizes the first compatible response for both angular signs while preserving the complete forced Schur problem. Its fixed-frequency raw all-gap leading coefficients are coordinate invariants, but the first fully right-reduced row improves to linear cone growth. The complete signed canonical-column estimate remains explicitly unpaid.
../fact_graph/facts/acf7acdfa8c9fb8b.md:10:## statement
../fact_graph/facts/acf7acdfa8c9fb8b.md:88:such that mu(n) is a positive integer. Suppose delta>0 and
../fact_graph/facts/acf7acdfa8c9fb8b.md:117:0<L<=pi, contained in a nonempty open arc of the real circle. Suppose
../fact_graph/facts/acf7acdfa8c9fb8b.md:178:## proof
../fact_graph/facts/acf7acdfa8c9fb8b.md:179:### A. Formal synthesis and exact all-order wall constraints
../fact_graph/facts/acf7acdfa8c9fb8b.md:247:### B. The two-factorial estimate for the full variable coefficient
../fact_graph/facts/acf7acdfa8c9fb8b.md:317:### C. Reachable bandwidth from the accepted complete classification
../fact_graph/facts/acf7acdfa8c9fb8b.md:359:### D. Elementary arc interpolation and full-circle analytic lifting
../fact_graph/facts/acf7acdfa8c9fb8b.md:426:### E. Positive-measure interpolation and the convergence dichotomy
../fact_graph/facts/acf7acdfa8c9fb8b.md:467:## intuition
../fact_graph/facts/652aba28e912217b.md:10:## statement
../fact_graph/facts/652aba28e912217b.md:11:# Analytic first-wall reduction and the complete second-wall operator
../fact_graph/facts/652aba28e912217b.md:333:These are local statements under the precise analytic wall and strict
../fact_graph/facts/652aba28e912217b.md:338:## proof
../fact_graph/facts/652aba28e912217b.md:339:# Proof of the integrated first-wall and second-wall theorem
../fact_graph/facts/652aba28e912217b.md:355:Proof organization:
../fact_graph/facts/652aba28e912217b.md:373:# Part A. Exact finite residual extraction
../fact_graph/facts/652aba28e912217b.md:375:## 1. Definitions and the complete finite state
../fact_graph/facts/652aba28e912217b.md:439:## 2. Direct off-compatibility check of the clean column
../fact_graph/facts/652aba28e912217b.md:556:## 3. The two actual rows and exactly what their transform cancels
../fact_graph/facts/652aba28e912217b.md:617:It is not yet the principal operator of a fully reduced older state.
../fact_graph/facts/652aba28e912217b.md:620:## 4. Every older harmonic column, with its actual coefficient
../fact_graph/facts/652aba28e912217b.md:705:# Part B. Complete scalar coefficient table
../fact_graph/facts/652aba28e912217b.md:817:# Part C. Whole-state right reduction and reconstruction
../fact_graph/facts/652aba28e912217b.md:819:## 1. Direct proof of the eighth-derivative inherited term
../fact_graph/facts/652aba28e912217b.md:884:## 2. Direct proof of all three highest fifth-wall words
../fact_graph/facts/652aba28e912217b.md:934:## 3. Elimination on the WHOLE inherited compatible state
../fact_graph/facts/652aba28e912217b.md:952:To construct the completely reduced row (39), process its amplitude
../fact_graph/facts/652aba28e912217b.md:955:by Q times the ENTIRE already reduced row for A_p. Add these terms
../fact_graph/facts/652aba28e912217b.md:1030:Equations (C1)--(C4),(43)--(44) give the entire nearest inherited reduced
../fact_graph/facts/652aba28e912217b.md:1035:## 4. The first surviving geometry-jet coefficient and reconstruction
../fact_graph/facts/652aba28e912217b.md:1053:fully reduced physical row (42), the extra term Scal_q Hcal_p restores
../fact_graph/facts/652aba28e912217b.md:1064:earlier compatible state. It does not vanish under the previous
../fact_graph/facts/652aba28e912217b.md:1067:coefficient of A_p in the reduced triangular matrix. They may of course
../fact_graph/facts/652aba28e912217b.md:1077:## 5. Actual compatible background: two further high-degree cancellations
../fact_graph/facts/652aba28e912217b.md:1138:exact coefficient statement about the reduced triangular system,
../fact_graph/facts/652aba28e912217b.md:1154:## 6. Finite reconstruction estimates in the actual coefficient norm
../fact_graph/facts/652aba28e912217b.md:1261:# Part D0. The complete first-row coefficient norm
../fact_graph/facts/652aba28e912217b.md:1270:## 4. A coefficient estimate that closes on the first-neighbor strip
../fact_graph/facts/652aba28e912217b.md:1326:# Part D. The complete next cosine row
../fact_graph/facts/652aba28e912217b.md:1330:The input to the reduced operator is exp(iell theta); ell is NOT
../fact_graph/facts/652aba28e912217b.md:1332:has already reduced the amplitude derivative order to one.
../fact_graph/facts/652aba28e912217b.md:1361:## Five exact Fourier shifts
../fact_graph/facts/652aba28e912217b.md:1413:## A full-row norm with a singled-out cubic scalar term
../fact_graph/facts/652aba28e912217b.md:1486:# Part E. Correlated older loads and retained residual coordinates
../fact_graph/facts/652aba28e912217b.md:1512:## Reusing the actual first row
../fact_graph/facts/652aba28e912217b.md:1537:## Keeping the residual as a coordinate
../fact_graph/facts/652aba28e912217b.md:1586:# Part F. Signed analytic coordinate and first-wall reduction
../fact_graph/facts/652aba28e912217b.md:1588:## 1. Fixed objects and the complete two-residual block
../fact_graph/facts/652aba28e912217b.md:1680:operator order. Hence raw forcing Fraw and reduced forcing Fred obey
../fact_graph/facts/652aba28e912217b.md:1706:## 2. An exact analytic change of the EXISTING walls
../fact_graph/facts/652aba28e912217b.md:1795:## 3. Exact all-order signed binomial coefficients
../fact_graph/facts/652aba28e912217b.md:1829:## 4. The exact cancellation of the cubic gap-six term
../fact_graph/facts/652aba28e912217b.md:1859:Transform both the amplitude state and its entire reduced residual:
../fact_graph/facts/652aba28e912217b.md:1911:## 5. A full first-wall solution operator with a signed integral estimate
../fact_graph/facts/652aba28e912217b.md:2034:Suppose h vanishes below n and |ell|<=mu(p) in its coefficient of xi^p.
../fact_graph/facts/652aba28e912217b.md:2053:## 6. One exact scalar second-wall equation and the remaining columns
../fact_graph/facts/652aba28e912217b.md:2124:At the finite reduced-state level, the gap-three and gap-six rows of
../fact_graph/facts/652aba28e912217b.md:2148:## 8. The exact threefold wall return and a limit of conformal straightening
../fact_graph/facts/652aba28e912217b.md:2254:# Part G. Complete character Schur operator and all-order obstruction
../fact_graph/facts/652aba28e912217b.md:2256:## 1. Exact objects and the question
../fact_graph/facts/652aba28e912217b.md:2323:## 2. Exact elimination, including an arbitrary complete forcing
../fact_graph/facts/652aba28e912217b.md:2357:## 3. The leading joint Euler/angular indicial operator
../fact_graph/facts/652aba28e912217b.md:2412:## 4. The complete cone and later kernel coordinates
../fact_graph/facts/652aba28e912217b.md:2459:## 5. An all-order obstruction to a quadratic raw Schur-row majorant
../fact_graph/facts/652aba28e912217b.md:2611:## 6. Why residual covariance still matters after Schur elimination
../fact_graph/facts/652aba28e912217b.md:2620:ENTIRE earlier equation gives a reduced triangular matrix Bscr_red.
../fact_graph/facts/652aba28e912217b.md:2635:all-gap envelope(13) is false, whereas an appropriate fully reduced
../fact_graph/facts/652aba28e912217b.md:2638:## 7. The exact remaining signed column norm
../fact_graph/facts/652aba28e912217b.md:2671:quadratic raw-row estimate. It does not settle(16), a reduced version
../fact_graph/facts/652aba28e912217b.md:2676:# Part H. Independent algebraic check inside this author proof
../fact_graph/facts/652aba28e912217b.md:2678:## Independent handwritten check of the a1-squared cubic coefficient
../fact_graph/facts/652aba28e912217b.md:2718:# Completion of the norm equivalence in the statement
../fact_graph/facts/652aba28e912217b.md:2756:## intuition

codex
The formal branch equations and wall logarithms check out so far. I’m now comparing the cited source identities with the accepted facts, including their signs, phases, and delayed degree indices.
exec
/bin/bash -lc "sed -n '1,110p' ../fact_graph/facts/acf7acdfa8c9fb8b.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: acf7acdfa8c9fb8b
problem_id: cb-uniqueness-20261010t153933z
author: max2
predecessors: [9186596065d1c965, c3b12ad171482057]
glossary_introduces: {}
external_refs: []
---

## statement
Let k,kappa>0, let theta belong to T=R/(2pi Z), and regard z=X+iY and
w=X-iY as independent complex variables. Put

 P V=4 partial_z partial_w V+
 [k^2+kappa^2(1-kappa(z+w)/2)^(-2)(partial_theta^2+1/4)]V.

A formal transverse series has smooth complex periodic coefficients in
theta. Its pure projection pi keeps exactly the monomials for which
at least one of the z,w exponents is zero, counting the constant once.
Write its pure data as

 H=h_0(theta)+sum_(q>=1)[h_q^+(theta)z^q+h_q^-(theta)w^q].

For a Taylor/Fourier series F=sum f_(a,b,ell)z^a w^b exp(iell theta),
with a,b nonnegative integers and ell an integer, define

 ||F||_(rho,tau)=sum |f_(a,b,ell)| rho^(a+b) exp(tau|ell|),
 rho>0, tau>=0.

A finite norm defines the corresponding coefficient l1 Banach space;
its pure subspace is closed. Let

 I(z^a w^b)=z^(a+1)w^(b+1)/[4(a+1)(b+1)],
 c_ell=k^2+kappa^2(1/4-ell^2)(1-kappa(z+w)/2)^(-2),
 K_ell F=I(c_ell F),
 (T H)_ell=sum_(j>=0)(-K_ell)^j H_ell.                 (1)

The notation T in (1) is a synthesis operator, not the theta circle.
For 0<rho<1/kappa set

 A_rho=(1-kappa rho)^(-2),
 sigma_rho=kappa rho/(1-kappa rho).

The following assertions hold.

1. The sum (1) is well-defined formally, pi T H=H, and P T H=0.
Every formal solution of P V=0 equals T(pi V). For tau>sigma_rho,

 ||T H||_(rho,tau-sigma_rho)
 <=exp(k rho+sigma_rho/2)||H||_(rho,tau).               (2)

The constants are independent of any leading transverse order and of
all truncation degrees. The two variables are both integrated at every
step; no wall-preserving projection is used. A formal PDE solution
converges as a jointly holomorphic germ along T times {(0,0)} if and
only if its pure data do, after smaller positive radii and strip widths.
Here a germ along the circle means one represented on a product of a
positive theta strip and a positive transverse polydisc.

2. Fix alpha in {pi/3,2pi/3}, real a_1,a_2,epsilon, and a positive
integer r. Set g(theta)=epsilon cos(r theta), phi_1=0, phi_2=alpha,
g_1=0, g_2=g, and f_i(theta,t)=a_i t^4+g_i(theta)t^5. The complete
local walls in complex coordinates are

 z_i=e^(i phi_i)(t+i f_i), w_i=e^(-i phi_i)(t-i f_i), i=1,2.

If tau'=tau-sigma_rho>0 and s>0 satisfies

 s+|a_1|s^4<=rho,
 s+|a_2|s^4+|epsilon| exp(r tau')s^5<=rho,              (3)

then the exact wall maps M_i H=(T H)(theta,z_i,w_i) satisfy

 ||M_i H||_(s,tau')<=exp(k rho+sigma_rho/2)||H||_(rho,tau). (4)

Their simultaneous kernel is closed in the specified pure-data Banach
space. At the level of germs, this kernel parametrizes exactly the
analytic full-PDE germs with both complete zero wall traces, with the
radii chosen as above. At the formal level the same equations are
exactly equivalent, without deleting any later compatibility equation
or homogeneous periodic kernel. The explicit coefficient equations are
(9)-(10) below.

3. Now impose precisely the additional hypotheses of fact
c3b12ad171482057. Namely eta=cos(3alpha), zeta=sin(alpha),
D=a_2-eta a_1<0, b=-8D/(kappa^3 zeta)>0,
mu(x)=sqrt(1/4+b(x+1)(x+2)), and n is a positive multiple of three
such that mu(n) is a positive integer. Suppose delta>0 and
mu'(x)>=r/3+delta for every x>=n. Let V be ANY complete compatible
formal solution vanishing below degree n, including arbitrary later
seed coefficients of both signs. Let H=pi V. For every degree d>=n,
all angular frequencies in V_d, and hence in h_d^+,h_d^-, obey

                         |ell|<=mu(d).                 (5)

Put beta=sqrt(b), c_b=3beta/2+1/2, and

 chi_rho=b sigma_rho^2/4,
 D_(rho,n)=k^2 rho^2/[4(n+1)]+sigma_rho^2/[8(n+1)]+2chi_rho.

For every tau>=0 and 0<rho<1/kappa, whenever its right side is finite,

 ||T H||_(rho,tau)
 <=exp(D_(rho,n)+c_b tau)
       ||H||_(rho exp(chi_rho+beta tau),0).             (6)

In fact (6) holds for arbitrary pure data vanishing below n whose
degree-q frequencies obey |ell|<=mu(q), whether or not those data
satisfy the wall equations. Applying it to the wall kernel uses (5).
Thus on the reachable data space, exponential transverse coefficient

exec
/bin/bash -lc "sed -n '1,340p' ../fact_graph/facts/652aba28e912217b.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: 652aba28e912217b
problem_id: cb-uniqueness-20261010t153933z
author: max2
predecessors: [9186596065d1c965, c3b12ad171482057]
glossary_introduces: {}
external_refs: []
---

## statement
# Analytic first-wall reduction and the complete second-wall operator

Let k,kappa>0, alpha in {pi/3,2pi/3}, eta=cos(3alpha),
zeta=sin(alpha), and theta in T=R/(2pi Z). Let a,a2,epsilon be real
and r a positive integer. Put

    g(theta)=epsilon cos(r theta), D=a2-eta a<0,
    b=-8D/(kappa^3 zeta)>0, L=kappa^2(partial_theta^2+1/4),
    mu(x)=sqrt(1/4+b(x+1)(x+2)),
    lambda_p=-kappa^2 b(p+1)(p+2), T_p=L-lambda_p.

Let z=X+iY,w=X-iY be independent complex variables, and let
H_p=(z^p-w^p)/(2i), C_p=(z^p+w^p)/2. Consider the coefficientwise
system for a formal series V with smooth complex periodic coefficients,

    4 V_zw+[k^2+(1-kappa(z+w)/2)^(-2)L]V=0,
    V(theta,t+i a t^4,t-i a t^4)=0,
    V(theta,e^(i alpha)(t+i a2 t^4+i g t^5),
             e^(-i alpha)(t-i a2 t^4-i g t^5))=0.       (1)

Fix an EXISTING n in3N={3,6,9,...} with mu(n) a positive integer,
and suppose mu'(x)>=r/3+delta for all x>=n, for a fixed delta>0.
All full solutions discussed below vanish in degrees below n. Let
A_n={q>=n:q in3N,mu(q) is a positive integer}. The canonical columns
V^(q,sigma), q in A_n, sigma in {+1,-1}, are the formal columns of
fact c3b12ad171482057: leading term exp(i sigma mu(q)theta)H_q,
with degree-d support in |ell-sigma mu(q)|<=r floor((d-q)/3).
Every later kernel parameter of both signs is retained in their full
coefficientwise product. No infinitude of A_n is assumed.

For F=sum F_(u,v,ell)z^u w^v exp(i ell theta), define

    ||F||_(rho,tau)=sum |F_(u,v,ell)|rho^(u+v)exp(tau|ell|).

For a scalar theta function use ||F||_tau=sum|Fhat(ell)|exp(tau|ell|).
The same coefficient norms are used in every transverse coordinate.
The pure projection pi keeps z-only and w-only monomials; since all
series here vanish below n>=3, there is no constant to count twice.

The following is one reduction theorem for this exact local model.

**1. Both pure coordinates and the complete first-wall inverse.**
Define Phi_+(xi)=xi+i a xi^4, Phi_-(ups)=ups-i a ups^4 and their
inverse germs Psi_+,Psi_-. Then

    W(theta,xi,ups)=V(theta,Phi_+(xi),Phi_-(ups))

straightens the first wall exactly to xi=ups. The full transformed
PDE is

    4 W_(xi ups)+(Acal+Bcal L)W=0,
    JPhi=Phi_+'(xi)Phi_-'(ups), Acal=k^2 JPhi,
    Bcal=JPhi[1-kappa(Phi_+(xi)+Phi_-(ups))/2]^(-2).     (2)

Its exact second wall is

    xi2=Psi_+(e^(i alpha)(t+i a2 t^4+i g t^5)),
    ups2=Psi_-(e^(-i alpha)(t-i a2 t^4-i g t^5)).        (3)

If pi V=sum_p(h_p^+ z^p+h_p^- w^p), the two pure outputs satisfy

    tilde h_d^+=sum_(p+3j=d)binom(p,j)(i a)^j h_p^+,
    tilde h_d^-=sum_(p+3j=d)binom(p,j)(-i a)^j h_p^-,
    h_d^+=sum_(p+3j=d)(p/d)binom(d+j-1,j)(-i a)^j tilde h_p^+,
    h_d^-=sum_(p+3j=d)(p/d)binom(d+j-1,j)( i a)^j tilde h_p^-.
                                                               (4)

At every finite cutoff the forward substitution is bounded by the
radius change s->s+|a|s^4. If |a|u^3<1/4 and 0<s<=u-|a|u^4,
the inverse substitution has norm at most1 from radius u to radius s.
These bounds hold for the full series and both pure outputs separately,
with constants independent of the cutoff or origin degree. The maps
preserve every origin cone and all its independent kernel coordinates.

For h(theta,xi) vanishing at xi=0 define, coefficientwise,

    R F=(1/4)int_ups^xi ds int_0^ups dt F(s,t),
    S h=sum_(j>=0)(-R(Acal+Bcal L))^j[h(xi)-h(ups)].     (5)

This is the unique full formal solution of (2) with W(xi,0)=h(xi)
and W(t,t)=0. It determines the other pure axis as well. For rho>0
so small that kappa(4rho+|a|(4rho)^4)<1 put

    J_rho=(1+4|a|(4rho)^3)^2,
    B_rho=[1-kappa(4rho+|a|(4rho)^4)]^(-2),
    M_ell=J_rho[k^2+kappa^2 B_rho(ell^2+1/4)],
    Sigma_rho=sqrt(3)rho kappa sqrt(J_rho B_rho),
    C_rho=exp(sqrt(3)rho k sqrt(J_rho)+Sigma_rho/2).

For each Fourier mode and for tau>Sigma_rho, respectively,

    ||S_ell h_ell||_rho <=sum_p |h_(p,ell)|(3rho)^p
       sum_(j>=0)(3M_ell rho^2/4)^j/[j!(p+1)_j],
    ||S h||_(rho,tau-Sigma_rho)<=C_rho||h||_(3rho,tau).  (6)

Here (p+1)_j=(p+1)...(p+j), with value1 at j=0. Both estimates are
uniform at finite cutoffs. On data with |ell|<=mu(p) in degree p>=n,
set beta0=sqrt(b), c_b=3beta0/2+1/2,

    chi=3rho^2 J_rho kappa^2 B_rho b/4,
    D_rho=3rho^2 J_rho[k^2+kappa^2 B_rho/2]/[4(n+1)]+2chi.

Then for every tau>=0,

    ||S h||_(rho,tau)<=exp(D_rho+c_b tau)
                  ||h||_(3rho exp(chi+beta0 tau),0).    (7)

Thus the estimate starts with one full pure axis and controls the
entire field, including the other pure axis, after fixed losses.

**2. The actual residuals transform with the state.**
The finite residuals in this assertion are defined by the complete
recurrence of fact9186596065d1c965, with its canonical inverse
I(z^u w^v)=z^(u+1)w^(v+1)/[4(u+1)(v+1)]. At nonresonant degrees
both wall values fix the two harmonic coefficients. At a degree p
in3N the first wall fixes the C_p coefficient, the A_p H_p coefficient
is retained as an amplitude, and the entire second-wall residual is
retained. In particular no PDE source is projected out.

Let U_(d,p) be the response to A_p=F and all other resonant amplitudes
zero under that recurrence, without imposing the retained resonant
residuals. It gives V_d=sum_(p<=d)U_(d,p)A_p. Normalize the residual
at degree p+3 by

    K_p=cos(p alpha)kappa zeta p/[8(p+1)(p+2)],

to write Eraw=(diag(T)-Braw)A. Right-divide each current older column
by T_p and replace its quotient times T_p A_p by the ENTIRE earlier
row, in decreasing order of p. This finite algorithm defines Bred
and a strictly lower triangular quotient matrix Qres, with

    Eraw=(I-Qres)Ered, Ered=(diag(T)-Bred)A.            (8)

No angular inverse or kernel deletion occurs in this operation. Every
forcing transforms by the same matrix I-Qres.

The pure-coordinate change(4) defines a finite lower triangular
matrix M by tilde A=M A, where tilde A_d=i(tilde h_d^+-tilde h_d^-)
at resonant degrees. It has diagonal I and

    M_(p+3,p)=0, M_(p+6,p)=a^2 p(p+7)I/2.

Transforming the ENTIRE residual gives

    tilde E=M Ered=(diag(T)-Bstar)tilde A,
    Bstar=([diag(T),M]+M Bred)M^(-1),
    Eraw=(I-Qres)M^(-1)tilde E.                         (9)

In the full cosine model, on inputs supported in |ell|<=mu(p),

    Bred_(p+6,p)=-6a^2 b kappa^2 p^3 I+O_op((p+1)^2),
    Bstar_(p+6,p)=Bred_(p+6,p)
                    +3a^2 kappa^2 b p(p+7)(2p+9)I.     (10)

The O_op notation means that for each fixed tau its Fourier l1
operator norm is bounded by C_tau(p+1)^2 after subtracting the
displayed cubic scalar, with C_tau independent of p. All five cosine
shifts0,+/-r,+/-2r are included. The entire cubic scalar cancels in
Bstar. Also Bstar_(p+3,p)=Bred_(p+3,p) has the same quadratic bound.
These are statements about those two strips, not all later gaps.

For completeness, the exact older-source identity retained inside
(8)--(10) is as follows. For q in3N, put A=A_q, B=A_(q+3). Let R,C
be respectively the degree q+3 and q+6 residuals of the SAME inherited
state with these two amplitudes zero. Set

    a_q=3kappa q(q+7)/[16(q+1)(q+2)(q+3)],
    c_q=2q(q+4)/[kappa eta zeta(q+3)], gamma_q=4c_q/(q+1),
    s_q=3a q(5q^2+30q+37)/[eta zeta(q+3)(q+1)(q+2)]
       -kappa q{3k^2+kappa^2[(b-1)q^2+(18b-6)q+29b+7]}
                                         /[8(q+3)(q+1)(q+2)],
    f_q=lambda_q s_q,
    Scal_q=-a_q L+s_q-gamma_q g,
    Hcal_q=f_q+c_q[L,g]-gamma_q(k^2+lambda_q)g,
    Delta_q=T_(q+3)-T_q=6kappa^2 b(q+3).

Then

    T_q A=-R/K_q,
    T_(q+3)B=Hcal_q A-Scal_q R/K_q-C/K_(q+3).         (11)

For Btilde=B-Scal_q A the correlated remaining old load is

    Chat=C+beta_q R,
    beta_q=eta 9kappa^3 b(q+3)(q+7)/[8(q+4)(q+5)],
    T_(q+3)Btilde=
      [f_q-Delta_q s_q+a_q Delta_q lambda_q]A
      +(c_q+gamma_q)[L,g]A
      +gamma_q(Delta_q-k^2-lambda_q)gA-Chat/K_(q+3).     (12)

Equivalently, with alpha_q=a_q/K_q and Bhat=B-alpha_q R,

    T_(q+3)Bhat=Hcal_q A-Cbar/K_(q+3),
    Cbar=C+(K_(q+3)/K_q)(s_q-gamma_q g-a_q lambda_(q+3))R.
                                                               (13)

The maps (B,R)<->(Bhat,R) in the sum norm have norm at most
1+5/(2zeta). In contrast, Scal_q on |ell| of order q can be of
order q. No bound for Btilde is substituted for reconstruction of B,
R or the full coefficients V_d. On the accepted bandwidth, for s>rho,

    sum_q rho^(q+3)||R_q||_tau
      <=[kappa^3 zeta(b+1/80)/8]
         rho^3/[e log(s/rho)] sum_q s^q||A_q||_tau.      (14)

This last estimate is conditional on the actual amplitudes; it is
not an input-to-state estimate and is not iterated at every row.

**3. The exact unaveraged second-wall equation.**
Define beta_wall=ups2 o xi2^(-1) at fixed theta,
Cwall h=h(theta,beta_wall(theta,xi)), and
Jwall h=[R((Acal+Bcal L)S h)](theta,xi,beta_wall(theta,xi)). Then

    (I-Cwall)h=Jwall h                                  (15)

is equivalent to the entire formal two-wall problem(1) by(2)--(5).
It keeps every angular derivative before evaluation. The original
wall trace Bwall h=(S h)(theta,xi2,ups2) is a bounded analytic map:
if tau'=tau-Sigma_rho>0, |a|rho^3<1/4 and

    s+|a2|s^4+|epsilon|exp(r tau')s^5<=rho-|a|rho^4,

then ||Bwall h||_(s,tau')<=C_rho||h||_(3rho,tau). Its kernel in
that input Banach space is closed. This forward bound is not a
bound for the canonical parametrization of that kernel.

Let omega=e^(-2i alpha) and Fwall=beta_wall o beta_wall o beta_wall.
The full return and its first nonzero term are

    (I-Cwall^3)h=(I+Cwall+Cwall^2)Jwall h,
    beta_wall=omega xi-2i eta D omega xi^4-2i g xi^5+O(xi^7),
    Fwall=xi-6i eta D xi^4+O(xi^7).                     (16)

The return equation is only a necessary consequence of(15); the two
other characters are not deleted. Since D<0, no invertible conformal
transverse germ preserving the real first wall can simultaneously
send this second wall to its straight tangent ray. General real
analytic changes of two transverse coordinates are not excluded.

**4. Exact character Schur reduction and its all-order obstruction.**
Let Eop=I-Cwall-Jwall, C0 h=h(theta,omega xi), A0=I-C0 and F=A0-Eop.
Let Pi_c keep degrees c modulo3, Pi_perp=Pi_1+Pi_2, and let Aperp^-1
divide a nonresonant degree d by 1-omega^d. Define formally

    N=Aperp^-1 Pi_perp F Pi_perp,
    Qchar=(I-N)^(-1)Aperp^-1 Pi_perp F Pi_0,
    Uchar=(I-N)^(-1)Aperp^-1 Pi_perp, Hchar=Pi_0+Qchar.

Each inverse is the coefficientwise finite Neumann sum because F
raises degree by at least2. No analytic boundedness of these inverses
is asserted. For EVERY complete formal forcing f,

    Eop h=f iff h=Hchar a0+Uchar f,
    ScrE a0=Pi_0 f+Pi_0 F Uchar f,
    a0=Pi_0 h, ScrE=Pi_0 Eop Hchar.                    (17)

Thus all three character equations and the transformed forcing are
preserved. On positive resonant powers put D_xi=xi partial_xi,
gind_p=i eta kappa zeta p/[4(p+1)(p+2)] and

    ScrT=-gind(D_xi)^(-1)xi^(-3)ScrE
        =L+kappa^2 b(D_xi+1)(D_xi+2)-Bscr.              (18)

Here Bscr is strictly lower triangular on degrees in3N and its entries
are defined to all orders by(2)--(5),(15),(17)--(18). The entry
Bscr_(p+3h,p) shifts angular frequency by at most hr.

For EVERY fixed integer h>=1 and fixed integer ell, its same-frequency
Fourier coefficient satisfies, as p tends to infinity through3N,

    [e^(i ell theta)]Bscr_(p+3h,p)e^(i ell theta)
       =-4(-2i eta D)^(h+1)p^(h+2)
                       /[i eta kappa zeta(h+1)!]
                           +O_(h,ell)(p^(h+1)).         (19)

The full potential, full g and all character-feedback terms remain in
the remainder. No uniformity in h is asserted or needed. Thus no
constants B,A give ||Bscr_(p+3h,p)F||_tau<=B A^h(p+1)^2||F||_tau
for every h,p on the degree bandwidth |ell|<=mu(p). In fact the
fixed test frequency can be either frequency of any existing origin,
so it belongs to that origin's reachable cone at all subsequent p.
This is an operator-norm obstruction, not a lower bound on a compatible
column. Right reduction can pass these terms to older actual equations
and must pass their forcing too.

Moreover ScrT itself cannot equal any fixed finite-order differential
operator sum_(u+v<=M)a_(u,v)(theta,xi)D_xi^u partial_theta^v with
coefficients analytic in xi at zero. Its fixed-frequency degree-gap
coefficients would be polynomials in p of degree at most M, contradicting
(19) for h+2>M. This does not exclude a further transformation.

**5. The remaining canonical criterion, including all kernels.**
For q in A_n and sigma in {+1,-1}, put d_j=q+3j,
Omega_j={sigma mu(q)+tr: t integer, |t|<=j}. On Omega_j for j>=1,

    kappa^2(mu(d_j)^2-ell^2)
       >=3kappa^2 delta sqrt(b)j(d_j+1).                (20)

Define K_(j,i)=T_(d_j)^(-1)Bscr_(d_j,d_i) only on those cones, for
0<=i<j. At the origin retain e_(q,sigma), whose only coefficient is
exp(i sigma mu(q)theta)/(2i). Then at every finite cutoff the exact
plus-axis column is Hchar(I-K)^(-1)e_(q,sigma). Neither the origin
nor any later true zero mode is divided. All later independent kernels
remain the other origin inputs in the full product.

The following uniform estimate is equivalent, up to fixed positive
radius/strip losses, to a uniform analytic estimate for BOTH original
pure columns, and hence for their full PDE reconstruction:

    sum_(d=q)^N s0^d
       ||[Hchar(I-K)^(-1)e_(q,sigma)]_d||_(tau')
                 <=C R^q exp(tau mu(q))                (21)

for fixed s0,R>0,tau>=tau'>=0,C<infinity, independently of q,sigma,N.
For all finite arrays of kernel inputs the corresponding weighted l1
operator norm equals the supremum of these weighted complete column
norms. The signed sums and all intermediate Fourier indices in(21)
are taken before the norm. Assertions(1)--(20) do NOT establish(21),
its failure, or convergence/divergence of a canonical column. They
establish the exact reduction, the forward estimates, and the specified
all-order obstruction to a raw-row proof of(21).

These are local statements under the precise analytic wall and strict
slope assumptions printed above. They produce no physical scattering
field, new seed, root, incident wave, obstacle pair, open-fluid relation,
or general N/X/CB/SC uniqueness result.

## proof
# Proof of the integrated first-wall and second-wall theorem


exec
/bin/bash -lc "sed -n '1,275p' ../fact_graph/facts/11da2d95328e9c19.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: 11da2d95328e9c19
problem_id: cb-uniqueness-20261010t153933z
author: max2
predecessors: [652aba28e912217b, c3b12ad171482057]
glossary_introduces: {}
external_refs: []
---

## statement
# Joint analytic normalization and an invariant obstruction in the full Schur rows

Author max2, controlled round18. WHOLE AUTHOR CANDIDATE, UNVERIFIED.
This statement and CANDIDATE_PROOF.md form one proposed intermediate
result. They have not been submitted. Their only proposed predecessors
are accepted facts 652aba28e912217b and c3b12ad171482057; there are no
external theorem dependencies. This is not the project's target theorem.

## Definitions and hypotheses

Let k,kappa>0, alpha in {pi/3,2pi/3}, eta=cos(3alpha),
zeta=sin(alpha)=sqrt(3)/2, and omega=exp(-2i alpha). Let a,a2,epsilon
be real and r>=1 an integer. Define

    D=a2-eta a<0, b=-8D/(kappa^3 zeta), beta=sqrt(b),
    g(theta)=epsilon cos(r theta), theta in R/(2pi Z),
    L=kappa^2(partial_theta^2+1/4),
    mu(x)=sqrt(1/4+b(x+1)(x+2)),
    lambda_p=-kappa^2 b(p+1)(p+2), T_p=L-lambda_p.

Assume that an integer n>=3 divisible by3 satisfies mu(n) in the
positive integers, and that mu'(x)>=r/3+delta for all real x>=n,
where delta>0. Set

    A_n={q>=n: q is divisible by3 and mu(q) is an integer}.

This set is not assumed infinite. An origin is (q,sigma), where
q belongs to A_n and sigma is either 1 or -1. In the physical
reconstruction X,Y denote the original real transverse coordinates.
The variable z below denotes the straightened plus-axis coordinate;
x,y are the two independent straightened complex transverse coordinates.

Define analytic local maps Phi_+(x)=x+i a x^4 and
Phi_-(y)=y-i a y^4, with their inverse germs Psi_+,Psi_-. Put

    xi2(theta,t)=Psi_+(exp(i alpha)(t+i a2 t^4+i g(theta)t^5)),
    ups2(theta,t)=Psi_-(exp(-i alpha)(t-i a2 t^4-i g(theta)t^5)),
    beta_wall(theta,z)=ups2(theta,xi2(theta,.)^(-1)(z)),
    Acal(x,y)=k^2 Phi_+'(x)Phi_-'(y),
    Bcal(x,y)=Phi_+'(x)Phi_-'(y)
                  [1-kappa(Phi_+(x)+Phi_-(y))/2]^(-2),
    R F=(1/4) integral_y^x ds integral_0^y dt F(theta,s,t).

All inverses have nonzero linear coefficient. On formal positive-degree
axis series define the complete first-wall solution and wall operator

    S h=sum_(j>=0)[-R(Acal+Bcal L)]^j[h(theta,x)-h(theta,y)],
    Cwall h=h(theta,beta_wall(theta,z)),
    Jwall h=[R(Acal+Bcal L)S h](theta,z,beta_wall(theta,z)),
    E=I-Cwall-Jwall.

Angular derivatives inside Jwall act before the wall evaluation. These
are the full operators, with no truncated potential or wall series.

Let Pi_c retain transverse degrees congruent to c modulo3, for
c=0,1,2, and set P=Pi_0, Q=Pi_1+Pi_2. The inverse of QEQ below is
the coefficientwise finite triangular inverse on Q, whose diagonal
at degree p is 1-omega^p. Define

    U=(QEQ)^(-1)Q, H=P-UEP, Gamma=P-PEU, Sigma=PEH,
    gind_p=i eta kappa zeta p/[4(p+1)(p+2)],
    D_z=z partial_z,
    N=-gind(D_z)^(-1)z^(-3), N^(-1)=-z^3 gind(D_z),
    Tcal=N Sigma=diag(T_p)-Bscr.

N acts on the three-degree-shifted positive resonant range. The rows
Bscr_(d,p), d>p, are consequently defined without angular kernel
division. A normalized cutoff Ncut always requires Sigma through
degree Ncut+3.

For an origin (q,sigma), let h^(q,sigma) be the canonical formal
solution of E h=0, with coefficient exp(i sigma mu(q)theta)/(2i) at
degree q, zero lower coefficients and zero later independent kernel
parameters. Existence and uniqueness with frequency cone

    |ell-sigma mu(q)|<=r floor((d-q)/3)

at degree d are supplied by the proposed predecessors. The two kernel
coordinates at each later admissible degree are both retained.

For t>=0 use the Fourier coefficient norm
||F||_t=sum_ell |F_hat(ell)|exp(t|ell|), and for an axis series define
||h||_(R,t)=sum_(p,ell)|h_(p,ell)|R^p exp(t|ell|).
A centered angular norm replaces |ell| by |ell-c| for a specified
real center c.

## Proposed conclusion

The following assertions hold as one normalization-and-obstruction
proposition for this complete model.

**1. One common analytic change removes the leading first-gap response
for both signs.** Define the real trigonometric polynomials

    C0=kappa^3(b-1)/8-20eta zeta a,
    B_R=C0/6+2epsilon(6b-r^2)cos(r theta)
                              /[kappa eta zeta(9b-r^2)],
    B_I=-2epsilon beta r sin(r theta)
                              /[kappa eta zeta(9b-r^2)],
    u=-B_R, v=-B_I/beta,
    phi(theta,z)=(theta+v(theta)z^3,z+u(theta)z^4),
    Tphi h=h composed with phi.

Here 9b-r^2>0 follows from the slope assumption. For every t>0 and
0<s<=min(t,1), set

    K=1+||u||_t+||v||_t+||u'||_t+||v'||_t.

If rho^3 K<=s/64, then phi has a genuine periodic analytic inverse
germ, and both substitution maps satisfy

    ||Tphi h||_(rho,t-s)<=||h||_(5rho/4,t),
    ||Tphi^(-1)h||_(rho,t-s)<=||h||_(5rho/4,t).

These fixed-loss estimates are uniform in the origin and Taylor cutoff.
The maps commute with every Pi_c, preserve all the displayed origin
cones, and preserve the values of both independent kernel coordinates
at every admissible degree. For banded data |ell|<=mu(d), zero-strip
input is covered by the additional bound

    ||h||_(R exp(-beta t),t)
          <=exp((3beta/2+1/2)t)||h||_(R,0).

For every existing origin, write h'=Tphi h^(q,sigma). Then
h'_q=exp(i sigma mu(q)theta)/(2i), h'_(q+1)=h'_(q+2)=0 and

    ||h'_(q+3)/h'_q||_t<=C_t

with C_t independent of q and sigma. Put F=exp(i sigma mu(q)theta).
The proof gives the exact
three-mode response before this cancellation, including g'', the full
background, and strictly positive denominators. It also checks exactly
the -a q F/2,+a q F/2 conversion from the original harmonic amplitude
to the straightened plus axis; no amplitude-coordinate identity is
assumed off its proved range.

**2. This is a conjugacy of the full forced equation.** With T=Tphi,
for arbitrary full formal axis series h and f put h'=Th,
E'=TET^(-1), f'=Tf and a'=P h'. Its exact Schur objects are

    U'=TUT^(-1), H'=THT_P^(-1),
    Gamma'=T_P Gamma T^(-1), Sigma'=T_P Sigma T_P^(-1),

where T_P denotes T restricted to P. Thus E h=f is equivalent to

    h'=H'a'+U'f', Sigma'a'=Gamma'f'.

If Tcal'=N Sigma'=diag(T_p)-Bscr', then

    Tcal'=(N T_P N^(-1)) Tcal T_P^(-1).

The residual factor is N T_P N^(-1), not T_P. These identities keep
the full integral operator, both nonresonant characters and every source.
The field is recovered as W=S T^(-1)h', followed by the accepted
inverse transverse coordinates and physical factor (1-kappa X)^(-1/2).

**3. The raw all-gap obstruction is invariant under analytic coordinate
corrections.** More generally let chi be any fixed invertible periodic
jointly analytic germ of the form

    chi(theta,z)=(theta+sum_(j>=1)v_j(theta)z^(3j),
                  z[1+sum_(j>=1)u_j(theta)z^(3j)]).

No coefficient depends on the input degree. Form Echi=Tchi E Tchi^(-1),
where Tchi is substitution by chi, and form its complete Schur operator
and its normalization by the SAME N; write the result
diag(T_p)-Bscr_chi. Put A=-2i eta D, which is nonzero. For every fixed
integer ell and fixed integer h>=1,

    [exp(iell theta)] Bscr_chi_(p+3h,p)exp(iell theta)
      =-4 A^(h+1)p^(h+2)/[i eta kappa zeta(h+1)!]
                                   +O_(h,ell,chi)(p^(h+1))

as p tends to infinity through positive multiples of3. The notation
[exp(iell theta)] means the indicated Fourier coefficient. No constant
uniform in h is asserted.

In particular there are no fixed B0,A0>0 with

    ||Bscr_chi_(p+3h,p)F||_t
                      <=B0 A0^h(p+1)^2||F||_t

for every p,h and every trigonometric F with |ell|<=mu(p), on any fixed
common analytic strip of the coefficients. The same fixed-frequency
test lies in the input cone of any one existing origin as p=q+3i
increases. This is not an assertion that these test vectors are
independently attainable compatible states. The natural normalized
operator cannot itself be a fixed finite-order differential operator
with analytic coefficients. Arbitrary chi need not preserve the
Fourier cones; that preservation is asserted above for the actual phi.

**4. The first fully right-reduced transformed row nevertheless has
linear cone growth.** For the actual phi, let Rem_p mean right remainder
under division by T_p in the finite angular differential algebra. Put

    c_p=2p(p+4)/[kappa eta zeta(p+3)], gamma_p=4c_p/(p+1),
    s_p=3a p(5p^2+30p+37)/[eta zeta(p+3)(p+1)(p+2)]
       -kappa p{3k^2+kappa^2[(b-1)p^2+(18b-6)p+29b+7]}
                                   /[8(p+3)(p+1)(p+2)],
    f_p=lambda_p s_p,
    Hcal_p=f_p+c_p[L,g]-gamma_p(k^2+lambda_p)g,
    X_p=p u+v partial_theta, Delta_p=6kappa^2 b(p+3).

The exact first raw row and its right remainder are

    Bscr'_(p+3,p)=Bscr_(p+3,p)+T_(p+3)X_p
                         -(gind_p/gind_(p+3))X_(p+3)T_p,
    Rem_p Bscr_(p+3,p)=Hcal_p,
    R1_p=Rem_p Bscr'_(p+3,p)
        =Hcal_p+Rem_p([L,X_p]+Delta_p X_p)
        =a_p(theta)+b_p(theta)partial_theta,

where

    a_p=f_p+c_p kappa^2 g''-gamma_p(k^2+lambda_p)g
        +kappa^2[p u''-2mu(p)^2 v'+6b p(p+3)u],
    b_p=2c_p kappa^2 g'
        +kappa^2[2p u'+v''+6b(p+3)v].

For each fixed strip t, ||a_p||_t<=C_a(t)(p+1) and
||b_p||_t<=C_b(t), uniformly for positive p divisible by3. Therefore

    ||R1_p F||_(t,center)<=C1(t)(p+1)||F||_(t,center)

on |ell|<=mu(p), with the same constant for every angular center.
The cancellations occur as coefficient identities before choosing F.

At every finite cutoff, descending right division, passing each quotient
through the ENTIRE earlier row including its forcing, gives

    Tcal'=(I-Z')[diag(T_p)-Bred'],
    Bred'_(p+3,p)=R1_p,

for a strictly lower quotient matrix Z'. No analytic bounds for Z'
or higher rows are included. On an origin cone p=q+3i, the first
neighbor operator has norm at most c1/(i+1), where
c1=C1/(3kappa^2 delta beta). Its isolated positive path majorant is
exp(c1 rho^3), uniformly in q.

**5. The complete signed-column bound is not proved or disproved.**
For d_j=q+3j define K'_(j,i)=T_(d_j)^(-1)Bscr'_(d_j,d_i) on the
accepted cone for j>i, with no inverse at the origin. Then

    H'(I-K')^(-1)e_(q,sigma)
      =Tphi H(I-K)^(-1)e_(q,sigma),
    e_(q,sigma)=z^q exp(i sigma mu(q)theta)/(2i),

where K is defined from the old Bscr in the same way. A uniform estimate

    sum_(d=q)^Ncut s0^d
       ||[H'(I-K')^(-1)e_(q,sigma)]_d||_(tau')
          <=C R^q exp(tau mu(q))

with fixed positive s0,R, tau>=tau'>=0 and C, for every existing origin,
both signs and every finite cutoff, is equivalent up to fixed losses
to accepted criterion(21). It includes the complete nonresonant trace
and sums signed paths before taking norms. No such estimate follows
from assertions1--4 alone. Once it is available, the accepted first-wall
and inverse-coordinate estimates already reconstruct the entire local
field. No convergence failure, physical counterpair, general geometry
statement, or general N/X/CB/SC uniqueness conclusion is asserted.

## proof
# Joint axis normalization with a fixed analytic inverse


exec
/bin/bash -lc "sed -n '1,260p' ../fact_graph/facts/d4f96bc7e23da36d.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: d4f96bc7e23da36d
problem_id: cb-uniqueness-20261010t153933z
author: max2
predecessors: [652aba28e912217b, c3b12ad171482057, 11da2d95328e9c19]
glossary_introduces: {}
external_refs: []
---

## statement
# Complete right reduction, its cubic method obstruction, and exact scalar branch organization

Let k,kappa>0, alpha in {pi/3,2pi/3}, eta=cos(3alpha),
zeta=sin(alpha)=sqrt(3)/2, omega=exp(-2i alpha). Let a,a2,epsilon
be real numbers, r>=1 an integer, theta in R/(2pi Z), and put

    D=a2-eta a<0, b=-8D/(kappa^3 zeta)>0,
    g(theta)=epsilon cos(r theta),
    L=kappa^2(partial_theta^2+1/4),
    mu(x)=sqrt(1/4+b(x+1)(x+2)),
    lambda_p=-kappa^2 b(p+1)(p+2), T_p=L-lambda_p.

Assume an EXISTING positive integer n divisible by3 has mu(n) a positive
integer, and mu'(x)>=r/3+delta for every real x>=n, for some delta>0.
Let A_n={q>=n:q is divisible by3 and mu(q) is a positive integer}.
An origin is (q,sigma) with q in A_n and sigma in {+1,-1}.
No infinitude of A_n is assumed.

Here is the complete formal model and the operators used in the conclusion.
For independent complex transverse variables z,w, consider

    4 V_zw+[k^2+(1-kappa(z+w)/2)^(-2)L]V=0,
    V(theta,t+i a t^4,t-i a t^4)=0,
    V(theta,e^(i alpha)(t+i a2 t^4+i g(theta)t^5),
             e^(-i alpha)(t-i a2 t^4-i g(theta)t^5))=0.

Every solution in the statement vanishes in total transverse degree below n.
Define Phi_+(x)=x+i a x^4 and Phi_-(y)=y-i a y^4, with inverse germs
Psi_+,Psi_-. Write

    Acal=k^2 Phi_+'(x)Phi_-'(y),
    Bcal=Phi_+'(x)Phi_-'(y)[1-kappa(Phi_+(x)+Phi_-(y))/2]^(-2),
    R0 F=(1/4) integral_y^x ds integral_0^y dt F(theta,s,t),
    S h=sum_(j>=0)[-R0(Acal+Bcal L)]^j[h(theta,x)-h(theta,y)],
    xi2(theta,t)=Psi_+(e^(i alpha)(t+i a2 t^4+i g(theta)t^5)),
    ups2(theta,t)=Psi_-(e^(-i alpha)(t-i a2 t^4-i g(theta)t^5)),
    beta_wall(theta,z)=ups2(theta,xi2(theta,.)^(-1)(z)),
    Cwall h=h(theta,beta_wall(theta,z)),
    Jwall h=[R0(Acal+Bcal L)S h](theta,z,beta_wall(theta,z)),
    E=I-Cwall-Jwall.

All angular derivatives act BEFORE wall evaluation; the entire potential
and wall series are used. Every formal inverse and sum below is
coefficientwise finite. P keeps axis degrees divisible by3, Q=I-P keeps
BOTH other degree characters, and

    U=(QEQ)^(-1)Q, H=P-UEP, Gamma=P-PEU, Sigma=PEH,
    gind_p=i eta kappa zeta p/[4(p+1)(p+2)],
    N=-gind(z partial_z)^(-1)z^(-3),
    N^(-1)=-z^3 gind(z partial_z).

The inverse of QEQ is the triangular inverse with nonzero diagonal
1-omega^p on Q. N is only defined on the resonant range shifted upward
by three degrees. Define the accepted common joint change (fact
11da2d95328e9c19)

    C0=kappa^3(b-1)/8-20eta zeta a,
    u(theta)=-C0/6-2epsilon(6b-r^2)cos(r theta)
                              /[kappa eta zeta(9b-r^2)],
    v(theta)=2epsilon r sin(r theta)/[kappa eta zeta(9b-r^2)],
    phi(theta,z)=(theta+v(theta)z^3,z+u(theta)z^4),
    T h=h composed with phi, T_P=T restricted to P,
    E'=TET^(-1), U'=TUT^(-1), H'=THT_P^(-1),
    Gamma'=T_P Gamma T^(-1), Sigma'=T_P Sigma T_P^(-1),
    Dcal=diag(T_p), Dcal-Braw'=N Sigma'.

The slope assumption gives 9b-r^2>0. The last equation defines the strictly
lower differential matrix Braw'. These maps and the canonical columns
are the full maps of accepted facts652aba28e912217b,c3b12ad171482057,
11da2d95328e9c19. The canonical plus-axis column h^(q,sigma) of E has
leading z^q exp(i sigma mu(q)theta)/(2i), and all later independent kernel
coordinates zero. Its primed version is h'^(q,sigma)=T h^(q,sigma).
All canonical columns have degree-d frequency support
|ell-sigma mu(q)|<=r floor((d-q)/3). In the complete solution space BOTH
kernel coordinates at every later admissible degree remain independent
inputs.

For a Fourier series F, define ||F||_tau=sum_ell |Fhat(ell)|exp(tau|ell|),
tau>=0. For an axis series h=sum h_d z^d put
||h||_(rho,tau)=sum rho^d||h_d||_tau. For a scalar series in two transverse
variables use the sum of absolute coefficients times rho^(total degree).

Then the following is one proposition about the exact reduced system.

1. **All-gap differential right reduction with the full forcing.**
For W=sum_(m=0)^M w_m(theta)partial_theta^m define

    Rem_p W=sum_j(-mu(p)^2)^j w_(2j)
              +[sum_j(-mu(p)^2)^j w_(2j+1)]partial_theta,
    Quo_p W=kappa^(-2)sum_(m>=2)w_m
              sum_(j=0)^(floor(m/2)-1)
                    (-mu(p)^2)^j partial_theta^(m-2-2j).

At each finite cutoff and in decreasing p<d, all indices divisible by3,
define, with products meaning ordered differential composition,

    W_(d,p)=Braw'_(d,p)+sum_(p<s<d)Z'_(d,s)R'_(s,p),
    Z'_(d,p)=Quo_p W_(d,p), R'_(d,p)=Rem_p W_(d,p).

Then Dcal-Braw'=(I-Z')(Dcal-R'). R' is the unique strictly lower
matrix with angular order at most1 in every entry that occurs with a
unit lower differential left factor and diagonal Dcal. Thus it is
unchanged if the complete residual and its forcing are multiplied on
the left by any unit lower differential matrix. A state change still
has to be conjugated and right-reduced. Every derivative of every
lower coefficient in the displayed ordered products is retained.

For arbitrary complete forcing f' vanishing below n, the equation
E'h'=f' is exactly equivalent to the following conditions. Every
coefficient of Gamma'f' below n+3 vanishes; and, with Pi_shift keeping
resonant degrees at least n+3 and F'=N Pi_shift Gamma'f',

    (Dcal-R')a'=(I-Z')^(-1)F',
    h'=H'a'+U'f', a'=Ph'.

Forcing below n, if initially supplied, must vanish separately.
A normalized final row of degree M requires the unnormalized residual
through M+3. No last compatibility condition or source is dropped.

For an origin let d_j=q+3j, e_(q,sigma) have sole degree-q coefficient
exp(i sigma mu(q)theta)/(2i), and let
K_red'_(j,i)=T_(d_j)^(-1)R'_(d_j,d_i), j>i, only on its cone.
Define K_raw' with Braw' in place of R'. Then

    h'^(q,sigma)=H'(I-K_red')^(-1)e_(q,sigma)
               =H'(I-K_raw')^(-1)e_(q,sigma).

The inverse is never taken at an origin or on a later actual kernel.

2. **A cubic obstruction in the ACTUAL right-reduced rows.**
In the subfamily a=0, alpha=2pi/3, retain arbitrary fixed k,kappa>0,
b,r,n,delta satisfying the preceding existing-origin and slope hypotheses,
and set a2=-kappa^3 zeta b/8. At epsilon=0 the entries are scalar and

    R'_(p+9,p)=-9 kappa^11 b^3(b-1)p^3/64+O_(k,kappa,b)(p^2),
    R'_(p+3,p)=kappa^5 p b[12pb+20b+16+3(k/kappa)^2]/[8(p+3)]>0

as p tends to infinity through positive multiples of3.
An existing origin implies b!=1. The fixed-frequency cubic coefficient
therefore contradicts any all-gap estimate

    ||R'_(p+3h,p)F||_tau <= C A^h(p+1)^2 ||F||_tau

with fixed C,A for every h>=1 and every input F in the corresponding
origin cone. One may hold F=exp(i sigma mu(q)theta) fixed at ANY existing
origin and let p=q+3i increase. No new periodic origin is asserted.

More generally, at every fixed set of these parameters the same-frequency
gap9 coefficient is a rational function of p of the form
A0(p)+epsilon^2 A2(p), independent of the input frequency. Its Laurent
coefficient of p^3 is
-9 kappa^11 b^3(b-1)/64+epsilon^2 c(k,kappa,b,r)
for some finite real c. Thus for all but at most TWO real epsilon the
quadratic bound fails. Higher powers of p are permitted in this generic
statement. No classification or success assertion is made for the
exceptional epsilon values.

For each such nonexceptional epsilon, including epsilon=0, and each
existing origin of either sign, the absolute sum of reduced path weights
diverges at every positive transverse radius. More precisely, there is a
finite nonzero bridge of gap3, zero-frequency-shift edges from q to some
p0=q+3i0, followed by repeated zero-shift gap9 edges, whose absolute weight
after j gap9 steps is at least c0 c1^j j!, with c0,c1>0 depending on
the fixed data and origin. A path is the product of the corresponding
Fourier coefficients of T_d^(-1)R'_(d,p). All other paths remain in the
system. This is NOT divergence of a signed canonical column: it takes
absolute values before summing paths with the same endpoint.

3. **The finite complete-column cancellation and the exact scalar log.**
In the same subfamily with epsilon=0 put Z=kappa z,W=kappa w,
K=(k/kappa)^2, G(Z,W)=(1-(Z+W)/2)^(-2), and
u0=-(b-1)/48. Normalize the leading coefficient of one scalar plus-axis
column to Z^p. For symbolic p with the angular eigenvalue substituted
as -b(p+1)(p+2), let the complete primed scalar axis after
Z->Z+u0 Z^4 be Z^p(1+sum_(s>=1)c_s(p)Z^s).
This is an algebraic coefficient calculation; at an existing origin
p=q it is the actual normalized canonical column. Both nonresonant
characters are included. For arbitrary fixed K>0 its coefficients obey

    c1=c2=0, c3=b/4+O(1/p), c4=(b/8)p+O(1),
    c5=-b(b-1)p/16+O(1),
    c6=-(108b^3+11b^2-382b+5)p/9216+O(1),
    c7=b(15b^2-43b+7)p/384+O(1),
    c8=b^2 p^2/128+O(p), c9=-b^2(b-1)p^2/128+O(p).

Consequently the formal scalar logarithm has
[Z^8]Log(1+sum c_s Z^s)=c8-c3c5-c4^2/2=O(p) and
[Z^9]Log(1+sum c_s Z^s)=c9-c3c6-c4c5+c3^3/3=O(p).
The degree4 and5 terms belong to the two different nonresonant
characters; their product is part of this complete calculation.

For each EXISTING q and either sign, rescale the entire original column
by kappa^q, use Z=kappa z,W=kappa w, and remove the factor
exp(i sigma mu(q)theta)/(2i). Call the resulting dimensionless UNPRIMED
plus axis h_q(Z)=Z^q+... . Let lambda_hat_q=-b(q+1)(q+2) and define

    I0 B=(1/4) integral_0^Z ds integral_0^W dt B(s,t),
    Y_q=sum_(j>=0)[-I0(K+lambda_hat_q G)]^j h_q(Z),
    chi_q=q^(-1)Log(Y_q/Z^q).

The logarithm is the formal series Log(1+B)=sum_(j>=1)(-1)^(j+1)B^j/j
for a positive-degree B. The quotient is a formal unit and chi_q(0,W)=0.
The ENTIRE dimensionless canonical field is exactly

    exp(i sigma mu(q)theta)/(2i)
       [Z^q exp(q chi_q(Z,W))-W^q exp(q chi_q(W,Z))].

With t now the dimensionless wall parameter, set
a20=-zeta b/8,
Z(t)=e^(2pi i/3)t(1+i a20 t^3),
W(t)=e^(-2pi i/3)t(1-i a20 t^3).
The exact finite-q PDE and full second-wall identity are

    4(1+Z chi_Z)chi_W-bZG
      +(4Z/q)chi_ZW-(3b/q)ZG+(Z/q^2)(K-2bG)=0,
    Log[(1+i a20 t^3)/(1-i a20 t^3)]
       +chi_q(Z(t),W(t))-chi_q(W(t),Z(t))=0.

No finite-q term is omitted. In particular
[ZW]chi_q=[b(q+1)(q+2)-K]/[4q(q+1)].
This log organization is formal and asserts no common analytic
zero-free branch, q-independent phase, or convergence.

4. **The exact analytic target remains conditional.**
If fixed R>0,M<infinity bound the COMPLETE scalar axis logs
||chi_q(Z,0)||_R<=M uniformly over all existing q, then
||h_q||_R<=R^q exp(qM). This alone, using the accepted first-wall and
inverse-coordinate estimates, implies the complete canonical bound

    sum_(d=q)^Mcut s0^d
       ||[H'(I-K_red')^(-1)e_(q,sigma)]_d||_(tau')
         <= C R0^q exp(tau mu(q))

for suitable fixed s0,R0>0, tau>=tau'>=0, C<infinity, uniformly in q,
both signs and every finite cutoff Mcut, in this scalar subfamily.
A separate bulk-log bound is unnecessary. The uniform axis-log premise
is sufficient, not asserted necessary and NOT proved here. In the full
cosine model the same displayed complete signed-column norm is still
the unresolved target; all paths must be summed BEFORE its norms.
The full forcing uses assertion1, not a homogeneous source deletion.

This proposition is confined to the stated exact circular model. It
constructs no scattering field, obstacle pair, new origin, frequency,
radius, donor or physical incident wave. It proves neither convergence
nor divergence of an individual canonical column and no general
N/X/CB/SC uniqueness theorem.

## proof
# Whole proof of the complete right-reduction proposition


exec
/bin/bash -lc "sed -n '310,445p' ../fact_graph/facts/11da2d95328e9c19.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
## 2. Exact first row, including background and g''

The complete leading-origin specialization of 652aba, Part D0 and
statement(11), is

    T_(q+3) A_(q+3)=Hcal_q F,
    Hcal_q=f_q+c_q[L,g]-gamma_q(k^2+lambda_q)g,
    c_q=2q(q+4)/[kappa eta zeta(q+3)],
    gamma_q=4c_q/(q+1), f_q=lambda_q s_q,
    s_q=3a q(5q^2+30q+37)/[eta zeta(q+3)(q+1)(q+2)]
       -kappa q{3k^2+kappa^2[(b-1)q^2+(18b-6)q+29b+7]}
                                   /[8(q+3)(q+1)(q+2)].        (1)

Only for this least nonzero origin are the inherited residuals R,C zero.
They are not set to zero on later amplitude rows.

Because LF=lambda_q F,

    [L,g]F=kappa^2(g''+2i sigma m g')F.

Define, for s in {r,-r},

    Delta_(q,s)=kappa^2[6b(q+3)-2sigma m s-s^2],
    N_(q,s)=c_q kappa^2(-s^2-2sigma m s)
                              -gamma_q(k^2+lambda_q).

Diagonal Fourier division gives the EXACT formula

    A_(q+3)/F = f_q/[6kappa^2 b(q+3)]
       +(epsilon/2) sum_(s=r,-r) N_(q,s)/Delta_(q,s) exp(is theta).
                                                               (2)

The -s^2 term is g'', and both k^2 and the entire s_q are retained.
There is no unspecified background remainder in (2).

All three denominators are legitimate. Integrating the slope gives
mu(q+3)>=mu(q)+r+3delta. Hence, for s=+/-r,

    Delta_(q,s)
      =kappa^2[mu(q+3)^2-(sigma mu(q)+s)^2]
      >=3kappa^2 delta mu(q+3)
      >=3kappa^2 delta beta(q+4)>0.                         (3)

The zero-shift denominator is exactly 6kappa^2b(q+3)>0. This verifies
both signs including q=n, without deleting any later periodic kernel.

## 3. Uniform leading coefficient and signs

Set

    C0=kappa^3(b-1)/8-20eta zeta a.

The identity eta^2=1 and zeta^2=3/4 gives
15/(eta zeta)=20eta zeta. Direct expansion of the full (1) therefore
gives, for real q tending to infinity,

    mu(q)=beta q+O(1),
    s_q=-C0+O(1/q), f_q=b kappa^2 C0 q^2+O(q),
    N_(q,s)=4kappa(2b-sigma beta s)q^2/(eta zeta)+O(q),
    Delta_(q,s)=2kappa^2(3b-sigma beta s)q+O(1).          (4)

The limit of mu'(x) is beta, so the assumption implies
beta>=r/3+delta and 3beta>r. In particular 9b-r^2>0.

For s=+/-r the coefficient of q exp(is theta) in (2) is

    epsilon(2b-sigma beta s)/[kappa eta zeta(3b-sigma beta s)].

Adding and subtracting the two coefficients yields

    B_sigma=B_R+i sigma B_I,
    B_R=C0/6+
        2epsilon(6b-r^2)cos(r theta)/[kappa eta zeta(9b-r^2)],
    B_I=-2epsilon beta r sin(r theta)/[kappa eta zeta(9b-r^2)].
                                                               (5)

Thus, on every fixed Fourier strip t>=0,

    ||A_(q+3)/F-q B_sigma||_t <= C_t                    (6)

for ALL q in A_n, with C_t finite and independent of q and sigma.
Here the norm is applied to the finite three-mode quotient, equivalently
the centered Fourier norm of A_(q+3).

For precision, uniformity does not require a sequence of origins going
to infinity. Substitute x=1/q into each coefficient in (2), subtract
the coefficient qB_sigma from (5), and simplify the removable x=0
singularity using (4). The resulting functions extend continuously to
[0,1/n]. Their square roots have positive arguments; (3) prevents any
other denominator zero. They have finite maxima on this compact interval.
There are only two signs and three modes. Multiplying their maxima by
1 or exp(tr) proves (6). This also states the meaningful uniform bound
when A_n is finite. Asymptotic interpretations apply only along an
unbounded subset if one exists.

An independent sign check is

    (6b+2i sigma beta partial_theta)B_sigma
       =b C0+[4i sigma beta g'+8b g]/(kappa eta zeta).    (7)

On exp(is theta) its left multiplier is 6b-2sigma beta s, the same
sign as (4). The g'' contribution is lower order in (4), but remains
exact in (2) and in the uniform remainder.

If b=r^2/6 and mu(q)=m is an integer, then
12m^2=3+2r^2(q+1)(q+2) is 3 modulo4, since (q+1)(q+2) is even.
The left side is 0 modulo4, a contradiction. Thus an existing origin
and epsilon!=0 exclude the vanishing of the nonconstant coefficient
in B_R. This arithmetic check is only a diagnostic of (5).

## 4. The original amplitude is not initially the straightened axis

At the least origin the accepted complete recurrence gives no pure
coefficient at q+1 or q+2. The particular PDE inverse at q+3 has both
transverse exponents positive. The first wall fixes the harmonic cosine
coefficient at -aq F. Therefore the ORIGINAL plus pure coefficient is

    h^+_q=F/(2i),
    h^+_(q+3)=A_(q+3)/(2i)-aq F/2.

The accepted plus substitution contributes at degree q+3 from degree q

    (F/(2i)) [z^(q+3)](z+i a z^4)^q = aq F/2.

These two terms cancel EXACTLY. Mixed terms stay mixed under the
separate-variable first-wall substitution. Thus its complete plus axis h
satisfies

    h_q=F/(2i), h_(q+1)=h_(q+2)=0,
    h_(q+3)=A_(q+3)/(2i).                               (8)

This calculation applies to sigma=-1 with the same 1/(2i) convention:
complex conjugation of the real polynomial H_q does not replace H_q
by its negative.

## 5. A real analytic joint map and an explicit inverse estimate

codex
The five cited facts support the formal identities used here, including the first shifted coefficient and the full forcing transformation. I’m now checking the new analytic estimate: the majorant construction, coefficient comparison, and uniform convergence of the boundary-map cutoffs.
codex
The majorant argument checks out: applying \(L_q^{-1}\) to the entire product gives the stated bound on the second angular derivative. The characteristic construction and boundary tail bound also support the claimed uniform analyticity. I’m finishing the hypothesis and scope audit before writing the verdict.
exec
/bin/bash -lc "sed -n '350,420p' ../fact_graph/facts/d4f96bc7e23da36d.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
## 2. The exact noncommutative recursion, at every gap

Put Dtheta=partial_theta. For a finite angular differential operator
W=sum_(m=0)^M w_m(theta)Dtheta^m in left-coefficient form, let

  Rem_p W = sum_j(-mu(p)^2)^j w_(2j)
          +[sum_j(-mu(p)^2)^j w_(2j+1)]Dtheta,           (5)

where absent indices have coefficient zero. Its right quotient is

  Quo_p W =kappa^(-2)sum_(m>=2)w_m
             sum_(j=0)^(floor(m/2)-1)
                 (-mu(p)^2)^j Dtheta^(m-2-2j).           (6)

These finite formulas give W=(Quo_p W)T_p+Rem_p W. Their use involves
no angular inverse and no assumption that a later amplitude solves
T_p a_p=0.

For each row d, in DECREASING order of p<d, define

  W_(d,p)=Braw'_(d,p)+sum_(p<r<d)Z'_(d,r)R'_(r,p),
  Z'_(d,p)=Quo_p W_(d,p),  R'_(d,p)=Rem_p W_(d,p).       (7)

This is the exact all-gap closure recursion. Multiplication in(7)
is operator composition, not scalar multiplication. In particular,

  Dtheta^m(c+d Dtheta)
     =sum_(nu=0)^m binom(m,nu)
           [c^(nu)Dtheta^(m-nu)+d^(nu)Dtheta^(m-nu+1)]. (8)

Thus all derivatives of all previous rows occur, including derivatives
of g and of the coordinate coefficients. Equations(5)--(8) retain them.

To verify(2), the (d,p) entry of its right side is
-R'_(d,p)-Z'_(d,p)T_p+sum_(p<r<d)Z'_(d,r)R'_(r,p).
By(7) it equals -Braw'_(d,p). Diagonal entries are T_p.
Strict triangularity makes (I-Z')^(-1) a finite sum at each cutoff,
which proves the full forcing statement(3).

There is a useful uniqueness statement. If two unit lower differential
matrices times two systems with the same diagonal T_p and remainders
of order<=1 give the same operator, compare the first differing
off-diagonal gap. Its equality says that a differential operator of
order<=1 is Q T_p. If Q is nonzero, its top angular derivative times
the nonzero scalar kappa^2 has order ord(Q)+2>=2, a contradiction.
The gap induction therefore proves equality of the two remainder
systems. Consequently multiplying the ENTIRE normalized residual and
its forcing by any unit lower differential matrix does not change R'.

A state change T_P does change R'. It can be computed, without any
loss of source information, by applying(5)--(8) to
T_P(Dcal-R)T_P^(-1): the other left factors are unit lower and have
just been shown irrelevant to the unique right normal form. They
remain necessary when reconstructing a nonzero source by(3).

This also explains the permissible use of the original linear wall
parameter in the calculation below. If E_t=W E_z with W a tangent-
to-identity output substitution, and their Schur maps use the SAME
resonant state P h, then their Schur residuals differ by a unit lower
left factor. Indeed E_z H_z=P Sigma_z, and

  H_t=H_z-U_t W P Sigma_z,
  Sigma_t=Gamma_t W P Sigma_z.                           (9)

The factor Gamma_t W P has identity diagonal on P; after normalization
the factor is N(Gamma_t W P)N^(-1), again unit lower. This proof
retains the full U_t source correction, rather than identifying
off-shell nonresonant states. Uniqueness of the right normal form
then permits the alternative exact extraction.

## 3. Scope of the scalar test

exec
/bin/bash -lc "sed -n '2323,2412p' ../fact_graph/facts/652aba28e912217b.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
## 2. Exact elimination, including an arbitrary complete forcing

Define the degree-raising formal operators

    N=A_perp^(-1) Pi_perp F Pi_perp,
    Q=sum_(j>=0)N^j A_perp^(-1) Pi_perp F Pi_0,
    U=sum_(j>=0)N^j A_perp^(-1) Pi_perp,
    H=Pi_0+Q.                                           (4)

Every coefficient in (4) is a finite sum: N raises degree by at least2.
The sums are formal identities, not assertions of bounded analytic
inverses. The range of Q and U is the nonresonant character subspace.

For the complete inhomogeneous equation E h=f, put a0=Pi_0 h.
Its two nonresonant equations have the unique solution

    Pi_perp h=Q a0+U f, h=H a0+U f.                      (5)

Indeed projection of (A0-F)h=f gives

    (I-N)Pi_perp h=A_perp^(-1)Pi_perp(F a0+f),

which has the finite triangular inverse in (4). Its remaining
equation is exactly

    ScrE a0=Pi_0 f+Pi_0 F U f,
    ScrE=Pi_0 E H=-Pi_0 F H.                            (6)

Conversely (5)--(6) imply all three projections of E h=f, hence that
entire equation. This is a full Schur equivalence, not a necessary
averaged equation. In particular the term Pi_0 F U f cannot be
deleted when an inherited residual is present. No angular inverse
or actual periodic kernel is divided in this character elimination.

## 3. The leading joint Euler/angular indicial operator

Let p be a positive multiple of3 and let v(theta) be arbitrary.
The degree-(p+2) term of R(k^2+L)[v(x^p-y^p)] at y=lambda x is

    (k^2+L)v *lambda(1-lambda^p)z^(p+2)/[4(p+1)]=0.

The degree-(p+3) term of the wall part of E(v z^p) is
2i eta D p v z^(p+3). The degree-one coefficient of c is
kappa(x+y)L. Integrating its four monomials gives the trace

    kappa(lambda-lambda^2)p Lv/[8(p+1)(p+2)] z^(p+3)
      =i eta kappa zeta p Lv/[4(p+1)(p+2)] z^(p+3).

For clarity, the four denominators are 4(p+2),8(p+1),8(p+1),
4(p+2); the square integral is zero because its integrand is
antisymmetric. The fourth-degree terms of Phi do not enter c below
degree3. There is no degree-one integral term or second integral
below degree4. Therefore

    [z^(p+3)]E(vz^p)=-gind_p T_p v,
    gind_p=i eta kappa zeta p/[4(p+1)(p+2)],
    T_p=L+kappa^2 b(p+1)(p+2).                          (7)

At degrees p+1 and p+2 the nonresonant forcing is zero; at p+3 the
output is resonant. Consequently Q(z^p v) begins at degree p+4.
Since F raises degree by at least2, Pi_0 F Q cannot alter (7).

Let D_z=z partial_z. On positive resonant powers define the exact
normalized operator

    ScrT=-gind(D_z)^(-1) z^(-3) ScrE,
    gind(D_z)z^p=gind_p z^p.                          (8)

The division z^(-3) is legitimate because ScrE on a resonant input
raises degree at least3. Its diagonal is the JOINT operator

    T(D_z,L)=L+kappa^2 b(D_z+1)(D_z+2).

Thus write

    ScrT=T(D_z,L)-Bscr,
    (Bscr a0)_d=sum_(p<d, p,d in3N)Bscr_(d,p)a0_p.      (9)

Equations (1)--(4),(6),(8) are a finite coefficient prescription for
EVERY entry in (9). They keep the complete transformed potential,
the full cosine wall, and all inherited terms of both characters.

On z^p exp(i ell theta), the diagonal multiplier is

    kappa^2[1/4+b(p+1)(p+2)-ell^2].                    (10)

It is not a scalar polynomial in p independent of the angular operator.
The angular second derivative survives in (10) at leading order.

## 4. The complete cone and later kernel coordinates

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/synthesize-verification-report/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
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
/bin/bash -lc 'ls -ld runs/20261011T192645Z_542195ea0aac' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
drwxr-xr-x 2 ddd ddd 4096 Oct 12 03:26 runs/20261011T192645Z_542195ea0aac

apply patch
patch: completed
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T192645Z_542195ea0aac/verification.json
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T192645Z_542195ea0aac/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T192645Z_542195ea0aac/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..930426c3d83dc642f1366617ad782d5bbe6ea754
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T192645Z_542195ea0aac/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified the complete manuscript and supplements A–E in textual order. The Goursat decomposition, finite-q angular equations, both wall logarithms, one-axis reduction, coordinate transformation, and boundary derivative are valid. The delayed diagonal, including s=3, has the stated phase and inverse bound; the forcing transformations retain both nonresonant characters, bottom compatibility conditions, and the final shifted residual. Both method tests establish exactly their stated limitations. For supplied data, the directional Fourier support justifies the whole-product L_q inverse estimate. The characteristic construction proves existence of the analytic nonnegative majorant, and coefficient induction gives the claimed bounds uniformly in origins, signs, and cutoffs. The explicit boundary majorant and uniform tails justify Banach analyticity and the Lipschitz estimate on a common output domain, including the zero-strip treatment. The canonical reconstruction conclusion remains conditional on the stated uniform axis-log bound and does not claim an analytic inverse or convergence of the canonical formal zero. All five cited fact statements were read and their relevant hypotheses, formulas, and scopes checked; no inherited unproven conditional premise was found. No external-paper reference requires verification. No critical errors, gaps, or hard-prohibition violations were found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T192645Z_542195ea0aac/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T192645Z_542195ea0aac/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..930426c3d83dc642f1366617ad782d5bbe6ea754
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T192645Z_542195ea0aac/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified the complete manuscript and supplements A–E in textual order. The Goursat decomposition, finite-q angular equations, both wall logarithms, one-axis reduction, coordinate transformation, and boundary derivative are valid. The delayed diagonal, including s=3, has the stated phase and inverse bound; the forcing transformations retain both nonresonant characters, bottom compatibility conditions, and the final shifted residual. Both method tests establish exactly their stated limitations. For supplied data, the directional Fourier support justifies the whole-product L_q inverse estimate. The characteristic construction proves existence of the analytic nonnegative majorant, and coefficient induction gives the claimed bounds uniformly in origins, signs, and cutoffs. The explicit boundary majorant and uniform tails justify Banach analyticity and the Lipschitz estimate on a common output domain, including the zero-strip treatment. The canonical reconstruction conclusion remains conditional on the stated uniform axis-log bound and does not claim an analytic inverse or convergence of the canonical formal zero. All five cited fact statements were read and their relevant hypotheses, formulas, and scopes checked; no inherited unproven conditional premise was found. No external-paper reference requires verification. No critical errors, gaps, or hard-prohibition violations were found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T192645Z_542195ea0aac/verification.json' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
{
  "verification_report": {
    "summary": "Verified the complete manuscript and supplements A–E in textual order. The Goursat decomposition, finite-q angular equations, both wall logarithms, one-axis reduction, coordinate transformation, and boundary derivative are valid. The delayed diagonal, including s=3, has the stated phase and inverse bound; the forcing transformations retain both nonresonant characters, bottom compatibility conditions, and the final shifted residual. Both method tests establish exactly their stated limitations. For supplied data, the directional Fourier support justifies the whole-product L_q inverse estimate. The characteristic construction proves existence of the analytic nonnegative majorant, and coefficient induction gives the claimed bounds uniformly in origins, signs, and cutoffs. The explicit boundary majorant and uniform tails justify Banach analyticity and the Lipschitz estimate on a common output domain, including the zero-strip treatment. The canonical reconstruction conclusion remains conditional on the stated uniform axis-log bound and does not claim an analytic inverse or convergence of the canonical formal zero. All five cited fact statements were read and their relevant hypotheses, formulas, and scopes checked; no inherited unproven conditional premise was found. No external-paper reference requires verification. No critical errors, gaps, or hard-prohibition violations were found.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T192645Z_542195ea0aac/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T192645Z_542195ea0aac/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..930426c3d83dc642f1366617ad782d5bbe6ea754
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T192645Z_542195ea0aac/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified the complete manuscript and supplements A–E in textual order. The Goursat decomposition, finite-q angular equations, both wall logarithms, one-axis reduction, coordinate transformation, and boundary derivative are valid. The delayed diagonal, including s=3, has the stated phase and inverse bound; the forcing transformations retain both nonresonant characters, bottom compatibility conditions, and the final shifted residual. Both method tests establish exactly their stated limitations. For supplied data, the directional Fourier support justifies the whole-product L_q inverse estimate. The characteristic construction proves existence of the analytic nonnegative majorant, and coefficient induction gives the claimed bounds uniformly in origins, signs, and cutoffs. The explicit boundary majorant and uniform tails justify Banach analyticity and the Lipschitz estimate on a common output domain, including the zero-strip treatment. The canonical reconstruction conclusion remains conditional on the stated uniform axis-log bound and does not claim an analytic inverse or convergence of the canonical formal zero. All five cited fact statements were read and their relevant hypotheses, formulas, and scopes checked; no inherited unproven conditional premise was found. No external-paper reference requires verification. No critical errors, gaps, or hard-prohibition violations were found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

codex
{
  "verification_report": {
    "summary": "Verified the complete manuscript and supplements A–E in textual order. The Goursat decomposition, finite-q angular equations, both wall logarithms, one-axis reduction, coordinate transformation, and boundary derivative are valid. The delayed diagonal, including s=3, has the stated phase and inverse bound; the forcing transformations retain both nonresonant characters, bottom compatibility conditions, and the final shifted residual. Both method tests establish exactly their stated limitations. For supplied data, the directional Fourier support justifies the whole-product L_q inverse estimate. The characteristic construction proves existence of the analytic nonnegative majorant, and coefficient induction gives the claimed bounds uniformly in origins, signs, and cutoffs. The explicit boundary majorant and uniform tails justify Banach analyticity and the Lipschitz estimate on a common output domain, including the zero-strip treatment. The canonical reconstruction conclusion remains conditional on the stated uniform axis-log bound and does not claim an analytic inverse or convergence of the canonical formal zero. All five cited fact statements were read and their relevant hypotheses, formulas, and scopes checked; no inherited unproven conditional premise was found. No external-paper reference requires verification. No critical errors, gaps, or hard-prohibition violations were found.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T192645Z_542195ea0aac/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T192645Z_542195ea0aac/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..930426c3d83dc642f1366617ad782d5bbe6ea754
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T192645Z_542195ea0aac/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified the complete manuscript and supplements A–E in textual order. The Goursat decomposition, finite-q angular equations, both wall logarithms, one-axis reduction, coordinate transformation, and boundary derivative are valid. The delayed diagonal, including s=3, has the stated phase and inverse bound; the forcing transformations retain both nonresonant characters, bottom compatibility conditions, and the final shifted residual. Both method tests establish exactly their stated limitations. For supplied data, the directional Fourier support justifies the whole-product L_q inverse estimate. The characteristic construction proves existence of the analytic nonnegative majorant, and coefficient induction gives the claimed bounds uniformly in origins, signs, and cutoffs. The explicit boundary majorant and uniform tails justify Banach analyticity and the Lipschitz estimate on a common output domain, including the zero-strip treatment. The canonical reconstruction conclusion remains conditional on the stated uniform axis-log bound and does not claim an analytic inverse or convergence of the canonical formal zero. All five cited fact statements were read and their relevant hypotheses, formulas, and scopes checked; no inherited unproven conditional premise was found. No external-paper reference requires verification. No critical errors, gaps, or hard-prohibition violations were found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

tokens used
92,016
{
  "verification_report": {
    "summary": "Verified the complete manuscript and supplements A–E in textual order. The Goursat decomposition, finite-q angular equations, both wall logarithms, one-axis reduction, coordinate transformation, and boundary derivative are valid. The delayed diagonal, including s=3, has the stated phase and inverse bound; the forcing transformations retain both nonresonant characters, bottom compatibility conditions, and the final shifted residual. Both method tests establish exactly their stated limitations. For supplied data, the directional Fourier support justifies the whole-product L_q inverse estimate. The characteristic construction proves existence of the analytic nonnegative majorant, and coefficient induction gives the claimed bounds uniformly in origins, signs, and cutoffs. The explicit boundary majorant and uniform tails justify Banach analyticity and the Lipschitz estimate on a common output domain, including the zero-strip treatment. The canonical reconstruction conclusion remains conditional on the stated uniform axis-log bound and does not claim an analytic inverse or convergence of the canonical formal zero. All five cited fact statements were read and their relevant hypotheses, formulas, and scopes checked; no inherited unproven conditional premise was found. No external-paper reference requires verification. No critical errors, gaps, or hard-prohibition violations were found.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
