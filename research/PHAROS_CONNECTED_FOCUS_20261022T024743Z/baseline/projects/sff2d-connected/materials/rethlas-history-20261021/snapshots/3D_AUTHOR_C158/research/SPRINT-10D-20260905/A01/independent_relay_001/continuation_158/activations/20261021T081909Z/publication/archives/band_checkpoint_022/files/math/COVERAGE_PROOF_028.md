# Exact all-parameter coverage mechanism

This proves the finite coverage implication. At the time of this revision,
the six full-band physical certificates are still being produced; their
positivity is a required premise, not inferred here. Final completion must
cite the executed exact margins and the corresponding final ledger revision.

## Carried exclusions and the closed Cartesian partition

The applied C155 theorem and its collision energy condition are stated in
DEPENDENCIES_022.md. The exact comparisons in REDUCTION_AND_TRANSFER_001.md
prove rho_new>1881/2500>3/4 and k_new>29/2. For rho>=5/6,k<=20 the
necessary collision inequality has left side<320 and right side>330.
Consequently every possible remaining parameter belongs to the CLOSED
rectangle [3/4,5/6] x [29/2,20]. Its use does not discard either boundary,
any corner or k=20. Outside it, at least one of the stated carried exclusions
applies. The target remains all0<rho<1 and all0<k<=20.

Let the rho breakpoints be the sorted distinct union of
{i/600:450<=i<=500} and{1881/2500,19/25,77/100}; let the k breakpoints be
{j/4:58<=j<=80}. Take every product of consecutive CLOSED intervals exactly
once. There are1122 leaves. The index-set comparison in the exact ledger
checker proves their union is the whole rectangle. Shared edges and corners
belong to at least one leaf; overlapping endpoints cause no gap. The area
sum11/24 is an additional consistency check, not a substitute for the index
comparison.

For a leaf [a,b] x[c,d], positive coordinates imply its product image in
kappa=rho*k is exactly[ac,bd]. Monotonicity proves both extrema; continuity
on the connected rectangle proves that every intermediate product occurs.
Covering that whole interval at all rho in[a,b] is a sufficient rectangle
certificate for the true slanted image; no parameter is dropped by the
conservative enlargement.

The fixed original carried labels are checked leaf by leaf:

-44 C155_RATIO leaves have b<=1881/2500<rho_new.
-531 C155_ENERGY leaves satisfy exactly
  E=(157/50)^2/(1-a)^2+6-(99/125)d^2>=0. Since pi>157/50 and R^2<99/125,
  the true collision gap is strictly greater than E throughout that closed
  leaf; collision is impossible even when the rational E equals zero.
-6 C157_ORIGINAL_BOX leaves lie wholly in[19/25,77/100] x[16,65/4]. Only
  there is its accepted bound Re U_(rho K)(r_*e2)>701/1000 reused.

The other541 original leaves are not excluded by failure of these tests.
Their exact minimal and maximal products are54549/5000 and247/15, respectively.
Those equalities are checked from all541 actual leaf endpoints. These
responsibilities remain in every later ledger, either unpaid/partial or
paid by a whole-leaf certificate union; no leaf disappears.

## The sufficient six-band atlas

For c=11,...,16 define J_c=[c-1/2,c+1/2]. Their consecutive shared endpoints
are23/2,25/2,27/2,29/2,31/2, and their closed union is[21/2,33/2]. Exact
comparison gives

    21/2 <54549/5000 <=247/15 <33/2 <50/3.

For each c the new certificate must establish its own constants G_c,T_c,b_c
and epsilon_c=b_c-29G_c-(8/5)T_c>0. Its source inclusion, exact-PDE field,
continuous entire-surface H1 bound, complete frequency/spatial tails,
actual operation error and full-rho observation are required, as stated in
the continuous proof bodies. The intended rho scope is the entire closed
[3/4,5/6], not sampled slanted points. The last strict frequency comparison
ensures the full-Green transfer is valid for every band used.

Under these paid premises, for every rho in[3/4,5/6] and kappa in J_c,
the same unique actual field obeys

    Re U_K(r_*e2/rho;kappa)>=epsilon_c>0.

Only original k=kappa/rho<=20 parameters enter the A158 conclusion. The
candidate coefficients of adjacent bands need not agree at their common
endpoint: each field is compared separately with that same unique actual
solution. No piecewise candidate is glued into a new PDE solution.

For every originally unpaid leaf [a,b]x[c,d], intersect[ac,bd] with each
available certified J_j, keeping a closed interval exactly when its lower
endpoint does not exceed its upper endpoint. The ledger records each
max/min intersection as rational endpoints, the certificate path and SHA256,
the exact source-input SHA256, and the leaf's entire rho interval. Sort the
intersections by their left endpoints. Starting at ac, a next interval
extends the covered right edge only if it starts at or before that edge.
The check must reach bd with no positive gap, including both endpoints.
With all six complete bands, their explicitly proved union guarantees this
for every original unpaid leaf; the script also verifies it separately.

The physical margin attached to a completely covered leaf is the exact
minimum of its cited positive certificate margins. It is strictly positive
because the list is finite and each member is positive. At a point covered
by several bands, any one of their estimates suffices. A leaf intersecting
only some available bands remains responsibility UNCOVERED with PARTIAL_ONLY
status until its whole product interval is covered. The earlier certificate
006/008 currently gives partial intersections for seven leaves but pays no
whole original leaf. Its record is retained as historical progress.

For partial ledgers, the stored `uncovered_positive_length_intervals` are
closures of positive gaps; an endpoint can already belong to an adjacent
paid closed interval. This conservative record never pays the remaining
leaf. At full completion every such gap list is empty and every whole-leaf
union is explicitly checked.

## Original far field, complete resonances and all six axes

Scaling gives U_(rho K)(r_*e2;k,e1)=U_K(r_*e2/rho;rho*k,e1). A positive
whole-leaf margin is therefore a true original outer-wall nonzero witness.
PHYSICAL_CLOSURE_019.md proves its equivalence to inequality of the COMPLETE
complex far fields, the negative actual correlated pairing and positive
distance from the COMPLETE shell normal-trace image. No resonance or
multiplicity is excluded. Signed real coordinate permutations then carry
the fully covered e1 theorem to precisely{+/-e1,+/-e2,+/-e3}, with no
complex conjugation or altered incident coefficient.

## Reproduction and first outstanding implication

`coverage_union_019.py` checks the original Cartesian indices, old scopes,
exact products, certificate/input/proof hashes, full-rho containment and all
closed interval intersections using Fractions. It writes a new ledger
revision and current navigation, refusing an existing revision. Successful
completion of this logical checker does not validate absent numerical
premises. The first outstanding implication at this revision is the actual
strictly positive physical assembly for each pending surface family.
Independent acceptance remains exclusively the root's later review.
