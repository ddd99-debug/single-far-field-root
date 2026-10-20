# P002 author checks and remaining review boundary

This is an author self-check, not independent acceptance.

## Mathematical checks completed

- Far-field normalization: each Phi coefficient is 2i/H(a), giving
  F=4i cos(a theta_2)/H(a). The full angular norm is
  16pi(1+J0(2a))/|H(a)|². Optical constants give exactly
  Delta=2J0(a)-1-J0(2a), with no missing k or pi factor.
- Optical-only failure: exact strict signs at 7/4 and 2 imply a compatible
  root. No claim that optical compatibility alone is impossible survives.
- Hankel integral: the transferred t-kernel cancels the three remaining
  terms of the product ODE after multiplication by a(a²+t²)^(7/2).
  Zero and infinity boundary terms vanish with the stated bounds.
  The integral is positive, strictly decreasing in a, and strictly
  smaller than 2/(pi a).
- Global parameter cover: (0,3/2], [3/2,7/4], [2,5], [5,infinity)
  cover the complement of (7/4,2). The first and last use analytic
  inequalities, the middle intervals full-series bounds plus rational
  certificates. Endpoints are strict.
- Polynomial certificate: all 64 Bernstein signs passed. The separate
  checker uses reverse expansion and Horner composition, not the
  certificate generator's forward conversion.
- Y0 monotonicity: differentiation yields coefficients
  1, -1/5, -13/20, 8/45, -25/864 in t. Dropping the positive cubic
  and bounding t,t²,t⁴ by 1 gives 523/4320>0. The signed tails and
  positivity of J1 are retained.
- Y0 threshold: the exact rational margin above 7/16 is
  2222049809/1275605286912. The gamma bounds are certified by harmonic
  sums and a complete logarithm tail, not decimal constants.
- Ray exhaustion: r>=a is excluded by strict modulus decrease;
  0<r<a is excluded by the imaginary part and
  1/sqrt(pi a)<2/sqrt21<7/16<Y0(a).
- Geometry: a ray from a strict interior source exits any bounded open
  containing material through its boundary. No convexity, symmetry,
  normal nonvanishing, boundary analyticity or circle substitution occurs.
- Original k,d: scaled rotated coordinates restore the unit plane;
  translating sources and candidate wall gives the required phase
  e^{ik(d-theta).z} in F. Forward value and norm are invariant.
- Scope diagnostic: alpha=4i/(1+J0(2a)) pays the unrestricted two-source
  optical equation exactly for every a>0. There is no physical wall or
  actual counterpair asserted for this diagnostic.

## Execution record

`python results/R014_P/exact_certificate_002.py` through the requested
PowerShell pipeline returned exit code 1, output empty, and no log file.
The tool receipt was chunk 9c0ef7, wall time 0.2739 seconds.
Command discovery showed WindowsApps Python aliases. No Python success
or package installation is claimed.

`node results/R014_P/exact_certificate_002.cjs` returned exit code 0.
The full raw output is in exact_certificate_log_002.txt and all rational
values are in certificate_002.json.

`node results/R014_P/check_certificate_002.cjs` returned exit code 0.
The full raw output is in check_certificate_log_002.txt. It also checked
all ten content hashes listed in CHECKSUMS_001.sha256 unchanged.
No 001 file or its checksum manifest was written by this stage.

## Review boundary

This checks a scoped author theorem, not the whole original problem.
Fresh nonauthors have not reconstructed it. The whole-problem verifier
was not called; no supported service or Lean result is claimed.
NIST supplies only the explicitly stated standard real-axis formulas.
C001's carrying integral proof was read and reconstructed, not accepted
because of its author's label.

The single first open arrow toward a terminal result is the unsupported
representation of an arbitrary actual counterpair by C's normalized
two-source family. All original general branches remain open.
