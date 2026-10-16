# Two-kernel periods of the actual physical scattered source germ

AUTHOR_RESEARCH, not in packet003 and not independently reviewed. This is
a new direct attempt. Coordinator KERNEL_PERIOD_SCOPE_009 was read in full.
The three incidences q_y(v), q_a(v), and q_y(a) are distinguished below.
No universal two-dimensional space of all branches is asserted.

## 1. The closed two-kernel period, with both lifted roots

Let C be a compact oriented piecewise smooth CLOSED real two-cycle in the
common source cover where

    r_y^2=(y-v).(y-v)!=0, r_a^2=(v-a).(v-a)!=0.

It includes the actual chosen roots, not merely its projected source chain.
For fixed signs sigma,lambda in {+1,-1}, put

    F_C(y,a)=integral_C alpha_y,sigma[Phi_lambda(v-a)],
    alpha_y,sigma[f]=i_(f grad_v Phi_sigma(y-v)
                         -Phi_sigma(y-v) grad_v f) Omega_v.       (KP1)

Both kernels solve the SAME Helmholtz equation in v off their divisors;
therefore this FULL two-form is closed. Near any base pair (y0,a0) with
these compact-cycle gaps, keep the projected cycle fixed and continue both
roots. This gives a holomorphic period in all SIX complex parameters.
It solves (Delta_y+kappa^2)F_C=0 by differentiation under the compact cycle.
No moving-source cutoff or unpaired boundary is present in (KP1).

## 2. Why each LOCAL period is radial

Consider a simultaneous small complex translation of (y,a,C). The dot
products, source gradients and volume form in (KP1) transform covariantly,
so the translated integral equals the original one. At the NEW parameters,
the translated source cycle is homotopic to the original fixed source
cycle by a small translation. Compactness and BOTH original gaps keep this
homotopy away from both divisors. The root lifts match by continuity.
Closedness and Stokes therefore identify these two integrals. Thus

    F_C(y+h,a+h)=F_C(y,a) locally.                         (KP2)

The same argument applies to a small complex orthogonal transformation
T with determinant one, simultaneously acting on y,a,v. It preserves the
BILINEAR dot, Euclidean gradient contraction and complex volume. The
source homotopy is again small and nonincident, with the SAME two lifts.
Hence

    F_C(Ty,Ta)=F_C(y,a) locally.                          (KP3)

This is an argument about local holomorphic periods of a fixed lifted
cycle, not an assertion of global constancy of arbitrary cycle labels.
The kernel-only homotopy is allowed in its explicit two-kernel cover;
it is not a continuation of an unknown physical source field outside its
paid domain. The actual source insertion comes later.

(KP2) makes F a local function of x=y-a. If x.x!=0, the tangent space to
the complex orthogonal orbit consists of all h with h.x=0: explicitly
A=(h x^T-x h^T)/(x.x) is skew and Ax=h. Thus (KP3) makes F=f(q),
q=x.x, locally. Its Helmholtz equation is exactly

    4q f''(q)+6f'(q)+kappa^2 f(q)=0.                     (KP4)

Choose a local nonzero square root r=sqrt(q). The full solution is

    F_C(y,a)=A_C Phi_+(y-a)+B_C Phi_-(y-a),               (KP5)

where A_C,B_C are constants on THIS parameter germ and the displayed radial
root is fixed. This follows by the elementary radial ODE, not a new global
branch classification. If r is used as coordinate, the Wronskian is

    W=Phi_+ partial_r Phi_- - (partial_r Phi_+)Phi_-
      =-i kappa/(8pi^2 r^2)!=0.

The constants are explicitly

    A_C=[F_C partial_r Phi_- -(partial_r F_C)Phi_-]/W,
    B_C=[Phi_+ partial_r F_C -(partial_r Phi_+)F_C]/W.     (KP6)

Here partial_r F_C=(x/r).grad_y F_C. Thus they can be determined from TWO
finite actual kernel integrals on one specified compact lifted cycle.
Their finiteness follows from its measured gaps, area/Jacobian and kernel
derivatives. No unknown analytic norm of a continued obstacle density has
been substituted for a proof. They are not claimed to be integers.

## 3. Explicit hostile tests of the local formula

For a real sphere C with the positive roots, Green identity gives:

* If C encloses y but not a, F_C=-Phi_lambda(y-a).
* If C encloses a but not y, F_C=+Phi_sigma(y-a).
* If C encloses both, F_C=Phi_sigma(y-a)-Phi_lambda(y-a).
* If it encloses neither, F_C=0.

The signs follow from L Phi=-delta and the material-to-outside orientation.
These examples check the full double layer and show that the coefficients
can change between parameter regions separated by either kernel incidence.
They must NOT be carried through those regions by merely saying 'constant'.
If the period is analytic across q_y(a)=0, its radial coefficients on a
connected lifted neighborhood must cancel the singular combination:
A_C+B_C=0. The regular combination Phi_+-Phi_- is entire in q. This
condition is not automatic when the two-kernel cycle gaps fail before that
coalescence. The enclosing-one-source sphere explicitly tests that failure.

For an ENTIRE plane p the full period on a real sphere enclosing y is
-p(y). Such a cycle can follow y to infinity, so there is no general
O(1/z) theorem for full Green periods of an arbitrary Helmholtz field.
The SCATTERED source representation below is essential.

## 4. A paid actual source domain for the fixed reference

Define the explicit open complex domain

    Omega_K={v=x+i xi: x in G_K, ||xi||<dist(x,closure K)}.       (KP7)

For every original REAL source a in Gamma_K,

    Re q_a(v)=|x-a|^2-||xi||^2
       >=dist(x,closure K)^2-||xi||^2>0.                      (KP8)

Thus one principal root works simultaneously for EVERY a. The actual
physical scattered field has the genuine fixed-real-source identity

    s_K(v)=-<gamma_K(a),Phi_+(v-a)>, v in Omega_K,             (KP9)
    s_K^sharp(v)=-<bar(gamma_K(a)),Phi_-(v-a)>.

These are full holomorphic fields: the real exterior identities extend
through the displayed source gaps, and Omega_K is connected by contraction
of the imaginary part followed by paths in G_K. On any specified compact
subset, the minimum in (KP8), the maximum source distance and actual N_K
give the same explicit C0,C1 bounds as packet002. No analytic collar through
Gamma_K is imported. A different continued source sheet is NOT identified
with (KP9) merely because its projection belongs to the same coordinates.

Let now the closed lifted cycle C lie in Omega_K in its SOURCE projection,
and let q_y(v) be nonzero on it. At a sufficiently far target y0=QY(Z),
Z>48 max(1,R_D), every q_(y0)(a), a in Gamma_K, has positive real part too.
Here R_D>=1 is the real competitor radius if that application is used;
for the pure reference period Z>48 suffices.

Compactness of C times Gamma_K in (KP8) gives a STRICT uniform positive
minimum for q_a(v), not just separate pointwise nonvanishing. Compactness
of Gamma_K and the far target bound give the same for q_y(a). Choose a
connected complex neighborhood U of Gamma_K and a full target ball B_y
where these inequalities persist. The SAME principal r_a(v) and principal
sqrt(q_y(a)) work on ALL of B_y times U. The given r_y(v) also continues
on B_y. This explicitly pays BOTH kernel incidences and the radial root.

On this connected parameter domain the locally constant coefficients of
(KP5) agree on overlaps by the nonzero Wronskian and the common radial
root. They are consequently ONE pair A_C,B_C for the ENTIRE original
source wall. This is where connectedness and the uniform source geometry
are used. It is not a consequence of the radial ODE alone and is not claimed
across q_y(a)=0 or a source-root obstruction.

## 5. Actual full-Green period reduction and a paid tail

Insert (KP9), including its source derivatives, into the FULL form:

    Pi_C(y)=integral_C alpha_y,+[s_K].

The uniform gaps of section 4 justify differentiating and interchanging
the compact source integrals (gamma_K is the actual smooth real trace).
With lambda=sigma=+ in (KP1), one obtains the exact full-germ identity

    Pi_C(y)=-A_C S_+gamma_K(y)-B_C S_-gamma_K(y) on B_y.        (KP10)

The original gamma_K is never replaced by a free density. Its actual
source positions and root branches are retained. The same proof, now
lambda=sigma=- and using s_K^sharp BEFORE restrictions, gives

    Pi_C^sharp(y)=-A_C^sharp S_+bar(gamma_K)(y)
                         -B_C^sharp S_-bar(gamma_K)(y).      (KP11)

No relationship between these two coefficient pairs at the same complex
target is assumed. The source cycle/lift for each full germ must actually
be supplied. The constants are finite from one finite specified cycle and
(KP6); no uniform bound on a future moving cycle is assumed.

The right sides of (KP10)-(KP11) have a paid full-variable continuation
along the FAR quartic ray, using the original real reference sources and
their explicit principal-root gap. They therefore continue these actual
period GERMS without extrapolating their original cycle representation.
Packet002's actual-source bound yields, for z on that tail,

    |Pi_C(QY(z))| <= (|A_C|+|B_C|) B_K/z,
    |Pi_C^sharp(QY(z))|
                       <=(|A_C^sharp|+|B_C^sharp|) B_K/z.     (KP12)

This is a new proposed actual-period estimate. It needs only the finite
cycle and the paid representation (KP9) at ONE far target ball. It does
not need reset to the original real cycle or a uniformly bounded geometric
cycle for all later z. The coefficients cannot be copied to an unrelated
source sheet, a parameter component across incidence, or a different cycle.

## 6. Exact relative-wall application, and the remaining finite step

Suppose a genuinely constructed continuation of the original zero wall
germs reaches ONE far ball B_y as above. Suppose its difference from a
complete real Gamma_D source germ is a finite sum of CLOSED lifted cycles
C_j in Omega_K, carrying the SAME actual s_K or s_K^sharp forms from
legitimate visible comparisons. Every lifted boundary must match. This is
actual geometric/data input; it is not assumed for all equal-data pairs.
For example, leaving a connected real source complement unchanged allows
its tail root to fix one sign sigma on all real patch boundaries; extending
this sign over the real disks then gives the required closed differences.
Connectedness of CB alone does not pay a disconnected complement or an
unmatched source boundary.

Apply (KP10)-(KP12) to each of the finitely many actual cycles. The original
field in that far ball is then p plus a finite linear combination of actual
S_+gamma_D,S_-gamma_D,S_+gamma_K,S_-gamma_K. Its full sharp has the original
p^- plus the corresponding conjugate-density source terms. All of those
terms have paid O(1/z) tails. The initial zero restrictions propagate to
these explicitly continued far germs, and p p^-=1 gives a contradiction.

Thus the route cannot reach the far gate using only these paid physical
reference source sheets and matching closed relative cycles. This is an
actual source-period obstruction connected to the original wall; it does
not assert that such a finite transport always exists. The new reduction
removes the need to RESET or geometrically freeze a later cycle, once this
one finite far gate has really been reached. It does not remove that gate.

The same calculation can be made using an actual exterior TWO-trace
representation, with original-source derivatives retained. Therefore this
period mechanism alone is not a specifically sound-soft distinction from
an offset surface. The next concrete AS1 test must address that limitation,
rather than label (KP12) a proof of general uniqueness.

## 7. First open arrow and exclusions

First open arrow: use the actual zero-wall/AS1 condition to pay the finite
transport to that far gate through required hidden or strictly nested
incidences, or refute a proposed way to do so. Local actual analyticity on
an offset does not provide it. Source cycles may leave (KP7); their actual
field may continue on a branch for which (KP9) fails; or the two-incidence
and lifted-boundary requirements may fail.

This journal is not a universal classification of physical monodromy.
It does not promote scalar radial reduction to a global two-dimensional
branch space. No all-Q domain, source-density continuation across an
unpaid sheet, global novelty or T_Q1 conclusion is claimed. It remains
AUTHOR_RESEARCH pending detailed hostile checks and any later separate
frozen packet; packet003 review does not include it.
