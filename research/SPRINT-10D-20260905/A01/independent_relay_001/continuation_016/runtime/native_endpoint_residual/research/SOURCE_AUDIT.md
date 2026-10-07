# Independent source reconstruction and applicability audit

RH_MODE=RETHLAS_ONLY. This is the sole fresh lead's mathematical audit, not
an independent verifier report or final nonauthor acceptance. No source
label or historical verifier status is a premise. The original-first gate
preceded all matching reference reads; its two actual save times were
2026-09-10T18:20:23.319748Z (native memory) and
2026-09-10T18:20:24.3238227Z (INITIAL_ASSESSMENT.md).

All paths below are relative to the matching reference directory
`data/relay001/continuation_016_endpoint_residual.refs/`. Exact bytes are
bound in `SOURCE_BINDINGS.json`. The complete original proof files remain
immutable there. The audit reconstructs the used dependency chain rather
than endorsing every unrelated claim appearing in a larger source.

## 1. The actual forced inverse and radial bounds

Sources: `M02_COMPLETE_PROOF.md` Lemmas 1–4,
`TAIL_PROOF.md` Lemmas 1–2 and Propositions 3–4,
`ACTUAL_SOURCE_PROOF.md` Lemmas 0,2,3. These complete files were read.
The actual computation source `native/certify_blocks.py` was read in full,
archived byte-for-byte, changed only at its output-lane path, and rerun.

The finite radial formula follows by induction from the stated recurrence:

\[
h_l(r)=(-i)^{l+1}e^{ir}r^{-1}
\sum_{v=0}^l\frac{(l+v)!}{v!(l-v)!}(i/(2r))^v.
\]
For \(K=|rh_l|^2\), its radial ODE gives
\(K'''+4(1-l(l+1)/r^2)K'+4l(l+1)K/r^3=0\).
The finite polynomial coefficients satisfy
\(C_0=1\) and
\(C_{v+1}=(2v+1)[l(l+1)-v(v+1)]C_v/(2(v+1))\).
Thus every coefficient is positive and \(C_l=((2l-1)!!)^2\).
Comparing descending terms bounds their sum by
\(C_lr^{-2l}\exp(2r^2/(l+1))\). Together with the convergent j-series:

\[
\frac{(2l-1)!!}{r^{l+1}}\le |h_l(r)|
\le\frac{(2l-1)!!}{r^{l+1}}e^{r^2/(l+1)},\quad
|j_l(r)|\le\frac{r^l}{(2l+1)!!}e^{r^2/(2(2l+3))}.
\]

The exact root intervals place \(a\) in \((\pi,3\pi/2)\) and \(b\)
in \((2\pi,5\pi/2)\); monotonicity of \(\tan r-r\) and the intervening
negative-tangent branches establish that these are the first two positive
roots. The freshly retained endpoint integers certify the opposite signs
of \(\sin r-r\cos r\). In particular
\(4<a<9/2\), \(77/10<b<8\), \(\alpha<3/5\), and
\(A_a=\cos a<0<\cos b=A_b\).

For \(j\ge128\), let
\(\epsilon_j=2\cdot8^{2j+1}/((2j-1)!!(2j+1)!!)\).
The displayed radial bounds imply
\(|q_{j+2}/q_j|<3/4\), \(|d_j|>|q_j|/4\),
\(|p_j|\le4j\epsilon_j\), \(|t_j|\le4(j+6)\epsilon_{j+2}\), and
\(\epsilon_{j+1}/\epsilon_j=64/((2j+1)(2j+3))<1/1000\).
The numerical-looking inequalities in this argument are rational or
elementary exponential inequalities: \(\alpha^2e^{2/3}<18/25<3/4\)
uses \(e^{2/3}<2\), proved by its positive series and a geometric tail.

The rerun gives a complex coefficient-l1 head inverse bound below 13.
It uses integer endpoints divided by \(10^{110}\), outward rounding on
each product and quotient, 181 Taylor terms with a twice-next-term tail,
and interval LU with certified nonzero pivots. Its raw JSON retains all
pivots and row bounds. The adaptation is exact apart from the one output
path; no Python runtime or package was changed. Inspection confirms that
interval multiplication may overestimate a square containing zero, but
remains inclusive; complex division requires a strictly positive lower
bound on the computed squared modulus, so this cannot cause a false
nonzero certificate.

Let \(A_0\) be the finite head direct-summed with the identity. The analytic
tail and both joining couplings give
\(\|A-A_0\|\le10^5\epsilon_{128}<10^{-100}\), checked as an exact
rational inequality. Hence \(\|A_0^{-1}(A-A_0)\|<10^{-94}\), even using
the weaker bound \(10^6\), and a geometric series inverts the infinite
operator. Rearranging its row proves factorial decay. The angular identity

\[
(1-t^2)P_l''=-l(l-1)P_l+2\sum_{j\le l-2,\;l-j\ {m even}}(2j+1)P_j
\]
derives the system from both wall equations. Conversely,
\(Y_j=p_jx_j+t_jx_{j+2}+f_j\) obeys
\(Y_j-Y_{j+2}=x_{j+2}\) and tends to zero. Summation restores both
parity tails, including j=0,1, then the eliminated coefficients restore
every original wall equation. The incident coefficients are exactly
\((2j+1)i^j j_j(r)\), by Rodrigues and integration by parts. There is
therefore no free-head or incident-amplitude substitution in the inverse.

## 2. Sharp forced imaginary terms and the comparison estimates

Reverse the finite Hankel sum. Its normalized coefficient is
\(a_{l,s}=\prod_{v<s}(1-v/l)/(1-v/(2l))\). The uniform estimate

\[
|a_{l,s}-1+s(s-1)/(4l)|\le10(1+s)^4/l^2
\]
follows by expanding the product when \(s^2\le l\), and the elementary
bound \(0\le a_{l,s}\le1\) otherwise. The omitted exponential terms
\(s>l\) obey the same bound when their finite-sum coefficient is zero.
Summing the exponential moments gives
\(j_l=r^l/(2l+1)!!(1-r^2/(4l)+O(l^{-2}))\) and
\(y_l=-(2l-1)!!r^{-l-1}(1+r^2/(4l)+O(l^{-2}))\).
Radial differentiation only adds a fixed polynomial in \(s\) to that
majorant on \([a,b]\). This justifies the differentiated bound rather
than formally differentiating an arbitrary O-term. Consequently
\(\lambda_l^0=-(l+1)/r+r/(2l)+O(l^{-2})\) and
\(|\lambda_{n+2s}^0-\lambda_n^0|\le C(s+1)\), uniformly in every
\(s\ge1\). `AUTHOR_NATIVE_BRIDGE_CLARIFICATIONS.md` supplies an additional
recurrence-based justification; its complex-order extension is not needed.

The exact identity
\(q_j-Q_j=-Q_j\theta_j/(\eta_j(a)+i)\) yields the relative comparison
\(x-x^0\in\mathscr S_3\). In its exact difference equation the uniquely
largest high-degree term is \(p_jx_j^0\) in degree j+2:
\(p_j=-2i\kappa_j\theta_j/(1-c)(1+O(j^{-2}))\),
\(f_j^0/x_j^0=O(j^{-2})\),
\(x_{j+2}^0/x_j^0=O(j^{-2})\), and
\(\theta_{j+2}/\theta_j=O(j^{-4})\).
All other forcing and neighbor terms have smaller uniform relative bounds.
The leading rotated term is positive imaginary. Exact radial transport
changes it by a relative \(O(j^{-7})\). This proves the source statements

\[
V_{j+2}(r)=(a/r)^2\frac{2\kappa_j\theta_jU_j^{\rm act}(r)}{1-c}
 (1+O(j^{-2})),\quad
\frac{V_{l+2}(r)}{V_l(r)}=\frac{\gamma_r^2b^4}{64l^6}(1+O(l^{-1})),
\]
and \(V_l(b)=Q_lV_l(a)(1+O(l^{-7}))\).

The actual commutator is obtained by differentiating before the wall
restriction, applying the outgoing multiplier \(h_l'/h_l\), and using
\(j_ly_l'-j_l'y_l=1/r^2\). Its exact real and imaginary identities are
(N15b) of the new proof. The first imaginary parity-tail term is
\((8n/r+O(1))V_{n+2}\). Its entire remaining tail is controlled by the
six-power ratio and the uniform logarithmic-derivative difference. At a,
every sigma term is exponentially smaller. At b the diagonal contributes
\(-2(1-c)(2n+1)^2/(cb)+O(1)\) after division by \(V_{n+2}(b)\), since
\(\sigma_n(b)/\theta_n=(2n+1)/b(1+O(n^{-2}))\). The 1/n terms cancel
in \(j_n(b)y_n(b)\). Other sigma/plane terms are only O(1) in that
normalization. Hence the complete shifted T estimates in the new native
proof have their claimed bounded error, not an uncontrolled O(n).

For comparison coefficients, the real radial leading term is
\(U_l^0=C_r\gamma_r^{l-2}/(2l-3)!!(1+O(l^{-1}))\),
\(C_r=ba^2/(2r^3(1-c))\). The all-shell angular identity has relative
error O(1/n) for this sequence. The commutator part of \(D^0\) is
O(\(U_n^0/n\)); its real plane term at b contributes
\(-(2n+1)b^{n-1}\) to its normalized Taylor coefficient. This proves
the native I5 and R2 bounds, including all lower coefficients by enlarging
a finite constant. It also proves the sharper-base bounds (N20) needed
here without importing complex Bessel-order holomorphy. The new proof
independently strengthens the actual/comparison errors to powers five
and seven; those statements are not taken from any source.

## 3. The complete forced W/model/residual proof

Sources: `native/PROOF_NEW.md` in full; independently,
`amplitude/STATEMENT.md` and `amplitude/PROOF.md` in full.

The exact angular matrix is
\(v_{r,n}=L_n\sum_{s\ge0}(n+1/2)_s V_{n+2s}/s!\).
The high-degree ratio gives a uniform absolute majorant
\(\sum_{s\ge1}(C/n^5)^s(1+2s)^2/s!=O(n^{-5})\) for both V and T.
Thus the two-step leading-coefficient identity yields the actual Taylor
ratios I1–I3. At b the two retained terms before expansion are

\[
-\frac{2(1-c)}{cb}\frac{2n+1}{2n+3}
 +\frac{8n}{b(2n+3)(2n+1)}+O(n^{-2}).
\]
Their 1/n coefficients sum to \(2/(cb)\). In W the constant cancels;
the surviving coefficient is
\(2[-1/A_b+\alpha^{-3}/A_a]/((1-c)n)\), strictly negative.
The inner-radius relative transport error O(1/n) multiplies an O(1/n)
term, so cannot alter it. This checks the full forced coefficient formula,
including the otherwise fragile constant cancellation.

The explicit positive leading V term, its three double-factorials, and
the factor \(L_n\) give
\(\log v_{b,n}=n\log(b^3/4)-3\log(n!)+O(\log n)\).
Consequently W has the same coefficient logarithm and exact order 1/3,
type \(3(b^3/4)^{1/3}\). An upper bound follows by comparing with a
polynomially weighted \(\sum (AR)^n/(n!)^3\); a single term near
\((AR)^{1/3}\) gives the matching lower on the positive ray because
all sufficiently late W coefficients have one sign. Its finite polynomial
head cannot cancel that growth.

For \(H(w)=we^{bw}W(-w)\), the full exterior Borel identity is
\(BH(\zeta)=\sum_{m\ge0}(-1)^m(m+1)!w_m/(\zeta-b)^{m+2}\).
The factorial-cubed bound makes this normally convergent away from b.
Its infinitely many negative Laurent coefficients give an essential
singularity. The reflected term is holomorphic near b and vice versa at
-b. This proves the **model** result only.

The native residual identity R1 is literal subtraction of its P and Dhat
terms. Checking \(\ell_b b^2=a^2/(b(1-c))\) and
\(\alpha^3\ell_a\beta^2=a/(1-c)\) verifies
\(L_b-D_\alpha L_a=M\), including the reflected minus from the factor w.
The exact remainder is \(E_b-\mathcal QE_a-(\mathcal Q-D_\alpha)L_a\).
No line licenses replacing \(\mathcal Q\) by dilation.

For its explicit adverse Q test, the j=1 denominator is exactly 4n+10,
and the entire j>=2 tail is O(n^-2) by the divided-difference majorant.
The normalized 1/n coefficient is
\((b^2-a^2)/4+\beta^2(c-1)/4=-(b^2-a^2)^2/(4a^2)\).
Summing \(t^n/n\), with the O(n^-2) remainder uniformly bounded for
0<t<1, proves the stated logarithmic divergence at b. This is a correct
counterexample to a smaller-type inference on a specified exponential,
not a signed lower for the actual source.

## 4. Spectral endpoint and interface: complete dependency reconstruction

Sources read completely: `spectral/STATEMENT.md`, `spectral/PROOF.md`,
`interface/STATEMENT.md`, `interface/PROOF.md`, `good_radii/STATEMENT.md`,
`good_radii/PROOF.md`, and the abstract class proof in
`local_mellin/STATEMENT.md`, `local_mellin/PROOF.md`.
The latter's complex-order Bessel application remains conditional on its
separate theorem; no such application is needed for (N16) or the new work.

The differentiated rotated Legendre equation is
\(L=(1+w^2)D^2+4wD+2\), \(LS_l'=l(l+1)S_l'\).
On finite parity spaces its diagonal eigenvalues are distinct and its
lower steps are N(N-1). Successive solution of the triangular resolvent
gives a product of those lower steps divided by
\(\prod_{h=0}^j(z-\lambda_{n+2h+1})\). Partial fractions yield the
complete divided-difference formula. The node separation
\(2|h-k|(2n+2h+2k+3)\ge(4n+10)|h-k|\) proves its all-j bound.
Rodrigues integration for an antiderivative shows factorial spectral
coefficients uniformly for Taylor approximants, so the entire extension
equals the original spectral action. No interpolation in noninteger
Bessel order is used.

For \(P_tS_l'=t^{l+1}S_l'\), the barycentric factors reduce exactly to

\[
\Delta_{n,j}(t)=\frac{(-1)^jt^{n+2}(1-t^2)}{4^j j!(j-1)!}
\int_0^1u^{n+3/2}[(1-u)(1-t^2u)]^{j-1}du\quad(j\ge1).
\]
Expanding the two binomials and integrating beta monomials proves the
identity; the exact j=1 value is
\(-t^{n+2}(1-t^2)/(4n+10)\). Collecting derivatives gives spectral (1).
Cauchy on radius two bounds the complete jth summand by
\((j/4^j)[(1-u)(1-t^2u)]^{j-1}\) times the stated local maximum.
Thus normal convergence holds for every entire f, and the entire j>=2
tail has the extra factor O(1-u). The fresh exact rational checks cover
126 finite n,j,t triples but are not the proof of this all-index identity.

The good-radius proof counts zeros by a proved Jensen identity, obtaining
\(N(t)\le Ct^p\) and a summable reciprocal tail. Excluding intervals of
radius \(2AR^q\) around their moduli removes at most O(R^(p+q)) length.
Averaging the **positive** reciprocal-distance sum then leaves measure
at least R/4 with logarithmic derivative O(R^(p-1)log R). The genus-zero
product is justified first by summable reciprocal zeros; its lower bound
on these circles and the real-part maximum principle then force the
entire zero-free quotient to be a constant. This avoids a circular
factorization claim. The same construction handles a finite union of
zero multisets, including multiplicities. Its minimum-modulus conclusion
is only exp(-C R^p log R); it does not compare unrelated amplitudes.

For F=exp(gamma w)G, with nonzero G and growth exp(CR^p), p<1/2,
choose p<q<1-p. On the chosen annulus, integrating G'/G along short
segments gives the uniform local ratio estimate. Cauchy gives the needed
G'' bound. In the full Beta integral, put v=tr(1-u) and split at R^q.
The local j=1 integral is gamma/(tr), with errors
O(R^(p-2)log R+R^-2). The whole j>=2 sum is O(R^-2) because of its
extra 1-u. The remote piece is bounded by
exp(-gamma R^q+K R^p log R). This proves the source's first spectral
correction, with its sign and t-dependence. Enlarging the zero-free
annulus proves the specified shrinking-window uniformity; it does not
give uniformity for all t in a fixed interval.

For a complete sequence
\(q_l=\alpha^{l+1}[c+\int_0^Te^{-ls}k(s)ds+\epsilon_l]\),
\(|\epsilon_l|\le C_Te^{-Tl}\), with k integrable and analytic near zero,
the exact eigenvalue calculation gives
\(QF=cP_\alpha F+\int_0^Te^sk(s)P_{\alpha e^{-s}}Fds+EF\).
The exp(s) factor is essential. Finite heads enter epsilon exactly.
The complete E has strictly smaller type, by the all-j operator bound.
In the endpoint part, v=alpha r(1-exp(-s)) has Jacobian
exp(-s)ds=dv/(alpha r). If k starts with kappa s^m, integrating the
full expression gives kappa m!/(gamma alpha r)^(m+1) with the stated
relative error; the remaining finite interval and all epsilon_l are
bounded, not discarded. Negative evaluation of P_tF is subexponential
by the same complete local maximum bound, and E still has smaller type.
This validates the even/odd type conclusions for **one F** under these
exact hypotheses.

The interface common-carrier counterexample also checks out. For
H1=exp(gamma z) and H2=exp(gamma z)Phi_d(z), their normalized coefficient
ratio is the positive sum
\(\sum_{m\le n}(n)_m/(\gamma^m(m!)^d)\), between
exp(cn^(1/d)) and exp(Cn^(1/d)). In the local polynomial/Laplace class,
a nonflat symbol has a first polynomial or inverse-power leading term;
a flat one is exponentially small at every permitted fixed cutoff.
A common carrier of type at most gamma rules out a flat first symbol
by Cauchy's coefficient bound. Nonflat symbols would make their ratio
at most polynomial, a contradiction. The proof includes even degrees.
It does not preclude a representation of the *sum*: that sum has the
identity symbol and carrier exp(gamma z)(1+Phi_d).

No false statement was identified in these exact scoped endpoint/interface
claims. Their first unsupported use for the actual source would be to
assume one common F or a noncancellable signed sum. The present new proof
uses their exact angular/radial bounds; it does not make that inference.

## 5. The new supplied negative-axis countertest

Source: `amplitude/comparison/NEGATIVE_AXIS_COUNTERTEST.md`, read completely.
Its Phi has the exact two-circle constant-term integral. The real part
\(\cos\theta+\cos\phi-\cos(\theta+\phi)\) is at most 3/2,
so \(|\Phi(-x)|\le e^{3x^{1/3}/2}\). The integral representation of J
gives a logarithmically weighted version of this upper bound. One positive
term of J(x), with n=floor(x^(1/3)), gives
\(J(x)\ge e^{-6}x^{-4/3}e^{3x^{1/3}}\).
Thus A(-r)=Phi(-tau r)+J(tau r) dominates rW*(-r) on the whole positive
ray, not only near zeros. Its explicit Va,Vb,Ta,Tb preserve I1–I4/W1;
its E_b example satisfies R2. It does not obey actual D1/D2 and does not
identify the full R with E_b. I retain precisely that scope.

The new filtration exploits extra information from D1/D2 that this example
does not supply. It does not claim to have excluded every possible
first-radiation signed cancellation. The exact first open arrow is the
one in `PROOF_NEW.md`, after the now-controlled higher-radiation error.

## 6. Retrieval and reproducibility scope

Native theorem search was used twice. The first query returned unrelated
GL3 Bessel/Askey/plane-partition results; the second returned a half-strip
Phragmén–Lindelöf theorem and almost-every-ray derivative results. Neither
has the exact forced-source hypotheses; none is imported. The new
slit-plane assertion is proved directly. Web fallback located DLMF 16.11
and 2.10 as background only. No unexamined paper theorem is used and no
paper download is needed for the proof. The exact native second-search
response is preserved under matching `refs/retrieval/`; the first-search
query, returned identifiers, nonapplicability, and web URLs are recorded
in `RETRIEVAL_SCOPE.md` and native memory.

The only computational premise imported into a mathematical argument is
the fresh M02 integer-interval certificate with its analytic infinite
tail proof. All other exact checks are finite algebra diagnostics.
No verifier service was called and no verification result is fabricated.
