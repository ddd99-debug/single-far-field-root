# Airy determinant for two real families of shape rows

This chapter proves a finite but arbitrarily large rank estimate. The expansion parameter is formal. The next chapter derives the relevant expansion from the physical Dirichlet-to-Neumann operator with an actual remainder bound.

## 1. The formal series

For $y''=\tau y$ put $s=\sqrt{\tau}$. Write $\mathcal F=-y'/y$ (derivatives in $\tau$), with leading term $s$. Its series is the unique solution of
$$
    \mathcal F'=\mathcal F^2-\tau,\qquad
    \mathcal F(s)=s+\sum_{j\ge1}a_j s^{1-3j}.                       \tag{AR1}
$$
Indeed $a_1=1/4$, and
$$
         2a_j=\tfrac{4-3j}{2}\,a_{j-1}
                  -\sum_{i=1}^{j-1}a_i a_{j-i}\quad(j\ge2).
$$
The signs are $(-1)^{j-1}$, and $|a_j|\ge (3j-4)|a_{j-1}|/4$. In particular this is not a convergent Laurent series at infinity. Define $\mathcal F_\pm=\mathcal F(\pm s)$, both satisfying (AR1). Neither branch satisfies a nontrivial polynomial relation of degree at most two over $\mathbb C(\tau)$. For a quadratic this follows by extracting a square root of a rational function at infinity, whose Laurent expansion in $s$ converges by the binomial theorem. The linear case is immediate.

**Coefficient lemma.** For $q=0,1,2,\ldots$, form the square matrix with rows
$$
       \tau^l \mathcal F,\quad \tau^l\mathcal F',
                 \qquad 0\le l\le q,
$$
and columns the coefficients of powers of $s$ with exponents
$$
            1,3,\ldots,2q+1,\qquad -1,-2,\ldots,-q-1 .           \tag{AR2}
$$
The matrix is invertible. The same holds if the underlying equation is $c\mathcal F'=\mathcal F^2-\tau$ with any real $c\ne0$ and the branch leading in $s$. In fact the latter series has coefficients $a_j c^j$ and follows by the substitution $s\mapsto s/c^{1/3}$ and multiplication by $c^{1/3}$, using a real cube root. Either list changes only by nonzero row and column factors.

## 2. Proof by a polynomial determinant

Otherwise there exist polynomials $P,Q$, not both zero, of degrees at most $q$, and a polynomial $R$ of degree at most $q$ such that
$$
              P\mathcal F_\pm + Q\mathcal F_\pm' + R
                             = O(s^{-q-2}) .                     \tag{AR3}
$$
The nonnegative even powers can be removed by $R$. Changing $s$ to $-s$ preserves the estimate. If $Q=0$, the difference of the two equations gives $P=0$. So $Q\ne0$.

Take formal solutions $y_\pm$ with logarithmic derivatives $-\mathcal F_\pm$. Only the differentiation rule $y_\pm'=-\mathcal F_\pm y_\pm$ and the equation $y_\pm''=\tau y_\pm$ will be needed. Consider
$$
       \mathcal B[y]= Q(y')^2-P y y'+(R-\tau Q)y^2 .
$$
Write $\mathcal B,\mathcal B',\mathcal B''$ as three rows of coefficients in $y^2,yy',(y')^2$ using $y''=\tau y$. Their determinant $\Delta(\tau)$ is a polynomial. Evaluate these three forms on the two squares and their polarized mixed product, dividing each column by the product $y_i y_j$ in it. The resulting determinant is $\Delta$ times a nonzero constant times $(\mathcal F_+-\mathcal F_-)^3$, by the change of basis on symmetric squares.

The first entries of the two pure columns are the quantities in (AR3), nonzero as formal Laurent series by (AR1) and the quadratic observation above. The mixed entry is
$$
    Q\mathcal F_+\mathcal F_- + P(\mathcal F_++\mathcal F_-)/2
                                          +R-\tau Q .
$$
Subtract from it the average of the two pure entries to get $-Q(\mathcal F_+-\mathcal F_-)^2/2$. Thus it is nonzero too, of order at most $s^{2q+2}$. In the evaluated column $(i,j)$ each downward step applies
$$
                       \partial_\tau-\mathcal F_i-\mathcal F_j ,
$$
giving at worst one additional positive power of $s$. The determinant is $O(s^{-2q-4+2q+2+3})=O(s)$, whence $\Delta=O(s^{-2})$ and $\Delta\equiv0$.

On the other hand divide the columns by their respective first entries, and the last two rows respectively by $s,s^2$. The resulting leading constants are the Vandermonde columns $(1,z,z^2)^t$, $z=-2,2,0$. Indeed differentiation of a Laurent series reduces its exponent by at least two, and $\mathcal F_++\mathcal F_-=O(s^{-2})$. This determinant is nonzero, a contradiction. This proves the lemma. No asymptotic convergence of the Airy expansion is being used.
