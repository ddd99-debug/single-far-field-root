# A sector exclusion for the auxiliary homogeneous poles

HM author argument. We use (O2)–(O3) from oblique.md and its bilinear transpose (P2) from oblique-poles.md. The graph in this note has the orthogonal rim geometry of oblique-edge.md, with $f=0$ and $\partial_{n_D} f=1$ on $\partial D$. Write $b=\nabla f$ and $L=\max_{\bar D}|b|\ge1$. No symmetry or slope condition in the interior is imposed.

## 1. Bound

For $\Im k>0$, every pole of the outgoing homogeneous problem (O2) satisfies
$$
              \Re(k^2)>0,\qquad
              |\Im(k^2)|<L\,\Re(k^2).                              \tag{S1}
$$
Equivalently, in the first quadrant the argument of $k$ must be less than $\frac12\arctan L$. At $k=0$ there is no decaying pole. This rules out a closed sector, leaving a neighborhood of the positive real frequency axis where the perturbation in (F1) lies. In particular it cannot be used to discard (F1).

## 2. Harmonic auxiliary graph

Given $\epsilon>0$ small, extend $f$ to a smooth compactly supported function $\tilde f$ on the entire mirror plane, nonnegative outside $D$, with
$$
                  \|\nabla\tilde f\|_\infty\le L+\epsilon.
$$
Indeed use a fixed smooth extension to a narrow outer collar in which the function is positive and strictly increasing along each outward normal. For small $\delta>0$, on its outer side only, compose with a smooth nondecreasing truncation equal to the identity up to height $\delta$ and constant above height $2\delta$, with derivative between zero and one. In the transition the original gradient is bounded by $1+\epsilon$. Cut off the constant plateau by a fixed nonnegative smooth collar cutoff further out, costing $O(\delta)$ slope. The supports and heights can be uniformly bounded. The extended lower domain $\tilde L=\{x<\tilde f(u)\}$ contains the original $L_f$.

On $\tilde L$ take $U=x-v$ harmonic, with $v=\tilde f$ on its graph and $v\to0$ at infinity. For existence use a smooth compact lifting of the trace and the Dirichlet energy orthogonal projection onto the completion of compactly supported smooth interior functions in gradient norm. This completion embeds into $L^6$ by zero extension and Sobolev. The resulting $v$ is smooth up to the smooth boundary. Odd reflection at the flat end gives a harmonic function in a full exterior domain, still in $L^6$. The large-ball mean-value bound gives decay there. In particular the maximum principle yields $\|v\|_\infty\le\|\tilde f\|_\infty$, and the reflected interior gradient estimate gives $\nabla v=O(|X|^{-1})$ uniformly over these extensions. For each extension the decay improves to $\nabla v=O(|X|^{-2})$ by the exterior bound $|v|\le C/|X|$ from comparison with a positive harmonic majorant.

We have $U<0$ in $\tilde L$ since $U$ has zero graph trace and limiting upper bound zero at infinity. Put
$$
 \varphi=U_x,\qquad
 S=\nabla U\otimes e_x-e_x\otimes\nabla U,\qquad
 B=\varphi\,{\rm Id}+S .
$$
By the boundary point lemma $\varphi>0$ on the graph, and $\varphi\to1$ at infinity. The maximum principle gives $\varphi>0$ throughout. On the graph $\nabla_u U=-\varphi\,\nabla\tilde f$. Applying the maximum principle to $(L+\epsilon)\varphi\pm e\cdot\nabla_u U$ for each horizontal unit vector $e$ yields
$$
                      |\nabla_u U|\le(L+\epsilon)\varphi.            \tag{S2}
$$
The columns of $B$ are divergence free, since $\partial_i S_{ij}=-\partial_j\varphi$. For the outward unit normal $\nu=(1,-b)/\sqrt{1+|b|^2}$ on the original graph one has
$$
              \nu^\top B=(\partial_\nu U)e_x^\top .
$$

## 3. Exact weighted identity with no differentiability at the rim

A noninvertible point gives a nonzero outgoing solution $\psi$ of the bilinear transpose problem by the index-zero property. It has zero exterior-plane trace. Its graph condition is $\psi_x=0$ on smooth patches. The full weak form for compactly supported energy tests $w$ with plane trace zero is
$$
 \int_{L_f}(\nabla\psi\cdot\nabla\bar w-k^2\psi\bar w)
        +\int_D \bar w_f\, b\cdot\nabla(\psi_f)=0 ,
$$
where $w_f$ and $\psi_f$ denote graph traces and the last term uses full-plane zero extension and trace duality. The transpose still has the outgoing, odd end. For $\Im k>0$ the solution lies in $H^1(L_f)$ by exponential decay. At $k=0$ the odd decaying harmonic end has order at most $|X|^{-2}$ by its spherical expansion, so the same energy statement applies.

For every fixed extension one can use $w=\varphi\psi$ by cutoff and pass to the entire domain. Integration of the skew term gives exactly
$$
 \int_{L_f} S\nabla\psi\cdot\nabla\bar\psi
  = \int_{L_f}\bar\psi\,\nabla\varphi\cdot\nabla\psi
       +\int_D \varphi\,\bar\psi_f\, b\cdot\nabla(\psi_f).
$$
For a smooth function the identity follows from the skew symmetry, the column divergences and $\sqrt{1+|b|^2}\,\nu^\top S\nabla\psi=\varphi\,b\cdot\nabla(\psi_f)$ on the graph. One may first cut off at infinity, truncate to bounded functions and use logarithmic cutoffs at the rim in the energy norm as in (E1). Then smooth by local approximation away from the rim, preserving the zero plane trace. The volume terms and graph pairing pass by energy continuity. In particular no extra regularity of $\psi_x$ has entered. The weighted identity is therefore
$$
 \int_{L_f}\varphi|\nabla\psi|^2
   +2i\,\Im\int_{L_f}\psi_x\,\nabla_u U\cdot\nabla_u\bar\psi
     = k^2\int_{L_f}\varphi|\psi|^2.                                \tag{S3}
$$
The real part gives strict positivity of $\Re k^2$, since a nonzero constant is impossible. This also excludes zero frequency. Taking the imaginary part, applying (S2) and $2ab\le a^2+b^2$ gives the bound with $L+\epsilon$.

The limiting inequality is strict. In a fixed far ball inside $L_f$ the uniform gradient estimate gives $\varphi\ge1/2$ and $(L+\epsilon)\varphi-|\nabla_u U|\ge1/4$. The integral of $|\nabla\psi|^2$ in this ball is positive by interior analyticity and nonconstancy. Hence there is a uniform positive slack in
$$
   |\Im(k^2)|\int\varphi|\psi|^2
       \le (L+\epsilon)\int\varphi|\nabla\psi|^2 .
$$
The denominator $\int\varphi|\psi|^2$ is uniformly bounded above. Indeed integrate $v_x|\psi|^2$ vertically in the identity $\varphi=1-v_x$, using the uniform supremum bound on $v$, the $H^1$ volume norm and the fixed trace $\psi_f$. Letting $\epsilon\downarrow0$ now proves (S1).

## 4. What happens on the real axis

For real positive $k$ the outgoing fields cease to belong to global $H^1$. With a fixed smooth extension and the FF4 normalization, truncation and the imaginary part instead give
$$
  2\,\Im\int_{L_f}\psi_x\,\nabla_u U\cdot\nabla_u\bar\psi
       =\frac{k}{32\pi^2}\int_{S^2}|F_\psi|^2\,d\omega.               \tag{S4}
$$
In fact the boundary term on a large hemisphere is $\int\bar\psi\,\nu^\top B\nabla\psi$. Since $B-{\rm Id}=O(|X|^{-2})$, its imaginary part tends to the ordinary half-space radiation power. The volume integral on the left converges absolutely by the same decay. Its sign cannot be read from skew symmetry. Even among compactly supported smooth interior trial functions its imaginary part can have either sign. Indeed take $\psi=a(X)e^{\pm iNx}$ with real compactly supported $a$ and
$$
 2\,\Im\int\psi_x\,\nabla_u U\cdot\nabla_u\bar\psi
       =\mp N\int a^2\Delta_u U .
$$
Here $\Delta_u U$ cannot vanish identically on $L_f$. Otherwise $U_{xx}=0$ and each vertical ray with $v\to0$ at its negative end forces $U=x$, which contradicts a nonzero graph. A real cutoff in a sign patch of $\Delta_u U$ gives both signs. This only tests a quadratic-form argument. Such functions do not solve the homogeneous pole problem.
