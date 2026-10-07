# Complete exact physical phase: independent verification

Run: `20260910T111007Z_b8ce28d06255`.

Terminal verdict: **PROVED**, limited to the submitted scoped theorem. The required verifier JSON verdict is `correct`. No mathematical critical error or gap was detected.

RH_MODE = `AUDIT_RH`. History visibility was limited to the current user packet, required verification skills, and public primary literature. The two mathematical helpers were explicitly requested as `gpt-6-astra` with `ultra`; the root inherited the configured role. Effective backend identity remains **UNVERIFIED**. No Lean or Archon build is claimed, and agreement among reviewers is not the proof evidence.

## Exact theorem and hypotheses

Let the incident field be exactly exp(iz), with coefficient one and k=1. Let

    g0 = 2710564338967/10^12,
    mu0 = 7894904058377/10^13,
    epsilon = 1/100000,
    D_g = B_3(0) union B_3((6+g)e_z).

For the genuine outgoing sound-soft total field, q_g(mu) is its increasing-r normal derivative on the first radius-3 sphere. Throughout the entire closed real rectangle |g-g0|<=epsilon, |mu-mu0|<=epsilon, the fresh exact certificate proves

    9 < |q_mu|^2 < 10,
    23 < Im(q_mumu conjugate(q_mu)) < 25,
    5/2 < Im(q_mumu/q_mu) < 27/10.

In particular q_mu is nonzero and the phase numerator is positive. The complete physical-root certificate also proves at least one actual q=0 in that rectangle. At every such root, the smooth spherical second-wall theorem gives positive local radial and latitude widths excluding every other exterior zero. The widths need not be uniform over roots or parameters. Axial symmetry extends this neighborhood around the full critical circle.

The rectangle is strictly away from the poles and has g>0. The two disjoint balls have analytic boundary, are bounded and open, and have connected exterior. A first-ball annulus with r-3<g/2 is disjoint from the second closed ball. These facts establish the stated local physical domain and normal orientation.

For an already fixed k>0 and d, choose O in SO(3) with Oe_z=d and compose with x=k O^T X. The incident wave becomes exactly exp(ik X dot d), still with coefficient one. Normal and angular normal-trace derivatives gain the positive real factor k; the phase numerator gains k^2 and the ratio is unchanged. The scaled local exclusion is therefore valid for that fixed incidence.

## Evidence and dependence checks

The complete sequential record is [SEQUENTIAL_AUDIT.md](SEQUENTIAL_AUDIT.md). It covers the submitted phase proof, complete root dependency, general and spherical local theorem, all-degree translation proof, interval source code, and raw JSON assertions. Supporting independent audits are [physical bridge audit](physical_bridge_audit/AUDIT.md) and [derivative/local audit](phase_local_audit/RESULT.md).

The root dependency was reconstructed from normalized source-boundary coefficients through exact all-degree translation, whole-space transfer bounds, a validated finite inverse, Banach perturbation of the infinite operator, and the physical exciting-field Wronskian relation. The high normal trace is controlled from an auxiliary-sphere exciting trace; an undifferentiated small residual is never differentiated.

The outgoing condition was checked uniformly at infinity using the finite Hankel polynomial with a fixed r_*>a. Specifically, |r exp(-ir)h_l(r)/h_l(a)| is bounded by a exp(r_*)(a/r_*)^l, and the r^2-weighted Sommerfeld defect has the same bound times l+1. These summable majorants validate physical radiation for the complete square-summable coefficient vector. Boundary smoothing and exterior uniqueness identify the reconstruction with the physical sound-soft field.

For first and second angular derivatives, the retained evaluation norms contain exactly (2l+1)^3 w_r(l)^2/(9 gamma_l^2). The true high modes instead use the exciting-field bound and complete exponentially weighted sums of degrees 7 and 11. The resulting summable derivative tails justify uniform termwise differentiation twice. The separate [independent rational computation](phase_local_audit/independent_derivative_budget.py) imports no author code and evaluates the tails by differentiating rational generating functions, rather than forward differences. It independently proves the error slacks 1/10000 and 1/10 using Fraction and integer square-root bounds.

For the local theorem, F=U/(r-a) extends smoothly one-sided. The real IFT for Re(F/q'(mu0)) captures every possible complex zero in a unique real graph. Its imaginary part has a nonzero leading t^2 coefficient, bounded away from zero after shrinking; therefore no sequence, nonsmooth set, or proposed second wall of exterior zeros can evade the conclusion. The general smooth-wall proof was checked as well. Its auxiliary annular example is exact but remains explicitly auxiliary.

The Brouwer root proof differentiates only the exact finite comparison F_N. The complete physical function is continuous and has a separately certified uniform error. Both exact map deviations are strictly below the rectangle halfwidth, and C0 has nonzero exact determinant. Thus a fixed point supplies an actual physical root, without declaring a floating parameter pair exact.

## Fresh computational reproduction

The packet [prompt.md](prompt.md) was frozen by SHA256. Only explicitly labeled accompanying file code fences were extracted; the proof was read in its textual order. [extraction_manifest.json](extraction_manifest.json) records the packet and extracted file hashes. The six reproduced Python files are byte-identical to their extracted submitted counterparts.

Execution used only

    C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe

with Python 3.12.14. The first run failed at import because this virtual environment did not expose NumPy. That unmodified attempt and traceback remain in [execution_records.json](execution_records.json) and [initial log](reproduction/phase_certificate.py.fresh.log). NumPy 2.3.5 was already installed in this same interpreter's base runtime. Its existing site-packages directory was exposed through PYTHONPATH only to the child processes; the interpreter and packages were not replaced or modified. No package, runtime, library, or environment was downloaded, installed, bootstrapped or upgraded. See [installed_numpy_probe.log](installed_numpy_probe.log).

The successful executed sequence was:

1. `phase_certificate.py`: exit 0, all exact phase assertions pass.
2. `check_phase_exact.py`: exit 0, all requested strict rational corollaries pass.
3. `root_certificate_library.py`: exit 0, whole physical root certificate passes.
4. `check_exported_assertions.py`: exit 0, raw root and tail assertions pass.

Logs and timings are recorded in [execution_records_installed_numpy.json](execution_records_installed_numpy.json), with complete raw output under [reproduction](reproduction/). The regenerated phase, core and tail JSON are each identical to the corresponding supplied JSON as parsed data; see [reproduction_comparison.json](reproduction_comparison.json). Only formatting and log timing differ. All comparisons used exact integer endpoints or Fractions, never decimal displays.

To reproduce elsewhere inside the isolated verifier workspace, make a fresh verifier-owned directory, copy the six supplied Python files there, and run the four scripts above with the specified interpreter. If needed, expose the already installed `sys.base_prefix/Lib/site-packages` to that child process as done in [run_reproduction_installed_numpy.py](run_reproduction_installed_numpy.py). Do not run these scripts in an author directory: their JSON destination is the library's directory.

## External references and operational limitations

Actual arXiv theorem searches preceded web fallbacks. Exact identity matches, differing normalizations and unrelated search results were compared rather than accepted by title. The source records are [reference_checks.json](reference_checks.json), [raw retrieval log](physical_bridge_audit/retrieval_log.json), and [download provenance](physical_bridge_audit/source_provenance.json).

The translation convention matches the scalar theorem with translation vector -R e_z. Its all-zero harmonic specialization retains every phase and normalization factor. [Dufva, Sarvas and Sten, equations (41), (46)-(49)](https://www.jpier.org/ac_api/download.php?id=07121203).

The factorial/Gaunt, finite Hankel, positive modulus, Bessel series, Wronskian and addition identities match the exact formulas used in the proof and code. [DLMF 34.3](https://dlmf.nist.gov/34.3), [10.49](https://dlmf.nist.gov/10.49), [10.53](https://dlmf.nist.gov/10.53), [10.50](https://dlmf.nist.gov/10.50), [10.51](https://dlmf.nist.gov/10.51), [10.60](https://dlmf.nist.gov/10.60).

Exterior uniqueness allows a disconnected obstacle with connected exterior, as required here. [Chandler-Wilde et al., section 2.1](https://centaur.reading.ac.uk/28187/1/Numerical-asymptotic%20boundary.pdf). The independent Legendre derivative bounds also agree with Proposition 3 in the opened version of [Johansson and Mezzarobba](https://arxiv.org/pdf/1802.03948); the search index used an earlier proposition number.

Browser retrieval failures were preserved and recovered through allowed direct retrieval of public mathematical primary literature. An incidental local UTF-8 log read initially used the Windows GBK default and failed; rereading explicitly as UTF-8 recovered it without changing the source. None of these operational failures is evidence against a mathematical statement. Every mathematical check has zero critical errors and zero gaps.

## Scope and first open arrow

No unsupported or false line remains in the scoped submitted proof. No repair of its mathematical statement or code was needed.

The original unrestricted fixed-incidence inverse-obstacle alternatives remain **OPEN**. The one first open arrow outside this completed scoped result is:

    Local critical-circle and phase information -> construction or exclusion
    of a second complete admissible physical zero boundary sufficient to
    resolve the original exact alternative A or B.

The certificate neither supplies a pair of distinct equal-far-field obstacles nor establishes global uniqueness. It makes no statement about other roots, configurations, phase-compatible branches, or global closure of another wall. No canonical state, branch, other workspace, Goal, publication or merge was modified.
