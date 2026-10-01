# E_TERMINAL first precise issue

Label: EXPOSITION_ONLY

Frozen proof SHA-256: 77ed711cf3013da6a46cd129a01d5152e0e030ff84996027ce35bbcc2e7f7e1f.

Location: SUBMITTED_PROOF_REQ1.md, lines 1361–1369, especially line 1364.

The sentence after (J1) literally assigns an H^(1/2) -> H^(-1/2) operator norm to the difference of the whole r-times rotation-differentiated expression. For r>0 this is false as an assertion on an unrestricted datum in H^(1/2). Take a constant radial perturbation X(theta)=(b+epsilon)theta and z=0. Its reference conormal multiplier is (b+epsilon)^2 k H_l'(k(b+epsilon))/H_l(k(b+epsilon)); its difference from the b-sphere has leading multiplier -epsilon(l+1). Composing with the r-th rotation generator introduces an additional factor of order l^r. On the zonal degree-l input, the rotation generator norm has order l^r. Thus the asserted map between those fixed Sobolev orders is unbounded for r>0.

This does not defeat the next displayed estimate (J2). Each derivative of the operator Lambda_(X_z)-Lambda_b in the Leibniz sum is bounded H^(1/2) -> H^(-1/2), while its datum is the j-th rotation derivative of f_z. Taking these separate norms yields an A_tau^(1/4+r) datum norm. The following rotation-norm argument in the frozen proof explicitly uses that higher datum norm and obtains the appropriate output A_tau^(1/4+r-1). No new theorem or new geometric hypothesis is required for this interpretation. The ambiguity should be corrected, but I do not promote it to a carrying gap or counterexample to the selected theorem.

This finding was formed before any other review, old service report, or author result was opened. Mandatory ERRATA metadata was visible and ignored as a premise. The exact sphere test above is analytic, not a numerical scattering experiment.
