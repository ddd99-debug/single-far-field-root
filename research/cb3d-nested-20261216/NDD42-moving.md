# NDD42-03. Discreteness of moving returns on a disk containing a hyperbolic access

Under NDD42-01, let $f_n\to\operatorname{id}$ holomorphically on a fixed disk about zero. Require that on a fixed copy of the access component their actual trace identities have analytic continuations with
\[
 G(f_n(z))=\delta_n G(z)+A_n(z)+\int_{z_*}^z K_n(z,t)G(t)\,dt,
                             \qquad\delta_n^4=1 ,                    \tag{1}
\]
where the lower limit is an ordinary fixed point of that copy (not required fixed by the maps). Use one determination of $G$ there and on its images, with those images in $W$. Assume full analytic buffers for the terms on the right, on a disk about zero and its square containing the copy and paths used below. One may shrink to a still smaller fixed copy. Put
\[
         B_n=1+\|A_n'\|+\|K_n\|+\|\partial_1 K_n\|
\]
in the indicated sup norms. If $|f_n(0)|B_n\to0$, then $f_n(0)=0$ eventually. For uniformly bounded analytic transfer data this requires only ordinary convergence to the identity. In that case, for two-sided access-preserving germs when they fix zero, NDD42-02 gives the stronger conclusion $f_n=\operatorname{id}$ eventually.

The hypothesis on $G$ follows in particular from uniformly bounded analytic transfer data for $F$ on a common disk and fixed access component, with images in the indicated component and fixed interior charts at the anchor. Indeed the Volterra changes in NDD42-01 and its inverse are fixed, and paths to the varying target anchors may be joined by uniformly short segments near the same ordinary point. Shrink the disks for the derivative bounds. More generally the bound on the transformed data is at most a fixed multiple of one plus the original analytic sup norms there: conjugating one affine map by fixed affine maps is linear in its varying coefficients and forcing, with bounded coordinate substitutions on these smaller disks.

## Proof

Suppose $a_n=f_n(0)\ne0$ along a subsequence. Use $\lambda$ and $\gamma$ as in NDD42-01. Choose a small fixed disk $B$ about an ordinary point of the access, with room for small translates in $W$. Shrink it if necessary. For arbitrarily small fixed $\eta>0$, choose integers $m_n\to\infty$ so that
\[
           |\lambda|\eta< |a_n|/|\lambda|^{m_n}\le\eta .
\]
Pass to a subsequence with $a_n/\lambda^{m_n}\to b\ne0$ and $\delta_n=\delta$. First take $s_n=\lambda^{m_n}$, and then, for each fixed nonnegative $j$, take $s_n=\lambda^{m_n-j}$. On $B$,
\[
                    f_n(s_n z)/s_n\longrightarrow z+\lambda^j b
\]
with derivatives, by uniform holomorphic convergence and the Taylor estimate at zero. Choose $\eta$ small enough for all these limit disks and the scaled arguments for large $n$ to stay in $W$. Both arguments of (1) at $s_n z$ can therefore be evaluated by (4) of NDD42-01.

Differentiate (1) in $z$ after this substitution. The derivative of the remainder is bounded on compact subsets of $B$ by
\[
 C|s_n|\big(\|A_n'\|+\|\partial_1 K_n\|
                            +(1+m_n)\sup_{z\in B}|K_n(s_n z,s_n z)|\big).
\]
For unbounded data the extra $m_n$ in this bound can be removed **in differences of two derivative values**. In detail the endpoint term is $s_n K_n(s_n z,s_n z)\{\gamma^{m_n-j}G(z)+c_{m_n-j}\}$. In its difference at $z,z'$ the constant $c_{m_n-j}$ multiplies a kernel difference of size $O(B_n |s_n|)$ by Cauchy on the fixed buffer. The other two terms are bounded as displayed, using the uniformly finite integral of $|G|$ along the scaled access paths of NDD42-01. Thus if $|a_n| B_n\to0$ the differentiated remainder differences tend to zero. This suffices even if the undifferenced derivative did not tend to zero.

Divide the differences by the unit $\gamma^{m_n-j}$ and pass to the limit. The result is that
\[
                 G'(z+\lambda^j b)-\delta G'(z)
\]
is constant on $B$ for every $j\ge0$. Differentiation gives
$G''(z+\lambda^j b)=\delta G''(z)$. As $j\to\infty$, either $G''$ vanishes identically or $\delta=1$. In the second case divide the differences by $\lambda^j b$ to obtain $G'''=0$ there. In either case the trace agrees with a polynomial germ on an ordinary disk. NDD42-01 §2 excludes it. This proves the claim. For uniformly bounded transfers the direct differentiated bound itself tends to zero, and no difference subtraction is needed.

If a sequence fixes zero eventually, and is defined with its inverse preserving the same access as in NDD42-02, the conclusion there applies directly. In applications where the maps are sufficiently close to the identity on a centered disk, the component condition can be checked at a single ordinary anchor of the access for a map and its inverse: the image of the appropriately smaller connected component lies in the larger one as soon as its projection stays in the larger disk and meets the correct component. When the maps fix zero, the same check on all smaller copies follows from $|f(z)-z|\le \epsilon |z|$ and the scaled interior ball. No assertion is made that arbitrary analytic words have this uniform control, or that a merely projected near coincidence suffices for (1).
