# NAB32-2. Exact countertest for the coupled outgoing-adjoint identities

This note tests a proof route. It changes the shell Hilbert metric by a positive-definite alternative differing from the original by a finite-rank smooth operator. The actual problem requires the **unchanged** three-dimensional volume inner product. Nothing constructed here is a physical counterexample.

## Statement

Keep any smooth, legally nested coaxial pair and the prescribed pure $p=e^{ikz}$. Use the actual total $u=U_A=p+s$ in the inner exterior and its nonzero outgoing amplitude $a=s_\infty$ on the unit sphere. Do not assume a match. In particular $u|_{\Gamma_B}$ may be nonzero. In the shell take the spaces and operators of N227, with
\[
 X=\overline{\mathscr X_A|_\Omega}^{L^2},\qquad
 Y=X+\mathbb C p,\qquad D_j=-i\partial_j,\quad T_j=D_j|_{X^\infty},
 \qquad B_j=T_j-kd_j .
\]
Here $\mathscr X_A$ includes all angular orders. The amplitude map $F:X\to L^2(S^2)$ is bounded, compact and injective by the outgoing restriction model of NAB32-1, the smooth far kernel and Rellich. Also $p\notin X$, by passing to a strictly exterior parallel of $A$ and the outgoing extension there. Hence $Y$ is closed and $F_0(x+c p)=Fx$ is bounded on $Y$.

For any $M>0$ and $0<t<1$ there is an equivalent Hilbert inner product $\langle\ ,\ \rangle_\sharp$ on $L^2(\Omega)$, obtained by an identity plus selfadjoint finite-rank operator with range smooth on the closed shell and strictly positive total Gram, commuting with rotations around the axis, with these properties:

1. The norm of the actual $p$ remains its ordinary volume norm. The actual functions, differential operators on the original smooth domain and outgoing measurement map are unchanged. The symbols $a$ and $k(\theta_j-d_j)a$ are the genuine outgoing amplitudes of $s$ and $b_j=(D_j-kd_j)u$. All true pure far-end relations between their measured amplitudes are retained.
2. With all projections, adjoints and Riesz vectors now taken in this one metric, all identities (1)–(3) of N227 hold **exactly** with $f=P_X^\sharp u$ and $e=u-f$, including the two coupled systems for every outgoing test. The actual far-amplitude pointwise identity and the angular-kernel tests hold as well. The compact Gram $J_\sharp=F^{*\sharp}F$ represents the same unweighted measured angular pairing and satisfies
\[
        T_i^{*\sharp}J_\sharp=J_\sharp T_i,\qquad
        \sum_i T_i^{*\sharp}J_\sharp T_i=k^2J_\sharp
\]
on the smooth domain.
3. The volume entries of the first jet in this metric obey
\[
 \|u\|_\sharp^2=M,\quad
 \langle u,D_i u\rangle_\sharp=0,\quad
 [\langle D_i u,D_j u\rangle_\sharp]
    =k^2 M\operatorname{diag}((1-t)/2,(1-t)/2,t).
                                                                    \tag{1}
\]
These numbers may be taken from **any** actual nonzero axial Dirichlet shell eigenfunction at the prescribed $k^2$, including one in the exact nonmatching doublet of N225. In particular this test does not require reducing the measured radiation to zero or losing the energy normalization.

## A real angular weight for the first moments

Choose a smooth positive axial weight $w(\theta)$ so that
\[
 \int w |a|^2=M,\qquad \int \theta w |a|^2=0,\qquad
 \int \theta_z^2 w |a|^2=tM                                      \tag{2}
\]
on the sphere. For completeness choose $\sqrt t<b<1$. The three labels $-b,0,b$ in the axial cosine variable $c$ give a strict positive convex combination of the vectors $(1,c,c^2)$ with result $(1,0,t)$, using weights $t/(2b^2),1-t/b^2,t/(2b^2)$. The three vectors are independent. Replace each point by a nonnegative smooth axial bump supported very close to it, normalized against $|a|^2dS$. These normalizations are possible even if the chosen label is an isolated zero, since the true axial scattering amplitude is analytic and nonzero as a function. The linear system of three moments still has a positive solution. One may first subtract from the target the moments of a sufficiently small positive constant and add that constant to the resulting density. Rotation supplies the other entries of the second moment matrix.

## A finite-rank construction

On $Y$ let $R(y,z)=\int w\,\overline{F_0 y}\, F_0 z$ and
\[
                  K=\operatorname{span}\{u,D_1u,D_2u,D_3u\}.
\]
On the dense original smooth domain of $Y$, $F_0 D_j y=k\theta_j F_0 y$. In particular on $K$ the symbols are $a$ and $k\theta_j a$. These are linearly independent by restriction of affine functions to the sphere and the nonvanishing on an open set. Therefore $R$ is strictly positive on $K$ and $p\notin K$. Define $\pi:Y\to K$ by
$R(v,\pi y)=R(v,y)$ for $v\in K$, and let $\Pi$ be the ordinary orthogonal projection onto $K$. The finite-rank map $\pi$ is bounded even though no bounded inverse of the angular Gram on all of $X$ is available.

Put $z_p=(I-\Pi)p\ne0$. On the ordinary orthogonal complement of $K$ in $Y$ let $L$ be the identity except on $\mathbb C z_p$, where it is multiplication by $\|p\|^2/\|z_p\|^2$. Define
\[
 \langle y,z\rangle_\sharp
  =R(\pi y,\pi z)+\langle (I-\Pi)y,L(I-\Pi)z\rangle .                 \tag{3}
\]
This is an equivalent metric because $y\mapsto(\pi y,(I-\Pi)y)$ has bounded inverse $(v,w)\mapsto v-\pi w+w$. It fixes the norm of $p$ since $\pi p=0$. It differs from the original metric by a finite-rank operator whose range is in the span of $K,z_p$ and the ordinary Riesz vectors of $R(v,\cdot)$ for $v\in K$. The latter are smooth: on $X$ this follows from the smooth far-amplitude Riesz kernels in NAB32-1, and the ordinary orthogonal complement of $X$ in $Y$ is spanned by the smooth nonzero $p-P_X p$. All constructions commute with axial rotations. Extend the metric by the ordinary metric on $Y^\perp$ with zero cross terms. This is the required positive, smooth finite-rank alteration of the volume Gram.

## Exact coupled equations and the distinction from a physical match

The decisive property of (3) is
\[
      \langle v,r\rangle_\sharp=R(v,r)\qquad(v\in K,\ r\in Y).
\]
Thus for every $r\in X^\infty+\mathbb C p$,
\[
                 \langle u,D_j r\rangle_\sharp
                      =\langle D_j u,r\rangle_\sharp .               \tag{4}
\]
Equation (1) follows from (2). Projection of (4) on $X$ now gives
$T_j^{*\sharp} f=P_X^\sharp D_j u$ and $B_j^{*\sharp} f=b_j=B_js$. The complementary component of $D_j u$ is $kd_j e$, with $e\ne0$. The commutation and Helmholtz identities on the original domain give both rows of N227 (2) by exactly the paired and strong calculations there. Its (3) follows by subtracting the complementary components of (1), then using $r=s$ in the summed test. In particular no finite truncation of the outgoing tests or of the angular kernels has been used. The Gram intertwining assertions follow by pairing the measured amplitudes and using the real multipliers $k\theta_i$.

For the regularity of these identities, the Gram on $X$ also differs from the identity by finite rank with smooth range, by NAB32-1 for the ordinary projection of the finitely many smooth functions. Its bounded inverse preserves smoothness for the same reason. Thus conjugation of the original adjoints by the Gram retains the common smooth domain. In particular the evaluation kernels and all their fixed angular derivatives still have the domain property used at the end of N227. The far amplitudes of $B_j^{*\sharp}f$ are exactly those asserted there.

For the optional choice from an actual axial shell mode $\phi$, let $M=\|\phi\|^2$, $t=\|D_z\phi\|^2/(k^2 M)$. The Dirichlet energy, rotations, and integration by parts on the zero extension give (1) for the unaltered mode. In particular the first derivative means vanish by the commutator with the coordinate functions on $\phi$. The derivative covariance is symmetric by integration by parts, and $0<t<1$ since vanishing of a full derivative norm would make the compact zero extension constant along a line. If desired in a doublet, one may take $\langle\phi,p\rangle=0$, since this costs only one complex linear condition. Then $\langle D_j\phi,p\rangle=0$ by integration by parts. This too agrees with (3), where $R(v,p)=0$. This comparison concerns the entries of the finite Gram, and does not identify the spatial functions.

Take any of the late nonmatching strict shells of N225 as an example. The exact $u$ on that body lacks a zero trace at $B$ and is not claimed to belong to its shell eigenspace. The new metric is not the integral of the prescribed local products in three-dimensional volume. In particular the boundary Riesz identity (3) of NAB32-1 changes under (3) above, so that actual conormal testing and the ordinary Green formulas for all smooth functions remain indispensable. The construction keeps the original incident plane, its nonzero real experimental far field, the whole exterior solution space, all three translations, and the coupled abstract adjoint equations on that space. It shows precisely why a proof relying only on these abstract equations, the compact far-field Gram and smoothness of its labels cannot be independent of the exact spatial metric.