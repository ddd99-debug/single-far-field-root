# Working blueprint: complete source audit and new residual reduction

Terminal verdict: CHECKPOINT. Author-side only; no verifier was called.

The whole original task is preserved byte-for-byte in ORIGINAL_TASK.md. Its original mathematical statement is reproduced verbatim in the final target section.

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
(1-t^2)P_l''=-l(l-1)P_l+2\sum_{j\le l-2,\;l-j\ {
m even}}(2j+1)P_j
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


# The forced source modulo an explicit seventh-factorial radiation remainder

Author derivation for independent root review. RH_MODE=RETHLAS_ONLY. One lead;
no helper, model delegation, or verifier. Requested configuration:
gpt-6-astra/ultra; effective backend identity UNVERIFIED.

This document proves a new reduction of the **complete actual source** to
an explicitly specified Bessel expression. It does not prove noncancellation
of that expression. The reduction does not vary the actual solution or its
head. In particular, “first radiation” below means an algebraic high-degree
filtration, not a new incident field or a free physical parameter.

The main new bounds are

\[
 U^{\rm act}_l-U_l^0,\ D^{\rm act}_l-D_l^0\in\mathscr S_5,
 \qquad V_l-V_l^{[1]},\ T_l-T_l^{[1]}\in\mathscr S_7.       \tag{N1}
\]

Here \(\mathscr S_s\) means a bound \(CK^l/(l!)^s\), with fixed finite
constants. Unlike a finite asymptotic expansion in \(1/l\), (N1) survives
every signed sum through an absolute bound. After the whole angular
conversion and the **whole** actual radial operator,

\[
 \Psi_0=\Psi_1+\mathcal E_7,\qquad
 n!|[w^n]\mathcal E_7|\le C b^n(n+1)^d e^{C n^{1/7}},       \tag{N2}
\]
\[
 |\mathcal E_7(w)|\le C(1+|w|)^d
                 e^{b|w|+C|w|^{1/7}}.                    \tag{N3}
\]

The formula for \(\Psi_1\) below contains no unsolved infinite recurrence:
it uses the prescribed Bessel values, finite rational operations, and
specified absolutely convergent parity/angular/radial sums. All unknown
forced finite head values remain in the exact error, not in an omitted
polynomial. The error still can have exponential type \(b\).

## Definitions and dependency boundary

Let \(a<b\) be the first two positive roots of \(j_1\),
\(\alpha=a/b\), \(c=\alpha^2\), \(\beta=b^2/a\),
\(\gamma_r=b^2/r\), and \(A_r=j_1'(r)\), for \(r=a,b\).
The radial normalization is

\[
j_l(r)=r^l\sum_{v\ge0}\frac{(-r^2/2)^v}{v!(2l+2v+1)!!},\quad
y_0=-\cos r/r,\quad y_1=-\cos r/r^2-\sin r/r,
\]
\[
y_{l+1}=(2l+1)y_l/r-y_{l-1},\qquad h_l=j_l+i y_l.
\]

Set \(q_j=h_j(b)/h_j(a)\), \(\delta_j=q_j-\bar q_j\),
\(d_j=\bar q_{j+2}-\bar q_j\), \(\kappa_j=j(j-1)/(2(2j+1))\),

\[
p_j=\kappa_j\delta_j/d_j,\quad
t_j=-(\kappa_{j+2}+1)\delta_{j+2}/d_j,
\]
\[
G_j=(-i)^j(j_j(b)-\bar q_j j_j(a))/2,\qquad
f_j=(G_j-G_{j+2})/d_j.
\]

The actual \(x\), always unchanged, is the unique bounded solution with
\(x_0=x_1=0\) of

\[
-p_{l-2}x_{l-2}+(1-t_{l-2}+p_l)x_l+t_lx_{l+2}=f_{l-2}-f_l.
                                                               \tag{N4}
\]

The independent source reconstruction is in `SOURCE_AUDIT.md`. Its finite
premise was rerun here with the permitted interpreter: the exact integer
interval M02 inverse bound is less than 13, every needed finite \(d_j\)
is nonzero, and the unsampled tail estimate is below \(10^{-100}\).
The geometric inverse argument proves existence and factorial decay of
the *infinite* solution. The two parity-tail identities restore the
coefficient-one plane wave and both wall equations. No run status is used
in place of those arguments.

For high degrees put

\[
 Q_l=y_l(b)/y_l(a),\quad \eta_l(r)=j_l(r)/y_l(r),\quad
 \theta_l=\eta_l(a)-\eta_l(b),\quad s_l=Q_{l+2}-Q_l.
\]

Every high \(y_l(r)\) is nonzero; \(Q_l>0\) and
\(Q_{l+2}/Q_l<3/4\) for \(l\ge128\). The actual radial operator
\(\mathcal Q S_l'=Q_lS_l'\) is defined for **all** \(l\ge1\), with
\(S_l(w)=i^{-l}P_l(iw)\). Its low inner divisors are nonzero by the
elementary recurrence proof reproduced in the source audit. Also
\(|Q_l|\le M\alpha^{l+1}\) for all \(l\ge1\).

The fixed native comparison is unchanged:

\[
G_j^0=(-i)^j(j_j(b)-Q_jj_j(a))/2,\quad
f_j^0=(G_j^0-G_{j+2}^0)/s_j \quad(j\ge128),
\]
\[
x_l^0=f_{l-2}^0-f_l^0\quad(l\ge130),\qquad x_l^0=0\quad(l<130).
\]

Write \(u_l^0=i^lx_l^0\), a real number. Define
\(R_l(r)=y_l(r)/y_l(a)\) in high degrees and
\(U_l^0(r)=R_l(r)u_l^0\) for \(l\ge130\); it is zero below 130.
Let \(\lambda_l^0(r)=y_l'(r)/y_l(r)\) and

\[
D_n^0(r)=\frac{2n+1}{r^2y_n(r)}+
 2(2n+1)\sum_{s\ge1}(-1)^s
  (\lambda_{n+2s}^0-\lambda_n^0)U_{n+2s}^0(r)\quad(n\ge130), \tag{N5}
\]
and \(D_n^0=0\) below 130. All terms in this sum are included.

Actual real and imaginary degree coefficients mean

\[
i^l h_l(r)x_l/h_l(a)=U_l^{\rm act}(r)+iV_l(r).
\]
The actual commutator degree coefficients \(D_l^{\rm act},T_l\) have the
complete identities (N15) below. Plain entire functions
\(U_r=\sum U_l^0S_l\) and \(D_r=\sum D_l^0S_l\) always denote the
comparison functions; \(V_r=\sum V_lS_l\), \(T_r=\sum T_lS_l\) are actual.
For \(\operatorname{Ev}f(w)=f(w)+f(-w)\), the exact source under study is

\[
C_r^0=\operatorname{Ev}[V_r''(-w)D_r(w)-U_r''(w)T_r(-w)]/A_r,
\qquad \Psi_0=C_b^0-\mathcal Q C_a^0.                       \tag{N6}
\]

All derivative signs refer to derivatives of the functions before
evaluation. Thus \(V_r''(-w)\) has no extra minus sign.

# lemma filtration:elementary-classes

## statement

For fixed \(s>0\), let \(z\in\mathscr S_s\) mean
\(|z_l|\le CK^l/(l!)^s\). Finite changes, fixed shifts, geometric and
polynomial weights preserve this class. Pointwise products satisfy
\(\mathscr S_s\mathscr S_t\subset\mathscr S_{s+t}\).
Polynomially weighted parity tails preserve each class. If
\(z\in\mathscr S_s\), then \(\sum z_lS_l(w)\) and its fixed derivatives
have Taylor bounds \(CK^n/(n!)^s\), denoted \(\mathscr E_s\).
For integer \(s\ge1\) their growth is at most
\(C\exp(C|w|^{1/s})\). Products of two \(\mathscr E_s\) functions stay
in \(\mathscr E_s\).

## proof

Factorial quotients for a fixed shift are polynomials or their reciprocals
outside finitely many indices; fixed powers of \(l\) can be absorbed by
enlarging \(K\). Products multiply the displayed factorial denominators.
For a tail with a fixed polynomial weight use
\((n+j)!\ge n!j!\) and absorb powers of \(n+j\) into a geometric
factor. The resulting \(j\) sum is convergent, uniformly in \(n\).
Consequently mixed terms such as
\(a_n\sum_{j\ge n+2}(1+n+j)^d b_j\) belong to
\(\mathscr S_{s+t}\) when \(a\in\mathscr S_s,b\in\mathscr S_t\).

The rotated Legendre recurrence bounds \(|S_l(w)|\le(2|w|+1)^l\),
so every series is normally convergent with fixed derivatives. Its
coefficients are nonnegative, and their sum is \(S_l(1)\le3^l\).
Thus the absolute coefficient of degree \(n\) in the transform is at most

\[
C\sum_{l\ge n}(3K)^l/(l!)^s
 \le C(3K)^n/(n!)^s\sum_{j\ge0}(3K)^j/(j!)^s.
\]

For integer \(s\), the diagonal terms of
\((\sum t^n/n!)^s=e^{st}\), with \(t=(KR)^{1/s}\), give the growth
bound. For ordinary products, the coefficient convolution is bounded by
\(C\max(K_1,K_2)^n(n+1)2^{sn}/(n!)^s\); enlarge the geometric constant.
No finite head or angular shell has been removed. ∎

# lemma filtration:exact-radial-parity

## statement

At high degrees \(\eta_l(r),\theta_l,\sigma_l^0(r)=1/(r^2y_l(r)^2)\)
belong to \(\mathscr S_2\). The exact identities are

\[
\frac{h_l(r)/h_l(a)}{R_l(r)}
 =1-\frac{\theta_l(r)\eta_l(a)}{1+\eta_l(a)^2}
       +i\frac{\theta_l(r)}{1+\eta_l(a)^2},\quad
\theta_l(r)=\eta_l(a)-\eta_l(r),                         \tag{N7}
\]
\[
\sigma_l=\frac{\sigma_l^0}{1+\eta_l(r)^2},\qquad
\zeta_l=\lambda_l^0-\frac{\eta_l(r)\sigma_l^0}{1+\eta_l(r)^2}.
                                                               \tag{N8}
\]
In particular, \(\sigma-\sigma^0\in\mathscr S_6\) and
\(\zeta-\lambda^0\in\mathscr S_4\). The normalized real transport
error is in \(\mathscr S_4\); its imaginary part minus \(\theta_l(r)\)
is in \(\mathscr S_6\).

## proof

The real-degree estimates proved from the finite Hankel sum are
\(j_l=r^l/(2l+1)!!(1+O(1/l))\) and
\(y_l=-(2l-1)!!r^{-l-1}(1+O(1/l))\), uniformly at the two radii.
Double-factorial identities give each stated \(\mathscr S_2\) bound.
The radial Wronskian gives
\(\eta_l'=(j_l'y_l-j_ly_l')/y_l^2=-\sigma_l^0\).
Now \(h=y(\eta+i)\). Divide the two values of this identity and multiply
by the conjugate denominator to obtain (N7). Its logarithmic derivative
has real part \(\lambda^0+\eta\eta'/(1+\eta^2)\), which proves (N8).
The indicated errors contain respectively three, two, two, and three
factors from \(\mathscr S_2\). Denominators tend to one and are bounded
away from zero. This is exact algebra; no differentiation of an asymptotic
remainder is needed here. ∎

# lemma filtration:explicit-first-radiation

## statement

For \(j\ge128\) define the following **real, explicit** quantities:

\[
N_j=j_j(b)-Q_jj_j(a)+j_{j+2}(b)-Q_{j+2}j_{j+2}(a),
\]
\[
e_j=Q_{j+2}\theta_{j+2}-Q_j\theta_j,\qquad
B_j=Q_j\theta_jj_j(a)+Q_{j+2}\theta_{j+2}j_{j+2}(a),
\]
\[
\phi_j^0=\frac{N_j}{2s_j},\qquad
\phi_j^1=\frac{B_j}{2s_j}+\frac{N_je_j}{2s_j^2},
\]
\[
P_j=\frac{2\kappa_jQ_j\theta_j}{s_j},\qquad
J_j=-\frac{2(\kappa_{j+2}+1)Q_{j+2}\theta_{j+2}}{s_j}.     \tag{N9}
\]
The symbol \(J_j\) in this document is a real recurrence coefficient,
not a Bessel function or an entire incident repair.
One has \(u_l^0=-\phi_{l-2}^0-\phi_l^0\) for \(l\ge130\).
For \(l\ge132\) set

\[
v_l^1=-\phi_{l-2}^1-\phi_l^1-P_{l-2}u_{l-2}^0
       +(J_{l-2}-P_l)u_l^0+J_lu_{l+2}^0,                \tag{N10}
\]
and set \(v_l^1=0\) below 132. Define

\[
V_l^{[1]}(r)=R_l(r)\{v_l^1+\theta_l(r)u_l^0\}
       \quad(l\ge132),\qquad V_l^{[1]}(r)=0\quad(l<132). \tag{N11}
\]
Then, for the **actual** solution of (N4),

\[
 U_l^{\rm act}(r)-U_l^0(r)\in\mathscr S_5,\qquad
 V_l(r)-V_l^{[1]}(r)\in\mathscr S_7.                    \tag{N12}
\]

## proof of the coefficient expansions

Put \(\phi_j=i^jf_j\). Because a two-degree rotation has factor \(-1\),
its exact expression is

\[
\phi_j=\frac{j_j(b)-\bar q_jj_j(a)+j_{j+2}(b)-\bar q_{j+2}j_{j+2}(a)}
                 {2(\bar q_{j+2}-\bar q_j)}.
\]
Expanding (N7) just to first imaginary order gives
\(\bar q_j=Q_j-iQ_j\theta_j+\text{higher terms}\).
The denominator is \(s_j-ie_j+\text{higher terms}\), and the numerator
is \(N_j+iB_j+\text{higher terms}\). Thus the displayed \(\phi_j^1\)
is its exact first imaginary coefficient. The plus sign on
\(N_je_j/(2s_j^2)\) is necessary. Likewise the first imaginary
coefficients of \(p_j,t_j\) are \(P_j,J_j\).

Here is a uniform error justification, not a formal expansion premise.
Divide the relevant denominators by \(Q_j\) and regard
\(\eta_j(a),\eta_j(b),\eta_{j+2}(a),\eta_{j+2}(b)\) as four real
variables. Their maximum absolute value \(\epsilon_j\) is in
\(\mathscr S_2\) and tends to zero. The parameter
\(Q_{j+2}/Q_j\) belongs to \((0,3/4)\). At zero the normalized
denominator has absolute value at least \(1/4\). On a sufficiently small
fixed complex polydisk, independent of \(j\), the rational expressions
therefore have convergent Taylor series with uniformly bounded coefficients,
apart from explicit polynomial weights and the factorial forcing factors.
For example taking each variable of modulus at most \(1/100\) bounds
each normalized quotient's deviation from its zero value by less than
\(3/100\); the shifted difference remains bounded away from zero.
Increasing a finite threshold places the actual variables in a smaller
polydisk. Geometric-series remainder bounds there are uniform.

Changing all four real variables to their negatives conjugates each
rational expression, so its real Taylor terms have even total degree and
its imaginary terms have odd degree. The forcing numerator, after division
by \(Q_j\), is bounded by a \(\mathscr S_1\) sequence: its factors are
\(j_j(b)/Q_j,j_j(a),j_{j+2}(b)/Q_j,j_{j+2}(a)\), each factorial
with an allowed fixed geometric change. It follows that

\[
\Re\phi-\phi^0\in\mathscr S_5,\qquad
\Im\phi-\phi^1\in\mathscr S_7,\qquad \phi-\phi^0\in\mathscr S_3,
\]
\[
\Re p,\Re t\in\mathscr S_4,\quad
\Im p-P,\Im t-J\in\mathscr S_6,\quad p,t,P,J\in\mathscr S_2.
                                                               \tag{N13}
\]
For \(p,t\), the numerator \(\delta\) has no constant term and has
only odd imaginary terms before division. Its real part therefore starts
in degree two. These degree counts prove all the exponents in (N13).

## proof using the unchanged infinite recurrence

Set \(z_l=i^lx_l=u_l+iv_l\) and
\(h_l^F=-\phi_{l-2}-\phi_l\). Rotating (N4) gives exactly

\[
 z_l=h_l^F-p_{l-2}z_{l-2}+(t_{l-2}-p_l)z_l+t_lz_{l+2}.     \tag{N14}
\]
The already established actual \(z\) is in \(\mathscr S_1\).
First subtract \(u_l^0=-\phi_{l-2}^0-\phi_l^0\) in high degrees.
Equation (N13) and (N14) give \(z-u^0\in\mathscr S_3\), hence
\(v\in\mathscr S_3\). Taking real parts again gives
\(u-u^0\in\mathscr S_5\): every new term is either
\(\Re p\,u\) or \(\Im p\,v\), or its \(t\) counterpart, and has
factorial exponent at least five; the real forcing error has that exponent.

Next take imaginary parts of (N14) and subtract (N10). The forcing error
is in \(\mathscr S_7\). A typical remaining coefficient term is
\((\Im p-P)u^0+\Im p(u-u^0)+\Re p\,v\), with exponents respectively
\(6+1,2+5,4+3\). All neighbors and both other coefficients have the
same bound. Thus \(v-v^1\in\mathscr S_7\).

These arguments require only sufficiently high rows; all finitely many
remaining differences are literal finite sequences, belonging to every
\(\mathscr S_s\). No equation has been imposed on a substituted head.
Finally multiply \(z\) by (N7). The real comparison error consists of
\((u-u^0)\), an \(\mathscr S_4\) factor times \(u\), and an
\(\mathscr S_2\) factor times \(v\), so it is in \(\mathscr S_5\).
Subtracting (N11) from the imaginary part gives only the exponent-seven
combinations \(v-v^1\), \(\mathscr S_4 v\),
\((\Im\text{transport}-\theta)u^0\), and
\(\mathscr S_2(u-u^0)\). The geometric factor \(R_l(r)\) preserves
the classes. This proves (N12). ∎

# lemma filtration:complete-commutator

## statement

For \(n\ge132\), define the explicit full first-radiation commutator

\[
\begin{split}
T_n^{[1]}(r)={}&-2n(n-1)\sigma_n^0U_n^0-(2n+1)j_n\sigma_n^0\\
&+2(2n+1)\sum_{s\ge1}(-1)^s\big[
(\lambda_{n+2s}^0-\lambda_n^0)V_{n+2s}^{[1]}
 +(\sigma_{n+2s}^0+\sigma_n^0)U_{n+2s}^0\big].
\end{split}
                                                               \tag{N15a}
\]
Set it equal to zero below 132. Both \(V^{[1]},T^{[1]}\) are in
\(\mathscr S_3\). The exact actual differences satisfy
\(T-T^{[1]}\in\mathscr S_7\) and
\(D^{\rm act}-D^0\in\mathscr S_5\).

## proof

The full actual radial identities, derived by differentiating before
wall restriction and using the Wronskian, are

\[
\begin{split}
T_n={}&-2n(n-1)\sigma_nU_n^{\rm act}-(2n+1)j_n\sigma_n\\
&+2(2n+1)\sum_{s\ge1}(-1)^s
 [(\zeta_{n+2s}-\zeta_n)V_{n+2s}
  +(\sigma_{n+2s}+\sigma_n)U_{n+2s}^{\rm act}],\\
D_n^{\rm act}={}&2n(n-1)\sigma_nV_n+(2n+1)y_n\sigma_n\\
&+2(2n+1)\sum_{s\ge1}(-1)^s
 [(\zeta_{n+2s}-\zeta_n)U_{n+2s}^{\rm act}
  -(\sigma_{n+2s}+\sigma_n)V_{n+2s}].
\end{split}                                                    \tag{N15b}
\]

The uniform real-degree derivative estimate
\(\lambda_l^0=-(l+1)/r+O(1/l)\) implies
\(|\lambda_{n+2s}^0-\lambda_n^0|\le C(s+1)\). It follows either by
the differentiated reversed finite Hankel sum with an exponential-moment
majorant, or by the exact adjacent-degree radial recurrence applied to
that finite expansion. The source audit specifies this step. All parity
tails in (N15) converge normally after the indicated angular conversion.

Subtract (N15a) from the first identity. A diagonal error is a sum of
\(\sigma^0(U^{\rm act}-U^0)\) and
\((\sigma-\sigma^0)U^{\rm act}\), of exponents \(2+5\) and \(6+1\).
The plane error has exponent \(1+6\). The tail with \(\lambda^0\)
acts on an \(\mathscr S_7\) difference. Corrections to \(\zeta\)
are \(\mathscr S_4\) factors times \(V\in\mathscr S_3\), either
at the summation index or outside a parity tail. The \(\sigma\) tails
have exponents \(2+5\) or \(6+1\). The mixed-tail lemma just proved
bounds each **entire infinite sum**, not only its first summand.
Thus every difference is in \(\mathscr S_7\).

For the second identity subtract (N5). The new diagonal and \(\sigma V\)
terms have exponent five. The \(\zeta\) correction multiplying
\(U^{\rm act}\) has exponent \(4+1\), and the \(\lambda^0\) tail
acts on an \(\mathscr S_5\) difference. For the apparently growing
factor \(y_n\), use the exact expression

\[
y_n(\sigma_n-\sigma_n^0)
=-\frac{1}{r^2y_n}\frac{\eta_n^2}{1+\eta_n^2}\in\mathscr S_5;
\]
the inverse \(y_n\) is factorial and \(\eta_n^2\in\mathscr S_4\).
This handles the plane term without an invalid bound on \(y_n\) itself.
Finite heads remain literal differences. This proves the statement. ∎

# lemma transform:sharp-mixed-bound-through-the-full-radial-operator

## statement

Fix \(\gamma>0\), \(0<p<1\), and integer \(d\ge0\). If

\[
 n!|f_n|\le C\gamma^n(n+1)^d e^{A n^p},
\]
and \(|q_l|\le M\alpha^{l+1}\), then the complete spectral operator
\(QS_l'=q_lS_l'\) satisfies

\[
 n!|[w^n]Qf|\le C'(\alpha\gamma)^n(n+1)^d e^{A n^p}.     \tag{N16}
\]
Constants may change and depend on the fixed parameters. The resulting
entire bounds are \(C(1+R)^d\exp(\gamma R+C R^p)\) and its
\(\alpha\gamma\) counterpart. In particular, if
\(n!|B_n|\le C(n+1)^d\gamma^n\) and \(G\in\mathscr E_s\), with
integer \(s>1\), the product \(BG\) obeys this bound for \(p=1/s\).

## proof

The exact spectral/Taylor formula, independently reconstructed in the
source audit, is

\[
n![w^n]Qf=\sum_{j\ge0}(n+2j)!f_{n+2j}\Delta_{n,j},\qquad
|\Delta_{n,j}|\le
\frac{M\alpha^{n+2}(1+\alpha^2)^j}{(4n+10)^j j!}.         \tag{N17}
\]
There is no radial truncation. Use
\((n+2j)^p\le n^p+(2j)^p\) and
\((n+2j+1)^d\le(n+1)^d(2j+1)^d\). After removing the right side of
(N16), the whole sum is bounded by a constant times

\[
\sum_{j\ge0}\frac{[\gamma^2(1+\alpha^2)/10]^j}{j!}
                  (2j+1)^d e^{A(2j)^p}<\infty.
\]
This also proves absolute convergence of every exchanged sum. Because
\(p<1\), the extra factor is at most \(C_B B^j\) for any fixed
\(B>1\). The estimate is uniform in \(n\).

For the product, coefficient convolution and \((n)_m\le n^m\) give

\[
n!|[w^n]BG|\le C\gamma^n(n+1)^d
 \sum_{m=0}^n\frac{(Kn/\gamma)^m}{(m!)^s}
\le C\gamma^n(n+1)^d e^{s(Kn/\gamma)^{1/s}}.
\]

For the entire bound put \(\lambda=\gamma R\ge1\). Concavity gives
\(n^p\le p\lambda^{p-1}n+(1-p)\lambda^p\).
Thus the exponential Taylor majorant is bounded by
\(e^{A(1-p)\lambda^p}\sum(n+1)^d
(\lambda e^{Ap\lambda^{p-1}})^n/n!\).
The polynomially weighted exponential series is at most
\(C_d(1+\mu)^d e^\mu\), for
\(\mu=\lambda e^{Ap\lambda^{p-1}}\): expand powers into falling
factorials, or apply \((\mu\partial_\mu+1)^d\) to \(e^\mu\).
Since \(\mu\le\lambda+C_A\lambda^p\) for \(\lambda\ge1\), this proves
the claimed bound. Increasing constants covers compact radii. ∎

# theorem source:complete-first-radiation-reduction

## statement

Let \(V_r^1=\sum V_l^{[1]}(r)S_l\) and
\(T_r^1=\sum T_l^{[1]}(r)S_l\), with every degree in (N11),(N15a).
Define explicitly

\[
C_r^1=\operatorname{Ev}[(V_r^1)''(-w)D_r(w)-U_r''(w)T_r^1(-w)]/A_r,
\qquad \Psi_1=C_b^1-\mathcal Q C_a^1.                     \tag{N18}
\]
For the complete actual differences \(v_r^7=V_r-V_r^1\),
\(t_r^7=T_r-T_r^1\), put

\[
Z_r=\operatorname{Ev}[(v_r^7)''(-w)D_r(w)-U_r''(w)t_r^7(-w)]/A_r,
\qquad \mathcal E_7=Z_b-\mathcal QZ_a.                    \tag{N19}
\]
Then (N2) and (N3) hold exactly for some fixed \(C,d\). The identity
retains both radii, both reflections, all finite heads, every angular
shell, the plane terms, and all radial divided differences.

## proof

The filtration and angular lemma give \(v_r^7,t_r^7\in\mathscr E_7\).
Subtracting (N18) from (N6) proves (N19) exactly. There are no unlisted
cross terms because \(U_r,D_r\) are the same comparison factors in both.

The required sharp comparison bounds are

\[
n!|[w^n]U_r''|+n!|[w^n]D_r|\le C(n+1)^d\gamma_r^n.      \tag{N20}
\]
Here is a real-degree proof independent of a complex-order continuation.
The complete radial comparison gives
\(|U_l^0|\le C\gamma_r^l/(2l-3)!!\) in high degrees. In the exact
angular coefficient sum
\(L_n\sum_{s\ge0}(n+1/2)_s U_{n+2s}^0/s!\), divide the majorant by
its \(s=0\) bound. The ratio of rising factorials is

\[
\frac{(n+1/2)_s}{(n-1/2)_{2s}}
=\frac1{(n-1/2)(n+s+1/2)_{s-1}}
\le(n-1/2)^{-s}\quad(s\ge1).
\]
Thus the full shell sum costs only a bounded exponential-series factor
for sufficiently large \(n\). Since
\(L_n/(2n-3)!!=(2n-1)/n!\), the resulting normalized coefficient is
bounded by \(C(n+1)\gamma_r^n\). A second derivative merely shifts
\((n+2)!u_{n+2}\) and preserves a polynomial weight and this exact base.
For \(D_n^0\), the parity tail in (N5) is at most
\(Cn\sum_{s\ge1}(s+1)|U_{n+2s}^0|\), bounded by a polynomial multiple
of \(\gamma_r^n/(2n-3)!!\) using factorial ratios. Its plane term has
the same bound because \(r\le\gamma_r\) at \(a,b\). Applying the
same all-shell majorant proves (N20). Finite degree definitions only
change the constant or polynomial weight. No Taylor head is set to zero.

Apply the mixed-bound lemma to (N19) with \(s=7\), then to the complete
\(\mathcal QZ_a\). Since \(\gamma_b=b\) and
\(\alpha\gamma_a=b\), it gives exactly (N2),(N3). ∎

## The actual full commutator, beyond the comparison reduction

If \(\Psi^{\rm act}\) uses \(U^{\rm act},D^{\rm act}\) in (N6), then
\(\Psi^{\rm act}-\Psi_0\in\mathscr E_3\). Indeed the difference is the
sum of products of an \(\mathscr E_5\) real difference with an
\(\mathscr E_3\) imaginary factor. Such products belong to
\(\mathscr E_3\). Formula (N17) also preserves \(\mathscr E_s\): insert
\(|f_{n+2j}|\le CK^{n+2j}/((n+2j)!)^s\) and use
\((n+2j)!\ge n!\) in its remaining denominator. The resulting \(j!\)
majorant is convergent. Consequently there is an **exact** error
\(\mathcal E_{\rm act}=\mathcal E_7+(\Psi^{\rm act}-\Psi_0)\) such that
\(\Psi^{\rm act}=\Psi_1+\mathcal E_{\rm act}\), and it obeys the same
(N2),(N3) after increasing constants. For coefficients, the
\(\mathscr E_3\) term is eventually smaller than \(b^n/n!\); for entire
growth, \(e^{CR^{1/3}}\le C'e^{bR/2}\). This does not erase that term.

# lemma endpoint:ray-growth-from-the-slit-plane

## statement

Suppose an entire \(F\) obeys
\(|F(z)|\le C e^{C|z|^\rho}\), \(0<\rho<1/2\), and has exact order
\(\rho\). For every \(0<q<\rho\) and every \(B>0\), there are
arbitrarily large positive \(r\) with \(|F(-r)|>e^{B r^q}\).

## proof

Suppose instead \(|F(-r)|\le e^{Br^q}\) for all sufficiently large
\(r\). Work on the slit exterior \(|z|>R_0\), \(-\pi<\arg z<\pi\),
with principal powers. Choose \(\rho<s<1/2\) and
\(D>B/\cos(\pi q)\). On both sides of the slit the holomorphic function
\(F(z)e^{-Dz^q-\epsilon z^s}\) is bounded by one for large \(R_0\).
On its inner circle it has a fixed bound \(K e^{\epsilon R_0^s}\),
independent of the outer radius. On the outer circle of radius \(R\),
\(\Re z^s\ge R^s\cos(\pi s)>0\), so for each \(\epsilon>0\) the
global \(\rho\)-growth bound makes it tend uniformly to zero.
The maximum-modulus principle on truncated slit annuli, first letting
\(R\) tend to infinity and then \(\epsilon\) decrease to zero, gives
\(|F(z)|\le K e^{D\Re z^q}\le K e^{D|z|^q}\).
The limiting boundary values and the compact omitted disk are harmless.
This forces order at most \(q<\rho\), a contradiction. This is a full
proof of the needed Phragmén–Lindelöf special case; no external propagation
or minimum-modulus theorem is being used. ∎

# proposition endpoint:what-the-new-error-cannot-cancel

## statement

Define \(W_1\) by the native amplitude formula with \(V_r^1,T_r^1\):

\[
W_1(z)=\frac{-2(V_b^1)''(z)-a^2T_b^1(z)/(b(1-c))}{A_b}
                   +\frac{aT_a^1(\alpha z)}{(1-c)A_a}.
\]
Then \(W-W_1\in\mathscr E_7\), and \(W_1\) has eventually negative
coefficients, exact order \(1/3\), and type \(3(b^3/4)^{1/3}\).
Let

\[
M_1(w)=w e^{bw}W_1(-w)-w e^{-bw}W_1(w),\quad R_1=\Psi_1-M_1.
\]
For every entire \(E\) satisfying the bound (N3), \(M_1+E\) has
exponential type exactly \(b\). In particular the complete higher
radiation error \(\mathcal E_7\), by itself, cannot cancel \(M_1\).

## proof

The first assertion follows directly from the \(\mathscr E_7\) bounds.
The independently audited native coefficient formula is

\[
\frac{[z^n]W}{(n+2)(n+1)v_{b,n+2}}
 =-\frac{\Lambda}{b(1-c)n}+O(n^{-2}),\quad
\Lambda=2[b/A_b-b^4/(a^3A_a)]>0,
\]
\[
\log v_{b,n}=n\log(b^3/4)-3\log(n!)+O(\log n).
\]
The full reconstruction and sign/cancellation audit are in
`SOURCE_AUDIT.md`. An \(\mathscr E_7\) coefficient divided by this
\(\mathscr E_3\) sharp magnitude tends to zero faster than every
inverse power. Hence the same eventual sign, logarithmic coefficient
formula, exact order, and type hold for \(W_1\).

Choose \(1/7<q<1/3\). The slit-plane lemma supplies arbitrarily large
\(r\) with \(|W_1(-r)|>e^{r^q}\). The reflected term in \(M_1(r)\)
is bounded by \(Cr e^{-br+Cr^{1/3}}\). On this sequence, therefore,
\(|M_1(r)|\ge\tfrac12 r e^{br+r^q}\) eventually. Bound (N3) makes
\(|E(r)|/|M_1(r)|\) tend to zero. This proves type at least \(b\);
the entire upper bound gives type at most \(b\). ∎

## Exact relation to the complete residual in the input

For any pair of entire radiation functions \((V,T)\), retain the native
comparison factors
\(P_r=\ell_r\gamma_r^2w e^{\gamma_rw}\),
\(\ell_r=a^2/(br^2(1-c))\),
\(\widehat D_a=0,\widehat D_b=-2we^{bw}\).
Define \(L_r^1,E_r^1\) by the native R1 formulas with \(V^1,T^1\):

\[
L_r^1=\operatorname{Ev}[(V_r^1)''(-w)\widehat D_r(w)
                         -P_r(w)T_r^1(-w)]/A_r,
\]
\[
E_r^1=\operatorname{Ev}[(V_r^1)''(-w)(D_r-\widehat D_r)(w)
                    -(U_r''-P_r)(w)T_r^1(-w)]/A_r.
\]
With \(D_\alpha f=\alpha^2f(\alpha w)\), exact algebra gives

\[
R_1=E_b^1-\mathcal QE_a^1-(\mathcal Q-D_\alpha)L_a^1,
\qquad \Psi_0=M_1+R_1+\mathcal E_7.                      \tag{N21}
\]
For the **input's** model \(M\) and residual \(R\), let
\(M_7=M-M_1\). Then

\[
\boxed{\ R=R_1+(\mathcal E_7-M_7)\ }.                   \tag{N22}
\]
Both \(\mathcal E_7\) and \(M_7\) satisfy (N2),(N3), with a possibly
larger polynomial weight. Thus (N22) is a substantive exact control of
the complete actual residual beyond its explicit first radiation part.
It is **not** a bound making the entire \(R\) small. The entire \(R_1\)
is still present with its complete \(\mathcal Q\) action.

## Adverse tests and the first unproved implication

The following tempting extensions fail or remain unproved:

1. “Exponent seven implies smaller exponential type after a comparison
   product.” This is false: a nonzero constant belongs to every
   \(\mathscr E_s\), but its product with \(e^{bw}\) has type \(b\).
   The new proof retains the sharp \(b\) and controls its sublinear factor.
2. “The ray-growth lemma gives a relative estimate between two unrelated
   \(\mathscr E_3\) amplitudes.” It does not. The supplied complete
   negative-axis countertest satisfies I1–I4 and W1 but makes its allowed
   comparison remainder dominate the model. Its proof and precise failure
   to satisfy the actual D1/D2 are preserved in the staged source and audit.
3. “The first-radiation model cannot be canceled, so \(\Psi_1\) cannot be
   canceled.” The first premise here only concerns exponent-seven errors.
   The real \(R_1\) in (N21) contains exponent-three amplitudes and cannot
   be put in that error class using the bounds proved above. A generic
   assignment \(R_1=-M_1\) demonstrates the logical gap but is not an
   example satisfying (N9)–(N18). No actual contrary instance was obtained.

A direct attempt at the remaining signed sum uses (N18), the complete
angular matrix, and (N17). All non-small amplitudes are now explicit finite
rational Bessel expressions or the one full parity sum (N15a). Finite
rational Mellin closure can treat the former at a fixed degree; it does
not control, uniformly, the infinite shifts in (N15a), the angular matrix,
their convolution, and then (N17). The signed maximal-term argument still
has the exact alternating-cancellation countertest
\(\sum_{m\ge0}(-1)^m(m^3+x)x^m/(m!)^3=0\).
I did not turn a fixed-order expansion into a bound for that whole sum.

There is exactly one first open arrow in this continuation:

> Establish a signed lower for the **explicit complete** function
> \(\Psi_1=M_1+R_1\) in (N9)–(N18),(N21) that survives the known exact
> error (N2)–(N3), or determine its exact cancellation with that error.

For example, a sufficient, currently unproved test is
\(|\Psi_1(r_j)|\ge\exp(br_j+r_j^q)\) on an unbounded positive sequence
for some fixed \(1/7<q<1/3\). This is a proposed proof obligation, not
an added assumption or a claimed necessary characterization. It would
give positive type of \(\Psi_0\) and the actual mismatch by the complete
error identities. An alternative complex/coefficients/Borel lower with
a valid error comparison is equally admissible.

## Reproducibility and limits

`exact_checks.py` checks the first-radiation quotient signs by exact
rational formal series, the two-degree rotations, and 126 finite cases
of the full-index spectral Beta formula. `certify_blocks.py 02` is an
archived, single-path adaptation of the fully read source; its full raw
integer interval report and stdout/stderr are in matching logs. These
computations support only their finite algebra/inequalities. The infinite
filtration, every tail estimate, and the sublinear error transfer were
proved above; no rounded signed-growth fit was used.

All mathematical dependencies are bound to their exact staged bytes in
`SOURCE_BINDINGS.json`; `SOURCE_AUDIT.md` identifies the complete checked
arguments and separates them from optional unimported complex-order work.
No external nontrivial theorem is used without its proof here or its
complete checked local source. Native theorem retrieval was performed,
but its results did not supply a theorem for this actual source.

No original alternative A or B has been established. Even a future
positive-type lower would exclude only the specified auxiliary outgoing
compatibility route, not prove uniqueness of all admissible obstacles.
There is no new incident-field substitution, physical counterpair,
verified label, hidden axiom, or verifier output in this result.


# target original:fixed-incidence-inverse-obstacle

## statement

Fix the already specified real number k > 0 and direction d in S^2. Work in R^3.

An admissible obstacle is a bounded open set D with C-infinity boundary and connected exterior G_D = R^3 \ closure(D). Do not assume that D itself or its boundary is connected. There is no convexity, analyticity, star-shapedness, symmetry, nesting, diameter, spectral-multiplicity or finite-parameter restriction.

The incident field is exactly p_d(x) = exp(i k x dot d), with coefficient one. For each admissible D, let U_D = p_d + u_D^s be the physical sound-soft solution: (Delta + k^2)u_D^s = 0 in G_D, U_D = 0 on boundary(D), and u_D^s satisfies the outgoing Sommerfeld radiation condition. Use the same far-field normalization for every obstacle. The measured data are the full complex function U_D^infinity(hat_x; d, k) for every observation direction hat_x in S^2.

Resolve either of these exact alternatives:

A. For every admissible D1,D2 at these fixed k,d, equality of their full complex far-field functions implies D1 = D2.

B. Construct two distinct admissible D1,D2 for these same fixed k,d and this same coefficient-one plane wave with exactly identical full complex far fields.

A real-analytic counterexample is acceptable because it belongs to the stated smooth class. A theorem restricted to a special class is only a scoped result, not alternative A. Coordinate rotations or scaling may be auxiliary normalizations only if their exact transformation back to the fixed target, including incident amplitude and far-field equality, is proved.

No replacement by a different incident field, several incidences, several frequencies, arbitrary boundary data, near-field measurements, intensity-only data, approximate equality, finite-mode matching or floating-point residual is a terminal solution. Auxiliary models may be used to test a mechanism but must be labeled as auxiliary and not substituted for the physical problem.

## proof

Not established. The complete preceding derivations are scoped results for the actual forced auxiliary source. Neither whole-class uniqueness nor an exact admissible coefficient-one physical pair has been obtained.

The one first open arrow is a signed lower for the complete explicit Psi1=M1+R1 that survives the retained E7 error, or an exact determination of its cancellation with that error. A local success would still require further arrows to either original alternative. No assumption or source status has replaced those obligations.
