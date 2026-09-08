# Independent verification of the two bundled auxiliary statements

Run: `20260908T200809Z_a331d159df8d`  
RH_MODE: `AUDIT_RH`  
Allowed history: current complete submitted packet and its explicitly named carrying sources. No earlier verifier verdict or reviewer conclusion is a premise.  
Mathematical audit policy: `gpt-6-astra / ultra`; both delegated mathematical auditors were explicitly launched with that pair.

Terminal verdict: **PROVED**, restricted to the two submitted auxiliary statements. The verification JSON uses the required corresponding verdict `correct`.

## Statement and hypotheses

The first statement concerns the canonical exact infinite first derivative at the complex dipole base, with k=1, d=e_z and a,b the first two positive j1 roots in the specified rational intervals. It asserts particular signs at degrees 75,77,79, strict finite lower bounds for C40,C60,C80, and a necessary finite L2 bound for a smooth purely outgoing coefficient of epsilon squared under either specified linear incident path. It does not assert existence of that second-order coefficient.

The second statement concerns normalized integer-order Neumann factors for every fixed R>0. It asserts the exact integer contour identity, holomorphic domains, generating function, absence of a compact finite-order complex-distribution moment representation for every integer shift L>=0, and a meromorphic interpolation of the sufficiently high standing coefficients. It makes no pole-free or vertical-growth assertion about that quotient.

The first- and second-order conventions are unchanged: h=j+i y, positive central harmonic exp(i phi)sqrt(1-t^2)P_l', angular measure dOmega, and U_epsilon=U0+epsilon W+epsilon^2 Z+o(epsilon^2).

## Sequential proof findings

No substantive critical error or gap remains in the supplied complete proof. The statement-by-statement audit records, including detailed deductions and reference checks, are retained in the run memory and exported beside this report.

### Actual full-field interval theorem

The forcing estimate was reconstructed with its constant. From |r_j|<=(3/2)8^j/(2j+1)!! and |e_j|>xi^(j-1)/5, monotonicity and xi>1/2 give |q_j|<(15/128)16^j/(2j-3)!!<Q_j. The exact principal solution extended by zero has zero residual on F and finite-vector contributions outside F only in rows 130,131. The complete M33 inverse therefore gives the stated epsilon_S.

The 128 finite indices and the two all-index ratio estimates give exactly the displayed weighted E_Y bound. The positive Hankel-square identity proves |tau_l|<=a/b<1 and |h_(l-1)/h_l|<=1. The derivative recurrence gives |lambda_l|<=l+2 at these radii, including l=0 separately. Every column of lambda B is bounded by 5(l+2)^3, so transfer from high input degrees into low output degrees is covered.

The physical G tail uses 8^l at both radii. Its successive majorant ratio is at most (8/261)(263/261)<1/8. This gives epsilon=5E_Y+E_G<2.018e-82. Both full quadratic products are subtracted before projection; 9(4B0 epsilon+2epsilon^2)<100B0 epsilon covers mixed and quadratic error terms. The weighted projection norm is at most (2l+1)/3. Only after these coefficient balls are enlarged is the actual output tau multiplier applied.

The v3 replay confirms:

| Quantity | Certified consequence |
|---|---|
| q_a,75; q_b,75; Re tau75 | All strictly positive |
| (Re tau75 q_a,75)/(-q_b,75) | [-0.174353252476820919 +/- 6.27e-19] |
| m77 | [754292995.917138 +/- 6.35e-7] |
| m79 | [-1970407275.621 +/- 3.83e-4] |
| abs(C40) | >10^41 |
| abs(C60) | >10^70 |
| abs(C80) | >10^102 |

The second-order phase equations force c80=C80-i q_a,80. The norm of its positive angular harmonic is sqrt(4 pi*80*81/161)>22.48. Orthogonality yields a necessary L2 lower bound with ball [4.08632517543e103 +/- 2.09e91], hence strictly greater than 10^103. Other degrees and azimuthal sectors cannot cancel this norm. The plane-minus-base correction changes only a real multiple of Psi in the phase quotient.

### Normalized Neumann interpolation and moment obstruction

The integer contour deformation adds the segment from -iR to zero with sign +i R^(2l+1) integral exp(iRv)(1-v^2)^l dv. Taking its real part gives -B_R(l), exactly as submitted. The finite-segment correction is retained. Compact-w domination gives A_R entire and B_R holomorphic on Re w>-1. The regular j integral and reciprocal Gamma factors give the stated meromorphic standing interpolation on Re w>1, agreeing at all sufficiently large integer orders; finite exceptional conventions remain separate.

The corrected Rayleigh factor gives the generating function cos(R sqrt(1-z))/sqrt(1-z) on |z|<1. For each shift L, the beta-weighted pushforward of a hypothetical finite-order distribution remains a finite-order distribution supported on [0,1]. Its Cauchy transform equals the shifted generating function. Along T+i, all real-x denominator estimates, including a fixed cutoff neighborhood, bound that transform by O(T^(2m+1)). The explicit generating function instead grows superpolynomially like exp(R sqrt(T)) up to powers. A fixed subtracted polynomial and division by z^L cannot remove this growth. The contradiction applies to complex distributions and every L>=0.

### Complete carrying dependencies

The M33 audit checks the physical first-order trace, all-degree B identity, exact tail-sum reduction including rows zero and one, finite inverse plus analytic Neumann-series bridge, supergeometric convergence, outgoing extension, and Cartesian pole reconstruction. The finite inverse is independently replayed, not inferred from an earlier verdict.

The M34 audit checks the epsilon-squared Taylor coefficient, complete shell resonance exclusion, real moment-map reduction and automatic flux compatibility, exact central outgoing phase equations, and the necessary-and-sufficient isolated central range criterion only in the stated smooth divisible axisymmetric class. Weighted-current identities, entire-growth necessity, the distinct artificial nonrange forcing, and the auxiliary fixed-Herglotz family are valid within their respective scopes.

Both all-mode kernel proofs give precisely the single real l=1 homogeneous outgoing freedom. Its linear cross terms have azimuthal sectors zero and two; its square contributes only degree one. Thus no nonresonant central coefficient changes. This invariance is not itself a nonrange theorem.

The actual infinite Y asymptotic follows from the exact HS=q row error and its nonzero forcing asymptotic. The factorial-class bootstrap, real Neumann comparison, A3 linear remainders, exact nonpolynomial radiation component and logarithmic growth constant 3b/4^(1/3), retained quadratic cross terms, A5 completed-output error, and ordinary Borel representation all pass. Coefficientwise multiplication is distinguished from multiplication of angular functions.

The complete uniform supplement proves both single-carrier asymptotics with all-index error bounds. It explicitly restores the missing E_(l-2)^0/E_l^2 factor in the retained abbreviated exposition. There is therefore no unresolved gap from that historical abbreviation. A harmless section-number cross-reference in the decomposition does not affect the argument.

## External references

External statements were checked with the required arXiv theorem search first, followed by primary-source checking where needed. Similar but inapplicable retrieved results were not accepted.

- [DLMF 10.49](https://dlmf.nist.gov/10.49): finite outgoing Hankel polynomial, integer Rayleigh formula and positive square identity, with matching integer spherical order and h^(1)=j+i y convention.
- [DLMF 10.50](https://dlmf.nist.gov/10.50) and [10.51](https://dlmf.nist.gov/10.51): Wronskian sign and radial recurrences.
- [DLMF 10.60.7](https://dlmf.nist.gov/10.60.E7): plane Legendre expansion and its differentiated specialization.
- [DLMF 14.7](https://dlmf.nist.gov/14.7) and [14.17](https://dlmf.nist.gov/14.17): associated-Legendre convention and norm.
- [Kirsch (1993), Theorem 2.1 and its proof](https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf): real C2 shape deformation, outgoing derivative and boundary trace. The fixed-domain linear variational proof supports the explicitly explained Herglotz and linear incident-field extensions. The submitted fixed-collar addendum supplies the separate C^m far-field deduction. The primary PDF was freshly retrieved, relevant pages read and page 83 rendered and inspected.

## Reproduction and source bindings

All executions used the installed interpreter:

`C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe`

Runtime: Python 3.12.14; python-flint 0.7.1. No package, runtime, browser or environment was installed or changed.

The untouched v3 source SHA256 is `39d849b6bc9dbf63d9b90aba8cd09101b30dd82c15fd8d6c3ccad1093ba6e74b`. The M33 manuscript hash is `7981c6d507e0aaf211ca8a2c865c645b4a330a121b1cffbcf8759c93f9504b11`.

The three supplied programs were copied byte-for-byte to `replay/` and executed at their supplied precision: v3 at 2048 bits, M33 finite inverse at 768 bits, and exact angular checks with fractions.Fraction. Every exit code was zero. All three JSON outputs match the supplied data exactly, excluding only the regenerated v3 timestamp. Full stdout, stderr, code and output are retained. An additional separate v3 replay exposes all 128 principal-system residual balls, each containing zero; this is only a consistency check, not a substitute for the validated solve or infinite proof.

For another replay, use a new empty directory inside this verification workspace, copy the three preserved scripts there, and run each with the interpreter above and `-X utf8`. Their defaults write JSON beside the copied scripts. Compare the mathematical JSON fields and v3 source hash against `replay/`; allow the v3 timestamp to differ. `replay_manifest.json` records exact executed commands, and `replay_checks.json` records the checked inequalities.

## Scope limitations and first unproved line

There is no first unsupported implication within the two requested theorem statements. The explicitly excluded arrow remains: the completed actual N has a lower growth bound exceeding the necessary order-one-half bound, or equivalently sufficient evidence that its forced C sequence is not rapidly decreasing. Neither the finite large coefficients nor the separate nonzero radiation component supplies that arrow.

Actual second-order failure, a nonlinear equal-data family, the coefficient-one plane endpoint, an original physical pair and original obstacle uniqueness remain unproved. No original Goal or canonical project state was changed. No Lean formalization or proof-assistant axiom audit is claimed.
