# Independent verification of exact output transfer and reflected-ray countertest

Terminal verdict: **PROVED**, restricted to the four submitted statements A-D and their stated carrying dependencies. Native JSON verdict: `correct`. No critical errors or gaps were found. The original physical Goal remains unresolved.

Run: `20260908T195321Z_68ebd90b6bf5`. `RH_MODE = AUDIT_RH`. All mathematical reviewers used GPT-6 Astra with ultra reasoning. Allowed history was the supplied complete proof packet, its explicitly identified dependencies, and the verification contract. Earlier verdicts and numerical exploration were not premises. No control state, Git branch, B workspace, Goal status, or publication was changed.

The source packet is `prompt.md`, SHA-256 `d17c2edd34719934565c14935a92a88440a304da9dff89e6ce16307a7b67380b`. The audit checks the supplied text itself; historical hash labels are not substitutes for mathematical evidence or fresh executable replays.

## Statement, hypotheses, and scope

Fix real 0<a<b, xi=a/b, D=b^2-a^2, and the spherical convention h_l=j_l+i y_l. The transfer has the exact Neumann ratio at all sufficiently large indices and arbitrary fixed finite real values below the cutoff. It acts in C_n^(3/2)=P_(n+1)' on entire functions of exponential type. Carrier parameters z are fixed and strictly positive. The radiation class has gamma>0 and complex epsilon_l=O(1/l).

A asserts joint entireness of the exact carrier kernel and its Borel-contour action on the completed function. B gives the two growing-ray corrections c1 and c2. C proves transport of the specified matching-phase radiation product and identifies the actual first-order remainder as a member of that class. D excludes a universal relative decaying-ray law across the permitted finite-cutoff conventions. These are separate assertions from noncancellation of the actual quadratic defect.

The actual application fixes the first two positive simple j1 roots. Their role in the carrying physical construction was checked separately from the arbitrary-radii hypotheses of A-D. Central-block range sufficiency is accepted only in the stated smooth divisible axisymmetric class.

## Main proof in textual order

Section 2 has the correct weighted norm and leading coefficient for C_n. Rodrigues integration by parts has no endpoint terms, and the beta-integral ratio gives the displayed projection coefficient for every n,r. Parity and orthogonality account for all other degrees. The resulting exact 0F1 carrier coefficients, factorial denominator, geometric multiplier bound, and compact polynomial estimates prove joint normal convergence. Uniform Borel-contour convergence allows projection and summation under the integral, including completed products.

Section 3 handles the complete negative-half-integer 0F1 tail. With q=floor(n/2), the first q Pochhammer factors have modulus at least n/2; every remaining factor has modulus at least 1/2. Consequently the distant absolute tail is at most n^(-q)exp(R^2/2). The first two terms and the controlled remainder give the displayed radial ratio expansion, eventual nonvanishing, and a global geometric bound after finite alterations. The regular carrier expansion and the A,B coefficients are correct.

Section 4 proves a bound for every angular index, not merely a central window. The exact lower-term ratio gives 1<=E_n(T)<=exp(n/(4T^2)). Exponential tilting and Poisson generating-function estimates control the entire complement of [mu/2,2mu]. On that interval the angular expansion is uniform through O(T^-3). The inverse moments exclude finitely many low indices; their omitted contribution is exponentially small. The exact fourth-order remainder in the expansion of 1/X has expectation O(mu^-3). Keeping the mixed term A/(4T^2) gives the stated c1 and c2. At z=b the result is c1=0, c2=(1-xi^2)/(2xi^2)>0.

Section 5 controls every alternating projection term using the positive Taylor comparison and the factorial ratio (n+1)c_(n+1)<=Kc_n. The full r>=1 contribution is O(c_n/n). The bound C'<=KC controls the entire angularly weighted sum, and fixed low modes are negligible because C dominates every polynomial. Complex relative errors are handled by absolute majorants, not positivity assumptions on the perturbed coefficients.

Section 6 has the correct positive Taylor coefficients for the radiation series and the exact same-r ratio in (6.2). Its convolution with a positive exponential satisfies the transfer lemma. Fixed finite Taylor indices carry vanishing relative weight, proving d_n/c_n->1. The leading radiation coefficients differ from 4^(-l)/(l!)^3 by positive polynomial factors; one maximizing term and a whole-series exponential majorant give the constant 3b/4^(1/3). Uniform tail control of the complex epsilon_l excludes cancellation and proves eventual nonvanishing. This yields both the relative mixed-carrier limit and the logarithmic formula.

Section 7 uses the exact positive difference Re(h_l(b)/h_l(a))-nu_l. Consecutive sufficiently large cutoff conventions differ at just one degree. The exp(+iat) coefficient at that degree is nonzero, so the two transforms differ by a nonzero polynomial. Two common relative exponential-decay laws would contradict this difference. No individual full decaying-ray asymptotic is asserted or inferred.

Section 8's application is justified by the independently checked carrying inverse and actual Y asymptotic. Multiplication by rho_l gives precisely gamma=aC and the b^(3l) triple-factorial coefficient. Finite exceptions can be included in finitely many epsilon_l without changing the tail hypothesis. The completed-load formulas preserve all cross terms and the location of the output multiplier.

The special z=b supporting identity is exact at all sufficiently large degrees. Low resonant j_l(a) values are never divided out. The regular-irregular product has no 1/l term and gives M_l=1+D/(2l^2)+O(l^-3); the same full Poisson estimates reproduce the positive second correction.

## Carrying proofs and computation

The first-order audit reconstructs the complete triangular boundary system, the residual subtraction defining H, and the recovery of rows zero and one from parity-constant residuals tending to zero. Fresh Arb/Acb arithmetic encloses both 64 by 64 finite inverses on the complete root intervals. Every inverse row sum is below 1000. The written all-tail estimate, including the omitted finite-to-tail entries in rows 128 and 129, proves ||H-H0||<10^-200. The Neumann-series bound then gives a full inverse of norm below 2000. The finite matrix computation alone is not treated as an infinite inverse.

The exact row equation gives bounded S and its analytic tail. Dividing S-q by the explicit nonzero asymptotic for q leaves a fixed exponential times a polynomial divided by (2j-5)!!, hence an error negligible compared with 1/j. The actual Y_j=S_j-S_(j+2) has the stated phase and positive constant C=xi/[2b^2(1-xi^2)]. The Cartesian boundary reconstruction verifies both poles.

The appended factorial decomposition correctly distinguishes coefficientwise multiplication from multiplication of angular functions. Fixed shifts, parity tails, geometric division, and polynomial factors preserve the stated classes. The two-stage bootstrap gives A3 linear remainders. Exact Wronskian identities, the nonpolynomial radiation component, quadratic cross terms, parity, A5 output replacement error, and the ordinary Borel representation all check. The C/J/G splitting retains the signs and exact symmetric cancellation.

The abbreviated product exposition omitted an E_(l-2)^0/E_l^2 factor in an exact ratio. The supplied uniform summation supplement explicitly corrects that formula before this submission and independently proves both single-carrier asymptotics with all-index absolute bounds. The corrected complete packet has no remaining gap at that point.

The carrying shell/range/kernel audit also checks the Taylor equation, complete shell resonance classification, moment-map reduction and automatic flux compatibility, isolated central range necessity and sufficiency, weighted-current formula, entire-growth necessity, artificial nonrange forcing, auxiliary Herglotz family, all-mode homogeneous kernel, and invariance under its one real parameter. None is promoted to a result about actual second-order noncancellation.

All three supplied executable programs returned exit code zero. Their full fresh JSON outputs equal the supplied JSON exactly. These include 54 projection checks, 11 angular correction checks, degree-3 through degree-64 angular identities, degree-1 through degree-64 norms, exact Gram minors, both full Arb inverse row lists, and root brackets. `REPLAY_COMPARISONS.json` records these comparisons. The executable sources, source bindings, and raw stdout/stderr are retained under `exact_replay/` and `carrying_audit/`.

## External references

The required arXiv theorem searches were performed first. They returned related or unrelated results, but no matching Kirsch theorem or DLMF identity; those results were not substituted for the cited sources. Primary web fallback resolved the references.

[Kirsch (1993), Theorem 2.1 and its proof](https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf), printed pp.83-87, matches the real C2 sound-soft domain derivative and outgoing convention. Its fixed-domain variational equation supports the stated linear incident variation and the smooth Herglotz base. The packet's fixed-collar trace, exterior DtN, and smooth-kernel argument supplies the further C^m far-field conclusion for each fixed m. The freshly retrieved PDF has the submitted hash `626e3d69b0ce94f6a7f8d0584d29c048a16994e642444cfb721ea7303cd48e34`; the relevant pages were inspected visually using installed Poppler.

The factorial square identity and initial/outgoing formulas match [DLMF 10.49](https://dlmf.nist.gov/10.49). The orientation of the Wronskian matches [DLMF 10.50.1](https://dlmf.nist.gov/10.50.E1), and the recurrences match [DLMF 10.51](https://dlmf.nist.gov/10.51). The angular sign convention is the Ferrers convention on [-1,1] in [DLMF 14.7.8](https://dlmf.nist.gov/14.7.E8). This is distinguished from off-cut associated Legendre definitions.

## Reproducibility, limitations, and first open arrow

Run the copied source programs with `C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe -X utf8`. For another replay, use a fresh child directory; the Arb script accepts a fresh `--output` filename. See both source-binding JSON files for the exact commands and packet locations. `statement_checks.json` and `reference_checks.json` contain the detailed persisted deductions. `CHECKSUMS.sha256` binds the immutable packet and all completed audit artifacts; runtime-owned `log.md` is excluded.

Verifier-side access failures are preserved separately: a CRLF-sensitive copy wrapper, a shell-quoted convenience comparison, failed web screenshots, and an unavailable optional Python PDF renderer. All were resolved using existing tools. They are not failures of the submitted mathematical programs. No software was installed or upgraded.

There is no first unsupported implication within the accepted A-D theorem and its carrying proof. The one first open arrow beyond this scope is: the exact completed two-radius defect with all cross terms -> a proved noncancellation or lower-growth bound. This audit proves no actual second-order obstruction, nonlinear equal-data family, pure-plane endpoint, distinct physical pair, or unrestricted uniqueness claim.
