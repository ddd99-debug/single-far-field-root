# Whole-shell regularization of the actual signed gauge

Root exposed mathematical derivation, heartbeat1152,2026-10-11.
AUTHOR / UNVERIFIED. Same original strict-N pair, Goal and fixed data.
This supplements MAIN21 and the EXISTING max12 question without new
dispatch or any interference with max12's sole native acceptance slot.
Dependencies: actual LU=Lv_h=0, complete source formula and both-wall
Dirichlet data of accepted ccec/9777. No external theorem is imported.

## 1. A nonsingular quotient on the complete original shell

Let Omega=D_+\closure(D_-), U the original total field, v=v_h the SAME
actual real smooth inner-wall control response, and L=Delta+k^2.
Keep every interior zero of U and both complete original walls. For
eta>0 define on the entire closed shell

 D_eta=|U|^2+eta^2,
 f_eta=v bar(U)/D_eta,
 J=Im(bar(U)grad U),
 R_eta=2eta^2{grad bar(U).grad(v/D_eta)-k^2 f_eta}.            (1)

All are smooth for each eta>0. There is no assertion of uniform bounds
as eta tends to0. In particular f_eta is a mathematical test, not a
new outgoing physical field. Its trace on BOTH walls is exactly zero,
because the ORIGINAL U vanishes on both, so f_eta is in H_0^1(Omega).
The geometry, source h and observed data are unchanged.

The following is an EXACT identity valid even at U=0:

 div(D_eta grad f_eta)+2i J.grad f_eta=R_eta.                (2)

Proof. Put n=v bar(U), A2=|U|^2 and D=D_eta.
D grad f=grad n-f grad A2. Consequently
div(D grad f)=Delta n-grad f.grad A2-f Delta A2.
The PDEs give Delta n=-2k^2n+2grad v.grad bar(U) and
Delta A2=2|grad U|^2-2k^2 A2. Also
-grad A2+2iJ=-2U grad bar(U). Thus the left side of(2) is

 2grad bar(U).(grad v-f grad U-U grad f)-2k^2eta^2 f
 =2grad bar(U).grad(v-Uf)-2k^2eta^2 f.

Since v-Uf=eta^2 v/D, this is precisely(1). No division by U,
zero-set deletion, local phase choice, normal-series convergence or
extra assumption on U was used.

The complete original-source expression is

 R_eta(x)=-2eta^2 integral_Gamma- h(y)q(y)
    {grad bar(U)(x).grad_x[P(x,y)/D_eta(x)]
                              -k^2 bar(U)(x)P(x,y)/D_eta(x)}dS_y. (3)

This formula holds in the open shell by the actual Green representation.
At the inner wall the derivatives/limits are the actual smooth solution
traces, NOT unjustified absolute integrals of singular boundary kernels.
For compact subsets separated from Gamma_- derivatives pass under the
integral in the ordinary way. No source component or original wall is
removed by this distinction. The global proof of(2) uses the smooth v.

## 2. Global signed energy with every zero retained

Multiply(2) by bar(f_eta), integrate on the FULL original Omega, and
take real parts. The boundary term is zero for each positive eta,
because f_eta itself is zero on both walls. Write f_eta=a_eta+i b_eta.
The exact finite identity is

 integral_Omega D_eta |grad f_eta|^2
   =2 integral_Omega J.(b_eta grad a_eta-a_eta grad b_eta)
                         -Re integral_Omega bar(f_eta) R_eta.       (4)

All terms are ordinary finite integrals for eta>0. This supplies a
global regularized topology for MAIN21 without assuming U nonzero.
Neither term on the right is claimed small or assigned a favorable
sign. The factor eta^2 in(1) does NOT justify R_eta->0 in the topology
of the last pairing: grad(v/D_eta) and f_eta may blow up at both walls
and every interior zero.

For a real smooth psi the same proof gives the more local exact form

 integral psi^2 D_eta |grad f_eta|^2
  =-2Re integral psi D_eta bar(f_eta)grad f_eta.grad psi
   +2 integral psi^2 J.(b_eta grad a_eta-a_eta grad b_eta)
   -Re integral psi^2 bar(f_eta)R_eta.                      (5)

Its boundary term again vanishes. Thus a chart probe can be made without
changing the physical shell, and every artificial cutoff term is explicit.

## 3. Boundary fluxes have not been deleted by the zero test trace

With normals pointing out of each material,
v|Gamma_-=-h q, v|Gamma_+=w_h, and U=0. Directly from(1),

 D_eta partial_nuOmega f_eta =
   h |q|^2 on Gamma_-,
   w_h bar(r) on Gamma_+.                                  (6)

This is independent of eta; the shell inner normal is -nu_-.
The phase constraint h in ker A makes the outer expression real, but
does not make it zero or determine an interior current norm.

Since div J=0 and f_eta=0 on the complete boundary,
integral J.grad f_eta=0. Integrating(2) without a multiplier gives

 integral_Omega R_eta
       =integral_Gamma- h|q|^2+integral_Gamma+ w_h bar(r)=0.  (7)

The final equality is exactly the accepted complete Green pairing
with e=bar(U). It is inherited, not a new source-annihilation result.
A vanishing UNWEIGHTED integral R_eta does not imply
Re integral bar(f_eta)R_eta=0 in(4). No such cancellation is supplied.
Similarly every actual translation must be tested in the TWO signed
terms together; N11 already shows why separate absolute bounds can fail.

The first unpaid estimate is now explicit on the whole domain:
control the JOINT right side of(4) or(5), including the weighted source
remainder(3), strongly enough to annihilate the real divisor moments
M_j on H0. The derivation supplies a complete regularized identity,
not that estimate, a nonzero remainder, a path, or original-pair
exclusion. H0 versus full L2 kernel and arbitrary factor charts remain.


## 3a. Exact comparison with MAIN22 and the missing wall counterterm

After writing(1)--(7), root read the complete exposed MAIN22. It uses
the SAME f_eta but coefficient a=|U|^2 in its divergence operator,
whereas(2) uses D_eta. These are consistent, different exact identities:

 R_D=R_a+eta^2 Delta f_eta,
 E_D=E_a+eta^2 integral|grad f_eta|^2.                       (8)

Here R_D is(1) and R_a is MAIN22(1). Neither residual may be omitted.
Integration by parts of the extra Laplacian gives the second relation
with its correct sign in the signed identities.

There is a sharp diagnostic for the extra term and the whole D energy.
On a compact NONCRITICAL original-wall patch, write inward normal n>=0,
U=n r_in+O(n^2), v=w+O(n), c=|r_in| bounded away from zero. Let
psi>=0 be a smooth fixed collar weight. No assertion about all critical
zeros is needed or made. Put x=cn/eta. Then

 partial_n f_eta =
  c w exp(-i arg r_in)/eta^2 *(1-x^2)/(1+x^2)^2+lower terms.

Consequently the complete local D-weighted limit is

 eta integral_collar psi D_eta|grad f_eta|^2 dV
     -> (pi/4) integral_wall psi(y,0)|r(y)||w(y)|^2 dS.     (9)

Indeed the leading one-sided integral is
integral_0^infinity (1-x^2)^2/(1+x^2)^3 dx=pi/4:
x=tan(theta) turns it into integral_0^(pi/2)cos^2(2theta)dtheta.
For a rigorous dominated limit, shrink the fixed collar so
c0 n^2<=|U|^2<=C0 n^2. Smooth actual data give
|partial_n f_eta|<=C/(n^2+eta^2) and
|grad_tan f_eta|<=C n/(n^2+eta^2).
After multiplying by eta D_eta and rescaling, the normal energy has
majorant C/(1+x^2); the tangential energy contributes O(eta).
The normal Taylor limit holds uniformly on bounded x intervals.
These bounds prove the expanding-tail limit and include the actual
metric Jacobian. The argument applies to either original wall.

MAIN22 separately gives the |U|^2-weighted constant pi/8. Equivalently
the extra eta^2 gradient term in(8) contributes the remaining pi/8,
since integral_0^infinity(1-x^2)^2/(1+x^2)^4 dx=pi/8.
There is no contradiction between the two formulas.

For an ACTUAL common translation, w=-r(b.nu_+) on Gamma_+.
A fixed noncritical patch and b with b.nu_+ nonzero give a strictly
positive coefficient in(9), hence the full D energy is at least c/eta.
This happens although all true divisor remainders of the translation
vanish. It disproves a uniform bound for this unrenormalized energy
even on liftable controls. The signed source/current identity is
therefore a usable exact starting point only with correctly justified
wall/interior-zero counterterms or a cancellation estimate adapted to
the divisor moments; uniform positivity alone cannot supply them.
This is a method limitation, not a nonliftable control or an N theorem.

## 4. X scope audit: why a diagonal renormalization cannot fix this majorant

This paragraph is an exposed corollary of the CURRENT UNVERIFIED X14
finite formulas, not a new accepted fact. X14 now combines all five
cosine shifts and proves a factorial subpath for the absolute-edge
majorant P=(I-|K|)^-1 when epsilon!=0,a1!=0 in its strict-cone model.
The assertion is NOT factorial growth of the actual signed solution.

For any nonzero diagonal change a_v -> d_v a_v, an edge becomes
K'_(v,u)=d_v K_(v,u)/d_u. Along any finite path from u to v, its absolute
product is EXACTLY |d_v/d_u| times the old absolute product, by telescoping.
Hence the same equality holds for the complete nonnegative path sum.

If this change and its inverse have at most exponential growth in degree
and |frequency| (as a bounded invertible change between fixed positive
analytic radii/strips does), along X14's constant-frequency tail
v_J=(p0+6J,ell_*) the endpoint factor is bounded below by c exp(-C J).
Multiplying its positive lower bound B(6c_*rho^6)^J J! by that factor
still diverges for every positive rho. Thus a diagonal change equivalent
up to fixed analytic-radius/strip losses cannot repair THIS absolute-path
proof method. A factorial diagonal weight would instead change the target
to a weaker Gevrey topology.

This does not exclude a non-diagonal triangular/block change, signed
path summation, or analytic actual fields. The exact identity
Eraw=(I-Q)Ered must also transform the source; reversing it without
bounds is not an analytic estimate. Existing X14 should continue with
the correlated signed transfer columns, not be restarted by this note.
General X/CB/SC remain OPEN.

## 5. Reading, acceptance and original clock

Root read the complete N11 v2, its natural report/consumer/reading ledger,
the current X14 full-cutoff/cosine/supplement proofs, MAIN19/20/21 and
N12 task. N11 v1 is retained as history with an author diff; no new claim
of a full separate v1 review is made.

For MAIN19's new EXTERNAL dependency root opened the authors' PDF and
read local original Theorem2.7.1 and its printed proof, analytic-class
definitions(1.16)--(1.19)/extension paragraph and ParticularCase2.2.8.
The preceding induction lemmas were not all reconstructed. This is a
standard theorem invocation, not a freshly proved external theorem.
It applies to ACTUAL analytic own-wall germs only; it cannot make
general smooth X analytic or prove the inverse seed synthesis map.

Native max12 now owns the one submission turn for the coherent full N11
candidate; do not overlap it. Full Goursat v2 remains queued afterward.
All new material here is UNVERIFIED. Original T0 and hard stop
2026-10-11T14:21:05.888300UTC unchanged; no new actor, Goal or stage.
