# One targeted joint test after the fixed-outer hostile result

This addendum continues the same bounded A role. It does not contradict the lead's fixed-outer obstruction, and it adds no broad optimization or new family. All values remain UNCERTIFIED.

At the already specified initial two-lobe pair, compute four actual-inner response derivative columns K_j by central differences of fresh whole-inner-boundary MFS solves, evaluated at FIXED current outer points. The inner parameter scales are(1,.2,.2,.15). The outer q is the normal derivative of that same inner field, not q_plus and not a radial derivative. This removes an otherwise invalid double count from the coupled radial parametrization.

The sampled real projected equation is

    Im(conj(q)[F+sum_j xi_j K_j])=0.

The code retains both real equations at any |q|<1e-8 sample. Here the sampled minimum was.170421; this is not a whole-wall certificate. Solve the real four-column least-squares problem for this particular residual, then recover the unrestricted sampled real normal displacement

    h_+=-Re(conj(q)[F+sum_j xi_j K_j])/|q|^2.

No matrix rank is claimed to establish attainability. The actual results are:

    inner physical-parameter direction
       (.5431417280,.3924630059,.0856897778,-1.9848063519),
    max sampled |h_+|=9.7838853913/k,
    predicted full JOINT residual RMS=.5733776297,
    predicted maximum=1.6221955528.

Thus even this unrestricted outer normal adjustment does not solve the sampled second-phase equation with the four chosen inner controls. Its large negative P4 change leaves the inner box, and the full unit step has sampled negative nesting margin. This is a concrete cost/geometry failure of the computed direction, not a theorem that no other real direction works.

The preset tests at step sizes1,1/2,1/4,1/8 were rejected by the inner box or sampled geometry. At1/16, the inner material is again in the certified box and the outer normal displacement has sampled maximum.611492837/k. The shifted outer points have sampled radial gap at least3.21365/k and remain ordered in their polar coordinate. The actual approximate inner response was recomputed there:

| quantity, same121 points | value |
|---|---:|
| original complex residual RMS | .9806659108 |
| linear prediction at1/16 | .9407763282 |
| recomputed nonlinear complex residual RMS | .9379236730 |
| maximum nonlinear residual | 1.3508423494 |
| nonlinear remainder RMS / maximum | .0135468656 / .0403190967 |

The recovered outer graph was checked only at these points. Its whole-wall smoothness, reach, uniform q behavior and exact source error were not proved, so this is not a certified legal new endpoint. It is distinct from the exactly legal25-node polynomial path in PROOF.md. It supplies neither a complete one-phase zero nor a second-phase zero. This is why the finite reduction cannot be promoted to an attainable full correction threshold.

The lead's fixed-outer statement applies to Kh=cF for a nonzero real c. This computation never imposes that proportionality: its proposed first-order equation includes the real q h_+ term. It therefore tests the joint escape directly, rather than interpreting fixed-outer failure as general failure.

Exact inputs, derivative columns, q, recovered normal controls, rejected scales and nonlinear residual arrays are in logs/joint_second_phase_v1.json. Reproduce with code/joint_second_phase_v2.js. The original joint_second_phase.js had the syntax typo`2e` in a denominator, exited1 before numerical work and is retained unchanged; v2 repairs it to`2*e`. No result from that failed request is fabricated.

First open arrow remains controlled nonlinear elimination of the WHOLE actual second-phase residual at a legal, distinct, positive-gap endpoint.
