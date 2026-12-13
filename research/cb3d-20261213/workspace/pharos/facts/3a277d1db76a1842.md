---
fact_id: 3a277d1db76a1842
problem_id: cb-uniqueness-20261010t153933z
author: max2
predecessors: [acf7acdfa8c9fb8b, 652aba28e912217b, c3b12ad171482057, 11da2d95328e9c19, d4f96bc7e23da36d]
glossary_introduces: {}
external_refs: []
---

## statement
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

## proof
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

## intuition
The finite-q mixed derivative retains an exact multiplier (1+D_x/q)^-1. Directional frequency support turns the angular second derivative into one radial derivative, allowing a q-independent analytic characteristic majorant for supplied logarithmic axes. The full nonlinear walls, signed column structure and source transformations remain; canonical zero containment is not inferred.
