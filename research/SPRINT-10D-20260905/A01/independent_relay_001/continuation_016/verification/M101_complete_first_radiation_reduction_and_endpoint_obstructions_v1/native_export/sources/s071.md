# An all-orders counterexample to negative-axis relative control

AUTHOR; NOT_FRESH_VERIFIED. This is a self-contained counterexample to a
sufficient inference from scalar coefficient asymptotics. It is not a
solution of the actual forced recurrence, an actual signed-source
counterexample, or a physical obstacle counterpair. The original problem
remains unresolved. No active endpoint_residual or M100 output is used.

Fix arbitrary constants \(\tau,d,b>0\). Set

\[
k(s)=\begin{cases}\exp(-1/s-1/(1-s)),&0<s<1,\\0,&\text{otherwise},\end{cases}
\qquad \mu_n=\int_0^1 e^{-ns}k(s)\,ds\quad(n\geq1).
\]

Define whole entire functions, including their displayed finite heads, by

\[
\Phi(z)=\sum_{n\geq0}\frac{z^n}{(n!)^3},\quad
J(z)=\sum_{n\geq1}\frac{z^n}{n(n!)^3},\quad
E(z)=\sum_{n\geq1}\frac{\mu_nz^n}{(n!)^3},
\]
\[
A(z)=\Phi(\tau z)+E(-\tau z),\qquad W(z)=-dJ(\tau z).
\tag{1}
\]

The following assertions are proved in PROOF.md.

1. The kernel \(k\) is nonzero, nonnegative and \(C^\infty\), with all
   derivatives zero at both endpoints. It is not real analytic at zero.
   For every integer \(N\geq1\), \(\mu_n=O_N(n^{-N})\), whereas
   \[
   \mu_n\geq n^{-1/2}e^{-3\sqrt n-2}\quad(n\geq16),\qquad
   \lim_{n\to\infty}\mu_n^{1/n}=1.                       \tag{2}
   \]
   Thus the perturbation is smaller than every fixed inverse power but
   does not have any fixed exponential decay rate in degree.

2. Writing \(a_n=[z^n]A\), \(w_n=[z^n]W\), for all \(n\geq1\),
   \[
   a_n=\frac{\tau^n}{(n!)^3}(1+(-1)^n\mu_n)>0,\quad
   w_n=-\frac{d\tau^n}{n(n!)^3}<0.
   \]
   For every fixed \(N\geq1\),
   \[
   \frac{(n!)^3a_n}{\tau^n}=1+O_N(n^{-N}),\qquad
   \frac{w_n}{a_n}=-\frac dn+O_N(n^{-N}).               \tag{3}
   \]
   These are the same complete Poincare inverse-power expansions as for
   the unperturbed pair \((\Phi(\tau z),-dJ(\tau z))\). Every normalized
   inverse-power coefficient agrees; the sequences are not equal.
   Both \(A\) and \(W\) have exact order \(1/3\) and order-\(1/3\) type
   \(3\tau^{1/3}\). There is an entire factorial-cubed-class function
   \(V\) with nonnegative Taylor coefficients and \(V''=A\).

3. Nevertheless, on the whole positive real ray,
   \[
   A(-r)>0\ \text{eventually},\qquad
   \frac{|rW(-r)|}{A(-r)}\longrightarrow0.              \tag{4}
   \]
   More precisely, with \(s=(\tau r)^{1/3}\), for all sufficiently large
   \(r\),
   \[
   A(-r)\geq \tfrac12e^{-8}s^{-7/2}e^{3s-3\sqrt s},
   \]
   \[
   \frac{|rW(-r)|}{A(-r)}
     \leq C r s^{7/2}(1+\log r)e^{-3s/2+3\sqrt s}.
   \tag{5}
   \]
   In particular selecting any subset of large radii, including
   zero-avoiding good radii for \(W\), cannot reverse this limit.

4. The complete even functions
   \[
   M(w)=w e^{bw}W(-w)-w e^{-bw}W(w),\qquad
   R_{\rm test}(w)=e^{bw}A(-w)+e^{-bw}A(w)
   \]
   satisfy \(M\not\equiv0\), \(R_{\rm test}(r)>0\) eventually and
   \[
   |M(r)|/R_{\rm test}(r)\longrightarrow0.              \tag{6}
   \]
   Thus the counterexample retains both reflected terms; it is not a
   truncation or a finite-degree test.

5. The distinction from a Mellin kernel theorem is exact. The unsigned
   \(\mu_n\) has a genuine positive-interval \(C^\infty\), flat-kernel
   representation with exponentially small remainders at every fixed
   cutoff. The alternating sequence \(\rho_n=(-1)^n\mu_n\) instead is
   the moment of a negative interval. It has **no** representation
   \[
   \rho_n=P(n)+\int_0^T e^{-ns}K(s)\,ds+\epsilon_n,
   \qquad |\epsilon_n|\leq C e^{-Tn},                  \tag{7}
   \]
   for any \(T>0\), any polynomial \(P\), and any complex
   \(K\in L^1(0,T)\), even if only sufficiently large integer degrees
   are required. In particular the counterexample does not satisfy a
   positive-interval smooth or analytic Mellin representation hypothesis.

6. More specifically, none of \(\mu_n\), \(1+\rho_n\), or \(w_n/a_n\)
   belongs to the analytic-germ class defined in PROOF.md Section 7:
   one polynomial plus a single kernel holomorphic at zero, used at every
   sufficiently small fixed cutoff, with an exponentially small cutoff
   remainder. Finite-degree changes are allowed in that definition and
   do not change these exclusions. Formal all-orders expansion and an
   analytic Mellin germ are different assumptions.

All estimates concern fixed \(\tau,d,b\); constants may depend on them
and on the fixed asymptotic order. No uniformity as that order tends to
infinity is asserted. No theorem concerning the actual forced source is
refuted. A method for that source must establish additional structure
that excludes such beyond-all-orders oscillations, or control the signed
sum directly; checking arbitrarily many inverse-power coefficients alone
does not provide that structure.
