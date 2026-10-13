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
gives the complete moments (its proof §§0--4 have now been reread):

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

## 4. Complete A2 Green commutator as a finite matrix on the whole E

Let G_-(x,y) be the outgoing inner-exterior Dirichlet Green kernel,
LG_-=-delta, symmetric in x,y, and put H=Re G_-. Its existence,
complete-wall jump and fixed-domain outgoing inverse are supplied by
ccec61f8b1a236b2 §§1--2,6. For compact smooth surface or L^2 volume
sources the potential pairings are justified by that weak inverse and
smooth approximation. No positive sign of H is assumed.

For ANY v in the complete shell eigenspace E, put

    z_v=Jv, f_v=Lz_v,
    r_v=partial_nu+ v, tau_v=p^2 conjugate(r_v),
    V_v=G_-*(1_Omega f_v), Z_v=G_-*(tau_v delta_Gamma+).

Zero extension into G_+ within the ambient G_- gives

    L(1_Omega z_v)=1_Omega f_v-tau_v delta_Gamma+,
    1_Omega z_v=Z_v-V_v.                               (4.1)

The first equality includes the entire outer conormal. No inner delta
occurs inside the open ambient G_-, where the inner Dirichlet trace
is imposed. Outgoing uniqueness gives the second equality. Extending
v itself shows G_-*(r_v delta_Gamma+)=1_Omega v. Consequently the
actual A2 surface potential with eta_+ is

    W_v=Z_v-1_Omega v,
    V_v-W_v=-1_Omega(Jv-v).                            (4.2)

The omitted-from-the-ambient-distribution inner conormal is not zero:
the full inner conormal of W_v-V_v is p^2 conjugate(partial_nu- v)
-partial_nu- v. Equation (4.2) retains it as an inner boundary flux.

Let phi_1,...,phi_m now denote ALL eigenfunctions with lambda=kappa.
This finite indexing is separate from the complete j indexing above.
Define f_n=L(p^2 phi_n), tau_n=p^2 partial_nu+ phi_n, and V_n,Z_n
as above. Define the complex matrices

    mathbb V_mn=(V_m,f_n)_Omega,
    mathbb C_mn=(Z_m,f_n)_Omega.

Since z_m=p^2 phi_m and Pi partial_d phi_n=0,

    (z_m,f_n)=4ik(phi_m,partial_d phi_n)-4kappa delta_mn
             =-4kappa delta_mn.

Testing (4.1) now gives the WHOLE-multiplicity matrix identity

    mathbb V-mathbb C=4kappa I_m.                      (4.3)

This is a complex identity, hence also an identity of Hermitian parts.
No physical-source selection was used in deriving (4.3): it holds on
every vector in E. For the actual u=sum a_n phi_n the potential
coefficients are c_n=conjugate(a_n), so

    (V_u,f_u)-(W_u,f_u)=c^*(mathbb V-mathbb C)c
                       =4kappa ||u||^2.               (4.4)

Here (u,f_u)=0 was used to replace Z_u by W_u in the pairing, not in
the field. The same distinction preserves (2.7).

To see every signed spectral block in this finite matrix, set

    B_jn=(phi_j,p^2 phi_n)

with j over the entire real eigenbasis. Then z_u has coefficients
b=Bc and

    B^*B=I_m,
    B^*diag(delta_j)B=4kappa I_m,
    B^*diag(delta_j^2)B=16kappa(K_d+kappa I_m),          (4.5)

where (K_d)_mn=(partial_d phi_m,partial_d phi_n), a real symmetric
matrix. These identities follow from (2.3) by polarization or the
displayed mixed computation. All matrix series converge: each column
belongs to the operator domain, and Cauchy--Schwarz controls cross
entries. The middle identity explicitly means positive block MINUS
negative block equals 4kappa I_m; the zero rows remain in B^*B.

The Hermitian matrix in (3.1) is

    B^*diag(delta_j^3/(delta_j^2+epsilon^2))B
      >= [3kappa^3/(kappa^2+epsilon^2)] I_m.             (4.6)

At epsilon=0 it is exactly (4.3), with the zero rows interpreted as
zero and the full resonant reconstruction handled by (2.7).

For comparison with the ACTUAL final A2 formula, let mathsf S be the
G_- single-layer trace on the entire Gamma_+. From the zero extension
of every v in E, mathsf S r_v=0. Green with Z_m and z_n gives

    mathbb C_mn=(mathsf S tau_m,tau_n)_Gamma+ .         (4.7)

There is no inner boundary term because both Dirichlet traces are
zero, and all outer terms involving z_n itself are zero. In particular
(mathsf S tau_m,r_v)=0 for every resonant v by the same Green test.
This proves the replacement of eta_+ by tau_u in (4.7), rather than
assuming the modulated boundary density has no resonant correction.

Reciprocity and reality of the real basis imply that the Hermitian
part of mathbb C has entries

    integral_Gamma+ integral_Gamma+ H(x,z)
       [exp(2ik d.(z-x))-1] r_m(x) r_n(z) dS_z dS_x.    (4.8)

Indeed the Hermitian part of the outgoing kernel is H. The unmodulated
term is zero because H r_n=0. The latter follows from BOTH outgoing
kernel equations and their conjugates, or directly for the real
eigenfunction densities r_n. All singular pairings are the same
complete-wall weak pairings in (4.7); the multiplier difference also
regularizes the diagonal as in A2.

Evaluating (4.8) on the ACTUAL c=conjugate(a), put
t=d.(z-x) and B_r(x,z)=r(x)conjugate(r(z)). It becomes exactly

    Re(W_u,f_u)=integral integral H(x,z)
       [(cos(2kt)-1)Re B_r-sin(2kt)Im B_r].             (4.9)

The sine product is retained. Both its factors change sign under
x,z exchange, so it contributes symmetrically. Thus A2's final real
commutator, including its normal-phase term, is included in (4.3).
It is not an independent negative remainder after the spectral work.

There is also a direct all-block cancellation check. If w is the
common outer trace of V_u and W_u, and h=QJu, Green gives, for every
nonresonant j,

    (phi_j,W_u)=- (partial_nu+ phi_j,w)_Gamma+ /delta_j.

With w_j=(phi_j,W_u), the convergent scalar series satisfy

    (W_u,f)=sum_(delta!=0) conjugate(w_j) f_j,
    (V_u,f)=sum_(delta!=0) conjugate(w_j) f_j
                         +sum_(delta!=0)|f_j|^2/delta_j.       (4.10)

The conormal signs follow from the second Green identity with outward
shell normal; the inner trace of W_u is zero. Each series of products
converges absolutely by L^2 Cauchy--Schwarz; the last series is (2.3).
Every contribution of the actual outgoing boundary response cancels
in the difference, while the negative and positive spectral pieces
of that last sum remain. The full zero-block field difference is
-P_0 e and has the nonzero cost (2.7), but f annihilates it exactly.

## 5. Recovered A1 source remainder and what these tests cannot separate

Let T_p=Qp, C_p=||T_p||^2>0 as in the preserved A1 proof. Positivity
follows since p has nonzero complete trace and therefore cannot be an
element of H_0^1(Omega). The actual modulation source satisfies the
additional checked plane moment

    (p,f)=4ik integral_Omega partial_d(p conjugate(u))=0,
    (T_p,f)=0.                                        (5.1)

The first integration is legitimate for the zero-trace smooth u, and
the second uses Pi f=0. This is an identity on every v in E, not a
new way to identify which v is the coefficient-one physical field.
In complete spectral notation it reads

    sum_(delta!=0) conjugate((phi_j,p)) f_j=0.          (5.2)

It must not be confused with the generally different bilinear plane
moment integral p f. In particular (5.1) is a +d free-space far-field
coefficient, whereas the A1 backward test uses -d.

Here is the recovered exact source remainder with its signs checked.
For any smooth g on closure(Omega) with integral v g=0 for all v in E,
let z_g=L_Q^(-1)g, eta_g=Phi_k*(1_Omega g), and let h_g be the
outgoing homogeneous field on the complete G_- with trace eta_g on
Gamma_-. Set v_g=eta_g-h_g. With nu_± material-outward,

    eta_g=-1_Omega z_g+S_+(partial_nu+ z_g)
                           -S_-(partial_nu- z_g),
    F_eta_g(-d)=integral_Omega p g,
    integral_Gamma+ eta_g r
       =integral_Gamma- eta_g q=integral_Omega p g,
    F_h_g(-d)=integral_Omega p g,
    F_v_g(-d)=0.                                      (5.3)

For the first identity, zero extension has
L(1_Omega z_g)=1_Omega g-(partial_nu+ z_g)delta_Gamma+
+(partial_nu- z_g)delta_Gamma-. Apply the free outgoing inverse with
L Phi_k=-delta. For the two pairings use the ACTUAL equations
S_+r=p in D_+ and S_-q=p-u in G_-, retaining both integrals; compatibility
gives integral u g=0. Reciprocity of the original-plane Dirichlet
solution gives F_h_g(-d)=integral_Gamma- eta_g q. Equivalently, the
far field of the inner Dirichlet Green potential is integral U_- g,
which is zero by compatibility. These establish (5.3) without a
pointwise spectral differentiation. Smooth forcing and the smooth
shell justify the conormal; Sobolev approximation gives the same
pairings for the potentials.

This class includes g=conjugate(T_p), g=f_v for every v in E,
g=y_epsilon, and their finite linear combinations. For y_epsilon,
its entire zero spectral block is zero, so compatibility follows;
elliptic regularity makes it smooth in the present shell. It also
includes their complex conjugates because E is conjugation invariant.
Consequently adding the new positive-resolvent test to the recovered
A1 annihilator does not leave an unpaid original-p channel: whenever
its free-space moment is nonzero, the original inner-wall correction
has exactly the same moment. Both conormals in (5.3) are required.

For the explicit A1 test g=conjugate(T_p) this value is C_p>0, just
as in the saved old proof. In this continuation no small correction
estimate replaces that exact value.

## 6. Exact mathematical gain and first unpaid physical arrow

The quantitative new comparisons in this draft are (2.5)--(2.6),
which localize more than half of the actual modulated field to the
positive D block with its negative-block strengthening, and the
all-epsilon real-resolvent positivity (3.2)--(3.5). They are derived
from the accepted complete moments, not counted as independent
physical information. The comparison (4.3)--(4.10) computes how the
entire final A2 commutator fits into the same complete eigenbasis.

It gives a checkable METHOD obstruction of a precise scope:
the Hermitian volume-minus-wall matrix is 4kappa times the identity
on the WHOLE E, and the same positive sign survives all regularizations
in (3.1). None of these tests distinguishes the original physical
coefficient vector from another nonzero vector of E. For the A1
compatible-volume-test class, the original-p moment is entirely paid
by the original-wall correction, also after adding these resolvent
tests. These facts rule out obtaining the desired opposite sign by
discarding a spectral block, by treating the whole wall commutator as
an independent error, or by assuming the correction is small.

This is not an impossibility theorem for all other tests or inequalities.
The first unpaid physical arrow is a further relation using the FULL
unit-plane source selection u=p-S_-q and its complete continuation,
which controls something not already identically (4.3) on E and not
entirely compensated as in (5.3). In particular a claim that the exact
left side of (4.4) is nonpositive needs such a genuinely additional
physical input; the current real Green/eigenbasis comparison gives
the strictly positive value and cannot supply that claim.

No original pair is excluded here. General N, X, CB and SC uniqueness
are not proved. All continuation conclusions remain author candidates
until native acceptance, with no fact_submit performed by this role.

## 7. MAIN03 continuation: the nonlinear angular loads in their true H^-1 domain

This addendum responds to the new MAIN03 advice read at the natural
follow-up point. It uses E2's exposed §5/§10 construction as a lead and
checks the needed entrance below using accepted a47c11bc04d476f2,
statement 5 and proof §§9.1--9.3. It does not assume the nonlinear load
is L^2, and it does not identify the weighted C_p^A in MAIN03 with the
unweighted C_p of §5. The finite Gram result is advice, not a premise.

Put rho=|u| and alpha=Im(du/u) on {u!=0}. Assign the expressions below
their continuous or integrable zero values at u=0 as appropriate. For
any odd integer m with |m|>=3 let a_m=m^2-1 and define

    v_m=rho exp(im arg u),
    g_m=rho exp(im arg u)|alpha|^2,
    q_m=|q|exp(im arg q), r_m=|r|exp(im arg r).          (7.1)

There is no global choice of arg: these are single-valued integer
phase functions, with q_m=r_m=0 at zeros of their densities.

The degree-one map z->|z|exp(im arg z), extended by zero at z=0,
is Lipschitz with bounded first derivatives almost everywhere. Thus
v_m in H_0^1(Omega), its zero extension is compactly supported H^1,
and |grad v_m|<=C_m|grad u| almost everywhere. The accepted amplitude
measure has volume part rho|alpha|^2 dx, so g_m is L^1 on Omega.
The complete distributional identity is

    L(1_Omega v_m)=-a_m 1_Omega g_m
                        +q_m delta_Gamma- -r_m delta_Gamma+ .  (7.2)

Here is the scope check of (7.2). Off the zero set, the two polar PDEs
Delta rho+kappa rho=rho|alpha|^2 and
2 grad rho.alpha+rho div alpha=0 give Lv_m=-a_m g_m.
At a regular interior nodal sheet u=t A with A nonzero, odd m makes
v_m=t|A|exp(im arg A) on BOTH sides. Its first normal derivative has
no jump. At the two physical walls the inward derivatives are q and
-r; odd parity produces exactly q_m and -r_m in (7.2).

For completeness the exceptional-set removal is specific to this
bounded-gradient composition. Accepted a47 §9.2 gives locally
H^2-null exceptional interior zeros and zero amplitude-measure mass
there. Cover a compact part by balls with arbitrarily small sum of
squared radii and use a cutoff eta with integral|grad eta| bounded
by that sum. Applying the difference between the two sides of (7.2)
to a fixed test times eta bounds its derivative part by
C||grad v_m||_infinity integral|grad eta| plus a vanishing volume
term. Its measure part tends to zero because |g_m| is dominated by
the accepted amplitude measure and the regular wall/sheet parts
have already been accounted for. Compact exhaustion removes the
whole interior exceptional set.

At a wall-critical set grad u=0, smoothness makes |grad v_m| as
small as desired in a sufficiently small closed-shell neighborhood.
The finite smooth wall charts give cutoffs supported in neighborhoods
of volume tending to zero with integral|grad eta| uniformly bounded.
The derivative error is therefore arbitrarily small. Accepted a47
§9.3 supplies zero amplitude mass on the same wall-critical set.
This removes all remaining boundary distributions. It removes no
phase-curl charges: only the amplitude composition (7.1) is involved.

Because q_m,r_m are bounded on compact smooth walls, their surface
distributions are in H^-1 on a containing ball by the trace estimate.
Equation (7.2) therefore proves that the ZERO EXTENSION of g_m is
in H^-1, not merely that it acts on zero-trace tests within Omega.
In particular all free and inner-Dirichlet potentials below have
their usual H^1 weak interpretations. Inside Omega it also gives

    D v_m=a_m g_m,
    integral_Omega conjugate(v)g_m=0 for EVERY v in E.   (7.3)

The second equality follows by the symmetric weak Dirichlet form.
For smooth zero-trace v, distance cutoffs converge in H_0^1 and are
uniformly bounded with pointwise limit v. Dominated convergence
against the L^1 load shows that the dual pairing is exactly the
ordinary integral. No bound on ||g_m||_2 is needed or asserted.

Define the finite actual phase energy

    P=integral_(u!=0) rho^2|alpha|^2.

It obeys 0<P<kappa N. The identity
|grad u|^2=|grad rho|^2+rho^2|alpha|^2 holds almost everywhere and
integrates to kappa N. If P=0, u would have constant phase on a
nonempty fluid ball. The same real Helmholtz combination of U_-
would then vanish throughout its connected own exterior and conflict
with the coefficient-one plane at infinity. If P=kappa N, the zero
extension of rho would have zero gradient and compact support, hence
be zero. These arguments are specific to the actual nonzero u.

For c_j=(phi_j,v_m) and s_j=(phi_j,g_m), (7.3) gives
s_j=delta_j c_j/a_m, including s_j=0 on the ENTIRE resonant block.
The form-domain spectral expansion gives exactly

    sum |c_j|^2=N,
    sum delta_j |c_j|^2=a_m P,
    sum_(delta!=0) |s_j|^2/delta_j=P/a_m>0.             (7.4)

Indeed ||grad v_m||^2=||grad rho||^2+m^2 P. The first-moment series
converges absolutely because v_m is in H_0^1. The second moment
sum delta_j^2|c_j|^2 has NOT been asserted finite. Its use here would
wrongly promote the H^-1 source to L^2.

Let y_epsilon,m=(D-i epsilon)^(-1)g_m in H_0^1 and define
W_epsilon,m by the real dual pairing of y_epsilon,m with g_m,
with the same antilinear-first convention as before. Its convergent
spectral formula is

    W_epsilon,m=(1/a_m^2)
       sum delta_j^3|c_j|^2/(delta_j^2+epsilon^2),
    ||y_epsilon,m||^2<=N/a_m^2,
    |W_epsilon,m-P/a_m|
       <= epsilon(N-||P_0v_m||^2)/(2a_m^2).             (7.5)

This is a dual pairing, not an unsupported integral of an unbounded
H^1 function against an L^1 load. The coefficient multiplier
delta_j/(a_m(delta_j-i epsilon)) is bounded by 1/a_m, proving the
H_0^1 resolvent interpretation directly from v_m's form norm.
The same scalar comparison used in §3 retains every negative block
and gives

    W_epsilon,m >= [kappa^2/(kappa^2+epsilon^2)]
                          (a_m P-kappa N)/a_m^2.       (7.6)

Thus for every fixed m there is positive work whenever
0<epsilon<2a_m P/N. For every odd m satisfying the explicit actual
threshold a_m P>kappa N, (7.6) is positive for ALL epsilon>0.
Such integers exist because P>0. They are mathematical angular tests
of the same actual field; no physical illumination, shape or frequency
is changed. These estimates do not give a uniform infinite-family
Gram gap; in fact the unregularized work P/a_m tends to zero as
|m| tends to infinity.

The full original-source remainder is also explicit in this weak
domain. Applying the free outgoing inverse to (7.2) gives

    a_m eta_(g_m)=1_Omega v_m+S_-q_m-S_+r_m,
    eta_(g_m)=Phi_k*(1_Omega g_m).                      (7.7)

This identity both constructs the potential in H^1 locally and pays
all its conormals. Pairing the complete source with the original
forward plane gives the exact E2/MAIN03 residual

    B_m=integral_Gamma- conjugate(p)q_m
                    -integral_Gamma+ conjugate(p)r_m
       =a_m integral_Omega conjugate(p)g_m.            (7.8)

To place this SAME coefficient into the recovered A1 backward-source
test, use g=conjugate(g_m)=g_(-m). No conjugation of the outgoing
Green kernel is made. This load is still in the full compatible class
because E is conjugation invariant. If h_g is its outgoing inner-wall
correction, the actual identities are

    F_eta_g(-d)=integral_Gamma- eta_g q
              =integral_Gamma+ eta_g r
              =F_h_g(-d)=conjugate(B_m)/a_m,
    F_(eta_g-h_g)(-d)=0.                               (7.9)

There is no unproved Fubini limit here: for a compact smooth surface
and bounded actual q or r, its integral of |Phi_k(x-y)| is uniformly
bounded for y in the closed shell. Multiplying by |g_m(y)| and using
g_m in L^1 proves absolute integrability of the surface-volume
pairings. The identities S_-q=p-u and S_+r=p then give (7.9), using
the whole-eigenspace annihilation (7.3). The trace of eta_g is in
H^(1/2) by (7.7), so the inner outgoing correction and its original
plane reciprocity are legitimate.

Equations (7.5)--(7.9) are the precise bridge to MAIN03: nonlinear
actual-source tests admit a complete signed spectral comparison in
H^-1, but their finite Gram plane residual is still completely paid
when this particular Green test is made wall-compatible. Neither the
strict finite Gram inequality nor these positive spectral costs gives
an opposing bound on that residual. This is a scope-limited method
obstruction, not abandonment of the nonlinear-source route.
