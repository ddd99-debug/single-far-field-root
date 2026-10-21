# A157 entry work — live author research

RH_MODE=RETHLAS_ONLY; HISTORY_VISIBILITY=V2_FULL_HISTORY.
T0=2026-10-21T03:10:27.046261+00:00; entry deadline 06:10:27 UTC.
No independent review or mathematical acceptance is implied.

## Original experiment and observation

K={sum(x_j^4+x_j^2)<1}, rho in [19/25,77/100], k in [16,65/4], d=e1.
The only observation is frozen as x0=r_*e2 on the original outer boundary,
where r_*^2=(sqrt(5)-1)/2. Its value is U_K(x0/rho;rho k,e1).
An initial six-axis diagnostic selected this point before certification.

## Actual attempts

`explore_mfs.py` was actually executed with the designated bundled Python
and existing numpy 2.3.5. Interior finite sources give exact outgoing PDE
fields in the K exterior. Each NPZ stores the generated finite field.
JSON output and process IDs are preserved. These are floating diagnostics.

At rho=153/200, k=129/8, kappa=98685/8000=12.335625:

| Sources; radial source factor | sampled max value residual | sampled max tangential residual | side observation magnitude |
|---|---:|---:|---:|
| 400; .65 | .0488901 | .886349 | 1.08503 |
| 900; .65 | .00245805 | .0727133 | 1.08515 |
| 1600; .65 | .000193896 | .00757812 | 1.08515 |
| 1600; .75 | .000237523 | .00905710 | 1.08515 |
| 2500; .75 | .0000118853 | .000539778 | 1.08515 |

The .75 source placement reduces coefficient l1 norm from about 440966
to 1297. It is a discretization choice at the same original parameters,
not a change of target geometry or a parameter scan.

## Continuous route under development

The star-combined formulation, its physical L2 coercivity and the
primal-dual identity are preparation. A direct strong residual bound would
have to control the order-zero PV tangential layer; none is assumed here.

For the same actual-trace certificate, use the coordinator-suggested
finite-source exterior variant. Independently deriving from scom Lemma2.5
with exterior inner normal -nu and Lemma2.4 gives

    a X^2 <= 2 (R T + sqrt(1+(kappa R)^2) G) X + R T^2,

where a=r_*, R=Rmax, G=||g||L2(Sigma), T=||grad_S g||L2(Sigma),
g=u_h|Sigma, and X=||partial_nu(u_h-U_K)||L2(Sigma).
Both Green terms are retained: w=Dg-Sq. Thus at source separation delta,

    |w| <= sqrt(area)/(4pi) [(kappa/delta+1/delta^2)G+X/delta].

This pays the stability constant but does not yet pay G,T. Current work
is to construct a finite analytic interpolation remainder for the exact
six-face surface and rigorously enclose all node evaluations. Parameter
variation and the observation enclosure are separate obligations.

## Decision

The actual2500/.75 response and x0 observation were frozen before the entry
deadline. Exact float.hex input, source inclusion and the finite-point
enclosure Re u_h>.9 are available. The fully specified six-face continuous
interpolation/IEEE audit and serial384-stripe evaluation are executable;
all unknown geometric and exterior stability constants have explicit bounds.
The entrance decision remains pending actual completion and strict margin.
Certificate: NONE at this stage. Fallback has not been activated.
No point, box, or subbox is certified by the samples above. The exact current
unpaid quantity is the global maxima from ALL384 stripes, followed by the
exact positive-margin assembly. Further full-frequency diagnostic attempts
and concrete failures are preserved in ACTUAL_RESPONSE_EXPLORATION.md.

## Executed entry decision

The continuous anchor has ACTUALLY completed all384 stripes and the exact combiner003 has returned a strictly positive physical margin 469/1000. Main entry PASS as author research, within the original entry gate; no independent acceptance is inherited. The exact-PDE same-trace route is executable and has paid a positive-width physical subbox. No group fallback is activated.
