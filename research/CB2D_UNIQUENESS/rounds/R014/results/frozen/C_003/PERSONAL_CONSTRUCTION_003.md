# R014 C — construction 003

Author identity: continuing C. Mode: TERMINAL_DUAL_TRACK.
RH_MODE: RETHLAS_ONLY; participating author, not a final auditor.
Original deadline: 2026-10-20T21:03:52Z, unchanged.

This record begins with the one specified trial, \(a=2,b=6\), after
normalization of the original fixed \(k,d\). Physical radii are \(2/k,6/k\);
the incident field remains exactly the coefficient-one plane wave.
The 001/002 files remain frozen. Their author proofs are not promoted by
this continuation or by exchange.

## 1. Candidate and complete equation

Write \(H_n=H_n^{(1)}\), \(p=e^{ix}\), and

\[
 U_R(r,\theta)=\sum_{n\in\mathbb Z}i^n
 \left[J_n(r)-J_n(R)\frac{H_n(r)}{H_n(R)}\right]e^{in\theta},
 \qquad
 q_{R,n}=-\frac{2i\,i^n}{\pi R H_n(R)}.
\]

These are the two actual original-plane disk fields, not adjustable
densities or auxiliary illumination. Let

\[
 e_n=\frac{H_n(6)}{H_n(2)},\quad
 T_n=i^n[J_n(6)-e_nJ_n(2)],\quad
 (Ef)_n=e_nf_n.
\]

The required two-actual-field Newton equation is

\[
 -E(hq_2)+gq_6=-T,\qquad h,g:\mathbb S^1\longrightarrow\mathbb R. \tag{3.1}
\]

Every integer Fourier mode, the real conjugacy of both controls, and
both real equations are part of (3.1). At a zero of \(q_6\), division is
forbidden: the full equation \(E(hq_2)=T\) and smooth divisibility of
\(E(hq_2)-T\) by \(q_6\) remain necessary.

On a region where \(q_6\ne0\), eliminating \(g\) gives

\[
 \Im\{[E(hq_2)-T]\overline{q_6}\}=0,\qquad
 g=\frac{\Re\{[E(hq_2)-T]\overline{q_6}\}}{|q_6|^2}. \tag{3.2}
\]

The first identity, without division, is necessary everywhere. Its
derivative with respect to the real control \(h\) is
\(\Im(E(hq_2)\overline{q_6})\), with the sign dictated by (3.1).
It is not the earlier moving-trace operator with coefficient \(b\).

The physical derivative is the outgoing field with inner boundary
value \(-h q_2\); the outer actual field has derivative with boundary
value \(-gq_6\). Thus (3.1) is exactly the full far-field Newton equation
after the injective outer outgoing trace/far-field conversion. It does
not assert that the two nonlinear updated fields are equal.

## 2. Discovery and certification boundary

The concrete planned diagnostic is the high-frequency real coupling at
this one trial, together with the response to its actual \(T\).
No shape/radius scan is authorized or performed. A finite matrix can
identify a candidate inverse or obstruction but cannot settle (3.1).
Any use of a finite calculation below will state the required complete
tail bound and its current proof status.

The first Python runtime/package probe exited with code 1 and no output.
`python.exe` resolves to a WindowsApps launcher. This is a recorded failed
probe, not a successful import and not permission to install or alter a
runtime. The already available Node runtime reports v24.21.0. Any local
calculation uses new source files in this output directory and built-in
arithmetic only.

## 3. Result and its exact scope

**Author-side whole-system control-cost lemma.** Use normalized angular
measure \(d\theta/(2\pi)\). At the fixed trial \(a=2,b=6\), every real
\(L^2(\mathbb S^1)\) pair \(h,g\) satisfying all of (3.1) obeys

\[
                    \boxed{\ \|h\|_{L^2}>2272.\ }                 \tag{3.3}
\]

In fact the even part of \(h\) already has this lower bound. Consequently
no real smooth correction with \(\|h\|_\infty\le1\) can solve the complete
linear two-field equation, regardless of the size or nonconstant modes
of \(g\). In physical coordinates the lower bound is \(2272/k\) and the
excluded inner radial-displacement neighborhood has radius \(1/k\).

This is a necessary cost bound on the actual original-plane RHS. It is
not a generic bad-tail example, not a restriction to two constant
controls, and not a proof that (3.1) has no arbitrarily large solution.
No nonlinear counterpair, certified near-root, or uniqueness theorem
follows from it.

The proof below includes exact rational interval computation with all
input and output tails bounded. The finite dual vector is an explicit
rational test object, not an approximate eigenvector assumed exact.
The certificate is an author computation with supplied source and raw
output; no verifier, Lean run, or nonauthor acceptance is claimed.

**Keep/drop decision:** drop this \(2/6\) seed as a local Newton launch
within the unit radial-displacement neighborhood. Do not substitute the
finite least-squares controls for a legal correction. The unrestricted
linear range question remains open.

## 4. Physical derivative, spaces, and all real modes

The Wronskian
\(J_nY_n'-J_n'Y_n=2/(\pi r)\) gives the displayed formula for \(q_R\)
by differentiating \(U_R\). It also implies \(H_n(R)\ne0\) for every
real \(R>0\). For a real smooth inner normal speed \(h\), differentiation
of the whole Dirichlet condition gives

\[
 W_h|_{r=2}=-h q_2,\qquad
 W_h(r,\theta)=-\sum_n(hq_2)_n\frac{H_n(r)}{H_n(2)}e^{in\theta}.
                                                               \tag{3.4}
\]

The field is outgoing and homogeneous outside the original inner disk.
For the outer actual disk, its actual Euler derivative has boundary
value \(-gq_6\). Equality of the far-field derivatives to the negative
actual far-field difference is equivalent, mode by mode, to (3.1):
an outgoing field with zero full trace at \(r=6\) has every Hankel
coefficient zero. This verifies the physical response used here.

No annular Dirichlet determinant is inverted. In particular a possible
annular resonance is not deleted, divided away, or replaced by a
nonresonance assumption. The Hankel transfer retains every integer mode
and the outgoing exterior Cauchy matching.

The actual disk coefficients satisfy

\[
 q_{R,-n}=q_{R,n},\quad T_{-n}=T_n,\quad e_{-n}=e_n.
                                                               \tag{3.5}
\]

These are evenness identities for complex functions, not real
conjugacy identities. The controls separately satisfy
\(h_{-n}=\overline{h_n}\), \(g_{-n}=\overline{g_n}\).
Both conditions are kept in the calculation.

Put

\[
 (Pu)_n=3^{-|n|}u_n,\qquad m_n=3^{|n|}e_n,
\]
\[
 \mathcal Lh=P^{-1}\Im\{\overline{q_6}E(q_2h)\},\qquad
 f=P^{-1}\Im\{\overline{q_6}T\}.                                \tag{3.6}
\]

Here \(\Im\) is the imaginary part of the full function, not the
imaginary part of an arbitrary Fourier coefficient. Equation (3.1)
implies \(\mathcal Lh=f\) because
\(\Im(\overline{q_6}gq_6)=0\) for real \(g\).

For a coefficient sequence \(v\), set
\(W_s(v)=\sum_{j\in\mathbb Z}s^{|j|}|v_j|\), \(s\ge1\).
The exact coefficient calculation using (3.5) and real conjugacy gives

\[
 (\mathcal Lh)_n=\sum_{j\in\mathbb Z}L_{nj}h_j,\qquad
 L_{nj}=3^{|n|}\Im\sum_{\ell\in\mathbb Z}
       \overline{q_{6,n-\ell}}\,e_\ell q_{2,\ell-j}.              \tag{3.7}
\]

The entries \(L_{nj}\) are real and \(L_{-n,-j}=L_{nj}\).
If \(\sup_n|m_n|\le M\), then

\[
 |L_{nj}|\le M\sum_\ell
       3^{|n-\ell|}|q_{6,n-\ell}|\,|q_{2,\ell-j}|.
\]

Both the row and column sums are bounded by
\(M W_3(q_6)W_1(q_2)\). Schur's inequality therefore extends
\(\mathcal L\) to a bounded real operator on all real \(L^2\).
The formula, first verified on trigonometric polynomials, holds on this
space by density. The actual \(f\) belongs to \(L^2\), as proved below.
Thus applying \(P^{-1}\) here is justified; it is not an unbounded
operation silently applied to an arbitrary error.

More generally the weighted entries obey

\[
 \sup_n\sum_j s^{|n-j|}|L_{nj}|,\quad
 \sup_j\sum_n s^{|n-j|}|L_{nj}|
 \ \le M W_{3s}(q_6)W_s(q_2).                                  \tag{3.8}
\]

This is the estimate used to include the infinite adjoint output tail.
It also makes the separation cost \(\log3\) explicit. All coefficient
weights needed here are finite by the factorial estimates in section 7.
There is no assumed inverse with a positive analytic width.

Reflection commutes with \(\mathcal L\), and \(f\) is even. Hence the
even and odd real sectors separate, with a homogeneous equation in the
odd sector. A test in the even sector gives a necessary condition for
every unrestricted real control; odd modes cannot cancel it. For
computation only, the even sector is represented in the orthonormal basis

\[
             1,\sqrt2\cos\theta,\sqrt2\cos2\theta,\ldots .
\]

For \(n,j>0\) the corresponding matrix is \(L_{nj}+L_{n,-j}\);
its first column is \(\sqrt2L_{n0}\), its first row is
\(\sqrt2L_{0j}\), and its \(00\) entry is \(L_{00}\).
The RHS is \(f_0,\sqrt2 f_1,\ldots\). This states exactly how the paired
positive and negative modes enter; it is not a positive-mode-only solve.

The unprojected equation is retained at all zeros of \(q_6\).
The lower bound (3.3) uses no division by \(q_6\), no winding assumption
on \(q_6\), and no numerical claim that \(q_6\) is zero-free. For any
future solution obtained from (3.6), sufficiency would additionally
require the whole real smooth divisibility in (3.2), including all jets
at zeros. This cost has not been bypassed.

## 5. What the finite discovery actually found

The fixed seed clears only the specified immediate spectral test.
For \(v=r^{-1/2}\sin(\pi(r-2)/4)\cos\theta\), integration by parts gives

\[
 \frac{\int_{2<r<6}|\nabla v|^2}{\int_{2<r<6}|v|^2}
 =
 \frac{\int_2^6[f'(r)^2+\tfrac34 r^{-2}f(r)^2]\,dr}
      {\int_2^6 f(r)^2\,dr}
 \le \frac{\pi^2}{16}+\frac3{16}<1 .
\]

The sine angular partner is orthogonal with the same quotient. This
does not make \(1\) an annular eigenvalue and does not imply a near-root.

The leading positive-frequency symbol of (3.7) can also be calculated,
rather than inherited from 002. Let
\(Q_R(z)=\sum_{n\in\mathbb Z}q_{R,n}z^n\) and let a superscript \(c\)
mean coefficientwise conjugation, without conjugating \(z\).
For \(n,j\to+\infty\) with \(n-j\) fixed, the limiting Laurent symbol is

\[
 A(z)=\frac{Q_6^c(3z)Q_2(z)-Q_6(3z)Q_2^c(z)}{2i},
 \qquad |z|=1.                                                  \tag{3.9}
\]

Indeed \(m_\ell\to1\), and replacing
\(3^{n-|\ell|}m_\ell\) by \(3^{n-\ell}\) in the limiting convolution
gives its coefficient \(A_{n-j}\). Factorial domination justifies this
fixed-difference limit. The negative-frequency symbol is the conjugate
counterpart; it has not been discarded.

The binary64 diagnostic sampled a winding of \(6\), a smallest sampled
modulus about \(4.584\), and a largest sampled modulus about \(3599\).
These numbers suggested looking for dual compatibility tests.
**No certified winding, Fredholm index, or exact adjoint kernel is
claimed from those samples.** In particular they do not carry (3.3).

The two finite least-squares resolutions, using exactly the same
operator and actual RHS, gave:

| Real cosine control degree / output degree | Preconditioned residual \(L^2\) | Control \(L^2\) | Sampled inner control range |
|---|---:|---:|---:|
| 32 / 64 | 71.82083465 | 3.75680377 | \([-12.793,3.037]\) |
| 64 / 96 | 71.81868289 | 3.75731912 | \([-12.732,3.120]\) |

Output checks through degree 110 did not materially change these
numbers. The second control's sampled outer range was approximately
\([-5.346,47.423]\), and its sampled unprojected trace error was about
1.714. These are explicitly discovery numbers, not all-circle bounds
or complete solutions. In particular the displayed controls do not
define an accepted physical update.

The useful object extracted from this discovery is the following
**exact rational vector**, not the finite minimizer: the 92 integers in
`dual_exact_003.json`, divided by \(10^{10}\), in the stated orthonormal
cosine basis. Its last nonzero index is \(N=91\).
Its choice does not require the floating-point calculation to be
correct. The independent exact-arithmetic check below takes those
integers as the definition of \(w\).

An initial binary64 implementation squared a large complex denominator
and returned spurious zeros at high order. Its raw output is preserved
in `two_field_probe_initial_003.json`. Scaled complex division, followed
by normalized Hankel recurrences, removed that discovery defect.
Neither that initial output nor the later binary64 Bessel checks is a
carrying bound in the certificate.

## 6. Exact dual calculation and implication

The integer-interval certificate proves, for that finite real even \(w\),

\[
 \|w\|_2<1,\qquad
 \langle w,f\rangle<-71,\qquad
 \|\mathcal L^*w\|_2<\frac1{32},\qquad
 \|f\|_2<800.                                                    \tag{3.10}
\]

All inner products here are real \(L^2(d\theta/(2\pi))\) pairings.
The full computed pairing is enclosed near
\(-71.8186828951446421\). The squared adjoint norm through output
degree 160 is enclosed near \(0.000924598766050109\).
After including every omitted coefficient and output mode, the
certified upper bound for the adjoint norm is less than
\(0.030407216\), hence less than \(1/32\).
The full RHS norm is bounded above by \(771.736\), hence by \(800\).
The exact 80-digit interval endpoints and the integer predicates are
in `interval_certificate_003.json`; these rounded explanatory decimals
are not the certificate inputs.

If \(\mathcal Lh=f\), then

\[
 71<|\langle w,f\rangle|
   =|\langle\mathcal L^*w,h\rangle|
   \le\|\mathcal L^*w\|_2\|h\|_2
   <\frac{\|h\|_2}{32}.
\]

This proves (3.3). Since \(w\) and \(\mathcal L^*w\) are even, the same
argument applies to the even part of \(h\). This proves the assertion
for the unrestricted real system, not just the cosine trial space.

For example, the same bounds give the following complete residual
bound without angular sampling:

\[
 \|f-\mathcal Lh\|_2>71-\frac1{32}
 \quad\hbox{if }\|h\|_2\le1.                                    \tag{3.11}
\]

This residual is in the explicitly preconditioned phase norm. It is
not silently relabeled as an unweighted far-field or trace norm.

### 6.1 How the full adjoint is evaluated

Write \(\widehat w_0=w_0\) and
\(\widehat w_{\pm n}=w_n/\sqrt2\) for \(1\le n\le91\), where \(w_n\)
are the rational cosine coefficients. Define, for every integer \(\ell\),

\[
 v^0_\ell=\sum_{n=-91}^{91}
       \widehat w_n\,3^{|n|-|\ell|}
       \overline{q_{6,n-\ell}},\qquad
 v_\ell=m_\ell v^0_\ell,\qquad t_\ell=3^{|\ell|}T_\ell .
                                                               \tag{3.12}
\]

These sequences are even. Directly from (3.7),

\[
 (\mathcal L^*w)_j=\Im\sum_{\ell\in\mathbb Z}
                       v_\ell q_{2,\ell-j},\qquad
 \langle w,f\rangle=\Im\sum_{\ell\in\mathbb Z}v^0_\ell t_\ell .
                                                               \tag{3.13}
\]

The certificate sums \(|\ell|\le160\), computes the first formula for
\(0\le j\le160\), and then pays both omissions. The squared \(L^2\) norm
of the even adjoint is its zero Fourier coefficient squared plus twice
the sum of squared positive Fourier coefficients.

Let \(\tau_3(D)=\sum_{|n|>D}3^{|n|}|q_{6,n}|\). Since \(\widehat w\)
is supported in \([-91,91]\),

\[
 \sum_{|\ell|>160}|v^0_\ell|
 \le \|\widehat w\|_{\ell^1}\tau_3(69)=:V_{\rm tail}.             \tag{3.14}
\]

The certificate obtains \(V_{\rm tail}<2.398\times10^{-31}\).
The omitted-\(\ell\) contribution to the entire adjoint \(L^2\) norm
is at most

\[
                12\,V_{\rm tail}W_1(q_2)<1.201\times10^{-29}.
                                                               \tag{3.15}
\]

The corresponding pairing error is at most \(10^9V_{\rm tail}\),
using the full bound \(\sup_\ell|t_\ell|<10^9\) proved in section 7.

For the infinite adjoint output tail, apply (3.8) with \(s=2\) to
the block from input \(|n|\le91\) to adjoint output \(|j|>160\).
The displacement is greater than \(69\), so

\[
 \|1_{\{|j|>160\}}\mathcal L^*w\|_2
 \le 12\,W_6(q_6)W_2(q_2)\,2^{-69}\|w\|_2
 <1.900\times10^{-10}.                                         \tag{3.16}
\]

Schur's bound proves this on the full two-sided sequence space.
No assertion that the 160th output mode is the last output mode is used.
Adding (3.15) and (3.16) to the finite norm proves the adjoint bound
in (3.10).

## 7. Bessel, arithmetic, and infinite-tail proof

This section gives the assumptions behind the executable arithmetic.
All constants used in inequalities are enclosed by exact integer
operations; there is no library Hankel call, floating-point rounding
assumption, or package installation in the certificate.

For \(x=z/2\), the full integer-order formulas used are

\[
 J_n(z)=\sum_{j=0}^{\infty}
        \frac{(-1)^j x^{n+2j}}{j!(n+j)!},
\]
\[
 Y_n(z)=\frac{2\log x}{\pi}J_n(z)
 -\frac1\pi\sum_{j=0}^{n-1}\frac{(n-j-1)!}{j!}x^{2j-n}
 -\frac1\pi\sum_{j=0}^{\infty}
 \frac{(-1)^j[H_j+H_{n+j}-2\gamma]x^{n+2j}}
      {j!(n+j)!}.                                               \tag{3.17}
\]

The finite sum is empty at \(n=0\); \(H_0=0\) in the harmonic-number
notation only. These are the same complete \(J/Y\) series read in the
prior-stage DLMF dependency, not a large-radius asymptotic surrogate.
They also follow by taking the integer limit in
\(Y_\nu=(\cos(\pi\nu)J_\nu-J_{-\nu})/\sin(\pi\nu)\), using
\(\psi(n+1)=H_n-\gamma\).

### 7.1 Uniform high-order bounds

For \(n\ge1\), use the normalized Hankel function

\[
 \widetilde H_n(z)=
       \frac{\pi x^n}{(n-1)!}H_n(z),\qquad
 S_n(u)=\sum_{j=0}^{n-1}
       \frac{(n-j-1)!}{(n-1)!}\frac{u^j}{j!},\quad u=x^2.
\]

The finite imaginary part of \(\widetilde H_n\) is \(-S_n(u)\).
For \(z=2,6\) and \(n\ge20\), \(u\le9\), and adjacent summands in
\(S_n\) have ratio \(u/[(j+1)(n-j-1)]\le9/(n-1)\). Hence

\[
                    1\le S_n(u)\le19/10 .
\]

Put \(D_n=9^n/[n!(n-1)!]\). From the two infinite series in (3.17),
\(H_j\le j\), \(H_{n+j}\le n+j\), \(0<\gamma<1\),
\(\log3<2\), and
\(e^{9/(n+1)}<2\), both the regular imaginary error and the real
part are bounded by

\[
                        2(n+8)D_n .
\]

This expression decreases for \(n\ge20\). Its value at \(20\) is
less than \(2.301\times10^{-15}<10^{-12}\), checked as an exact
rational inequality. Therefore

\[
 |\widetilde H_n(2)|>1-10^{-12},\qquad
 |\widetilde H_n(6)|<19/10+2\cdot10^{-12},
\]
\[
 |m_n|=\left|\frac{\widetilde H_n(6)}{\widetilde H_n(2)}\right|<2,
 \qquad
 |q_{z,n}|\le\frac4z\,\frac{(z/2)^n}{(n-1)!}
       \quad (z=2,6;\ n\ge20).                                 \tag{3.18}
\]

The finite interval calculation for \(0\le n<20\) has
\(\max |m_n|^2<118<144\). Together these give the global
\(\sup_n|m_n|<12\) used above.

For \(s\ge1\), \(n_0\ge20\), and \(zs/2<n_0\), (3.18) gives the
full two-sided tail

\[
 \sum_{|n|\ge n_0}s^{|n|}|q_{z,n}|
 \le
 \frac{8}{z}\frac{(zs/2)^{n_0}}{(n_0-1)!}
       \frac1{1-zs/(2n_0)}.                                    \tag{3.19}
\]

This pays every \(q\)-tail in the program. Finite sums through \(80\)
plus (3.19) give, using \(|\Re q|+|\Im q|\) as a safe upper bound,

\[
 \begin{split}
 W_1(q_2)&<4.174,& W_2(q_2)&<20.201<25,\\
 W_3(q_6)&<15833,& W_6(q_6)&<462628332<6\cdot10^8.
 \end{split}                                                   \tag{3.20}
\]

The whole actual RHS, rather than an arbitrary analytic target, is
also controlled. The first series in (3.17) gives
\[
 |J_n(z)|\le (z/2)^n e^{z^2/[4(n+1)]}/n!.
 \]
Thus, with \(t_n=3^{|n|}T_n\),
\[
 |t_n|\le 3^9\,9^{|n|}/|n|!+36/|n|!,
 \quad W_1(t)<10^9,\quad W_2(t)<2\cdot3^{27}+648.               \tag{3.21}
\]
Here \(e<3\) suffices for the displayed rational bounds.
In particular the pairing-tail estimate is justified.

For the additional bound \(\|f\|_2<800\), the program computes
\(f_0,\ldots,f_{80}\) using \(|\ell|\le160\). Its omitted-\(\ell\)
error is at most \(W_3(q_6)\) times the explicit factorial tail of
(3.21). The remaining output tail is at most
\[
 2^{-80}W_6(q_6)(2\cdot3^{27}+648).
 \]
Adding these to the finite \(L^2\) norm gives a bound less than
\(771.736\). This is an all-mode RHS estimate.

### 7.2 Exact arithmetic and elementary constants

`interval_certificate_003.cjs` represents each endpoint by an integer
multiple of \(10^{-80}\). Addition and subtraction are exact on that
lattice. Multiplication and division take the minima and maxima of
the endpoint products or quotients and use signed integer floor/ceiling.
Division through an interval containing zero throws an error.
The square-root enclosure uses integer square root on the scaled
integer and adds one lattice unit to the upper endpoint. All 80
digits of the resulting interval endpoints are exported.

The elementary constants are enclosed as follows.

* Machin's identity
  \(\pi=16\arctan(1/5)-4\arctan(1/239)\) is evaluated by 160 terms of
  each alternating power series, with the next-term error. The identity
  follows by the tangent addition formula and the angle ranges.
* The formula
  \(\log((q+1)/(q-1))=2\sum_{j\ge0}1/[(2j+1)q^{2j+1}]\)
  encloses \(\log2\) with \(q=3\), and \(\log3\) with \(q=2\).
  Its tail after 160 terms is bounded by a geometric series.
* With \(N=1024\), Euler's constant is enclosed by
  \[
   H_N-\log N-\frac1{2N}
      +\sum_{j=1}^{6}\frac{B_{2j}}{2j\,N^{2j}},
   \qquad |{\rm error}|\le
             \frac{691}{32760\,N^{12}} .
  \]
  The Bernoulli numbers used are
  \(1/6,-1/30,1/42,-1/30,5/66,-691/2730\).
  To see the error bound directly, apply Euler--Maclaurin to \(1/x\)
  on \([N,M]\), then take \(M\to\infty\). The periodic Bernoulli
  remainder is bounded by
  \[
   \frac{\sup_{[0,1]}|B_{12}(x)|}{12!}
       \int_N^\infty 12!x^{-13}\,dx
       =\frac{|B_{12}|}{12N^{12}}.
  \]
  The equality in the bound uses
  \(\sup|B_{2p}(x)|\le|B_{2p}|\), obtained from the absolutely
  convergent Fourier series of the even periodic Bernoulli polynomial.
  That Fourier series follows by repeated integration by parts and
  its coefficients have the common sign at \(x=0\).

The \(J_n\) and \(Y_0,Y_1\) sums use terms \(0\) through \(100\).
For a \(J_n\) term the next absolute ratio is bounded by
\(u/[(102)(n+102)]\), so a geometric tail encloses every omitted term.
For \(Y_0,Y_1\), the harmonic-number factor is bounded by a linear
function of the omitted index; the program sums the resulting
geometric series and its first moment. This bounds the logarithmic
series as well.

Higher orders use the exact recurrence in a numerically bounded form:
\[
 \widetilde H_{n+1}(z)=
 \widetilde H_n(z)-\frac{z^2}{4n(n-1)}\widetilde H_{n-1}(z)
 \quad(n\ge2)
 \]
for the imaginary part, with the real part separately enclosed by its
convergent \(J_n\) series. This avoids overflow or unstable downward
estimation. The \(n=0,1,2\) values are initialized from the full series.
The derivatives and transfer are then evaluated by
\[
 q_{z,n}=-\frac{2i\,i^n}{z}
          \frac{(z/2)^n}{(n-1)!\widetilde H_n(z)},\qquad
 m_n=\frac{\widetilde H_n(6)}{\widetilde H_n(2)}
 \quad(n\ge1),
 \]
with the unscaled formulas at \(n=0\).

These formulas, the finite rational vector, and the integer predicates
in the program make the local cost lemma reproducible without trusting
the floating-point discovery.

## 8. Physical safety, nonlinear costs, and exact open line

The base disks are complete smooth Jordan materials, nested with
normalized gap \(4\), and both use the original actual plane wave.
The certificate also gives \(\Re T_0>0.23\), so these two base fields
are not equal. They are not already a second member of one fiber.

For example, a local radial neighborhood
\[
  \|h\|_\infty\le1,\qquad\|g\|_\infty\le1
 \]
would keep radii in \([1,3]\) and \([5,7]\), with positive gap at least
\(2\). It is a concrete safe non-diagonal neighborhood. Equation (3.3)
rules out its full Newton correction even if the outer-control
restriction is removed. Thus a local inverse with a bound small enough
to enter this neighborhood is false on the actual RHS.

This does **not** prove that every displacement with norm greater than
2272 is geometrically illegal. Large positive excursions, a different
path, damping, or an entirely different nonlinear method have not been
excluded. The result is not an assertion that no nonlinear counterpair
exists near any configuration of this scale.

No nonlinear step is taken. In particular no free complex density,
auxiliary incident field, annular hidden-fluid solution, or shifted
source outside a material is used as an endpoint. Each base field and
each shape derivative is the actual homogeneous outgoing physical
response in its specified exterior. A successful common field and a
new source-placement certificate are absent.

If a later argument moved to nonconstant radial graphs \(r(\theta)\),
the formulas supplied by R002 must still be used:
\[
 \nu=\frac{r e_r-r'e_\theta}{\sqrt{r^2+r'^2}},\quad
 g=\frac{r\,\delta r}{\sqrt{r^2+r'^2}},\quad
 t=\frac{r'\delta r}{\sqrt{r^2+r'^2}},\quad
 D T=W_h+g b+tT_s .
 \]
The two-actual-field Newton equation on the current outer wall instead
uses \(W_h+gq_+=-T\), where \(q_+=b-\Lambda T\).
Therefore a moving-trace Newton equation has the exact conversion
\[
 a_- -a_+=-r-\mathcal B(g\Lambda T+tT_s).
 \]
Conversely, the far-field Newton equation leaves
\(g\Lambda T+tT_s\) in the moving-trace derivative. Those terms vanish
in neither a generic graph nor a generic off-root configuration.

The optical scalar restoration read from MAIN002 is only a scalar
consequence after the full projected nonlinear residual is zero. No
such residual is zero here; it cannot supply the missing full-function
inverse or rescue the finite least-squares step.

**First unpaid line for the unrestricted linear question:** it has not
been proved that the actual \(f\) lies outside the full range of
\(\mathcal L\). The present \(w\) has a small, explicitly nonzero adjoint
image; replacing it by an exact adjoint kernel is unjustified.

A precise sufficient estimate for upgrading this diagnostic to a
whole linear obstruction would be
\[
       \|h\|_2\le2\|\mathcal Lh\|_2
       \quad\hbox{for every real even }h\in L^2.                 \tag{3.22}
\]
Together with \(\|f\|_2<800\), this would force \(\|h\|_2<1600\),
contradicting (3.3). **Estimate (3.22) is unproved.** Finite QR inverse
norm estimates (about \(0.1865\) and \(0.3725\) in Frobenius norm)
do not establish it on the infinite tail. A sampled winding also does
not establish it. This is the first specific full-system estimate
left open, not a claim of a general inverse.

For a positive nonlinear result the further unpaid costs remain:
an actual full real correction; real smooth quotient/divisibility if
used; quantitative shape norms and analytic width; the nonlinear
remainder and an invariant contracting ball or another exact existence
argument; all current-wall traces and radiation; any actual source
placement; a smooth limit; and a fixed positive material difference.
No U, B, or N claim is made.

**Single next decision:** keep (3.22) as the one sharply specified
exclusion test for this fixed seed; drop the seed as a controlled
Newton launch now. No additional radius, source family, or new seed
is introduced in this stage.

## 9. Reproduction and authority

The carrying check needs only the exact vector and certificate source:

```text
node results/R014_C/interval_certificate_003.cjs
```

It reads `dual_exact_003.json`, writes
`interval_certificate_003.json`, and exits unsuccessfully if any stated
integer predicate fails. Its scope is the control-cost lemma above.
For the non-carrying discovery record, the separate reproducible order is:

```text
node results/R014_C/two_field_003.cjs
node results/R014_C/real_system_003.cjs
node results/R014_C/dual_functional_003.cjs
```

These do not modify the frozen exact vector. None of the scripts writes
outside this own results directory or changes a runtime. The first
failed Python probe, the initial high-order binary64 defect, the two
finite resolutions, and the original 001/002 failures remain recorded.

Participating MAIN/P/R/coordinator drafts are distinguished from
accepted terminal results in the read ledger. The 002 proof is frozen
and under P's independent reconstruction, not upgraded here. The
transverse two-monopole families are not reopened. Historical
three-dimensional inverse estimates, separated tori, holes, and
topological endpoint assumptions are not imported.

Overall terminal verdict: **CHECKPOINT**. Research grade: **D**.
The finite C stage ends with an all-mode actual-RHS control-cost
obstruction to the stated local Newton neighborhood. R014 itself
remains open.
