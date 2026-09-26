# Independent PHYSICS check of the offset-axis repair

Bound reviewed text: POST_LOCAL_FOLLOWTHROUGH_V3.md, SHA256 9346BDBF2078DA99C6789F0869DB55AB23B314048CA879E1E94AD16788E73495.

Preserved rejected draft: POST_LOCAL_FOLLOWTHROUGH_DRAFT.md, SHA256 58EF1974E207494021A0B766B6A8CFB71D4883D72F8B6BCC78890DDC061EE2BF.

Intermediate V2: SHA256 BCB4EA640AB1462CFF2CB9797A94D0E9BF78274FDD25C7E67DA32742B9EB6FD3. All three documents were read in full. The counterexample attributed to GEOMETRY_TERMINAL was supplied by the lead and reproduced in V3; this reviewer reconstructs it below rather than accepting that attribution as mathematical evidence.

## Outcome

The counterexample is valid, the raw-far-field implication in the rejected draft is false, and V3 correctly repairs it. The source-interior qualification is valid and essential. V3 also correctly says that only the scattered parts are outgoing. No further physical or scope gap was found in this bounded follow-through note. It remains OUTSIDE frozen request 1; no service acceptance is asserted.

## Exact actual-ball counterexample

Choose D=B_R(0) for any R>0, d=a, and an offset o with o perpendicular to a and o!=0. The ball is original-admissible for the already fixed k>0 and coefficient-one p=exp(ik a dot x). For every origin-centered rotation Q_t about a, both D and p are unchanged. Exterior Dirichlet uniqueness therefore gives U(Q_t x)=U(x), hence its standard original-origin far field satisfies f(Q_t theta)=f(theta). This is exact azimuthal support m=0, with all polar dependence retained.

The far field is not identically zero: otherwise Rellich gives s=0 in the connected ball exterior, and p would have zero trace on the sphere, contradicting |p|=1. However the ball is not invariant about ell=o+R a. The half-turn about that shifted axis takes its center 0 to 2o, so it takes B_R(0) to the distinct B_R(2o). Thus finite raw azimuthal support does not imply obstacle symmetry about an offset axis. No approximate computation, modified incidence or same-data counterpair is involved.

## Independent centered-amplitude and rotation derivation

Suppose s(x)=exp(ik|x|)f(x/|x|)/|x|+O(|x|^-2), with the usual differentiated expansion. Put x=o+r theta. Then

    |o+r theta|=r+theta dot o+O(r^-1),
    s(o+r theta)=exp(ikr)/r f_o(theta)+O(r^-2),
    f_o(theta)=exp(ik theta dot o)f(theta).

Let Q_t be the linear rotation about a and R_t x=o+Q_t(x-o). In centered coordinates R_t(o+r theta)=o+r Q_t theta. Therefore the ORIGINAL-origin far field of s composed with R_t is exactly

    T_t f(theta)=exp(-ik theta dot o) f_o(Q_t theta)
               =exp(ik (Q_t theta-theta) dot o) f(Q_t theta).

Write L_a=(a cross theta) dot grad_(S^2). Differentiating at t=0 and then iterating gives

    farfield(L_ell s)=exp(-ik theta dot o)L_a f_o,
    farfield(P_M(L_ell)s)=exp(-ik theta dot o)P_M(L_a)f_o.

For one derivative the additional term is explicitly

    L_a f + ik[(a cross theta) dot o] f.

Its sign agrees with direct differentiation of s(R_t x). This is conjugation by the exact translation phase, not equality between the offset spatial generator and the unshifted angular generator. If desired, for aligned incidence the far field of the physically rotated obstacle R_t D is T_(-t)f, since U_(R_t D)(x)=U_D(R_(-t)x).

Changing o to o+lambda a along the SAME axis multiplies f_o by exp(ik lambda theta dot a), an azimuthally invariant factor. The finite-azimuth property is therefore well defined for the axis, independent of this choice of center.

For aligned d, L_ell p=0. Thus exact finite azimuthal support of the ENTIRE centered amplitude gives zero far field for P_M(L_ell)s, then its zero exterior field by Rellich. It gives P_M(L_ell)U=0 on an actual exterior open set, so the reviewed R4 theorem applies. Alignment and exact support are material hypotheses. This proves neither a finite-measurement claim nor an approximate-support stability claim.

The ball does not refute this repaired premise. Choose a polar angle away from the poles where its nonzero analytic axisymmetric f is nonzero. On that latitude, after fixing the transverse phase origin,

    f_o(phi)=C exp(i q cos(phi)),   C!=0, q=k|o| sin(theta_polar)!=0.

This has infinitely many azimuthal modes. Indeed a finite Laurent polynomial in z=exp(i phi) cannot equal exp[iq(z+z^-1)/2] on the unit circle: analytic continuation on an annulus would imply equality on C minus {0}, but the exponential has an essential singularity at zero while a Laurent polynomial has at most a pole. Hence the translation factor removes the erroneous ball inference exactly.

## Interior-source condition and outgoing label

If support(w_alpha), including the complete nonzero distribution Lw_alpha, lies strictly inside the enclosure Omega, then Lw_alpha is nonzero on an interior test function. Therefore w_alpha|Omega is not a homogeneous Helmholtz Dirichlet eigenfield. Boundary trace zero alone does not alter this interior equation.

The strict-interior qualification cannot be omitted. A genuine Dirichlet eigenfunction on a ball, extended by zero, has a nonzero normal source ON the ball boundary while remaining a homogeneous Dirichlet eigenfield INSIDE the ball. That familiar source location is different from the repaired enclosure premise. V3 now keeps this distinction explicit and does not infer a rotational chamber from R3 localization.

Finally, p+s is a total field with a nondecaying incident plane. Only s obeys the outgoing radiation condition. V3's revised section 3 says this correctly. The prior wording is preserved as an imprecise physical label, not retrospectively treated as correct.

## Frozen-request boundary and reproducibility

Request 1's Part I was already evaluated at o+r theta with the true plane phase exp(ik o dot d) and actual projected amplitudes. It did not make the rejected raw-data implication. No request-1 statement or proof byte is changed by this outside-scope correction. The counterexample is a counterexample to the rejected intermediate inference, not to R4 or the original obstacle conjecture.

Reproduce analytically by checking the two rigid-motion asymptotic formulas above and applying direct uniqueness to the actual ball. No executable approximation is needed. Native theorem search was performed; its two returned results concern a different two-dimensional coupled scattering theorem and a different asymptotic source setting. Neither is imported. Raw receipt: POST_LOCAL_SEARCH_RECEIPT.json.

First open original arrow remains exclusion or realization of one differing filled component with its arbitrary unchanged physical background, without the additional rotational or single-source restrictions.

Terminal verdict for the original-task lane: CHECKPOINT.
