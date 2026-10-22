# MAIN21 — two phase-source channels and the unchanged canonical source

Main personal derivation, 2026-10-14; AUTHOR_UNVERIFIED. No native call.
This is a new proposed full-source comparison, not N exclusion. All original
physical hypotheses and notation are those of accepted ddd197d425ff2446.
That fact supplies the literal all-H1 source functional and complete exterior
framework. The following source-channel deductions are proved here, not
silently attributed to its accepted statement. All pairings are linear first.

## 1. Complete current pushforward, with its cutoff paid

Keep U, rho=|U|, theta=arg U locally, vartheta=U/rho, J=Im(barU gradU),
a=|J|²/rho³ and mu=rho a=|J|²/rho². On the nonzero set, div J=0,
J dot grad theta=mu. We use only periodic functions of theta, never a global
argument. Let chi_eta(rho) vanish for rho<=eta and equal1 for rho>=2eta.
For every smooth periodic real F, integrate div[chi_eta F(theta) J]
over the complete shell. The vector is supported away from both walls and
the zero set. The result is

  0 = integral chi_eta F'(theta) mu
       + integral chi_eta'(rho) F(theta) J dot grad rho.       (21.1)

On eta<rho<2eta, |chi_eta' J dot grad rho|<=C|grad U|²,
since |J|<=rho|gradU| and |grad rho|<=|gradU|. The error tends to zero:
the layer shrinks to the zero set, which has zero volume, and gradU is
bounded. Also mu<=|gradU|². Dominated convergence gives

  vartheta_*(mu dx)=kappa dtheta,
  M:=integral_Omega mu=2pi kappa>0.                         (21.2)

To justify the constant measure without a black box, (21.1) annihilates
every smooth zero-mean periodic function (take its periodic primitive).
Density of trigonometric polynomials then identifies the finite measure.
If M=0, J=0 on the nonzero set. On a small connected fluid ball where
U!=0 its phase is constant. The corresponding real projection of U is
zero there, hence everywhere on connected G_- by continuation, impossible
for the fixed coefficient-one incident plane plus an outgoing field.
This uses the accepted actual-phase entrance, with no simple-divisor or
regular-level assumption. Thus integral mu vartheta^m=0 for every nonzero
integer m, including m=+-2.

## 2. Three sources, all complete walls and no resonance deletion

Let f0=a psi_a be the accepted canonical source. Introduce only mathematical
test sources f+=a vartheta and f-=a barvartheta, supported in the SAME shell.
They are not replacement physical fields or new illuminations. Let

  g0=R_out f0=v_a,    g+=R_out f+,    g-=R_out f-,
  Lg_j=-f_j in G_-,   Tr_-g_j=0,
  t_j=Tr_+g_j,        A_j=FF4 far field of g_j.             (21.3)

The measure trace/ball bounds in ddd's proof apply to a times ANY bounded
coefficient: they show f+- in L1 and ambient H^-1, literal F_j(w) on all
H1, and the same bounded-truncation H1/continuous exterior responses.
This is a direct application of those estimates, not a global H1 claim.
The forced shell weak Green identity paired with U and barU, both in the
ENTIRE E, gives

                    t0       t+       t-
  integral t_j bar r   0        M        0
  integral t_j r       0        0        M.                (21.4)

Indeed its right side is F_j(U)=integral f_j barU or
F_j(barU)=integral f_j U. For f0 both vanish by the complete E normal
equations. For f+- these are M and the zero +-2 moments of (21.2).
There is no assumption F_+ or F_- annihilates E, and all other resonant
conormals and lower spectral modes remain in their actual responses.
The displayed matrix uses only two tested modes, not an inverse that drops
the rest. All inner contributions vanish by the original zero inner trace,
not by deleting the inner source or replacing its conormal.

## 3. Exact radiation rank, not a canonical-source conclusion

For j,l in {0,+,-} define the ENTIRE radiation Gram matrix

  G_jl=integral_S² A_j(omega) overline(A_l(omega)) domega.

It is positive semidefinite. The phase block G_ph on {+,-} is positive
definite. If c+ A++c- A-=0, Rellich in connected G_+ makes the combination
zero there and hence its complete outer trace zero. Pairing that trace
with r and bar r in (21.4) gives M c+=M c-=0. This proves strict rank two
for the ORIGINAL correlated phase sources, without a uniform estimate over
geometries or an arbitrary-source example.

Moreover

  A0 in span_C{A+,A-}  iff A0=0.                         (21.5)

The proof is the same: exterior equality transfers to complete traces,
and the canonical column has both moments zero. Consequently the scalar
Schur complement of G_ph is zero iff the canonical source is nonradiating;
if it is radiating the full matrix has rank THREE. This is only an exact
finite-dimensional diagnostic. It supplies no rank<=2 upper bound.

Let H_jl=F_j(g_l), with the literal all-H1 source work. Integrate the
two forced equations over a bounded truncation of G_-, subtract conjugates,
retain the zero inner trace, and then take its outer sphere to infinity.
The FF4 flux is ik G_jl/(16pi²). Thus

  H-H*= -2ik G/(16pi²),
  G=-(16pi²/k)(H-H*)/(2i).                               (21.6)

The full real part of H is not positive by this identity. Every wall,
volume and spectral contribution is contained in the actual R_out here;
no equality of incoming and outgoing Green kernels is allowed.

## 4. Original coefficient-one plane and the first unpaid comparison

With q_j the complete inner conormal of g_j, zero extension gives
Lg_j^0=-f_j+q_j delta_Gamma-. Hence, with no FF4 normalization loss,

  <q_j,p|Gamma-> = F_j(p)-A_j(d).                         (21.7)

For j=0 the first term is delta_a²>0. For j=+,- it is the EXACT actual
phase moment integral a vartheta^(+-1) bar p, equivalently its conditional
phase expectation. These two terms are not zero or freely adjustable.
Equation (21.7) retains the full original inner source. The outer matrix
(21.4) alone does not determine either return or the real cross work in H.

The next probe is now concrete: use the fixed p, f0=a Q_a p and the TWO
same-field phase sources to evaluate the full cross work H_0,+/H_0,- and
its reverse entries, and test whether the original two-wall relation
forces the Schur complement in (21.5) to vanish or yields another
incompatible source restriction. Merely displaying G>=0, (21.6), or
renaming nonradiation as rank<=2 is NOT progress on that step.
N05's incoming-response correlation and MAIN20's phase-cut load are
possible source representations, not accepted premises. Incoming versus
outgoing conjugations must be handled explicitly: for example
overline(R_out(a vartheta))=R_in(a barvartheta).

Prior N03 already computed the full conditional-phase equation and radial
covariances; old max23 already tried the plane-gauge positive Laplace Schur
test. Those are not new mechanisms here. This finite full-radiation test
adds the specific invertible two-channel exterior observation (21.4), then
asks for the genuinely unpaid canonical cross correlation. Even success
at nonradiation would leave the accepted positive inner return's opposite
estimate unpaid. General N/X/CB/SC remain OPEN.
