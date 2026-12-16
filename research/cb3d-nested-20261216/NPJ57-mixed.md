# NPJ57-5. The sharp gap persists in the outgoing fields themselves, and the mixed pressure pairing retains precisely the smooth incoming power

Continue NPJ57-1 through 4. Write $\mathcal L$ for a common pressure functional on either wall with pole coefficients and bounded smooth remainder as in NPJ57-3. Every maximizing field $Z_D$ below is the actual far amplitude with the same regularization parameter $\lambda$. For $V_A$ the maximizing inner solution, NPJ57-2 and the Euler equation at $B$ imply the following exact transfer with controlled error:
\[
 \langle Z_B,P Z_A\rangle
   =\mathcal L(P Z_A)-\lambda
      \langle H_B,\,P(-i\partial_d/k)V_A|_{\Gamma_B}\rangle
   =\mathcal L(P Z_A)+O(e^{-cn} n^2).                                \tag{1}
\]
Here $P$ denotes the angular polynomial evaluated at $\mu=\omega\cdot d$, of degree up to $\gamma n/\log n$ and with the coefficient bound of NPJ57-2. The same transfer holds for the outer optimizer of one functional and the inner optimizer of another, with the outer functional on the right. This uses both the true outgoing response and the passage through the positive shell.

Take $P$ to be the polynomial of NPJ57-4 and set $D=1-P$. Then $D(\pm1)=0$ and $0\le D\le1$. The coefficient bound in NPJ57-2 holds also for $D$. Since the remainder in NPJ57-3 is bounded,
\[
      \langle Z_B,D Z_A\rangle=O(n),\qquad
      \int D|Z_A|^2\ge c n^2/\log n .
\]
The second assertion follows from (4) of NPJ57-4 since $1-P\ge (1-P^2)/2$. Consequently by Cauchy-Schwarz with $D$ the sharp difference is already forced in the true outgoing responses, even without the trace penalties:
\[
    c n^2/\log n\le\int D|Z_B-Z_A|^2
        \le \|Z_B-Z_A\|^2\le C n^2/\log n .                          \tag{2}
\]
The last estimate is (2) of NPJ57-4. This is not an estimate merely on a pair of angular moments.

## A fixed positive test for every smooth extra incidence

For the next claim allow non-normalized pole coefficients. Suppose two common wall functionals have forms
\[
  \mathcal L_i(z)=a_i z(d)+b_i z(-d)+\langle r_i,z\rangle ,
                 \qquad r_i\in C^\infty(\mathbb S^2).
\]
For every fixed polynomial $Q$ with $Q(1)=Q(-1)=0$,
\[
       \lim_{\lambda\downarrow0}\langle Z_{B,i},Q Z_{A,j}\rangle
                       =\int_{\mathbb S^2}Q\,\bar r_i r_j\,d\omega .  \tag{3}
\]
Indeed by (1) it suffices to take the limit of $\langle r_i,Q Z_{A,j}\rangle$. The Euler test of NPJ57-3 through degree $j_-$ proves convergence against every fixed smooth function to the corresponding distribution with conjugated pole coefficients and regular part $r_j$. More explicitly center the function as in that note and truncate its spherical harmonics at $j_-$. The discrepancy in cost pairing is exponentially small on the low block. The remaining smooth coefficients have arbitrarily rapid decay, absorbing $\|Z_{A,j}\|=O(n)$, and their tail values at the poles tend to zero. This also covers the case of no pole coefficients by the upper bound argument there. Apply the conclusion to the smooth function $\overline Q\,r_i$.

For a real physical field pair with fixed coefficient-one plane and smooth extra incidence write $a_+,a_-$ for its outgoing and incoming spherical amplitudes, including the extra incidence. At an actual match these are common on the two walls. With the ordering of pressures $(q_D^{u_*},q_D^{\bar u_*})$ the smooth terms in (3) are
\[
                 r_1=2ik\,a_+,\qquad r_2=2ik\,\bar a_- .
\]
This follows from the same Wronskian as in NPJ57-1, now keeping the incoming part in the second field as well. Taking $Q=1-\mu^2$ gives the positive Gram matrix of these two smooth terms. In the actual prescribed pure problem its second row and column vanish, the first diagonal entry is strictly positive by nontransparency, and the second diagonal pairing before passage to the limit is $O(e^{-cn})$ by (1). Any genuinely nonzero smooth extra incidence gives a strictly positive limit in the second diagonal entry, by the two endpoint expansion of its Herglotz wave. This argument retains the full pressure pair, and does not assume that one chosen outgoing far moment excludes a smooth correction.

If one removes the condition of a common pressure pair and simply places the two independent point evaluation functionals on unrelated walls, the same off-pole cancellations for those evaluations are possible. The positive mixed-power limit only distinguishes the actual incident content when the pressures are the correct physical ones. Neither this distinction nor (2) excludes an exact pair.