# N436a. The other radial root of the action cannot be a physical inverse sheet

In the axial meridian of a **single actual** obstacle in this stage, write $w=e^{-ikz}U$ and use the current primitive of N176a. On any pair of regular local inverse charts of $w$, suppose their full action gradients $-B_0$ agree as functions of the complex value on an open set, even up to a constant vector. Then the physical radii agree and the two points differ by a constant axial translation on each connected overlap of value charts. In particular two different radial sheets cannot coincide on any open set, nor on a positive-area subset there. This conclusion also holds for comparing the actual field in the shell with the outer one in a proposed match, since these are restrictions of the solution in the own exterior of the inner body.

The requirement involves **both components** and a family of values, stronger than the scalar coincidence on a level in NEM24-2. There is no hypothesis on simplicity of the shell eigenvalue. No single-valued argument or primitive around a torus is used.

## 1. Equations in target coordinates

Rescale lengths by $k$ and take the origin on the axis in the plane $d\cdot x=0$, so $k=1$, $p=e^{iz}$. Write $r=\rho$ here and $R=(r^2+z^2)^{1/2}$. Scaling the primitive by a common constant and changing its additive normalizations have no effect. Use
\[
 K=r^2,\qquad dM=(2rw-ir w_z)\,dr+ir w_r\,dz,\qquad F=Kw-M.
\]
The form is closed by $w_{rr}+w_r/r+w_{zz}+2i w_z=0$. The real vector $F$ is the action gradient in the value $\alpha=w$ from N176a. It will not denote the far-field pattern here. On a regular inverse chart set $X=D_{r,z}w$, $J=\det X$, with real rows in order of real and imaginary parts. Use the cofactor matrix, without transposition. Direct differentiation gives
\[
 D_{r,z}F=KX-r\operatorname{cof}X,\qquad
 A=D_\alpha F=K I-r C,\qquad C=J(XX^t)^{-1},\qquad \det C=1 .
\]
Hence $\det(KI-A)=K$. There is a second identity. Let $\mathcal J$ be counterclockwise rotation by $\pi/2$. From $X^{-1}$ with rows $\nabla_\alpha r,\nabla_\alpha z$ we have
\[
 \nabla_\alpha z=\mathcal J C^{-1}\nabla_\alpha r
       =\tfrac12\mathcal J(K I-\operatorname{cof} A)\nabla_\alpha\log K .
\]
Indeed $C^{-1}\nabla_\alpha r=X(1,0)^t/J=(z_{\alpha_2},-z_{\alpha_1})^t$. In particular
\[
 \operatorname{div}_\alpha[(K I-\operatorname{cof} A)\nabla_\alpha\log K]=0 .       \tag{1}
\]
With $A$ common, equal radii give the claimed translation. Otherwise on a nonempty open patch the second squared radius must be the *other* root of $\det(tI-A)=t$, namely
\[
 D=1+\operatorname{tr}A-K=K+1-r\,\|X\|_{\rm F}^2/J .
\]
It therefore satisfies (1) with $D$ in place of $K$. Pull that equation back by the first chart. Put $L=J(X^tX)^{-1}$. Since $\det L=1$ and $\operatorname{cof}A=K I-(r/J)XX^t$, the pulled conductivity is
\[
 J X^{-1}(D I-\operatorname{cof}A)X^{-t}=(D-K)L+rI .
\]
The sign of $J$ instead of $|J|$ is constant on the chart. We have obtained a single physical differential test
\[
 \operatorname{div}_{r,z}\big[((D-K)L+rI)\nabla_{r,z} D/D\big]=0.                    \tag{2}
\]
After clearing denominators its numerator is real analytic on the whole positive-radius own exterior. That meridian is connected since the connected three-dimensional open exterior admits paths avoiding the axis, and rotation projects them to the meridian. Thus (2) holds wherever $JD\ne0$ and $J\ne0$ with the indicated definition of $D$. It is not necessary to continue the second inverse sheet, join the two original points by a common translation path, or use either wall as an analytic initial surface.

## 2. A meromorphic identity from the pure end

Use polar angle $\theta$ from $+z$, $x=1-\cos\theta$, $\tau=\sin\theta$, and write the actual far end in the form
\[
 w=1+e^{iRx}(a(x)/R+O(R^{-2})),\qquad
 b(x)=a(x)\overline{a(\bar x)},\qquad H=x b(x),\qquad c=b+x b'/2.
\]
Here primes on functions of $x$ are $x$ derivatives. These are entire functions of finite exponential type. Indeed the outgoing layer on the compact smooth boundary has a far amplitude obtained by integrating the pressure against a plane exponential, up to a constant. The axial average gives the entire power series $J_0(r'\sqrt{x(2-x)})$ in the source radius $r'$ times the longitudinal exponential. The integral form of $J_0$ bounds its size by $e^{r'|\sqrt{x(2-x)}|}$. Differentiated asymptotic expansions of the factored amplitude on closed interior angle intervals follow from the same compact outgoing layer and its expansion at $1/R=0$. Here $a(0)\ne0$ by the forward optical identity $4\pi\Im a(0)=\int_{\mathbb S^2}|a|^2$ at $k=1$. This identity also follows by integrating the total current on a large sphere with zero wall flux and evaluating the plane cross terms by angular integration by parts. Vanishing scattering would contradict the zero trace of the nonvanishing plane by exterior uniqueness.

In the meridian $(r,z)$ let $e_R,e_\theta$ be the radial unit vector and increasing-angle unit vector. Then $v=\nabla(Rx)=x e_R+\tau e_\theta$, $u=\tau e_R-x e_\theta$. At interior angles with $bc\ne0$,
\[
 \begin{split}
 J&=\tau c/R^3+O(R^{-4}),\qquad X^t X=b\,vv^t/R^2+O(R^{-3}),\\
 L&=R\,b\,uu^t/(\tau c)+O(1),\\
 D&=R^2 d(x)+O(R),\qquad d=x(2-x)-2H/c .
 \end{split}                                                                    \tag{3}
\]
For the determinant, $J=-(\tau/R)\Im(\overline{w_R}w_x)$, and factoring out $e^{iRx}$ leaves the imaginary part $-(b+x b'/2)/R^2+O(R^{-3})$. The common phase cancels even in the differentiated quadratic quantities. The expression for $L$ uses $L=\operatorname{cof}(X^tX)/J$. The function $d$ cannot vanish identically since $c/H=2/[x(2-x)]$ would imply $b=\mathrm{const}/(2-x)^2$, impossible for an entire function nonzero at zero.

On an open interior interval avoiding these zeros and poles the flux in (2) becomes $R^2 G(x)u+O(R)$ where
\[
 G=(d-\tau^2)\frac b c(2-xd'/d)
   =-\frac{2}{x}\left(\frac H c\right)^2(2-xd'/d).
\]
The error costs $O(1)$ in divergence by the differentiated expansions. The coefficient of $R$ in the divergence is $3\tau G-\partial_\theta(xG)=\tau(2G-xG')$. It vanishes by (2), so $G=C_0 x^2$. Equivalently we have the meromorphic identity on the entire complex plane
\[
           d'/d=2/x+\tfrac{C_0}{2}\,x^2(c/H)^2.                              \tag{4}
\]

## 3. Resolving (4)

If $C_0=0$ then $d=c_0x^2$ with $c_0\ne0$. Thus $H/c=x-\tfrac{1+c_0}2 x^2$ and $b(x)=b(0)/(1-\tfrac{1+c_0}2 x)^2$ by $c/H=1/x+b'/(2b)$. Entireness forces $b$ constant. If $C_0\ne0$, then $H$ has no zero off $0$, for the right side would have a double pole, impossible for a logarithmic derivative. Thus $b$ is zero-free entire of exponential type and $b=b(0)e^{\ell x}$ for some constant $\ell$. To see the last fact directly take an entire logarithm. Its real part has upper bound $C(1+|x|)$, so on each disk centered at zero its average absolute boundary value is $O(1+\text{radius})$ by the mean identity. Fourier coefficients imply that all Taylor coefficients of the logarithm of order at least two vanish. Now
\[
 d=x^2(\ell-1-\ell x/2)/(1+\ell x/2).
\]
If $\ell\ne0$, this has a pole at $-2/\ell$, contradicting (4) there. If $\ell=0$, (4) gives $C_0=0$. In all possible cases $b$ is constant.

It follows that $a$ is zero-free as well. The same logarithm proof and constant modulus on the real interval imply $a(x)=a(0)e^{i\gamma x}$ with real $\gamma$. This is the amplitude of a single outgoing point source on the axis at $z=\gamma$ with nonzero complex strength (absorb the constant phase into that strength). By Rellich uniqueness and continuation throughout the own exterior minus this point, the actual scattered field is that source. It cannot lie in the exterior or on the wall by regularity. Since the incident plane has modulus one, the whole wall must lie on a sphere centered at this point. The embedded full compact wall is the entire sphere by local openness and closedness there. The outgoing field is constant on it and the prescribed plane is not. This contradiction proves the assertion. Positive-area coincidence reduces to open coincidence by real analyticity on inverse charts.

A smooth additional incoming wave would insert a second phase in (3), with cross terms at twice the radial frequency and possibly a different leading determinant order. The meromorphic test (4) has not been obtained in that case. The argument is for the original experiment, without performing an auxiliary scattering measurement.
