# Findings and attempted attacks

No error was found in the two source proofs within their stated abstract
scope. Their conditional dependence and their explicitly missing actual
interface remain material. The new proof isolates a complete operator
identity instead of identifying different spectral bases.

The following attacks are fully resolved in PROOF.md:

- Angular derivative normalization: direct recurrence and factorial
  coefficient formula include the derivatives' (n+d)!/n! and every shell.
  A low Taylor coefficient is not a low angular coefficient.
- Spectral q_l versus Taylor dilation: P_t(w^2) contains the exact nonzero
  constant (t^4-t^2)/5. The Mellin spectral integral has the factor exp(s),
  because P_t uses t^(l+1), while the normalized symbol uses exp(-ls).
- Arbitrary low entries: define the exact epsilon_l,T there and enlarge
  a fixed constant. Nothing is erased from the whole operator identity.
- Infinite radial shifts: barycentric differences and a j! majorant
  justify the entire sum. This is not the scalar finite-shift closure
  theorem applied infinitely many times without a uniform bound.
- Flat radiation: a complete zero-germ radial multiplier maps finite-type
  inputs to exponential type zero, but need not vanish. A general R_T varies
  with T. A positive-type product with a flat block is not type zero.
- Different complete blocks: the exact Phi_d counterexample satisfies
  every abstract entire-carrier and scalar-kernel assumption separately,
  including nonzero constants. No A_R common-carrier representation exists,
  even on cofinite even degrees. Full proof uses exact coefficient ratios
  and the analytic-germ/flat alternative, not a numerical asymptotic guess.
- Overclaim against the whole sum: deliberately refuted within the example
  itself, since both its sum and difference have direct valid common-F
  identity representations. Thus no obstruction to the actual total sum,
  root's multi-amplitude alternative, or physical goal is inferred.

A usable conditional result is type(R_T C_a)<=b exp(-T) for fixed T>0,
given the supplied actual scalar representation and type(C_a)<=b^2/a.
The remaining complete expression retains a spectral semigroup integral;
its signed lower bound and nonzero effective amplitude are not established.

The original exact-check script was run once with stdlib Fraction arithmetic,
tool75db45 exit0. It checks867 angular entries,45 divided-difference and
semigroup monomials, and three exact finite coefficient-ratio examples.
These are diagnostics of the all-order formulas, not their proof. No Bessel
or actual-source code is imported. Complete code, JSON, stdout and empty
stderr remain. The stdout and raw JSON may have differing physical line
endings from PowerShell redirection; both are preserved and compared as
complete parsed JSON separately from byte hashes.

Real observation limitations: combined source read3da61d was truncated;
the relied-on complete source coverage was recovered in the two explicit
reads listed in SOURCES_AND_SCOPE. There was no command failure in this
task and no mathematical counterexample failure hidden. No claim is made
that finite diagnostics verify a pending native theorem.
