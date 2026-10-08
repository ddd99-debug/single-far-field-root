# Author A — first nonautomatic check on J036/v1

Role: independent AUTHOR, not final reviewer. Requested model gpt-6-astra, reasoning effort ultra, fork_context=false; backend UNKNOWN. RH_MODE=RETHLAS_ONLY. No descendants or model-backed helper calls. History visibility: current task, shared J036/v1, required T035 baseline aliases; no other authors' mathematics used.

## Explicit trial

Set d=e3, R=1/k, a=R/2, c=a e1 and D=B_R(c). Reflect S(x1,x2,x3)=(-x1,x2,x3). Both actual fields U and U_S retain coefficient-one p=exp(ik x3). This sphere is a lawful smooth SC, hence CB, original material.

Test the concrete cap-reflection prescription V=U on x1>0, V=U_S on x1<0, with candidate material D*=D union S(D). Its own exterior is partitioned into the two indicated actual-fluid cells. The entire wall is made of original and reflected spherical caps. On the artificial seam

H={x1=0, x2^2+x3^2>R^2-a^2}

both summands are in known fluid. Values agree exactly, while derivatives in the fixed normal e1 satisfy

    [V]_H=0,   [partial_1 V]_H=2 partial_1 U|_H.

This is the FIRST NONAUTOMATIC equation: validity requires the actual derivative partial_1 U to vanish on all of H. A nodal value does not pay it.

## Actual-response test to complete

The centred sphere's exact all-mode FF4 response is

    f_R(t)=(4 pi i/k) sum_(l>=0) (2l+1) j_l(kR)/h_l^(1)(kR) P_l(t).

Translation perpendicular to d gives F_D(theta)=exp(-ik a theta1) f_R(theta3) and F_SD(theta)=exp(ik a theta1) f_R(theta3). Here f_R is not identically zero: its l=0 coefficient is nonzero at kR=1. Complete Cauchy cancellation on H would force these complete farfields equal, an impossibility for a>0. Full derivation and justified domain propagation will be saved separately.

## Geometry and output debt already visible

D* is bounded and connected with connected exterior and boundary, but has a non-smooth equatorial cap join; it is not yet an admissible C-infinity target. The defect above is independent of that geometric failure. Moreover the left unbounded cell uses the wrong exterior output row. A compactly supported version of this switch would need an additional all-trace return seam. These failures will not be repaired by unproved rounding.

## First unproved arrow

Produce an exact, original-p preserving, complete-Cauchy continuation into newly exposed material that yields a distinct complete smooth zero wall while keeping the full exterior output. This is a construction problem, not a consequence of the row-sum identity. Next test: analytic continuation of this SAME actual sphere field, including its singular centre and all its interior real complex zero walls. No arbitrary inverse or freely chosen wave will be used.

This is an early author checkpoint, not verification or a CB/SC terminal conclusion.
