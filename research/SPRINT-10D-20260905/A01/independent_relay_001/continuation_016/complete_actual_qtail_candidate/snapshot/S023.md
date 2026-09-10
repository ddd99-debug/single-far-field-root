# Complete proof of the all-orders countertest

AUTHOR; NOT_FRESH_VERIFIED. All functions in this proof are defined by
their full series. The proof is elementary and does not use an asymptotic
formula for a hypergeometric function, a numerical fit, a fresh-verifier
verdict, or an actual-source recurrence. Fix \(\tau,d,b>0\) throughout.

## 1. A flat smooth moment weight with a quantitative lower bound

Let \(f(s)=e^{-1/s}\) for \(s>0\) and \(f(s)=0\) for \(s\leq0\).
Every derivative of \(f\) on the positive half-line has the form
\(e^{-1/s}\) times a polynomial in \(1/s\). Since
\(y^j e^{-y}\to0\) as \(y\to\infty\), each such derivative tends to
zero at zero. Inductively the zero extensions of these derivatives are
continuous derivatives of the extended function: the derivative at zero
is also zero, by the same estimate applied to its difference quotient.
Thus \(f\in C^\infty(\mathbb R)\), flat at zero. Define

\[
k(s)=f(s)f(1-s),\qquad \mu_n=\int_0^1e^{-ns}k(s)\,ds.
\tag{8}
\]

Then \(k\) is smooth, supported in \([0,1]\), flat at both endpoints
and positive on \((0,1)\). A real analytic germ with every Taylor
coefficient zero would vanish on a neighborhood of zero, whereas \(k\)
does not. Therefore its germ at zero is not real analytic. Moreover,

\[
0<k(s)\leq e^{-4}\quad(0<s<1),\qquad
0<\mu_n<e^{-4}<1,                                    \tag{9}
\]

because \(1/s+1/(1-s)=1/[s(1-s)]\geq4\).

For every integer \(N\geq0\), flatness, or directly exponential
decay as \(s\downarrow0\), gives a finite constant \(C_N\) such that
\(k(s)\leq C_Ns^N\) for \(0<s<1\). Hence, for \(n\geq1\),

\[
\mu_n\leq C_N\int_0^\infty e^{-ns}s^N\,ds
       =\frac{C_N N!}{n^{N+1}}.                        \tag{10}
\]

The displayed integral follows by substituting \(u=ns\) and integrating
by parts \(N\) times, with the exponential making every boundary term
at infinity zero. This proves decay beyond every fixed inverse power.
It makes no assertion that the constants in (10) have analytic bounds
as \(N\) varies.

For the required opposite bound, let \(n\geq16\) and restrict (8) to
\([n^{-1/2},2n^{-1/2}]\). Throughout that interval,

\[
ns\leq2\sqrt n,\quad s^{-1}\leq\sqrt n,\quad
(1-s)^{-1}\leq2.
\]

The interval has length \(n^{-1/2}\), so

\[
\mu_n\geq n^{-1/2}\exp(-3\sqrt n-2).                  \tag{11}
\]

It follows from (9) and (11) that
\(\lim\mu_n^{1/n}=1\). In particular, for every \(T>0\),
\(\mu_n\) is not \(O(e^{-Tn})\). Indeed its ratio to \(e^{-Tn}\)
is bounded below by \(n^{-1/2}e^{Tn-3\sqrt n-2}\), which tends to
infinity. The same conclusion holds after division by any fixed power
of \(n\).

## 2. Complete coefficients and all inverse-power orders

Use the definitions (1) in STATEMENT.md. By (9), all defining series
converge absolutely and locally uniformly on \(\mathbb C\). Their
constant coefficients are \(A(0)=1\), \(E(0)=W(0)=0\), and for every
\(n\geq1\),

\[
a_n=\frac{\tau^n}{(n!)^3}(1+\rho_n),\quad
w_n=-\frac{d\tau^n}{n(n!)^3},\quad \rho_n=(-1)^n\mu_n.
\tag{12}
\]

Thus \(a_n>0\) and \(w_n<0\), with the denominator \(1+\rho_n\)
bounded between \(1-e^{-4}\) and \(1+e^{-4}\). In particular,

\[
\frac{w_n}{a_n}+\frac dn
     =\frac{d\rho_n}{n(1+\rho_n)}.                    \tag{13}
\]

Equation (10) proves (3) for every fixed \(N\). More quantitatively,

\[
\frac{d\mu_n}{(1+e^{-4})n}
 \leq\left|\frac{w_n}{a_n}+\frac dn\right|
 \leq\frac{d\mu_n}{(1-e^{-4})n}.                       \tag{14}
\]

Thus the ratio error itself is nonzero at every positive degree and is
not exponentially small at any fixed degree rate. The full formal
inverse-power expansion of the normalized \(a_n\) is the constant 1;
the full expansion of \(w_n/a_n\) is \(-d/n\) with all subsequent
coefficients zero. These expansions agree with those of the unperturbed
pair. This is equality of all asymptotic coefficients, not equality of
the actual sequences or a convergent expansion for the error.

For later growth estimates, put \(s=x^{1/3}\), \(x\geq0\). The
diagonal terms in the product of three positive exponential series give

\[
\Phi(x)=\sum_{n\geq0}\frac{s^{3n}}{(n!)^3}
 \leq e^{3s}.                                        \tag{15}
\]

Consequently
\(|A(z)|\leq(1+e^{-4})\Phi(\tau|z|)\) and
\(|W(z)|\leq d\Phi(\tau|z|)\). To get matching lower growth,
for \(s\geq2\) choose \(n=\lfloor s\rfloor\). Monotonicity of
\(\log t\) gives

\[
\log(n!)\leq\int_1^n\log t\,dt+\log n
           =n\log n-n+1+\log n.
\]

Since \(n\leq s<n+1\),

\[
\log\frac{s^{3n}}{(n!)^3}
\geq3n[1+\log(s/n)]-3\log n-3
\geq3s-3\log s-6.                                   \tag{16}
\]

The same bound with one additional \(-\log s\) holds for the term
divided by \(n\). Now \(A(r)\geq(1-e^{-4})\Phi(\tau r)\) and
\(|W(r)|=dJ(\tau r)\) for \(r>0\). The single terms in (16), together
with (15), prove

\[
\lim_{r\to\infty}\frac{\log M_A(r)}{r^{1/3}}
=\lim_{r\to\infty}\frac{\log M_W(r)}{r^{1/3}}
=3\tau^{1/3}.                                        \tag{17}
\]

In particular both are nonpolynomial of exact order \(1/3\) and the
stated order-\(1/3\) type. Here \(M_f(r)=\max_{|z|=r}|f(z)|\).

Finally define

\[
V(z)=\sum_{n\geq0}\frac{a_n z^{n+2}}{(n+1)(n+2)}.
\]

This converges locally uniformly with its derivatives and satisfies
\(V''=A\), with constant and linear integration terms both zero. Its
Taylor coefficients are nonnegative. If the factorial-cubed class means
coefficients bounded by \(C B^m/(m!)^3\) for some \(C,B>0\), then
\(V\) is in that class: changing the index from \(n\) to \(m=n+2\)
introduces the factor \([m(m-1)]^2\), absorbed by increasing \(B\).
This verifies the claimed radiation-amplitude-shaped growth property;
no radiation equation is asserted for this \(V\).

## 3. A whole-series negative-axis upper bound

For \(x\geq0\), \(s=x^{1/3}\), the following exact identity holds:

\[
\Phi(-x)=\frac1{(2\pi)^2}\int_0^{2\pi}\int_0^{2\pi}
\exp\{s[e^{i\theta}+e^{i\varphi}-e^{-i(\theta+\varphi)}]\}
\,d\theta\,d\varphi.                                 \tag{18}
\]

To prove it, expand the three exponential factors. Their product series
is absolutely and uniformly convergent on the compact torus, with total
absolute sum at most \(e^{3s}\). Integration retains precisely terms
whose three indices are equal, giving \((-s^3)^n/(n!)^3\). This is an
identity for the complete infinite series.

Let \(u=(\theta+\varphi)/2\), \(v=(\theta-\varphi)/2\). The real
part of the bracket in (18) is

\[
\cos\theta+\cos\varphi-\cos(\theta+\varphi)
 =2\cos u\cos v-2\cos^2u+1
 \leq2|\cos u|-2|\cos u|^2+1\leq\tfrac32.
\]

Therefore

\[
|\Phi(-x)|\leq e^{3x^{1/3}/2}.                        \tag{19}
\]

Locally uniform series integration also gives

\[
J(-x)=\int_0^1\frac{\Phi(-tx)-1}{t}\,dt.              \tag{20}
\]

There is no singularity at \(t=0\), since \(\Phi(z)-1=O(z)\) there.
For \(x\geq1\), split this integral at \(t=1/x\). On the first
interval, \(|\Phi(-tx)-1|\leq Ctx\), and the integral is bounded by
\(C\). On the second interval, (19) bounds the numerator by
\(e^{3s/2}+1\). Thus, for an absolute constant \(C\),

\[
|J(-x)|\leq C(1+\log x)e^{3s/2}\quad(x\geq1).         \tag{21}
\]

No cancellation estimate has been inferred from individual coefficient
signs. It has been proved directly for the full negative-axis function.

## 4. The beyond-all-orders perturbation dominates on the negative axis

For \(s=x^{1/3}\geq16\), choose \(n=\lfloor s\rfloor\geq16\).
One positive term in \(E(x)\), followed by (11) and (16), gives

\[
\begin{aligned}
E(x)&\geq\mu_n\frac{x^n}{(n!)^3}\\
&\geq e^{-8}s^{-7/2}\exp(3s-3\sqrt s).
\end{aligned}                                        \tag{22}
\]

For clarity, \(n^{-1/2}\geq s^{-1/2}\),
\(e^{-3\sqrt n}\geq e^{-3\sqrt s}\); the remaining lower bound
is exactly (16). All other terms in \(E(x)\) are nonnegative, so this
single-term estimate is a lower bound for the whole function, not a
claim that one degree gives its exact asymptotics.

Taking \(x=\tau r\), the quantity
\(s^{-7/2}e^{3s-3\sqrt s}\) grows faster than \(e^{3s/2}\).
Equations (19) and (22), with reality of these values, imply eventually

\[
A(-r)=\Phi(-x)+E(x)
\geq\tfrac12e^{-8}s^{-7/2}e^{3s-3\sqrt s}>0.          \tag{23}
\]

Combining (21) and (23) proves (5), and therefore (4), because
\(-3s/2+3\sqrt s\) tends to \(-\infty\) faster than any logarithm
of \(r\). This limit holds on the entire positive ray. In particular
it holds on every unbounded subset of that ray. Selecting good radii
cannot change it; no theorem about the existence of good radii is needed
as a premise for this conclusion.

The reflected comparison is also exact. Both \(M\) and
\(R_{\rm test}\) in the statement are even entire functions. Their
definitions retain the constant term of \(A\) and every term of \(W\).
Since \(W(z)=-d\tau z+O(z^2)\),
\(M(w)=2d\tau w^2+O(w^4)\), so \(M\not\equiv0\).
Because \(A(r)>0\), for large \(r\),

\[
R_{\rm test}(r)\geq e^{br}A(-r)>0.
\]

Using (15), (21), and (23), we obtain

\[
\frac{|M(r)|}{R_{\rm test}(r)}
\leq C r s^{7/2}\left[(1+\log r)e^{-3s/2+3\sqrt s}
                         +e^{-2br+3\sqrt s}\right]
\longrightarrow0.                                    \tag{24}
\]

Thus including the opposite exponential term does not repair the
inference. The multiplier \(e^{bw}\) has exactly \(n!\) times its
degree-\(n\) Taylor coefficient equal to \(b^n\). Hence this example
also fits the simple exponential-factor upper bound normally available
for a comparison remainder. It does not fit the actual full radial or
angular equations merely by having that upper bound.

## 5. What the smooth moment representation does and does not say

For each fixed \(T>0\), extend \(k\) by zero as already defined and
split (8):

\[
\mu_n=\int_0^T e^{-ns}k(s)\,ds+\epsilon_{n,T},
\qquad |\epsilon_{n,T}|\leq\|k\|_\infty e^{-Tn}/n
\quad(0<T<1).                                        \tag{25}
\]

For \(T\geq1\), the remainder is zero. Thus the same single smooth
kernel works at every fixed cutoff. All its endpoint derivatives vanish,
yet the kernel and the moments do not vanish. There is no contradiction
with (10): flatness in the smooth category does not imply a zero germ.

In the usual multiplicative coordinate, (8) and its alternating version
are exactly

\[
\mu_n=\int_{e^{-1}}^1 t^n k(-\log t)\frac{dt}{t},\qquad
\rho_n=\int_0^1(-e^{-s})^n k(s)\,ds.                 \tag{26}
\]

The second is supported on a negative, not a positive, multiplicative
interval. The sign \((-1)^n\) must not be silently dropped or absorbed
into a claimed positive-interval kernel. We next prove that no different
positive-interval integrable kernel plus a fixed exponentially small
remainder can represent this alternating sequence.

## 6. Exclusion of a positive-interval L1 representation

Let

\[
B(z)=\sum_{n\geq1}\mu_n z^n.
\]

This ordinary generating function, unlike \(E\), has radius of
convergence exactly one, by \(\mu_n^{1/n}\to1\). Equation (10)
implies that for every fixed integer \(j\geq0\), the series obtained
by differentiating \(j\) times converges absolutely and uniformly on
the closed unit disk: \(\sum n^j\mu_n<\infty\).
We claim that \(B\) nevertheless has no holomorphic continuation to
any neighborhood of \(z=1\).

Suppose it had one. Its derivatives at 1 would be

\[
B^{(j)}(1)=\sum_{n\geq\max(1,j)}(n)_j\mu_n\geq0,    \tag{27}
\]

by the just-proved uniform convergence and continuity from inside the
disk. Here \((n)_j=n(n-1)\cdots(n-j+1)\), and \((n)_0=1\).
For sufficiently small \(\delta>0\), the Taylor series of this
continuation about 1 would converge absolutely at \(1+\delta\).
Nonnegativity and Tonelli's theorem for series then give

\[
\sum_{j\geq0}\frac{\delta^j}{j!}B^{(j)}(1)
 =\sum_{n\geq1}\mu_n\sum_{j=0}^n\binom nj\delta^j
 =\sum_{n\geq1}\mu_n(1+\delta)^n<\infty.             \tag{28}
\]

But the last series diverges, since its terms have \(n\)-th root
tending to \(1+\delta>1\). This proves the claim. Consequently the
ordinary generating function \(B(-z)=\sum_{n\geq1}\rho_n z^n\)
does not extend holomorphically to a neighborhood of \(z=-1\).

Now suppose (7) held, possibly only for \(n\geq n_0\). Finite missing
degrees contribute only a polynomial in \(z\), so we may extend the
sequence identities to all \(n\geq1\) with a finite correction. For
\(|z|<1\), absolute integrability and the geometric series give its
generating function as a sum of such a finite polynomial and

\[
\sum_{n\geq1}P(n)z^n
 +\int_0^T\frac{ze^{-s}}{1-ze^{-s}}K(s)\,ds
 +\sum_{n\geq1}\epsilon_n z^n.                       \tag{29}
\]

Each term has a holomorphic extension near \(-1\). The polynomial-in-
degree series is a finite linear combination of
\((z\partial_z)^j[z/(1-z)]\), hence rational with its only possible
finite pole at 1. For \(|z+1|<1/2\) and \(0\leq s\leq T\),
the denominator in the integral is bounded away from zero uniformly:
its real part is at least 1 because \(\operatorname{Re}z<0\).
The kernel is integrable, so integration of the locally uniformly
bounded holomorphic integrand is holomorphic. This last assertion can
also be proved directly by the uniformly bounded local geometric
expansion in \(z+1\) and dominated termwise integration. Finally the
error series has radius at least \(e^T>1\).

Equation (29) therefore supplies the forbidden continuation of
\(B(-z)\) near \(-1\). The contradiction proves (7) is impossible.
This exclusion already holds for arbitrary complex \(L^1\) kernels;
requiring smoothness would not help. It is independent of the analytic
germ argument in the next section.

## 7. Exact boundary with a holomorphic Mellin germ

To specify the class rather than appeal to an ambiguous phrase, call
a sequence \(q_n\), defined for all sufficiently large integers, an
analytic-germ Laplace symbol if there are a polynomial \(P\), a number
\(T_0>0\), and one function \(K\) holomorphic on a complex
neighborhood of \([0,T_0)\), such that for every fixed
\(0<T<T_0\),

\[
q_n=P(n)+\int_0^T e^{-ns}K(s)\,ds+O_T(e^{-Tn}).        \tag{30}
\]

The constants in the remainder may depend on \(T\). Finite-degree
changes are immaterial. Shrinking \(T_0\) if needed, it suffices that
\(K\) be holomorphic in a disk about zero. This is the local analytic
structure at issue; a theorem assuming an entire kernel is stronger.

For completeness the inverse-power coefficients in (30) are determined
uniquely by the germ. Fix a small cutoff \(T\). Taylor's formula on
\([0,T]\) gives, for every fixed integer \(J\geq0\),

\[
K(s)=\sum_{j=0}^{J}\frac{K^{(j)}(0)}{j!}s^j
         +O_J(s^{J+1}).
\]

Integration as in (10) shows

\[
\int_0^T e^{-ns}K(s)\,ds
 =\sum_{j=0}^{J}\frac{K^{(j)}(0)}{n^{j+1}}
       +O_J(n^{-J-2}).                                \tag{31}
\]

In deriving (31), each integral of \(s^j\) may be extended to infinity:
the omitted tail is \(e^{-Tn}\) times a fixed finite sum of inverse
powers of \(n\), and is smaller than the displayed algebraic error.
Formula (31) proves the usual finite-order Watson expansion directly
under the stated hypotheses. Coefficient uniqueness follows by taking
the first nonzero difference of two putative inverse-power expansions
and multiplying by the corresponding power of \(n\).

Apply this to \(q_n=\mu_n\). Its superalgebraic decay forces
\(P=0\) and every \(K^{(j)}(0)=0\). Holomorphy forces \(K=0\)
on a smaller disk. Taking \(T\) in that disk in (30) would give
\(\mu_n=O(e^{-Tn})\), contrary to (11).

For \(q_n=1+\rho_n\), the same reasoning forces \(P=1\) and
\(K=0\) near zero, and would imply \(|\rho_n|=O(e^{-Tn})\),
again false. This also follows from the stronger Section 6 exclusion.

For \(q_n=w_n/a_n\), equations (3), (30), and (31) force
\(P=0\), \(K(0)=-d\), and \(K^{(j)}(0)=0\) for every \(j\geq1\).
Thus \(K\equiv-d\) near zero. Since

\[
\int_0^T e^{-ns}(-d)\,ds
 =-\frac dn+\frac{d e^{-Tn}}n,
\]

(30) would imply \(q_n+d/n=O(e^{-Tn})\). This contradicts the
lower bounds (11) and (14). All three exclusions are therefore proved.

The unsigned weight \(\mu_n\) is an explicit illustration of why a
smooth flat germ is not an analytic zero germ: (25) is a complete smooth
representation, while (30) is impossible. The signed weight used in the
negative-axis counterexample violates even the positive-interval
integrable representation, as Section 6 separately proves. We have not
constructed a counterexample within an analytic Mellin kernel theorem's
hypotheses.

## 8. What this decides, and the first remaining actual-source arrow

This one construction proves that every fixed inverse-power coefficient
of a normalized sequence and a coefficient ratio can agree with a simple
model, with positive amplitude coefficients, negative comparison
coefficients, exact factorial-cubed growth and the full reflected
exponential pair, while the proposed negative-axis relative estimate is
reversed. The perturbation is explicitly superalgebraic but not
exponentially small in degree. The proof supplies full infinite-series
bounds; it does not extrapolate a finite scan.

The hypothesis that fails is additional analytic or spectral structure,
not any of the all-orders expansions in (3). A positive-interval Mellin
representation excludes our signed perturbation, and a holomorphic germ
with cutoff-exponential remainders also excludes the unsigned flat
perturbation. These exclusions are consequences of the complete
representations, not consequences of their formal Taylor expansions.

For the actual forced source, the first open arrow addressed by this test
is therefore: establish a complete actual operator/amplitude structure
that excludes beyond-all-orders oscillations of this kind, or prove
sufficient direct sectorial signed-sum bounds for the full source. We do
not prove that such structure fails for the actual source. No surrogate
here is asserted to satisfy its full recurrence, radiation equations,
angular transform, radial transfer, or complete residual identity.
Accordingly neither noncancellation of that source nor a physical
counterpair or uniqueness theorem follows from this auxiliary result.
