# Independent carrying-dependency audit

RH_MODE = AUDIT_RH. Model policy: inherited GPT-6 Astra / ultra. Allowed history: the supplied `prompt.md`, AGENTS instructions, and required verification skills. This lane read the assigned manuscripts in packet order and did not use prior verdicts as evidence.

The assigned carrying proofs contain no detected critical error or reasoning gap. Thirty-two ordered statement records, including individual deductions, are in `STATEMENT_CHECKS.json` and have been persisted to the run's `statement_checks` memory channel. This is a bounded contribution to the root verification, not a verdict on the unassigned output-transfer and radiation proofs.

## Scope and hypotheses

The carrying construction fixes k=1, the first two positive simple zeros a<b of j1, Psi=theta_x+i theta_y, and h_l=j_l+i y_l. Its physical claim is a first-order common scattered derivative for the incident path (1-epsilon)j1(r)Psi+epsilon exp(ix_z). Smoothness of the real deformations, outgoing boundary conditions, complete angular spectra, and pole extension are included. The isolated second-order central block explicitly assumes Q_R^(1)=Psi F_R(t), F_R smooth on [-1,1]. Kernel classification includes every smooth outgoing azimuthal sector.

Audited packet order:

1. `SECOND_ORDER_RANGE_AUDIT` (the second accompanying `proof.md`).
2. `HOMOGENEOUS_KERNEL_AND_ROBUSTNESS.md` and supplied angular code.
3. `FULL_FIRST_ORDER_KERNEL.md`.
4. `COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md` and supplied certificate code.
5. `FAR_FIELD_TOPOLOGY_ADDENDUM.md`.
6. `HIGHER_ORDER_ASYMPTOTIC_NOTE.md`.

The root independently completed the cited primary Kirsch and DLMF source checks during this run. It obtained the ETH Kirsch PDF with SHA256 `626e3d69b0ce94f6a7f8d0584d29c048a16994e642444cfb721ea7303cd48e34` and visually inspected printed pages 83--87, confirming equation (2.5), H1 material-quotient convergence, and the fixed-collar/Eulerian identification. It also checked the exact DLMF factorial sum, Wronskian, recurrence, and Ferrers convention. Historical source-access descriptions are not accepted as verification evidence here.

## Reconstruction of the carrying inverse

The triangular formula for Q_l=(1-t^2)P_l'' gives the exact coefficient operator B. At the inner sphere, X=conjugate(BY)-p(a). Taking the conjugate of the outer phase condition gives

`[B diag(tau)-diag(conjugate(tau))B]Y=d(b)-diag(conjugate(tau))d(a)`.

Write S_j=sum_{l>=j, l=j mod 2}Y_l and Y_j=S_j-S_{j+2}. Directly subtracting normalized residual rows yields

`L_{j-2}-L_j=e_j(HS)_j-(R_{j-2}-R_j)`.

The submitted diagonal, lower, and upper coefficients agree with this calculation. In particular, the upper coefficient is `-(1+d_j*)delta_j/e_j`. Terms S_0 and S_1 have zero coefficients. No low original row is discarded: once HS=q has a decaying solution, the residuals are parity-constant and tend to zero, including the constants determining rows zero and one.

The exact positive Hankel-square identity yields the all-order estimates D_l R^{-l-1} <= |h_l(R)| <= D_l R^{-l-1} exp(R^2/(l+1)). With xi=a/b, their ratio gives |tau_j|/|tau_{j-2}|<3/4 for all j>=128. The separate lower estimate for |tau_{j-2}| gives |e_j|>xi^{j-1}/5. The imaginary-transfer estimates then give the claimed bounds 15 H_j* and 40 H_{j-2}*. Summing all three entries in each row proves

`row_j(|H-I|) <= 30j H_{j-2}*`.

The exact scalar ratio H_{l+1}*/H_l*=64/[(2l+1)(2l+3)] controls the entire tail. Fresh finite computation proves both 64 by 64 principal inverses have every absolute row sum below 1000. For H0 equal to these blocks plus the tail identity, every tail row j>=130 is bounded by 30*130*H_128*<10^{-200}. The only additional finite-to-tail links are the upper entries in rows 128 and 129; their bounds 15(1+j/4)H_j* are below the same common bound. Thus

`||H-H0|| < 10^-200`, `||H0^-1(H-H0)|| < 10^-197 < 1/2`.

The Neumann series on ell-infinity proves a full infinite inverse with norm below 2000. This conclusion uses both the fresh finite arithmetic and the reconstructed infinite bound.

The forcing satisfies |q_j|<=C16^j/(2j-3)!!, since beta=b^2/a<16. The individual row equation gives |S_j|<=|q_j|+30jH_{j-2}*||S||. It follows that S, Y, BY, and X decay faster than every geometric sequence. This proves all relevant angular and radial derivative convergence. The outgoing field is identified with the spherical exterior Dirichlet solution. The complete Cartesian boundary identity 2Psi Re(Psi K_R) proves the real analytic velocities and their vanishing at the polar zeros without division by Psi.

## Actual nonzero first-order asymptotic

For each fixed positive argument, the full Bessel power series and the positive Hankel-square bounds give the stated j_j and h_j asymptotics. The eventual sign y_j<0 follows because the all-order j bound is strictly below the lower |h_j| bound throughout (0,b], excluding a y_j zero, together with its negative small-argument sign. Consequently

`e_j=xi^(j-1)(xi^2-1)(1+O(1/j))`,

`R_{j-2}=(-i)^(j-2)b^(j-2)/[2(2j-3)!!](1+O(1/j))`.

The R_j term is smaller by O(j^{-2}). Division gives

`q_j=C(-i)^j beta^j/(2j-3)!!(1+O(1/j))`,

`C=xi/[2b^2(1-xi^2)]>0`.

The phase shift (-i)^{-2} and the negative factor xi^2-1 cancel, fixing the displayed positive constant. Dividing the absolute S-q row bound by this nonzero q asymptotic leaves a fixed exponential times a polynomial divided by (2j-5)!!, which is negligible even relative to j^{-1}. Also S_{j+2}/S_j=O(j^{-2}). Therefore the claimed asymptotic holds for the actual infinite Y_j=S_j-S_{j+2}, through both parities. No inference about an alternating entire sum or an actual quadratic noncancellation is made from this coefficient statement.

## Shell, range, kernel, and physical topology

The second-order Taylor equation includes the correct factor one half and j1''(R)=-2kappa_R/R. There is no angular Taylor derivative along a fixed-angle radial graph. The all-degree associated-Legendre identity follows by differentiating the Legendre equation and using the exact derivative recurrence.

The positive ground state -rj1(r) on the annulus gives a nonnegative l=1 Dirichlet form. Adding [l(l+1)-2]/r^2 excludes every l>=2 resonance. The l=0 possibility would force b-a=pi and contradict tan a=a, tan b=b. Thus the shell kernel is exactly degree one. Green's identity and the real quadratic moment map reduce all adjustable shell conditions to the stated single real flux condition, which follows from div Im(conjugate(W)grad W)=0.

The outgoing central phase equations correctly give c_l=C_l-iq_{a,l} and C_l=(Re(tau_l)q_{a,l}-q_{b,l})/Im(tau_l) for l>=2. The l=1 Wronskian relation agrees with the flux condition. Rapid decay of C_l is necessary and sufficient for this isolated block in its stated divisible axisymmetric class; the sufficiency proof verifies the quotient's smooth extension at poles. The necessary entire-growth bound for N follows from n_l=Im(tau_l)C_l and the double-factorial denominator estimate. The artificial forcing 1/l! demonstrates exact nonrange but is never substituted for the actual plane-generated forcing.

The all-degree transfer signs follow independently either from the positive Hankel-square phase derivative or the ground-state determinant argument. Real phase traces pair azimuthal modes m and 2-m. The exceptional 0/2 pair has zero kernel by the full H inverse. Parseval with Im(tau_l)>0 removes all remaining degrees l>=2, and the missing phase partner removes l=1,m=-1. Exactly one real outgoing l=1,m=1 direction remains. Its quadratic cross terms have only sectors 0/2, while its square and interpolation cross term affect only l=1,m=1. Thus every nonresonant central coefficient is invariant under all homogeneous first derivatives.

The weighted-current identity and the exact G_R Wronskian residual were checked directly, including signs. These preserve the distinction between actual completed products and coefficientwise transfer.

The far-field topology addendum is valid: the primary Kirsch H1 premise, independently confirmed by the root, gives H1 convergence on a fixed collar; fixed-sphere trace and outgoing DtN give convergent Dirichlet and Neumann traces; and the smooth far-field kernel gives convergence in every fixed C^m norm. Its C-infinity conclusion does not require constants uniform in m.

## Reproduction and finite evidence

`replay_supplied_sources.py` copies only the two supplied executable Python blocks byte for byte and records the packet hash, exact byte offsets, line ranges, source hashes, interpreter, commands, return codes, and timestamps. It does not split or analyze mathematical proof text. All new files are confined to this isolated lane directory; the packet remains unchanged.

Both replays used the preinstalled interpreter `C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe` with `-X utf8`, returned exit code zero, and produced empty stderr. No installation, runtime change, branch action, publication, or Goal operation occurred.

Fresh artifacts:

- `complex_dipole_certificate.fresh.json`: full rational root brackets, root balls, both 64-row inverse enclosures, and all certificate assertions.
- `exact_angular_checks.json`: rational identity checks at degrees 3--64, derivative-Legendre norms at degrees 1--64, and exact Gram minors 3, 3, 8.
- Both unchanged copied source files and their `.stdout.log` / `.stderr.log` files.
- `SOURCE_BINDINGS_AND_REPLAY.json` and `CHECKSUMS.sha256`.

To reproduce again without overwriting this replay, copy the two source files into a fresh child directory and run them with the installed interpreter; give `certify_complex_dipole.py` a fresh `--output` path. The exact angular script writes beside itself.

## First unsupported implication and scope limit

No unsupported implication was found inside the assigned carrying arguments. The mathematical step from the actual completed defect to a nonzero growth lower bound remains explicitly unclaimed. This lane does not review all new A--D output-transfer statements or return the final native JSON. The separate root primary-source check has now discharged the reference boundary recorded in the earlier local checkpoint.

Terminal lane verdict: PROVED.

This verdict is scoped to the assigned carrying results; no first open arrow remains within that scope. The whole submitted-proof verdict belongs to the root adjudication.
