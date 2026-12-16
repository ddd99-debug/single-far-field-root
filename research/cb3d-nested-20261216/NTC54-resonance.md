# NTC54-6. Exact localization of all inverse heat harmonics, allowing arbitrary physical critical zeros

The inverse angular heat test of order $m$ has radial power $|w-c|^{-m^2}$. These powers can concentrate on genuine roots. The test has an exact localization, including when the roots are singular. No regularity of all roots, no phase lift and no exclusion of nodal walls is required.

First use the genuine compact shell and let $c\ne0$ be any fixed complex center, in particular $c=1$. Put $h=|w-c|$, $n=(w-c)/h=e^{i\psi}$, $l=in$ and $J=\det D_{(\rho,z)}w$. For an integer $m$ with $|m|\ge2$ set
\[
 \begin{split}
 A_m(\nu;c)&=\int_{\Omega^{\rm mer}}\rho\,h^{-\nu}e^{-im\psi}
                            (|\nabla h|^2-k\rho J)\,d\rho dz,\\
 B_m(\nu;c)&=\int_{\Omega^{\rm mer}}\rho\,h^{-\nu}e^{-im\psi}
                            (h^2|\nabla\psi|^2-k\rho J)\,d\rho dz .
 \end{split}                                                         \tag{1}
\]
The phase is used only for a circle power and its differential away from zero. Ordinary convergence holds for $\Re\nu$ sufficiently small. These functions extend meromorphically to the whole plane, and
\[
          \nu(\nu-1)A_m(\nu;c)=(\nu-m^2)B_m(\nu;c).                    \tag{2}
\]
At $\nu=m^2$ the function $B_m$ has at most a **simple** pole and $A_m$ is regular. Hence
\[
       \boxed{\qquad
       A_m(m^2;c)=
          \frac{\operatorname*{Res}_{\nu=m^2} B_m(\nu;c)}
               {m^2(m^2-1)} .
       \qquad}                                                       \tag{3}
\]
The value on the left uses continuation when the original integral diverges. Only isolated exceptional points of $w=c$ can supply the residue. An ordinary smooth common zero arc of $U-cp$ with nonvanishing gradient supplies none, including at a regular axis endpoint. If $U-cp$ never vanishes in the shell then the absolutely convergent whole sequence $A_m(m^2;c)$ is zero. Formula (3) applies also for critical zeros and for coexisting common arcs and isolated zeros.

## 1. Angular identity before continuation

Let $D=D_\Omega$ be the compact potential of NFA53-1. In the coordinates $\alpha=c+t e^{i\theta}$ the two diagonal entries of $\operatorname{cof}D^2D$ in the radial and tangential directions are $D_t/t+D_{\theta\theta}/t^2$ and $D_{tt}$, respectively. By NFA53-1 (4), integrating these entries against $t^{-\nu}e^{-im\theta}/(4\pi^2)$ in planar area gives (1). The pushforward incorporates all inverse orientations, with $\nabla h$ and $h\nabla\psi$ the two projected physical gradients. Since $c\ne0$, the target potential is locally Lipschitz there by NFA53-4.

Initially take $\Re\nu$ sufficiently negative. Inserting a cutoff near the center, integrating by parts and then removing it gives
\[
 \begin{split}
   4\pi^2 A_m&=(\nu-m^2)\,\mathcal M_m,\\
   4\pi^2 B_m&=\nu(\nu-1)\,\mathcal M_m,\qquad
   \mathcal M_m=\int_0^\infty t^{-\nu-1}
               \int_0^{2\pi}e^{-im\theta}D(c+t e^{i\theta})\,d\theta\,dt .
 \end{split}                                                         \tag{4}
\]
There is no outer term by compact support. This proves (2) on an open half-plane. The issue is to justify continuation through every possible true zero, and especially to rule out a double pole at resonance.

## 2. Elementary local reduction in a meridian

The zero set is compact away from the actual walls since $c\ne0$. Use the real analytic complex Helmholtz solution $V=U-cp$ near that set; the factor $\bar p$ in $w-c$ is analytic and nonvanishing. Real analyticity and nontriviality follow from the actual Helmholtz equation and the zero wall data of $U$ with $c\ne0$. At a positive-radius zero a nontrivial leading scalar component of least order $d\ge1$ has a homogeneous harmonic principal term in two dimensions by the weighted equation. Its restriction to the circle has only simple zeros. At an axis zero use signed meridian coordinates and the true three-dimensional solution. Its leading polynomial is rotationally invariant homogeneous harmonic in three dimensions. On the sphere it is a nonzero multiple of the degree $d$ Legendre polynomial, with nonzero values on the axis and simple zeros at interior polar cosines. The latter facts follow also directly from the Legendre equation by ordinary uniqueness in the interior and the Taylor recursion at each endpoint: a polynomial solution vanishing at an endpoint has every Taylor coefficient zero. One may rotate the phase of the analytic pair by a constant when choosing the scalar component.

Use the signed real blowup of the point, locally $(u,v)\mapsto (u,uv)$ in suitable rotated coordinates or the complementary chart. The coordinate $u$ changes sign through the exceptional line. These are charts of unoriented lines, so a smooth partition in the line direction counts each point off the center once. The area factor is $|u|$. At an axis point reflect the meridian, using weight $|\rho|/2$ in place of $\rho$ and the same expression $k\rho J$ in parentheses, which is even. Thus the weight supplies one extra $|u|$ times a direction factor at an axis zero. A zero of that direction factor is axial, where the leading scalar polynomial is nonzero, so it never meets a direction requiring further resolution. The possibly absolute direction factor in these latter regular charts does not depend on the radial sign.

After extracting $u^d$ from $V$, either the remaining complex factor is nonzero or one is near a simple angular zero of the selected leading component. In that case replace $v$ by the real part $\eta$ of the remaining factor using the analytic inverse function theorem. It takes the form
\[
                   V=u^d\{\eta+i[A(u,\eta)\eta+B(u)]\}
\]
with analytic $A,B$. Smooth nonvanishing Jacobian factors are implicit. The area and the radial weight together have one factor $|u|^b$ with $b=1$ away from the axis and $b=2$ on it.

If $B$ vanishes identically, this is $u^d\eta$ times a nonzero analytic factor. If $B(0)\ne0$ it is already $u^d$ times a nonzero factor in a smaller chart. Otherwise write $B=u^q B_0(u)$, with $q\ge1$ and $B_0(0)\ne0$. Resolve the latter case by the two signed point charts at $(u,\eta)=(0,0)$. In the chart $\eta=u\eta_1$ factor another $u$, increase $b$ by 1 and decrease $q$ by 1. Repeat until the complex factor has no zeros in that chart. In the complementary chart $u=\eta\sigma$ the expression is
\[
    V=\eta^{d+1}\sigma^d
       \{1+i[A(\eta\sigma,\eta)+\eta^{q-1}\sigma^q B_0(\eta\sigma)]\},
 \qquad \text{weight }|\eta|^{b+1}|\sigma|^b .
\]
The remaining complex factor never vanishes. At later complementary steps the same formula uses the then-current $d,b,q$. Thus in every final chart $w-c$ is a product of signed real powers of one or two coordinates times a nonzero analytic factor. For two vanishing coordinates the absolute exponents of the weight are consecutive integers or the pair $(b,0)$ from the case of an exact common branch. In particular they cannot both be odd. The unmodified upper and lower axis cases use the same reflected construction.

All these charts can be chosen on finite covers of the original compact zero set using local compactness and ordinary smooth partitions. At each point the directional analysis just given needs only the finitely many simple roots of a fixed leading polynomial. It also shows directly that away from that point all nearby zeros, if any, are ordinary common branches with nonzero derivative: off $u=0$ they can only occur in a chart with $B$ identically zero, at $\eta=0$. Consequently only finitely many points of the compact zero set can fail to lie on an ordinary common arc of this type. This exceptional set includes isolated intersections of two real zero sets, regardless of rank.

## 3. Poles and the parity test

In any such chart the integrands of (1) become smooth factors entire in $\nu$ multiplied by one or two factors
\[
                |x|^{b-d\nu}\operatorname{sgn}(x)^{dm}.              \tag{5}
\]
Here $d$ is the corresponding exponent of the vanishing coordinate, and $b$ that of the absolute weight. Indeed $h^{-\nu}$ gives the absolute power, the phase power supplies the sign, and the squares of the projected derivatives $|\nabla h|^2$ and $h^2|\nabla\psi|^2$ lose the common sign on projection by the unit vector. The derivatives are taken **before** pulling back, so they are compositions of smooth derivatives with the blowup maps and do not introduce inverse Jacobians. The determinant term also has this property. At the axial directions with a harmless absolute angular factor and nonvanishing leading scalar, only the $u$ variable has a singular Mellin weight and the other factor is independent of its sign.

Taylor subtraction in each signed coordinate gives the meromorphic continuation. On a symmetric interval a Taylor monomial of degree $j$ in (5) contributes a possible pole at $d\nu=b+1+j$, and only if $j+dm$ is even. Indeed the odd part integrates to zero; one can use even cutoffs equal to one near zero. Remainders to arbitrarily high order extend the regular region arbitrarily far to the right, uniformly on compact $\nu$ sets. Two coordinates are handled by subtracting in each with a product cutoff, giving at most two simple factors at any point. At $\nu=m^2$ one would need
\[
                  j=d m^2-b-1,\qquad j+dm\ \text{even}.
\]
Since $m^2+m$ is even this requires $b$ odd. The two exponents $b$ can never both be odd by §2. Hence at resonance there is at most a simple pole. In an ordinary common zero arc chart one may use a real normal zero coordinate directly, with exponent $b=0$ and a nonzero factor. There is no resonant pole anywhere on such an arc. At an ordinary common branch meeting the axis, use the normal zero coordinate and signed radius, preserving the factor $|\rho|$ independent of the normal sign. Indeed the nonzero gradient at the axis points along $z$. This also rules out a resonant pole there.

It follows that $B_m$ has at most the asserted simple pole and that its residue is determined by local charts about the finitely many exceptional points. Equations (2) and (3) now follow by continuation and the fact $m^2(m^2-1)\ne0$. This calculation is an identity for actual fields, not an appeal to the formal use of divergent weights at their zeros.

## 4. Ordinary targets and a separate exterior test crossing the genuine pole

At a regular center $c$ off the axis image, the compact potential is smooth near $c$, by the finite inverse sheets and the Hessian identity. From (4) one gets
\[
  A_m(m^2;c)= -\frac{1}{4\pi^2(m^2)!}
       \int_0^{2\pi} e^{-im\theta}
          (e_\theta\cdot\nabla)^{m^2}D(c)\,d\theta,\qquad
               e_\theta=(\cos\theta,\sin\theta).                     \tag{6}
\]
This is the Taylor coefficient of the resonant order, since the Mellin integral of $t^{m^2-\nu-1}$ has residue $-1$.

For a single actual exterior choose $c\ne0,1$, and use the cofactor Hessian of $D_D$ divided by $4\pi^2$ in place of the stress in defining $A_m,B_m$ by their two projected target entries. The test includes the smooth local angle correction of NFA53-1 wherever necessary, not just the raw inverse sum. The genuine pole at 1 is taken distributionally, with the exact finite part from NTC54-3 (4), differentiating $\Phi$ separately; $\Phi$ is locally Lipschitz there with locally integrable ordinary Hessian off its ray and a locally finite jump on the ray. The test weights are smooth near that pole. At infinity $D_D$ is bounded and has derivatives of first and second order $O(1/|\alpha|)$ and $O(1/|\alpha|^2)$ by the omitted-value formula of NCM36-02 with the small determination of $\arg(\alpha/(\alpha-1))$. At the wall target the Hessian is locally a finite measure by NFA53-8 and the explicit $\Phi$. At $c$ one has the same local analytic inverse description for $U-cp$, with zeros in a compact set off the wall and infinity. It gives an initial strip of positive small $\Re\nu$ of convergence there. The smooth angle correction has at most simple Mellin poles by ordinary polar Taylor expansion.

Consequently (4) for the full exterior holds on a nonempty strip $0<\Re\nu<\epsilon$, and extends by the same local continuation to $\Re\nu>0$. For the integration by parts at $c$, subtract the constant value of $D_D$ in the local cutoff error, which integrates to zero in this nonzero angular harmonic. The remaining error tends to zero by local Lipschitz continuity when $\Re\nu<1$. At infinity the cutoff errors vanish for $\Re\nu>0$. At 1 use the distributional definition, with the potential itself locally integrable. Thus (3) and (6) apply to the full exterior tests with $D_D$ replacing $D$ in (6) for ordinary $c$. Upon subtraction in a true match the common optical correction, genuine pole and remote terms cancel. The compact result of §§1–3 also includes $c=1$, for which there was no individual exterior continuation asserted in this paragraph.

In particular the large sequence of backward heat tests on the **compact difference** can be nonzero only through the specified local residues. It cannot be used as an assumption that negative powers of $h$ give a finite nonzero bulk term of fixed sign. If the residual $U-p$ has no zero in the compact shell, even the entire sequence at the true center 1 vanishes identically by (3). This obstruction still allows large finite-radius signed terms in other tests, and it does not imply a wall exclusion.