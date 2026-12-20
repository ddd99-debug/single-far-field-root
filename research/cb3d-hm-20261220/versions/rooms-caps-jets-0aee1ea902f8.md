# Two exact crossing jets of any prescribed finite length on the same radiating mirror experiment

HM author proof. This variant of [rooms-caps-mask.md](rooms-caps-mask.md) changes the jets that force the rank-one argument of [rooms-caps-rank.md](rooms-caps-rank.md). It uses honest standing sources strictly in the common material and solves the full pressure and aperture equations under the same mixed-incidence qualification. A real traveling plane alone still fails the full pressure test. We do not infer the complete incidence rank of these new pairs from the old jets.

## 1. Strengthening and scope

Write $e=e_z$. There is a fixed translated bounded housing and a fixed smooth crossed template. For each $0<\eta<1$ and integers $L\ge1$, $j_*\ge5$ one can find there an analytic legal pair $B=MA$, $JA=A$, without any open rotational patch, with both exact fixed crossing circles, one bounded common fluid and the following simultaneous properties.

* A mixed incident measure
\[
            \alpha=\delta_e+\delta_{-e}+h\,d\omega,\qquad
                           h\in C^\infty(S^2;\mathbb C)
\]
agrees with $\delta_e$ on $\omega_z>\eta$ and has exactly its moments through degree $L$ at the fixed global origin. Its complete physical FF4 patterns are equal and nonzero. Both true totals are restrictions of one real $M,J$-even field, supplying the exact hidden return with zero aperture derivative. The hidden Dirichlet mode is positive up to sign and simple.
* At each of the two fixed radii $R_i=r_i,R_o=r_o$ the lower physical sheet has jets through order $j_*$, including tangential derivatives of those coefficients, exactly those of
\[
         x=\sigma_R\,\frac{r^2-R^2}{2R},
                \qquad \sigma_{R_i}=-1,\quad \sigma_{R_o}=1 .     \tag{U1}
\]
Here $r$ is measured in the mirror plane relative to the common fixed center of the circles. All the exposed compatibility equations (R1) in the rank note become identically zero. At **both** circles two independent entire real $M,J$-even Helmholtz solutions can satisfy the finite wall jets simultaneously. They can even be taken as regular smooth-density Herglotz waves. These latter fields serve as finite tests, without a claim that their entire traces on the walls vanish.
* The bodies can lie arbitrarily close in $C^1$ to the fixed template, with fixed positive lower bounds on hidden volume, asymmetric volume and aperture area. For the original unit pure traveling plane, the actual pressure stays positively separated on the entire return space as in (C6) of [rooms-caps.md](rooms-caps.md). The true FF4 discrepancy stays bounded below. The factorial lower bound (P3) on the correction cost remains valid.

In particular the elementary exposed-jet reason for ruling out two independent matching phases has been removed through any preassigned finite order. No uniform high-order control of the geometries is asserted. The example does not replace the opposite atom with a smooth correction or furnish two exact hidden modes on a nonsymmetric geometry.

## 2. Scalar template and the model jets

Use the scalar version (P4) of rooms-caps-mask.md with the sole change of the perturbation term to
\[
                       \epsilon(s-a)^3(s-b)^3\,\delta z^2.
\]
In these local coordinates $s=\delta r^2$, $a=1,b=2,c=3$. The leading coefficient of the double zero at each circle is now constant, say $C_R>0$ in the physical coordinate $t=r-R$. The ratio of the cubic to the quadratic coefficient at the inner circle is nonconstant in angle, due to the added cubic with factor $a\cos^2\phi$ there. Thus the same root-jet and width argument as in §6 of rooms-caps.md excludes any rotational symmetry for fixed sufficiently small nonzero $\epsilon$. The unchanged leading coefficient and the simple portions retain all the topology and the first-root positivity of the scalar construction. Fix these choices, including $\delta$, with the stable pressure gap. Let $W$ denote the resulting real $M,J$-even scalar Helmholtz solution. Its transverse data have only orders zero and two.

At a crossing of radius $R$ use
\[
      u=\sqrt{x^2+r^2}-x,\quad v=\sqrt{x^2+r^2}+x,\quad
                       (y,z)=r(\sin\phi,\cos\phi).
\]
The two sheets in (U1) and their reflections are $u=R$ and $v=R$. The scale factors from $x=(v-u)/2,\ r=\sqrt{uv}$ give the Euclidean Laplacian
\[
  \frac4{u+v}\big[\partial_u(u\partial_u)+\partial_v(v\partial_v)\big]
                                +(uv)^{-1}\partial_\phi^2 .
\]
Let $P_{m,R}(\xi)$ solve
\[
 (\xi P')'+(\xi/4-m^2/(4\xi))P=0,\qquad P(R)=0,\quad P'(R)=1.
\]
The functions $P_{m,R}(u)P_{m,R}(v)\cos(m\phi)$ are real analytic Helmholtz germs even under both reflections, vanishing on both model sheets. This is the local parabolic test of the HM geometry notes. The target radial data for our **actual scalar total**, before final multiplication by its large amplitude, are
\[
                        C_R P_{0,R}(r)^2 .                        \tag{U2}
\]
They already agree with $W(0,r,\phi)$ through order two. We require agreement through $p=j_*+1$.

Matching the plane jets through $p$ matches all transverse jets of the even solutions through degree $p$ by the recurrence
$\partial_x^{2k}=(-1)^k(1+\Delta_{y,z})^k$ on the plane, with all tangential derivatives retained. Since the coefficient of $x^2$ is nonzero, the implicit roots in $x^2$ then agree through degree $p$ in $t$. Equivalently, substitute the model root to obtain an error $O(t^{p+1})$ and use the nonzero derivative in $x^2$. The signed roots agree through degree $p-1=j_*$, proving the desired rule for translating these data to (U1).

## 3. Interpolation at two scales

Retain the operators $S,A,\mathcal H$ of (P5), with angular Fourier coefficients as there. Write $\mathcal R_p$ for the values and derivatives of radial orders $0,\ldots,p$ at **both** radii. Use a fixed compact interval $K\subset(R_i,R_o)$ whose interior contains $\sqrt{R_i R_o}$. First choose the main rows on source circles in $K$. We need the following versions of §§3–5 of the mask note.

1. For $2(p+1)$ fixed distinct radii chosen in $K$, with half on each side of $\sqrt{R_iR_o}$, there is a solve $D_0$ satisfying $\mathcal R_p(\mathcal H\mu+S D_0\mu)=0$ for every real-form symmetric incident measure $\mu$. The directional output bound of that note may use an exponential type independent of $p$.
2. For any $L$ and the fixed translation the map $\mathcal M A$ on finite additional sources in $K$ with $\mathcal R_pS\lambda=0$ is onto the invariant Hermitian moment space. Here $\mathcal M$ includes the translation factor. Write $B_0$ for a finite linear right inverse there. All of (P7)–(P8) remain applicable with these solves.

We verify the changes. For fixed angular order $n$ the cosine kernel $L_n(r,c')$ of §3 of the mask note satisfies at either endpoint $R$, for fixed $d>0$ and inward choice of signs,
\[
 \begin{split}
 L_n(R,R\pm h d)&=(\pi R)^{-1}\log(1/h)+O(1),\\
 h^j\partial_r^j L_n(R,R\pm h d)
            &\longrightarrow (j-1)!\big/[\pi R(\pm d)^j],
                    \qquad 1\le j\le p.                           \tag{U3}
 \end{split}
\]
Indeed the leading logarithm is from the integral of the reciprocal square root in the coordinate $v=2\sin(\phi/2)$ as in that note. Its leading singularity at $r=c'$ is $-(\pi\sqrt{r c'})^{-1}\log|c'-r|$. After symmetrization the numerator and Jacobian error vanishes to order two jointly in $v,c'-r$. Its integrated $j$th derivative costs at most $C_{j,n}\int_0^{d_0}(|c'-r|+v)^{1-j}dv$ for a fixed local cutoff $d_0$, by differentiation of the inverse square root and the analytic numerator. This is lower order for each fixed $j\ge1$. The complementary arc stays smooth. Formula (U3) proves independence of all $2(p+1)$ row functions in $c'$ by successively testing the largest singularity at either endpoint. Analyticity and Baire therefore allow simultaneous invertibility at every $n$ in the indicated split of radii. It also proves assertion 2 by exactly the endpoint argument with $Z_g$ in §4 of the mask note. All moments are taken in the same real form.

For the type in assertion 1, apply the high-$n$ cosine asymptotic of the same note, valid in every fixed differentiability order. Before differentiation through order $p$, multiply by $(r/R_i)^{-n}$ at the inner radius and by $(r/R_o)^n$ at the outer one. These triangular row changes have polynomial cost for fixed $p$. For each column divide by
\[
               d_n\max(R_i/c',c'/R_o)^n,\qquad
                  d_n=4^{-n}\binom{2n}{n}.
\]
The limit is block diagonal. Its inner block consists of derivatives at $R_i$ of $(c'^2-r^2)^{-1/2}$ and its outer block of derivatives at $R_o$ of $(r^2-c'^2)^{-1/2}$. Passing to derivatives in $r^2$ is invertible triangular. After factoring row constants and nonzero column values each block is a Vandermonde matrix in distinct inverse squared gaps. Thus the original inverse norm is bounded by
\[
                C_p(1+n)^{p+1}(\sqrt{R_o/R_i})^n .
\]
The finitely many low orders are included by increasing $C_p$. For every fixed $D_*>\sqrt{R_o/R_i}$ this is at most $C'_p D_*^n$. The differentiated incident row estimates acquire fixed polynomial factors in $n,|\omega|$ only, by their exponential series. The same factorial summation gives an entire direction bound $C_{p,k_0} e^{B_1|\omega|}$ with $B_1$ independent of $p,k_0$. This permits a single fixed translation $T\in2\pi\mathbb N$, $T>2B_1$, for the simultaneous approximation and moment separation of §5 there. Neither the size of $B_0$ nor the number of its additional radii needs to be uniform.

### The sources close to the endpoints

In (U3) and the following construction $h>0$ denotes a small length, distinct from the smooth angular density in §1. Fix $p,L$ and the auxiliary choices of the preceding paragraphs. Take $p+1$ distinct numbers $d_j$ between one and two. Introduce $2(p+1)$ further source circles at
\[
                   R_i+h d_j,\qquad R_o-h d_j .
\]
For small $h$ these lie outside $K$. Solve for real even densities $\lambda_h$ of cosine orders zero and two alone so that the jets of $W+S\lambda_h$ through order $p$ on each circle are precisely (U2). For each of the two angular modes the difference to be interpolated is zero through order two. Divide the value rows by $\log(1/h)$ and multiply the derivative rows of order $j\ge1$ by $h^j$. Formula (U3) gives block diagonal limiting matrices, each a Vandermonde matrix in $1/d_j$ up to nonzero row factors. The transformed right hand sides are $O(h^3)$, so every coefficient of $\lambda_h$ is $O(h^3)$. Correct the outgoing moments by setting
\[
                      \lambda^0=\lambda_h-B_0\mathcal M A\lambda_h.
\]
Then $\mathcal M A\lambda^0=0$ and the full radial prescription is unchanged. The subtracted list is supported in $K$, has a fixed finite set of angular modes for the given choices, and has norm $O(h^3)$.

## 4. Stability up to the circles

The modified field $W_h=W+S\lambda^0$ converges smoothly on fixed compact sets away from the source sets and the two limiting circles. In particular on the selected walls away from the crossings convergence holds in smooth collars, since $K$ has positive clearance there. The following estimates ensure $C^1$ stability at the moving sources as well. They are important because unrestricted high derivatives on those collars are not small.

Near either crossing put $t=r-R$ and work in a fixed small meridian neighborhood where
\[
                   W=C_R(t^2-x^2)+O((|t|+|x|)^3).
\]
In $|t|/2\le|x|\le2|t|$, the distance to each near circle is at least a constant times $h+|t|$. Integrating in angle in (P5), the absolute change in field is at most
$C h^3(1+|\log(h+|t|)|)$, and its meridian derivatives of orders $k=1,2$ are bounded by $C h^3(h+|t|)^{-k}$. Indeed the distance squared in the kernel is
$x^2+(r-c')^2+4rc'\sin^2(\phi/2)$ in angular difference. A derivative of order $k$ of the kernel costs at most a constant times distance to power $-1-k$ locally, giving the stated integral. Angular derivatives of any fixed order preserve these bounds by differentiating the finite Fourier densities instead.

For $|t|\le h/4$ and $|x|\le2|t|$ the distance is still bounded below by a multiple of $h$. The Hessian change is $O(h)$ there, and the value and first derivatives of the change vanish at $(t,x)=(0,0)$ by the prescribed starting jets and evenness. Taylor's formula therefore gives $O(h t^2)$ in value and $O(h|t|)$ in gradient on that region. Combining the two estimates, on the root sector the value error divided by $t^2$ and the meridian gradient error divided by $|t|$ tend uniformly to zero. The same holds after fixed angular differentiations.

The signs at $|x|=|t|/2,2|t|$ are opposite and the derivative in $|x|$ is strictly negative of size at least $c_1|t|$ throughout the sector. Thus the unique positive root there and its negative give the new signed branch. Its displacement is $o(|t|)$ and its derivatives in angle and $t$ converge uniformly by implicit differentiation using these same bounds and the smooth original Hessian. At the crossing itself the signed root is analytic by the exact double factors, so these are genuine $C^1$ estimates. On the hidden side of the inner circle, $t\le0$, the same distance bound holds all the way to $x=0$. Thus the $x$ second derivative remains strictly negative in the thin hidden wedge. This proves positivity in that part of $H$ and the regular collars give the rest by the first-root construction. The near source circles themselves are strictly in both materials. At their radii the lower signed sheet is negative of size at least $h/2$ in modulus, the upper sheet is separated, and each carrier lies on $x=0$.

