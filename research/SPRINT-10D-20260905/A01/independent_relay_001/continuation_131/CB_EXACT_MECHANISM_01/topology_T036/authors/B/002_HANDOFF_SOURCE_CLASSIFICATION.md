# B002 — actual-source classification at an availability boundary

AUTHOR calculation, J036/v1. All coefficients below are constants on their cells. No new geometry is substituted. Smooth patches are relatively compact and lie away from cell edges. L=Delta+k².

## Statement

Let P be a nonempty open patch of Gamma1=boundary(SD), contained in G0=G_D and in the proposed target fluid G2. Its plus side is the true fluid of SD; its minus side lies in SD. U0 is therefore defined through P, while U1=U composed with S is defined only on the plus side, with U1=0 and actual q1=partial_n U1 on P. Here n points from SD into its fluid.

Suppose the candidate expressions are

    Vplus=cplus U0+dplus U1,
    Vminus=cminus U0.

They form a source-free Helmholtz field across P if and only if

    (cplus−cminus) U0|P=0,
    (cplus−cminus) partial_n U0+dplus q1=0.       (B.1)

If dplus is nonzero, necessarily cminus−cplus is nonzero, and, with a=(cminus−cplus)/dplus,

    U0|P=0,  q1=a partial_n U0,  U1=a U0 on H,    (B.2)

where H is the connected component of G0 intersect G1 adjoining P. The last statement does NOT refer automatically to its unbounded component. Conversely the full Cauchy equality in (B.2) suffices locally. For normalized rows cminus=1 and cplus+dplus=1, a=1. Reversing orbit indices gives the other handoff orientation.

## Proof using the actual source

Integration by parts in the two half-charts gives

    <LV,phi>=integral_P ([partial_n V]phi−[V]partial_n phi).

Both traces can be prescribed independently by smooth test functions, so their zero values are necessary and sufficient. The zero trace of U1 gives (B.1).

The actual q1 cannot vanish identically on any nonempty relatively open wall patch. Indeed extend U1 by zero only through its OWN wall as a mathematical H1 function W1. In a ball meeting only this patch, Green's identity gives LW1=q1 delta_P. If q1 vanished there, W1 would be a homogeneous Helmholtz distribution across P, hence smooth and analytic by local elliptic regularity/harmonic lifting. It vanishes in the material half-ball and therefore also in a fluid open set. Continuation in the connected OWN exterior forces U1 identically zero, contradicting U1=p+O(1/r), |p|=1. This argument allows isolated and lower-dimensional normal zeros; it is not pointwise nonvanishing.

Thus dplus nonzero and cplus=cminus are impossible. Dividing only by the nonzero CONSTANT cminus−cplus gives U0|P=0 and q1=a partial_n U0. The difference U1−a U0 has zero value and normal on P from the plus side. Extending this difference by zero across P creates no distributional source, so the same local regularity/continuation argument gives equality in a plus-side open set. Interior analyticity propagates it through precisely H. No U1 is evaluated inside SD. U0 supplies the mathematical analytic continuation of U1 through P only after the full matching has been proved.

## Source normalization at infinity versus hidden components

If H is unbounded, then a=1 follows from U1−aU0=(1−a)p+O(1/r)=0 along rays. In FF4 this further gives equality of ALL reflected far-field modes. If H is bounded, this inference is unavailable: neither arbitrary a nor equality has been realized, but the original plane cannot be compared at infinity inside H. Under the specified row-sum-one rule, a=1 already follows algebraically on either type of component.

An unchanged coefficient of the surviving field cannot accompany disposal of a nonzero disappearing summand. This is a source-specific obstruction, using the actual complete normal q1 rather than a free interface density. A vanishing wall value alone leaves the genuine single-layer source dplus q1.

## What this does and does not pay

Paid: exact classification of a regular one-field availability loss for the SAME J036 pair. It sharpens ordinary seam matching by using actual-source non-silence.

Unpaid: a hidden overlap component on which the actual fields satisfy (B.2), its connection to a complete candidate target exterior, and a complete smooth complex zero wall for that target. Lack of a seam inverse is not an exclusion. There is no global coefficient-constancy claim, and no appeal to C077's inaccessible component as an existing J036 realization.

No review or service acceptance is attached. Scope is the local regular handoff; simultaneous two-wall contacts and arbitrary rough partitions require separate weak analysis.
