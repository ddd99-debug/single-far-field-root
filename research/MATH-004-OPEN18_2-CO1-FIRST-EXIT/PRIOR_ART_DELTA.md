# 2024--2026 primary-source delta

## Scope and method

This is a delta beyond the prior-art maps in MATH-001 and MATH-003, not a new
survey of classical one-measurement results. Searches were run through
2026-09-03 against primary arXiv records, publisher article pages, and DOI
records using combinations of:

- sound-soft obstacle + one incident plane wave;
- single far-field pattern + smooth obstacle;
- fixed direction/frequency + Schiffer;
- two-surface Helmholtz trace observability;
- strict nested/free-boundary Helmholtz;
- annulus/doubly connected Schiffer;
- scattering poles/inside--outside duality.

The pre-existing MATH-001 treatment of Hongyu Liu's
[almost-sure result](https://arxiv.org/abs/2408.10132) and the pre-existing
MATH-001/MATH-003 audit of A. G. Ramm's fixed-data uniqueness claim were not
repackaged as new findings.

The negative search result below is evidence about the bounded search, not a
claim that no relevant paper exists.

## Direct one-wave results outside the OPEN-18.2 class

### Piecewise-linear cracks

X. Xu, G. Ma, and G. Hu,
[“Detection of a piecewise linear crack with one incident wave”](https://arxiv.org/abs/2405.05179)
(2024), prove a one-plane-wave uniqueness result for sound-soft
piecewise-linear cracks in two dimensions and develop reconstruction methods.
OPEN-18.2 concerns embedded smooth or analytic obstacle boundaries in three
dimensions, a strict-nested two-wall system, and an exact shell multiplicity
condition. The corner/crack mechanism therefore does not supply the required
separator.

### Polygonal generalized-impedance obstacles

H. Diao, H. Liu, and L. Tao,
[“Stable determination of an impedance obstacle by a single far-field measurement”](https://arxiv.org/abs/2302.01083)
(*Inverse Problems* 40 (2024) 055005), treat two-dimensional polygonal
impedance obstacles by corner microlocal analysis. Their later
[generalized-impedance preprint](https://arxiv.org/abs/2604.12835) (2026)
uses exterior-visible flat patches of polytope obstacles. Neither mechanism
applies to smooth/analytic two-wall shells or decides a coefficient-one
membership in a symmetry-neutral two-dimensional trace plane.

### One-shot reconstruction rather than exact uniqueness

R. Griesmaier and M. Hanke,
[“One Shot Inverse Scattering Revisited”](https://doi.org/10.1137/24M1709753)
(*SIAM J. Imaging Sci.* 18 (2025), 881--905), give a two-dimensional
far-field reconstruction algorithm for well-separated compactly supported
sources or scatterers. The result recovers location information through
rational approximation and filtered backprojection; it is not an exact
smooth-obstacle uniqueness theorem and contains no strict-nested PRE-N2
membership statement.

### Passive random-source data

T. Hohage and M. Liu,
[“Passive Inverse Obstacle Scattering Problems for the Helmholtz Equation”](https://doi.org/10.1137/24M1701812)
(*SIAM J. Appl. Math.* 85 (2025), 2486--2507), use Gaussian random sources and
near-field correlation measurements. Those data are neither a preassigned
coefficient-one plane wave nor one full complex far-field column.

## Nearby free-boundary and non-scattering results

### Exact doubly connected planar Schiffer-type domains

A. Enciso, A. J. Fernández, D. Ruiz, and P. Sicbaldi,
[“A Schiffer-type problem for annuli with applications to stationary planar Euler flows”](https://arxiv.org/abs/2309.07977)
(*Duke Math. J.* 174 (2025), 1151--1208), construct nontrivial doubly
connected planar domains carrying a Neumann eigenfunction locally constant on
each boundary component. This is the closest exact two-boundary
free-boundary result found. It differs from OPEN-18.2 in every load-bearing
gate: dimension two rather than three, Neumann rather than double Dirichlet
walls, no coefficient-one exterior plane wave, no outgoing scattering field,
and no exact complex multiplicity-two condition.

### Plane-wave non-scattering for penetrable media

N. Hovsepyan and M. S. Vogelius,
[“Scattering of plane waves”](https://arxiv.org/abs/2509.19716) (2025),
study conditions ensuring a nonvanishing scattered field in a two-dimensional
penetrable-medium variant of the Pompeiu/Schiffer problem. The setting is not
equality of two sound-soft obstacle far fields and has no strict-nested shell
trace fork.

### New planar Schiffer counterexamples

G. Cao-Labora and J. de Dios Pont,
[“Counterexamples to Schiffer's Conjecture”](https://arxiv.org/abs/2608.05114)
(2026), construct \(N\)-fold symmetric noncircular planar domains for the
one-boundary overdetermined Neumann problem.

M. J. Colbrook and G. Stepaniants,
[“A computer-assisted counterexample to the planar Pompeiu and Schiffer conjectures”](https://arxiv.org/abs/2608.01579)
(2026), rigorously certify a real-analytic ten-fold symmetric planar domain
with

\[
(\Delta+k^2)u=0,\qquad u=1,\qquad\partial_\nu u=0
\quad\text{on }\partial\Omega.
\]

These are important exact advances, but neither gives two Dirichlet zero
walls, a three-dimensional coefficient-one outgoing field, a
symmetry-neutral PRE-N2 shell, or a fixed authority-prescribed \(k,d\). They
cannot be promoted to OPEN-18.2 constructions.

## Operator-theoretic nearby results

X. Liu, J. Sun, and L. Zhang,
[“Generalized Rellich's lemmas, uniqueness theorem and inside-outside duality for scattering poles”](https://doi.org/10.3934/ipi.2026004)
(*Inverse Problems and Imaging*, 2026), study complex-wavenumber scattering
poles and inside--outside duality. Scattering poles have negative imaginary
part and correspond to incident-free fields; the paper does not provide the
real fixed-\(k\), coefficient-one anti-incident point observability required
by MATH-003 equation (M.31).

A. Hofmann and A. Strohmaier,
[“Relative trace formulas for obstacle scattering with Neumann and transmission boundary conditions”](https://arxiv.org/abs/2605.21201)
(2026), establish relative spectral trace formulas for several obstacles.
The trace-formula data do not constitute a linear separator for one fixed
coefficient-one Dirichlet far-field column and do not treat the nested
free-boundary membership system.

## Delta conclusion

No checked 2024--2026 primary source:

1. proves a two-surface incoming-adjoint observability theorem with a forced
   nonzero sample at \(-d\);
2. constructs the exact three-dimensional, strict-nested, coefficient-one,
   symmetry-neutral, \(m=2\) system;
3. validly excludes that system for all smooth or analytic pairs; or
4. identifies the Issue #78 \(D_-\)-generated artificial-wall trace with the
   ROUND027 \(D_+\)-physical trace before collision.

The new planar Schiffer counterexamples reinforce, rather than remove, the
need to keep boundary condition, dimension, symmetry, physical provenance,
and multiplicity gates explicit.
