The evidence came from the **search-result text**, not a successful full-PDF open. My `web__run` call used:

- `site.math.stanford.edu trace theorem H2 normal derivative H1/2 Green formula H1 domain smooth`
- `site.math.uci.edu Sobolev trace theorem Green identity H2 H1 normal derivative`

It returned the author-hosted [*Topics in Spectral Geometry* PDF](https://michaellevitin.net/Book/TSG230529.pdf), with an extracted passage explicitly marked **printed page 40, Chapter 2**.

The returned passage contained:

- **Theorem 2.1.11, “The trace theorem.”** Hypotheses: \(\Omega\subset\mathbb R^d\) is bounded and has Lipschitz boundary. Conclusion: a bounded linear trace operator \(T:H^1(\Omega)\to H^{1/2}(\partial\Omega)\), agreeing with boundary restriction for functions continuous on the closure.
- **Lemma 2.1.13, “Green’s formula.”** Hypotheses: bounded Lipschitz domain, real \(u\in H^2(\Omega)\), real \(v\in H^1(\Omega)\). The displayed identity was
  \[
  -\int_\Omega\Delta u\,v\,dx
  =\int_\Omega\langle\nabla u,\nabla v\rangle\,dx
   -\int_{\partial\Omega}(\partial_nu)v\,ds.
  \]
  The same retrieved passage explicitly says the formula “remains valid for complex valued” functions after rewriting it in \(L^2\) inner-product notation. The normal is identified as outward.

**Inference, rather than a directly retrieved assertion:** On the proof’s smooth domain, applying the trace theorem to \(\partial_j u\in H^1\), then multiplying by smooth \(\nu_j\), gives \(\partial_\nu u\in H^{1/2}\). The retrieved lemma itself should not be cited as asserting this stronger normal-trace regularity on every Lipschitz domain.

I did not independently inspect the PDF page image or retrieve additional literature.