# C008 — completed global countertest and actual all-order Gram lower bound

AUTHOR_RESEARCH. This records C's independent reconstruction after FULL reading A005, A006 and lead005. It completes the bounded step requested after C007. It is not a nonauthor audit or a claim of a new original-p pair. Earlier drafts remain unchanged; the formerly unevaluated prolate mismatch in C007 is resolved here for A005's explicit full pair.

## Statement and hypotheses

Keep p=exp(iz), the complete outgoing kernel exp(i|x-te3|)/|x-te3|, and complex L2 densities on [-1,1]. Fix the two entire prolate walls selected in A005:

    A: center -1/4, axial semiaxis 9/4, focal half-length 1/2,
       transverse semiaxis sqrt(77)/4;
    B: center -1/2, axial semiaxis 9/2, focal half-length 1/3,
       transverse semiaxis sqrt(725)/6.

For every N use the SAME full walls' cap Taylor coefficients at 2,-5/2 and 4,-5 in A003's exact interpolation. Freeze any coherent nonzero normal targets and odd-derivative choices; retain its ring target at (rho,z)=(3,0). Write H_N^2=b_N*G_N^(-1)b_N for the actual minimum source norm, and M_N=2N+2.

There exist fixed q in (0,1) and c_F>0, depending on these walls but not N or the free jet choices, such that

    H_N >= max(c_F q^(-M_N)-1,0),
    liminf_N q^(2M_N) b_N*G_N^(-1)b_N >= c_F^2 > 0.       (8.1)

Thus this actual coherent full-wall replacement of A003 fails C004's source budget. This is an exact lower bound on the specified infinite Gram sequence, not only an implication awaiting evaluation of whether F vanishes. No numerical value of c_F is claimed.

Dependencies: A004's complete line-source realization, reconstructed in C007; its analyticity checked below; the old C097 confocal obstruction; A003's exact finite interpolation; and C004's proved full-strip residual estimate. The named old proof was FULL read, not adopted from an index verdict. The fixed smooth exterior Sobolev mapping is the standard dependency reconstructed in C003 and A006. No unproved matching assumption is a premise.

## 1. Analytic source support: independent check of A005's new global step

A004 proves |d_n|<=C_M exp(-Mn) for EVERY fixed M>0 for one fixed prolate spheroid. C007 checked the Volterra comparison, the order of choosing X then n, and the full DtN/Wronskian estimate used for this conclusion. This is stronger than arbitrary polynomial decay.

On a compact subinterval inside (-1,1), the angular equation and L2 normalization give polynomial bounds on S_n and S_n' at an interior starting point. These follow directly from the local energy estimate and one-dimensional elliptic estimates, since lambda_n=O((1+n)^2) and 1-eta^2 is bounded away from zero. In a small complex neighborhood avoiding both endpoints, set Y=(S_n,S_n'/(1+n)). The analytic first-order ODE matrix has norm at most C(1+n). Integrating along paths of bounded length therefore gives |S_n|<=C(1+n)^p exp(Cn). Choosing M>C proves locally normal convergence of the density series. Covering compact subintervals proves real analyticity throughout the connected OPEN focal segment. No endpoint analyticity or nonzero endpoint value is needed.

The density is not identically zero: otherwise its represented scattered field would vanish and the nowhere-zero plane exp(iz) would have zero trace on the wall, an immediate contradiction. If its zero extension vanished almost everywhere on any open subinterval of its focal interval, analyticity would force it to vanish identically. Therefore its essential/distributional support is EXACTLY the closed focal interval, including its endpoints by closure. Complex-valued analyticity suffices; no phase or sign restriction is introduced.

For centers z_j and focal lengths f_j, the densities have the fixed translation phase exp(iz_j), and supports [z_j-f_j,z_j+f_j]. Their far fields are the entire functions int h_j(t)exp(-ist)dt. Equality on the physical angular interval -1<=s<=1 forces equality everywhere by the identity theorem. Alternatively, derivatives at zero give equality of every moment, and polynomial density on a common compact interval gives equality of the L2 densities. Equal far fields therefore force equal focal intervals, hence equal centers and focal lengths.

This proof only uses the source representation already identified with each field on ITS OWN exterior. It never propagates an opponent's physical field through solid. It cannot be transferred to an arbitrary radial wall without first proving the corresponding analytic-support representation.

If size parameters still differ after the focal intervals agree, the OLD C097 confocal calculation applies: for a high angular index with lambda_n>f^2 b^2, the complete radial equation with zeros at both constant-xi walls has the positive integral int[(xi^2-1)|v'|^2+(lambda_n-f^2 xi^2)|v|^2]=0. Hence v=0, contradicting the nonzero incoming coefficient of the actual unit plane; the scattered term is outgoing. This retains the full angular expansion and permits every low resonance. Thus A005's exclusion of distinct prolate spheroids with a common axial line follows at author level. The support step extends the OLD confocal subclass; its novelty outside this inspected record is UNKNOWN.

## 2. Exact geometry and a nonzero physical mismatch for the selected pair

The selected source [-1,1] has a positive clearance from A at least

    delta_A >= sqrt(77)/4 - 5/4 > 0.

Indeed A contains the ball of radius sqrt(77)/4 about -e3/4, and every source point is at distance at most 5/4 from that center. Also r_min(A)>=(sqrt(77)-1)/4>1. The corresponding source-to-B clearance is at least (sqrt(725)-9)/6>0.

Every point of A is within 9/4+1/4=5/2 of B's center, while B contains the ball of radius sqrt(725)/6>5/2 about that center. Thus cl A is strictly inside B. Both are smooth analytic positive radial graphs about the origin, each a ball-like material with connected own exterior. The two equatorial planes differ; no common reflection is assumed. The point (3,0) is outside A because its distance from A's center is sqrt(145)/4>9/4, and inside B because its distance from B's center is sqrt(37)/2<sqrt(725)/6. It is a genuine shell location, not an evaluation inside A's solid.

The focal intervals are [-3/4,1/4] and [-5/6,-1/6], which are unequal. The support argument alone therefore excludes equal full far fields for these two geometries; the confocal energy argument is unnecessary for THIS discrepancy. Let

    F=U_A[p]|partial B.

This field is evaluated legally in A's exterior. If F=0, restriction of U_A to B's exterior, with its unchanged incident plane and outgoing remainder, would be the physical B solution by exterior uniqueness. Its full far field would equal A's, contradicting the unequal focal supports. Therefore F is a NONZERO element of H^(1/2)(partial B). This is an exact proof of positivity of its norm, not a sampled residual and not an assumption of generic nonvanishing.

## 3. The actual Gram cost and its positive increments

The fixed analytic walls and source clearances meet C004's common strip premises. A003's cap interpolation on their actual Taylor coefficients gives residual order M_N>=2N+2 at their north poles in the regular meridian coordinate. Its source norm is exactly H_N; all source modes and the complete outgoing field remain present. Consequently C004 gives

    ||F|| <= C' (1+H_N) q^M_N.

Set c_F=||F||/C'>0 and rearrange. Squaring the nonnegative lower bound proves the first formula (8.1); multiplying by q^(2M_N) and taking liminf proves the second. In particular (1+H_N)q^M_N>=c_F at every N. Neither changing the finite odd jets nor retaining the ring or adding a compatible optical constraint can evade a lower bound already valid for every density with these full-wall cap orders.

C007 additionally identifies precisely where the norm is paid. For a coherent ordering of the actual source functionals, let s_j>0 be the Schur complement and delta_j the new target residual after the previous minimum-norm interpolation. Then

    H_N^2=H_0^2+sum_(new rows through N) |delta_j|^2/s_j,
    sum |delta_j|^2/s_j >=
      max(0, max(c_F q^(-M_N)-1,0)^2-H_0^2).          (8.2)

This lower bound evaluates the total positive Gram increment strongly enough to defeat the global budget. It does not estimate each individual summand or the smallest eigenvalue of G_N. Such estimates are unnecessary for the stated negative test. Independently, C007's inner-only system using the ACTUAL A field's jets has the finite bound H_inner,N^2<=(1/2)sum|d_n|^2 and converges to its density. These are different right-hand-side selections; the successful inner bound is not passed to A005's arbitrarily prescribed pole normals or to the full two-wall system.

## 4. Boundary, failures and nearest-prior qualification

The present step closes the previously open cost test for ONE explicit coherent pair: the complete one-wall representation is feasible, while its prolate two-wall completion has a proved nonzero discrepancy and a critical-or-faster source cost. No new matched state, general radial uniqueness, or impossibility of continuous axial sources follows. An exponential LOWER bound is not an upper bound on the exact costs, and no numerical conditioning claim is made.

The first unproved arrow for the remaining static construction is: produce one coherent nonspheroidal pair of complete real radial walls, with retained source clearance, whose actual common-source Gram budget is subcritical (or construct both exact walls directly). The present source-support argument does not cover such a second wall, and the old high-order confocal energy identity does not separate modes on a variable-xi wall.

C097 already supplies full original-plane prolate projections and confocal nonmatching. C087's finite one-complex-center algebraic proof does not cover continuous densities. C088's factorial real wall-velocity cost concerns a different auxiliary-seed object. C004's Schwarz estimate is an elementary analytic application; C007's projection/Schur identities are standard Hilbert-space calculations applied to A's exact data. A004/A005's current source realization/support test is a substantive author result, with worldwide novelty and independent acceptance UNASSESSED. No full corpus reconstruction or novelty inference from a missing index entry occurred.

Reproduction: check A004/C007's complete coefficient estimates; derive the local angular ODE bound and exact focal supports above; verify the rational geometry inequalities; apply the exact identity F=r_B-E r_A and C004's stated constants; substitute the exact Gram norm and C007's Schur identity. No executable mathematical computation, cutoff experiment, numerical scattering or external service was used.
