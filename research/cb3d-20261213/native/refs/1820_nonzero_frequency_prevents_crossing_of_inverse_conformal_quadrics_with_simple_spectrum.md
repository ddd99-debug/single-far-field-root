# Nonzero frequency excludes the crossing of inverse conformal quadrics with simple spectrum

## Statement

Let \(V=\mathbb R\oplus\mathbb R^3\oplus\mathbb R\) with the real form
\[
       \langle (a,x,b),(a',x',b')\rangle=x\cdot x'-ab'-ba',\quad
       Y(x)=(1,x,x^2/2),\quad E=(0,0,1).
\]
Let \(K\) be real, invertible and self-adjoint for this form, with **five distinct eigenvalues over \(\mathbb C\)**. Put
\[
      P(x)=\langle KY(x),Y(x)\rangle,\qquad
      Q(x)=\langle K^{-1}Y(x),Y(x)\rangle .
\]
If these real surfaces meet at a finite real point, no nontrivial local Helmholtz solution at any \(k>0\) vanishes on both complete local surface germs there. In fact one cannot even have smooth compatible Helmholtz jets of finite vanishing order along their intersection with both zero traces, in the precise sense used in Section 3.

There is a global consequence if the quadratic form of \(K\) has signature \((3,2)\) up to sign. If both real surfaces are nonempty, every component of either on the real projective null quadric meets every component of the other. Removing the point at infinity does not destroy this intersection property. Hence if a real analytic original wall is contained in \(Q=0\), the genuine total cannot vanish on even a relatively open patch of \(P=0\) in its own exterior. In particular two real analytic original walls respectively contained in these two surfaces cannot produce identical full columns.

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

The local obstruction concerns a specific pair of algebraic surfaces. No classification of general walls by such pairs is assumed.

## Proof

### 1. Coordinates near a crossing arc

All complex extensions of the form are bilinear. At a common real point \(Y\), the vectors \(KY,K^{-1}Y\) are perpendicular to \(Y\) and orthogonal to each other. In \(Y^\perp/\mathbb R Y\) they are nonzero: an eigenvector cannot be null since the five simple eigenvectors form an orthogonal basis of a nondegenerate complex space. This quotient metric is positive definite. In the real affine chart the derivative lift is isometric onto the quotient. The gradients are therefore nonzero and perpendicular. The individual surfaces are smooth by the same eigenvector argument.

Take a complex orthonormal eigenbasis, with eigenvalues \(\kappa_j\), \(1\le j\le5\); it need not be real. On the complex crossing curve the squares of the homogeneous coordinates satisfy the three linear relations with coefficient rows \(1,\kappa_j,\kappa_j^{-1}\). Every three columns are independent by Vandermonde. Thus the squares lie on a projective line, each vanishes at a distinct point there, and the map to the line is finite-to-one. On any small real crossing arc we can work with all five coordinates nonzero, avoiding finitely many exceptions.

Choose a real \(\delta\ne0\) off the spectrum, and use
\[
    A=(K-\delta I)^{-1},\qquad a_j=(\kappa_j-\delta)^{-1}.
\]
Choose \(\delta\) so that \(\langle AY,Y\rangle\ne0\) at the base point. This is possible by the nonzero residues in the rational function of \(\delta\). Scale \(Y\) by a positive real factor to \(\Lambda\) so that \(\langle A\Lambda,\Lambda\rangle\) is constant, of absolute value one. Write \(F=-\langle E,\Lambda\rangle>0\); thus \(\Lambda=F Y\). The polynomial identity
\[
 \sum_j \frac{\Lambda_j^2}{a_j-t}
             = C\,\frac{(t-u)(t-v)(t-z)}{D(t)},\qquad
                      D(t)=\prod_j(a_j-t)                            \tag{1}
\]
defines the three roots. Its leading constant \(C=\langle A\Lambda,\Lambda\rangle\) follows at infinity from nullity. Along the crossing, \(u=0,\ v=-1/\delta\): the inverse operators at these two parameters are \(K-\delta I,\ \delta I-\delta^2 K^{-1}\), respectively. Each of these roots is simple, since the derivative on the left is the squared norm of \((A-tI)^{-1}\Lambda\), perpendicular to \(\Lambda\) and not parallel to it. The remaining root is real and distinct. None is a pole at the point chosen. These three roots are real analytic nearby, and locally each original wall is just one of \(u=0,\ v=-1/\delta\).

The residues give
\[
                  \Lambda_j^2
              =C\,(a_j-u)(a_j-v)(a_j-z)/\!\prod_{i\ne j}(a_i-a_j).
                                                                         \tag{2}
\]
This formula recovers the lifted point with fixed local signs, showing that the roots form coordinates. In particular \(z\) varies along the crossing. Write \(\lambda_1=u,\lambda_2=v,\lambda_3=z\), \(\Pi_i=\prod_{j\ne i}(\lambda_i-\lambda_j)\) with the last product over the three roots. Differentiation gives
\[
  \Lambda_{\lambda_i}=-\tfrac12(A-\lambda_i I)^{-1}\Lambda,\qquad
  g_0=\langle d\Lambda,d\Lambda\rangle
         =\sum_i \frac{C\Pi_i}{4D(\lambda_i)}d\lambda_i^2
         = F^2 g_{\rm eucl}.
\]
For orthogonality subtract the two zero identities in (1), and for the diagonal differentiate (1) in \(t\). Set \(d(t)=4D(t)/C\). Directly the Laplacian is
\[
     \Delta_0=\sum_i\frac{1}{\Pi_i}
          \left(d(\lambda_i)\partial_{\lambda_i}^2+
                         \tfrac12 d'(\lambda_i)\partial_{\lambda_i}\right).
\]
Indeed in the volume factor the absolute Vandermonde cancels \(\Pi_i\) up to a factor independent of \(\lambda_i\), leaving the square root of \(|d(\lambda_i)|\) in the differentiated coefficient.

The scalar curvature \(S_0\) of \(g_0\) is affine in \(u+v+z\). One verification uses the immersion \(\Lambda\) in the flat space of signature \((4,1)\). Its normal plane is spanned by \(\Lambda,A\Lambda\), with Gram matrix \(\left(\begin{smallmatrix}0&C\\ C&L\end{smallmatrix}\right)\), \(L=\langle A\Lambda,A\Lambda\rangle=C(\sum_j a_j-u-v-z)\) by (1) at infinity. In the orthonormalized coordinate directions the second fundamental form is diagonal with normal pairings \((-1,-\lambda_i)\) in this basis. This follows by differentiating the orthogonality to the two normals and using \(A\Lambda_{\lambda_i}=\lambda_i\Lambda_{\lambda_i}-\Lambda/2\). By the flat Gauss equation \(S_0\) is twice the sum over \(i<j\) of the pairings of the corresponding diagonal normal vectors, each \(-L/C^2+(\lambda_i+\lambda_j)/C\) by the inverse Gram matrix. This proves the assertion.

### 2. The equation and the obstruction we will use

For a solution \(U\) put \(\Psi=F^{-1/2}U\). The conformal Laplacian identity in dimension three gives
\[
                   (\Delta_0-S_0/8+k^2 F^{-2})\Psi=0 .
\]
Equivalently this follows by substituting
\(\Delta_0 h=F^{-2}(\Delta h+\nabla\log F\cdot\nabla h)\) and \(S_0=F^{-2}(-4\Delta\log F-2|\nabla\log F|^2)\).
Take real transverse coordinates \(x,y\) vanishing on the respective walls with \(du/dx=\sqrt{|d(u)|},\ dv/dy=\sqrt{|d(v)|}\), leaving \(z\) unchanged. These letters are local coordinates only. Multiplying the equation by \(u-v\) gives
\[
 (D_x+D_y+b\,\mathcal L_z+W)\Psi=0,\quad
 D_x=A_1(x,z)\partial_x^2,\quad D_y=A_2(y,z)\partial_y^2 ,
\]
where, writing \(\epsilon_i=\operatorname{sgn}d(\lambda_i)\),
\[
 \begin{split}
 A_1&=\epsilon_1/(u-z),\qquad A_2=-\epsilon_2/(v-z),\\
 b&=1/(z-u)-1/(z-v),\qquad
      \mathcal L_z=d(z)\partial_z^2+\tfrac12 d'(z)\partial_z,\\
 W&=(u-v)(-S_0/8+k^2 F^{-2}).
 \end{split}                                                         \tag{3}
\]
In particular \(A_1,A_2\) are nonzero and have the same sign, and \(b_{xy}=0\). The curvature term of \(W\) has zero mixed derivative in \(x,y\).

We prove next that the zero traces and equation along a crossing arc with finite vanishing order imply that \(W_{xy}(0,0,z)\) is a rational function of \(z\) on a smaller arc. This uses no particular order of the leading transverse harmonic. The last local step will contradict this rationality for \(k\ne0\).

### 3. The corner calculation at every possible order

Only the formal transverse Taylor series of \(\Psi\) with smooth \(z\)-dependent coefficients is used. We require that it solve (3) coefficientwise, including the displayed equation preceding (3), have zero series on each transverse axis, and not vanish identically on the arc. These are the compatible jets in the statement. For a nontrivial local Helmholtz solution they exist by analyticity and the zero traces. Take the least nonzero transverse degree on the arc and shrink so that its leading coefficient is nonzero throughout. The leading polynomial is killed by the constant transverse operator \(A_1(0,z)\partial_x^2+A_2(0,z)\partial_y^2\) and vanishes on both axes. Scaling the variables makes it a multiple of the sine harmonic of even degree \(2m\), with \(m\ge1\). In particular it is odd in each variable.

Use transverse functions \(p_i(x,z),q_j(y,z)\), for \(i,j\ge1\), with
\[
 p_1=x,\quad D_x p_i=p_{i-1}\quad(i\ge2),\qquad
 q_1=y,\quad D_y q_j=q_{j-1}\quad(j\ge2)
\]
and zero value and first derivative at zero for all higher indices. They are obtained by two integrations at fixed \(z\). Put
\[
 T=C_*(z)\sum_{\substack{i,j\ge1\\ i+j=m+1}}(-1)^i p_i q_j.
\]
Then \((D_x+D_y)T=0\) by telescoping, and the leading polynomial can be matched to that of \(\Psi\) with a nonvanishing smooth \(C_*\), since \(p_i,q_j\) begin in degrees \(2i-1,2j-1\) and the leading harmonic is unique up to scale. The difference \(\Psi-T\) has zero degree \(2m+1\) term: at that order it would solve the homogeneous leading transverse equation with zero traces and odd total degree. At degree \(2m+2\) its term is odd in each variable. Indeed its leading transverse equation has a right side odd in each variable, from the zero-order transverse terms \(b\mathcal L_z+W\) acting in degree \(2m\). The even-even part would be a homogeneous harmonic with zero traces, which cannot be even-even unless zero.

Apply
\[
       \sum_{p+q=m+1,\ p,q\ge0}(-1)^p D_x^p D_y^q
\]
to the equation and evaluate at \(x=y=0\). The two transverse operators commute. Their contributions telescope to pure powers vanishing by the traces. In the remaining terms \(\Psi\) can be replaced by \(T\): the operator has order at most \(2m+2\) and its top derivatives have even orders in both variables, so the difference just described contributes zero. The pure powers acting on the remaining terms vanish also by the traces. At indices \(p,q\ge1\) only the product with \(i=p,j=q\) can contribute, since \(i>p\) or \(j>q\) would require differentiating a factor of order at least \(2p+1\) or \(2q+1\). The two signs cancel.

Here are the individual evaluations. Denote by \(E_p\) evaluation of \(D_x^p\) at \(x=0\), with \(z\) fixed; use \(\widetilde E_q\) for the second variable. Write \(A=A_1(0,z)\). Then
\[
 \begin{split}
 p_p&=c_p x^{2p-1}(1+r_p x+O(x^2)),\\
 c_p&=A^{-(p-1)}/(2p-1)!,\qquad
 r_p=-\frac{p-1}{2}\frac{(A_1)_x(0,z)}{A}.
 \end{split}
\]
Indeed the recursion gives \(r_1=0\) and
\(r_p=(p-1)(r_{p-1}-(A_1)_x/A)/p\). Consequently
\[
 \begin{split}
 E_p p_p&=0,\qquad V_p:=E_p(xp_p)=2p A,\\
 E_p(\partial_z p_p)&=V_p\,r_p',\\
 E_p(\partial_z^2 p_p)&=V_p\big(r_p''+2(c_p'/c_p)r_p'\big).
 \end{split}                                                        \tag{4}
\]
For the last two equations subtract the appropriate multiple of \(p_p\) to remove the lowest term and retain only degree \(2p\). Primes in (4) are \(z\)-derivatives. Use tildes for the corresponding \(y\)-formulas.

For the potential term the result on \(C_*p_p q_q\) is just \(C_* V_p\widetilde V_q W_{xy}\), since the constant and pure terms leave an undifferentiated factor killed by (4), and powers above one in either multiplier variable do not contribute. For \(b\mathcal L_z\) use the same rule, retaining only \(b,b_x x,b_y y\) with coefficients at the corner since \(b_{xy}=0\). The coefficient of \(C_*''\) vanishes. The coefficient of \(C_*'\), divided by \(V_p\widetilde V_q\), is exactly
\[
                 2d(z)(b_x\widetilde r_q'+b_y r_p').
\]
Indeed a derivative of just one factor requires a linear multiplier in the other variable. From (3) we have \(r_p'=(p-1)b_x/2,\ \widetilde r_q'=-(q-1)b_y/2\). Thus after restoring \(V_p\widetilde V_q=4pq A_1(0,z)A_2(0,z)\) the sum of these coefficients vanishes by exchange of \(p,q\). All terms multiplying \(C_*\) from \(b\mathcal L_z\) are rational in \(z\), by (3)–(4): the values of \(u,v\) and their transverse derivatives here are constants. Since the sum of \(V_p\widetilde V_q\) is nowhere zero, division by it and \(C_*\) proves the required rationality.

### 4. The nonzero frequency term

By (3) and \(k>0\) it follows that
\[
                 \partial_u\partial_v((u-v)F^{-2})                 \tag{5}
\]
at the fixed \(u,v\) must be rational in \(z\). In the orthonormal eigenbasis put \(f_j=-E_j\Lambda_j\), so \(F=\sum_j f_j\). At the corner every nonzero \(f_j\) is a nonzero complex constant times \(\sqrt{a_j-z}\) by (2). At least two occur because \(E\) is null and nonzero. Write \(R_j=(a_j-u)^{-1},\ S_j=(a_j-v)^{-1}\). We have
\[
 F_u=-\tfrac12\sum_j R_j f_j,\quad F_v=-\tfrac12\sum_j S_j f_j,\quad
 F_{uv}=-(F_u-F_v)/(2(u-v)).
\]
Thus (5) equals
\[
        -\frac{3(u-v)}{2F^4}
                 \sum_{i<j}(R_i-R_j)(S_i-S_j)f_i f_j .               \tag{6}
\]
The nonzero pair terms in the numerator have independent sign characters: continuation about \(z=a_j\) flips just the \(j\)-th root. This applies as an identity of algebraic functions from any real arc of regular parameters. In particular the numerator is nonzero, and rationality requires \(F^4\) to have only pair characters.

If at least four terms occur in \(F\), its fourth power has a nonzero character on a subset of four indices, impossible. For two or three terms, the constant character of the fourth power equals
\[
                     3\left(\sum f_j^2\right)^2-2\sum f_j^4 .
\]
It is not identically zero. Indeed the vectors with entries \(f_j^2\) on the nonzero indices depend affinely on \(z\) with two independent coefficient vectors by distinctness of the \(a_j\). Vanishing would make their two-dimensional span totally isotropic for the nondegenerate symmetric matrix \(3\mathbf 1\mathbf 1^t-2 I\) of dimension two or three, contrary to the dimension of its orthogonal complement. This excludes (5) in all cases and proves the local assertion.

### 5. Real components and incidence

The real projective null quadric is a three-sphere: in orthonormal coordinates with metric \(\operatorname{diag}(1,1,1,1,-1)\) set the time coordinate to one. Our affine Euclidean chart omits just the null point \([E]\). Each of the two real zero surfaces is smooth everywhere on this sphere by Section 1. We show that their components all meet under the signature and nonemptiness hypotheses.

If all eigenvalues are real, use a real orthogonal eigenbasis; the four spatial eigenvalues will be denoted by \(a_i'\) and the time eigenvalue by \(t\), taken positive by a simultaneous sign change. In the squared spatial coordinates \(r_i\ge0,\ \sum r_i=1\), the two surfaces are given respectively by
\[
             \sum a_i' r_i=t,\qquad \sum r_i/a_i'=1/t .
\]
At least one spatial eigenvalue is negative by the specified signature. There is one \(p>t\) by nonemptiness of the first surface, and one \(0<q<t\) by nonemptiness of the second (all eigenvalues distinct). On the segment between the \(p,q\) vertices of the simplex the point with first mean \(t\) has reciprocal mean strictly greater than \(1/t\), by strict convexity. On the segment between the \(p\) vertex and a negative vertex the corresponding reciprocal mean is less than \(1/t\), since even \(1/p<1/t\). Both strict tests persist at interior points of the simplex with first mean \(t\), by mixing with a point there having all weights positive. Such a point exists since the two sides of \(t\) are nonempty. Interpolating gives a common point with all coordinates nonzero.

On the sphere each separate equation is a diagonal form with both signs. For sign groups of sizes \(b,4-b\) the locus is a product \(S^{b-1}\times S^{3-b}\): prescribe unit directions in each group, then solve uniquely for their two positive lengths by the form and sphere equations. Thus any choice of a component imposes at most the sign of a singleton group. For the first surface the group below \(t\) has at least two members, so a singleton can only be above \(t\). For the second the group below \(1/t\) has at least two members and a singleton must have \(0<a_i'<t\). The possible sign restrictions use different indices. All choices are therefore met by the common point with suitable independent signs.

Otherwise there is just one nonreal conjugate pair. Indeed its real plane is nondegenerate of signature \((1,1)\) by orthogonality and the simple spectrum (the complex eigenvector is orthogonal to its conjugate, not to itself). The perpendicular space is positive definite. By choosing the phase and length of the complex eigenvector to normalize its bilinear square, the block on this real plane in space-time axes takes the form
\(\left(\begin{smallmatrix}a&b\\-b&a\end{smallmatrix}\right)\), \(b\ne0\).
The three remaining eigenvalues \(p_i\) have both signs because the block contributes one of each to the signature of the form of \(K\). Write the spatial coordinate in the block as \(w\), and the others as \(\sqrt{1-w^2}\,\xi_i\), \(\xi\in S^2\). Neither pole \(w=\pm1\) is on either surface. The equations are
\[
 \sum_i(p_i-a)\xi_i^2+2b w/(1-w^2)=0,\qquad
 \sum_i((a^2+b^2)/p_i-a)\xi_i^2-2b w/(1-w^2)=0 .
\]
Each separately is a graph over the whole two-sphere since \(w/(1-w^2)\) increases from minus to plus infinity. The sum can vanish since the coefficients \(((p_i-a)^2+b^2)/p_i\) have both signs. Choosing such a direction, the first equation fixes \(w\) and the second follows. This finishes the incidence proof. All intersections are transverse curves by Section 1, and removing one point neither disconnects a connected smooth surface nor removes a whole intersection.

A compact connected full wall contained in one of these smooth surfaces is a connected component, by the local manifold charts of the same dimension and closedness. Suppose the actual total for a wall in \(Q=0\) vanishes on an open patch of \(P=0\) in its fluid. The component of \(P=0\) containing the patch meets the wall. Take a path on that surface from the patch up to its first wall meeting. By analytic identity on the surface the total vanishes on the connected exterior portion reached along the path. At the meeting point the analytic zero Dirichlet wall gives analytic extension by analytic boundary regularity. This yields a nontrivial local solution vanishing on both surface germs by identity, a contradiction.

Finally if two original walls lie respectively on these surfaces, transversality at an intersection gives points of the material with wall in \(P=0\) in the own fluid of the other. A path from infinity in the latter connected fluid to such an interior point first reaches the \(P\) wall on an exposed patch. Equality of the full complex columns would give equality on the unbounded common exterior by Rellich and unique continuation, hence the open zero patch just excluded. This argument requires no connectivity of the whole common fluid.

