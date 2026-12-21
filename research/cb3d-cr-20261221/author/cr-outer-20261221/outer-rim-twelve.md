# Uniform small-frequency construction through grade twelve

## M1. The additional uniform scalar at grade ten

We prove that the solution method of J can be started with all grades through twelve, on the same true fields. By L6 there is one potentially nonuniform scalar here, the compatibility of $T_{14}$ at grade ten. We first give a uniform substitute for (L.14). The data for the pivot calculation are
$$
           b=0,\qquad c=1+i u,\quad u=\cos\theta,\quad \omega=u',
$$
with the constant seventh and ninth graph coefficients of J1 and zero eighth coefficient. The scaled notation of the trace calculation gives $H_7=119/2880,\ H_9=127/69120$ since $H_j=(\sqrt2)^{j-1}h_j$. At this reference the part of $128 T_{14}$ due to a change $V$ of the center coefficient at grade six, the earlier grade-two data held fixed, is
$$
                 \frac{64}{9009}V+\frac{244}{45045}V''
                                           -\frac4{1287}V^{(4)}.   \tag{M.1}
$$
Here is a finite recurrence for the constants, implemented with exact fractions in [outer-rim-fourteen.py](outer-rim-fourteen.py). Write $X=\partial_\theta^2$, $a_{rj}$ for the polynomial in $X+1/4$ multiplying $t^{r-j}x^j$ for the variation at center degree six. For total degrees $r=6,\ldots,14$ start the $j=0$ entry at zero and use
$$
  j(j-1)a_{rj}=-(r-j+2)(r-j+1)a_{r,j-2}
       -(X+1/4)\sum_{q=0}^{r-j}(-1)^q(q+1)a_{r-2-q,j-2}
$$
for positive even $j\le r$, with missing entries zero. Substitute $t=y+H(y),x=y-H(y)$ with $y=u_{\rm graph}/\sqrt2$ and the coefficients above together with $H_3=1/2,H_4=-1/48$, other required coefficients zero. At each $r<14$ subtract the resulting trace coefficient of order $r$ divided by $\Re(1+i)^r$ times the homogeneous harmonic $\Re(t+ix)^r$ when the denominator is nonzero. At the resonances use the center values one at six and zero at ten. Both intervening resonant traces vanish, and the degree fourteen result is (M.1). Higher wall jets above degree nine cannot contribute here. At $b=0$ there is no contribution from changing the actual tenth free amplitude by (K.2), and a change of $e_E$ alone at grade six changes this $V$ by its negative.

Take the homogeneous direction (L.9) at $m=8$, so $D$ must satisfy both
$$
            \ell_{2/3}(M_5^{8,\perp}(D))=0,\qquad
            \ell_1(M_2^{6,\perp}(D))=0 .                           \tag{M.2}
$$
Solve (L.11) with zero right side. The compensation of $T_{10}$ is zero at $b=0$ by (K.2); for small positive $b$ it is $O(b^2)$ for bounded data. The earlier changes in $c,d$ vanish. This direction leaves free the issue of the grade-ten **difference**, which can always be compensated by (L.12)–(L.13) with $V=0$ without changing the grade-six value or the lower jets. At $b=0$ that compensation has zero effect on $T_{14}$. The following calculation proves that the direction of (M.2) can change its transverse period.

Let $a=\sqrt2/20$. By (L.3)–(L.4), the $Y$ in (L.9) obeys
$$
      Y'-\tfrac23\cot\theta\,Y
          =-2a\left(D'''+\tfrac23\cot\theta\,D''+
                                                A D'+B D\right), \tag{M.3}
$$
where $A$ is smooth bounded and $B=O(1/x)$ at an endpoint of distance $x$, smooth in the interior with a smooth numerator divided by $\sin\theta$. The leading coefficient follows from $4\cdot2^{-5/2}a_8\cdot7/8=-2a$. By (L.10), apart from the common nonzero scalar $-12/(3\pi)$, the variation of $e_E$ is
$$
              F+i\big(uF+2a\omega D'-\tfrac23 a\omega'D\big),
                      \qquad F=Y+aD''+a_0D,                       \tag{M.4}
$$
where $a_0$ is a real constant.

For compactly supported $D$ satisfying (M.2) inside a short interval near $\theta=0$, the solution $Y$ in (M.3) is supported inside the same interval since the regular homogeneous solutions at the endpoints are zero. The transverse period at exponent $10/6$ is, up to a nonzero factor,
$$
   \int \sin^{-h}\theta\,\left\{
         [L,u]F+L(2a\omega D'-\tfrac23a\omega'D)\right\}d\theta ,
       \quad h=8/3,\quad L=\partial_\theta^4+\alpha\partial_\theta^2+\beta ,
                                                                    \tag{M.5}
$$
where the constants in $L$ come from making (M.1) monic. We show (M.5) does not vanish identically subject to (M.2).

Rescale $\theta=\xi t$ with $1<t<2$ and small $\xi>0$, and use $D(\theta)=d(t)$ with $d$ in a fixed finite-dimensional smooth compactly supported space. The rescaled two tests (M.2), after multiplication by $\xi^{11/3-1}$ and $\xi^{2-1}$, respectively, converge to nonzero multiples of the integrals of $d$ against $t^{-11/3},t^{-2}$ by (L.6), (L.8). For a family in their common kernel with $d$ converging to $d_0$, the functions $\xi^2 Y(\xi t)$ converge smoothly on this interval to the solution $Y_0$ with zero initial data of
$$
        Y_0'-\tfrac23 t^{-1}Y_0
                              =-2a\left(d_0'''+\tfrac23 t^{-1}d_0''\right).
$$
This follows directly from (M.3) and the scaled lower bounds there. The solutions vanish off a common compact subinterval. The rescaled period (M.5) multiplied by $\xi^{h+3}$ tends to
$$
            \frac{358}{27}\,a\,h(h+1)(h+2)(h+3)
                                  \int t^{-h-4}d_0(t)\,dt .        \tag{M.6}
$$
For verification, the principal commutator is $-4t\partial_t^3-6\partial_t^2$, whose adjoint on $t^{-h}$ gives $-(4h+2)h(h+1)t^{-h-2}$. Multiplying the $Y_0$ equation by $t^{-h-1}$ and integrating by parts yields
$$
 \int t^{-h-2}Y_0=-2a\frac{h+1+2/3}{h+1-2/3}(h+2)(h+3)
                                                    \int t^{-h-4}d_0 .
$$
Adding $a d_0''$ leaves the factor $-17a/9$ times $(h+2)(h+3)$ in this integral. The other term in (M.5) uses $\partial_t^4 t^{-h}$ against $-2at d_0'+(2/3)a d_0$. The remaining factor is therefore $(4h+2)17/9-2(h+3)+2/3=358/27$, proving (M.6).

The three functions $t^{-11/3},t^{-2},t^{-h-4}$ are independent on $(1,2)$. Choose three smooth compactly supported tests dual to them. Keep the third with coefficient one and adjust the first two to satisfy the two actual conditions (M.2) after rescaling. The two coefficients converge to zero, and (M.6) is nonzero in the limit. Fix such a positive $\xi$. Approximate these three angular inputs by even trigonometric polynomials after even extension, re-solving the two linear conditions with the same normalization. Continuity in fixed finite norms of the tests and of the solution in L3 keeps the desired last scalar nonzero. This gives a fixed finite-dimensional choice, adjustable at the nearby current $c$.

We have obtained a direction preserving all principal rows through eight which, after restoring $R_{10}$, supplies the scalar for $T_{14}$ uniformly near this reference. At nearby data, use (M.2) with current coefficients, perform all compensations including (K.3) at $k=6$ and the new $R_{10}$ response, then compute the resulting $T_{14}$ derivative by K3. The changes in the two low jets are $O(b^2)$, and changes in $y_{10}^E$ carry the factor $\beta_{10}$, again $O(b^2)$. All unused higher data may lie in a bounded set. Thus the pivot remains uniformly nonzero for sufficiently small positive $b$ with the low data sufficiently close. Choose the scalar in this direction and the direct eleventh and thirteenth jets for $T_{14}$, now without any inverse small-frequency loss. This is the only change needed to L6 through grade twelve.

## M2. More rotational controls at the initial finite scales

Use the comparison problems of J2 on the $b=0$ limiting shapes. Both centered kernel and static exterior factors are always divided by their own leading coefficient for each meridian order $i=0,1$. For the exterior take the constant and transverse dipole factors. The quantities $y_l$ are now ratios in each sector. The two values of the static scalar potential on the seam are $L_i=1/4-i^2$. The fixed small cell scale is as in B3.

Add a new rotational annulus at a still smaller scale $\sigma$ for each $m=8,10,12$, with real scalar controls $X,Y$ specific to the grade. For $m=8,12$ use
$$
       U_m=X,\quad U_{m-2}=Y,\quad P_{m-2}=Y/2,\quad P_m=0,
                                                                    \tag{M.7}
$$
and for $m=10$ use $P_m=X,\ P_{m-2}=Y,\ U_m=U_{m-2}=0$. Here use just dual profiles for $s^{-m},s^{2-m}$ as in J2, scaled as in H2. No other moment cancellation is needed. In particular the size of this graph change is $O(\sigma^{m-3})$ in the zeroth norm for bounded controls. The lower free data through grade $m-4$ change by $o(1)$ as $\sigma\downarrow0$. At grade $m-2$ the two individual changes are both $-4Y/\pi+o(1)$ for $m=8,12$, and the chamber change is $o(1)$ for $m=10$. The exterior vanishes at that latter grade. At the new grade put $a_m^*=(m-4)/(12(m-1))$. Then
$$
  \begin{split}
    \Delta D_{m,i}
       &=-\tfrac8\pi\big(X-a_m^*L_iY+d_iY\big)+o(1),
                                                    &&m=8,12,\\
    \Delta R_{m,i}
       &=\tfrac{16}\pi\big(X-a_m^*L_iY\big)+o(1),
                                                    &&m=10 .
 \end{split}                                                       \tag{M.8}
$$
Here $d_i$ is the prior fourth chamber ratio. These estimates are uniform for the compact previously chosen controls and scales, also as the width $\ell$ of the future passage decreases.

To justify (M.8), the proof of J2 applies on the new fixed vertex patch remaining after all previous changes, with the growth estimate for Taylor coefficients of degree $l$ in the graph amplitude of index $j\ge1$ now given by
$$
                  C\sigma^{2-l}(C'\sigma^{m-4})^j
                                      (1+|\log\sigma|)^k .
$$
This follows by the same energy inverse, with complex disk of radius $c\sigma^{4-m}$ and the scaled extraction (P.7) retaining possible logs. Subsequent normalized exterior ratios remain bounded before each new pulse. For each fixed set of earlier scales the local positivity and collar bounds of J2 or F4 apply on a smaller sector independently of $\ell$, and the fixed cell kernel estimates of B3 are unchanged. Terms of second order and higher at the new grade are $O(\sigma^{m-6}(1+|\log\sigma|)^k)=o(1)$. All lower changes through $m-4$ vanish by the same bounds. At $m-2$ only the leading test densities matter, giving the two changes just stated. At $m$ the cylinder cross pairing with those changes vanishes as in L1, and only the leading and relative-second densities matter. The remaining terms on the annulus cost $O(\sigma(1+|\log\sigma|)^k)$ and the bulk tends to zero by the energy estimate. Use (L.2)–(L.3) on each fixed sector with $c=1$ after angular separation. The scalar value of $M_2(Y)$ is $m(4-m)L_iY/(6(m-1))$. At $d_i\ne0$ the additional relative-second densities on the two chamber sides are $4m d_i$ and $-4m\tau_m d_i$ by (G.8). These cancel for the equal displacements at $m=10$ and give $-4m d_iY$ in the response multiplied by $m\pi/2$ for $m=8,12$. This proves (M.8) even before the lower controls are balanced. Renormalization by the slightly changed leading coefficients affects only the vanishing errors. The comparison involves real sectors only at this preliminary step and never replaces the incident wave.

To accommodate $T_{14}$ also add direct rotational jets of orders eleven and thirteen with a common small radial cutoff as in J3, after the annulus at $m=10$ and before the one at $m=12$. For bounded jet controls $f,g$, the effects on all ratios through degree ten tend to zero with the cutoff width. This follows from E in the $C_u^{10}$ version for extraction through degree ten, with fixed meridian sectors and the local energy estimates of J2. At frozen normalized input data the direct changes of the two static rows at fourteen are
$$
                             -\tfrac5{39}L_i f+2g
$$
by (K.3) with $l=10$. This matrix is invertible. On the actual static shaped exteriors one must include their change of the lower data as well, which is $o(1)$ by the preceding cutoff estimate. At $b=0$ the tenth exterior free value does not enter by (K.2).

We make precise the joint selection in the enlarged product of parameter balls. Preserve the divided fourth rows of B and the sixth comparison of J3. For grades eight and twelve use the centered comparison rows
$$
                         D_{m,i}+\tfrac8\pi\,d_iY_m
$$
with $d_i$ evaluated on the final shape, $Y_m$ the parameter at that grade. This operation eliminates the bounded $d_iY_m$ contamination of (M.8) and does not change the requested simultaneous zeros. Include the two comparison differences at grade ten and the two static test values at fourteen. At this point all comparisons are made on the static exterior and the centered kernels of the unopened cell. Use the following order of choices.

* First fix the control balls and scales through J3 except for $\ell,b,\eta$, retaining strict margins in the Brouwer self-map conditions there, with enough margin for further small errors. The static tenth test is identically zero in these two sectors by J1 and the seventh and ninth jets.
* For each of grades eight and ten in order, use the respective matrix in (M.8) after the fourth-row elimination. It is invertible since $a_m^*\ne0$ and $L_0\ne L_1$ in the scalar notation of this section. All earlier parameters lie in compact sets and the new unperturbed comparison rows are uniformly bounded. Thus choose a large ball for the new pair to contain the negatives of the inverse matrix times those unperturbed values plus a fixed bounded error, strictly inside. Then choose the new scale so small that (M.8) gives that margin and the previous rows keep their self-map margins. At grade eight the change of both sixth ratios is the same up to $o(1)$, so their difference remains within its margin.
* Use the direct pair for fourteen by the same ball and small-width choice. Now choose the last pair and annular scale at twelve. The grade-ten difference is unchanged up to $o(1)$, and the static test at fourteen changes by $o(1)$ because it is independent of the tenth free value. The lower margins persist. With only finitely many choices the allotted errors may always be taken less than half of the currently remaining margins at each choice.

All unperturbed bounds invoked in these choices are uniform before fixing $\ell$ by the argument after (M.8), using successively smaller unchanged sectors. The graph sectors preserve ordering because each change has arbitrarily small first derivative and vanishes at the vertex. Finally fix $\ell>0$ sufficiently small, then $b>0$ sufficiently small and then $\eta>0$ as in J3. Replace the centered kernel ratios in the equations by the **actual** normalized chamber coefficients on the corrected rotational triplet. Use the static isolated exterior on the limiting shape for the exterior comparison terms at this selection step only. All self-map conditions still hold. For the chamber replacement use the positive weighted averages of B4 at all the finitely many orders. This representation for the linear coefficient functionals at finite grades includes the cases with lower logs by the fixed convention of K1 and the local estimates of E. For the passage from $b=0$ to small positive $b$ in the centered kernels use continuity as in B3. Compactness holds with all extra scales now fixed. There is no estimate here dividing a small field by a lower bound at the exit of the narrow passage.

Subtract from each parameter pair its residual multiplied by the corresponding inverse matrix, using the original B4 map for the divided fourth pair. The product of the closed balls maps into itself by construction. Brouwer gives a simultaneous zero. Thus all three actual chamber coefficients at grades four, eight and twelve vanish, and both actual chamber coefficients at grades six and ten equal the corresponding normalized static exterior ratios. The normalized static test at fourteen vanishes for both angular orders. The normalized leading coefficient of the chamber is as in (B.1).

The physical exterior comparison of J1 applies without change through all these fixed finite orders. Indeed the same two-term local energy expansion, with the graph varying by $O(b^2)$, gives the expansion of each linear extracted coefficient by E and K1. The normalized errors are $O(b)$ after applying $T_b$, first on the disconnected rotational reference and then on the connected base by the convergence in F3. The formal test rows use only finite differential polynomials and the graph jets are those of the chosen limiting shape up to $O(b^2)$. Therefore the starting error $\|\mathcal F_{12}\|$ is $O(b)$ in every required fixed angular norm. The static values of $e_Q$ and the static comparison data for (M.1) lie in bounded sets as required. All constants are chosen before the final small $b,\eta$ by the compact-family argument of J3.

## M3. The actual grade-twelve limit

**Theorem M.** On one finite legal geometry satisfying the physical and full spectral properties of W1, with the same five-jet and $h_6=0$, one can achieve
$$
                             \mathcal F_{12}=0
                            \quad\text{on }S^1 .                  \tag{M.9}
$$
Thus both conormals of that physical chamber frame and of the true exterior agree through order twelve, and the exterior test rows through fourteen vanish.

Indeed use the single iteration of J8, now on all rows through grade twelve, starting with M2. All moment and direct-jet profiles can be replaced by K2. For the grade-six and lower solves the K3 expressions are exactly those in J4–J8. The extra zero moments against powers of logs cause no change in the principal answers there. In particular the direct jets of J8 are higher than six and their effects on the earlier free responses are zero in K3, since there is no finite part or cylinder term for them at those grades. The required near-reference hypotheses for all the new scalar matrices hold by M1–M2 and L3. The altered constants $E_0,E_1$ in J7 are still uniformly bounded, as required there. The full principal solve uses L6 with the substitution of M1 at grade ten. This solve is uniform for small $b,\eta$.

We give the recurrence explicitly so the estimates can also be used at later fixed grades. At bandwidth $N$ truncate the current actual data and residuals separately. Solve the principal system with right side minus the truncated residual, and truncate the solved controls at $M=\lceil N(\log N)^2\rceil$. Use all K2 profiles at $\delta=N^{-D_0}$ and the basis increment from the solved system. On the new graph retune the four end parameters by the actual map in F5. Let $N'=\lceil N(\log N)^4\rceil$ and let $E_*$ denote the sum of the supremum norms of the current true discrepancies. The cost in each fixed norm is at most $C N^L E_*$ with a finite exponent depending on that norm. The angular costs before radial implementation are bounded by fixed powers independent of $D_0$ by L6. The additional radial log powers of K2 enter only the costs and K3 errors, not the principal solve.

For $|l|\le N'$ the sum of errors from (K.5) is at most $C N^{-4}E_*$ by choosing $D_0$ large enough, since $N'\le N^2$. Replacement (L.1) costs at most $C N^{L'}E_*^2$ after truncating the data, as each discrepancy and its fixed derivatives have truncated norms bounded by powers of $N$ times $E_*$. All other substitutions by truncations have tails $C\exp[-c(\log N)^2]$ by L6, F6 and the proof of (W.6)–(W.7). The true nonlinear Taylor error is bounded in $C^2$ by $C N^{2L}E_*^2$ by F5 and K4, increasing $L$ if necessary. For $|l|>N'$ the new tail uses F6 on the true new fields at graph bandwidth $M$. We obtain (J.19) for this $E_*$ after enlarging $L$. The uniform constants allow the threshold choice of W3 **before** the final $b,\eta$ of M2. The same induction gives superpolynomial decay and summable costs in every fixed norm. The frame, graph and physical states converge with all the properties of W. Applying (K.1) and differentiating in the common physical normal gives the assertion on the pressure orders. This proves M.

We also record the following version of the iteration. Suppose $b,\eta$ and the finite final grade $n\ge12$ are now fixed. Assume a starting graph of angular bandwidth $M_{\rm in}$ and starting index $N_{\rm in}$ with
$$
       N_{\rm in}/\max(2,M_{\rm in})\ \ge c_0(\log N_{\rm in})^2 .
$$
Assume membership in the small low-norm neighborhood of K4, the low data in the fixed J, M1 and L3 pivot neighborhoods required through grade $n$, and bounds by a fixed power of $N_{\rm in}$ in all other finite working norms. Assume strict uniform room for the low and pivot conditions. All these assumptions may be made for a sequence $N_{\rm in}\to\infty$. If the initial $\|\mathcal F_n\|_\infty$ is smaller than every fixed power of $N_{\rm in}^{-1}$ along this sequence, the same iteration for large indices gives exact $\mathcal F_n=0$, with changes tending to zero in any prescribed finite norm.

To verify the last assertion, choose the finite working norm to contain the required extractions and the quantities controlling the pivot neighborhoods, and if desired any additional prescribed finite norm. K4 supplies polynomial bounds at the starting graph and on a working-norm ball of a fixed inverse-polynomial radius about it. For the pivot neighborhoods this follows by continuity with a polynomial derivative bound for the required finite data. The initial strip tails and the rotated high bounds have only polynomial prefactors by K4, absorbed in (W.6). L6 gives polynomial angular control costs, and the constants in (K.5) now cost fixed powers of $N_{\rm in}\le N$. Choose $D_0$ large enough for the support restriction in K4 as well as the $N^{-4}$ error. The same proof gives (J.19) with fixed larger exponents, all polynomial factors absorbed. Take the induction exponent as large as needed to fit the inverse-polynomial radius, using the assumed initial smallness. All updates remain in this ball. The resulting smooth change costs less than any prescribed fixed inverse power of $N_{\rm in}$ in the selected working norm, if the initial threshold is made correspondingly strict. This finite-grade version will be used after an intermediate angular correction to reach its initial smallness requirement.
