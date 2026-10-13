# A1 continuation01: full signed spectral comparison of the actual source

Working author candidate only, not a verified fact; no native submission.
The old A1 body is preserved. The explicit current human quota override
and LIVE_STAGE.json have been read; the former wallclock stop is cancelled.

Fix the original strictly nested smooth pair and notation of A1/A2:
Omega=D_+ minus closure(D_-), u=U_-|Omega, p=exp(ik d.x),
Jz=p^2 conjugate(z), L=k^2-A for the complete Dirichlet Laplacian A.
Let (phi_j,lambda_j) be its entire real orthonormal eigenbasis and
write b_j=(phi_j,Ju), delta_j=lambda_j-k^2. All multiplicities remain.
The actual source is

    f=LJu=4ik p^2 conjugate((partial_d-ik)u)
      =-4ik p^2 conjugate((partial_d-ik)S_-q_-).

With N=||u||^2 and X=||partial_d u||^2, accepted 4cd51a75ed22d09d
gives the complete moments (their proofs are being reread):

    sum_j |b_j|^2=N,
    sum_j delta_j |b_j|^2=4k^2 N,
    sum_j delta_j^2 |b_j|^2=16k^2(X+k^2 N).

Here f_j=-delta_j b_j, with f_j=0 on the ENTIRE zero block.
The first new comparison retains the negative block explicitly.
Put E_-=sum_(delta<0) (-delta)|b|^2 and
K_-=sum_(delta<0) delta^2|b|^2. Then Cauchy--Schwarz on the
positive block gives the actual-source coefficient bound

    sum_(delta>0) |b_j|^2
      >= (4k^2 N+E_-)^2 / (16k^2(X+k^2 N)-K_-)
      >= k^2 N^2/(X+k^2 N) >= N/2.

This is an aggregate of the actual source-selected coefficients
|f_j|^2/delta_j^2; it is not an arbitrary-density or nonresonance input.
The full proof and exact Green comparison follow. The result gives a
positive spectral cost, but not the opposite sign needed to exclude N.

## 1. Complete setting and actual source

The assumptions are those of the fixed problem, restricted only to the
strictly nested case: k>0 and d in S^2 are fixed before an original
smooth CB pair with closure(D_-) compactly contained in D_+, equal
complete complex FF4, and the coefficient-one plane p. Both own
exteriors are connected. No shape, genus, simple-eigenvalue or
nonresonance condition is added. The shell Omega is nonempty, bounded
and smooth, with both complete walls retained. Write nu_- and nu_+
for the material-outward normals. The shell normal is -nu_- at the
inner wall and nu_+ at the outer wall.

Equality of the original fields in G_+ and the complete zero walls give
u=U_-|Omega in E=ker(A-k^2), nonzero. The accepted entrance, analytic
continuation, complete spectral decomposition and multiplier-domain
arguments are 4cd51a75ed22d09d, proof §§0--4. In this smooth shell the
eigenfunctions and u are smooth up to both walls. We use complex inner
products (v,w)=integral conjugate(v)w, linear in the second variable.

Write kappa=k^2, D=A-kappa, P_-,P_0,P_+ for the full spectral
projections on lambda<kappa, lambda=kappa, lambda>kappa, respectively.
Thus P_0=Pi; the earlier delta_j=lambda_j-kappa has both signs.
The symbol kappa here is a scalar and is not a wall defect.

Put T_d=partial_d-ik, Jv=p^2 conjugate(v), z=Ju, e=z-u, and f=Le.
Direct product differentiation, including conjugation of ik, gives

    f=Lz=4ik p^2 conjugate(T_d u),
    q=partial_nu- U_-, r=partial_nu+ U_-,
    u=p-S_-q,
    f=-4ik p^2 conjugate(T_d S_-q),
    r=ik(d.nu_+)p-partial_nu+ S_-q.                     (1.1)

Here S_- uses the free outgoing Phi_k with L Phi_k=-delta_0. These
are the accepted ACTUAL own-exterior identities of edce6d1507222d53
§2, not a freely prescribed density. The entire actual source is used
in every coefficient below.

For later clarity, both actual defect conormals are

    eta_-=p^2 conjugate(q)-q,
    eta_+=p^2 conjugate(r)-r.                            (1.2)

No point or critical zero of either density is removed.

## 2. Full moments and a quantitative coefficient bound

Let N=||u||^2 and X=||partial_d u||^2. Coordinate multiplication
preserves the Dirichlet operator domain, and
L((d.x)u)=2 partial_d u. Pairing with every element of E gives

    Pi partial_d u=0, (u,partial_d u)=0,
    ||grad u||^2=kappa N, 0<=X<kappa N.                  (2.1)

The strict last inequality deserves its domain check. Equality would
make grad_(d-perp)u=0. The zero extension belongs to H^1(R^3) with
compact support and has the same vanishing transverse weak gradients.
Its slices are constant on each transverse plane, hence zero by L^2
integrability. This would give u=0. No additional geometry is used.

Because J is an isometry and (2.1) kills the derivative cross term,

    ||z||^2=N,
    (z,f)=-4kappa N,
    ||f||^2=16kappa(X+kappa N).                         (2.2)

For example L(p^2 conjugate(u))=p^2(4ik partial_d conjugate(u)
-4kappa conjugate(u)); the inner derivative pairing is zero, which
gives the middle formula. Also ||T_d u||^2=X+kappa N.

Expand z in the complete REAL orthonormal eigenbasis phi_j. With
b_j=(phi_j,z) and f_j=(phi_j,f), f_j=-delta_j b_j. In particular
f_j=0 for every resonant index, but b_j need not vanish there. Parseval
and (2.2) yield

    sum |b_j|^2=N,
    sum delta_j |b_j|^2=4kappa N,
    sum delta_j^2 |b_j|^2=16kappa(X+kappa N).            (2.3)

The first-moment series is absolutely convergent by Cauchy--Schwarz
from the zeroth and second moments. This is not a pointwise
eigenfunction-kernel expansion.

Retain separately

    M_s=||P_s z||^2 (s=-,0,+),
    E_-=sum_(delta<0) (-delta)|b|^2,
    K_-=sum_(delta<0) delta^2|b|^2.

There are only finitely many negative indices; their values and all
zero multiplicities are kept. The positive first and second moments
are exactly

    E_+=4kappa N+E_-,
    K_+=16kappa(X+kappa N)-K_-.                         (2.4)

Since E_+>0, K_+>0. Cauchy--Schwarz on that entire positive block gives

    M_+ >= (4kappa N+E_-)^2 /
                   [16kappa(X+kappa N)-K_-]
        >= kappa N^2/(X+kappa N) > N/2.                (2.5)

In particular M_-+M_0 <= NX/(X+kappa N)<N/2. The negative terms
strengthen (2.5); they were not set to zero to obtain it. No equality
or geometry-uniform strict improvement above 1/2 is asserted.

The specific ACTUAL-source coefficients controlled by (2.5) are

    M_+=16kappa sum_(lambda_j>kappa)
       |(phi_j,p^2 conjugate(-T_d S_-q))|^2
                       /(lambda_j-kappa)^2.           (2.6)

Likewise E_- and K_- in (2.5) are computed from the same f_j by
sum_(delta<0)|f_j|^2/(-delta_j) and sum_(delta<0)|f_j|^2.
Thus this is a bound on a specified coefficient aggregate of the
original source, not a definition of source distance or a claim for
an arbitrary forcing. At least one positive-block coefficient is
nonzero, but no particular eigenfunction index is claimed nonzero.

The entire resonant defect also remains:

    P_0 e=P_0 Ju-u,
    ||P_0 e|| >= ||u||-||P_0 Ju||
              >= (1-1/sqrt(2))sqrt(N)>0.               (2.7)

It can be annihilated by a tested pairing with f; it is never removed
from the reconstructed field or its wall conormals.

## 3. A positive real resolvent comparison with no spectral-gap loss

For every epsilon>0, a mathematical regularization parameter of units
of an eigenvalue, define the FULL resolvent test

    y_epsilon=(D-i epsilon)^(-1)f,
    W_epsilon=Re(y_epsilon,f)
       =sum_j delta_j |f_j|^2/(delta_j^2+epsilon^2)
       =sum_j delta_j^3 |b_j|^2/(delta_j^2+epsilon^2).
                                                               (3.1)

This is a spectral test on the existing fixed-k shell, not a new
physical incident frequency or measurement. The entire zero block is
included in the inverse; its source coefficient is exactly zero.
Every negative contribution in the last sum is negative and retained.
The full inverse exists for epsilon>0 by self-adjointness of A; no
assumption on the real resonant spectrum is introduced.

Here is an explicit positive bound for all epsilon:

    W_epsilon >= 3 kappa^3 N/(kappa^2+epsilon^2)>0.      (3.2)

Proof. Let g_epsilon(t)=t^3/(t^2+epsilon^2) and
c_epsilon=kappa^2/(kappa^2+epsilon^2). Because A is nonnegative,
every delta_j>=-kappa. For -kappa<=t<=0,
t^2/(t^2+epsilon^2)<=c_epsilon, so multiplying by negative t gives
g_epsilon(t)>=c_epsilon t. The same inequality holds for t>=kappa,
where the inequality between the ratios is reversed but t is positive.
For 0<t<kappa retain g_epsilon(t)>=0. Therefore, using (2.3),

    W_epsilon >= c_epsilon [4kappa N
                  -sum_(0<delta<kappa) delta_j |b_j|^2]
                 >= c_epsilon(4kappa N-kappa N).

This proves (3.2) while explicitly accounting for the negative block.
More generally any kappa<=a<4kappa gives

    W_epsilon >= a^2(4kappa-a)N/(a^2+epsilon^2),         (3.3)

by the same comparison with threshold a. This is optional sharpening,
not a new restriction on the geometry or its spectral gaps.

For small epsilon the exact first moment yields a complementary bound:

    |W_epsilon-4kappa N|
       <= (epsilon/2)(N-M_0).                          (3.4)

Indeed the difference is -epsilon^2 sum delta_j |b_j|^2/
(delta_j^2+epsilon^2), and |t|/(t^2+epsilon^2)<=1/(2epsilon).
The zero term vanishes exactly. Also

    ||y_epsilon||^2
       =sum_(delta!=0) delta_j^2 |b_j|^2/
                                  (delta_j^2+epsilon^2)
       <= N-M_0.                                      (3.5)

At epsilon=0 define y_0=D_Q^(-1)f=-QJu. The actual isolated
complement inverse exists; it is not replaced by a uniform gap.
Dominated convergence using sum |delta_j||b_j|^2<infinity gives

    W_0=Re(y_0,f)=4kappa N.                            (3.6)

Thus actual sources of the precise form (1.1) lie in a quantitatively
positive cone of the real resolvent at EVERY epsilon>=0, even though
that resolvent on arbitrary sources retains negative spectral values.
This sign is a source-cost sign; it is not an exclusion of the source.
