# Ordered spectral event ledger

Status: preparation accepted only as frozen review001 claim1, with the
stronger physical filters accepted as claims2--4. The original derivation
and its first-stage survivor below are retained; the final survivor
definition at the end supersedes that first-stage selection.

## Fixed geometry and hypotheses

Put a(omega)=sum omega_j^4 for omega in S^2. It lies in [1/3,1].
The radial boundary R(omega) is the positive solution
a R^4+R^2=1. Thus

    r_*^2=(sqrt(5)-1)/2 <= R(omega)^2 <= R_max^2=(sqrt(21)-3)/2.

The real Hessian of P is positive definite. Its only critical point is
0, where P=-1. Thus the boundary is compact analytic, strictly convex,
and radial about 0. Each shell is connected and smoothly diffeomorphic
to S^2 x (0,1); both obstacle exteriors are connected.

Let lambda_n(rho), n>=1, be the Dirichlet spectrum of Omega_rho in
nondecreasing order, WITH multiplicity. Its form is integral |grad u|^2
on H_0^1(Omega_rho); compactness of the H_0^1 to L^2 embedding gives a
complete orthonormal eigenbasis. Smooth boundary elliptic regularity
gives operator domain H^2 intersect H_0^1. No branch simplicity is used.

## Continuity

Fix rho_0 in (0,1). In polar coordinates pull Omega_rho0 to Omega_rho by

    (r,omega) -> ( R(omega)[rho+(1-rho)(r/R(omega)-rho0)/(1-rho0)], omega).

For rho near rho0 this is a smooth diffeomorphism with Jacobian bounded
above/below and coefficients converging uniformly with their inverses.
The pulled-back energy and mass forms a_rho,b_rho obey
(1-epsilon)a_rho0<=a_rho<=(1+epsilon)a_rho0 and the analogous inequalities
for b, with epsilon->0. Applying min-max to each fixed n proves continuity
of the ORDERED eigenvalue. This does not require analytic ordered branches.

## Strict domain monotonicity, including repeated eigenvalues

For connected smooth G and proper open subdomain F with G\closure(F)
containing an open set, zero extension embeds H_0^1(F) into H_0^1(G).
Min-max gives lambda_n(G)<=lambda_n(F).
Suppose equality lambda. Let V be the span of the first n eigenfunctions
of F, extended by zero, and let L be the G spectral subspace below lambda.
Since lambda_n(G)=lambda, dim L <= n-1. Choose nonzero v in V orthogonal
to L. The F spectral expansion gives a(v,v)<=lambda ||v||^2.
The complete G expansion and orthogonality give the reverse inequality.
Equality implies that every G coefficient of v above lambda is zero.
Thus v is a G eigenfunction at lambda, but vanishes on the removed open
set. A Helmholtz solution is real analytic on the connected G; analytic
identity gives v=0, contradiction. This proves strict inequality for
every n, without discarding multiplicities.

Apply this to Omega_rho2 inside Omega_rho1 for rho2>rho1, and also to
Omega_rho inside K. Hence lambda_n(rho) is strictly increasing and
lambda_n(rho)>lambda_n(K).

## Small-hole limit

For epsilon>rho R_max choose a radial Lipschitz cutoff eta_epsilon:
zero on B_epsilon, one outside B_2epsilon, linear in between.
Then ||grad eta||_L2^2 <= C epsilon, and the support of 1-eta has
volume O(epsilon^3). On the finite span V_n of the first n K eigenfunctions,
local smoothness near 0 makes ||u||_Linfty+||grad u||_Linfty bounded by
C_n||u||_L2. Consequently

    ||eta_epsilon u-u||_H1 <= C_n sqrt(epsilon)||u||_L2

uniformly for u in V_n (after epsilon is small). The cutoff map is
injective on V_n for small epsilon, and its range lies in H_0^1(Omega_rho).
Min-max gives limsup lambda_n(rho)<=lambda_n(K). Domain monotonicity
gives the reverse bound. Take epsilon=2rho R_max as rho tends to zero.
This is the needed three-dimensional capacity estimate, not a volume argument.

## Thin-shell bound with the exact three-dimensional radial weight

First use u smooth and compactly supported in the shell. For a fixed omega,
write A=rho R(omega), B=R(omega), and v(r)=r u(r omega). Since v(A)=v(B)=0,
integration by parts gives

    integral_A^B r^2 |partial_r u|^2 dr
      = integral_A^B |v'|^2 dr,
    integral_A^B r^2 |u|^2 dr = integral_A^B |v|^2 dr.

Indeed expanding |v'-v/r|^2 leaves a cross term
-[|v|^2/r]_A^B-integral |v|^2/r^2, cancelling the last square term.
The endpoint term is zero. One-dimensional Dirichlet Poincare therefore gives

    integral r^2 |partial_r u|^2
       >= pi^2/((1-rho)^2 R(omega)^2) integral r^2 |u|^2.

Integrate in omega, use |partial_r u|<=|grad u|, and pass by H_0^1 density:

    lambda_1(rho) >= pi^2/((1-rho)^2 R_max^2) -> infinity.

This stronger estimate is valid for every rho in (0,1). In particular a
resonant rho must satisfy rho <= 1-pi/(kappa R_max); if the right side
is nonpositive there are no resonances.

## Exact finite symbolic event list and total multiplicity

Set N=N_<(K;kappa^2)=#{n:lambda_n(K)<kappa^2}. For each n<=N,
continuity, strict increase and the two limits give a UNIQUE

    rho_n in (0,1), lambda_n(rho_n)=kappa^2.

No n>N has a root, INCLUDING lambda_n(K)=kappa^2.
Define distinct events R_kappa={rho_n:1<=n<=N}. For each event rho let

    I(rho)={n<=N:rho_n=rho}, m(rho)=|I(rho)|,
    E(rho)=ker(-Delta^D_Omega_rho-kappa^2).

This is the COMPLETE eigenspace; dim_C E(rho)=m(rho).
No individual root in a Riesz cluster is identified without the equality above.
Every index is counted once, hence

    sum_{rho in R_kappa} m(rho)=N,  #R_kappa<=N.

K is inside (-r_*,r_*)^3. Cube separation and domain monotonicity give
N <= #{n in positive integers^3: pi^2 |n|^2/(4r_*^2)<kappa^2}.
This only bounds the count; it does not locate any event numerically.

## Full symmetry screening and all stabilizers

H consists of the 48 signed permutation matrices, acting by (h.f)(x)=f(h^-1 x).
For O=H delta let z be the number of zero coordinates of delta, and let
m_1,...,m_s be multiplicities of its distinct positive absolute coordinates.

    |Stab(delta)|=2^z z! product_j m_j!, q=48/|Stab(delta)|.

Up to H there are exactly these types:

| Absolute-coordinate type | stabilizer size | q |
|---|---:|---:|
| (a,0,0) | 8 | 6 |
| (a,a,0) | 4 | 12 |
| (a,b,0), a!=b>0 | 2 | 24 |
| (a,a,a) | 6 | 8 |
| (a,a,b), a!=b>0 | 2 | 24 |
| (a,b,c), all positive distinct | 1 | 48 |

The values are normalized by |delta|=1. Reflections preserve both the
scalar equation and Sommerfeld condition. Uniqueness gives
U_{D,h delta}(x)=U_{D,delta}(h^-1 x). Thus original collision implies
collision for every e in O, and w_e=U_{D,e}|Omega belongs to E.

If sum c_e w_e=0, analytic UCP on the connected D exterior gives
sum c_e exp(i kappa e.x)=O(1/|x|). On x=R omega its normalized spherical
square mean is

    sum_{e,f} c_e conjugate(c_f) sinc(kappa R|e-f|),
    sinc(t)=sin(t)/t, sinc(0)=1.

It tends to sum |c_e|^2, whereas the O(1/R) field gives limit zero.
Hence all c_e=0. The map e->w_e is an H-equivariant injection
C[O] -> E, with the full permutation representation, not just its dimension.

For each irreducible complex H representation sigma, its multiplicity in
C[O] is a_sigma=dim(sigma^Stab(delta)). A necessary event condition is
mult_sigma(E)>=a_sigma for EVERY sigma. Therefore at most floor(N/q)
events can pass even the dimension test. Accidental multiplicities remain.

## First complete unresolved block (symbolic, not asserted to exist)

Let S_1(kappa,delta) be the subset of the finite R_kappa passing all
representation inequalities above. If S_1 is empty, the corresponding
parameter pair has a full-family exclusion. If not, freeze

    rho_* = min S_1(kappa,delta),
    I_* = {n<=N:lambda_n(rho_*)=kappa^2},
    E_* = span of ALL eigenfunctions at kappa^2,
    m_* = |I_*|, T_*w=partial_nuK w.

This is an exact conditional symbolic complete block, not a claimed
numerical event or an assertion that the survivor set is nonempty.
The actual question at this block is g_K in T_*E_*.
The physical proposition being attacked is dist_L2(partial K)(g_K,T_*E_*)>0,
or an exact matching w if it is zero. No Gram-positivity shortcut is used.
A stronger two-copy physical filter is under separate investigation.

## Dependencies, limits and reproducibility

Used standard bounded smooth-domain Dirichlet form spectral theory,
min-max, interior analytic Helmholtz UCP, and physical exterior uniqueness
with its O(1/r) outgoing expansion. All problem-specific arguments are
given above; the physical interface is derived separately.
The first unpaid line after this preparation is the strict physical trace
separation (or exact matching) at the complete surviving block.
Reproduce by the displayed diffeomorphism, the finite-dimensional equality
argument, the explicit cutoff, radial integration by parts, and spherical
mean. No floating computations or spectral simplicity assumptions occur.

## Final complete symbolic survivor at closeout

Set c_cube=pi^2/(4r_*^2), rho_0=sqrt(2)/(5r_*), and
L(delta)=24c_cube for body-diagonal delta, 19c_cube otherwise.
If kappa^2<=L(delta), define S(kappa,delta)=empty: the entire homothetic
family is excluded by the accepted physical sector argument.
Otherwise define the EXACT finite set

    S(kappa,delta)={rho in R_kappa:
      rho>rho_0 and, for every irreducible complex H-representation sigma,
      mult_sigma(E(rho)) >= 2 dim(sigma^Stab(delta))}.

These are necessary tests only. No assumption is made that S is nonempty.
The existing thin-shell bound also puts each member below or equal to
1-pi/(kappa R_max). Total multiplicities remain exactly N over R_kappa;
since each survivor has dimension at least 2q, #S<=floor(N/(2q)).

If S is empty the family is excluded for that original parameter pair.
If S is nonempty the final exact unresolved block is

    rho_* = min S(kappa,delta),
    I_*={n<=N:lambda_n(Omega_rho_*)=kappa^2},
    E_*=ker(-Delta^D_Omega_rho_*-kappa^2), m_*=|I_*|,
    T_*w=partial_nuK w on partial K.

ALL of E_* is retained, including accidental degeneracies and every
isotypic component. This definition supplies an exact symbolic block,
not an approximate root or an asserted example of a surviving match.
It supersedes the earlier S_1 block.

The single first unpaid physical proposition is

    Im int_partialK conjugate(U_rho_*K) g_K dS < 0,

equivalently A_rho_*K != A_K as complete angular functions. Strictness
has not been proved at this block. A matching claim would require the
complete Cauchy equality and the gluing already proved, not a numerical
zero. Accepted compact-band finiteness does not evaluate this isolated
block. Later actual derivative and operator tests did not do so either.
