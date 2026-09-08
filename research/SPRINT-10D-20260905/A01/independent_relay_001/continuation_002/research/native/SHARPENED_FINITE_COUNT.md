# A counting corollary of M4 and three-term rigidity

RH_MODE=RETHLAS_ONLY. This is a short author-derived corollary, with
explicit dependence on M4 and the separately submitted M8. Its
verification status follows the recorded dependency reports; it has not
itself been submitted as a separate native candidate. It is not an
original uniqueness result.

## Hypotheses and complete dependency statements

Let F be a nonempty family of original physical equal-data obstacles
at the fixed k,d and coefficient-one plane wave. Let W_D be the
continuous zero extension and n=dim_C span{W_D:D in F}<infinity.

The M4 proof supplies more than its numerical bound:

1. Choosing n physical basis extensions, all physical coordinates lie in
   H={a in C^n:sum a_i=1}, of affine dimension m=n-1. Every candidate
   boundary lies in the union of the n basis boundaries.
2. At every regular sheet point, the common trace w and the two normal
   derivatives p_+,p_- are affine forms in a. Every physical point
   satisfies Jw=0 and Jp_+p_-=0, where J=p_+-p_-. Thus physical points
   lie in the common zero set X of an arbitrary family of products of
   at most three affine forms.
3. Every full affine subspace contained in X contains at most one
   physical point. Indeed, for two purported members its full joining
   line obeys all constraints. At a separating regular patch the
   quadratic identity gives zero trace of the second field, and the
   cubic coefficient gives zero normal derivative. Local Cauchy
   uniqueness and connected individual exterior contradict its nonzero
   incident wave.

These are exactly the support, normalization, trace and affine-piece
lemmas proved in candidates/M4_trace_count_v1/blueprint.md, whose native
report is correct with no errors or gaps. M8 states that any three
distinct original physical zero extensions are complex linearly
independent, and hence no complex affine line contains three physical
points. Its exact proof and fresh native status are preserved in
candidates/M8_three_independence_v1/. No separate external theorem or
source-audit opinion is being used for this corollary.

# lemma lem:point-count-with-no-three-on-a-line

## statement
Under these hypotheses, n=1 implies |F|<=1, while n>=2 implies

    |F|<=2*3^(n-2).

## proof
For every affine subspace L of H let P_L be the physical points in
X intersect L. If dim L=0, it has at most one such point. If dim L=1,
M8 gives |P_L|<=2, regardless of the constraints.

For ell=dim L>=2, if all defining products restrict identically to
zero on L, then L is contained in X, so M4 property 3 gives |P_L|<=1.
Otherwise choose a product whose restriction is not identically zero.
Each nonzero constant factor can be omitted. If all factors are
constants, P_L is empty. In every remaining case the zero set of that
product in L is a union of r<=3 proper affine hyperplanes L_j of L.
The physical set P_L is covered by the P_(L_j), each defined using
the entire original constraint family. This is valid even if the
constraint family is infinite; only a single nonidentity product was
selected at this induction step.

Induction on ell therefore gives

    |P_L|<=2*3^(ell-1), ell>=1:

the base ell=1 was M8, and a split gives at most
3*(2*3^(ell-2))=2*3^(ell-1). An all-identity leaf has at most one
and also satisfies the bound. Apply this to H with ell=n-1. The
coordinate map is injective on obstacles by M4's zero-extension
reconstruction, so the same bound holds for |F|. The case n=1 is the
single-point H case. QED.

## Scope and first open arrow

For n=2 this improves M4's bound three to two; for n=3 it improves
nine to six. Neither statement excludes a pair, and no assertion of
optimality for physical families is made. Finite-dimensionality remains
an additional hypothesis. The first open arrow in this counting route
is **original equal-data physical fields have finite-dimensional
complex zero-extension span**. Even if that is proved, uniqueness
still requires eliminating any remaining finite multiplicity.

Reproduction is the finite-dimensional hyperplane induction displayed
above, using the exact three M4 properties and M8. No computation or
new package is required.
