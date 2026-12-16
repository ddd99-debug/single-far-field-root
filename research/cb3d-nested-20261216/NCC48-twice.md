# NCC48-01. Second intrinsic derivative at a multiple pressure contact

Use the actual pure-wave one-sheet finite expanding collar and the marked directed prefixes of NPR47-04 to NPR47-08. The contact order $m$ is that of **the full moving ordinary profiles** in NPR47-04, not an order inferred at a boundary point. Fix any finite length, fix $m\ge4$, and test for a final edge of zero reverse price at this order. On a nonempty such projected test one has infinitely many distinct inverse histories as in NPR47-07, and can keep distinct final incoming edges and distinct initial marked germs. On a finite subdiagram the following holds almost surely on the common ordinary terminal segment.

The intrinsic two-entry anchor $G(c)$ at the last low argument has $G',G''$ given by regular analytic state evaluations. In particular the scalar parameters $\lambda_i,\mu_i$ below are regular for every member attached to the supporting diagram. These regular evaluations have finite limits on the actual motion and any nonzero germ pivot has nonzero limit by the N347 terminal convention. No uniformity is claimed over an infinite set of histories. The order-four and order-five cases here strengthen the second-derivative control in NPR47-05.

## Identities on ordinary germs

For member $i$ use the opposite penultimate argument $u_i$, the first low $a_i$ and its ordinary mark $A_i$. Use the normalization from NPR47-04 with coefficient one at the common intrinsic anchor in each full test $Z_i(u_i,t)$, including the required incidence constants in the corresponding $W_i(a_i,d)$. Write $P_{ji}=\partial_t^j Z_i(u_i,c)$, $p_{ji}=\partial_d^j W_i(a_i,A_i)$, $P_i=P_{1i}$ and $p_i=p_{1i}$. Write $V_i=V(c-u_i)$, $V(v)=(k^2+v^{-2})/4$, with prime on $V$ differentiating its argument. A dot is derivative with respect to $c$ on a common regular portion. The genuine first three agreements and the vanishing mixed derivatives give
\[
\begin{split}
 P_i&=\lambda_i p_i,\qquad
 P_{2i}=\lambda_i^2p_{2i}+\mu_i p_i,\qquad
 P_{3i}=\lambda_i^3p_{3i}+3\lambda_i\mu_i p_{2i}+\nu_i p_i,\\
 \dot A_i&=\lambda_i,\qquad \dot\lambda_i=\mu_i,\qquad
 \dot P_i=P_{2i},\\
 \dot P_{2i}&=P_{3i}+V_i\dot u_i P_i,\qquad
 \dot P_{3i}=P_{4i}+\dot u_i(V_i P_{2i}+2V_i'P_i).
\end{split}                                                        \tag{1}
\]
There is no requirement that $\dot u_i$ have a limit. For $j\ge2$, the two true mixed equations also imply
\[
 P_{ji}-P_{jl} = I_{il} G^{(j-1)}
        +\sum_{b=1}^{j-2} D_b G^{(b)}+E_j,\qquad
 I_{il}=J_c(u_i)-J_c(u_l),\qquad
 J_c(t)=k^2t/4+1/(4(c-t)),                                         \tag{2}
\]
where $D_b$ are regular scalars, $E_j$ regular columns and $I_{il}$ is a scalar. Indeed in the memory representation take a common remote base for the opposite leg, and the common intrinsic determination in $t$. The coefficient on $G^{(j)}$ before subtraction is one. The coefficient on $G^{(j-1)}$ in the difference is the difference of the diagonal primitive coefficients of that leg, independent of $j$. Equivalently at fixed ordinary opposite argument the equation $\partial_u\partial_t^j Z=\partial_t^{j-1}(VZ)$ gives primitive coefficient $\int V(c-u)\,du$ for the next derivative down. Lower terms are regular by the same held-argument memory differentiation as NPR47-04 (2). The primitive is single-valued, as seen explicitly in (2). Differentiation with respect to the moving opposite endpoint is used separately in (1).

By NPR47-05 we already have $G'$ regular on a finite diagram, hence $P_i$, $\lambda_i$ regular. If any two ordinary directions differ as germs, NPR47-05 gives the stronger regularity through order $m-1$. Suppose throughout the rest of the proof that all are collinear.

## Different first joint columns

Suppose some $P_i-P_l=\gamma p_i$ is a nonzero germ. Its scalar $\gamma$ is regular. Differentiating once gives
\[
 P_{2i}-P_{2l}=\dot\gamma p_i+\gamma\lambda_i p_{2i}.
\]
By (2) the left side is regular, so $\dot\gamma$ is regular. Differentiate again and project by the row $T$ annihilating $p_i$, normalized as in NPR47-04. All terms involving $\dot u_i,\dot u_l$ disappear by (1) and collinearity. The $\dot a_i$ term disappears because $\partial_{a_i}p_{2i}=V(A_i-a_i)p_i$ at the zero. Thus
\[
 T(P_{3i}-P_{3l})=(2\dot\gamma\,\lambda_i+\gamma\mu_i)T p_{2i}
                                  +\gamma\lambda_i^2 T p_{3i}.       \tag{3}
\]
The left side is regular by (2), since $T G''$ is regular by $T P_{2i}=\lambda_i^2 T p_{2i}$ and NPR47-04 (2). As $\gamma T p_{2i}\ne0$ on a regular subchart, (3) determines $\mu_i$ and hence $G''$ regularly.

## Identical first joint columns

Now all $P_i=P$ as actual germs, so $P_{2i}=P_2$ by (1). Choose a pair with $I_{il}\not\equiv0$, possible among three distinct opposite arguments by the degree-two primitive. Write $I=I_{il}$ and $T$ for a regular row annihilating $P$, with $T P_2=\lambda_i^2 T p_{2i}$ regular and nonzero. The latter follows from the ordinary pressure pivot and (1). The $T$ in subsequent identities is applied **after** the indicated vector differentiations.

Put $G''=bP+E$ with $b=\mu_i/\lambda_i$ and $E$ regular by (1) and the memory formula. Write $D=-V_i\dot u_i+V_l\dot u_l$. The derivative of the common $P_2$ and (2) give
\[
                  P_{3i}-P_{3l}=D P,\qquad D=I b+E_0
\]
for a regular scalar $E_0$. Differentiate this vector identity. By (1), after projection,
\[
                       T(P_{4i}-P_{4l})=2D\, T P_2 .                \tag{4}
\]
On the other hand $T P_{3i}=3b\,T P_2+\lambda_i^3 T p_{3i}$, so (2) and $T G''$ regular give
\[
                   T(P_{4i}-P_{4l})=3 I b\, T P_2+E_1               \tag{5}
\]
with $E_1$ regular. Comparing (4)–(5) solves for $b$ because $I\,T P_2$ is a nonzero germ. This proves regularity of $G''$ also in this case. All divisions take place after localization at nonzero terminal pivots. The calculation is on ordinary continuing germs and does not assume regular extension of $G$ across the omitted continuum.

The transmission of the two true full fields and the N347/NPR47-05 marked-pair response are used here. The algebraic cancellation (4)–(5) alone would not certify a pure incident wave or rule out a mixed-wave wall.
