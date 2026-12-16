# NUC44-1. No identically vanishing transverse determinant at any nonzero normalized state

Use the one-sheet signed $(a,t)$ variables and $V,j,h$ of N323, N325. In particular $D=\mathbb C\setminus L$, $L$ a nondegenerate full continuum. No proper annular correspondence, global root list or finite tie mass is assumed. For this note use these three properties of the limiting two-component profiles $\Gamma_i(t)$ from N325 §1.

* They are holomorphic on the two-turn cover of $D$, single-valued there for the full turn pair, and admit arbitrary continuation there. The weighted cosine part has trivial sign on one turn. On the two sheets at infinity, with the sign of the weighted plane continued, the two entries are
\[
     \Gamma_{i,\pm}(t)=\epsilon_i \sqrt{t-a_*}\exp(\pm h(t+a_*))
                                      +O(\exp(C\sqrt{|t|})),\qquad
                         \epsilon_i\in\{1,-1\}.                     \tag{1}
\]
A common additive vector shift is harmless.
* For this result assume no through extension on any approach to a point of $L\setminus\{a_*\}$ from an ordinary terminal chart in $D$. As in N323 §1 this follows for the true limiting traces when $L\Subset K^\circ$, without the no-low-tie hypothesis. Requiring this property separately is important at an unentered slit on the physical inner rim.
* Off the tautological identical-argument identical-profile graph, no open coincidence germ $\Gamma_1(b)=\Gamma_2(c)$ can have $j(b)-j(c)$ constant. This applies also to a comparison of any two determinations of the second profile with each other. It is N323 §2, whose proof uses the preceding two facts and $j(t)=h^2(t-a_*)-1/(4(t-a_*))$, not an annular degree bound.

Choose primitives $K_i$ on the ordinary comparison disks with $K_i'=j'\Gamma_i$, as in N325. At any nontrivial open coincidence germ with nonconstant arguments write
\[
     G=\Gamma_1(b)=\Gamma_2(c),\quad K=K_1(b)-K_2(c),\quad
     J=j(b)-j(c),\quad dK=G\,dJ.
\]
Then, for every constant $w\in\mathbb C$, $n\in\mathbb C^2$ with $(w,n)\ne(0,0)$,
\[
                         \det(dG,wK+Jn)\not\equiv0.                 \tag{2}
\]
This is stronger than taking the particular centered shift at a zero of $G$ in N323. The importance is that in a short rescaling the coefficient $n$ may be an arbitrary initial value of a primitive of the actual trace.

## Proof

No entry pair in (1) is confined to an affine line, by the two growing directions. If $w=0$, identity in (2) would contradict this since $J$ is nonconstant. Otherwise put
\[
            U=G+n/w,\qquad B=K+J n/w .
\]
Suppose $\det(dU,B)=0$ identically. Then $dB=U\,dJ$ and $C=\det(U,B)$ is constant. If $C=0$, independence of $U,dU$ at generic points gives $B=0$ and hence $J$ constant. Suppose $C\ne0$.

In the $b$ variable set $D_0=\det(U,U')$. On a regular open subgerm we have
\[
 B=\frac{C\,U'}{D_0},\qquad
                 J'=\frac{C\det(U'',U')}{D_0^2}.                    \tag{3}
\]
Indeed take the determinant of $B'=U J'$ with $U'$. Crucially the last expression is single valued meromorphic in $b$ on the two-turn cover, whether or not $c$ is single valued. Therefore
\[
                    d j(c)=d j(b)-\frac{C\det(U'',U')}{D_0^2}\,db
                         =:\omega(b) .                              \tag{4}
\]
The right side is not identically zero since $c$ is nonconstant. Remove its zeros and poles and the zeros of $D_0$ from the two-turn cover; this removes a closed discrete subset of the ordinary surface. On the universal cover of the remainder integrate $\omega$ to a holomorphic function $J_0$ with the prescribed initial value $j(c)$. Delete from that simply connected surface the discrete inverse images of critical values of the rational map $j$. Then the local inverse $c$ of $j(c)=J_0$ can be continued as a finite complex value along every remaining path; the two preimages of infinity are $a_*$ and infinity and neither can occur at finite $J_0$.

This inverse remains in $D$. Indeed at a first encounter with a point of $L\setminus\{a_*\}$, the continued argument $c$ would be locally invertible by the exclusions, and $\Gamma_1(b)=\Gamma_2(c)$ would give a through extension of the second profile along the arriving path, impossible. Thus the comparison identity continues along the whole path.

Any two returns to the same ordinary chart of $b$ on the two-turn cover give germs $c_1,c_2$ with the same differential $d j(c_i)$, so $j(c_1)-j(c_2)$ is constant. Also their two continued $\Gamma_2$ values agree as germs. By the third profile property these germs must have $c_1=c_2$. This use of the deck obstruction removes both possible inverse ramification and any additive period in (4). In detail on the punctured universal cover the inverse is single valued by this argument. At a deleted point over a critical value extend $\phi(c)$ by bounded removability for the disk uniformization $\phi:D\cup\{\infty\}\to\mathbb D$. The extended value lies in the disk by the maximum principle; $J_0$ finite excludes $c=\infty$. Thus $j(c)=J_0$ throughout the universal cover. For any deck translate of that universal cover compare the two germs off both discrete exceptional sets. They agree by the same argument, so there is descent to the original two-turn cover with only the first discrete deletion. This avoids assuming that projections of critical values over arbitrary winding histories form a discrete set.

At the initial deleted points use the same bounded removal for $\phi(c)$. A zero of this extended function would give a pole of $c$ at a finite ordinary $b$. That is impossible by (1), taking a ray towards that pole along which one of the two second-profile planes grows exponentially while the first profile is bounded. Consequently $c$ is holomorphic over the entire finite two-turn cover with values in $D$.

At its infinity point extend $\phi(c)$ once more. A limit interior to $D$ is impossible by the growing first profile. Hence $c$ has a pole in the local parameter $z=b^{-1/2}$. Write $c\sim \alpha z^{-p}$, $p\ge1$. On a ray where $\Re b$ is positive of order $|z|^{-2}$ and $\Re c$ has its full nonzero leading order, equality of the largest of the two log moduli in (1) forces $p=2$, and equality of the growing entry gives $\Re c/\Re b\to1$. Comparing over an open set of such rays gives $\alpha=1$. The possible term $c-b=\alpha_1 z^{-1}+O(1)$ has $\alpha_1=0$ by the same log-modulus comparison at the next order. Indeed on these rays one has
\[
    h\Re(c-b)+\tfrac12\log|(c-a_*)/(b-a_*)|=O(\exp(-c_1 |z|^{-2})).
\]
On a fixed determination the quotient of the two growing plane terms
\[
           \frac{\epsilon_2\sqrt{c-a_*}}{\epsilon_1\sqrt{b-a_*}}
                               e^{h(c-b)}
\]
is now holomorphic at $z=0$ and equals one up to an exponentially small error along a positive growing ray. It is therefore identically one. Continue in the same punctured chart to the opposite growing sector and use the other entry to obtain the analogous identity with $-h$. Both square roots are meromorphic in $z$ near zero and their signs in the two entries are the same. Multiplication gives $c=b$. This contradicts the nontrivial germ and proves (2).

## Local isolation for fixed normalized data

Suppose $b_0,c_0$ are ordinary positions, $\Gamma_1(b_0)=\Gamma_2(c_0)$, and $(w_0,n_0)\ne0$. Near this pair the coincidence set is a union of finitely many analytic branches or isolated points. On the identical-profile same-disk comparison remove the tautological diagonal using the divided difference of the two profiles; on that diagonal only the discrete common zeros of the derivative can survive. No branch projects constantly since the other argument would then trace a constant value of a nonconstant holomorphic map. On each remaining normalized branch the analytic differential in (2) has only isolated zeros. Thus one may take arbitrarily small closed bidisks centered at the pair so that every coincidence point on the exit boundary belongs to a smooth single local graph $c=\varphi(b)$, both profile vector derivatives are nonzero there, and
\[
               \det(\Gamma_1'(b),w_0 K+J n_0)\ne0 .
\]
This follows by shrinking away from the isolated exceptional points of the local normalization. In the identical-profile case the exit assertion uses the divided coincidence set throughout. This isolation is a statement for each fixed nonzero limiting state; no lower bound uniform over approaching zero states is claimed.
