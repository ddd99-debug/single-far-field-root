# Actual nonlinear second-phase attempt and its boundary

## What was tested

For the finite family in REAL_PAIR_AND_FIELDS.md, each real parameter change triggers a fresh solve of the inner whole-wall -p problem. An81-ray complex residual vector was used in a bounded damped least-squares update with nine real shape controls. Both real and imaginary parts are always present. The24 accepted finite updates are preserved exactly in optimization_v1.json and its jsonl progress log. The finite solver's matrices and derivatives are an algorithm, not a claimed full function-space inverse.

At each endpoint, the diagnostic for the unavailable second real direction is

    R_perp=Im(conj(q)F)/|q| when |q|>=1e-8,

where q is the normal derivative of the inner response on the current complete outer wall. At samples below that cutoff the code retains |F| as the diagnostic and the full Re F,Im F equation in the optimization. No sample lower bound for |q| is promoted to whole-wall nonvanishing.

The same-grid401-point endpoint checks give R_perp RMS .78337396589 initially and .59167135517 finally. Its maximum at the endpoint is1.41447859608. This is not a solved second phase. The method did not provide a smallness threshold under which the complete true residual can be iteratively removed.

## Concrete nonlinear cost

Along the stored piecewise-linear control path all materials stay in the exact same positive-gap SC box. The dimensionless scaled-parameter path length is5.10800277 (diagnostic). More meaningfully, exact decimal-rational total-variation bounds prove

    integral ||normal_speed_-||_infinity dt <6.989/k,
    integral ||normal_speed_+||_infinity dt <8.233/k.

The source coefficients are not included as controls; they are recomputed responses. These path costs are finite but large compared with the modest residual improvement. No summable cost or contraction estimate follows.

## Strongest physical countertest

The lead's classical identities were checked with two separately solved fields:

    integral Im(conj(q)F)=0,
    integral Im(conj(q_plus)F)=k/(16pi^2)||f_--f_+||^2.

For k=1 scaling, the second moment increases from336.3812920194 to390.6638644291 when computed from the complete numerical far-field functions. The direct boundary moments agree to about2.3e-12 and1.6e-9 respectively. The first moment is about1.2e-13 and-7.8e-10. These are numerical consistency tests only, with the full4pi normalization included.

Thus this finite real update improves the sampled angular trace objective while worsening the physically distinguished mismatch objective. It cannot be described as evidence of approach to a same-data zero. This is not a general mathematical monotonicity counterexample because the field errors are uncertified; it is strong diagnostic evidence against the chosen mechanism at these states.

## Whole-wall real adjustment countertest

To test whether the finite outer P0..P4 controls alone caused the problem, a stronger relaxation allows an independent radial gap on each of81 rays, in[2.3,5.5]. A49-point bracket search followed by22 golden-section refinements chooses small |U_-| values separately. The result is only a relaxed numerical comparison, not a proven global minimum or all-angle lower bound.

At the initial and final inner shapes the relaxed trace RMS values are.69769546 and.52759642, and the maxima are1.02247611 and.96863666. At the latter,62/81 chosen gaps are range endpoints and adjacent choices jump almost3.2. At an interior smooth stationary point the actual radial identity Re(conj(partial_r U)U)=0 would hold; the endpoint choices do not even satisfy that equation. No unique smooth global branch, whole-wall collar monotonicity, nonvanishing derivative or legal assembled outer wall has been established. Optimizing each ray is therefore not the missing one-phase construction.

## Tail and error boundary

Source/ring resolution and source placement changes produced stable outer diagnostics, but the following implication remains unsupported:

    sampled inner residual + resolution agreement
        => rigorously bounded WHOLE true field error on the outer wall.

A complete estimate must bound the whole inner boundary residual in a trace norm, the ring quadrature/azimuthal alias error, and the actual exterior solution operator into the needed outer C1 norm. None has been certified here. Merely having a finite theoretical forward bound is insufficient. For example, a true RMS decrease would require a total rigorous error budget below the observed.19047 decrease; no such budget is claimed. Normalized phase estimates further need genuine q control or nondividing formulations. There is no truncated-tail root, threshold, degree or right inverse.

First open arrow: controlled nonlinear elimination of the WHOLE actual second-phase residual at a legal, distinct, positive-gap endpoint.
