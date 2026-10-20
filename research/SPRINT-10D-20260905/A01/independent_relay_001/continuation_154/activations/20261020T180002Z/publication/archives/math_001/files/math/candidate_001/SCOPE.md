# Scope, old coverage, and evidence status

This is a delta_d-specific physical exclusion for the original quartic and its
strict dilates, at the original fixed frequency and direction with coefficient
one. The measure collision operator is unchanged; the theorem excludes its
particular element delta_d. It does not prove A154 or atom-freeness of that
kernel for all finite measures.

The new source estimate is the whole-integral bound (15) in PROOF.md. It
includes the actual complete inner-wall response. The final Green pairing
annihilates the entire shell eigenspace, without finite-mode replacement.

## Comparison with the completely read older bodies

* C152 PHYSICAL_EXCLUSION_SMALL_RHO states the explicit all-frequency range
  \(0<\rho\le\rho_0=\sqrt2/(5r_*)\). Its coordinate path and halfspace tube
  do not give the conjugate-coordinate source-plane bound in this candidate.
* C143 packet002's unconditional central theorem requires the competitor to
  lie in the ball of radius \(3/10\). For a dilate this gives
  \(\rho R_{\max}\le3/10\) (with the source's stated containment convention).
  It is not the present range.
* C143's further source-contact theorem is necessary/conditional; it does
  not establish that all contacts are field singularities or provide an
  unconditional exclusion for the new band.
* C152's explicit all-ratio sector bounds are \(k^2\le19c_{\rm cube}\),
  and \(k^2\le24c_{\rm cube}\) for body-diagonal directions, with
  \(c_{\rm cube}=\pi^2/(4r_*^2)\). Its complete-shell Poincare argument is
  reused with strictness newly derived here; the new corollary depends on
  the new source cutoff, not on rebranding that spectral identity.

The increment is nonempty in exact arithmetic. Since \(q<5/8\) and \(r_*>3/4\),
\[
 \rho_*>\frac9{20q}>\frac{18}{25},
 \qquad \rho_0<\frac{4\sqrt2}{15}<\frac25<\frac{18}{25}.
\]
Thus \(\rho=2/3\), for example, lies strictly inside the new source range
and outside both old explicit small-source ranges. This is an illustration,
not a replacement of the theorem's arbitrary original parameters.

Also \(R_{\max}<1\) gives \(k_*>25\pi/7\), while even the larger old
body-diagonal threshold satisfies
\[
 \frac{\pi\sqrt{24}}{2r_*}<\frac{10\pi}{3}<\frac{25\pi}{7}.
\]
Therefore the explicit all-ratio low-frequency certificate strictly extends
the older stated one. No unknown spectral event is asserted to exist.

The new ratio theorem holds at every positive frequency independently of the
non-effective C153 \(H(d)\). We neither claim that a displayed frequency is
below an unknown \(H(d)\), nor that every point of the new band escaped every
possible old parameter-specific spectral filter. The increment is a new
unconditional, uniformly stated source certificate and an explicit larger
all-ratio frequency interval. It is not a new enumeration of collision points.

## Endpoint and remaining regime

The regional source theorem is open at \(\rho=\rho_*\). At the minimum point
of the path, the actual source \((\rho_*q,\rho_*q,0)\) has zero radicand.
This diagnoses that representation on that path only. It does not prove an
actual field singularity. The all-ratio frequency corollary includes \(k=k_*\)
because the shell lower bound is strictly stronger for every nonzero function.

Candidate_001 does not claim any regional-source exclusion for
\(\rho\ge\rho_*\) at arbitrary high fixed \(k\). The subsequent remaining-regime
research is recorded separately; it does not inherit acceptance from this file.

## Verification and novelty

Independent review: NOT_RUN, by the explicit coordinator-owned separation.
Lean/Horizon: NOT_RUN. No blueprint_verified.md is written.
The exact arithmetic log checks identities and input bytes only.
The exploratory floating computation is preserved but carries no theorem.
No literature-priority or world-first claim is made. Canonical/control state,
branches, PR91, old Goal, and other projects are untouched.
