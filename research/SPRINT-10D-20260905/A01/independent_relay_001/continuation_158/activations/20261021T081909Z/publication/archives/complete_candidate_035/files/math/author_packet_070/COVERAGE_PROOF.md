# Complete exact coverage proof

The premises below have been discharged by the six completed actual physical certificates. No independent acceptance is asserted.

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

For each c the completed certificate establishes its own constants G_c,T_c,b_c
and epsilon_c=b_c-29G_c-(8/5)T_c>0. Its source inclusion, exact-PDE field,
continuous entire-surface H1 bound, complete frequency/spatial tails,
actual operation error and full-rho observation are required, as stated in
the continuous proof bodies. The proved rho scope is the entire closed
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
by several bands, any one of their estimates suffices.

All541 original new leaves have complete coverage in this revision; none is partial. Earlier partial ledgers and certificate006/008 remain historical records.

## Original far field, complete resonances and all six axes

Scaling gives U_(rho K)(r_*e2;k,e1)=U_K(r_*e2/rho;rho*k,e1). A positive
whole-leaf margin is therefore a true original outer-wall nonzero witness.
PHYSICAL_CLOSURE_019.md proves its equivalence to inequality of the COMPLETE
complex far fields, the negative actual correlated pairing and positive
distance from the COMPLETE shell normal-trace image. No resonance or
multiplicity is excluded. Signed real coordinate permutations then carry
the fully covered e1 theorem to precisely{+/-e1,+/-e2,+/-e3}, with no
complex conjugation or altered incident coefficient.


## Executed closure

The exact checker coverage_union029 produced COVERAGE_LEDGER_068.json with all541 original new responsibilities fully covered and zero unpaid leaves. Its SHA256 is fe4143b39f3da463d02884569a1b08957c43124396b9ca7705f36e0383639de8. Complete physical values and strict margins are listed in COMPLETION_070.md. The root-managed independent review is the first remaining acceptance arrow.


The following supplemental implication has all six numerical premises discharged by the completed physical certificates listed above. It preserves the original ledger and supplies a direct global cross-check.

# Direct whole-target rectangular coverage cross-check

This is an author-checked analytic implication. It checks the supplied
coordinator/RECTANGLE_COVER_SIMPLIFICATION_030.md without treating that note
or its arithmetic checks as an independently accepted physical certificate.
The original1122-leaf ledger and all its carried evidence scopes are retained.

## Statement and exact hypotheses

Use the original K, D_rho, unit incident wave in direction e1 and complete
complex far fields. Import exactly the C155 small-ratio exclusion through
rho_new>3/4, the all-ratio low-frequency exclusion through k_new>29/2, and
its collision necessary condition

    k^2 R^2 > pi^2/(1-rho)^2+6,  R^2=(sqrt21-3)/2.

Assume, for each c=11,...,16, a completed certificate supplies epsilon_c>0
such that

    Re U_K(r_*e2/rho;kappa)>=epsilon_c
    for all rho in[3/4,5/6] and kappa in[c-1/2,c+1/2].

Then the original A158 inequality holds for e1 at every0<rho<1,
0<k<=20. Signed coordinate covariance gives exactly the other five axes.
The hypothesis about completed positive certificates cannot be replaced by
candidate fits, partial surface data or positive finite-field observations.

## Proof

Since (23/5)^2>21, R^2<4/5. Thus k<=20 implies k^2R^2<320.
If33/40<=rho<1, then0<1-rho<=7/40. The already proved pi>157/50 gives

    pi^2/(1-rho)^2+6
      >(157/50)^2*(40/7)^2+6
      =401734/1225
      =320+9734/1225 >320.

This contradicts the carried necessary collision inequality. In particular
rho=33/40 and k=20 are included in this exclusion, with strict slack.
No new assertion about arbitrary shell eigenfunctions is used: the energy
condition is applied only under the assumed far-field collision.

The other two C155 exclusions imply that every possible remaining original
parameter lies in the closed rectangle

    [3/4,33/40] x [29/2,20].

This is a conservative enlargement: the actual surviving inequalities on
the first three sides are strict. On this rectangle, positivity and
monotonicity of multiplication give

    87/8=(3/4)(29/2)<=kappa=rho*k<=(33/40)20=33/2.

The six closed bands have successive common endpoints23/2,25/2,27/2,29/2,
31/2 and union[21/2,33/2]. Since87/8-21/2=3/8>0, that union contains the
entire needed product interval including its upper endpoint. Moreover
5/6-33/40=1/120>0, so every such rho is in every certificate's rho range.
The transfer theorem's frequency limit is respected because
50/3-33/2=1/6>0.

At each remaining original parameter, choose any band containing its
kappa. Its assumed positive physical observation and the exact scaling
identity give

    Re U_(rho K)(r_*e2;k,e1)
       =Re U_K(r_*e2/rho;rho*k,e1)>=epsilon_c>0.

The true outer trace is nonzero, so exterior uniqueness and Rellich exclude
equality of the full complex far fields. A shared band endpoint belongs to
both adjacent closed certificates; no gluing of their coefficients is
needed because both compare with the same unique physical solution.
Signed real coordinate permutations preserve K, the unit incident wave,
the outgoing condition and all observation directions, proving the six-axis
claim. The full pairing and complete shell trace-image consequences then
follow from PHYSICAL_CLOSURE_019.md.

## Scope and reproduction

This gives a direct global coverage proof in addition to the detailed
ledger. It does not promote an unpaid band or alter any original leaf.
The C157 physical-box theorem is unnecessary for this alternative implication;
its six original ledger responsibilities and full carrying proof remain
documented in their exact original scopes. The new proof still requires the
actual six complete physical certificates and the applied C155 proof.

scripts/direct_cover_059.py checks the rational comparisons, complete closed
band union and source binding. Its output is an arithmetic check of this
analytic argument, not a new numerical surface/observation certificate or
independent acceptance.
