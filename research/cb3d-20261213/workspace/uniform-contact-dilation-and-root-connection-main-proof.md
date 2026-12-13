# Uniform separation from the whole wall over all frequencies by a local degeneration on the square-root cover

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Fix one hyperbolic reference \(A\) with polynomial \(P\) of degree \(r\ge3\), with the real and complex hypotheses of the appended coincident-contact theorem (A). In particular the complex surface, top plane curve and characteristic complete intersection are smooth, and the top curve is transverse to the null conic. Consider **all** original hyperbolic rivals with irreducible wall equation \(Q\) having only ordinary nodes as possible complex projective singularities, and either smooth top curve transverse to the null conic or degree \(s\) with \(s(s-1)<r(r-1)^2\). Use the exact meanings and degree notation in that theorem.

There is \(\delta>0\) depending only on the fixed reference, uniformly over \(0<k<\infty\) and every incident unit direction, such that if \(B\ne A\) has equal complete complex far field at the individual experiment, then
\[
               \operatorname{dist}(\partial A,\{x:Q(x,1)=0\})
                         \ \ge\ \delta .                              \tag{1}
\]
In particular this is minimum separation of entire real walls, even for arbitrarily high frequencies. More precisely, upon normalizing \(c_0=1\) in (A), the coefficients of all such \(Q\) are bounded. The normalization is important as the restriction to the reference surface is prescribed. This is a conditional exclusion at one given experiment. The projective and hyperbolic assumptions are not requirements of the original CB problem.

## Proof

### What an unbounded sequence would have to look like

Use (A), with its proof and the finite-profile result appended. Write \(R_P=P_X\cdot P_X,\ D_P=P_X^t P_{XX} P_X\) and \(C=\{P=R_P=0\}\) as there. Henceforth abbreviate \(R_P,D_P\) by \(R,D\). We need only handle degree \(4r-4\). After scaling, write all the competing polynomials as
\[
                     Q=R^2-4P D+P R L+P^2(J+P H),                   \tag{2}
\]
where the degrees of \(L,J,H\) are \(r-2,2r-4,r-4\), with negative degree denoting zero. In degree \(2r-4\) choose once and for all a real linear complement to the multiples of \(P\), and take \(J\) in that complement. The coefficients in (2) are unique, as seen by dividing the difference by \(P\) and restricting to \(P=0\), using irreducibility and \(\deg L<r\).

Assume there is an unbounded sequence of normalized competitors, indexed by \(j\), at potentially varying \(k_j,d_j\). By the finite-profile conclusion, passing to a subsequence, throughout \(A\) the limiting radii \(\mathcal R_j(c)\) are all given by the same function
\[
                  \mathcal R(c)=\max_{y\in Y}|c-y|,\qquad
                   \varnothing\ne Y\Subset A                        \tag{3}
\]
for a fixed compact \(Y\). Use the specific extremal set in that proof, the closure of the failures at differentiability points with positive radius inside \(A\). It is the same set for this sequence, since the radius functions agree on the open set \(A\). For **each** \(j\), it is contained in the intersection of all closed limiting balls, which lies strictly inside each of the two bodies by convexity and analytic boundary continuation. In particular every \(B_j\) contains \(\operatorname{conv} Y\). Fix one \(c_*\in Y\). The lifted \((c_*,1)\) is a hyperbolicity direction for all the \(Q_j\).

Use fixed coefficient norms and set
\[
           N_j=\max(1,\|L_j\|,\|J_j\|^{1/2}).
\]
Then \(\|H_j\|\le O(N_j^3)\). Otherwise take a subsequence with \(M_j=\|H_j\|^{1/3}\) satisfying \(M_j/N_j\to\infty\) and \(H_j/M_j^3\to H_*\ne0\). Choose a real wall point of \(A\) where \(H_*\ne0\), possible since the real wall is Zariski dense on the irreducible surface and \(\deg H_*<r\). Here the real analytic patch complexifies to an open surface germ. Use the real affine line from \(c_*\) to this point with local affine parameter \(u\) zero at the point, normalized so that \(P=u+O(u^2)\) there. This is possible by interior strictness in the supporting-plane inequality and the nonzero gradient. In (2) take \(u=v/M_j\). The univariate polynomials converge locally uniformly in \(v\) to
\[
                      R^2+H_* v^3
\]
with the coefficients on the right evaluated at the wall point. The limit has nonreal roots since \(R>0\), contrary to real-rootedness and persistence of isolated roots under locally uniform convergence. This proves the estimate.

Thus \(N_j\to\infty\) on taking an escaping subsequence. Write \(\epsilon_j=N_j^{-1}\). By compactness in the finite coefficient spaces take
\[
            \epsilon_j L_j\to L_*,\qquad
            \epsilon_j^2 J_j\to J_*,\qquad
            \epsilon_j^3 H_j\to H_{**}
\]
with \(L_*,J_*\) not both zero. On the same type of line at **any** real reference wall point, \(u=\epsilon_j v\) gives a real-rooted limit
\[
              R^2+R L_* v+J_*v^2+H_{**} v^3.
\]
For a real-rooted polynomial of degree at most three and nonzero constant term, its normalized quadratic coefficient is at most one third the square of the normalized linear coefficient. Indeed write it as the constant times three factors \(1+a_i v\), using zeros among the \(a_i\) as necessary, and use \(\sum a_i^2\ge(\sum a_i)^2/3\). Consequently
\[
                           J_*\le L_*^2/3
                 \quad\text{on the real wall}.                      \tag{4}
\]
This proves the crucial complex nonidentity
\[
                            (L_*^2-2J_*)|_C\not\equiv0 .             \tag{5}
\]
In fact the form has degree \(2r-4<\deg R\), so if it vanishes on the smooth complete intersection it is divisible by \(P\), by its homogeneous ideal. Then (4) forces \(L_*=0\) on the real wall, hence identically. The chosen complement forces \(J_*=0\) too.

### Choosing contacts in the limit without assuming a common ball inside all rivals

We give the selection in detail since the interiors of the \(B_j\) may not contain one fixed open ball. Discard from \(C\) the finite sets at infinity, at zeros of \(D\), and at zeros of (5). Here and below a point in the affine part has normalized last coordinate one. Each discarded finite point with \(M=P_X\) defines at most one possible real failure \(y\) on its null line \(Z+\mathbb C M\), since a complex null line has no real direction. Omit these finitely many real points when selecting a maximizing \(y\). An infinity limit of the contacts with bounded base points cannot occur: the limit would be isotropic at infinity, excluded in the proof of (A).

There is no nonempty open set of centers in \(A\) on which one fixed \(y\in Y\) is always a maximizer in (3). Otherwise at general differentiability points of positive radius in that open set it is the unique failure, by the extremal argument of the appendix. The reference construction alone then gives infinitely many planes of its irreducible projective plane-image curve (in dual three-space) through \(y\), with infinitely many null directions. This would put the entire curve in the hyperplane of planes through \(y\). It is impossible by (9) in the appended degree comparison: \(r(r-1)^2>1\) different offsets occur over a general null direction. The reference construction uses only centers in \(A\) and the common one-body profile.

Put \(D_0=\operatorname{aff}Y\). Choose \(c_\infty\) in the relative interior of \(\operatorname{conv}Y\) with positive radius and a unique maximizer \(y_\infty\) avoiding all the omitted points. To see existence, \(Y\) is not a singleton by the preceding observation. For each forbidden point the closed subset where it maximizes has empty relative interior in this relative open set, since a relative open set of such centers would extend to a three-dimensional open set by orthogonal projection onto \(D_0\). This uses the squared-distance decomposition and openness of \(A\). On what remains choose a differentiability point of the relative Lipschitz function (3), where uniqueness follows by differentiating the supporting functions \(|c-y|^2\) in \(D_0\).

For each \(j\) take a general center \(c_j\) in the open set \(A\cap B_j\) within distance \(1/j\) of \(c_\infty\). All the almost-everywhere choices in the proof of (A) are available there, including the same-determination result. The corresponding failure \(y_j\in Y\) converges to \(y_\infty\) by uniqueness and compactness. Write \(\rho_j=\mathcal R(c_j)\), \(y_j=c_j+\rho_j n_j\) and take the forbidden \(m_j=n_j+i v_j\). After subselection the frames converge. The two selected zero traces have their common position
\[
          Z_j=y_j+\lambda_j m_j\in C,\qquad
                             |\rho_j+2\lambda_j|>\rho_j .
\]
By the observation at infinity the \(\lambda_j\) stay bounded. Take a convergent subsequence with limit \(\lambda_\infty\), giving \(Z_\infty\in C\) in the affine part. The strict gap persists at the limit by the modulus barrier (4) of the appended regular theorem for \(P\): both \(c_\infty\) and \(y_\infty\) lie inside \(A\), and equality of the two moduli would force a real zero at \(y_\infty\). At \(Z_\infty\), \(D\ne0\) and (5) is nonzero by our choice of real maximizer. In particular the tangent to \(C\) is independent of the null normal.

### A uniform domain for the actual lifted totals

Use coordinates of Proposition 390 centered at these contacts
\[
      Z=C_j(s')+b\,m_j(s')+a\,p_j,\qquad
       p_j=\bar m_j/4,\qquad 2m_j(s')\cdot p_j=1 ,
\]
where the coordinate origin \(s'=0\) gives \(Z_j,m_j\). The \(C_j\) are translated parameter charts on the **fixed** curve \(C\). The null vectors use the indicated holomorphic normalization of its normal. In particular \(m_j=\sigma_j P_X(Z_j,1)\), with \(\sigma_j\) nonzero and tending to a nonzero limit. The coordinate changes and metric coefficients are holomorphic and bounded on uniform smaller polydisks with invertible limiting differential. The wedge of Proposition 390 is uniform by the strict gap and the converging frames. The simple fold of the reference persists uniformly since \(P_a\ne0,\ P_{bb}=\sigma_j^2 D\ne0\) at these points, with nonzero limits. Thus for \(a=t^2\) the reference trace branches \(b=f_j(t,s')\) are holomorphic on fixed small disks with uniform bounds, by the implicit function theorem after division by \(t^2\) and substitution \(b=t w\).

We need the physical total on its reached determination to be holomorphic on a **fixed** neighborhood in \((t,b,s')\), although the frequencies are unbounded. Here is the uniformity in the proof of Proposition 390. The only frequency-dependent coefficient of the differential operator there is the term of order zero from \(k_j^2\). First choose the geometric rescalings in (390.2) independently of \(j\) using only the bounds for the coordinate charts, fold graphs and positive-order coefficients. With \(q=2\), choose the transverse scale constant small, then the \(b\)-scale small, then the \(t\)-scale small as in that proof. The initial holomorphic data on the scaled disks at \(T=1\) may have arbitrary finite norms on slightly smaller closed disks. The reached trace holds there by the connected wedge identity on the reference graph. Keep **all** positive-order estimates of the majorant proof, with strict slack. To absorb the unbounded zeroth-order coefficient replace its majorant by
\[
       V=M_0\big(1-T'/2-2(X+S_1)\big)^{-m_0}
\]
for a sufficiently large integer \(m_0\) depending on \(j\), where \(T'=T-1\) as there. This means replacing the trial majorant for the unknown \(w\). Still \(V_{T'}=V_X/4\), the integrated second derivative costs at most \(V_X\), and multiplication of \(V_X\) by the geometric coefficient majorant costs at most twice its bound exactly as before, since the univariate coefficients increase. For the undifferentiated \(I_Xw\) term, \(I_X V\) is majorized by \(XV\), in turn by \(V\) coefficientwise, and \(V\) is majorized by \(V_X/(2m_0)\). The analytic coefficient of this term has the same geometric majorant times a finite constant depending on \(j\), so increasing \(m_0\) suffices. The initial size is absorbed by \(M_0\). The convergence domain is unchanged. This proves that a uniform open polydisk at zero on the square-root cover is available for the total, without any uniform bound on its modulus. We denote the continued total there by \(U_j\).

### A connected curve after dilation

For each \(j\) put \(D_j=D(Z_j,1)\), \(\gamma_j=P_a(Z_j,1)\) in the chosen coordinates and use the complex scalings at \(s'=0\)
\[
               b=\epsilon_j B/\sigma_j,\qquad
               t=\epsilon_j T/\sqrt{\gamma_j}.
\]
In this part \(T,B\) are local variables, distinct from the homogeneous coordinate and the material label. Set \(D_\infty=D(Z_\infty,1)\), \(\ell=L_*(Z_\infty,1),\ h=J_*(Z_\infty,1)\). Then \(D_\infty\ne0\) and \(\ell^2-2h\ne0\). On every compact subset of these two variables,
\[
 \epsilon_j^{-2}P\to u=T^2+\tfrac12 D_\infty B^2,\qquad
 \epsilon_j^{-1}R\to 2D_\infty B ,
\]
by Taylor expansion, since \(P_b=0\) and \(R_b=2\sigma_j D_j\). Hence \(\epsilon_j^{-2}Q_j\) converges holomorphically on compact sets to
\[
     W(T,B)=4D_\infty^2 B^2-4D_\infty u
                        +2D_\infty\ell B u+h u^2.                    \tag{6}
\]
The last term \(P^3 H_j\) in (2) contributes only \(O(\epsilon_j)\) after scaling.

The reduced curve (6) has connected regular locus. Indeed on \(B\ne0\) set \(v=u/B,\ D'=D_\infty\). Then
\[
   B=\frac{4D' v}{4D'^2+2D'\ell v+h v^2},\qquad
   T^2=\frac{4D' v^2(2D'^2+2D'\ell v+h v^2)}
                 {(4D'^2+2D'\ell v+h v^2)^2}.                      \tag{7}
\]
The numerator factor in parentheses is either a nonconstant linear polynomial or a quadratic with distinct roots. Thus the rational function is not a square. Directly, the double cover is connected by continuation about a simple root. Removing finitely many points leaves its smooth part connected, and (7) is an isomorphism on the indicated open parts by the inverse \(v=u/B\). No component lies in \(B=0\), and the open equation is reduced by the same description. Near zero (6) has two smooth transverse branches, since its quadratic part is \(2D'^2 B^2-4D'T^2\). It has in addition a point
\[
                     T=0,\qquad B=B_*\ne0,\qquad W_B\ne0 .
\]
Indeed after the factor \(D'^2 B^2\) at \(T=0\) the polynomial is \(2+\ell B+h B^2/4\), with a simple finite root by (5).

The rival trace starts at one of the two branches through zero of the scaled equations. More explicitly these equations vanish with their first derivatives at zero, and their nondegenerate quadratic parts converge to the one just computed. Substituting \(B=T w\) and dividing by \(T^2\) gives, on a common disk at \(T=0\), two uniformly converging analytic branches by simplicity in \(w\). They exhaust the local germs by preparation. Choose a subsequence on which the selected branch converges to the same one of the two. The zero identity for \(U_j\) holds on this local branch, also as a surface germ with \(s'\) allowed to vary, by the same determination conclusion in the appendix. The choice of the square root in the scaling only labels the branches. At a fixed sufficiently small nonzero \(T\) on this branch the identity still holds as a full surface germ by continuation along the smooth branch, with the scaled fields holomorphic there.

Join that regular limiting point to \((0,B_*)\) through the smooth part of (6) avoiding the origin. Along this compact path use finitely many overlapping implicit charts for (6), projecting to either \(T\) or \(B\) as needed. Uniform holomorphic convergence on compact sets gives corresponding nearby graph charts of the scaled \(Q_j=0\), agreeing on smaller overlaps by local uniqueness, for all large \(j\). To see the overlap choice explicitly, subdivide the path into arcs in single charts and take at each transition a smaller common implicit neighborhood of its marked point where the nearby zero set is one graph. Both adjacent charts meet that graph in open pieces. These are also regular points in the full three variables since one of the two displayed partials is nonzero. They lie within the fixed holomorphy polydisk in the original variables after undoing the scaling. Thus the zero identity propagates by ordinary holomorphic identity **on the full surface** along this finite chain. There is no need for a uniform thickness in the third variable for these implicit charts.

At the terminal chart we have a point \(t=0,\ b=b_j^*\) of the unscaled rival with nonzero \(b\)-derivative, and \(b_j^*\to0\). The terminal graph in three variables is therefore \(b=\beta_j(a,s')\), holomorphic even in \(t\), since the unscaled equation uses \(a=t^2\). The lifted total vanishes there on both sides of the cover. On the original exterior side this is an analytic transverse zero trace at a nearby point of the very same forbidden ruling, still in the strict gap. Indeed the uniform extension agrees on the original wedge by identity, and the \(b\)-direction is the null line direction there. This contradicts Proposition 387 at the chosen failure. It rules out the unbounded sequence.

Finally the normalized restriction of (2) to the compact real wall of \(A\) is exactly \(R^2>0\), with a positive minimum. Coefficient boundedness and fixed degree give a uniform gradient bound in a fixed compact collar, so the mean value estimate proves (1).

### Appended finite-profile proof, coincident-contact theorem and their dependencies
