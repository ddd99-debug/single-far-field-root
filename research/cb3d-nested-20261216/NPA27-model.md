# NPA27. The two-wall analytic model fails a whole-fiber consequence of the equation

The rectangle in the final section of NPA27-scale has a one-sided version. Assume $b$ is a radial contact satisfying N183's good final arc, with no assumption about a high label. Every marked neighbor with $|y|\le R_n/2$ then satisfies
\[
                         g(y)\le 2 n^{-1/160}.                       \tag{1}
\]
Indeed the proof in that section assumes a modulus bound only for the one neighbor tested. Its initial arc begins at $|T|=R_n$, so the same proof works up to $R_n/2$. If $g(y)$ were larger, its terminal inverse radius would be $\le1-n^{-1/160}$ and all portions of that arc would be early. The good angle at $b$ suffices simultaneously for every such comparison. In particular $|y|\le(1+O(n^{-1/160}))\ell$. The statement works for the fixed short test $R_n=2$ and includes the exchanged radial marks. It is not necessary to know how a given low label is reached from the original real wall.

Consider both $p$ in NMA26-model. Over **most** high-side contacts that analytic example has an additional root tending to zero much more slowly than $\ell$. We prove this without any physical approximation. Write $w=1/b$, $v=1/y$, $L=\log n$. The model equation is
\[
  Q(w,v)^2-c^2wv=0,\qquad
  Q(w,v)=e^{(w+v)/2}
       +\lambda(e^{\beta w}-1)^2(e^{\beta v}-1)^2.
\]
Fix $C>2$. On the high-side contact event with
\[
              \Re w\le -L/2,\qquad L/2\le |w|\le C L
\]
we find another root with
\[
               |v|\sim (4\beta)^{-1}\log L,\qquad
               |y|\sim 4\beta/\log L .                               \tag{2}
\]
All estimates are uniform at fixed $C$. Put $\zeta=\log |w|$ and
\[
 v_0=\frac{\zeta+\log\zeta+
               \log(c^2/(4\beta\lambda^2))+i\arg w}{4\beta}
\]
using any principal value of the argument. For $v=v_0+u$ and $|u|\le r$ with a small fixed $r$, one has
\[
 \frac{Q(w,v)^2-c^2 wv}{c^2 w\,\zeta/(4\beta)}
                       =e^{4\beta u}-1+o(1).
\]
Indeed $e^{\beta w}=o(1)$, $|e^{-\beta v}|=o(1)$, $e^{(w+v)/2}=o(1)$, and $\lambda^2e^{4\beta v_0}=c^2 w\zeta/(4\beta)$. The other term uses $4\beta v/\zeta=1+o(1)$. Rouché's theorem on a fixed circle isolating the simple zero of the limit gives a simple zero in this disk. At that zero $Q\ne0$ and $s=c/Q$ gives exactly the required radial mark. This proves (2).

By the strip-exit coupling in NMA26-model the indicated event carries a positive fraction of harmonic measure for large fixed $C$, approaching $1/(1+p)$ in the successive limits $n\to\infty$ and $C\to\infty$. On it $|y|\to0$ but $|y|/\ell\to\infty$, since $\ell\asymp1/\log n$. Hence (1) is violated on a positive fraction of contacts, even though this extra label is absent from every fixed punctured annulus in the limit. Deleting the exceptional angles of N183 cannot fix the failure. The analytic countertest in NMA26 remains valid for the narrower assertions it addressed. This argument explains precisely why it does not implement the physical simultaneous equations of the prescribed plane. It does not prove that every possible symmetric two-wall analytic divisor necessarily creates such a label.
