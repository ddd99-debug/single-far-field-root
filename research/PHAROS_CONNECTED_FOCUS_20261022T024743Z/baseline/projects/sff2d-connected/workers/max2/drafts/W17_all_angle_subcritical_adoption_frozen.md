# Worker max2: independent adoption of the complete W17 candidate

Status: UNVERIFIED; no fact_submit authorized or called this round.
Original source author: max; GM ff7cc0e47ccb8949.
The complete statement and proof below are unchanged source bytes.
The independent checking, references and packaging changes are recorded
in W17_independent_adoption_audit.md and W17_adoption_change_ledger.json.

## 1. Statement, physical normalization, and quantifiers

Fix k>0 and d in the unit circle of the plane, and let e be the
counterclockwise quarter-turn of d. Fix epsilon=1/1000 and
0<delta<=epsilon/40000. Define, for real theta,

    n(theta)=-cos(theta)d+sin(theta)e,
    T(theta)=sin(theta)d+cos(theta)e,
    h(theta)=1+(89/24)cos(theta)^4-(81/40)cos(theta)^6,
    p(theta)=-(5/3)sin(2theta)+(28/15)sin(4theta)+(9/5)sin(6theta),
    H_+=1+epsilon h, H_-=1+delta p,
    X_j=H_j n+H_j' T, rho_j=H_j+H_j'', j=+,-.

A prime denotes theta differentiation. Let B_j be the bounded interiors
of these analytic strictly convex support curves. Choose ONCE any entire
balanced sequence furnished by fact_id 459d8bd60c5aab79 for these data.
For every sufficiently large integer m this gives K=K_m>0, L=K/k,
E=log(2+K)/K, real s_K>0, phi_K, psi_K, with one fixed C_*>0 such that

    |K_m-pi m/(161epsilon/60)|
        <=C_* log(2+pi m/(161epsilon/60)),
    |s_K-1|+|phi_K|+|psi_K|<=C_*E.

For counterclockwise spatial rotation R_omega put

    A_+=L s_K R_(phi_K) B_+, A_-=L R_(psi_K) B_-,
    Y_+(theta)=s_K R_(phi_K)X_+(theta+phi_K),
    Y_-(theta)=R_(psi_K)X_-(theta+psi_K),
    rho_(K,+)(theta)=s_K rho_+(theta+phi_K),
    rho_(K,-)(theta)=rho_-(theta+psi_K).

Thus the physical wall is L Y_j, Y_j'=rho_(K,j)T, the positive rescaled
arclength is ds_Y=rho_(K,j)dtheta, and closure(A_-) is contained in A_+.
This whole selection precedes every interval, angular cutoff, source
expansion order, tolerance and threshold used below.

For j=+,- let U_j be the independently solved total sound-soft field for
the SAME original coefficient-one plane exp(ikd.x):

    (Delta+k^2)U_j=0 in R^2\closure(A_j),
    U_j=0 on the complete boundary,
    U_j-exp(ikd.x) is outgoing in the two-dimensional Sommerfeld sense.

Let nu_j point from material into fluid; nu_j(LY_j(theta))=n(theta).
For a complex number v set Q(v)=(Re v,Im v)^T, and define

    q_j=partial_(nu_j)U_j,
    P_j(tau,a)=integral_(boundary A_j)
        exp(2tau a.x)(a.nu_j) Q(q_j)Q(q_j)^T ds,
        tau>=0, a in S^1.

Here ds is exact positive physical arclength. The selected sequence has
P_+(0,a)=P_-(0,a) for every a, but equality of complete far fields is
neither an assumption nor a conclusion.

Let Ai be the standard Airy function, solving Ai''(x)=x Ai(x), with
Ai(x)~x^(-1/4)exp(-2x^(3/2)/3)/(2sqrt(pi)) as real x tends to +infinity.
Let a_1>0 be its smallest positive zero modulus, Ai(-a_1)=0, and put

    beta=sqrt(3)a_1/2, lambda=beta/2^(1/3),
    r_+=1+epsilon, r_-=1,
    b_r=(r/2)^(1/3), t_c(r)=lambda r^(-2/3).

The candidate conclusion is: for EVERY fixed compact interval
I=[t_0,T] with 0<t_0<=T<t_c(r_+), there are c_I,K_I>0 such that for
every selected K_m>=K_I, every t in I, and EVERY a in S^1,

    P_+(t K^(1/3)/L,a)-P_-(t K^(1/3)/L,a)
        >=c_I k^2 L K^(-4/3) I_2.                         (1)

I_2 is the real two by two identity, and inequalities are inequalities
of real quadratic forms. Constants may depend on the fixed geometry,
sequence bound C_*, k, and I, but not on m,t,a. A singleton I may be
enlarged to a compact interval with distinct endpoints inside the same
open subcritical interval; hence the proof may assume t_0<T.

For the proof write N=K^(1/3),

    w_j(theta)=q_j(LY_j(theta))/k,
    W_j=Q(w_j), V_j(theta)=exp(-iK d.Y_j(theta))w_j(theta),
    Pi_j(sigma,a)=P_j(sigma/L,a)/(k^2 L)
       =integral exp(2sigma a.Y_j)(a.n)W_jW_j^T ds_Y,
    DeltaPi=Pi_+-Pi_-.

The demodulated V_j is an algebraic representation of the original
current. It does not change either physical incident phase.

## 2. Accepted inputs and their exact scopes

The five direct graph predecessors proposed for this candidate are
459d8bd60c5aab79, 4a6b18fc73ef4082, afc7bf50e4a69c17,
16c7be934476f547, and 51d952a7eaff5c6e. All new arguments occur below.

From 459d, at theta_h=h pi/2, h=+1,-1,

    d.Y_+(theta_h)=O(E^3), d.Y_-(theta_h)=O(E^2),
    e.Y_j(theta_h)=h r_j+O(E),
    rho_(K,j)(theta_h)=r_j+O(E),                         (2)
    h e.[Y_+(theta_h)-Y_-(theta_h)]>=epsilon/2.

All fixed finite support/radius jets have uniform O(E) perturbations.
Also, for every fixed nonzero smooth compactly supported 0<=chi<=1 and
fixed T, its ACTUAL weighted glancing Gram satisfies

    integral chi(N(theta-theta_h))
       exp(2tN a.[Y_j(theta)-Y_j(theta_h)])W_jW_j^T ds_Y
       >=g_(chi,T) N^(-3) I_2,                           (3)

uniformly for t in [0,T], all a, and both j,h at large selected K. This
matrix contains no signed factor a.n; that factor will be paid in §8.

Use the following canonical notation from 4a and afc:

    A(zeta)=Ai(exp(2pi i/3)zeta), alpha_1=a_1 exp(i pi/3),
    a_0=4pi exp(-i pi/3),
    Psi(y)=exp(-iy^3/3) integral_(mathcal C) exp(-i zeta y)/A(zeta) dzeta,
    F(y)=Psi(y)/a_0,
    J(p)=integral_R exp(-2py)|F(y)|^2 dy, 0<p<beta,
    A_r(u)=(-2i/b_r)F(-b_r u), p_r(v)=v r/b_r.

The contour mathcal C travels from infinity to zero on arg(zeta)=pi-theta_c
and from zero to infinity on the positive real ray, for any fixed
0<theta_c<pi/6. Its outgoing normalization is exactly that in 4a.

The actual-source input proved and used in 4a, proof §§2.1--2.4, has
the following finite-order content on the actual similarities. In a
fixed neighborhood of either tangency,

    V_j=sum_(l,m) K^(-1/3-2l/3-m)
          b_(l,m,K,j)(theta) Psi^(l)(N Zeta_(K,j)(theta))+R_M,
    |partial_ell^nu R_M|<=C_(M,nu) K^(-M+nu/3).         (4)

Here ell is rescaled arclength and nu is a nonnegative integer
derivative order. For any fixed M and finitely many such orders there is a
sufficiently long FINITE sum. The coefficients are smooth with the
uniform finite derivatives used here, and the real Zeta has a simple
zero at tangency, positive on illumination and negative on shadow.
The constants are uniform for the two reference bodies, all incidences,
and compact scales, by exact similarity reduction. In the orientation

    theta=theta_h+h u/N, u>0 on shadow,

the exact physical coefficient identified in 4a gives, on |u|<=DlogK,
for each fixed D,

    N Zeta=-b_(r_j)u+O(E|u|+u^2/N),
    b_(0,0,K,j)=-2i/(a_0 b_(r_j))+O(E+|u|/N).          (5)

The same input supplies the global algebraic estimate

    |V_j-2i min(d.n,0)|
       <=C[K^(-1)+N^(-1)(1+N ell_g)^(-2)],             (6)

where ell_g is boundary arclength distance to the nearer tangency.
In particular |w_j|=|V_j| is bounded uniformly.

The accepted differentiable Airy asymptotics in 4a imply, for each
fixed derivative order l, a polynomial bound times the envelope

    G_r(u)=1+|u| for u<=0, G_r(u)=exp(-beta b_r u) for u>=0:
    |A_r^(l)(u)|<=C_l(1+|u|)^(B_l)G_r(u).              (7)

This estimate is additive near possible zeros; division by A_r there
will never be used. For 0<v<t_c(r), the two exact integral identities are

    integral_R exp(2vru)|A_r(u)|^2du=8J(p_r(v))/r,
    integral_R u exp(2vru)|A_r(u)|^2du=2J'(p_r(v))/b_r^4.
                                                               (8)

For a real symmetric matrix B write

    chi(B)=B_11-B_22+2iB_12,
    lambda_min(B)=(tr B-|chi(B)|)/2.                      (9)

From 51d, uniformly on this family,

    integral |w_j|^2 ds_Y<=M_0.                         (10)

Its proof §1, also contained in (6) on fixed illuminated subsets, gives
the actual GO formula with the original phase:

    w_j=exp(iK d.Y_j)[2i d.n+O_eta(K^(-1))]
                on d.n<=-eta<0.                        (11)

The bracket is the ordinary complex number 2i(d.n)+error. In
particular the comma in the helper's displayed '[2i,d.n+...]' is not
an operation or an additional component.

For a shadow point define Gamma_j=lambda times the smaller of the two
integrals of rho_(K,j)^(-2/3)ds_Y from its two tangencies through shadow.
Set Gamma_j=0 on illumination. Let ell_j be the shorter shadow arclength
to tangency. The actual geometry in 4a, part D and proof §§8--9, gives

    Gamma_j>=gamma_0 ell_j,
    d.Y_j<=Gamma_j/(t_c(r_+)-C E)+C E^2                 (12)

with gamma_0>0 for large K. For the first inequality one can take
gamma_0=lambda (rho^*)^(-2/3) once the radius bound below is fixed.
Both paths occur in (12). From 16c7, for every fixed eta in (0,1),

    integral exp(2(1-eta)N Gamma_j)|w_j|^2 ds_Y
         <=C_eta K^(7/3), K>=K_eta.                    (13)

This is a complete actual-current estimate, including both physical
propagation paths. Its physical scaling is exact: for u(y)=U_j(Ly),
K^(-1)partial_nu u=q_j/k=w_j. Its other conclusion supplies the precise
bounded-Z tightness interface of 4a for every compact I below t_c(r_+).

Finally afc, combined with that tightness, says for each fixed finite Z

    DeltaPi(tN,a_(tN,z)) >=(epsilon m_I/2)N^(-4)I_2,
    a_(tN,z)=sqrt(1-z^2/(tN)^2)d+(z/(tN))e,
    t in I, |z|<=Z,                                    (14)

for large selected K. Here m_I>0 is independent of Z. For example the
accepted explicit choice uses

    p_lo=2^(1/3)t_0, p_hi=2^(1/3)T r_+^(2/3),
    B=sqrt(1+p_hi^2),
    m_I=p_lo^2 exp(-2B-B^2)/(pi r_+ b_(r_+)).

No conclusion of (14) for Z depending on K is used.

## 3. Fixed geometry and angular sectors

Discard finitely many sequence members once. By the uniform jets there
are constants 0<rho_*<=rho^* with

    rho_*<=rho_(K,j)(theta)<=rho^*

and uniform bounds on every fixed finite number of derivatives needed
below. Since h>=1 and |p|<=16/3, the support functions of the actual
rescaled bodies, denoted h_(K,j)(a)=max a.Y_j, satisfy

    h_(K,+)(a)>=1+epsilon-C E,
    h_(K,-)(a)<=1+(16/3)delta+C E,
    h_(K,+)(a)-h_(K,-)(a)>=g, g=epsilon/4.              (15)

These are uniform in all directions; also h_(K,+)(a)>=1/2.

We will use a direct geometric inequality on either complete wall.
Let its support point have normal a, and let v in [-pi,pi] be the
shorter signed normal-angle displacement to another point with normal n.
Integrating the projection of Y'=rho T from the support point gives

    rho_*(1-a.n)<=h_K(a)-a.Y<=rho^*(1-a.n).              (16)

Indeed the integrand on the shorter arc is rho times sin(|v|), with
nonnegative sign, and its integral without rho is 1-cos(v)=1-a.n.
Consequently the entire set a.n<=0 lies below h_K(a)-rho_*.

Choose a fixed angular number kappa>0, depending only on these geometric
bounds, satisfying

    kappa<=min(1/16,sqrt(epsilon)/16,
                          sqrt(rho_*/(64rho^*))).       (17)

For a unit a put c=a.d, s=a.e, z=tNs, and q=|s|. The three fixed
sectors c>=kappa, |c|<=2kappa, and c<=-kappa cover S^1. Their overlaps
are kappa<=c<=2kappa and -2kappa<=c<=-kappa. The forward sector will
have the further fixed overlap Z_*<=|z|<=2Z_*.

Define the ACTUAL tangency heights and exponentials

    b_(j,h)(a)=a.Y_j(theta_h),
    E_(j,h)=exp(2tN b_(j,h)), E_(j,Sigma)=E_(j,+)+E_(j,-).

When s is nonzero set h_f=sign(s); at s=0 set h_f=+1. Write
b_(j,f)=b_(j,h_f), E_(j,f)=E_(j,h_f), and E_(j,u)=E_(j,-h_f).
These definitions do not replace any actual endpoint by its limit.
Since the tangencies have normals +e,-e, they are exact extrema of
e.Y_j. Thus, on the whole wall and for every a,

    s e.[Y_j-Y_j(theta_(h_f))]<=0.                       (18)

## 4. Complete shadow defect and choice of logarithmic cutoff

Fix I, and then choose eta in (0,1) with 1-eta>T/t_c(r_+). Increase
the fixed threshold so that

    1-eta-T/(t_c(r_+)-C E)>=a_def>0

with a_def independent of K. In this section c>=kappa. By (2), (12),
(18), and 0<=c<=1,

    t(a.Y_j-b_(j,f))
       <=t c Gamma_j/(t_c(r_+)-C E)+C_I E^2,
    (1-eta)Gamma_j-t(a.Y_j-b_(j,f))
       >=a_def Gamma_j-C_I E^2
       >=a_* ell_j-C_I E^2, a_*=a_def gamma_0>0.        (19)

This estimate uses the smaller of both actions and holds over the WHOLE
shadow. There is no exp(C|z|) penalty.

Set

    A_N=q+N^(-1), d_N=N^(-3)A_N=N^(-4)+qN^(-3).

Take angular strips |theta-theta_h|<=D logK/N at both endpoints.
Outside these strips on shadow, ell_j>=rho_* D logK/N. Since
E_(j,Sigma)>=E_(j,f), d_N>=N^(-4), and |a.n|<=1, (13),(19) give

    1/(E_(j,Sigma)d_N)
      integral_(shadow outside strips)
         exp(2tN a.Y_j)|a.n| |w_j|^2 ds_Y
       <=C_eta exp(C_I N E^2)
                       K^(11/3-2a_*rho_*D).           (20)

Choose D>0 so large that the displayed power is less than -2. This
choice is fixed before any source expansion order. Since NE^2 tends to
zero, (20) tends uniformly to zero. It bounds both the trace absolute
value and the complex-square absolute value, and therefore every real
matrix component. No lower estimate for remote shadow is required.

## 5. Illuminated tails in the same normalization

On illumination, write ell_g for the shorter arclength to tangency.
There is a fixed c_g>0 such that

    d.Y_j<=C E^2-c_g ell_g.                              (21)

To check this globally, use the endpoint nearest in angular distance.
Its angular distance v lies in [0,pi/2]. The longitudinal loss from
that endpoint is at least rho_* sin(v)>=2rho_* v/pi. That path has
length at most rho^* v and at least ell_g. Hence (21) follows with
c_g=2rho_*/(pi rho^*), using (2). Together with (18) this yields

    a.Y_j-b_(j,f)<=C E^2-kappa c_g ell_g.                (22)

Also |d.n|<=ell_g/rho_*, so (6) gives on illumination

    |a.n|<=q+C ell_g, |w_j|<=C(ell_g+N^(-1)).            (23)

On each of the two arcs where ell_g increases from an endpoint its
derivative in arclength is one; the resulting multiplicity is at most
two. Put v=N ell_g. By (22),(23) the normalized illuminated integral
outside the logarithmic strips is bounded by

    C exp(C_I NE^2)
      integral_(rho_*DlogK)^infinity
          exp(-2t_0 kappa c_g v)
          [(q+C v/N)/(q+1/N)](1+v)^2 dv
    <=C' integral_(rho_*DlogK)^infinity
                  (1+v)^3 exp(-2t_0 kappa c_g v)dv.     (24)

It tends uniformly to zero. The same expression starting at a fixed R
provides uniform integrable tails as R tends to infinity. The compact
illuminated portion is included in (24), so no extra unsupported GO
error is multiplied by a shadow exponential.

## 6. Uniform complete two-tangency expansion

This is the new source-transfer argument. Fix the D from §4, and put
U_K=DlogK. On the chart theta=theta_h+h u/N, |u|<=U_K, differentiation
of the actual support parametrization gives

    d.[Y_j(theta)-Y_j(theta_h)]
         =r_j u/N+O(E|u|/N+u^2/N^2),
    e.[Y_j(theta)-Y_j(theta_h)]
         =-h r_j u^2/(2N^2)+O(Eu^2/N^2+|u|^3/N^3),
    ds_Y=[r_j+O(E+|u|/N)]du/N,
    a.n=c sin(u/N)+h s cos(u/N)
         =h s+c u/N+O(q u^2/N^2+|u|^3/N^3).           (25)

The arclength expression uses positive measure even in the lower chart.
For example the first derivative of d.Y in u is exactly
rho_(K,j)(theta)cos(u/N)/N, which proves its displayed expansion by
integration. The corresponding transverse derivative is exactly
-h rho_(K,j)(theta)sin(u/N)/N, proving the second expansion.

Consequently, uniformly on both logarithmic strips,

    exp(2tN a.Y_j)=E_(j,h) exp(2tc r_j u)[1+o(1)],
    |2tN(a.Y_j-b_(j,h))-2tc r_j u|
         <=C_I(E|u|+u^2/N)=o(1).                        (26)

In particular the transverse quadratic correction has size O(q u^2/N)
in the exponent; it remains uniformly small even when |z|=tNq grows.
The large endpoint factors E_(j,h) have not been expanded.

For each fixed polynomial degree B there is a constant C_B with

    integral_R (1+|u|)^B exp(2tc r_j u)G_(r_j)(u)^2du
         <=C_B, t in I, c in [kappa,1], j=+,-.          (27)

Indeed on u<0 the decay rate is at least 2t_0 kappa r_-, and on
u>0 it is at least
2 min_j(beta b_(r_j)-T r_j)>0. The latter is positive precisely because
T<t_c(r_+), and t_c(r_-)>=t_c(r_+). These are fixed uniform margins.

Introduce on each actual chart the positive normalized measure

    dmu_(j,h)=exp(2tN a.Y_j)|a.n|ds_Y/(E_(j,Sigma)d_N).

Since E_(j,h)<=E_(j,Sigma), (25),(26) give the pointwise bound

    dmu_(j,h)<=C N^2 exp(2tc r_j u)
                     [(q+|u|/N)/(q+1/N)]du
             <=C N^2(1+|u|)exp(2tc r_j u)du.           (28)

Select the finite source order in (4) NOW, after D, so that

    M>1/3+T r_+ D+2.                                    (29)

Include the finite derivative orders needed in (4). This gives

    integral |R_M|^2 dmu_(j,h)
        <=C K^(2/3-2M+2T r_+D)(1+logK)^2=o(1).         (30)

The power in this estimate is less than -4. It is obtained simply by
integrating (28) on [-DlogK,DlogK], bounding the positive exponential by
K^(2T r_+D). No fixed-order algebraic error is used beyond the region
whose exponential cost it pays.

Here is the transfer of the FINITE retained sum, including the leading
coordinate change. On |u|<=U_K, (5),(7) and the mean-value theorem give

    |V_j-N^(-1)A_(r_j)(u)-R_M|
         <=N^(-1) omega_K G_(r_j)(u), omega_K->0,        (31)

where one may take

    omega_K=C_M(E+N^(-1)+K^(-2/3))(1+DlogK)^(B_M)

for a fixed finite exponent B_M. To verify (31), the coefficient error
is O(E+|u|/N). The argument error is O(E|u|+u^2/N), multiplied by a
derivative of Psi bounded by a fixed polynomial times its envelope.
Along the segment between the two real arguments their exponential
envelopes have bounded ratio, because E|u|+u^2/N tends uniformly to
zero. Each other retained (l,m)!=(0,0) term has a factor
K^(-2l/3-m), at most K^(-2/3), times a fixed polynomial in |u| and the
same envelope. There are finitely many terms. Near u=0 these are
absolute smooth bounds, so zeros of A_r cause no problem. This also
explains why the required polynomial degree may depend on M without
making the choices circular: D, then M, then the finite B_M are fixed
before K tends to infinity.

Let

    v_(j,h)(u)=exp(iK d.Y_j(theta_h+h u/N))N^(-1)A_(r_j)(u).

Its multiplier is the ORIGINAL phase at the ACTUAL wall. By (27)--(31),

    ||w_j-v_(j,h)||_(L2(mu_(j,h)))=o(1),
    ||v_(j,h)||_(L2(mu_(j,h)))<=C.                      (32)

For two complex numbers w,v the real matrix inequality in operator norm

    ||Q(w)Q(w)^T-Q(v)Q(v)^T||<=|w-v|(|w|+|v|)          (33)

follows by writing the difference as the sum of two outer products.
Cauchy--Schwarz and (32) imply that replacing the actual current by v
in either signed chart matrix costs o(E_(j,Sigma)d_N). This single
estimate controls trace and chi as well. It never assumes a sign for
a.n or for any signed first moment.

Next replace the metric, normal and relative weight in these model
integrals by their leading terms in (25),(26). This also costs
o(E_(j,Sigma)d_N). In detail, after division by A_N the normal error
is bounded by C(|u|^2+|u|^3)/N^2, and the metric error by
C(E+|u|/N). The exponential error is bounded by
C_I(E|u|+u^2/N), since its supremum tends to zero. Their products with
the leading factors are bounded by polynomials times the integrable
measure in (27). Equations (27) and (28) therefore give the stated
uniform error. Every coefficient in this estimate is independent of a.

The leading trace on the chart h is consequently

    E_(j,h) r_j N^(-3)
       integral_(-U_K)^(U_K) exp(2tc r_j u)
                          (h s+c u/N)|A_(r_j)(u)|^2du.  (34)

Its integral may be extended to the whole real line at cost
o(E_(j,Sigma)d_N) by (27). The two identities (8), with v=tc,
evaluate it exactly.

For completeness the complex-square estimate is uniform on the same
LOGARITHMIC strips, not just on a fixed compact u interval. The leading
complex square on chart h is r_j E_(j,h)d_N times

    integral_(-U_K)^(U_K) B_(j,h)(u)exp(i phi_(j,h)(u))du,
    B_(j,h)(u)=exp(2tc r_j u)
          [(h s+c u/N)/A_N]A_(r_j)(u)^2,
    phi_(j,h)(u)=2K d.Y_j(theta_h+h u/N).               (35)

The exact phase satisfies

    phi'=2K rho_(K,j)(theta_h+h u/N)cos(u/N)/N>=c_1N^2,
    |phi''|<=C_1N.                                     (36)

By (7),(27), and 1/(N A_N)<=1,

    sup |B_(j,h)|+integral |B_(j,h)'|
                     +integral |B_(j,h)|<=C_I.         (37)

Integration by parts using exp(i phi)=(i phi')^(-1)(exp(i phi))'
bounds (35) by

    2 sup|B|/(c_1N^2)+||B'||_1/(c_1N^2)
                       +C_1||B||_1/(c_1^2N^3)
       <=C_I N^(-2).                                   (38)

The finite-interval endpoint terms are included. Neither phase at
theta_+ or theta_- was reset, and no cancellation between endpoints
was needed. Combining (20),(24),(32)--(38) with (9) proves

    Pi_j(tN,a)=
       [4s J(p_(r_j)(tc))N^(-3)(E_(j,+)-E_(j,-))
        +2c J'(p_(r_j)(tc))/(b_(r_j)N^4)
                           (E_(j,+)+E_(j,-))] I_2
       +R_j(K,t,a),                                    (39)

    omega(K):=max_j sup_(t in I,c>=kappa)
        ||R_j||/[E_(j,Sigma)(N^(-4)+qN^(-3))] ->0.      (40)

For the second coefficient, the trace from (34) is
r_j c N^(-4)(2/b_(r_j)^4)J' per endpoint. Dividing by two as in
(9), and using r_j=2b_(r_j)^3, gives 2c J'/b_(r_j), which verifies
the coefficient in (39). All signs in the first moment have survived.

This establishes exactly the complete two-tangency expansion (E) at
growing transverse parameter. It is not an evaluation of a bounded-Z
limit at Z=Z(K). Its normalized error includes the complete illuminated
wall, the complete distant shadow, the unfavorable endpoint, all
retained source corrections, and the actual complex-square error.

## 7. Forward comparison: complete inner matrix and both endpoints

The compact range of p_(r_j)(tc), t in I, c in [kappa,1], lies inside
(0,beta). Define fixed constants

    J_min=min J(p)>0, J_max=max J(p)<infinity,
    B_max=max_(j,p) 2|J'(p)|/b_(r_j)<infinity             (41)

over this range. In particular no sign of J' is presumed.

From the actual tangency separations (2), for large K uniformly in a,

    b_(+,f)-b_(-,f)>=(epsilon/2)q-C E^2,
    b_(j,f)-b_(j,u)>=q-C E^2,
    b_(j,f)>=-C E^2.                                   (42)

The second inequality uses
h_f e.[Y_j(theta_(h_f))-Y_j(theta_(-h_f))]>=1, which follows from
2r_j+O(E)>=1. The last inequality uses
h_f e.Y_j(theta_(h_f))=r_j+O(E)>0. Hence

    E_(-,f)/E_(+,f)<=2exp(-epsilon|z|),
    nu_j:=E_(j,u)/E_(j,f)<=2exp(-2|z|),
    E_(j,f)>=1/2                                      (43)

for one common large-K threshold. The harmless factor two absorbs
exp(C_I NE^2). The actual O(E) transverse displacement has already
been retained in E_(j,h); it is not multiplied by an unaccounted growing
z in these comparisons.

Take initially Z_*>=max(1,T). On |z|>=Z_*, qN=|z|/t and
1/(qN)<=T/Z_*<=1. Once omega(K)<=1 and nu_-<=1, (39),(40) bound
the ENTIRE inner matrix in operator norm by

    ||Pi_-||<=C_in E_(-,f)qN^(-3),
    C_in=8J_max+2B_max+4.                              (44)

This follows by taking absolute values of both scalar terms in (39)
and adding the full remainder: the first costs at most 8J_max, the
second at most 2B_max, and the remainder at most 4 in these units.

For the outer matrix, (39) gives the lower bound

    lambda_min(Pi_+)/(E_(+,f)qN^(-3))
       >=4J_min(1-nu_+)
           -B_max(1+nu_+)T/Z_*
           -omega(K)(1+nu_+)(1+T/Z_*).                (45)

Choose Z_* fixed, enlarging it so that

    2exp(-2Z_*)<=1/8,
    2B_max T/Z_*<=J_min/2,
    2C_in exp(-epsilon Z_*)<=J_min/2.                  (46)

Choose K further so that omega(K)<=min(1,J_min/8). The losses in
(45) from the unfavorable endpoint, signed first moment, and outer
remainder are each at most J_min/2. Equations (43),(44),(46) bound
the full inner subtraction by at most J_min/2 in the same units.
It follows that

    DeltaPi(tN,a)>=2J_min E_(+,f)qN^(-3) I_2
       >=J_min (Z_*/T)N^(-4)I_2,
       c>=kappa, |z|>=Z_*.                            (47)

This subtracts a complete inner UPPER norm from a complete outer LOWER
matrix. It is not subtraction of two divergent lower bounds.

For |z|<=2Z_* use (14) with the fixed finite number 2Z_*. A unit
direction with c>=kappa is exactly a_(tN,z), since c is the positive
square root. Thus

    DeltaPi(tN,a)>=(epsilon m_I/2)N^(-4)I_2,
       c>=kappa, |z|<=2Z_*                             (48)

for a common large K. This application uses 16c7's precise tightness
clause and afc's physical bounded-Z consumer. The two forward estimates
have the explicit fixed overlap Z_*<=|z|<=2Z_*.

## 8. Transverse directions: full height gaps before the local Gram

Suppose |c|<=2kappa. Then q>=sqrt(1-4kappa^2), so in particular s
is nonzero. Use the outer tangency h_f=sign(s). From (2),(15),

    b_(+,f)-h_(K,-)(a)
       >=r_+ q-1-(16/3)delta-C E
       >=epsilon-4r_+ kappa^2-(16/3)delta-C E
       >=epsilon/2                                    (49)

for a uniform large-K threshold. To check the numerical margins,
4r_+kappa^2<=r_+epsilon/64<epsilon/32 and
(16/3)delta<=epsilon/7500<epsilon/32. The remaining O(E) term can
be at most epsilon/4 by increasing the threshold. Thus the last
inequality in (49) has room to spare.

From (16), the maximum outer height over a.n<=0 is at most
h_(K,+)(a)-rho_*, whereas

    h_(K,+)(a)-b_(+,f)<=rho^*(1-q)
          <=4rho^*kappa^2<=rho_*/16.

Consequently

    b_(+,f)-max_(a.n<=0)a.Y_+>=15rho_*/16.              (50)

Let g_0=min(epsilon/4,rho_*/4)>0. Equations (49),(50) prove, before
any local-current estimate is used, that the complete inner wall and
the ENTIRE negative signed outer portion lie below b_(+,f)-g_0.
Also b_(+,f)>=1/2 for sufficiently large K by (2),(17).

Choose a fixed smooth 0<=chi<=1, nonzero, supported in [-1,1]. On its
scaled outer tangency arc, |n(theta)-n(theta_(h_f))|<=1/N. Hence
a.n>=q-1/N>=1/2 for large K, uniformly in this sector. Only now
apply (3), obtaining from this positive part of the outer wall

    integral_(positive outer wall)
         exp(2tN a.Y_+)(a.n)W_+W_+^T ds_Y
        >=(g_(chi,T)/2)E_(+,f)N^(-3)I_2.              (51)

Every other positive outer contribution can be discarded. By (10) and
the two complete height gaps, both adverse terms together are bounded
in norm by 2M_0 E_(+,f)exp(-2tN g_0). Therefore

    E_(+,f)^(-1)DeltaPi(tN,a)
       >=[(g_(chi,T)/2)N^(-3)
                         -2M_0exp(-2tN g_0)]I_2.

Since t>=t_0>0, one uniform threshold makes the exponential term at
most (g_(chi,T)/4)N^(-3). Since E_(+,f)>=1 when b_(+,f)>=1/2,

    DeltaPi(tN,a)>=(g_(chi,T)/4)N^(-4)I_2,
       |c|<=2kappa, t in I.                            (52)

This estimate remains valid as c passes through zero from either side.
It does not take a singular c-to-zero limit in the forward J-profile.

## 9. Backward directions, including a=-d

Suppose c<=-kappa. Set the fixed cap depth

    r_cap=min(g/4,rho_*/16,rho_*kappa^2/128)>0.          (53)

For the outer support cap h_(K,+)(a)-a.Y_+<=r_cap, (16) implies

    |n-a|<=sqrt(2r_cap/rho_*)<=kappa/8,
    d.n<=c+|n-a|<=-7kappa/8<=-kappa/2,
    a.n>=1-r_cap/rho_*>=15/16>1/2.                    (54)

Thus this complete cap lies a fixed distance inside illumination.
Its source is governed by the ACTUAL formula

    w_+=exp(iK d.Y_+)[2i d.n+O_kappa(K^(-1))].          (55)

We prove a uniform real-phase cap Gram, rather than only a norm lower
bound. Let theta_a be the normal angle with n(theta_a)=a. Choose
0<v_0<=min(kappa/16,(1/2)sqrt(r_cap/rho^*),pi/8), and a fixed smooth
0<=chi_0<=1 supported in (-1,1), with positive integral. Put

    chi_a(theta)=chi_0((theta-theta_a)/v_0)

in the local normal-angle chart. By (16) its support is contained in
the cap, since rho^*(1-cos(v_0))<=rho^*v_0^2/2<=r_cap/8. Moreover

    integral chi_a ds_Y>=L_chi,
    L_chi=rho_*v_0 integral_(-1)^1 chi_0(v)dv>0.         (56)

Define the unweighted real matrix B_a=integral chi_a W_+W_+^T ds_Y.
The trace from (54),(55) satisfies

    tr B_a>=kappa^2 L_chi-C_kappa K^(-1)
             >=kappa^2 L_chi/2                         (57)

at a threshold independent of a. The complete outer length is uniformly
bounded, so the O(K^(-1)) current error gives the displayed integrated
error.

To bound chi(B_a), use arclength ell on this cap. Its leading
complex-square integral is

    integral A_a(ell)exp(2iK f_a(ell))dell,
    A_a=-4chi_a(d.n)^2, f_a=d.Y_+.

All amplitudes have uniformly bounded supremum and first-derivative
L1 norms. This follows from fixed v_0, the finite uniform geometric
jets, and rho_*<=rho<=rho^*. The phase has

    f_a''=-rho_(K,+)^(-1)d.n>=kappa/(2rho^*)>0.          (58)

Here Y_ell=T and T_ell=-n/rho, so (58) is an exact arclength identity.
It does not require f_a' to be nonzero and expressly includes a=-d.

For clarity a direct uniform oscillatory bound follows from (58).
Put lambda_K=K^(-1/2). The set |f_a'|<=lambda_K has length at most
2lambda_K/(kappa/(2rho^*)), since f_a' is strictly increasing. Its
integral is O(lambda_K). On its at most two complementary intervals
integrate exp(2iK f_a) by parts using 1/(2iK f_a'). Endpoint and
amplitude-derivative terms are O((K lambda_K)^(-1)). The remaining
term is bounded by the same quantity because on each such interval

    integral f_a''/|f_a'|^2 dell
         <=2/lambda_K

by monotonicity and substitution y=f_a'. Hence the leading complex
square is O(K^(-1/2)), uniformly in a. The actual-current error in
(55) contributes O(K^(-1)). Increasing the threshold gives

    |chi(B_a)|<=kappa^2 L_chi/4,
    B_a>=b_cap I_2, b_cap=kappa^2 L_chi/8>0.            (59)

The last inequality follows from (9),(57). This is a real two-phase
estimate with the original phase, including its stationary case.

On this cap the weight is at least
exp(2tN(h_(K,+)(a)-r_cap)) and a.n>=1/2. Since 0<=chi_a<=1,
its positive contribution to Pi_+ is at least

    (b_cap/2)exp(2tN(h_(K,+)(a)-r_cap)) I_2.

The entire inner wall lies below h_(K,+)(a)-g by (15), and the entire
negative outer wall lies below h_(K,+)(a)-rho_* by (16). Both heights
are at most h_(K,+)(a)-4r_cap by (53). The norm bound (10) gives

    exp(-2tN(h_(K,+)(a)-r_cap))DeltaPi(tN,a)
        >=[b_cap/2-2M_0exp(-6tN r_cap)]I_2.            (60)

The bracket is at least b_cap/4 for all t>=t_0 once K exceeds a
single threshold. From (15), increase it further so that
h_(K,+)(a)>=1; also r_cap<=g/4=epsilon/16<1/2. The exponential
factor in (60) is then at least one. Therefore

    DeltaPi(tN,a)>=(b_cap/4)N^(-4)I_2,
       c<=-kappa, t in I.                              (61)

No e^(-CK) cap lower bound has been used at the N=K^(1/3) scale.

## 10. One uniform threshold and conclusion

The order of choices is now explicit. First fix epsilon, delta, k, d,
the two reference geometries, and the entire selected 459d sequence.
Choose their uniform geometric bounds, support gap g, angular kappa,
and fixed cutoff functions. These do not depend on I or a.

Next fix I and eta with its strict action margin, then D from (20),
then the finite source order M from (29) and its finite derivative
bounds. The fixed constants in (41) determine Z_* in (46). The cap
depth and cutoffs in §9 may equivalently be fixed with the initial
geometry; no later choice of a enters them. Finally take K_I to be
the maximum of the finitely many thresholds for (2)--(15), (19)--(24),
(30)--(40), (43)--(48), (49)--(52), and (54)--(61), and K_I>=1.
Each threshold was obtained from an explicit uniform estimate. There
is no collection of pointwise-direction thresholds or appeal to
compactness after a nonuniform estimate.

Define

    c_I=min(epsilon m_I/2, J_min Z_*/T,
                            g_(chi,T)/4, b_cap/4)>0.

Equations (47),(48) cover c>=kappa with fixed overlap
Z_*<=|z|<=2Z_*. Equation (52) covers |c|<=2kappa, overlapping the
forward region on kappa<=c<=2kappa. Equation (61) covers c<=-kappa,
overlapping the transverse region on -2kappa<=c<=-kappa. All of S^1
is covered, including all direction sequences depending on K. Thus

    DeltaPi(tN,a)>=c_I N^(-4)I_2

for every t in I, every a, and every selected K>=K_I. Multiplying by
the exact physical factor k^2 L proves (1) as an author proof candidate.

## 11. Dependency and evidence boundary

The proposed dependency graph is

    459d: fixed original physical sequence, finite jets, local Gram
      -> §§3,5,6,7,8,9;
    4a: exact actual Airy normalization, finite-order/log-strip source,
         algebraic GO remainder, Airy identities, action geometry
      -> §§4,5,6,7;
    16c7: complete sharp weighted upper norm, both paths,
           and exact same-sequence bounded-Z tightness
      -> §4 and, together with afc, §7;
    afc: strict scalar radius margin and physical bounded-Z consumer
      -> §7, equation (48);
    51d: complete-wall unweighted norm and actual illuminated GO
      -> §§8,9;
    all five accepted inputs + INTERNAL estimates (19)--(61)
      -> candidate (1), currently UNVERIFIED.

Fact_id 0cd40f0fda527b7d occurs in the accepted predecessor chains of
4a and 16c7; its small unspecified action rate is not used as a sharp
rate. No previous unverified outer-critical crossing, compact-weight
candidate, helper conclusion, or shadow-cap claim is a predecessor.

The accepted actual-source machinery in 4a and 51d already records the
precise planar ER06/ER09/DGS07 source definitions, normal convention,
fixed finite-order remainder exponents and their applicability. This
proof invokes those accepted inputs at the explicitly extracted scope
in §2; it adds no new external black-box theorem. The backward
oscillatory estimate is proved directly in §9. No fresh literature
claim, numerical certificate, or computation is used here.

The exact original multipliers appear in (35) and (55). Only scalar
endpoint HEIGHTS, never current phases, are factored out. The complete
signed matrix and all negative pieces are retained or bounded in
(20),(24),(33),(39),(44),(50),(60). The new growing-angle step is
(39)--(40), not the universally quantified canonical sign alone.

This closes the assigned argument at AUTHOR-PROOF level, subject to a
later whole-candidate gate selected by main. It does not establish a
fact-graph theorem until that gate accepts it. No fact_submit was called
this round, as expressly required by TASK.md.

There is no uniformity as t tends to zero or to t_c(r_+), no growing-t
or supercritical assertion, no assertion about every weight for a
single finite pair, and no equality of complete far fields. The fixed
original smooth-connected-obstacle uniqueness problem remains open.

The historical positive mechanism being reused is the preservation of
one actual response/geometry before later thresholds, with strict
margins carrying through complete source transfer. R009/R017 require
the original roots, two real phases, exact signed pressure and complete
source compensation. C093--C095 provides that architectural lesson at
its own reviewed scope; no three-dimensional mathematical theorem or
physical equal-data construction is imported here.
