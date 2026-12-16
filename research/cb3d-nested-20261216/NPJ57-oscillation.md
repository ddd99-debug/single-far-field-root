# NPJ57-6. A compulsory growing number of sign reversals between the two optimal fields

For the actual pure pressure $q_D^{\bar u_*}$ of NPJ57-1 the common functional is $\mathcal L(z)=4\pi z(-d)$. Use its two outgoing optimizers and put
\[
            H_\lambda(\mu)=
                 \Re(\overline{Z_B^\lambda(\mu)}Z_A^\lambda(\mu)).
\]
The traces and fields are axial by equivariance and uniqueness of the optimizers, and the far fields are real analytic in $\mu$ up to both ends by the compact layer formula. Then at all small $\lambda$ there are at least
\[
                         c n/\log n
\]
distinct changes of sign of $H_\lambda$ on $-1<\mu<1$. Thus one cannot pass to a positive density by identifying the two optimal responses, even though their normalized squared distance tends to zero by NPJ57-5.

Indeed $Z_D^\lambda(-d)=G_D^\lambda/(4\pi)$ is real and at least $c_1n^2$ by the maximizing identity and NPJ57-3. The upper-block estimate there can use an enclosing sphere about an axial point, regardless of whether that point lies inside either body. Thus $Z_D^\lambda$ differs in supremum norm by $O(e^{-c_2 n})$ from a degree-$O(n)$ zonal polynomial. The polynomial is $O(n^2)$ in supremum norm by $\|Z_D^\lambda\|=O(n)$ and the addition theorem. Its first derivative in $\mu$ is $O(n^4)$ by the Markov polynomial bound. Hence for some fixed small $\delta>0$,
\[
                    H_\lambda(\mu)\ge c_3 n^4
                       \quad(0\le1+\mu\le\delta/n^2).
\]

If the sign-change points are $x_1,\ldots,x_m$ with $m<\gamma_1 n/\log n$, form
\[
                 P(\mu)=\pm(1+\mu)\prod_{j=1}^m(\mu-x_j),
\]
choosing the sign so that $P H_\lambda\ge0$. There are only finitely many zeros by analyticity and the preceding cap bound. The degree and coefficient bounds of NPJ57-2 hold at small enough fixed $\gamma_1$. Thus (1) of NPJ57-5 with $P(-1)=0$ gives
$|\int P H_\lambda\,d\omega|\le C n^2e^{-c_4 n}$.
On the cap segment $\delta/(4n^2)\le1+\mu\le\delta/(2n^2)$ every root is at distance at least $\delta/(2n^2)$. Integration there alone gives a lower bound $c_5(\delta/(2n^2))^m$. Taking $\gamma_1$ small compared to $c_4$ contradicts the upper estimate at large $n$.

This is a statement about the cross pairing of regularized pressure representers, not a count of zeros of the physical meridian pressure itself. In particular these sign changes are not ruled out by the finite complexity of $q_D$ from the earlier physical theory. The proof also works for the same pole evaluation chosen independently at unrelated walls. Using a bounded count of sign changes of the regularized fields without an additional argument would be invalid.