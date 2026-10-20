# Actual multipole-radius attack: exact equations and the first unpaid bound

AUTHOR_RESEARCH. This document is a substantive remaining-regime attempt,
not a new physical exclusion theorem. Candidate_001 remains frozen.
The input suggestion is `data/c154.refs/ACTUAL_MULTIPOLE_RADIUS_ATTACK_004.md`.
Every frequency below is the original fixed positive \(k\).

## 1. The actual density supplies an additional exact identity

Write \(\Gamma=\rho\partial K\), \(s=|\xi|\), and
\(\gamma=\partial_{\nu_D}U_D\). Let \(U^0\) be \(U_D\) outside \(D\) and zero
inside. Since its Dirichlet trace is zero, distributional integration by
parts gives
\[
 (\Delta+k^2)U^0=\gamma\,\delta_\Gamma.
\]
Our fundamental solution satisfies \((\Delta+k^2)\Phi_k=-\delta\).
Consequently \(U^0-p+S_\Gamma\gamma\) is a global homogeneous Helmholtz
distribution, is smooth by interior elliptic regularity, and is outgoing.
The entire outgoing uniqueness theorem makes it zero. Therefore
\[
 S_\Gamma\gamma=p\quad\hbox{throughout }D,\qquad
 U_D=p-S_\Gamma\gamma\quad\hbox{outside }\overline D.                 \tag{M1}
\]
This is valid at interior Dirichlet eigenvalues as well. It does not use
invertibility of a single-layer boundary operator. The density in both
identities is the same actual full normal response.

Use orthonormal complex spherical harmonics and
\(\mu_{\ell m}=\overline{Y_{\ell m}(d)}\) for the original plane wave.
The spherical addition theorem for the outgoing fundamental solution is
\[
 \Phi_k(x-\xi)=ik\sum_{\ell,m}
 j_\ell(k r_<)h_\ell^{(1)}(k r_>)
 Y_{\ell m}(\widehat x)\overline{Y_{\ell m}(\widehat\xi)}.
\]
It converges with its required derivatives on compact sets with
\(r_< <r_>\). Apply it first on a ball \(r<\rho r_*\), then on
\(r>\rho R_{\max}\). Comparing analytic radial functions, rather than
dividing at a possibly vanishing value of \(j_\ell\), proves
\[
 \int_\Gamma\gamma(\xi)h_\ell^{(1)}(ks)
       \overline{Y_{\ell m}(\widehat\xi)}\,dS
   ={4\pi i^{\ell-1}\over k}\mu_{\ell m},                            \tag{M2}
\]
\[
 u_D^s(r\theta)=\sum_{\ell,m}b_{\ell m}h_\ell^{(1)}(kr)Y_{\ell m}(\theta),
 \qquad
 b_{\ell m}=-ik\int_\Gamma\gamma j_\ell(ks)\overline{Y_{\ell m}}\,dS .
                                                                        \tag{M3}
\]
These are exact infinite systems. M2 retains the full factorially weighted
correlation of the actual response with the incident plane. M3 alone with
a smooth-density estimate loses that correlation.

## 2. The exact quartic high-order system

Set
\[
 A(\theta)=\sum_j\theta_j^4,\quad
 R(\theta)^2={2\over1+\sqrt{1+4A(\theta)}},\quad
 \kappa=\rho k,
\]
\[
 J_\ell(t)={(2\ell+1)!!\over t^\ell}j_\ell(t),\qquad
 H_\ell(t)={i\,t^{\ell+1}\over(2\ell-1)!!}h_\ell^{(1)}(t).
\]
Use \((-1)!!=1\). For fixed positive \(k,\rho\) both normalized functions
are \(1+O(1/\ell)\), uniformly on the compact interval of arguments
\(\kappa[r_*,R_{\max}]\). This is a fixed-argument statement only.
For example the power series for \(J_\ell\) gives directly
\[
 |J_\ell(t)-1|\le
 \exp\{t^2/[2(2\ell+3)]\}-1
\]
on bounded positive intervals.

Let
\[
 {\cal J}_\rho(\theta)=\rho^2R(\theta)^2
        \sqrt{1+|\nabla_{S^2}\log R(\theta)|^2},\qquad
 g(\theta)=\gamma(\rho R(\theta)\theta){\cal J}_\rho(\theta).
\]
With \(\langle f,Y\rangle=\int f\overline Y\,d\theta\), M2 becomes
\[
 \left\langle R^{-\ell-1}H_\ell(\kappa R)g,Y_{\ell m}\right\rangle
 ={4\pi i^\ell\rho^{\ell+1}k^\ell\over(2\ell-1)!!}\mu_{\ell m}.       \tag{M4}
\]
The outgoing moment needed in M3 is instead
\[
 M_{\ell m}=\rho^\ell
       \left\langle R^\ell J_\ell(\kappa R)g,Y_{\ell m}\right\rangle,
 \qquad b_{\ell m}={-ik^{\ell+1}\over(2\ell+1)!!}M_{\ell m}.          \tag{M5}
\]

Thus the exact radial algebra has been inserted, rather than replaced by
a sphere. In particular, if \(B=(1+\sqrt{1+4A})/2\), the two leading
weights are \(B^{(\ell+1)/2}\) and \(B^{-\ell/2}\).
Although \(A=3/5+(A-3/5)\), with \(A-3/5\) a degree-four spherical
harmonic, these functions of \(A\) are not polynomials of bounded degree.
Their harmonic product expansions include every permitted Gaunt coupling
from all powers of \(A-3/5\). Derivatives of the weights carry powers of
\(\ell\). Small real variation of \(R\) is therefore not an
\(\ell\)-uniform small perturbation of a diagonal boundary matrix.

M4 is not permission to replace \(H_\ell\) by 1 in a weighted inverse:
even its relative \(O(1/\ell)\) error is multiplied by \(R^{-\ell-1}\)
and acts on the entire coupled response. No useful inverse estimate for
this infinite moment system has been proved here.

## 3. What outgoing radius would suffice, with both Green terms

Put \(r_c=\sqrt2\,c_*\), where \(c_*\) is the exact minimum in candidate_001.
A sufficient actual estimate is
\[
 \limsup_{\ell\to\infty}\|M_\ell\|_{\ell^2_m}^{1/\ell}<r_c.          \tag{M6}
\]
For any radius \(s_0\) strictly between the left side and \(r_c\), M3 and
the fixed-argument large-order Hankel formula converge with all fixed
derivatives on every real compact set \(r>s_0\). To see the root test,
\[
 h_\ell^{(1)}(kr)
  =-i{(2\ell-1)!!\over(kr)^{\ell+1}}(1+O(1/\ell));
\]
in M3 its product with M5 is a constant times
\(M_{\ell m}r^{-\ell-1}/(2\ell+1)\). Angular and radial derivatives add
only polynomial factors at each fixed derivative order. The series
already equals the actual scattered field for \(r>\rho R_{\max}\);
it therefore continues that same germ, and retains its outgoing condition.

Choose \(R_{\rm src}\) strictly between \(s_0\) and \(r_c\).
The continued scattered field has smooth value \(\psi\) and outward
derivative \(\chi\) on this sphere. Its complete exterior representation is
\[
 u_D^s(z)=\int_{|\xi|=R_{\rm src}}
  [\,\psi(\xi)\partial_{\nu_\xi}\Phi_k(z-\xi)
       -\Phi_k(z-\xi)\chi(\xi)\,]\,dS_\xi .                         \tag{M7}
\]
This sphere would be a representation surface for an actual continued
germ, not a replacement obstacle.

For every signed permutation of the frozen path, writing \(z=X+iY\),
\[
 |X|-|Y|=\sqrt2(a-b)\ge r_c>R_{\rm src}.
\]
If its source radicand is real, it is positive, since
\(|X-\xi|>|Y|\). Thus all roots in M7 stay on the physical principal
branch. On its tail \(\sqrt{(z-\xi)^2}=b s_{\rm lead}+O(1)\) with
bounded imaginary part. Both \(\Phi_k\) and
\(\partial_{\nu_\xi}\Phi_k\) are \(O(1/b)\), uniformly on the sphere:
the latter follows from
\[
 \partial_{\nu_\xi}\Phi_k
 =-{e^{ikw}\over4\pi w}(ik-w^{-1})
            {(z-\xi)\cdot\nu_\xi\over w}.
\]
All of M7 is \(O(1/b)\). Its continuation agrees with the physical field
near the outer real wall by unique continuation in the common exterior.
The complex-wall zero propagation and unchanged-plane exponential
contradiction of candidate_001 would then apply.

Here \(r_c<r_*\): since \(s_*>5\),
\(2c_*^2<1/\sqrt5<(\sqrt5-1)/2=r_*^2\). Thus that outer real wall really
is outside the proposed representation sphere. No step in this
conditional implication assumes the representation that M6 is meant to pay.

## 4. The sharp limitation of the elementary source bound

Consider the moment operator on arbitrary \(L^2(\Gamma)\) densities,
\[
 {\cal M}_\ell f
   =\left(\int_\Gamma f\,s^\ell J_\ell(ks)
                    \overline{Y_{\ell m}}\,dS\right)_{m=-\ell}^{\ell}.
\]
The addition theorem gives the exact Hilbert--Schmidt norm
\[
 \|{\cal M}_\ell\|_{\rm HS}^2
 ={2\ell+1\over4\pi}\int_\Gamma
                s^{2\ell}|J_\ell(ks)|^2\,dS.                      \tag{M8}
\]
Its rank is at most \(2\ell+1\), so its operator norm is at least the
Hilbert--Schmidt norm divided by \(\sqrt{2\ell+1}\), and is at most
the Hilbert--Schmidt norm. Every neighborhood of a point where
\(s=\rho R_{\max}\) has positive surface measure.
Uniform \(J_\ell\to1\) and these two bounds prove
\[
 \lim_{\ell\to\infty}
       \|{\cal M}_\ell\|_{L^2\to\ell^2}^{1/\ell}
       =\rho R_{\max}.                                           \tag{M9}
\]
This is an exact obstruction to the inference
“bounded full response in \(L^2\), followed by moment extraction, gives
radius \(<\rho R_{\max}\).” It is NOT a counterexample for the actual
density: maximizing test densities in M9 may depend on \(\ell\).

The raw bound is useful only when \(\rho<r_c/R_{\max}\), which is
strictly less than \(\rho_*\), because \(\sqrt2 q<R_{\max}\).
Thus an uncorrelated sphere bound does not even recover all of
candidate_001's regional interval.

## 5. Exact full high/low elimination of the actual combined field

For completeness this tests a different inverse, which is legal on the
real source wall at every frequency. Take any real \(\eta>0\) and set
\[
 {\cal A}=\tfrac12 I+K_k-i\eta S_k,\qquad
 {\cal A}\varphi=-p|_\Gamma,\qquad
 u_D^s=D_k\varphi-i\eta S_k\varphi.                                 \tag{M10}
\]
On the smooth wall \(K_k,S_k\) are compact on \(L^2\).
One can see compactness directly by cutting away a diagonal strip:
the remaining kernels are smooth, while the near-diagonal kernels have
size \(C/|\xi-\zeta|\) and their Schur norms tend to zero with the strip
width. This also applies to the double-layer kernel because the normal
chord has quadratic vanishing.

The inverse in M10 is all-frequency legal. If \({\cal A}\varphi=0\),
the exterior combined potential vanishes by exterior uniqueness.
Its interior value is \(-\varphi\), and the jump relations give
\(\partial_\nu v_{\rm int}=i\eta v_{\rm int}\).
The imaginary part of the interior energy identity gives zero boundary
value, whence \(\varphi=0\). Fredholm index zero gives invertibility.
Smooth data and the weakly singular operators bootstrap its solution to
smoothness. This proof does not invert a resonant single-layer factor.

Use the orthonormal basis
\({\cal J}_\rho^{-1/2}Y_{\ell m}\) on the real wall, let \(P_N\) project
onto all degrees through \(N\), and put \(Q_N=I-P_N\).
Compactness, not any spectral separation assumption, permits a finite
\(N=N(k,\rho,\eta)\) with
\(\|Q_N(K-i\eta S)Q_N\|<1/4\).
Thus the infinite block
\[
 {\cal A}_{HH}=Q_N{\cal A}Q_N,\qquad
 \|{\cal A}_{HH}^{-1}\|\le4
\]
is invertible. With the remaining blocks denoted by \(L,H\),
\[
 \varphi_H=-{\cal A}_{HH}^{-1}(p_H+{\cal A}_{HL}\varphi_L),\qquad
 {\cal S}_N\varphi_L
   =-p_L+{\cal A}_{LH}{\cal A}_{HH}^{-1}p_H,                       \tag{M11}
\]
\[
 {\cal S}_N={\cal A}_{LL}
       -{\cal A}_{LH}{\cal A}_{HH}^{-1}{\cal A}_{HL}.
\]
The finite Schur complement is invertible because the complete operator
and the high block are. The low coefficients are determined by this
equation; they are neither discarded nor prescribed freely. This is an
exact decomposition of an infinite response, not a finite-mode replacement.

Define the complete normalized outgoing functional
\[
 {\cal F}_\ell\varphi=
 { (2\ell+1)!!\over k^\ell}
 \left(\int_\Gamma\varphi[
       \partial_\nu(j_\ell(ks)\overline{Y_{\ell m}})
        -i\eta j_\ell(ks)\overline{Y_{\ell m}}]\,dS\right)_m .
\]
Expansion of both terms of M10 outside the circumsphere proves
\({\cal F}_\ell\varphi=-M_\ell\) for the actual solution. Consequently
the exact high-tail equation is
\[
 -M_\ell=
 \underbrace{({\cal F}_{\ell L}
       -{\cal F}_{\ell H}{\cal A}_{HH}^{-1}{\cal A}_{HL})}_{\mathcal C_\ell}
       \varphi_L
       -{\cal F}_{\ell H}{\cal A}_{HH}^{-1}p_H .                    \tag{M12}
\]
All phases, normal derivatives, and high/low corrections remain in M12.

## 6. Precise first unproved actual estimate

For this route the first unproved arrow is the following estimate for the
ACTUAL solution of M10--M11:
\[
 \boxed{\ 
 \left\|\mathcal C_\ell\varphi_L
       -{\cal F}_{\ell H}{\cal A}_{HH}^{-1}p_H\right\|
   \le C(1+\ell)^M r_0^\ell,\quad \ell>N,\qquad
                   r_0<\sqrt2\,c_* .\ }                          \tag{W}
\]
Constants may depend on the original fixed \(k,\rho,d\); their existence
with the displayed useful radius must be proved. W would imply M6.
The still stronger attempt to bound the two summands separately first
fails at the weighted corrected-head bound
\(\|\mathcal C_\ell\|\le C(1+\ell)^M r_0^\ell\).
The paid \(L^2\) estimate \(\|{\cal A}_{HH}^{-1}\|\le4\) cannot be passed
through the exponentially growing moment functional to obtain that bound.
M8--M9 quantify exactly what the raw argument actually supplies.

The radial identity in section 2 is an exact equation, but supplies no
weighted inverse for its positive/negative radial moment conversion.
Nor is the angular expansion of \(p(\rho R(\theta)\theta)\) automatically
factorially decaying: an entire ambient plane is being composed with the
nonconstant algebraic radial graph. Its regular solid-wave expansion must
retain those graph couplings too.

No Rayleigh expansion on the physical boundary has been assumed. Such
an expansion would already require an unpaid part of the desired radius.
No floating scattering or parameter scan was performed for this attack.

## Dependencies and reproducibility

M1 uses the complete physical foundation carried with candidate_001.
The addition theorem follows by the spherical harmonic expansion of
the fundamental solution and matching its radial Wronskian; its coefficient
is \(ik\) with the present \(-\delta\) convention.
The fixed-argument spherical-function identities are the standard inputs
recorded in `fixed_input/EXTERNAL_DEPENDENCIES.md` (NIST DLMF
10.47, 10.50, and 10.19). No downloaded analytic-boundary paper is a premise.
M8--M9 and M10--M12 are proved here; none claims an independent review.
They can be reconstructed directly using the displayed formulas, without
a numerical inverse or a finite truncation.
