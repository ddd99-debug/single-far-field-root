# A2: the missing exponential contribution in the TWO source germs

AUTHOR_UNVERIFIED; FRESH_NOT_SUBMITTED; NOT_FORMALIZED.
This is a quantitative hostile test of the complex-direction route, with the
same original plane, both actual sources, the full shell, and fixed geometry.
It supplies a precise failed arrow and a weaker sufficient target than full
L2 regularity. It does not exclude a legal nested pair.

## 1. Complete hypotheses and objects

Use the hypotheses and orientations of DERIVATION_001. Let x0 be any real
point in D1, and put a1=q, a2=r. Write

    g1=S1q on D1,       g2=S2r on D2.

For an arbitrary full shell eigenfunction these are the same analytic germ
at x0 because S2r=S1q in D1. Restrict here to e in the subspace E_ent of A1
record 003: that common germ has an entire tempered Helmholtz continuation
f_e=H alpha_e, for an angular distribution alpha_e. No arbitrary shell
eigenfunction is asserted to lie in this subspace. The original physical
pair selects the precise continuation

    f_e(z)=p(z)=exp(ik d.z),        z in C3.                    (7)

The two real-space equalities g1=p in D1 and g2=p in D2 are exact. They
refer to mathematical single layers, not physical fields inside material.
All shell multiplicities, angular modes, and internal nodes remain present.

## 2. A direct atomic-growth discriminator

At z_t=x0-i t d, with t>0,

    f_e(z_t)=<alpha_e(omega), exp(ik omega.x0) exp(kt omega.d)>.
    exp(-kt) p(z_t)=exp(ik d.x0).                              (8)

The normalized plane amplitude has modulus one for all t. In contrast, if
alpha_e is L2, Cauchy-Schwarz and direct integration on S2 give the EXACT
bound

    exp(-kt)|f_e(z_t)|
      <= ||alpha_e||_2 [pi(1-exp(-4kt))/(kt)]^(1/2).            (9)

Indeed int_S2 exp(2kt omega.d)domega=4pi sinh(2kt)/(2kt).
For a bounded angular density b an even stronger direct bound is

    exp(-kt)|H b(z_t)|
      <= ||b||_infinity 2pi(1-exp(-2kt))/(kt).                 (10)

No distributional alpha is assumed to have either norm. More generally, for
a finite complex measure alpha, bounded convergence yields

    lim_t exp(-kt) H alpha(z_t)=exp(ik d.x0) alpha({d}).        (11)

This last formula is NOT asserted for arbitrary distributions; derivatives of
delta may contribute powers of t. The prescribed plane is exactly delta_d,
so (8) needs no regularity inference.

A sufficient two-wall conclusion would therefore be merely

    exp(-kt) f_e(x0-i t d) -> 0                                (TARGET)

for every compatible e relevant to the original plane. This is weaker than
proving alpha_e in L2, and it directly distinguishes the required atom.
An estimate uniform in e, if pursued, must be proved on the complete
distributional compatible space, not only on its already-L2 part.

## 3. Exact bound for any endpoint real-wall kernel evaluation

Here is the potential trap in trying to prove TARGET. Set

    Rj=max_{y in Gamma_j}|y-x0|,
    Aj=||aj||_L1(Gamma_j)/(4pi),
    w=y-x0, b=d.w,
    P_t(y)=(z_t-y).(z_t-y)=|w|^2-t^2+2it b.

For t>Rj choose ANY measurable square root rho_t(y) of P_t(y). Define only
an endpoint integral

    Bj(t)=int_Gamma_j exp(ik rho_t(y))/(4pi rho_t(y)) aj(y)dS.  (12)

The roots are nonzero for t>Rj. No claim is made that (12) analytically
continues the interior single-layer germ. Regardless of root choices,

    |rho_t(y)| >= sqrt(t^2-Rj^2),
    |Im rho_t(y)| <= t,
    |Bj(t)| <= Aj exp(kt)/sqrt(t^2-Rj^2).                      (13)

Proof of the second inequality: if rho=u+iv, then

    v^2=(|P_t|-(|w|^2-t^2))/2,
    |P_t|^2=(|w|^2-t^2)^2+4t^2 b^2
           <=(|w|^2+t^2)^2,

because |b|<=|w|. Thus v^2<=t^2. Also
|rho|^2=|P_t|>=t^2-|w|^2. These inequalities prove (13), including its
full source norms and exponential factor. There is no mode truncation,
large-t replacement of k, or discarded remainder in (13).

If one were allowed to replace f_e(z_t) by either Bj(t), then (13) would
prove TARGET. That replacement is the precise unsupported step.

## 4. Why separated walls do not license that replacement

The germ is initially represented near x0 by the branch of the kernel that
is positive at real separation. But the imaginary path encounters null
kernel loci on EACH wall. To see this geometrically, fix any real unit
v perpendicular to d. Since x0 lies in each bounded open Dj, let tj(v)>0
be the first exit distance of x0+s v from Dj. Then

    yj=x0+tj(v) v is in Gamma_j,
    P_{tj(v)}(yj)=0.                                         (14)

Strict nesting implies t2(v)>=t1(v)+delta, with delta as in record 001.
The kernel crossings are thus genuinely separated on this ray. Formula
(14) does not assert that the continued SOLUTION has a singularity: (7)
shows precisely that it does not. It asserts that a justification based on
pointwise continuation of an unchanged real-wall kernel has crossed its
singular locus and requires a separate argument. Smooth real-wall densities
do not supply an analytic surface deformation or a contour residue theorem.

The issue cannot be repaired by simply picking the other square-root branch
at the endpoint: bound (13) holds for EVERY branch choice. The missing
contribution is therefore more than a branch sign in the endpoint integral.

## 5. The exact TWO-source continuation deficit

For e in E_ent define, without giving it an unproved contour representation,

    Jj(t)=f_e(z_t)-Bj(t),       t>max(R1,R2).                  (15)

Jj is a continuation deficit by definition, not an assumed residue formula.
Because both complete source germs continue to the same f_e,

    J2(t)-J1(t)=B1(t)-B2(t),
    exp(-kt)|J2(t)-J1(t)|
      <= A1/sqrt(t^2-R1^2)+A2/sqrt(t^2-R2^2).                (16)

This is the quantitative consequence of retaining BOTH separated walls.
It controls their difference and leaves their shared leading growth intact.
For the actual prescribed plane, (8), (13), and (15) give separately

    |exp(-kt)Jj(t)-exp(ik d.x0)|
       <= Aj/sqrt(t^2-Rj^2),                                 (17)

and in particular

    |Jj(t)| >= exp(kt)[1-Aj/sqrt(t^2-Rj^2)]                   (18)

whenever the bracket is positive. Thus under the hypothetical same-data pair,
both source continuation deficits necessarily carry the SAME nonzero leading
exponential coefficient. Their difference tends to zero after normalization,
just as (16) requires. There is no inconsistency.

This pinpoints the failed two-source inference:

    J2-J1=O(exp(kt)/t)  DOES NOT IMPLY
    J1=o(exp(kt)) or J2=o(exp(kt)).                           (FAILED ARROW)

The common term that this subtraction removes is exactly the prescribed
incoming atom. This is not a free-source construction: (17) uses the original
unit p, the actual q and r, and their same-germ relation. The conclusion is
conditional on the hypothetical pair, not a claim that such a pair exists.

## 6. Real-source version without an antiunitary rederivation

A1 record 002, read in full, gives the selected real shell components and
their real source pairs. Its equation (7) states that their continued germs
are cosine/sine plus a smooth Herglotz correction. Using only that displayed
interface and bound (10), the cosine component has

    exp(-kt) f_R(z_t) -> exp(ik d.x0)/2,

and the sine component has

    exp(-kt) f_I(z_t) -> exp(ik d.x0)/(2i).                    (19)

Both limits are nonzero. Applying (12)-(16) to EACH of those two real
correlated normal pairs shows that the same missing common exponential
contribution persists for real sources. Reality alone does not delete it.
This subsection uses A1's exact real-component interface as an AUTHOR
dependency; it is not an independent reconstruction of that interface, and
it is not needed for the independently derived complex-source (17)-(18).
It does not repeat the antiunitary closure or infer L2 from finite dimension.

## 7. Strongest next estimate, and exact scope of the result

The first open arrow can now be stated in source terms, with no inverse,
near-root, chosen angular cutoff, or arbitrary density sign:

    actual paired shell normals + entire prescribed-source compatibility
       => exp(-kt) J1(t) -> 0.                               (OPEN)

The same statement with J2 is equivalent by (16), and either is equivalent
to TARGET by (13). A concrete sufficient quantitative version is

    |J1(t)| <= C_{D1,D2,k,x0} exp(kt)(1+kt)^(-epsilon)
                 (||q||_L1+||r||_L1),  epsilon>0,             (UNPROVED)

on the complete compatible class. Its geometry constant may depend on the
fixed actual pair; no uniform geometry or small-gap stability is asserted.
No such estimate has been derived. Merely controlling J2-J1 cannot replace
it: the exact retained common exponential term in (17) is the obstruction.

Scope limitations: strict nesting, not general intersection or CB coverage.
The full shell and both full walls are used; no hidden fluid, resonance,
outgoing source tail, or original unit amplitude has been removed. Rj are
fixed enclosing distances used in a bound, not searched or altered radii.
There are no numerical scans, physical counterexample searches, new model
roles, external citations, or inferred foreign acceptance.

Reproducibility: integrate exp(a omega.d) on S2 for (9)-(10); apply bounded
convergence only for finite measures in (11); verify the two scalar root
inequalities for (13); use the actual shared entire germ for (15)-(18).
All displayed formulas retain the complete layers or their explicitly
defined deficits, so no unrecorded multipole tail is suppressed.

Terminal verdict: CHECKPOINT.
