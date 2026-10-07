# Independent canonical seed and quadratic audit

RH_MODE = AUDIT_RH. History visibility: the current supplied statement/proof packet only. No previous verification or collaborator verdict was used. Scope: the canonical first-order construction, its finite certificate and analytic infinite tail, the frozen quadratic construction, normalized Bessel limits, and the invoked physical/collar/right-hand-side arguments. No paired-block sufficiency or reflected-sector conclusion is imported.

Terminal verdict: CHECKPOINT.

No mathematical error or gap was found in this assigned dependency scope. The first open arrow is root integration of these reconstructed dependencies into the verdict on the complete submitted statement. External primary-reference matching and final chronological memory persistence are assigned to the root and are not claimed as completed here.

## Hypotheses and dependency boundary

The radii are the first two positive simple zeros of j_1, with the supplied rational isolating intervals; the wavenumber is one; Psi = theta_x + i theta_y; U_0 = j_1(r) Psi; p = exp(i x_z). The canonical first-order field is the unique specified m=0,2 commutator construction, not an arbitrary field with similar traces. Quadratic standing regular degree-one coefficients are fixed to zero. All perturbation coefficients are coefficients of powers of epsilon.

## Canonical construction, checked in textual order

1. The base is entire, and the Herglotz normalization follows from the degree-one plane-wave integral. It vanishes on each whole sphere. The root isolation in the program is rigorous; consecutiveness is justified by the tangent branches and monotonicity described in the carrying range-audit proof. Simplicity follows from g'(R)=R sin R, which is nonzero at these roots.

2. Differentiating the real radial graph condition gives W_R = -kappa_R Psi f_R. The interpolation path derivative is p-U_0, so W=W_p-U_0 is the correct first total coefficient. Subtracting U_0 changes the radial derivative but not either trace.

3. The angular polynomial identity for Q_l=(1-t^2)P_l'' produces exactly the displayed triangular B matrix, including rows zero and one. At a, X=conjugate(BY)-p(a) enforces W_0=conjugate(W_2). At b, eliminating X produces B diag(tau)-diag(conjugate(tau))B with the displayed right side.

4. With Y_j=S_j-S_(j+2), direct subtraction of the two original residual rows gives

   L_(j-2)-L_j = e_j (HS)_j - (R_(j-2)-R_j).

   In particular the S_(j+2) coefficient is -(1+d_j^*)delta_j, and the S_(j-2) coefficient is -d_(j-2)^*delta_(j-2). The terms at indices zero and one vanish because their d values are zero. The reduction does not discard the two lowest original equations; the decay at infinity subsequently recovers them.

5. The positive Hankel-square coefficients give the stated lower bound and the upper exponential bound by summing their backward ratios. The beta integral gives |j_l(R)| <= R^l/E_l. The transfer ratio bound, q<3/5, exp(-25/127)>4/5, and the ratio below 3/4 yield |e_j|>q^(j-1)/5. The delta estimates give |delta_j/e_j|<15 H_j^* and |delta_(j-2)/e_j|<40 H_(j-2)^*. Using d_j^*<=j/4 gives the row sum bound 30j H_(j-2)^*. The exact H ratio proves monotonicity throughout the infinite tail.

6. The supplied certificate source was transcribed into this lane and replayed using only the authorized installed Python. The replay completed with exit code zero at 768-bit precision. Both 64-by-64 inverses were enclosed, all 128 inverse row sums are strictly below 1000, all finite e_j checks passed, both root intervals were reproduced, and all rational/exponential inequalities passed. The fresh artifacts are replayed_certificate.json and certificate_replay.log. The finite-to-tail omitted entries are bounded by the same 30*130*H_128^* bound; all infinite tail rows follow analytically. Thus ||H_0^(-1)(H-H_0)||<10^(-197), and the infinite inverse on ell-infinity follows from the Neumann theorem rather than finite-matrix agreement.

7. Dividing the explicit forcing by the all-tail e bound gives |q_j|<=C 16^j/(2j-3)!!. The row identity then bounds S_j by this forcing plus 30j H_(j-2)^*||S||_infinity. Both terms satisfy an A1 estimate, not only supergeometric decay: (2j-3)!! >= (j-1)!, and the polynomial shift factors are absorbed into a larger geometric constant. The factorial-square H term is even smaller. Hence S, Y, BY, and X obey C A^l/l! after increasing A. For BY, the polynomial multiplier and the absolutely summed parity tail preserve this bound. The residuals L_j tend to zero, so their parity constants are zero and every original row holds.

8. The reconstructed traces are

   W_p(R theta) = Psi [Psi K_R + Psi_minus K_R#],

   with f_R = -[Psi K_R + Psi_minus K_R#]/kappa_R on the real sphere. This is a global coordinate formula, real analytic and real valued for f_R, with f_R=0 at both poles. It verifies the full boundary identity without division by Psi.

9. A1 divided by the Hankel lower bound produces outgoing coefficients bounded by C H^l/(l!)^2, including the fixed harmonic normalization powers. Therefore the canonical outgoing field actually extends smoothly with every derivative to each compact annulus r>0. The smooth spherical Poisson solution has the same modal coefficients, which establishes radiation without interchanging an infinite angular sum with large-radius asymptotics. The fixed-domain argument and far-field topology argument identify the canonical coefficient with the actual first derivative.

## Frozen quadratic construction, checked in textual order

1. Its prescribed incident coefficient and zero standing regular degree-one choice are maintained.

2. W_p has azimuthal orders zero and two; f has orders minus one and one. Direct multiplication gives precisely the three displayed quadratic amplitudes of orders minus one, one, and three, with their negative signs. Canonical A1 and the fixed-radius Hankel derivative bounds give finite exponential type for K_R, A_R, and L_R. Products preserve this class. Taylor truncation against the full orthonormal harmonics proves the whole quadratic A1 bound. No truncated angular system is used.

3. Current conservation for W_p gives equality of -R^2 kappa_R Im integral(conjugate(Psi)Q_R). The root Wronskian gives y_1(R)=-1/(R^2 kappa_R), so the specified tau supplies Im delta_+=0. The projection of Psi Psi_minus^2 is (4/5)Psi_minus and the Psi^3 projection vanishes. The real constant/quadratic h_a consequently corrects every degree-one condition in these sectors. It is a global real polynomial; no polar quotient is used.

4. Delta_0=sin(b-a)/(ab) is nonzero. The l=1 outgoing phase increases by pi between these consecutive roots. The positive Hankel-square polynomial is strictly larger for every l>=2, so the phase increase is strictly between zero and pi, giving Delta_l>0 at every nonresonant degree. The normalized fixed-radius J_l and U_l limits imply the smaller-product ratio is at most 16(a/b)^(2l+1), and then Delta_l >= (b/a)^l/[8a(2l+1)] throughout a sufficiently large tail. Finite nonzero determinants cause only finite-dimensional constants.

5. Exact Cramer substitution gives the stated A and B signs. Combining A1 data with the determinant bound yields geometric A and factorial-square B. The split (A+iB)j + (-iB)h equals A j+B y exactly. At l=1, A=0 and B=F_a/y_1(a) give both compatible traces. The entire solid-harmonic expansion has the displayed denominator 2^s s!(2l+2s+1)!!; geometric A and factorial-square B give normal convergence on every complex ball, including the origin and the complex null cone. Derivatives converge normally on smaller compact sets, so the Helmholtz equation holds everywhere on C^3. The outgoing sum converges smoothly on every real compact annulus and is identified by the spherical Poisson solution.

6. In the interpolation convention W=W_p-U_0, substituting g=h+f+f^2/R turns the exact second boundary coefficient into Z+Q+kappa_R Psi h. The shift by f is necessary and is present. The finite actual graph residual is O(epsilon^3). The endpoint cubic incident change is -epsilon^3 v_2 and leaves the two preceding total coefficients unchanged.

## Invoked Bessel and physical details

For ACTUAL_BESSEL_SYMBOLS_v3 Section 3, the normalized singular series is correct. For 1<=m<=l the beta density reproduces the entire summand. Its missing interval is bounded by 2 sqrt(delta) delta^l times the convergent displayed factorial series. For m=l+s>l, |(1/2-l)_(l+s)|=(1/2)_l(1/2)_s and (l+s)!>=l!s! give the displayed supergeometric bound. The added density tail m>l on [delta,1] is also supergeometric. These cover the full series and show U_l(R)=1+O(1/l); the regular beta representation gives the same bound for J_l(R). Unrelated conclusions later in that source are not used.

For the physical sections, the DtN multipliers have nonpositive real part, strictly positive imaginary part, and O(l+1) magnitude. Adding twice the mass form makes the real part coercive. The removed mass is compact, and the imaginary identity forces zero outer trace in the kernel; the variational equation then gives zero outer Neumann trace, hence uniqueness. The real graph pullback gives smooth bounded-operator perturbations on the fixed zero-inner-trace H1 space and remains uniformly invertible on one small interval. Incident entire fields need only their fixed-sphere Cauchy traces.

The collar supplement constructs a bounded H^(1/2)-to-H1 outgoing Poisson extension by its full harmonic estimates. Matching weak Dirichlet and Neumann traces glues the inner solution across the artificial sphere as a distributional Helmholtz solution. Local elliptic estimates then justify the material coefficients and strong Taylor remainders. The curved-right-hand-side supplement correctly retains the nonzero epsilon^3 incident remainder for v_3=-v_2, extending it as epsilon^3 v_3 plus the outgoing Poisson extension of the remaining trace. It does not reuse the linear-path zero-remainder assertion. The fixed-sphere far-field Green kernel is bounded H^(1/2) to each fixed C^m, giving the genuine O(epsilon^3) far-field remainder for both incident polynomials.

## Reproduction

Run from the isolated verification workspace:

```powershell
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' 'results/20260908T225959Z_73c5a4228ddb/seed_audit/certify_complex_dipole.py' --output 'results/20260908T225959Z_73c5a4228ddb/seed_audit/replayed_certificate.json'
```

The replay is evidence for the finite inverse only. The deductions recorded above supply the infinite-tail and analytic bridges. No package installation, download, Git operation, control-state modification, or original-goal claim was made.

The separately requested exact_counterchecks.py was also copied verbatim and replayed with the same installed interpreter. It completed with exit code zero and all 3366 exact Fraction checks passing. Its source SHA-256 is 58560a51834cb38b714211a31dde9c77202cd99ecb909e135caabdf98e5c3511, exactly the hash in the supplied packet. Fresh output is exact_counterchecks.json and raw stdout is exact_counterchecks_replay.log. This reproduces finite transcription checks only; it supplies no independent proof of all-degree identities or convergence.
