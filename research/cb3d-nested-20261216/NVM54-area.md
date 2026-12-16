# NVM54-03. An interior transfer of both true profile energies to strictly deeper layers

Use NVM54-02 in the two-step case. In particular, all good histories have $s_j/S\le \epsilon(h)\to0$ for $j=0,1$, and there is a common intrinsic determination $G=(G_1,G_2)$ as in NGF51-01. Denote the last physical position by $c=\psi(Y)$, and put
\[
             D(Y)^2=|\psi'(Y)|^2+\sum_{\ell=1}^2
                    |\partial_Y(G_\ell(\psi(Y)))|^2.
\]
For a sufficiently small $h$, on the good output sets $\mathcal G_h$ of NVM54-02,
\[
          \int_{\mathcal G_h}D^2\,dA_Y
           \ \le\ C\epsilon(h)
               \int_{0<s_X<2h\epsilon(h)}|\psi'(X)|^2\,dA_X .        \tag{1}
\]
This remains true for the union of the good sets in all *disjoint dyadic* slabs $h'\le h$, on making $\epsilon(h)$ nondecreasing in $h$. There is no summation of a tail-area remainder on the right.

In fact one has, for every fixed $0<p\le2$ and $0<h_1\le h$ in the dyadic family,
\[
 \int_{\bigcup_{h_1\le h'\le h}\mathcal G_{h'}}D^p\,\frac{dA_Y}{S}
 \ \le\ C_p\sum_{j=0,1}\int
      \sum_{\text{retained suffixes from }X_j=X}
        \left(\frac{s_X}{S}\right)^p
              \rho_j^{\,2-p}|\psi'(X)|^p\,\frac{dA_X}{s_X},          \tag{2}
\]
where $\rho_j=(s_X/S)|\partial_X Y|$ uses the actual geometric suffix and the output area restriction is included in retention. The inner sum has at most $d^{2-j}$ terms. Here $\rho_j\le C$ by the forward relative-disk estimates, retained as current conditions using NPR47-08 §1 and N394. These estimates also follow for separated siblings from Cauchy's estimates for the bounded active monic coefficients and Schwarz–Pick on the resulting small relative disks. The use of disk rather than log-angle derivatives changes the bound only by a bounded factor. Formula (1) does not need this upper derivative bound.

## Proof

Set $\Theta=(\partial_Y(G(\psi(Y))),\psi'(Y))$. By the exact differentiated pressure identity NGF51-01 (1), taking determinant against the marked column gives
\[
           |R_P\Theta|\le C\sum_{j=0,1}|\psi'(X_j)\partial_Y X_j|.
\]
Only **regular** coefficients have been bounded, not the intrinsic derivative of $G$. By NVM54-02 (4) and the fixed upper bound for the rows,
\[
          D^p\le C_p\sum_{P\in\mathcal P(Y)} \frac{V(P)}{2S}
              \sum_{j=0,1}|\psi'(X_j)\partial_Y X_j|^p.            \tag{3}
\]
Indeed $|R\Theta|^2\le C^{2-p}D^{2-p}|R\Theta|^p$, and one divides by $D^{2-p}$, which is positive by univalence. For each $j$ group together every history having the same geometric suffix from $X_j$ to $Y$. The derivative on the right is constant in such a group, and by NVM54-02 (1) the total weight of each group is at most $C s_j/S$. This step would not follow from a separate per-history weight bound.

For $p=2$ integrate with respect to area and change variables by the ordinary suffix charts using $|\partial_Y X_j|^2dA_Y=dA_{X_j}$. Each $X_j$ occurs at most $d^{2-j}$ times, even across the union of good sets, since each forward geometric choice fixes its $Y$ once and for all. All terms have $s_j/S\le\epsilon(h)$ and $s_j\le 2 h\epsilon(h)$. This proves (1). For (2) use
\[
   \frac{s_j}{S}\frac{|\partial_Y X_j|^p}{S}dA_Y
       =\left(\frac{s_j}{S}\right)^p\rho_j^{2-p}
           \frac{dA_{X_j}}{s_j}.
\]
The ordinary countable change of variables ignores only a null set of critical projections. These arguments use the finite forward degree and both actual pressure entries, not a finite inverse degree, smoothness of the omitted continuum or coincidence of the later stopping times.

## Consequence and gap

Writing $A_\psi(t)=\int_{0<s_X<t}|\psi'(X)|^2dA_X$, (1) yields
\[
       \int_{\cup_{h'\le h}\mathcal G_{h'}}|\psi'(Y)|^2dA_Y
                     =o(A_\psi(2h)).
\]
The left therefore carries a vanishing fraction of physical area even though it has a fixed positive lower fraction of angular area on every small slab. This is a genuine concentration requirement. A positive angular set alone need not carry a positive fraction of physical area, so one cannot divide out the right-hand integral. The result concerns the first-loss scenario in the two-step case and does not independently yield the full physical contradiction.