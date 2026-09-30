# Preserved L96 interval-precision failure and repair

The L96,Q320 floating outgoing fields improved the actual sampled wall defects at unchanged geometry. The first exact whole-wall run retained the older fixed-point precision P=256, and returned valid but unusable huge Cauchy majorants: K.upper about5.33e39, value-tail bound about6.61e20 and derivative-tail bound about7.16e24. Those real outputs are preserved in TRACE_REFINED_00/01.json and their logs. They are not numerical evidence of a large physical residual or of an unstable direct PDE.

The reason is identifiable in the exact upper-majorant arithmetic. At n=96, the available analytic bound6^(n+1)/(2n−1)!! for1/|h_n(6)| is smaller than the lattice spacing2^−256. Its outward upper endpoint becomes one lattice unit. Multiplication by the large finite inverse-power majorant then inflates the bound by many orders of magnitude. The arithmetic remained enclosing; it lost useful relative resolution in this small reciprocal factor.

The repair changes only the interval precision to P=512, with separate source/output names whole_trace_refined_p512.py and TRACE_REFINED_P512_00/01.json. Exact geometry, exact outgoing coefficients, cell cover, jet order and mathematical error proof remain unchanged. The new larger departure begins directly with this precision. This is neither a new model/runtime nor a change to the physical problem. Mixed 256-bit angular norm intervals and512-bit wall intervals are combined as exact rational numbers, so no bit-precision assumption is hidden in the physical aggregator.

Lower and upper entries of a computed majorant are enclosures of that MAJORANT; its lower endpoint is not a lower bound on the unknown physical error. Only its outward upper endpoint is used in the physical norm enclosure.
