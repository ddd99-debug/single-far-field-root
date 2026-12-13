# Every real regular crossing of two inverse conformal quadrics at nonzero frequency

## Statement

Let \(V=\mathbb R\oplus\mathbb R^3\oplus\mathbb R\) with the real form
\[
       \langle (a,x,b),(a',x',b')\rangle=x\cdot x'-ab'-ba',\quad
       Y(x)=(1,x,x^2/2),\quad E=(0,0,1).
\]
Let \(K\) be real, invertible and self-adjoint for this form, without any restriction on its spectral type. Put
\[
      P(x)=\langle KY(x),Y(x)\rangle,\qquad
      Q(x)=\langle K^{-1}Y(x),Y(x)\rangle .
\]
Assume a nontrivial local solution of \((\Delta+k^2)U=0,\ k>0\), vanishes on both full local surface germs at a finite real common point with both gradients nonzero. The same conclusions hold for compatible smooth finite-order jets as specified in Section 3. Then along the crossing arc
\[
        \langle E,KY\rangle\langle E,K^{-1}Y\rangle
                         =\langle E,Y\rangle^2.                       \tag{*}
\]
Moreover at least one of the following must occur.

* \(E\) is an eigenvector of \(K\).
* The arc is contained in a Euclidean straight line on both surfaces.
* The operator has a two-dimensional positive definite eigenspace perpendicular to \(E\), and both surfaces are surfaces of revolution about the same Euclidean line.

In particular a cyclic lift \(Y\) anywhere on the arc forces the first case. Here cyclic means its iterates under \(K\) span all of \(V\). For simple spectrum the hypothesis is impossible, as is also shown below. As a consequence, **two compact connected smooth complete surfaces respectively contained in the two algebraic surfaces, with a regular crossing and a local solution as above**, must be coaxial surfaces of revolution if the form of \(K\) has signature \((3,2)\) up to sign and both surfaces are regular loci of their defining equations throughout. In that consequence the eigenvector case cannot occur. No assertion that arbitrary inverse scattering competitors yield such global surfaces or a regular crossing is made.

## Proof

### 1. Two commuting flows with an optional third root at a pole

All complex pairings are bilinear. At a regular crossing the two vectors \(KY,K^{-1}Y\) are orthogonal in the positive definite space \(Y^\perp/\mathbb R Y\), since \(\langle KY,K^{-1}Y\rangle=0\). They are nonzero there by regularity and the isometric identification with the derivative of the affine lift. In particular the two gradients are perpendicular and the real intersection is an analytic arc.

Take real \(\delta\ne0\) off the spectrum so that \(\langle AY,Y\rangle\ne0\) at the base point for \(A=(K-\delta I)^{-1}\). The expansion at infinity has a nonzero coefficient from \(\langle K^2Y,Y\rangle>0\). Normalize \(\Lambda=FY,\ F=-\langle E,\Lambda\rangle>0\), to have \(\langle A\Lambda,\Lambda\rangle=C=\pm1\). The lifted local three-manifold is cut out by this and nullity. Put
\[
 D(t)=\det(A-tI),\qquad
 \langle(A-tI)^{-1}\Lambda,\Lambda\rangle
       = C\frac{(t-u)(t-v)(t-z)}{D(t)}.                                \tag{1}
\]
The numerator polynomial before cancellation has degree three and leading coefficient \(C\) by expansion at infinity. At the crossing \(u=0,\ v=-1/\delta\), since at these two parameters the inverse operators are \(K-\delta I,\ \delta I-\delta^2 K^{-1}\), respectively. Both roots are simple since the derivative in \(t\) is the squared norm of \((A-tI)^{-1}\Lambda\), positive at these roots by regularity. Thus the third root \(z\) is real and distinct from \(u,v\) but may be a zero of \(D\). All three roots are real analytic locally. The two original sheets are the fixed \(u\) and fixed \(v\) sheets.

For \(i=u,v\) define tangent fields
\[
         X_i=-\tfrac12(A-iI)^{-1}\Lambda .
\]
Tangency follows from (1) at \(i\) and \(A X_i=i X_i-\Lambda/2\). Differentiating (1) along \(X_i\) at fixed \(t\) multiplies its left side by \(-1/(t-i)\) by the resolvent identity. Thus \(X_i(i)=1\) and the other two roots have zero derivative. The fields commute by differentiating their formulas using this observation and commuting the resolvents. Use their flows to extend a coordinate \(s\) on the real crossing, keeping \(s\) fixed along the flows. These give coordinates \(u,v,s\), with \(z=z(s)\). Restrict to a subarc where \(z=s\) or \(z\) is constant. The results for (*) then extend on the original analytic arc by identity.

Write \(d(t)=4D(t)/C\). The metric \(g_0=\langle d\Lambda,d\Lambda\rangle=F^2 g_{\rm eucl}\) is diagonal. The \(u,v\) directions are orthogonal by the difference of the two resolvent identities, and the \(s\) direction is orthogonal to both by differentiating their root equations. The first two diagonal entries are
\[
       (u-v)(u-z)/d(u),\qquad(v-u)(v-z)/d(v)
\]
by the \(t\)-derivatives. In the case \(z=s\) restrict to \(D(z)\ne0\); the same argument with the third flow gives the third entry \((z-u)(z-v)/d(z)\). For constant \(z\) the third entry has form \((z-u)(z-v)/d_*\) with \(d_*\ne0\) constant after reparametrizing \(s\). Indeed the tangential projection of \(A\) on this three-manifold is self-adjoint with eigenvalues \(u,v\) in the first directions, and the third eigenvalue is \(z\): the normal plane is spanned by \(\Lambda,A\Lambda\), and the trace of the normal projection of \(A\) on it is \(L/C\), where
\[
 L=\langle A\Lambda,A\Lambda\rangle
                       =C(\operatorname{tr}A-u-v-z)
\]
by (1) at infinity. To see this trace directly, \(A\) sends the first normal basis vector to the second, and the coefficient at the second for the image of the second is \(L/C\) by pairing with \(\Lambda\). Hence \(A\Lambda_s=z\Lambda_s+h\Lambda\) by pairing with \(\Lambda\) to remove the other normal term. For \(i=u,v\), this gives
\[
 \partial_i g_{ss}=-\langle(A-iI)^{-1}\Lambda_s,\Lambda_s\rangle
                    =-g_{ss}/(z-i)
\]
since the image of \(\Lambda\) under the inverse is perpendicular to \(\Lambda_s\). Integration and rescaling the arc coordinate give the claimed third entry.

The scalar curvature \(S_0\) is affine in \(u+v+z\). In fact the normal Gram matrix in the above basis is \(\left(\begin{smallmatrix}0&C\\ C&L\end{smallmatrix}\right)\). The second fundamental form in orthonormalized coordinate directions is diagonal with pairings \((-1,-i)\) against this normal basis for \(i=u,v,z\), by differentiating orthogonality. By the flat Gauss equation \(S_0\) is twice the sum over unordered pairs \(i,j\) of \(-L/C^2+(i+j)/C\), using the inverse Gram matrix.

### 2. The equation

For \(\Psi=F^{-1/2}U\), the conformal Laplacian identity gives
\((\Delta_0-S_0/8+k^2 F^{-2})\Psi=0\).
This also follows by substituting
\(\Delta_0 h=F^{-2}(\Delta h+\nabla\log F\cdot\nabla h)\) and \(S_0=F^{-2}(-4\Delta\log F-2|\nabla\log F|^2)\).
Take real transverse coordinates \(x,y\) vanishing on the respective walls with \(du/dx=\sqrt{|d(u)|},\ dv/dy=\sqrt{|d(v)|}\), leaving \(s\) unchanged. These letters are local coordinates only. Multiplying the equation by \(u-v\) gives
\[
 (D_x+D_y+b\,\mathcal L_s+W)\Psi=0,\qquad
 D_x=A_1(x,s)\partial_x^2,\quad D_y=A_2(y,s)\partial_y^2 ,
\]
where
\[
 \begin{split}
 A_1&=\operatorname{sgn}(d(u))/(u-z),\qquad
 A_2=-\operatorname{sgn}(d(v))/(v-z),\\
 b&=1/(z-u)-1/(z-v),\qquad W=(u-v)(-S_0/8+k^2 F^{-2}),\\
 \mathcal L_s&=
 \begin{cases}
 d(s)\partial_s^2+\tfrac12 d'(s)\partial_s & (z=s),\\
 d_*\partial_s^2 & (z\text{ constant}).
 \end{cases}
 \end{split}                                                         \tag{3}
\]
Indeed the square root of the metric determinant has the absolute Vandermonde divided by the square roots of the absolute three denominator factors. In each divergence derivative the two differences in the corresponding diagonal coefficient cancel their factors in the Vandermonde. This yields the displayed operators in the chosen coordinates. In particular \(A_1,A_2\) are nonzero with the same sign, \(b_{xy}=0\), and the curvature term of \(W\) has zero mixed derivative.


### 3. The corner calculation at every possible order

Only the formal transverse Taylor series of \(\Psi\) with smooth \(s\)-dependent coefficients is used. We require that it solve (3) coefficientwise, including the displayed equation preceding (3), have zero series on each transverse axis, and not vanish identically on the arc. These are the compatible jets in the statement. For a nontrivial local Helmholtz solution they exist by analyticity and the zero traces. Take the least nonzero transverse degree on the arc and shrink so that its leading coefficient is nonzero throughout. The leading polynomial is killed by the constant transverse operator \(A_1(0,s)\partial_x^2+A_2(0,s)\partial_y^2\) and vanishes on both axes. Scaling the variables makes it a multiple of the sine harmonic of even degree \(2m\), with \(m\ge1\). In particular it is odd in each variable.

Use transverse functions \(p_i(x,s),q_j(y,s)\), for \(i,j\ge1\), with
\[
 p_1=x,\quad D_x p_i=p_{i-1}\quad(i\ge2),\qquad
 q_1=y,\quad D_y q_j=q_{j-1}\quad(j\ge2)
\]
and zero value and first derivative at zero for all higher indices. They are obtained by two integrations at fixed \(s\). Put
\[
 T=C_*(s)\sum_{\substack{i,j\ge1\\ i+j=m+1}}(-1)^i p_i q_j.
\]
Then \((D_x+D_y)T=0\) by telescoping, and the leading polynomial can be matched to that of \(\Psi\) with a nonvanishing smooth \(C_*\), since \(p_i,q_j\) begin in degrees \(2i-1,2j-1\) and the leading harmonic is unique up to scale. The difference \(\Psi-T\) has zero degree \(2m+1\) term: at that order it would solve the homogeneous leading transverse equation with zero traces and odd total degree. At degree \(2m+2\) its term is odd in each variable. Indeed its leading transverse equation has a right side odd in each variable, from the zero-order transverse terms \(b\mathcal L_z+W\) acting in degree \(2m\). The even-even part would be a homogeneous harmonic with zero traces, which cannot be even-even unless zero.

Apply
\[
       \sum_{p+q=m+1,\ p,q\ge0}(-1)^p D_x^p D_y^q
\]
to the equation and evaluate at \(x=y=0\). The two transverse operators commute. Their contributions telescope to pure powers vanishing by the traces. In the remaining terms \(\Psi\) can be replaced by \(T\): the operator has order at most \(2m+2\) and its top derivatives have even orders in both variables, so the difference just described contributes zero. The pure powers acting on the remaining terms vanish also by the traces. At indices \(p,q\ge1\) only the product with \(i=p,j=q\) can contribute, since \(i>p\) or \(j>q\) would require differentiating a factor of order at least \(2p+1\) or \(2q+1\). The two signs cancel.

Here are the individual evaluations. Denote by \(E_p\) evaluation of \(D_x^p\) at \(x=0\), with \(s\) fixed; use \(\widetilde E_q\) for the second variable. Write \(A=A_1(0,s)\). Then
\[
 \begin{split}
 p_p&=c_p x^{2p-1}(1+r_p x+O(x^2)),\\
 c_p&=A^{-(p-1)}/(2p-1)!,\qquad
 r_p=-\frac{p-1}{2}\frac{(A_1)_x(0,s)}{A}.
 \end{split}
\]
Indeed the recursion gives \(r_1=0\) and
\(r_p=(p-1)(r_{p-1}-(A_1)_x/A)/p\). Consequently
\[
 \begin{split}
 E_p p_p&=0,\qquad V_p:=E_p(xp_p)=2p A,\\
 E_p(\partial_s p_p)&=V_p\,r_p',\\
 E_p(\partial_s^2 p_p)&=V_p\big(r_p''+2(c_p'/c_p)r_p'\big).
 \end{split}                                                        \tag{4}
\]
For the last two equations subtract the appropriate multiple of \(p_p\) to remove the lowest term and retain only degree \(2p\). Primes in (4) are \(s\)-derivatives. Use tildes for the corresponding \(y\)-formulas.

For the potential term the result on \(C_*p_p q_q\) is just \(C_* V_p\widetilde V_q W_{xy}\), since the constant and pure terms leave an undifferentiated factor killed by (4), and powers above one in either multiplier variable do not contribute. For \(b\mathcal L_z\) use the same rule, retaining only \(b,b_x x,b_y y\) with coefficients at the corner since \(b_{xy}=0\). For constant \(z\) the tangential term contributes nothing, since \(p_p,q_q\) do not depend on \(s\) and a multiplier would need both variables. For \(z=s\) we spell out the full cancellation. Put \(a=1/(u-s),\ e=1/(v-s)\) at the corner, so \(b=e-a\), and use \(i=p-1,\ j=q-1\) in the next computation. We have
\[
 r_p'=i b_x/2,\quad \widetilde r_q'=-j b_y/2,\quad
 r_p''=i b_x a,\quad \widetilde r_q''=-j b_y e,\quad
 c_p'/c_p=-i a,\quad\widetilde c_q'/\widetilde c_q=-j e .
\]
Divide each evaluation by \(V_p\widetilde V_q\). A first \(s\)-derivative on the two basis factors gives
\(b_x\widetilde r_q'+b_y r_p'=(i-j)b_x b_y/2\);
a term with no derivative on these factors gives zero. For a second derivative on the two factors the three multipliers \(b,b_x x,b_y y\) respectively give
\[
 b_x b_y\left(-b i j/2\right),\qquad
 b_x b_y\big(j(j-1)e+ij a\big),\qquad
 b_x b_y\big(-i(i-1)a-ij e\big).
\]
For example \(E_p(x\partial_s p_p)=V_p c_p'/c_p\), and the mixed first derivatives on the two factors occur with coefficient two. Restoring \(V_p\widetilde V_q=4pq A_1(0,s)A_2(0,s)\), the first derivative contributions vanish in the sum by symmetry, including those multiplying \(C_*'\). So do the second derivative contributions, because in the weighted average on \(i+j=m-1,\ i,j\ge0\) with weights \((i+1)(j+1)\),
\[
              {\rm avg}\big(i(i-1)\big)={\rm avg}\big(j(j-1)\big)
                               =\tfrac32\,{\rm avg}(ij).
\]
Indeed the generating series for the two unnormalized sums with insertions \(i(i-1)\) and \(ij\) are \(6t^2/(1-t)^6,\ 4t^2/(1-t)^6\), respectively. The remaining equation is \(W_{xy}=0\), since \(C_*\ne0\) and the sum of \(V_p\widetilde V_q\) is nonzero.

The frequency is positive, so \(\partial_u\partial_v((u-v)F^{-2})=0\). The flow formulas give \(F_{uv}=-(F_u-F_v)/(2(u-v))\). Hence the last equation is \(F_uF_v=F F_{uv}\). Writing \(R=K-\delta I,\ S=\delta I-\delta^2K^{-1}\) at the corner, we obtain
\[
   \langle E,R\Lambda\rangle\langle E,S\Lambda\rangle
                    =\langle E,\Lambda\rangle\langle E,RS\Lambda\rangle .
\]
Expanding gives (*), which is independent of the scale of the lift.

### 4. Cyclic lifts, including defective eigenvalues

On the seam choose instead the positive real normalization \(X\) of \(Y\) with \(\langle K^2X,X\rangle=1\). Write \(M_j=\langle K^j X,X\rangle\), so \(M_{-1}=M_0=M_1=0\). The four vectors \(K^{-1}X,X,KX,K^2X\) are independent: use the orthogonal spacelike pair modulo \(X\) and \(M_2=1\). They span a nondegenerate space of signature \((3,1)\), by pairing \(X\) with \(K^2X\). The derivative along the normalized arc is nonzero and perpendicular to this space by differentiating all four moments. If \(X\) is cyclic, so are nearby lifts, and \(M_3\) then has nonzero derivative since \(K^3X\) supplies the fifth basis vector. For \(D_K(t)=\det(K-tI)\) the resolvent reads
\[
             \langle(K-tI)^{-1}X,X\rangle
                     =t(t-r)/D_K(t),\qquad r=\operatorname{tr}K-M_3.
\]
This follows by expansion at infinity and \(M_{-1}=0\). Thus \(r\) is a free local parameter. Choose \(r_0\) off the spectrum on the arc and \(X_0=X(r_0)\). Then, with the square root near the identity,
\[
              X(r)=\left((K-rI)(K-r_0I)^{-1}\right)^{1/2}X_0.        \tag{5}
\]
Indeed for the right side the resolvent pairing is obtained by multiplying the previous one at \(r_0\) by \((t-r)/(t-r_0)\), using its vanishing at \(t=r_0\) in the partial fractions. This gives all the moments. The map from a vector to the moments of orders zero through four has invertible derivative at a cyclic vector, so the formula follows locally.

Over \(\mathbb C\) the generalized eigenspaces of \(K\) are mutually orthogonal and nondegenerate by self-adjointness and the primary decomposition. Each is one Jordan block by cyclicity. There can be at most one block of size greater than one, at a real eigenvalue, of size at most three. In fact a nonreal pair with block size \(h\) uses a real space of signature \((h,h)\): real and imaginary parts of a bilinear orthonormal basis of one block are orthogonal of opposite signs since the conjugate space is orthogonal. A real block of size \(h\) has a totally null real subspace of dimension \(\lfloor h/2\rfloor\), namely the image in that block of the nilpotent part to power \(\lceil h/2\rceil\). These statements give the restrictions by the single negative square.

For each eigenvalue \(\alpha\), the component \(X_\alpha(r)\) in (5) is \(\sqrt{\alpha-r}\) times a vector rational in \(r\), by expanding the square root on the nilpotent part. Its values span that entire block. Indeed, writing \(J=K-\alpha I\) on it, after dividing by the radical the successive coefficients of \((\alpha-r)^{-j}\) are
\(\binom{1/2}{j}J^j B\) up to a fixed root choice, with \(B=(K-r_0 I)^{-1/2}(X_0)_\alpha\) cyclic there. Continuation around \(\alpha\) flips only this radical. Consequently the mixed coefficient for any distinct pair of active blocks (nonzero projections of \(E\)) in (*) must vanish, by the independent sign changes. One of any pair, say at \(\beta\), has size one. Dividing by \(\langle E_\beta,X_\beta\rangle\ne0\) gives
\[
         \langle E_\alpha,(\beta^{-1}K+\beta K^{-1}-2I)
                                             X_\alpha(r)\rangle=0 .
\]
The operator is invertible on the \(\alpha\) block, contrary to the span assertion. Thus only one block is active.

For a block of size two or three set \(h_j=\langle E,J^j X\rangle\), where \(J\) acts on that block only and the order-zero term is the pairing there. The condition (*) gives
\[
                 \alpha(h_0 h_2-h_1^2)+h_1 h_2=0 .
\]
From (5), after dividing all \(h_j\) by the same radical and putting \(t=1/(2(\alpha-r))\), these entries have the form
\[
 c_0+c_1t-c_2t^2/2,\qquad c_1+c_2t,\qquad c_2
\]
with \(c_j=\langle E,J^jB\rangle\). The coefficient of \(t^2\) forces \(c_2=0\), then \(c_1=0\); by cyclicity \(JE=0\). In all cases \(E\) is an eigenvector, as claimed.

### 5. The remaining case and Euclidean geometry

Suppose no lift on the arc is cyclic. With the same normalization \(X\), the span of the four displayed vectors at the start of Section 4 is invariant under \(K\). Its orthogonal complement is a spacelike eigenline containing the derivative \(X'\). By continuity its eigenvalue \(\mu\) is fixed on a small connected arc. Thus \(X-X_0\) belongs to \(W=\ker(K-\mu I)\) throughout. This eigenspace has dimension at most two, since on the four-space the operator is cyclic and its complement has dimension one. The derivatives cannot all lie in a fixed line: a nonconstant affine segment parallel to a spacelike vector cannot be null throughout. Hence the derivatives span \(W\) of dimension two.

The two vectors \(B=(K-\mu I)X,\ C_1=(K^{-1}-\mu^{-1}I)X\) are fixed. They form a pair of orthogonal spacelike vectors by the moments and regularity. Put \(h=\langle E,X\rangle\), \(b_0=\langle E,B\rangle,\ c_0=\langle E,C_1\rangle\). Condition (*) is now
\[
                   (\mu c_0+\mu^{-1}b_0)h+b_0c_0=0 .
\]
If \(h\) varies, \(E\) belongs to the common orthogonal complement of \(B,C_1\), as does every \(X\). In the affine chart this means two independent affine linear equations, since the two vectors are perpendicular to \(E\) and their spatial projections are independent by positivity of their Gram matrix. The arc is therefore on a straight line; both polynomials vanish on the whole line.

If \(h\) is constant, \(E\perp W\). Then \(W\) is positive definite unless it contains \(E\), as the radical of \(E^\perp\) is \(\mathbb R E\). In the latter case we already have the first conclusion of the theorem. In the former, spatial projections of an orthonormal basis of \(W\) form a Euclidean orthonormal pair. For each basis vector \(w=(0,a,b)\) the function \(\langle w,Y(x)\rangle=a\cdot x-b\) is the corresponding translated Euclidean coordinate. Rotation of the \(W\) plane fixing its orthogonal complement commutes with \(K\) and fixes \(E\), hence acts in this chart by ordinary rotations about the common zero line of those two coordinates (the third spatial coordinate is unchanged). This proves the third alternative. For simple spectrum a two-dimensional eigenspace is impossible, and no eigenvector can be null since the eigenbasis is orthogonal and the form nondegenerate. Thus that case admits no regular crossing with the specified jets.

### 6. Compact components

A compact connected full smooth surface in the regular part of either defining locus is a whole connected component of that regular part by local charts and closedness. If regular throughout, it cannot contain the crossing arc on a line in case two: follow the line in the regular component, which cannot stop at a finite endpoint by compactness and regularity. In case three, the connected group of rotations preserves each such component.

Finally assume \(E\) is an eigenvector. Scale \(K\) to make \(KE=E\). The general self-adjoint form of this operator is
\[
        K(a,x,b)=(a,Lx+af,b-f\cdot x+ga)
\]
with symmetric invertible \(L\) and real \(f,g\). Its quadratic form has, in addition to the signature of \(L\), one square of each sign by completing the spatial square and using the two remaining variables. Thus \(L\) has both signs. The first equation is
\(x\cdot(L-I)x+2f\cdot x-g=0\).
A compact regular component forces \(L-I\) definite: diagonalize, and if a null direction occurs, there is either a free line or a graph over the other two coordinates. For an indefinite nondegenerate part in three variables, translate to the center. From any regular zero one can unboundedly increase the squared lengths in the rescaled positive and negative groups by equal amounts, preserving the equation and regularity. Since \(L\) has a negative eigenvalue, \(L-I\) must therefore be negative definite. The second equation has quadratic part \(L^{-1}-I\), now indefinite since \(L\) has a positive eigenvalue less than one and a negative eigenvalue. This excludes two compact regular components and completes the proof.

