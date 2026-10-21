# C156 concentric-shell hostile calibration

Author derivation. This section tests proposed implications; it does not
replace the original quartic by spheres or count as a new physical domain.

## 1. An exact nonzero eigenfield with an entire inner layer

Let \(0<a<b\), \(k=m\pi/(b-a)\) for an integer \(m\ge1\), and
\[
\phi(r)=\frac{\sin(k(r-a))}{r},\qquad a<r<b.
\]
The radial equation \(\phi''+2\phi'/r+k^2\phi=0\) and both Dirichlet
conditions hold exactly. Normals out of the inner and outer balls are
both the increasing radial direction, so
\[
q_\Gamma=k/a,\qquad q_\Sigma=k(-1)^m/b.
\]
The constant-density sphere formula, obtained by the complete addition
theorem and its degree-zero projection, is
\[
S_{|y|=a}q(x)=ik a^2q\,h_0^{(1)}(ka)j_0(k|x|)\quad(|x|<a).
\]
Since \(h_0^{(1)}(t)=-ie^{it}/t\), its value is
\[
h(x)=k e^{ika}j_0(k|x|).                                    \tag{CA.1}
\]
The power series of \(j_0\) makes this entire in \(x\in\mathbb C^3\).
It is nonzero. The outer layer inside the outer ball has the same value,
because \((-1)^m e^{ikb}=e^{ika}\). Both exterior layers also agree:
their outgoing coefficient uses
\((-1)^m\sin(kb)=\sin(ka)\). Thus the paired-layer identity holds in all
three regions and is compatible with a nonzero eigenfield.

Here
\[
\|\phi\|_{L^2(\Omega)}^2=2\pi(b-a),\qquad
\mathscr Q(\phi)=4\pi k^2(b-a)>0.
\]
This explicitly refutes a universal inference from nonzero eigenfield or
positive two-wall Rellich form to singularity of its inner field.
It does not refute plane-wave exclusion: (CA.1) is a radial standing wave.

## 2. All spherical multiplicities still give a strict plane residual

For the complete Dirichlet eigenspace of this concentric shell at an
arbitrary fixed \(k\), separation into all spherical harmonics gives radial
Sturm–Liouville equations. A nonzero component of degree \(\ell\) obeys
\[
k^2=\frac{\int_a^b[r^2|f'|^2+\ell(\ell+1)|f|^2]dr}
              {\int_a^b r^2|f|^2dr}
\ge\frac{\ell(\ell+1)}{b^2}.
\]
Thus only finitely many degrees occur. All \(m\), all radial solutions
and all accidental coincidences at \(k^2\) remain included.
Rotational invariance of the sphere layer preserves each harmonic degree.
If \(n(n+1)>k^2b^2\), the entire degree-\(n\) block of \(B\) is zero.
For every direction \(d\), however,
\[
\|c_n(k,d)\|=\sqrt{4\pi(2n+1)}\frac{k^n}{(2n-1)!!}>0.
\]
Consequently \(B_nz-c_n=-c_n\ne0\) for **every** candidate \(z\).
This is an exact finite Hankel certificate for the calibration geometry;
it explains how entire column fields and a plane-specific defect coexist.

## 3. Why its angular cutoff is unavailable on the original quartic

The quartic is invariant under signed coordinate permutations, not all
rotations. For \(X=x_1\partial_2-x_2\partial_1\),
\[
XP_1=4x_1x_2(x_2^2-x_1^2),
\]
which is not identically zero on its wall. At a Dirichlet wall,
\(X\phi=(X\cdot\nu)\partial_\nu\phi\), which need not have zero trace.
Thus the angular generator does not preserve the Dirichlet operator domain.
The full \(SO(3)\) separation used above cannot be imposed on this shell.

There is also a direct boundary test against a finite angular *zero
extension* of any nonzero quartic-shell eigenfield. Choose
\(r\in(\max\{r_*,\rho R_{\max}\},R_{\max})\). This interval is nonempty.
On an open set of directions \(R(\theta)<r\), the zero extension vanishes;
on a nonempty open set \(R(\theta)>r\), the sphere lies in the shell.
A finite sum of spherical harmonics is analytic on \(S^2\) and cannot
vanish on an open patch without vanishing everywhere. If the zero
extension had any finite angular cutoff on almost every such sphere,
it would vanish throughout an open subset of the shell; elliptic
analyticity would force the eigenfield to be zero. This contradicts the
nonzero hypothesis.

This last observation concerns the shell zero extension, **not** a theorem
that \(\mathcal H\phi\) cannot be a finite harmonic entire field. Scattering
can mix angular degrees. It therefore does not by itself give the missing
quartic Hankel residual.

## 4. Dependencies and scope

The radial equation, complete harmonic decomposition, addition theorem and
Wronskian normalization are the same as in the fully read C152/C155 bodies.
Primary formula check: NIST DLMF §10.50.1,
https://dlmf.nist.gov/10.50 ; the Hankel convention is
\(h_n^{(1)}=j_n+i y_n\). No new paper theorem is used.
Reproduce (CA.1) from the exact degree-zero formula and the sign
\(k(b-a)=m\pi\); reproduce the full-plane residual by the addition theorem
\(\sum_m|Y_{nm}(d)|^2=(2n+1)/(4\pi)\).

No universal per-column singularity assertion is made. No finite angular
standing wave has been substituted for the prescribed coefficient-one plane.
