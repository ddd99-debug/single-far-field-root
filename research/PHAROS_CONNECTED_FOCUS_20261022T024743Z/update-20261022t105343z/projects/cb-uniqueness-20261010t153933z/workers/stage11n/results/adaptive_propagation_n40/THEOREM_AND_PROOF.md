# Adaptive interior ball chains: an explicit certificate and its limit

stage11n, continuation N40. execution_backend: PHAROS.
**AUTHOR_UNVERIFIED. No fact_submit or verification gate is assigned.**

This is one bounded test of replacing R2B31's common-radius shell chain.
The new argument below constructs an adaptive chain, derives its complete
cost certificate, and proves a ceiling for the exponents produced by
containment-based three-ball chains. The ceiling concerns this proof
mechanism. It is not a lower bound for actual or optimal controls.

## 1. Fixed physical objects and the comparison being tested

Fix the prescribed real wavenumber k>0 and direction d in S^2, and keep
p(x)=exp(ik d.x) with coefficient one. A legal CB body is a nonempty
bounded open material with path-connected material, compact connected
smooth embedded one-sided complete boundary, and connected complete own
exterior. Fix legal bodies D and B, with closure(D) compactly contained
in B and connected shell B\closure(D). Set Gamma=boundary(D),
Sigma=boundary(B), G_D=R^3\closure(D), and let nu and N be the respective
material-outward normals. The actual fields are U=U_D=p+s_D and U_B=p+s_B,
with zero trace on their entire own walls and outgoing scattered fields.
The complete far-field convention is

    w(R omega)=exp(ikR) F_w(omega)/(4 pi R)+O(R^-2)

for every outgoing field w. No material, wall, mode, or source is removed.
For the actual-target comparison in (5)--(7), B is N39's independently
fixed real-analytic legal body and D belongs to its stated controlled
forward neighborhood. The adaptive propagation statement for an
independently admissible target does not require analytic walls.
Let q=partial_nu U, T=U|Sigma, and Q=partial_N U|Sigma.
Fix a nonempty chart disk P compactly contained in {q != 0} on Gamma.
The inner control is a smooth complex g compactly supported in P, with

    Mcal(g)=Im integral_Gamma conjugate(q) g = 0.                 (1)

Surface Sobolev norms use the complete area-orthonormal eigenbasis of
the Laplace--Beltrami operator, with squared weight (1+lambda_j)^t
for H^t. Complex-valued Hilbert spaces are regarded as real spaces,
with dual pairing Re <f,conjugate(lambda)>.
E_C^+ and E_C^- denote the
full outgoing and incoming exterior Dirichlet solution maps for a body C;
Lambda_C^+ and Lambda_C^- are their material-outward DtN maps. Incoming
means conjugate outgoing. The fixed exterior inverse and its conjugate
are used from accepted fact **710f3a7e2925744b**, at its fixed linear scope.

Choose a gap lower bound g_*>0 with dist(Gamma,Sigma)>=g_*.
Keep exactly the tangent-ball scale b and collar parameter a of N39:

    0 < b <= g_*/8,              0 < a <= b/6.                 (2)

Here b is also at most one sixteenth of the tubular reach of Sigma,
the paid real continuation width, and the fixed exterior margin, as in
N39. Write Psi(y,t)=y-tN(y). Its inward complete offsets Sigma_t bound
bodies B_t, and Omega_t=B_t\closure(D). Every offset used below lies in
this fixed tube. The normal-fiber ambient isotopy fixes D, so each B_t
is a legal CB body and each Omega_t is connected. Indeed, choose a
strictly increasing smooth map of a larger normal interval, equal to the
identity at its ends and sending 0 to t; act on each fiber by this map
and act identically outside the tube. This maps the complete original
body and shell to the offset body and shell, preserving their topology.

For a target trace z, its outgoing lift Z must extend as one homogeneous
Helmholtz field to the whole G_{B_{3a}}. Define the same complete collars
and target norm as R2B31:

    A_a=Psi(Sigma x (-a,5a/2)),
    C_a=Psi(Sigma x [-a/2,a/2]),       M_a=||Z||_{H^1(A_a)}.     (3)

On Sigma define the real flux functional

    ell(z)=Im { <Lambda_B^+ z,conjugate(T)>
                         + <Q,conjugate(z)> }.                (4)

Brackets extend the bilinear surface integral. Only targets with
ell(z)=0 are used. This is the negative of ell_* in accepted fact
**3079f11ab880c409**, with precisely the same kernel.

For the actual target, retain the full A36 correction:

    delta=Im(conjugate(Q) Lambda_B^- T),    Delta=||delta||_2,
    P_rad=k ||F_{E_B^+T}||_2^2/(16 pi^2),
    sigma_0=P_rad delta/Delta^2,
    z=-T-Q sigma_0,                       Z=E_B^+ z.           (5)

When T!=0 and Delta=0 this correction is unavailable, as accepted A36
shows. When T=0, use the zero target and zero control. The nontrivial
comparison concerns T!=0, Delta>0, and e=||z||_{H^{1/2}(Sigma)}>0.
A36 gives ell(z)=0. On G_B, exterior uniqueness gives the exact identity

    Z=U_B-U_D-E_B^+(Q sigma_0).                               (6)

In particular, E_B^+(-T)=U_B-U_D. The target has not been replaced by
-U_D on a collar, and its outward normal trace is the full Lambda_B^+z.

The estimate to be tested is N39's actual-target interpolation estimate

    M_a <= C_I(a) A^(1-theta(a)) e^theta(a),
    theta(a)=log(2b/(b+3a))/log 2,
    A=C_0 [ A_B+A_D+P_rad A_D^3/Delta^2 ],
    C_I(a)<=C_fixed(1+a^-3).                                 (7)

Here A_D and A_B are independently supplied bounds for the complete
actual original-plane H^1 fields on a fixed truncation, paid by their
own full weak exterior inverse and incident load. More explicitly,
N39 fixes a reference D_0 and a smooth ambient C^4 neighborhood of
radius t_0, supported away from Sigma. If M_0 is its full zero-wall
weak inverse norm and L_0 is the norm of the original load
v -> <(partial_R-Lambda_R^+)p,conjugate(v|S_R)>, its bound is

    A_D=4 M_0 L_0/[1-M_0(26+5k^2)t_0],
    M_0(26+5k^2)t_0<1,       A_B=M_B L_B.

The analogous full inverse and original-load norms M_B,L_B belong to
B's own exterior. These are forward response budgets, not control
inverse norms. The continuation atlas and widths are fixed as in N39
before varying the residual. The scalar
denominator remains displayed. Formula (7) and N39's analytic target
membership are retained AUTHOR_UNVERIFIED estimates being screened, not
promoted to accepted predecessors here. The negative comparison below
holds even granting them exactly as stated. The adaptive propagation
argument itself applies to every independently admissible target (3),(4)
and does not assume an inner preimage, a near-root family, or a scalar
safety bound.

## 2. Result of the bounded test

Fix an integer m>=2. There is a fixed integer n_0>=0, obtained from
finite ball chains described in section 4, independent of a in (2).
Define

    beta_0=2^(-n_0-1),
    alpha_*=log(6/5)/log 3,
    J=floor(log_2((b-a)/a)),
    q_f=2^J a/(b-a) in (1/2,1],
    alpha(q_step)=log(3/(4-3q_step))/log 3,
    beta_ad(a)=beta_0 alpha_*^J alpha(q_f),
    mu_ad(a)=beta_ad(a)^(-1)-1.                              (8)

The value q_f=1 means that no final nontrivial step is needed; its
factor alpha(1)=1 is retained in (8). The fixed-core coefficient beta_0
is a proved common lower certificate obtained by counting an explicit
upper bound of steps. The normal factors are exact. Formula (8) is
the resulting certified coefficient after that declared weakening,
not an optimum over other chains.

There are finite C_m(a) and a fixed positive output width

    tau(a)=a/256                                             (9)

such that every target (3),(4) has, for every 0<epsilon<1, a smooth
control satisfying (1) and

    ||E_D^+g-Z||_{X_{m,tau(a)}} <= epsilon M_a,
    ||g||_{H^{m+2}(Gamma)} <= C_m(a) epsilon^(-mu_ad(a)) M_a.  (10)

Here X_{m,tau} is the sum of the suprema of all ambient Cartesian
derivatives of order at most m on the entire C_a and the holomorphic
supremum on the complete complex tau-neighborhood of C_a. The complete
value trace in H^m(Sigma) and complete outgoing normal trace in
H^{m-1}(Sigma) are controlled by the same estimate with another fixed
factor. Every constant, path, cover, norm and width is fixed before
epsilon or e is decreased. Section 6 records the constant losses.

The adaptive exponent has a controlled positive lower certificate:

    beta_0 alpha_* [a/(b-a)]^p_ad <= beta_ad(a),
    p_ad=log(1/alpha_*)/log 2 > 1.                           (11)

Thus the coefficient beta (equivalently mu+1) has a power bound in a,
in place of the common-radius exponential bound in 1/a. This is not
a power bound on the full prefactor C_m(a). However,

    beta_ad(a) <= a/[2(b-a)] <= 3a/(5b)
                  < 1-theta(a).                             (12)

It fails the strict comparison required in TASK for every allowed a.

A separate geometric ceiling explains why merely optimizing the ball
ratios within this chain mechanism cannot reverse the outcome. Consider
any finite propagation chain of harmonic four-balls in the source-free
shell, obtained from the same corrected inner-wall seed by concentric
three-ball interpolation and containment of each next small ball in the
preceding middle ball. Include the initial weak-observation conversion,
whose exponent is at most 1/2. If its final small ball covers a point of
the complete Sigma_{2a}, its resulting product exponent beta_chain obeys

    beta_chain <= a/g_* < 1-theta(a).                        (13)

This ceiling allows varying all three radii, nonmonotone clearances,
detours, and off-surface final centers. It applies to finite covers by
such chains with the weakest exponent used for the whole-wall norm.
Section 8 specifies and proves its precise scope. It is a ceiling on
product certificates, not on all possible quantitative continuation
arguments or on the best actual control.

## 3. The actual incoming adjoint and the unchanged conversion loss

Put s=m+2,

    X=closure_{H^s(Gamma)} C_c^infty(P;C),
    X_0=ker(Mcal|X),   Y=H^{1/2}(Sigma_a;C)_R,
    K_a g=(E_D^+g)|Sigma_a.

The operator K_a:X_0->Y is bounded and compact: the complete exterior
Dirichlet bound followed by interior regularity across the positive gap
maps bounded controls into any fixed higher Sobolev space on Sigma_a.

For lambda in H^{-1/2}(Sigma_a;C), set L=||lambda||_{H^{-1/2}} and use
the full incoming exterior solution

    (Delta_x+k^2)v_lambda=-lambda delta_{Sigma_a},
    v_lambda|Gamma=0,
    [v_lambda]_{out-in}=0,
    [partial_{N_a}v_lambda]_{out-in}=-lambda.                 (14)

The source is bounded in the dual energy space by the trace theorem.
The fixed complete inverse in fact 710f3a7e2925744b therefore gives
||v_lambda||_{H^1(B_R\D)}<=C_v(a)L for a fixed truncation. Conjugation
gives the incoming version without a bounded-shell nonresonance premise.
The value continuity and derivative jump follow by testing the
distributional equation. Positive source separation and smooth
zero-boundary elliptic estimates on nested fixed neighborhoods of Gamma
give, for every fixed j,

    a_lambda=partial_nu v_lambda|Gamma,
    ||a_lambda||_{H^j(Gamma)}<=C_j(a)L.                       (15)

Green's identity for E_D^+g and conjugate(v_lambda), both outgoing,
split at the full source wall, gives

    [K_a g,lambda]_R=Re integral_Gamma g conjugate(a_lambda).

The bilinear infinity Wronskian vanishes, the fluid-outward inner
normal is -nu, and the jump in (14) supplies the complete source pairing.
Density extends this identity to the stated Sobolev spaces. Write
eta=||K_a'lambda||_{X_0'}; then eta<=C_K(a)L.

Fix nonnegative nonzero chi_0 in C_c^infty(P;R), set

    g_*=i q chi_0 / integral_Gamma |q|^2 chi_0,
    c=Re integral_Gamma g_* conjugate(a_lambda).

Then Mcal(g_*)=1, c is real, and |c|<=C_c(a)L. Applying the transpose
identity to g-Mcal(g)g_* yields

    |Re integral_Gamma g conjugate(a_lambda-i c q)|
                                      <=C eta ||g||_{H^s}.   (16)

Fix a real cutoff chi supported in P and equal to one on a smaller
nonempty patch. Testing (16) with chi phi and i chi phi controls the
full complex weak norm, not only one real part. Hence

    f=chi(a_lambda-i c q),
    ||f||_{H^{-s}}<=C eta,    ||f||_{H^s}<=C_s(a)L,
    ||f||_2<=C_f(a)(eta L)^(1/2).                            (17)

The last inequality is Cauchy--Schwarz on the full spectral Sobolev
expansion. It is exactly the initial exponent 1/2 of R2B31; it has not
been improved or omitted.

On Omega_a put y=v_lambda-i c U. This field is homogeneous, has zero
Dirichlet trace on all of Gamma, and satisfies
||y||_{H^1(Omega_a)}<=C_y(a)L. Its conormal on the smaller patch is f.
Choose the same small source-correction ball Q_0 as in N39/R2B31,
centered on this patch, of radius at most g_*/8, separated from every
Sigma_a, and with k^2<lambda_1(-Delta,Q_0)/2. Its closure meets Gamma
only where chi=1. Extending y by zero into the material gives

    (Delta_x+k^2) y_tilde = f delta_{Gamma cap Q_0}.           (18)

The zero trace removes the double layer; the sign is positive for nu
pointing into the fluid. The right side has H^{-1}(Q_0) norm bounded
by C||f||_2, by the smooth-interface trace theorem. The coercive
Dirichlet form on Q_0 supplies w_0 in H_0^1(Q_0) with this same source
and norm at most C(a)(eta L)^(1/2). Thus

    H_0=y_tilde-w_0

is homogeneous through the whole actual curved wall inside Q_0. On a
fixed material-side small ball it equals -w_0. Its a priori norm is
O(L), since eta<=C_K(a)L. This construction uses no shell inverse and
does not alter the physical boundary problem.

## 4. Three-ball exponents and the fixed part of the chains

For a homogeneous Helmholtz field u, its lift

    H(x,t)=exp(kt)u(x)

is harmonic in four real dimensions. For any concentric radii
0<r<sigma<R whose closed outer ball is contained in its harmonicity
domain, the homogeneous harmonic expansion gives

    ||H||_{L^2(B_rho^4)}^2=sum_{j>=0} A_j rho^{2j+4},
    A_j>=0.

Different degrees are Hermitian orthogonal, also for a complex field.
If alpha=log(R/sigma)/log(R/r), then
sigma=r^alpha R^(1-alpha). Holder's inequality on the nonnegative sum
gives the exact inequality

    ||H||_{B_sigma^4}<=||H||_{B_r^4}^alpha
                                      ||H||_{B_R^4}^{1-alpha}. (19)

No equation-dependent power is lost in this lifting. For instance,
integrating exp(2kt)|u|^2 over |t|<r/2 and |x-x_0|<r/2 bounds the
three-dimensional small-ball norm by C r^{-1/2}exp(kr/2) times the
four-ball norm. Such reductions change constants and chosen radii,
not the smallness exponent.

First use finitely many r,2r,4r balls in Q_0 to propagate the small
material-side norm of H_0 to a fixed fluid ball compactly in Q_0.
Then add w_0 back. If gamma is the product of these exponents, the
added (eta L)^{1/2} term is bounded by a fixed multiple of
L^{1-gamma/2} eta^{gamma/2}, because eta/L is bounded. The resulting
fluid seed has exponent at most 1/2, with its small lifted ball
projecting inside Q_0. This is the identical source-correction mechanism
and conversion loss used in R2B31.

Now choose the compact core

    K_b=union_{y_0 in Sigma} closure(B_{b/3}^3(Psi(y_0,b))).

It lies in Omega_{b/3}: its points have inward signed distance at least
2b/3 from Sigma and distance at least g_*-4b/3 from Gamma. It stays a
positive distance from every Sigma_a for (2). The offset shell
Omega_{b/3} is connected. Cover K_b by finitely many small balls and
join their centers to the fluid seed by finitely many polygonal paths
inside Omega_{b/3}. A connected open subset of Euclidean space is
polygonally connected: the points reachable by such paths form a
nonempty relatively open and relatively closed subset.

Keep a compact corridor W_b consisting of these paths, a small seed
neighborhood, and slightly enlarged closed cover balls, all inside
Omega_{b/3}. Let c_b>0 be its distance to the boundary of Omega_{b/3},
and let r_seed>0 be the already controlled fluid four-ball radius.
Put ell_0=min(b,r_seed) and r_min=min(c_b,ell_0)/16. For each a and
each center x on this corridor choose the actual adaptive radius

    r_a(x)=min(dist(x,boundary(Omega_a)),ell_0)/16.

The boundary distance is 1-Lipschitz. These radii are at least r_min
on W_b and at most one sixteenth of the actual boundary clearance.
They are comparable to that clearance on this fixed compact corridor,
with fixed geometry constants; the cap only makes them fit the seed.
Cover K_b by a finite r_min/8 net, connecting the new centers to the
old cover centers by straight subpaths in the enlarged balls. Let
L_path be the largest length of the resulting finitely many paths.
All this is fixed independently of a and the target.

Starting on a path at x_j, move forward an arc length r_a(x_j)/2,
or the remaining path length if smaller. If h is the displacement,
the next radius r' is at most r+h/16. Hence

    h+r'<=r+(17/16)h<=49r/32<2r.

Use (19) with small, middle and outer radii r,2r,4r. Its exponent is
1/2 and it contains the next adaptive small ball. Each outer ball
is strictly in Omega_a since 4r is at most one quarter of the actual
clearance. At most ceil(2L_path/r_min)+1 steps reach any endpoint.
There the dimension-reduced real radius is at least r_min/2, so the
chosen net covers the whole K_b. The initial radius is at most
r_seed/16 and therefore needs only containment in the known seed.

Let n_cross be the fixed number of enlargements through Q_0, and put
n_0=n_cross+ceil(2L_path/r_min)+1. Include any additional enlargement
actually used in constructing the fixed seed in n_cross. These are
explicit chosen path/clearance data, not optimal path lengths.
The radii adapt to actual clearance for every chosen a, while n_0 is
an a-independent upper bound on their step count. Weakening shorter
chains to this exponent is justified by eta<=C_K(a)L and only changes
a fixed constant. Iterating (19), then summing the finite cover, gives

    ||y||_{L^2(K_b)}<=C_b(a)L^{1-beta_0}eta^{beta_0},
    beta_0=2^(-n_0-1).                                    (20)

Here L^2(K_b) denotes integration over its interior; the compact set
is used to specify the covering. The source estimates in (15)--(18)
may keep their fixed-a constants. No uniform moving-geometry constant
is being asserted. This part of the proof is finite fixed interior
propagation. It does not carry small radii of order a through the core.

## 5. The adaptive normal chains and complete output coverage

For each y_0 in Sigma and for a normal clearance delta_t=t-a with
2a<=t<=b, use the four-ball centered at (Psi(y_0,t),0) with small radius
r=delta_t/4 and outer radius R=3delta_t/4. The actual boundary
clearance in Omega_a is exactly delta_t on this part of the normal
fiber. To check this, distance to Sigma_a equals t-a throughout the
reach tube, while distance to Gamma is at least g_*-t>=g_*-b>=7b;
t-a<=b. The whole closed outer ball therefore lies in the source-free
shell. These are Whitney radii comparable to the actual clearance,
with a fixed strictly positive outer-ball margin.

The initial clearance is delta_0=b-a. Its lifted small ball projects
inside B_{b/4}^3(Psi(y_0,b)), a subset of K_b. Equation (20) bounds its
norm by C_seed(a)L^{1-beta_0}eta^{beta_0}, uniformly in y_0. All larger
normal-chain ball norms are bounded by C_big(a)L, using (14), the bound
on c, and |t_lift|<=3b/4. These are constants from the actual field U
and actual full inverse, not from the unknown target or control.

In the next paragraph delta_cl denotes a positive normal clearance,
not the actual scalar flux function delta in (5).
If delta_cl' = q_step delta_cl with 1/2<=q_step<=1, the displacement is
h=(1-q_step)delta_cl and the next small radius is r'=q_step delta_cl/4.
The next small
four-ball is contained in the preceding middle ball of radius

    sigma=h+r'=(1-3q_step/4)delta_cl.

For q_step<1 this satisfies r<sigma<R. Equation (19) gives precisely

    alpha(q_step)=log(3/(4-3q_step))/log 3.                   (21)

For q_step=1 there is no change and the exponent is 1. Starting at delta_0,
make J halvings, then the last change from delta_J to a with
q_step=q_f. The endpoint center is Psi(y_0,2a), and the endpoint small radius
is a/4. Thus the exact product of the normal-chain factors is

    Pi_a=alpha_*^J alpha(q_f),

and the full exponent is beta_ad=beta_0 Pi_a. The four-ball bound has
constant

    C_seed(a)^Pi_a C_big(a)^(1-Pi_a),                        (22)

since (19) has constant one and all larger-ball bounds have already
been included. There is no unrecorded multiplier at each normal step.

Every point of the complete Sigma_{2a} is an endpoint center. Choose
a finite a/64 net of this entire compact surface, and let N(a) be its
cardinality. Dimension reduction gives L^2 control on the real balls
of radius a/8 centered at these points. Caccioppoli gives H^1 control
on their radius-a/16 subballs. Their union covers the complete collar

    V_a=Psi(Sigma x (2a-a/64,2a+a/64)).

For a point of this collar, the normal projection to Sigma_{2a}
is at distance at most a/64, and some net point is at distance at
most a/64, so the total distance is at most a/32<a/16. Thus no part
of the wall is lost when the radii shrink. The resulting bound is

    ||v_lambda-i cU||_{H^1(V_a)}
             <= C_ad(a) L^{1-beta_ad} eta^{beta_ad},         (23)

where a permissible constant is

    C_ad(a)=C_dim sqrt(N(a)) exp(ka/8) a^(-1/2)
             (1+k+a^(-1))
             C_seed(a)^Pi_a C_big(a)^(1-Pi_a).              (24)

Increasing the fixed dimensional factor pays the exact Caccioppoli
ratios. A finite atlas of the fixed compact surface also gives
N(a)<=C_geom(1+a^-2) in fixed length units, although this estimate is
not needed for the exponent comparison. The actual chosen cover and
its constant are retained. When L=0 everything vanishes. When eta=0,
the initial seed vanishes and (19) propagates zero, so (23) holds
without division by either norm.

For the lower certificate (11), alpha(q_f)>=alpha_*, and
J<=log_2((b-a)/a). Hence alpha_*^J >= [a/(b-a)]^p_ad. This proves (11)
from the chosen chain. It asserts neither an optimized exponent nor
an improvement of the initial observation conversion.

## 6. Complete pairing, duality, and the final real and complex losses

The target is outgoing on G_B and has its stated continuation through
the entire interior collar. On the exterior of B_{2a}, split the
bilinear Green identity for Z and conjugate(v_lambda) at Sigma_a.
Both fields are outgoing beyond the source wall, so the complete
infinity Wronskian vanishes. Using the jump in (14) gives

    <Z|Sigma_a,conjugate(lambda)>
      = integral_{Sigma_{2a}}
           (Z partial_N conjugate(v_lambda)
                         -partial_N Z conjugate(v_lambda)). (25)

All surfaces are complete, and the normal is material-outward for the
corresponding offset body. For weak lambda use the bounded energy
solution and approximate lambda in H^{-1/2}. Substituting v=y+i cU
and taking real parts gives exactly

    [Z|Sigma_a,lambda]_R
      = Re integral_{Sigma_{2a}}
           (Z partial_N conjugate(y)-partial_N Z conjugate(y))
          -c ell(z).                                       (26)

For completeness, the divergence of conjugate(U) grad Z-Z grad
conjugate(U) is zero in the region between the complete offset walls.
Its imaginary flux is therefore the same at Sigma_{2a} and Sigma.
This identifies the scalar in (26) with the full ell in (4), including
the incident-plane work. It vanishes only because ell(z)=0.

Let C_Z(a) bound the value H^{1/2} trace and normal H^{-1/2} trace of
a homogeneous target on Sigma_{2a} by its H^1(A_a) norm. Let C_Y(a)
be the analogous constant for y on V_a. These are ordinary trace and
homogeneous weak-normal-trace constants of the displayed collars;
the latter follows by integrating the equation against a bounded H^1
lift of a test trace. They depend on the fixed geometry, k and a,
and not on either field. Retain them explicitly as constants. Equations
(23)--(26) yield, for every real dual lambda,

    |[Z|Sigma_a,lambda]_R|
        <= C_pair(a) M_a L^(1-beta_ad) eta^beta_ad,
    C_pair(a)=C_Z(a) C_Y(a) C_ad(a).                         (27)

Put beta=beta_ad, mu=(1-beta)/beta and

    C_1(a)=beta C_pair(a)^(1/beta)(1-beta)^mu.

The tangent-line inequality for t^beta gives, for every 0<rho<1,

    C_pair t^beta <= rho+C_1 rho^(-mu)t.

Apply it with t=eta/L, treating L=0 separately. In the real Hilbert
space Y, the compact image K_a of the closed X_0 ball of radius
C_1 rho^(-mu)M_a, plus the closed Y ball of radius rho M_a, is
closed and convex. The image is compact because a Hilbert ball is
weakly compact and K_a is compact. If Z|Sigma_a were outside this
sum, real separation would give a continuous real functional whose
value contradicts (27) and the tangent inequality. Therefore there
is g in X_0 with

    ||K_a g-Z|Sigma_a||_Y<=rho M_a,
    ||g||_{H^s}<=C_1 rho^(-mu)M_a.                          (28)

Choose f_j in C_c^infty(P) converging to g in H^s, and replace it by
f_j-Mcal(f_j)g_*. These approximants have exactly zero moment and
converge in the same norm. A sufficiently late index doubles the
trace error and bounds the norm by 2(1+C_1)rho^(-mu)M_a. No uniform
bound for all higher smooth norms is claimed.

For the resulting smooth control, W=E_D^+g-Z is homogeneous on the
whole G_{B_a}, outgoing, and exactly

    W=E_{B_a}^+(K_a g-Z|Sigma_a).                            (29)

Keep the full exterior Dirichlet bound C_ext(a) for B_a on a fixed
large truncation. Thus ||W||_{H^1}<=2 C_ext(a)rho M_a there.
The distance of the complete C_a to Sigma_a is at least a/2.
Balls of radius a/4 centered on C_a stay in G_{B_a}. Interior
estimates on these balls control all ambient derivatives through
order m; denote the resulting fixed constant by C_real(m,a).

The positive complex width in (9) can be paid directly. Lift W to
exp(kt)W(x) on a four-ball of radius R=a/4. Choose a sphere radius
r_s in [R/2,3R/4] whose surface L^2 norm is at most a fixed multiple
of R^{-1/2} times the four-ball L^2 norm, by integration in radius.
The four-dimensional Poisson kernel is a constant multiple of

    (r_s^2-z.z) / [r_s ((xi-z).(xi-z))^2],   |xi|=r_s.

For complex z with |z|<r_s/8, its denominator does not vanish:
|((xi-z).(xi-z))-r_s^2| <=2r_s|z|+|z|^2
<=17 r_s^2/64. The kernel is holomorphic there and bounded by
C r_s^{-3}. Cauchy--Schwarz on the sphere gives a holomorphic
extension bounded by C R^{-2} times the four-ball L^2 norm.
Restrict the fourth complex coordinate to zero. Since r_s/8>=a/64,
this supplies extensions on the complex three-balls of uniform
radius a/128 around every real center of C_a, with uniform bounds.

Two such equal-radius balls with real centers have a real open
intersection whenever their complex intersection is nonempty. The
extensions agree with the same W there; equality on a real open set
fixes all holomorphic Taylor coefficients. Their convex complex
intersection is connected, so they agree throughout it. These local
extensions consequently glue to one field on the complete tube of
radius tau=a/256. Let C_hol(a) include the displayed Poisson bound,
the lift factor exp(ka/4), and dimension reduction. Define

    C_out(m,a)=C_ext(a)[C_real(m,a)+C_hol(a)],
    C_m(a)=2(1+C_1(a))[4(1+C_out(m,a))]^mu.                  (30)

Increasing these constants once also includes the finite value/normal
trace maps from ambient C^m(C_a) to H^m(Sigma) and H^{m-1}(Sigma).
Taking rho=epsilon/[4(1+C_out)] in (28) proves (10), including
smooth moment correction. The trace, cover, exterior, derivative and
complex-width losses have all entered (24),(27),(30); none changes
beta or is discarded when e tends to zero. These constants may be
large and may deteriorate with a or the geometry.

## 7. The explicit adaptive certificate still fails

The function log(R/x) is convex in x. Its graph on [r,R] lies below
the chord between its endpoints. Apply this with r=delta_cl/4,
R=3delta_cl/4 and sigma=(1-3q_step/4)delta_cl. It gives

    alpha(q_step)<= (R-sigma)/(R-r)=(3q_step-1)/2<=q_step
                     for 1/2<=q_step<=1.                   (31)

Multiplying over all halvings and the last step proves

    Pi_a<=2^(-J)q_f=a/(b-a).

Since beta_0<=1/2, the first two inequalities in (12) follow. On the
other hand, with 0<3a/b<=1/2,

    1-theta(a)=log(1+3a/b)/log 2
       >= (3a/b)/[(1+3a/b)log 2]
       >= 2a/(b log 2) > 3a/(5b).                          (32)

This proves the strict failure in (12) on the entire allowed interval,
not only as a tends to zero. Also alpha_*<1/2 because (6/5)^2<3,
which proves p_ad>1 in (11). The exponent beta has improved from an
exponential common-radius certificate to a power certificate. It is
quantitatively insufficient for the retained interpolation loss.

For an absolute output error kappa e with 0<kappa<1, (10) implies
the upper certificate

    ||g||_{H^{m+2}} <= C_m'(a)
         [M_a+kappa^(-mu) M_a^(1+mu)e^(-mu)].                (33)

Use epsilon=min(1/2,kappa e/(2M_a)) to cover also M_a/e small.
Substituting (7) into the second term gives the complete factor

    C_m'(a) kappa^(-mu) C_I(a)^(1/beta)
      A^((1-theta)/beta) e^[1-(1-theta)/beta].                (34)

Its exponent of e is strictly negative by (12). All quantities in its
prefactor have been fixed first, including the scalar-dependent A and
the width a/256. The first term of (33) does not repair this failure of
the second upper estimate. The conclusion is that this combination
does not certify small controls. It does not say that the actual
minimal control grows, or that (7) is sharp on an actual residual family.

## 8. A ceiling for arbitrary containment-based adaptive products

Here the scope is a finite chain of balls, not an assumed optimum over
chains. Let S=Sigma_a x R in four-dimensional lifted space. For the
j-th center z_j write d_j=dist(z_j,S), and let r_j<d_j be its small
radius. One propagation step chooses r_j<sigma_j<R_j<=d_j, with
its actual closed outer ball inside the source-free domain, and requires

    |z_{j+1}-z_j|+r_{j+1}<=sigma_j.                         (35)

It uses (19) with exponent
alpha_j=log(R_j/sigma_j)/log(R_j/r_j). Containment in the current
small ball alone is also permitted and is assigned exponent 1.
All other boundary-clearance restrictions remain in force; R_j<=d_j
is only a necessary one and is sufficient for the following ceiling.

Set s_j=d_j-r_j>0. Then every such step satisfies

    alpha_j <= s_{j+1}/s_j.                                (36)

To prove it, first suppose s_{j+1}>=s_j. The assertion follows from
alpha_j<=1. Otherwise put x=d_j-R_j>=0. Distance to a fixed closed set
is 1-Lipschitz, so (35) implies

    s_{j+1}>=d_j-|z_{j+1}-z_j|-r_{j+1}>=d_j-sigma_j.

The same convex-chord inequality as in section 7 gives

    alpha_j <=(R_j-sigma_j)/(R_j-r_j)
              <=(s_{j+1}-x)/(s_j-x)
              <=s_{j+1}/s_j.                              (37)

The final inequality follows on multiplying the positive denominators
and using x>=0 and s_{j+1}<s_j. If (35) holds with sigma_j<=r_j,
direct containment gives s_{j+1}>=s_j, so its exponent 1 also satisfies
(36). This proves all cases, including radii that grow as the center
approaches the wall, radii that shrink at a stationary center, and
chains that move temporarily away from the wall. No monotonicity of
d_j or r_j has been assumed.

Multiplying (36) telescopes:

    product_j alpha_j <= (d_J-r_J)/(d_0-r_0).               (38)

If a final ball covers (x,0) with x in Sigma_{2a}, then dist(x,Sigma_a)=a,
so d_J<=a+|z_J-(x,0)|<=a+r_J. Consequently its numerator in (38)
is at most a. Off-surface centers and the extra half-radius used in
dimension reduction only strengthen this conclusion.

For the inner-wall seed retained from section 3,
dist(center_0,Gamma)<=g_*/8 and r_0<=g_*/8. Since the Hausdorff
distance between Sigma and Sigma_a is a,

    d_0-r_0 >= g_*-a-g_*/4
                =3g_*/4-a > g_*/2                         (39)

by (2). The initial conversion and across-Q_0 propagation give an
exponent beta_seed<=1/2. Combining (38),(39) yields

    beta_chain=beta_seed product alpha_j < a/g_*.

Using b<=g_*/8 in (32) now gives

    beta_chain < a/g_* <16a/(g_* log 2)<=1-theta(a),          (40)

which proves (13).

For the usual finite output-ball cover, take the weakest exponent of
its finitely many chains; eta<=C_K L justifies weakening the stronger
ones with fixed constants. Every chain covering a point of the output
surface satisfies the ceiling, so the complete-wall exponent does too.
This also allows a finite-cover aggregation used as an intermediate
small-ball bound. To check that extension explicitly, suppose balls
B_{r_i}(z_i) cover the closed ball B_r(z), and each carries exponent
at most c(dist(z_i,S)-r_i), with common c=beta_seed/(d_0-r_0).
Take a point of the closed B_r(z) nearest S; its distance is
dist(z,S)-r. Some covering ball contains it, so for that ball
dist(z_i,S)-r_i<=dist(z,S)-r. The minimum exponent used in summing
the cover is therefore at most c(dist(z,S)-r). Taking a limit of
interior points gives the same conclusion if the covered ball is open.
Thus finite-cover norm aggregation cannot bypass (38) by creating a
large initial ball whose near-source edge was never covered.

The ceiling is deliberately limited to products obtained by (19),
ball containment, finite covers and weakening to their minimum, with
the unchanged initial conversion and actual source-free region.
It does not cover a new Carleman estimate, a new boundary observation,
a cancellation-dependent target estimate, a different dual source
surface, or a different interpolation inequality. None is supplied
or assumed in this bounded task. There is no optimization over an
unproved family and no claim of an optimal-control lower bound.

## 9. Stress checks and exact scope of the stopping conclusion

The geometric ceiling was checked against the following cases inside
the proof, without numerical computation:

* A step moving away from S has possibly increasing clearance; the case
  s_{j+1}>=s_j is why one cannot assume monotone chains without proof.
* Shrinking a ball without moving its center loses no smallness
  exponent and increases s_j, so it is compatible with (36).
* A large final ball with an off-surface center still has s_J<=a if it
  covers even one point of Sigma_{2a}; center displacement cannot hide
  the final clearance loss.
* Letting R_j approach d_j or changing every radius ratio preserves
  (37). Taking an infimum or supremum over unspecified chains is not
  part of the argument.
* Half-space normal steps have exactly the distances used in (21).
  The curved-wall calculation is equally exact inside the fixed reach
  tube, and the other physical wall is at the separately checked gap.
* L=0, eta=0, M_a=0 and e=0 have zero-field or zero-target treatments;
  none requires dividing by a zero observation or inventing a seed.

The failed strict comparison is a conclusion about this certificate.
The scalar safety cost remains

    ||sigma_0||_{C^j}=P_rad ||delta||_{C^j}/Delta^2,

and the construction has supplied no actual family with e tending to
zero while those costs, the original-source budgets, the same geometry
and the chosen output width stay controlled. No assumption that such
a family exists has entered (12), (13), or the derivation of (34).
Likewise the high-order physical realization and nonlinear iteration
questions assigned elsewhere are not answered by this linear estimate.

Bounded-route decision: **no**. Park the N39 tangent-ball interpolation
combined with R2B31's retained adjoint and containment-based interior
three-ball propagation, including the adaptive construction above.
The assignment's proposed change in the exponential mechanism has been
tested; it improves the certificate but cannot pay its required loss.
There is no new fact, original pair, fundamental impossibility claim,
automatic successor, or claim that all quantitative mechanisms fail.
