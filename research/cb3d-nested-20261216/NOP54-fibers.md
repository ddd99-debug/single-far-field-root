# NOP54-2. All compensated fiber moments and their mixed angular reciprocity

Keep NOP54-1 and now use N444. For each fixed positive integer $n$ set
\[
             D_n(z)=z^{-n}-\bar z^n,\qquad
             \Delta_n(\xi)=1_M(\xi)D_n(b(\xi)).
\]
Then for area-a.e. $x$,
\[
   \sum_{X=x}D_n(Y)
        = P_x[\Delta_n] -2n\int_M\bar\xi^{\,n}G(x,b(\xi))\,d\ell,
                                                                    \tag{1}
\]
with all through and inactive fibers counted. This extends the boundary term in NLG49-2 to the whole disk by a specified interior correction. For $j,n>0$ it gives
\[
 \begin{split}
   \int \Delta_n\,d\ell
        &= 2n\int_M \bar\xi^{\,n} t(b)\,d\ell,\\
   j\int \bar\xi^{\,j}\Delta_n\,d\ell
        &= n\int \bar\xi^{\,n}\Delta_j\,d\ell,\\
   j\int \xi^{j}\Delta_n\,d\ell
        &= n\int \bar\xi^{\,n}\overline{\Delta_j}\,d\ell .          \tag{2}
 \end{split}
\]
Thus two different Fourier orders can be interchanged, also with the conjugated orientation. All integrals are ordinary ones, without an Abel interpretation. An immediate consequence is the bilinear identity for all analytic polynomials $P,Q$,
\[
 \int_M \bar\xi Q'(\bar\xi)
       [P(1/b)-P(\bar b)]\,d\ell
       =\int_M \bar\xi P'(\bar\xi)
       [Q(1/b)-Q(\bar b)]\,d\ell ,                                 \tag{3}
\]
and a Hermitian counterpart from the third line.

## 1. Flatness and expansions

For each $j$ the height sum of NLG49-1 over $|X|<r$ is uniformly $O_j(r^j)$ as $r\downarrow0$. This follows from its supremum bound and $\log_+(2r/|b|)\le (2r/|b|)^j/j$ with N444. In particular **all** the corresponding $Y$ have modulus tending uniformly to one. For every compact disk subset $K$,
\[
                \sup_{y\in K}F(x,y)=O_{K,j}(|x|^j)                 \tag{4}
\]
for small $|x|$. Indeed $G(y,Y)\le C_K t(Y)$ near the circle. Also for fixed $n$,
\[
                      \sum_{X=x}|D_n(Y)|=O_{j,n}(|x|^j)            \tag{5}
\]
as then $|D_n(Y)|=2\sinh(nt(Y))\le C_n t(Y)$.

At any fixed ordinary $x$ the fiber $Y$ is bounded away from zero by the compact-fiber estimate of NNT42-1 and exchange. Its height sum is finite by NLG49-1. For $|y|$ sufficiently small this gives absolutely and locally uniformly
\[
       F(x,y)=\sum_{X=x}t(Y)+\Re\sum_{n\ge1}
                                      \frac{y^n}{n}\sum_{X=x}D_n(Y). \tag{6}
\]
For instance, if $|Y|\ge r_0$ then $|D_n(Y)|\le 2n t(Y) r_0^{-n}$. The expansion follows by ordinary logarithms of the moduli. There is no uniform $r_0$ required at all $x$.

The integrals over $b$ in (1) of NOP54-1 need not have such a positive convergence radius. Use just one circular coefficient at a time. For $r=|y|$,
\[
 \int_{\mathbb T}\bar\omega^n G(r\omega,b)\,d\ell(\omega)
     =\frac{r^n}{2n}
        \left[\frac{\bar b^n}{\max(r,|b|)^{2n}}-\bar b^n\right].
                                                                    \tag{7}
\]
This follows separately from the inner and outer logarithmic expansions, or by taking the integrable logarithmic boundary singularity at equality. The bracket is bounded by $|b|^{-n}+1$ for all $r$. Hence the coefficient divided by $r^n$ can be integrated against any bounded measurable angular weight of the input and has limit the corresponding integral of $\Delta_n/(2n)$. No interchange of an infinite series with the mark integral was made.

## 2. Extracting the moments

Take the $\bar\omega^n$ coefficient in (1) of NOP54-1 with $y=r\omega$ and fixed $x$. Such a choice works for a.e. $x$ and a.e. sufficiently small $r$. Use (6) for $F(x,y)$, (4) for $F(y,x)$, (7) for the term with $G(y,b)$ and the Poisson coefficient $r^n\bar\xi^n$ for the remaining kernel. The integral of $G(x,b)$ is finite a.e., by the one-point identity or local integration. Dividing by $r^n/(2n)$ and passing to zero proves (1).

Next take the mean and the two $j$th coefficients in (1) itself on $x=r\omega$. By (5) the whole left side is negligible to any order. The mean of the Green potential tends to $t(b)$ after integration, by $\min(t(b),-\log r)\le t(b)$. For order $j$ divide by $r^j$ and use (7) once with the positive and once with the negative frequency. This gives all of (2). The consequences (3) and its conjugated version use only finite sums.

## 3. What this determines

The entire angular data $\Delta_n$ and their Green source corrections determine the full fiber as a locally finite multiset, area-a.e. Indeed (6) and NLG49-1 give $F(x,\cdot)$ on an open disk about zero. Its continuation as a harmonic function on the disk off the fiber is unique, since a locally finite point set does not disconnect the disk. The logarithmic poles and strengths recover exactly each interior output and its normalization multiplicity. Local finiteness for fixed $x$ follows from closedness of the analytic zero relation, nonconstant projections and the compact-fiber bound away from the pole. Consequently if two such analytic correspondences in the same disk chart have the same measured ordinary response, their supports agree everywhere in the open product by persistence of local fibers.

Neither this uniqueness nor the moments by themselves contradict an ordinary response. They are compatible with geometric analytic correspondences having actual interior output boundary values. Any physical exclusion must still use the two genuine fields on those recovered fibers.
