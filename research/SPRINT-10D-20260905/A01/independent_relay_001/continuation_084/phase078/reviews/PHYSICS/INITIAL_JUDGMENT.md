# C084 independent PHYSICS initial judgment

RH_MODE=RETHLAS_ONLY. Exposure: HISTORY_AWARE packet only; original problem, COMMON_INPUT and USER_ATTACHMENT read in full before this note. No current author draft, comparison file or previous proof read. Native memory initialized before mathematical reasoning. Reviewer owns only this PHYSICS directory and native append-only memory. Backend identity UNVERIFIED; requested role gpt-6-astra/ultra.

The original problem remains UNRESOLVED. The first physical test is complete closed-surface source cancellation, with the actual outer coefficient-one plane wave retained. It addresses a source/closure inference, not construction of two obstacles.

## Independent calculation: two source channels cancel on an entire sphere

Set L=Delta+k^2, a=pi/(2k), B=B_a(0), v(x)=j_0(k|x|)=sin(k|x|)/(k|x|), v(0)=1. Write n for the outward unit normal of B. The smooth interior function satisfies Lv=0. Its exact Cauchy data on S=boundary B are

    f=v|S=2/pi,    q=partial_n v|S=-4k/pi^2.

For w=1_B v and every compactly supported smooth phi, direct Green integration on the ENTIRE B gives

    <Lw,phi> = integral_S (f partial_n phi - q phi).

There are no omitted caps, corners, or other boundary components. w is zero in the complete exterior. Thus w has zero outgoing far field but its complete distributional source is nonzero. Testing with phi_theta=exp(-ik theta dot x), |theta|=1, after an exterior cutoff that equals one near B, yields

    integral_S f partial_n phi_theta = -8/k,
    integral_S q phi_theta = -8/k.

The two NONZERO complete channels cancel for EVERY observation direction. Dropping the value/double-layer channel changes the exact moment from zero to 8/k. The source itself is nonzero, for example by choosing a test phi with prescribed trace and normal derivative on S. This is an exact auxiliary PDE model; w is discontinuous and is not a homogeneous physical total field across S.

Adding p_d gives F=p_d+w, so on every sphere enclosing B the entire Cauchy pair of F agrees EXACTLY with that of the same coefficient-one p_d, and therefore satisfies the correct nonhomogeneous outgoing boundary relation. Nevertheless the hidden source remains. This falsifies any inference from complete source moments plus fixed outer incidence alone to source-free closure. It does NOT provide a sound-soft obstacle: exterior F|S=p_d is nonzero.

## Independent calculation: full-wall resonance retains a nonzero normal channel

Repeat with a=pi/k. Then f=0 and q=-k/pi=-1/a. The same identity reduces to <Lw,phi>=-integral_S q phi, while w remains zero outside. Its every far-field moment vanishes since integral_S exp(-ik theta dot x)=4pi a^2 j_0(ka)=0. Thus even AFTER a full zero value trace is imposed on this interior mode, far-field source annihilation does not make its normal density zero. The interior Cauchy relation contains both (0,0) and (0,-1/a); a single-valued interior DtN map is invalid at this k and this ball. This is an auxiliary nonradiating surface-source test, not an admissible counterpair.

## Fixed-plane closure test

For any actual bounded-obstacle physical field U=p_d+u^s, a zero set cannot have an unbounded sequence in the true exterior along which the ordinary far-zone bound u^s(x)=O(1/|x|) is valid: |p_d|=1 contradicts U=0 for sufficiently large |x|. Therefore a zero patch on a fixed plane would give a contradiction ONLY IF analytic continuation of its zero restriction reaches the unbounded connected component of the actual planar fluid domain. Three-dimensional exterior connectedness does not imply connectedness of its intersection with the plane. A compact toroidal solid intersecting the plane in an annulus leaves a bounded planar fluid disk although its three-dimensional exterior is connected. Any plane-continuation proof must identify the actual connected planar component and show an escape path within it; a path through another plane or through solid does not establish this step.

## Hard review tests beyond cap deletion

1. Entire nonresonant sphere: retain both jump channels and check the exact cancellation -8/k-(-8/k)=0.
2. Entire resonant sphere: zero value with nonzero normal source and zero exterior data; retain multivalued interior Cauchy relations.
3. Incidence check: F=p_d+w obeys the original outer inhomogeneous condition, so that condition alone cannot eliminate compact hidden sources.
4. Plane-domain check: establish escape inside the connected component of the fixed plane where the actual field is defined; ordinary exterior connectedness is insufficient.
5. Physical bridge check: demonstrate how whole-wall material conditions exclude these auxiliary tests WITHOUT assuming the sought WALL or evaluating U_j inside D_j.

## First open arrow

Actual whole-wall material geometry and its two true Cauchy relations => elimination or exact realization of a nonzero hidden source with the same outer plane-wave data.

No author result has yet been reviewed and no new mathematical claim is accepted by this reviewer on its own authority. Exact executable checks and peer review are requested for the calculations above.
