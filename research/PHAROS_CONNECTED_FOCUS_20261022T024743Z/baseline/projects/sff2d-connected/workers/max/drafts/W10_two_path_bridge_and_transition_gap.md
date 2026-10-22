# The two-path phase bound and the remaining glancing transfer gap

Status: author derivations and route diagnosis, **unverified**. The source
hypothesis below is explicitly NOT established for the coefficient-one
plane wave by the inspected Zayaev--Filippov statement. The cap implication
is proved here to determine exactly what is needed, not to promote that
source hypothesis into a fact. The companion W10 pressure draft gives a
separate actual-source result below the creeping scale.

The native fact 51d952a7eaff5c6e already gives the coarse cap bound
exp(-CK) and the complete pressure tail sigma>=AK. That accepted result
is the baseline. No verification slot is held or used by this worker.

## 1. A precise sufficient complex source estimate

Let B range over a FINITE fixed list of analytic strictly convex planar
bodies of positive curvature. On B solve the actual exterior Dirichlet
problem for exp(iK alpha.x), with unit alpha and K->infinity. Put

    w_(B,K,alpha)=K^(-1)partial_nu U_(B,K,alpha),
    N=K^(1/3), W=(Re w,Im w)^T.

For each alpha the open shadow wall is one arc between the two tangencies.
Orient its arclength s from one tangency, so 0<s<ell_alpha. Let x(s)
parametrize that arc and let c(s)>0 be its curvature. Define BOTH actions

    S_+(s)=integral_0^s c(u)^(2/3)du,
    S_-(s)=integral_s^(ell_alpha) c(u)^(2/3)du.              (1)

Both are positive away from glancing; their sum is constant in s. The
two optical phases are

    Phi_+(s)=alpha.x(0)+s,
    Phi_-(s)=alpha.x(ell_alpha)+ell_alpha-s.                (2)

Thus Phi_+'=1 and Phi_-'=-1, while Phi_++Phi_- is constant. The
fixed incident phases at the two tangencies in (2) must be retained.

Here is the source estimate whose consequences will be proved. For every
fixed margin d_0>0, uniformly in B,alpha and d_0<=s<=ell_alpha-d_0,
suppose the ACTUAL current has the expansion

    w(s)=K^(-p){a_+(K,alpha,s)
                  exp[iK Phi_+(s)+(-lambda+i mu)N S_+(s)]
              +a_-(K,alpha,s)
                  exp[iK Phi_-(s)+(-lambda+i mu)N S_-(s)]}
              +R_(K,alpha)(s),                           (SC)

where p>=0, lambda>0 and mu are fixed; the physical formal current has
p=1/3. Assume constants m,M>0 and a function eta_K->0 such that

    m<=|a_+|,|a_-|<=M, |partial_s a_+|+|partial_s a_-|<=M,
    |R(s)|<=eta_K K^(-p)
                   [exp(-lambda N S_+(s))+exp(-lambda N S_-(s))]. (3)

Constants may depend on d_0 and the finite reference list. Curvature and
its first derivative are uniformly bounded, with a positive curvature
lower bound, as follows from this fixed geometric scope. All omitted
modes, repeated turns and outgoing corrections belong to R. The statement
is an ADDITIVE error relative to the sum of two magnitudes. It is not an
error relative to their complex sum, and it does not require a separate
error relative to the weaker path. NO derivative of R is assumed.

This is intentionally an actual-source hypothesis: choosing the functions
in (SC) freely would not establish it for the scattering problem. Its
quantifiers make the missing plane-wave statement reviewable.

The formal coefficients and action convention in the primary audit are
consistent with

    lambda=sqrt(3)t_1/2^(4/3), mu=t_1/2^(4/3),
    Ai(-t_1)=0, t_1>0 the first positive Airy-zero modulus.

This is the outgoing zero z_1=t_1 exp(i pi/3), not a real Airy zero in
the outgoing phase. The audit traces it to BB72/BK74. Those formal
normalizations are not used as a rigorous proof of (SC), and the printed
ZF84 frequency-power and weight discrepancies are not silently repaired.

## 2. (SC) pays the smallest real-phase cap eigenvalue

For a unit spatial direction a define h_B(a)=max_boundary(B) a.x and
Gamma_B(a,r)={x:h_B(a)-a.x<=r}, with any fixed r>0. Under (SC), and
the usual actual illuminated current expansion, there are c_*,C_*,K_*>0
such that simultaneously for every alpha,a and every K>=K_*,

    integral_Gamma_B(a,r) W W^T ds >=c_* exp(-C_*K^(1/3))I_2. (4)

The proof supplies uniformity in both spatial direction and real phase.
It does not assume scalarity of the complete cap matrix.

### 2a. Select a controlled subarc, without discarding a physical path

Write rho_min,rho_max for uniform curvature-radius bounds. If theta_a is
the support normal angle, then

    h_B(a)-a.X(theta_a+u)
      <=rho_max(1-cos u)<=rho_max u^2/2.

Thus every cap contains an arc of fixed positive normal-angle length
and hence fixed positive arclength, uniformly in a. Work inside a fixed
smaller arclength interval I contained in that cap.

There are at most four marked points on the whole wall: the two
glancing points, the illuminated front stationary point of alpha.x,
and the unique shadow crossing S_+=S_-. The last is unique because

    partial_s(S_+-S_-)=2c(s)^(2/3)>=g_*>0.                 (5)

From I remove neighborhoods of these four points of radius less than
|I|/40. The remaining set has length at least 4|I|/5 and at most five
components. One component contains a subinterval J of length bounded
below by a fixed positive constant. Shrink it once more. J then stays
a uniform positive distance from all four marked points.

If J is illuminated, its illumination margin and |partial_s(alpha.x)|
are both uniformly positive. The actual illuminated expansion
w=2i(alpha.nu)exp(iK alpha.x)+O(K^(-1)), uniform in incidence, gives a
uniform positive Gram bound on a smooth cutoff inside J: its trace has
a positive lower bound and its chi integral is O(K^(-1)) by one
integration by parts. This is stronger than (4).

Otherwise J lies in shadow, a fixed distance from the two tangencies.
By (5) and the distance from the crossing, one of S_+,S_- is smaller
throughout J by at least a fixed gamma>0. Denote that action by S and
the other by S_other. The weak-path contribution is kept in the exact
formula (SC), but now has a QUANTIFIED ratio O(exp(-lambda gamma N))
to the larger path. This is a conclusion on this selected subarc, not
a one-path replacement of the source theorem.

### 2b. Shrink only enough to keep the attenuation comparable

Choose the midpoint s_* of J, a fixed nonnegative smooth cutoff chi
supported in (-1,1) with positive integral, and set chi_K(s)=chi(N(s-s_*)).
For large K its support is in J. Since |S'| is bounded,

    exp(-lambda N S(s)) is comparable to exp(-lambda N S(s_*))

throughout that support, with constants independent of K,alpha,a. Let

    w_0(s)=K^(-p)a(s)exp[-lambda N S(s)]
                       exp[iK Phi(s)+i mu N S(s)]

be the selected dominant term. Its cutoff Gram G_0 has trace T_0 with

    c K^(-2p)N^(-1)exp[-2lambda N S(s_*)]
       <=T_0<=C K^(-2p)N^(-1)exp[-2lambda N S(s_*)].       (6)

For chi(G_0), use the phase 2K Phi+2mu N S. Its first derivative has
modulus at least K for K large, and its second derivative is O(N).
The amplitude chi_K K^(-2p)a^2 exp(-2lambda N S) has integral of its
absolute first derivative at most C K^(-2p)exp(-2lambda N S(s_*)).
This uses the C^1 bound for a and the cutoff derivative O(N).
Integration by parts, with zero endpoint terms, gives

    |chi(G_0)|<=C K^(-2p-1)exp[-2lambda N S(s_*)]
                  <=C(N/K)T_0=o(T_0).                    (7)

Consequently lambda_min(G_0)>=T_0/3 for large K.

On this same support (SC),(3) and action separation give

    |w-w_0|<=epsilon_K|w_0|,
    epsilon_K<=C[eta_K+exp(-lambda gamma N)]->0.           (8)

For the real vectors W,W_0,

    ||WW^T-W_0W_0^T||<=2|w_0||w-w_0|+|w-w_0|^2.

Integrating proves a Gram error at most (2epsilon_K+epsilon_K^2)T_0.
For K large it is less than T_0/12, so the actual cutoff Gram is at
least T_0 I_2/4. No derivative of the actual error in (8) has been used.

The total actions are bounded above uniformly over the finite reference
list and incidence. Equation (6), absorbing the polynomial factor into
exp(-C_*N), proves (4). The complete cap Gram dominates the cutoff Gram
because its omitted integrand is positive semidefinite.

### 2c. Scope of this conclusion

This argument removes three apparent extra requirements from a sharp cap
bound: a weak-path-relative remainder, a relative estimate after complex
cancellation, and differentiated exponential remainders. None is needed
if (SC) with the uniform additive error (3) is available. The geometry
of two strictly monotone complementary actions supplies a usable subarc.

It does not remove the need for the ACTUAL normalized complex expansion,
nonzero excitation coefficients, or its incidence-uniform constants.
Those are precisely the source conditions in (SC). A source upper bound
alone supplies none of them.

## 3. The corresponding complete signed-pressure tail

Take two fixed reference bodies and compact positive scales, rotations
and bounded translations, with a fixed support gap delta_*>0. Scale both
by L, keep the original physical k,d, and set K=kL, sigma=L tau.
The exact transformation of w is multiplication by the incident phase
and pullback to a reference body at frequency sK and direction R^(-1)d.
It is a real orthogonal rotation of W. Thus the conditional cap estimate
(4) is uniform over these transformations. No shape-family assertion is
needed. The actual whole-wall bound integral|w|^2<=M is already covered
by the physical source estimate in accepted fact 51d952a7eaff5c6e.

Choose r=min(delta_*/4,rho_min/16). The outer cap of depth r has
a.nu>1/2; every outer point with a.nu<=0 has height at most h_+-4r;
every inner point also has height at most h_+-4r. Keeping the cap and
bounding the negative outer and all subtracted inner terms in absolute
quadratic-form value yields

    DeltaP/(k^2L)
      >=[(c_*/2)exp(2sigma(h_+-r)-C_*N)
                         -2M exp(2sigma(h_+-4r))]I_2.     (9)

This includes the signed normal factor and both independently solved
complete sources. Exact zero rows are not used in (9).

For example, choosing

    A=[C_*+1+max(0,log(8M/c_*))]/(6r)

gives, for sigma>=A K^(1/3) and K large,

    DeltaP >=(c_*/4)k^2L
                   exp(2sigma(h_+-r)-C_*K^(1/3))I_2>0.   (10)

In physical units this is tau>=A k^(1/3)L^(-2/3). It is CONDITIONAL
on (SC). The unconditional accepted tail still starts at sigma>=AK,
or tau>=Ak; its quantifiers have not been altered.

Equation (10) alone cannot fix a negative middle interval. Its value is
to locate a sufficient endpoint for a complete bridge, once the actual
source condition has been proved.

## 4. Why global phase averaging is unsafe even with two good paths

From (2), the sum Phi_++Phi_- is constant on the entire shadow arc.
In the exact algebra

    |w_++w_-|^2=|w_+|^2+|w_-|^2+2Re(w_+ conjugate(w_-)),
    (w_++w_-)^2=w_+^2+w_-^2+2w_+w_-,                    (11)

the trace interference has leading phase derivative 2K, while the last
term in chi has NO leading s-oscillation. Furthermore S_++S_- is
constant, so its first creeping phase is also constant. Comparable-path
interference therefore can survive in chi after the trace interference
averages away. It is incorrect to infer that every weighted cap or the
complete pressure becomes scalar merely because the current oscillates.

The proof of (4) avoids this mistake by keeping a subarc where one path
is exponentially stronger and proving a lower bound for both real phases
there. The remainder of the cap only increases its Gram. The same argument
cannot simply be applied to the complete SIGNED pressure: discarding a
boundary arc is not monotone when a.nu changes sign, nor when an inner
boundary is subtracted. W6's order-one phase anisotropy at sigma~K, and
the exact translation multiplier exp(2ik d.v), remain relevant outside
the scope where (9) already controls them.

## 5. A second source gap at the exact creeping transition

The source-distance issue is not the only unpaid step in an all-weight
bridge. The inspected ZF84 theorem excludes a glancing strip of size
K^(-1/3+b) for a fixed positive b (its notation uses epsilon/2).
DGS07's quoted shadow upper theorem has the same kind of power-loss
transition exclusion. The local Airy theorem gives an all-order ALGEBRAIC
error, including derivatives. At sigma=tN, t>0 fixed, its transition
strip may carry a weight exp(Ct K^b). Therefore these statements do not,
by themselves, justify integrating the Airy profile over the entire
weighted shadow or passing from a compact u chart to u=infinity.

Here is an explicit test of this logical inference. It is a construction
of possible ERRORS consistent with those estimates, not an actual source
or a counterexample to S_W. Work near a glancing point of a fixed circle,
with shadow angular coordinate v and tangent abscissa x(v)=sin v.
Let N=K^(1/3), L_K=(log K)^2, v_K=L_K/N, and fix t>0 and 0<a<t.
Define the analytic periodic envelope

    R_K(v)=exp(-a L_K)
                  exp[-N^2(1-cos(v-v_K))].                (12)

For every fixed integers m,M>=0,

    sup_v |partial_v^m R_K(v)|=O(K^(-M)).                  (13)

Indeed the derivatives have at most fixed polynomial growth in N, while
exp(-a(log K)^2) is smaller than every power of K. A crude global
derivative bound C_m N^(2m)exp(-a L_K) already suffices.
On a fixed complex angular strip R_K has modulus at most
exp(CN^2), which also fits the coarser exp(CK) analytic growth used by
the accepted cap theorem.

For every fixed b>0, on the shadow outside both glancing neighborhoods
of size C K^(-1/3+b), the Gaussian in (12) is at most
exp[-cN^2 dist(v,v_K)^2]. Since Nv_K=(log K)^2=o(K^b),
this is smaller than C N^(-1)exp(-c_0 N ell(v)) for any fixed c_0>0
and all large K; away from the top the decay is exp(-cN^2).
Thus adding (12) to an envelope does not violate any fixed-order
algebraic current expansion, or an exponential shadow upper statement
whose range has any fixed positive power-loss glancing exclusion.

Nevertheless, on v in [v_K,v_K+1/N], the spatial pressure weight at
sigma=tN obeys

    exp(2tN sin v)>=c exp(2t L_K),
    |R_K(v)|^2>=c exp(-2a L_K),
    d.nu=sin v>=c L_K/N.

Here N sin v_K=L_K+o(1). Hence the pressure trace made from this error
alone on that small interval is at least

    c L_K N^(-2)exp[2(t-a)L_K].                            (14)

It is much larger than the N^(-4) forward-glancing signal. Multiplying
R_K by the original incident phase exp(iKx(v)) does not change (14),
and preserves the coarse analytic growth bound. Thus all those cited
estimates can hold while the desired weighted error is large.

This does NOT establish that the physical error behaves this way; the
actual exterior PDE could exclude (12). It establishes precisely that
the presently quoted error estimates do not exclude it. Exact zero-row
conditions are not claimed for this artificial envelope. This example
tests the proposed source-error implication only.

## 6. The revised feasible bridge and its exact unpaid steps

The companion actual-pressure theorem proves, in every bounded forward
cone |a.e|<=Z/sigma, positivity on a fixed-family growing band

    S_*<=sigma<=K^(1/3-eta), eta>0.

It uses the real complete source and the controlled geometry rates;
on the transition strip its weight is bounded because b<eta. Its full
source proof is exactly why it does not claim sigma=tK^(1/3).

There are now two sharply different source obligations:

1. For a sharp cap tail, (SC) only needs a FIXED glancing margin. Its
   additive magnitude-relative remainder, nonzero coefficients and fixed
   incidence-uniform constants suffice by Sections1-3. Neither source
   derivatives of the error nor a weak-path-relative estimate is needed.
2. For the middle pressure comparison, one needs a weighted transition
   estimate that rules out (12). One sufficient form would combine the
   Airy expansion through v<=C log K/N with a quantitatively matched
   exponentially controlled complete-current expansion starting at that
   logarithmic margin, with compatible errors. Alternatively, a direct
   weighted L^2 error estimate at sigma=tN would pay precisely what is
   needed. The printed fixed-power glancing exclusion does not supply
   either statement by itself.

Even these source estimates do not prove the signed comparison. At the
Airy scale the normal factor changes sign across a forward tangency.
Writing v=N times shadow angular distance and a=d+z e/N+O(N^(-2)),
the candidate limiting trace on a body of glancing radius r contains

    r integral_R exp(2trv)
       [(v+z)exp(2trz)|A_top(v)|^2
                    +(v-z)exp(-2trz)|A_bottom(v)|^2]dv,   (15)

where A_top,A_bottom are the actual leading glancing profiles supplied
by the fixed-body Airy theorem. This expression is meaningful only where
the integral converges, and deriving it for the complete current still
requires obligation2. The outer-minus-inner value of (15), not the
positive local Gram from W9, must have the required sign. If a deep-shadow
action maximum replaces the glancing maximum, BOTH weighted paths and
the cross term in (11) must enter that comparison. No sign of (15) or of
all weighted action maxima has been proved in this note.

This is a narrower feasible bridge than asking for a generic two-point
phase determinant: the phase part of the sharp cap implication is paid
by the explicit proof above, while the normalized physical source,
logarithmic transition control, and signed action/Airy comparison remain
unpaid. The primary audits continue to be positive full source inputs;
their missing normalized plane-wave remainder and glancing scope are
not erased or upgraded.

During this round W9's exact joint balance theorem was accepted as
fact_id 459d8bd60c5aab79; its authoritative statement was fetched. It now
supplies an actual exact-balanced family for the companion growing-band
candidate. This note's source implication and transition-error diagnosis
remain unverified author results. The auxiliary separator S_W and the
original fixed-single-plane-wave uniqueness problem remain open. No
auxiliary progress here establishes equality of complete far fields or
gives a physical counterexample to the original problem.
