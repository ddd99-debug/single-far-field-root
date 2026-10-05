# Exact finite-phase countertest at the attained nonspherical anchor

## Statement and hypotheses

Fix precisely the attained positive S(t0), its two walls, its actual source center, u=u*, and c=0. Let 0<t<1 and let chi be any real phase. Work with the task's fixed denominator zeta*. All fields below are complete outgoing-inner responses. Set f=fP=exp(-i chi*) Tr_B U_A[p]/zeta*, beta=(1-t)/(1-t0), and theta=chi-chi*. If Y is any complex normed trace space containing f, then

    Fbar(t,chi)=[t exp(-i theta)-beta t0] f,
    inf_(theta real) ||Fbar(t,chi)||_Y
       = |t-beta t0| ||f||_Y
       = |t-t0| ||f||_Y/(1-t0).

The infimum is attained at theta=0. If f is nonzero and 0<t<1, it is attained only there modulo 2pi. In particular changing only the real phase cannot reduce the fixed-slice residual at any finite t change. The statement remains valid, trivially, if f=0; this file does not assume its nonvanishing at the actual anchor.

## Proof, retaining the full actual fields

Write W for the actual inner total-field solution operator with the fixed walls and source center. The attained anchor equation on the whole B is

    (1-t0) exp(i chi*) Tr_B W[m+zeta* h]
           +t0 Tr_B W[p]=0.

At a different t and phase, multiply the same forward identity by exp(-i chi)/zeta*. Linearity, with no angular truncation, gives the displayed Fbar. The scalar coefficient is a point on the circle with radius t and center -beta t0, so the reverse triangle inequality gives |t exp(-i theta)-beta t0|>=|t-beta t0|, with equality at theta=0. This argument works for the actual nonspherical anchor and any complex norm because scalar multiplication is homogeneous. It is not an old-sphere approximation.

In a complex Hilbert trace norm the sharper exact identity is

    ||Fbar||_Y^2 = [(t-beta t0)^2
                         +2t beta t0(1-cos theta)] ||f||_Y^2.

Thus the real phase tangent -i t f is orthogonal, in the real Hilbert inner product, to the radial residual (t-beta t0)f. For the identified input eta_chi=(t/t0)dchi this tangent is -i t0 f. The original physical source derivative still has factor t, and its restoration cost is not inferred from an identified-column norm.

## Allowing u: exact full response alignment to be measured

Put g=(1-t0)Tr_B W[h]/zeta*. The same fixed-denominator identity, for real du=u-u* and c=0, is exactly

    Fbar(t,u,chi)=[t exp(-i theta)-beta t0]f+beta du g.

There is no missing derivative of 1/zeta(u): the denominator really is fixed. The control terms, if included, are (zeta/zeta*) sum c_j Tr_B W[r_j], with the same real c_j. Their physical lower residual remains c/t, and a fixed-t correction of that row requires dc=-c. Hence at c=0 they cannot be freely used to erase the trace while leaving a zero lower row.

If f!=0 and Y is Hilbert, decompose g=alpha f+g_perp with g_perp complex-orthogonal to f. Then for q=t exp(-i theta)-beta t0,

    ||Fbar||_Y^2=|q+beta du alpha|^2||f||_Y^2
                           +beta^2 du^2||g_perp||_Y^2.

All three scalar quantities here are actual complete-response inner products or norms. They have not been numerically or analytically evaluated in this role. If g_perp!=0, a fixed-wall zero with c=0 forces du=0 and then t=t0, theta=0. If g_perp=0, that implication is unavailable; the remaining actual scalar equation must be solved. Neither independence nor dependence is asserted without evidence. Real finite source dimension alone proves neither case.

## Why this does not refute shape correction

Both walls remain genuine unknowns in the main task. A full correction adds -E(a hA)+b hB and the complete off-zero meridian transport. These terms may compensate the residual. This countertest rejects only the specific proposed inference that a free real phase alone can absorb the finite real plane-amplitude change at the same walls. It neither establishes failure of the complete signed pencil nor a physical obstruction to a curved tube.

## Dependencies, limitations, reproduction

Dependencies are the explicit incident in T019, C113 packet002 Part III equations73-84, and the attained full zero from the C111 statement/proof at its original domain. The displayed proof uses only linearity and exact scalar norm identities. No coefficient of the actual response is replaced by a seed value. No external theorem, model call, memory call, verification call, numerical solve or new exact state is involved. Author-side derivation only; worldwide and corpus novelty UNKNOWN. First open arrow remains the affordable full real shape/source correction for this actual residual beyond old coverage.
