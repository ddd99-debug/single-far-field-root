# Primary-source check for convex H² regularity

Source downloaded and relevant proof read: Fu Chang Gao and Ming Jun Lai, *A New H² Regularity Condition of the Solution to Dirichlet Problem of the Poisson Equation and Its Applications*, DOI 10.1007/s10114-019-8015-3, PMCID PMC7888265, https://pmc.ncbi.nlm.nih.gov/articles/PMC7888265/ . Local HTML and extracted text are under `literature/`.

The proof of Theorem 2.7 states that zero-extending the Dirichlet solutions from its interior approximants preserves H² on the larger domain. That step is not valid in general. For an exact countertest, u(x)=1−|x|² on B1 has zero value trace and belongs to H²(B1), but its zero extension to B2 has a nonzero surface-delta term in its distributional Laplacian because ∂νu=−2 on ∂B1. Therefore its zero extension is not H²(B2).

This flags a false proof implication, not a refutation of convex H² regularity. No theorem from this paper is imported into the C088 review. The frozen GEOMETRY/R2 proof avoids the problem by taking smooth outer approximants, using global zero extension only in H¹, and restricting the H² bounds to the fixed inner H. That carrying argument was independently checked.

Native theorem searches for the relevant monotonicity and regularity claims returned mismatched results; their raw outputs are saved in canonical memory. The searches provide no evidence against the actual claims.
