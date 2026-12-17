Run_id: 20261217T061215Z_777ed57a5aea. Statement: Let $A,B$ be bounded nonempty connected open materials with connected exteriors and compact connected smooth embedded one-sided full boundaries, $\overline A\subset B$. Both are invariant about the same axis parallel to the unit vector $d=e_z$ and both meet the axis in their open material. Fix any $k>0$. Suppose the full real axisymmetric Dirichlet eigenspace E at $k^2$ on $\Omega=B\setminus\overline A$ has dimension two. In particular this includes the doublet at the N2 spectral position. Use $\gamma_D$ for the material-outward normal derivative from the shell, $\nu=(a,b)$ in $(\rho,z)$ coordinates, $\tau=(-b,a)$, $H=\mathrm{div}_\Gamma\nu$, and $\Lambda_D=X_D+iR_D$ for the three-dimensional outgoing exterior Dirichlet-to-material-normal map separated on smooth real axial data. Write
\[
 L_D r=X_D(br)+Hb r-a\partial_\tau r,\qquad K_D r=kr+R_D(br).
\]
Consider the real map on $E\oplus E$ with values a pair of full smooth wall functions
\[
 \mathcal D(v,w)=\big(L_D\gamma_D v-K_D\gamma_D w\big)_{D=A,B}.
\]
Then its real rank is at least two. Rank exactly two is equivalent to equality of complete complex far fields for the two sound-soft obstacles with the same coefficient-one plane $e^{ikd\cdot x}$ and three-dimensional Sommerfeld outgoing scattered waves. In that case the kernel automatically consists of $(v,Jv)$ for one real $J^2=-I$ on E and both complete imaginary residuals $L_D\gamma_D Jv+K_D\gamma_D v$ vanish. In particular two independent real pairs in the joint real kernel suffice. A nonmatch has rank three or four. This does not assert that rank two occurs or is impossible.. Proof:
# Two walls and just the real residuals

This argument uses the full radiation condition, not a projection of a wall equation onto two modes. We identify $(v,w)$ with $\xi=v+iw\in E_\mathbb C$. The main theorem is at the end. All normal derivatives at a given wall have the same material orientation. The wall operators X and R are first separated on real data and then extended complex linearly.

We use the standard well-posedness and smooth regularity of the outgoing exterior Dirichlet problem on a smooth obstacle with connected exterior at fixed real $k>0$, and Rellich's lemma that an outgoing Helmholtz field with zero far amplitude vanishes outside a large ball. Continuation then gives vanishing throughout the connected exterior. The argument uses no nonresonance assumption.

# Lemma 1. The two interior layers

## statement

Write $S_D r$ for the outgoing single layer with kernel $e^{ik|x-y|}/(4\pi|x-y|)$ on $\Gamma_D=\partial D$. For any $\xi\in E_\mathbb C$ the two layers $S_A\gamma_A\xi,S_B\gamma_B\xi$ agree in A and in the exterior of B. Conversely for real smooth axial loads $e_A,e_B$, equality of $S_Ae_A,S_Be_B$ just in A suffices to give $e_D=\gamma_D z$ for some $z\in E$.

## proof

The shell is connected. The positive-radius meridian of each wall, completed by its endpoints, is a compact connected arc: transverse orbit charts give interval charts off the axis and at the axis points the invariant tangent plane is horizontal, giving half-interval charts. Connectedness follows by projection of the connected wall. The material meets the axis, so the wall has axis points, and the segment between its two endpoints is the axial material interval. Completing the nested wall arcs with the intervening free segments gives the shell a Jordan disk meridian by planar separation. Rotation and addition of the free axis give connectedness. Axial eigenfunctions solve the equation on arbitrary tests by rotational averaging. They are smooth up to both walls.

For a smooth load the layer is continuous across its wall, solves Helmholtz off the wall and has exterior minus interior normal derivative equal to minus the load. Indeed continuity follows by local integrability of the weak singularity, and the jump follows by integration by parts from the distributional source $-r\,dS_D$ and regularity on the two sides. Equivalently one can use the classical single-layer trace and jump theorem on a smooth closed surface with smooth density. The zero extension of $\xi$ from the shell has source $\gamma_A\xi\,dS_A-\gamma_B\xi\,dS_B$ for $\Delta+k^2$. By subtraction and uniqueness for an entire outgoing solution (imaginary flux and Rellich),
\[
 \xi^0=S_B\gamma_B\xi-S_A\gamma_A\xi .
\]
Also each $\gamma_D$ is injective by zero extension through the wall and continuation from zero Cauchy data.

Now take real $e_D$. The imaginary part of the layer difference $S_Be_B-S_Ae_A$ is an entire homogeneous Helmholtz solution, as the sources are real. Vanishing in A gives zero everywhere. The real-valued outgoing difference thus vanishes in the exterior of B: its imaginary flux is zero, so its far field vanishes. The layer difference is zero on both walls by continuity, and is a real axial eigenfunction in the shell, possibly zero. Its derivatives are exactly $e_A,e_B$ by the jumps. This converse is used only with real loads.

# Lemma 2. Differential relation for the residual

## statement

For a smooth complex axial load q put $r=(L_D+iK_D)q$. Then
\[
        (\partial_z-ik)S_D q=-S_D r\quad\hbox{in D}.
\]
If $r=0$ and $q\ne0$, then $S_Dq=c e^{ikz}$ in D for a nonzero complex constant c, and $c e^{ikz}-S_D q$ in the exterior has zero trace and normal derivative q.

## proof

Let Z be the outgoing exterior solution with trace $bq$, so its normal derivative is $-Hbq+a q'-ikq+r$, with prime denoting the derivative along $\tau$. Its zero extension obeys
\[
 (\Delta+k^2)Z^0=(\partial_z-ik)(q\,dS_D)+r\,dS_D.
\]
In fact integration by parts with exterior-domain normal $-\nu$ gives the pairing with a test $\psi$ as the wall integral of $-bq\,\partial_\nu\psi+(-Hbq+a q'-ikq+r)\psi$. In the derivative of the surface distribution the tangential term is obtained from $-\int q\,\nabla_\Gamma z\cdot\nabla_\Gamma\psi$. Here $\nabla_\Gamma z=a\tau$ and $\Delta_\Gamma z=-Hb$ by tangential divergence of $d-b\nu$. Everything is smooth over the poles and no division by a normal component is used. Entire outgoing uniqueness gives $Z^0=-(\partial_z-ik)S_Dq-S_Dr$, proving the formula.

With zero residual, $e^{-ikz}S_Dq$ is independent of z locally in D, and by the axial Helmholtz equation is locally a constant plus a multiple of $\log\rho$ off the axis. In a small ball in the material centered on the axis, smoothness kills the logarithm. Continuation gives the same multiple of the plane throughout the connected material, even if individual slices are disconnected. Continuity and the jump formula give the asserted exterior Cauchy data. If c were zero then outgoing uniqueness would give $q=0$.

# Lemma 3. The rank obstruction

## statement

The joint real kernel, considered as a real subspace of $E_\mathbb C$, lies in a single complex line.

## proof

Write $\mathcal H\xi=(S_B\gamma_B\xi)|_B$. This is a complex-linear injective map. If it vanishes, the exterior single layer has zero trace and hence is zero, so the jump and injectivity of $\gamma_B$ give $\xi=0$. In A this same function equals $S_A\gamma_A\xi$ by Lemma 1.

For $\xi=v+iw$ in the joint real kernel, the residuals for $q_D=\gamma_D\xi$ are $i e_D$ with
\[
 e_D=L_D\gamma_D w+K_D\gamma_D v
\]
real. Apply Lemma 2 on the two bodies and restrict to A. Equality of the undifferentiated layers there gives $S_A e_A=S_B e_B$ in A. By the real converse of Lemma 1 there exists $z_0\in E$ such that $e_D=\gamma_D z_0$. In particular
\[
          (\partial_z-ik)\mathcal H\xi=-i\mathcal H z_0.
\]

If two complex-linearly independent such $\xi$ existed, they would form a complex basis. The full two-dimensional space $\mathcal H(E_\mathbb C)$ on B would be invariant under $\partial_z$. There would then be a nonzero polynomial P with real coefficients annihilating this action, by multiplying the characteristic polynomial by its coefficientwise conjugate. For each real $v\in E$, $\Im S_B\gamma_B v$ is entire, and $P(\partial_z)$ annihilates it first in B and then everywhere by continuation. This forces it to vanish. Indeed writing $\widehat Q(\omega)=\int_{\Gamma_B}e^{-ik\omega\cdot y}\gamma_B v(y)\,dS_y$, the elementary plane average of the sine kernel gives
\[
 \Im S_B\gamma_B v(x)=\frac{k}{16\pi^2}\int_{\mathbb S^2}
                           e^{ik\omega\cdot x}\widehat Q(\omega)\,d\omega .
\]
Injectivity of the Fourier transform on finite measures gives $P(ik\omega_z)\widehat Q(\omega)=0$. The factor vanishes only on finitely many latitudes, and the density is continuous. Thus $\widehat Q=0$.

For all real basis vectors the exterior layer therefore vanishes by Rellich. The full complex image in B has zero Dirichlet trace. This step alone would allow silent interior eigenstates. But the derivative invariance implies that every axial derivative in the image also has zero trace. At a patch where $b\ne0$ (for instance near a pole), the derivative of a zero-trace function along z is b times its normal derivative on the wall, so all these interior functions have zero Cauchy data on an open patch. Extension through that patch and continuation give a zero image, contradicting injectivity. This proves the assertion.

# Theorem. Real joint rank test for the prescribed plane

## statement
Let $A,B$ be bounded nonempty connected open materials with connected exteriors and compact connected smooth embedded one-sided full boundaries, $\overline A\subset B$. Both are invariant about the same axis parallel to the unit vector $d=e_z$ and both meet the axis in their open material. Fix any $k>0$. Suppose the full real axisymmetric Dirichlet eigenspace E at $k^2$ on $\Omega=B\setminus\overline A$ has dimension two. In particular this includes the doublet at the N2 spectral position. Use $\gamma_D$ for the material-outward normal derivative from the shell, $\nu=(a,b)$ in $(\rho,z)$ coordinates, $\tau=(-b,a)$, $H=\mathrm{div}_\Gamma\nu$, and $\Lambda_D=X_D+iR_D$ for the three-dimensional outgoing exterior Dirichlet-to-material-normal map separated on smooth real axial data. Write
\[
 L_D r=X_D(br)+Hb r-a\partial_\tau r,\qquad K_D r=kr+R_D(br).
\]
Consider the real map on $E\oplus E$ with values a pair of full smooth wall functions
\[
 \mathcal D(v,w)=\big(L_D\gamma_D v-K_D\gamma_D w\big)_{D=A,B}.
\]
Then its real rank is at least two. Rank exactly two is equivalent to equality of complete complex far fields for the two sound-soft obstacles with the same coefficient-one plane $e^{ikd\cdot x}$ and three-dimensional Sommerfeld outgoing scattered waves. In that case the kernel automatically consists of $(v,Jv)$ for one real $J^2=-I$ on E and both complete imaginary residuals $L_D\gamma_D Jv+K_D\gamma_D v$ vanish. In particular two independent real pairs in the joint real kernel suffice. A nonmatch has rank three or four. This does not assert that rank two occurs or is impossible.

## proof

Lemma 3 bounds the real nullity by two. If it is two, the kernel is the entire real plane underlying one complex line. For every $\xi=v+iw$ there we also have $i\xi$ in the kernel. Complex linearity of the complete residual then makes both its real and imaginary parts zero at both walls. Choose any nonzero $\xi$ on this line. Lemma 2 at B gives exterior field $cp-S_B\gamma_B\xi$ with $c\ne0$, trace zero and material derivative $\gamma_B\xi$. Join it to $\xi$ on the shell. The traces and normal derivatives agree, so the result solves Helmholtz weakly and then smoothly across B. It is zero on the full A wall. Divide the joined field and the exterior B field by c. Both have exactly the prescribed unit plane and outgoing remainders with identical complete complex far fields, and are the physical totals by uniqueness.

Conversely a match forces equality of totals in the exterior of B by Rellich and continuation. The restriction u of the A total gives a complex shell eigenfunction. Its real and imaginary parts are independent: a real projection vanishing on the shell would vanish throughout the exterior of A, impossible on an unbounded axial ray by the incident sinusoid and decay of the scattered wave. They form a real basis by dimension. On either wall the normal load q is the derivative of the actual total U. The outgoing derivative $(\partial_z-ik)U$ has trace $bq$, normal derivative $-Hbq+a q'-ikq$ by the wall Laplacian formula and tangential differentiation of q. The derivative is outgoing because the plane is annihilated. Thus $(L_D+iK_D)q=0$, putting u and $iu$ in the joint real kernel. Its dimension is exactly two by the lemma, and setting $J(\Re u)=\Im u,\ J(\Im u)=-\Re u$ gives its entire graph and the missing imaginary equations. The rank assertions follow from the real dimension four of the domain.


Use AGENTS.md to verify the above proof for the statement.