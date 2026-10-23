# R44 candidate: the first shell resonance does not remove the torus wall screen

AUTHOR_RESEARCH / UNVERIFIED. This is a geometric and spectral screening
candidate. No fact_submit is authorized. It does not prove deeper continuation
of the original field, a physical corridor, H, or an exact CB pair.

Fix k>0 and d in S², choose orthonormal coordinates with e3=d, and keep the
coefficient-one incident plane p(x)=exp(ik x3). Put

 R0=32/k, a=8/k, rho=sqrt(x1²+x2²),
 S(x)=sqrt((rho-R0)²+x3²), B={S<a}, C_b={S<b}.

For 0<b<a put beta=kb and Omega_b=B\closure(C_b). Let lambda_1(b) be
the first eigenvalue of the FULL three-dimensional Dirichlet Laplacian on
Omega_b. Let lambda_2^ax(b) be its second eigenvalue, counting multiplicity,
on the closed subspace of functions invariant under rotations about e3.
This is the entire axisymmetric subspace, with every meridional mode retained.
Write U_D=p+s_D for the actual complete sound-soft outgoing field of a legal
CB material D. The FF4 convention is s_D(r omega)=exp(ikr)F_D(omega)/(4 pi r)
+O(r^-2). Material normals point into the own exterior.

The candidate assertions are:

1. The following estimates concern actual eigenvalues, not a truncated model:

 k²[pi²/(8-beta)²-1/(4 beta²)-1/2304] <= lambda_1(b)
 <= k²[pi²/(8-beta)²-1/256-1/6400],                         (1)

 lambda_2^ax(b) >=
 k²[pi²/(8-beta)²+1/64-1/(4 beta²)-1/2304].                 (2)

In particular, for beta_0=243/50,

 lambda_1(beta_0/k)<k²<lambda_2^ax(beta_0/k),
 lambda_1(5/k)>k²,
 lambda_2^ax(b)>k² for every beta_0<=kb<8.                 (3)

There is a unique beta_res in (243/50,5) with
lambda_1(beta_res/k)=k². Thus (3) crosses the TRUE first spectral threshold;
it does not merely stop satisfying a lower estimate.

2. For every 243/(50k)<=b<8/k, the two actual complete fields U_B and U_Cb
have different FF4 data for the original plane. This includes b=beta_res/k
and radii for which lambda_1(b)<k². The proof uses the at-most-one-dimensional
axisymmetric k² eigenspace, not full-shell nonresonance.

3. The scope of the corresponding retained-patch consequence is explicit.
Suppose, independently, that the ACTUAL U_B has a single-valued Helmholtz
continuation W through the whole shell and through a neighborhood of the
whole analytic torus Gamma_b=boundary C_b, with W=U_B on G_B. Then, for
the radii in part 2, g_b=W|Gamma_b is not identically zero and cannot vanish
on a nonempty open torus patch. Consequently equal FF4 is impossible for
any legal D with closure D subset closure C_b whose exposed complete wall
contains such a patch on the G_Cb side. This conditional clause does not
construct W. Without the stated continuation, exterior analyticity alone
does not justify analytic continuation of the trace along Gamma_b.

The original cavity is K0=Ball((32/k)e1,z1/k), where z1 is the first positive
zero of spherical j1. All radii above enclose closure K0 with positive margin.
The concrete deeper PROBE TARGET is b_deep=19/(4k), below beta_0/k. At that
radius lambda_1(b_deep)<k² by (1), and the cavity clearance exceeds 1/(28k).
No exclusion or admissibility conclusion at b_deep follows from that inequality.
No continuation to b_deep, source rank, route continuation, or full-wall escape
is claimed. Those are the unresolved parts of R44, recorded separately.

The only native inputs used are be009316fe50f7a8 for the original objects,
cavity and shallow continuation, and edce6d1507222d53 for complete exterior
solvability, original source identities, analyticity and zero-FF uniqueness.
All spectral calculations are internal below. Neither R41 nor N54 is a premise.
