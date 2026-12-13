# No missed inverse conformal quadric for a complete nonumbilic source wall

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
**Local result.** If a nontrivial Helmholtz solution at \(k>0\) vanishes on both full local surface germs at a finite common real point where both gradients are nonzero, either \(E\) is an eigenvector of \(K\) or the intersection there is a Euclidean straight line. This conclusion also holds for smooth compatible finite-order jets along an arc in the sense of Section 3. There is no restriction on the spectrum of \(K\).

**Global result.** Suppose \(\langle K\cdot,\cdot\rangle\) has signature \((3,2)\) up to sign. Let the entire boundary of a solid \(H\) in the following original problem lie on \(Q=0\), with at least one nonumbilic point (distinct principal curvatures). Then its physical total cannot vanish on a nonempty open regular surface patch of \(P=0\) in its own fluid. No regularity of the defining polynomial on the source wall is assumed. The wall hypothesis follows also if the connected wall is real analytic and just a nonumbilic open patch lies on \(Q=0\), by analytic identity. In particular two complete such inverse walls cannot have the same full complex far field if the \(P\) wall has an exposed regular patch in the unbounded common exterior boundary outside the closed \(Q\) solid.

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

The global result is about this specific algebraic relation between a complete wall and a zero patch. A partial source patch on a general smooth wall is insufficient for the argument. In particular it is not assumed that arbitrary inverse scattering competitors satisfy the algebraic relation.

## Proof

We first derive
\[
        \langle E,KY\rangle\langle E,K^{-1}Y\rangle
                         =\langle E,Y\rangle^2                        \tag{*}
\]
along a regular crossing with the given local solution. We use it to reduce to a null eigenpoint, a straight line, or a common Euclidean rotation axis. A second corner obstruction will deal with the rotation case.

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
Then \((D_x+D_y)T=0\) by telescoping, and the leading polynomial can be matched to that of \(\Psi\) with a nonvanishing smooth \(C_*\), since \(p_i,q_j\) begin in degrees \(2i-1,2j-1\) and the leading harmonic is unique up to scale. The difference \(\Psi-T\) has zero degree \(2m+1\) term: at that order it would solve the homogeneous leading transverse equation with zero traces and odd total degree. At degree \(2m+2\) its term is odd in each variable. Indeed its leading transverse equation has a right side odd in each variable, from the zero-order transverse terms \(b\mathcal L_s+W\) acting in degree \(2m\). The even-even part would be a homogeneous harmonic with zero traces, which cannot be even-even unless zero.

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

For the potential term the result on \(C_*p_p q_q\) is just \(C_* V_p\widetilde V_q W_{xy}\), since the constant and pure terms leave an undifferentiated factor killed by (4), and powers above one in either multiplier variable do not contribute. For \(b\mathcal L_s\) use the same rule, retaining only \(b,b_x x,b_y y\) with coefficients at the corner since \(b_{xy}=0\). For constant \(z\) the tangential term contributes nothing, since \(p_p,q_q\) do not depend on \(s\) and a multiplier would need both variables. For \(z=s\) we spell out the full cancellation. Put \(a=1/(u-s),\ e=1/(v-s)\) at the corner, so \(b=e-a\), and use \(i=p-1,\ j=q-1\) in the next computation. We have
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

If \(h\) is constant, \(E\perp W\). Then \(W\) is positive definite unless it contains \(E\), as the radical of \(E^\perp\) is \(\mathbb R E\). In the latter case we already have the eigenvector alternative. In the former, spatial projections of an orthonormal basis of \(W\) form a Euclidean orthonormal pair. For each basis vector \(w=(0,a,b)\) the function \(\langle w,Y(x)\rangle=a\cdot x-b\) is the corresponding translated Euclidean coordinate. Rotation of the \(W\) plane fixing its orthogonal complement commutes with \(K\) and fixes \(E\), hence acts in this chart by ordinary rotations about the common zero line of those two coordinates (the third spatial coordinate is unchanged). This gives the rotation case. For simple spectrum a two-dimensional eigenspace is impossible, and no eigenvector can be null since the eigenbasis is orthogonal and the form nondegenerate. Thus that case admits no regular crossing with the specified jets.

### 6. A separated metric on the meridian in the remaining rotation case

Keep the case of Section 5 with two-dimensional positive definite eigenspace \(W\perp E\) and constant \(h=\langle E,X\rangle\). Use translated orthonormal coordinates with the common axis as axial coordinate \(\xi\), radius \(\rho\), and angle \(\theta\). The crossing lies away from the axis on an open subarc: the derivatives of \(X\) span \(W\), and the affine normalizing scalar is constant. In fact the \(W^\perp\) component and the length of the \(W\) component of \(X\) are fixed there. Rotations commute with the two flows of Section 1, and preserve the normalization \(\Lambda\). Hence on the crossing the third root \(z\) is constant. The flows preserve the angle, since on \(W\) their matrices are scalar. Thus in \((u,v,\theta)\) the third entry of \(g_0\) is
\[
           F^2\rho^2=\gamma (u-z)(v-z)
\]
for a nonzero constant \(\gamma\), by Section 1 and rotational invariance. Dividing the first two entries by this one gives the meridian metric
\[
 \frac{d\xi^2+d\rho^2}{\rho^2}=
 \frac{u-v}{\gamma (u-z)(v-z)}
 \left(\frac{du^2}{d(u)(u-z)}-\frac{dv^2}{d(v)(v-z)}\right).
\]
Both terms on the right have the required common sign inside the parentheses by positivity. Introduce new coordinates \(x=x(u), y=y(v)\) zero on the respective sheets by integrating the square roots of the absolute values of the two coefficients inside the parentheses, choosing signs for orientation. The result is \(J(dx^2+dy^2)\), where
\[
              J=\frac{\pm1}{\gamma}
                         \left(\frac1{v-z}-\frac1{u-z}\right),
        \qquad J_{xy}=0,\quad J_xJ_y\ne0 .                           \tag{6}
\]
By conformality, the meridian coordinate \(h=\xi+i\rho\) (reusing \(h\) locally) is a holomorphic function of \(w=x+iy\) with nonvanishing derivative, and \(J=|h'|^2/\rho^2\).

We prove that
\[
                          h'^2=p(h)                                  \tag{7}
\]
for a real polynomial of degree at most four. Initially \(p\) is just a holomorphic function by local invertibility. Put \(a=h(w), b=\overline{h(w)}\) and \(q(b)=\overline{p(\bar b)}\). Since \(J_{ww}\) is real by (6), differentiating \(J=-4h'\bar h'/(a-b)^2\) twice and dividing by \(J\) gives
\[
 (a-b)^2p''(a)-6(a-b)p'(a)+12p(a)
   =(a-b)^2q''(b)+6(a-b)q'(b)+12q(b).
\]
Here \(h''=p'/2,\ h'''=p''h'/2\). The equality holds in independent variables by complexification. Three \(a\)-derivatives give \((a-b)^2p^{(5)}(a)=0\), so \(p\) is polynomial of degree at most four. The polynomial identity at \(b=a\) now gives \(p=q\).

### 7. The second meridian resonance

Set \(T=\sqrt{\rho}\,U\). The cylindrical Laplacian and the conformal planar coordinates give
\[
   \left[\partial_x^2+\partial_y^2+k^2 H+
                    J(\partial_\theta^2+1/4)\right]T=0,\qquad H=|h'|^2.
\]
The leading transverse term has the form
\[
  C(\theta)\sum_{i+j=m+1,\ i,j\ge1}
       \frac{(-1)^i x^{2i-1}y^{2j-1}}{(2i-1)!(2j-1)!},\qquad m\ge1,
\]
by the same harmonic argument as in Section 3, after shrinking to a nonzero leading coefficient. Its successor of degree \(2m+1\) vanishes by harmonicity and the traces. Split the equation as
\[
            (D_x+D_y+k^2 M)T=0,\quad
     M=H(x,y)-H(x,0)-H(0,y)+H(0,0).
\]
Here \(D_x\) is \(\partial_x^2\) plus the terms of the potential and angular part depending on \(x\) alone, and \(D_y\) likewise, assigning constants once. This is possible by (6). They commute and preserve the traces on the other axis. For every \(n\) telescoping gives at the corner
\[
           \sum_{r+s=n}(-1)^r D_x^r D_y^s(MT)=0                     \tag{8}
\]
since \(k>0\). At \(n=m+1\) only the top transverse derivatives on the lowest product term of degree \(2m+2\) can contribute. This gives \(H_{xy}=0\), since its multiplier after division by \(C(\theta)\) is the strictly positive sum of \((2i)(2j)\).

At \(n=m+2\) again only the highest transverse derivatives contribute, since \(MT\) now starts in degree at least \(2m+3\), and lower terms of the operators lose at least two transverse derivatives. The degree \(2m+4\) term comes only from the quartic of \(M\) times the leading harmonic. The monomial \(x^2y^2\) gives zero by parity. For \(x^3 y\) the contributing indices are \(r=i+1,s=j\), with negative sign and factor \((2i)(2i+1)(2i+2)(2j)\) after division by \(C(\theta)\). For \(xy^3\) the sign is positive and the factors exchanged. Hence
\[
                       H_{xxxy}=H_{xyyy}.                             \tag{9}
\]
All evaluations are at \(w=0\). Neither separation into global angular modes nor an axial incidence assumption was used.

The first condition \(H_{xy}=0\) says \(h'''/h'\) is real, by differentiating \(H=h'\bar h'\). The second says \(h^{(5)}/h'\) is real: \(\partial_x\partial_y(\partial_x^2-\partial_y^2)=2i(\partial_w^4-\partial_{\bar w}^4)\). Translate the axial origin so \(h(0)=i\rho_0\), \(\rho_0>0\). The new polynomial in (7) is again real. Since \(p''(i\rho_0)\) is real, its parent polynomial \(p\) has zero cubic coefficient. Write
\(p(a)=A a^4+B a^2+C_1 a+D\).
Differentiation of (7) gives
\[
 \frac{h^{(5)}}{h'}=\tfrac12 p''''p+\tfrac34 p'''p'+\tfrac14(p'')^2.
\]
Its imaginary part at the base point is \(30 A C_1\rho_0\), so \(A C_1=0\). If \(C_1=0\), then \(h'^2\) is real there and \(h''\) is purely imaginary. For real \(h'\) this forces \(J_x=0\), and for purely imaginary \(h'\) it forces \(J_y=0\), directly from \(J=|h'|^2/\rho^2\). This contradicts (6). Therefore \(A=0\) and \(C_1\ne0\).

### 8. The quadratic and linear possibilities force a null eigenpoint

The real meridian curves through the crossing are obtained with \(y=0\) or \(x=0\). On them the coordinate function \(h\), as a function of the one real variable, satisfies respectively \(h''=B h+C_1/2\) or \(h''=-B h-C_1/2\), now with ordinary derivatives in that variable. If \(B\ne0\), use the curve with positive coefficient of \(h\). On that curve
\[
          h(s)=-C_1/(2B)+L e^{\sqrt{|B|}s}+M e^{-\sqrt{|B|}s}
\]
for complex constants \(L,M\). Since \(\Re h(0)=0\), at least one of \(L,M\) has nonzero real part. At the corresponding infinite end both \(|\xi|\) and \(|h|\) grow with the same exponential scale. If \(B=0\) take the first curve. Then \(h(s)\) is quadratic with real nonzero leading coefficient, so \(|\xi|\) and \(|h|\) again grow comparably.

By rotation invariance the polynomial defining the relevant wall on its meridian has the form
\[
    c_4(\xi^2+\rho^2)^2+c_3\xi(\xi^2+\rho^2)
                             +\text{terms of degree at most two}.
\]
This follows by expanding the quadratic lift, also after translating the coordinates. It vanishes on the local curve, so by real analytic identity it vanishes on the entire displayed parametrization, allowing signed \(\rho\). Growth first gives \(c_4=0\), then \(c_3=0\). In the original coordinates the whole quartic and cubic parts therefore vanish too. For either operator \(K_*=K\) or \(K^{-1}\) this means \(\langle K_*E,E\rangle=0\) and \(\langle K_* E,(0,x,0)\rangle=0\) for all \(x\), by expansion of the lifted polynomial. Thus \(E\) is an eigenvector of \(K_*\), hence of \(K\). This proves the local result.

### 9. Regularity of a complete nonumbilic source wall

Work on the real projective null quadric. A singular point of either defining equation there is exactly a real null eigenline of \(K\), since the differential of the form on the null cone vanishes precisely when the image is proportional to the argument. The same holds for \(K^{-1}\).

We show the given connected source wall avoids all such points. For this argument put a purported singular point at the origin by Euclidean translation in the physical chart. The polynomial of the source there has the form
\[
             x^t M x+2|x|^2 l\cdot x+c|x|^4
\]
by its zero value and differential. The tangent plane at the origin is totally null for the symmetric matrix \(M\). Thus either \(M=0\), it has rank one, or it has rank two and is indefinite. If \(M=0\) the locus is a point and a plane or sphere at most, since the equation is not identically zero (the signature excludes a scalar operator). Otherwise the tangent plane contains \(\ker M\). Substitution of a smooth curve on the wall with initial velocity \(v\in\ker M\) in the cubic order gives \(l\cdot v=0\); hence \(l=M a\). Completing the square gives
\[
            (x+a|x|^2)^t M(x+a|x|^2)+C|x|^4.
\]
For rank one this either has no punctured zeros or factors into real equations linear in \(x\) and \(|x|^2\), up to a constant. For rank two the first term in the displayed expression is the product of independent linear forms in \(x+a|x|^2\). Use these two forms as local coordinates \(X_1,X_2\) and a third independent coordinate \(X_3\). The wall is tangent, say, to \(X_1=0\), hence a graph over \(X_2,X_3\). Setting \(X_2=0\) and \(X_3\ne0\) forces \(C=0\). Thus again the original polynomial factors globally. In each case a wall would lie in finitely many planes, spheres and points. The relative interiors of its intersections with those closed sets have dense union (the remaining parts are in finitely many relative boundaries of closed sets). The wall would therefore be everywhere umbilic by continuity, a contradiction.

The wall is consequently a connected component of the regular part of \(Q=0\) in the projective null quadric by compactness and the local charts of equal dimension. In particular it is real analytic.

### 10. Real component incidence when there is no real null eigenline

The real projective null quadric is a three-sphere: in orthonormal coordinates with metric \(\operatorname{diag}(1,1,1,1,-1)\) set the time coordinate to one. Our affine Euclidean chart omits just the null point \([E]\). Each of the two real zero surfaces is smooth everywhere on this sphere by the eigenline criterion. We show that their components all meet under the signature and nonemptiness hypotheses.

A nontrivial real Jordan block would give a real null eigenvector by taking the last nonzero iterate of a chain of length at least two under the nilpotent part and pairing it with itself. A nonreal pair has total real dimension two by the signature argument of Section 4. If all eigenvalues are real, the eigenspaces are nondegenerate and definite (otherwise there is a real null eigenvector), so use a real orthogonal eigenbasis; the four spatial eigenvalues will be denoted by \(a_i'\) and the time eigenvalue by \(t\), taken positive by a simultaneous sign change. In the squared spatial coordinates \(r_i\ge0,\ \sum r_i=1\), the two surfaces are given respectively by
\[
             \sum a_i' r_i=t,\qquad \sum r_i/a_i'=1/t .
\]
At least one spatial eigenvalue is negative by the specified signature. There is one \(p>t\) by nonemptiness of the first surface, and one \(0<q<t\) by nonemptiness of the second (no spatial eigenvalue equals the time eigenvalue). On the segment between the \(p,q\) vertices of the simplex the point with first mean \(t\) has reciprocal mean strictly greater than \(1/t\), by strict convexity. On the segment between the \(p\) vertex and a negative vertex the corresponding reciprocal mean is less than \(1/t\), since even \(1/p<1/t\). Both strict tests persist at interior points of the simplex with first mean \(t\), by mixing with a point there having all weights positive. Such a point exists since the two sides of \(t\) are nonempty. Interpolating gives a common point with all coordinates nonzero.

On the sphere each separate equation is a diagonal form with both signs. For sign groups of sizes \(b,4-b\) the locus is a product \(S^{b-1}\times S^{3-b}\): prescribe unit directions in each group, then solve uniquely for their two positive lengths by the form and sphere equations. Thus any choice of a component imposes at most the sign of a singleton group. For the first surface the group below \(t\) has at least two members, so a singleton can only be above \(t\). For the second the group below \(1/t\) has at least two members and a singleton must have \(0<a_i'<t\). The possible sign restrictions use different indices. All choices are therefore met by the common point with suitable independent signs.

Otherwise there is just one nonreal conjugate pair. Indeed its real plane is nondegenerate of signature \((1,1)\) by orthogonality and the fact the pair has total real dimension two (the complex eigenvector is orthogonal to its conjugate, not to itself). The perpendicular space is positive definite. By choosing the phase and length of the complex eigenvector to normalize its bilinear square, the block on this real plane in space-time axes takes the form
\(\left(\begin{smallmatrix}a&b\\-b&a\end{smallmatrix}\right)\), \(b\ne0\).
The three remaining eigenvalues \(p_i\) have both signs because the block contributes one of each to the signature of the form of \(K\). Write the spatial coordinate in the block as \(w\), and the others as \(\sqrt{1-w^2}\,\xi_i\), \(\xi\in S^2\). Neither pole \(w=\pm1\) is on either surface. The equations are
\[
 \sum_i(p_i-a)\xi_i^2+2b w/(1-w^2)=0,\qquad
 \sum_i((a^2+b^2)/p_i-a)\xi_i^2-2b w/(1-w^2)=0 .
\]
Each separately is a graph over the whole two-sphere since \(w/(1-w^2)\) increases from minus to plus infinity. The sum can vanish since the coefficients \(((p_i-a)^2+b^2)/p_i\) have both signs. Choosing such a direction, the first equation fixes \(w\) and the second follows. This finishes the incidence proof. All intersections are transverse curves by Section 1, and removing one point neither disconnects a connected smooth surface nor removes a whole intersection.

### 11. Real component incidence with a real null eigenline

Choose one such line as the point omitted in a new affine chart. This is a choice of basis for the incidence calculation only, with no transformation of the Helmholtz equation. A real null vector can be completed by a second null vector pairing to \(-1\) and an orthonormal basis of their positive complement. In this basis, after scaling \(K\) to have eigenvalue one on the chosen line, the self-adjoint form is
\[
             K(a,x,b)=(a,Lx+af,b-f\cdot x+ga)
\]
with \(L\) real symmetric invertible. Its quadratic form has, besides the signature of \(L\), one square of each sign by completing the spatial square. Thus \(L\) has eigenvalues of both signs. Orthogonal rotation and translation diagonalize \(L\) with eigenvalues \(l_j\) and allow \(f\) to have components only where \(l_j=1\). Indeed translating the chart by \(v\) changes \(f\) by \((L-I)v\). The two equations, for \(P\) then \(Q\), are now
\[
   \sum_j(l_j-1)x_j^2+2f\cdot x-g=0,\qquad
   \sum_j(1/l_j-1)x_j^2-2f\cdot x+g+|f|^2=0.                         \tag{10}
\]
The compact source wall misses the omitted point by Section 9 and stays compact in this chart. If \(f\ne0\), the second equation is a graph along \(f\) with no compact component, impossible. With \(f=0\), the matrix of its quadratic part must be definite. Otherwise a zero direction gives a free line of regular points from any regular point; for a nonsingular indefinite matrix one can increase the squared lengths of both rescaled positive and negative groups by equal amounts unboundedly while preserving the equation and regularity. The presence of a negative \(l_j\) therefore forces the second matrix to be negative definite, \(g>0\), and every positive \(l_j\) to exceed one.

Thus the source is the entire ellipsoid
\[
    \sum_j(1-1/l_j)x_j^2=g,
\]
and \(P=0\) is the smooth hyperboloid \(\sum_j(l_j-1)x_j^2=g\). Each hyperboloid component meets the ellipsoid. More explicitly, put
\[
    X_j=\sqrt{l_j-1}\,x_j \ (l_j>1),\qquad
    Y_j=\sqrt{1-l_j}\,x_j \ (l_j<0)
\]
in this calculation only. Parametrize by \((X,Y)=(\sqrt{g+|Y|^2}\,\omega,Y)\) with \(\omega\) in the unit sphere of the positive group. For \(Y=0\) the ellipsoid's left side is \(\sum X_j^2/l_j<g\). Increasing \(|Y|\) along any ray with \(\omega\) fixed, that side is
\[
                     \sum X_j^2/l_j+\sum Y_j^2/|l_j| ,
\]
strictly increasing to infinity. This proves incidence. Both regular loci meet orthogonally whenever they meet, by Section 1. If the physical infinity differs from the point omitted here, deleting it from the hyperboloid does not disconnect any component and cannot remove an intersection curve. In the special case where \(E\) itself is an eigenvector, choose the original infinity as omitted point. In this physical chart every exterior point of the hyperboloid can then be joined to physical infinity within the exterior part by the same increasing ray.

### 12. Application to the physical total

If \(E\) is an eigenvector, the escape just proved contradicts the existence of the missed patch, since real analytic identity on its exterior hyperboloid component propagates the vanishing along that ray, whereas the modulus of the physical total tends uniformly to one at infinity.

In every other case Sections 10–11 give a path on the regular part of \(P=0\) from the patch to the source wall in the finite real chart. Stop the path at its first wall meeting. By real analytic identity on the surface, the total vanishes on the connected exterior portion reached up to that meeting. The analytic zero Dirichlet wall gives local analytic extension of the total by analytic boundary regularity for the Helmholtz equation, so both local surface germs are zero by analytic identity. The local result gives a straight line arc of intersection. Both polynomials then vanish on the whole straight line. The source wall must contain that line: the set of its points on the line is closed and open in the line, since the wall is compact and is locally all of \(Q=0\) around each of its points. This contradicts boundedness. Finally, equality of complete complex columns would give equality of totals in the unbounded common exterior by Rellich and unique continuation, hence precisely the forbidden zero trace on the indicated exposed patch. This completes the proof.

