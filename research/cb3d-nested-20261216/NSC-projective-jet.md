# NSC-4. Projective recovery from a common root

Consider analytic solution pairs $Y,\widetilde Y$ of $Y_{st}=V(s+t)Y$ with a shared noncharacteristic zero graph $t=b(s)$, where $b'\ne0$ and $V$ is regular. Assume the two components of the first pair are linearly independent and the second pair is nonzero. If their projective quotients, after cancellation of the zero factors, agree through transverse order two all along an open root arc, then the two pairs are constant multiples. A fixed Möbius change of the quotient can be handled by the corresponding constant matrix first.

Indeed put $w=t-b(s)$. Write $Y=wP+w^2Q+w^3R+\cdots$. By Cauchy uniqueness $P$ is nonzero generically and $\det(P,P')$ is not identically zero. Otherwise a constant linear combination has zero Cauchy data on the arc. The differential equation gives, with $V$ evaluated on the graph,
\[
 Q=P'/(2b'),\qquad R=(2Q'-VP)/(6b').
\]
Equality of the projective values gives $\widetilde P=mP$ with $m$ holomorphic and nonzero after shrinking. Put $n=m'/(2b')$. Thus
\[
 \widetilde Q=mQ+nP,\qquad
 \widetilde R=mR+(m'Q+n'P+nP')/(3b').
\]
Equality of the quotients through order two means $\det(Y,\widetilde Y)=O(w^5)$. Its degree-four coefficient is
\[
 \det(P,\widetilde R-mR)+\det(Q,nP)
      =\frac{m'}{12(b')^2}\det(P,P').
\]
Hence $m$ is constant. The remaining assertion follows from analytic Cauchy uniqueness.

For the axis chart NSC-1, the common zero branch has both $H$ and $G$ zero on it. Take an ordinary subarc off the axis. If two different turns of $H+G\log(\rho/r_0)$ have the same transverse two-jet of the projective quotient along that arc, they are constant multiples. Multiply both by the same local square root before applying the computation. The turn difference is a nonzero integer times $2\pi i G$. This forces $G=0$, either directly or by the impossibility that a nonzero logarithmic solution is a constant multiple of the single-valued $G$. In particular the orbit of the transverse two-jet under turns is either infinite or the unweighted field is regular through the axis.

The second order is essential for a general local conclusion. Prescribing $\widetilde P=m(s)P$ for a nonconstant analytic nonvanishing $m$ gives another solution pair by the noncharacteristic Cauchy theorem. The formula for $\widetilde Q$ shows their projective values and first transverse derivatives then coincide. This observation is local. It does not imply any such pair has the physical normalization, or that projective jets have finite orbits on unphysical sheets.
