# Why the last two tests return to the same gap

Scope of this diagnostic: author derivation only, not a separate reviewed theorem. Use the notation of the real rank theorem and the Gram test. Complexify the map $v\mapsto\delta_v$ and write $\mathcal H\xi=(S_B^+\gamma_B\xi)|_B$ on the complex doublet. Then
\[
 \delta_\xi=0\quad\Longleftrightarrow\quad
 \partial_z\mathcal H\xi=-\mathcal H\eta
                 \text{ for some }\eta\in E_{\mathbb C}.
\]
Indeed the outgoing solutions with data $b_D\gamma_D\xi$ coincide outside B in the forward case. In the shell subtract $\partial_z\xi$ from the A solution. The difference is a shell eigenfunction $\eta$, since both boundary traces vanish. Its material normal derivatives are
\[
 \gamma_D\eta=(L_D+iR_Db_D)\gamma_D\xi
\]
on the two walls by the wall Hessian formula, also on B by continuity from the common exterior. The distributional layer identity in the rank proof, with the constant $-ik$ removed, gives the displayed derivative relation. Conversely this relation also holds in A for its two inner layers, by the shell identity. The fields $-\partial_z S_D^+\gamma_D\xi-S_D^+\gamma_D\eta$ vanish in their own materials, have exterior trace $b_D\gamma_D\xi$ by the normal jump and tangential continuity, are outgoing, and coincide outside B. This proves the converse.

Thus the Gram test first asks for one complex line with derivative landing in the two-dimensional space of interior layers. It cannot allow two independent complex directions by the derivative-invariance contradiction of the rank proof. The specified pure plane needs the line to have precisely $\eta=-ik\xi$. On that line the derivative equation is $\partial_z\mathcal H\xi=ik\mathcal H\xi$. Smoothness at an interior axial ball and continuation give $\mathcal H\xi=c e^{ikz}$ with $c\ne0$ by injectivity. Gluing is then exactly as in the rank proof. This last case is precisely the rank-two possibility left by the two-real-wall calculation.

The mixed determinant calculation still permits equality on a complex line. Neither the argument excluding *two* complex directions nor mere positivity for the free input columns rules out this *one* line at the specified eigenvalue. No construction of that line on a genuine doublet is known here. These tests do not supply a new incidence constraint after requiring the same eigenvalue. This is the stopping point of the two routes.
