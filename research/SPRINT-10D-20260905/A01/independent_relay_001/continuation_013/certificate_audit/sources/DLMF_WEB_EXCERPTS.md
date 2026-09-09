# DLMF web-text retrieval evidence

Source: https://dlmf.nist.gov/10.49 . Read on 2026-09-09 using web open; this is a tool-returned text excerpt, not downloaded original HTML. Direct urllib retrieval of HTML and TeX returned 403; that failure is separately retained in SOURCE_MANIFEST.json.

The relevant returned equation lines establish the finite outgoing spherical Hankel formula and the positive square coefficients. Real positive radius is the specialization used in the audit; in that case j and y are real, so j²+y² equals |h^(1)|².

```text
L116: 10.49.6  |  | {𝗁}_{n}^{(1)}\left(z\right)  | ={\mathrm{e}}^{\mathrm{i}z}{\displaystyle \sum _{k=0}^{n}}{\mathrm{i}}^{k-n-1}{\displaystyle \frac{{a}_{k}(n+\frac{1}{2})}{{z}^{k+1}}},  |
L307: 10.49.17  |  | {s}_{k}(n+\frac{1}{2})=\frac{(2k)!(n+k)!}{{2}^{2k}{(k!)}^{2}(n-k)!},  |
L308: k=0,1,\mathrm{\dots },n.
L323: 10.49.18  |  | {𝗃}_{n}^{2}\left(z\right)+{𝗒}_{n}^{2}\left(z\right)=\sum _{k=0}^{n}\frac{{s}_{k}(n+\frac{1}{2})}{{z}^{2k+2}}.  |
L381: cite218†© 2010–2026 NIST / cite219†Disclaimer / cite220†Feedback ; Version 1.2.7; Release date 2026-06-15.
```
