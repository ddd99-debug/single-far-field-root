# N-AD. Loss of convexity precisely where the complete projection starts cutting a wall

A countertest for an attempted use of NAD-3 inside a second projection. It holds for each individual true smooth physical obstacle, without a second wall. No global convexity of the body is assumed. The derivative order two matters.

Let $D$ be a bounded legal obstacle and $u$ its actual total for $p=e^{ikd\cdot X}$. Rotate $d$ to $e_3$. Use the notation of NAD-3. For an appropriate physical focus $c$ there is a unique maximum
\[
 X_*=\max_{\bar D} x,\qquad x=|X-c|-d\cdot(X-c)
\]
at a smooth wall point $X_0$ where $q_D\ne0$, with strictly negative restricted Hessian. The focus can be chosen arbitrarily far away. Define the actual **fluid-only** energy
\[
 E^{\rm cut}_2(x)=\int_0^{2\pi}\!\int_{\{a:\ c+\mathcal H(a,\sqrt x e^{i\vartheta})\in G_D\}}
   \sum_{j,l=1}^2 |Q_jQ_l v|^2\,da\,d\vartheta .
\]
These are ordinary fluid derivatives, not distributional second derivatives of a zero extension. By NAD-3 this energy is completely monotone on $x>X_*$. Nevertheless its first derivative has a strict downward jump at $X_*$. Thus it is not even convex across that real face.

## Existence of the maximum

Choose a supporting direction $n$ with $n\cdot d<0$ giving a unique support point of $\bar D$ with positive definite second fundamental form there and with $q_D\ne0$. Here are details of this choice. The support function of the compact set is Lipschitz on bounded sets of directions. At its differentiability points all maximizing points agree, as is seen by directional comparison with each maximizing linear function. Differentiability almost everywhere and homogeneity give uniqueness almost everywhere on the sphere. Regular values of the smooth outward Gauss map have full measure by Sard. At a corresponding support point the semidefinite second fundamental form is therefore definite. The unique maximizer persists for nearby directions by strict Hessian and the gap on the remaining compact set. The support point then varies over an open wall patch by local inversion of the Gauss map. Its true pressure cannot vanish throughout this patch by zero Cauchy uniqueness and the nonzero incident field. This proves the choice.

Set $e=d-2(n\cdot d)n$ and $c=X_0-R e$, with $R$ large. Then $|e|=1$, and at $X_0$ the gradient of $x$ is $e-d=-2(n\cdot d)n$, a positive multiple of $n$. After subtracting its value at $X_0$, this $x$ converges in $C^2$ on the bounded housing to $(e-d)\cdot(X-X_0)$. The strict maximum on the wall persists precisely at the same critical point. There is no interior competing maximum, since the gradient stays nonzero throughout that housing for large $R$. In particular $X_*>0$.

## The missing piece of the actual energy

First fix $\vartheta=0$. Then the map
\[
 (x,a)\longmapsto X=c+(\sqrt x\,a,(|a|^2-x)/2)
\]
is a diffeomorphism for $x>0$ onto the corresponding physical complement of the forward axis ray. In these coordinates the wall is $x=\Xi(a)$ near the contact $a_0$. Write $H=-D^2\Xi(a_0)>0$. The material side is $x<\Xi(a)$. The contact identities are
\[
 v=0,\qquad v_{a_j}=0,\qquad v_x=q_D(X_0)/|\nabla x(X_0)|,\qquad
 Q_jQ_l v=v_{a_ja_l}=v_x H_{jl}
\]
at that point. The first derivative in $x$ uses $\nabla x\cdot X_x=1$. All terms from the first-order multipliers in the two $Q$ derivatives disappear at contact. Thus the summed density has a positive limiting value
\[
 D_0=|q_D(X_0)|^2\|H\|_{\mathrm F}^2/|\nabla x(X_0)|^2.
\]

Use any smooth one-sided extension of $v$ to a small collar to compute an uncut reference integral $E^{\rm ext}_2(x)$ for $x$ near $X_*$. This is only a smooth extension, not a Helmholtz continuation. Outside the compact contact chart the true field remains in the fluid by the unique support gap. The integral is $C^1$ by the smooth collar and the far-end symbol bounds for the annihilating derivatives and their $x$ derivatives. For $x=X_*-\epsilon$ the small removed region at $\vartheta=0$ has area
\[
 |\{a:\Xi(a)>X_*-\epsilon\}|
   =2\pi\epsilon/\sqrt{\det H}+o(\epsilon).
\]
This follows from the quadratic Taylor expansion and scaling by $\sqrt{\epsilon}$. At each other $\vartheta$ the coordinates $a$ are rotated by that angle, and the full sum of squared entries is unchanged because the two derivative indices rotate by the same real orthogonal matrix. Thus
\[
 E^{\rm cut}_2(x)=E^{\rm ext}_2(x)
       -\frac{4\pi^2 D_0}{\sqrt{\det H}}(X_*-x)_+
       +o(|X_*-x|).
\]
The right derivative at $X_*$ is strictly smaller than the left derivative. This is independent of the extension used to calculate the jump.

For a hypothetical strict match take $D=B$ and choose the same focus. In this case $X_A(c)<X_*$ and the true inner field actually supplies the uncut continuation near $X_*$. By NAD-3 its energy is completely monotone there. The positive shell energy on the small complementary cap is exactly what the cut loses. The opposite derivative jump therefore causes no contradiction for the original comparison. It disproves the attempted transfer of complete-slice convexity to fluid-only slices of the second body. The mechanism uses a second-derivative density and a projected supporting point, distinct from the translation reversals in 75-focus-FT2.
