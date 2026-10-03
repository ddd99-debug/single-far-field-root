# Bounded source-specific cost test

Only original p then fixed half mixture. No scattering solve, optimizer, scan or large sweep.

At the exact seed use two neighboring normalized high RHS rows n=35,36 for the actual complete plane p, with both real phase coefficients, and u in the whole old interval [2/25,9/100], v=1/10. Use an exact integer/rational interval implementation, not binary floating point. A certified smallest singular bound for this 2x2 LOAD matrix, together with the complete old tail row bound <.04 and support [n-3,n+9], lower-bounds the sup norm of ANY complete real inner speed solving all high rows. No solution vector will be computed. All rows outside the two observation rows remain in the equation; their analytic inverse/existence is the old one.

The selected positive-t states and their complete high responses converge uniformly to their matching seed in the fixed smaller analytic norms. Thus a strict seed lower bound transfers existentially to ACTUAL old positive zeros, without claiming a numeric t neighborhood. Centering affects only P1 at the seed and has continuous true barycenter correction on old states.

If source parameters are allowed to vary, retain their actual full high response. Its norm is O(t) at old selected zeros for u,v,chi in a proved bounded v chart, so an endpoint-direction O(1) high cost cannot be canceled by uniformly bounded parameter rates. This does not exclude large rates, a singular source chart, or genuinely nonlinear geometries. v remains fixed unless its inverse premises are separately available.

Compare the result with the actual old analytic update inequalities e<=c delta^16, ||Xi||_12<=C delta^-15 e, remainder<=C delta^-40 e^2. A lower shape cost does not prove nonlinear impossibility; it tests the concrete premise that the endpoint forcing can be made a small local step merely by taking t0 smaller or by using the radiation residual.

No terminal bridge is claimed from a seed or old-local cost bound. All intermediate numbers, errors and sources will be retained.
