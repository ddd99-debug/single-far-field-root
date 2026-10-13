# F2 continuation02 — author self-audit

This is author review, not independent or native acceptance. Principal
body is PROOF.md C2.1--C2.42. No old body was changed.

1. Full correction: E_k receives b on the ENTIRE original wall. W-I is
   outgoing, so uniqueness gives W-E_k b=I-E_k I. This does not declare
   W outgoing and uses no global rotation invariance of the obstacle.
2. Normals: nu points from material into fluid; the inner normal of the
   truncated fluid is -nu. Thus Q=-Re<b,Lambda b> and real Green gives
   Q=a_0(h,h)-k^2||h||^2 with the stated signs.
3. Complete Cauchy pair: C2.4 was checked from the normal-normal PDE and
   mixed Hessian; the grad(a) term is retained in B. C2.5 keeps every
   wall load and normal derivative. C2.6 keeps all incident derivatives.
4. Infinity: K is tangential and skew-adjoint on each centered sphere.
   Move it before taking limits; no growing derivative of p is dropped.
   C2.10 has -i beta< A,H >. Taking its real part yields exactly the
   minus-beta Im< H,J > sign in C2.11. R^*R in C2.8 includes complex
   zeta's odd term and all fourth-order terms.
5. Sphere input: the external paper uses -Delta+s^2 and partial_r+s;
   s=-ik, dimension 3, gives our outgoing sign. Only the auxiliary sphere
   has -Re Lambda>=1/L. The original obstacle DtN is never called positive.
6. Real form: a_0 is coercive by the sphere trace plus gradient. The
   compact positive solution operator, not a Helmholtz inverse, constructs
   lambda_l and their complete multiplicities. Omega includes ALL own
   fluid inside the sphere, including hidden-fluid parts.
7. Spectral splitting: negative lambda_l-k^2 terms remain in Q_-.
   Zero eigenvalues of a_k stay in h_bad, G_bad, and C2.26. No zero
   denominator is inverted; these are auxiliary eigenvalues and do not
   exclude original filled-domain resonances or later X kernels.
8. Crucial injectivity: on the finite bad block the interior PDE removes
   only lambda<k^2 coefficients for a vector actually in ker Tcal. The
   remaining lambda=k^2 combination has J_(S,k) trace zero; strict sphere
   radiation plus Cauchy continuation makes that combination zero. This
   proves positivity of G_bad; it does not remove bad modes from h itself.
9. Quantitative step: ||Tcal||<=1+k^2/lambda_1+kL. The finite singular
   value sigma_k yields ||h_bad||<=M_k/sigma_k ||h_+||. Hence C2.25 is
   a full trace lower bound for Q+Q_-, with no uniform constant claimed.
10. Finite elimination: in the a_0-normalized basis, G_bad a=-d, and
    negative work is a^*D_bad a. Thus C2.39 has the correct two inverses;
    zero modes stay in the Gram matrix even when their work weight is zero.
11. Local reuse: the old finite load was rederived from the actual
    f_theta and f_thetatheta terms. Four frequencies are distinct because
    m>r. The exact Gram complement, rather than an unbounded-zeta error
    estimate, proves the patch infimum and both carriers are retained.
12. Physical consumer: correction cancels the Dirichlet defect in T,
    but C2.36 proves its whole positive spectral cost remains. Net work
    can still lose it through the explicit negative matrix. Corrected
    fields do not retain the original common far field (C2.31).
13. Sign attempt: C2.27 does not establish a factor below one. C2.41
    is unpaid, and net positivity alone would not contradict the full
    original source. First-wall mismatch supplies no missing upper bound.

First unpaid implication and concrete unused input are printed verbatim
in FRONTIER and STATUS. No normal cutoff test was repeated. No computation,
physical counterpair/donor/root search, descendants, fact submission,
pending-packet review, worker-local memory or external publication occurred.
