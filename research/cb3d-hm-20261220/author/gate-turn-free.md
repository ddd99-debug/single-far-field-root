# Removing parity from the critical gate

HM author proof. Keep the (G5) wall only on the positive exposed rim collar. Keep the smooth buried collar hypotheses used in gate-turn.md §1 (including angular analyticity on a strip), the free generator half-cylinder $r=a,\ x<0$, and the local exposure and overlap. No $J$ symmetry of the physical experiment is needed. The rest of the wall, including the chamber cap, can be changed subject to these conditions and the original legality. Keep the same plane. Then **(GT1) still forces $W=0$, $\lambda=0$**. In particular the unrestricted real affine test in gate-turn.md remains injective. This is a mirror result. A change which breaks $J$ does not automatically give a half-turn experiment.

The proof uses both one extra physical pressure jet and the true angular factor on the return. The displacement squared now has the same size as the logarithmic correction. Neither the small initial contour nor the second derivative of the transfer can simply be omitted.

## 1. One additional jet

Use gate-turn.md §§1–4, which never require $J$ to obtain (TF1). In the characteristic construction with no parity use the real sine and cosine angular coefficients, and interchange the two characteristics in the construction of the second Goursat datum. The potentials are identical on each sine-cosine pair. Assume for a contradiction $W\ne0$. Use turn-first.md through $[q,P_0 q]=0$, before the parity argument. Thus $C_*=[q,q']$ is constant. If zero, the rest of that proof already gives a contradiction. Suppose $C_*\ne0$. Then $q$ is nowhere zero and $q''$ is a scalar multiple of $q$.

Use a chart where $q^{(1)}\ne0$, put $R_0=q^{(2)}/q^{(1)}$ and write
$$
        \pi V=(V^{(2)}-R_0 V^{(1)})/q^{(1)},\quad m=j+1.
$$
The Taylor coefficients and (TF4) give
$$
 G(z)=\gamma z^j\big(q(1+\alpha z+\beta z^2)+q_3 z^3+O(z^4)\big),
 \qquad D=\pi P_0(\alpha q)=2a^{-2}\alpha'\pi q' .
$$
Primes on angular data denote angular derivatives. The trace on the actual parabola through the relevant orders gives
$$
                   \Im D=-\Re D.                               \tag{GF1}
$$
In fact the order $m+1$ term on the true wall has contributions proportional to $q$ from the curvature and to $q\Re(\gamma z_*^{m+1}\alpha)$ from the harmonic term, $z_*=-1-i$. The curvature coefficient is constant in angle by (GT2). Thus $\Re(\gamma z_*^{m+1}\alpha')=0$, and the phase of $\gamma z_*^{m+1}$ is that of $-1+i$. This proves (GF1).

Let $R=A^{(2)}/A^{(1)}$ be the real ratio in (TF2). The next order of (TF3) gives
$$
 R=R_0+R_3 y^3+O(y^4),\quad R_3=\pi q_3-D/(4(m+2)),\quad
 \pi H_1(y,y)/(\gamma y^j)=-iD y^2/(2(m+1))+O(y^3).
$$
Indeed every $P(t)$ is a combination of the identity and the angular second derivative, so terms with a single $P$ or its parameter derivatives applied to $q$ disappear under $\pi$. Further iterations gain two powers. The imaginary-part identity in turn-first.md now gives
$$
                       3 R_3=-\Re D/(2(m+1)).                    \tag{GF2}
$$

Apply $\pi$ to degree $m+3$ on the real wall. Through degree $m+2$ the full transverse polynomials are parallel to $q$, since $P_0q$ is parallel to it. The mixed contribution at degree $m+3$ from the potential derivative applied to $q$ is likewise parallel. The only remaining mixed term and its conjugate come by integrating the contribution of $\alpha q z^{m+1}\gamma/(m+1)$ in the equation. The $z$ term after projection is
$$
               -\gamma D z^{m+2}b/(4(m+1)(m+2)).
$$
On the tangent ray $b/z=-i$, so the full test is
$$
  \Re\left\{\gamma z_*^{m+3}\left(
       \frac{\pi q_3}{m+3}+\frac{iD}{4(m+1)(m+2)}
                                          \right)\right\}=0 .
$$
Now $\gamma z_*^{m+3}$ has phase $-1-i$, while $iD$ has equal real and imaginary parts by (GF1). Hence the real and imaginary parts of $\pi q_3$ coincide. In view of the real $R_3$ this gives $R_3=-\Re D/(2(m+2))$, incompatible with (GF2) unless $D=0$. Consequently
$$
  \alpha'=0,\quad \pi q_3=0,\quad R=R_0+O(y^4),\qquad
             \pi H_1(y,y)=O(y^{j+3}).                           \tag{GF3}
$$
All these estimates come from Taylor expansions with smooth angular coefficients, not from parity.

## 2. The true second displacement

Keep $c_N=i\epsilon$ and all paths of gate-turn.md, writing $s=c_N$ below. In this section $b$ is the characteristic variable. With the continuous logarithm of (GT3) set
$$
 \Lambda(\phi)=\log(1+a^2\cos\phi/(100B)),\quad
 L(v,\phi)=a^{-1}\{\log(-v/B_*)-\kappa-\Lambda(\phi)\}
                          \qquad (v>0).
$$
This is a real angular logarithm with a possibly complex constant in the radial logarithm. On $[\eta_*,y]$ with $\eta_*=\epsilon^{3/4}$,
$$
 \widehat t(v,\phi)=s+s^2 L(v,\phi)+o(\epsilon^2),\qquad
 m(v,\phi)=v-2i\widehat t(v,\phi).                               \tag{GF4}
$$
Here $m(v,\phi)$ is the moving limit of (T7), distinct from the integer degree. Indeed the actual $h(\widehat t)$ is $v e^{-\Lambda(\phi)}+O_a(\epsilon)$ by (GT2), and its logarithm differs from the predicted one by $O_a(\epsilon/\eta_*)$ on a smaller angular strip. The branch follows continuously from the reference by the inverse-disk estimate. The same expansion holds for $t_N$ with $v=y$ at the true $y$ endpoint, since $b_N-y=O_a(\epsilon)$.

For an angularly dependent $L$ define $H_L$ by (T3) placing $L$ **inside** the angular operator, namely
$$
 H_L(z,b)=-\frac i2\int_0^b P((v-z)/(2i))\big(L(v,\phi)A(v,\phi)\big)\,dv
                                                       +K_0 H_L(z,b).
$$
In all the next integrals abbreviate $P((v-z)/(2i))$ by $P_{vz}$. Define
$$
 \begin{split}
 T_2(z,b)&=-\tfrac12\int_0^b P_{vz}\{A'(v)+iH_1(v,v)\}\,dv+K_0 T_2(z,b),\\
 T_*(z,b)&=P_{0z}G(0)+K_0 T_*(z,b).
 \end{split}                                                     \tag{GF5}
$$
The prime on $A$ here is the diagonal derivative in the real length. These equations have the same bounded inverse on smaller angular strips as in (T3). Logarithmic terms are integrable in the forcing. We claim that for a bounded scalar sequence $\delta_N$ independent of $\phi,y$, the pressure entry of the continued determinant, at the endpoint $(z_N,b_N)=(y-i t_N,y+i t_N)$, is
$$
 A+t_N B_1+s^2\{B_2+\delta_N T_*(y,y)+H_L(y,y)-L(y,\phi)H_1(y,y)\}
       +o(\epsilon^2),                                           \tag{GF6}
$$
where, on the diagonal,
$$
 B_1=-iA'+H_1,\qquad
 B_2=-\tfrac12 A''-i\partial_z H_1+T_2 .           \tag{GF7}
$$
The errors here are for each fixed small $y>0$ before any limit $y\downarrow0$.

## 3. Endpoint and initial segment errors

Here is a proof of (GF6). Stop first at the real $b=\eta_*$. Compare (T7) to the auxiliary integral equation with lower limit zero in the inner integral. This auxiliary solution has a single holomorphic determination in small $b$ for each fixed free $z\in D$ by the same iteration. The difference at $\eta_*$ is
$$
       \tfrac14 P_{0z}G(0)\int_{\rm path} m(v,\phi)\,dv+O_a(\eta_*^3)
$$
where $P_{0z}$ acts on the whole product with the integral. Indeed the path has length $O_a(\eta_*)$ and the changed endpoints have size $O_a(\eta_*)$. In this short integral the actual field differs from $G(0)$ by $O_a(\eta_*)$, the coefficient error costs the same, and a further application of the auxiliary operator gains at least another factor $O_a(\eta_*)$, also for fixed free $z$. All estimates may use a fixed finite number of strip shrinks before the final bounded inverse. Applying the same comparison to $H_0+sH_1$ on the real segment gives the same expression with $m(v,\phi)$ replaced by $v-2is$, up to $O_a(\eta_*^3)$. In this comparison $|s|\ll\eta_*$.

The difference of the two integrals divided by $4s^2$ is a bounded scalar $\delta_N$ plus $o(1)$ on a smaller angular strip. Indeed $v-2is$ integrates independently of path. On the ray, arc and ascending and crossing pieces through $3\epsilon$, the path length is $O_a(\epsilon)$ and $|\widehat t-s|=O_a(\epsilon)$. Everywhere on these pieces the angular variation from the reference inverse is $O_a(\epsilon^2)$ by §2 of gate-turn.md. Subsequently $|\widehat t-s|\le C_a\epsilon^2(1+|\log\epsilon|)$ up to $\eta_*$, including the short connector, with total length $O_a(\eta_*)$. This proves the assertion by taking the scalar at the reference angle. It accounts for the possible extra term when $j=0$. Since $\eta_*^3=o(\epsilon^2)$ this proves the required second-order initial value uniformly for all indicated free $z$.

For $b\in[\eta_*,y]$ subtract the expansion $H_0+s H_1+s^2(T_2+\delta_N T_*+H_L)$ from (T7), keeping the operator with the actual moving limit on the remaining unknown. The omitted initial portions of the second-order terms other than the constant source $\delta_N P_{0z}G(0)$ cost $o(\epsilon^2)$ by integrability. For the changed endpoint integral from $v$ to $m(v,\phi)$, including its sign after subtraction of the lower limit, use
$$
  \int_v^{m(v,\phi)}(H_0+s H_1+\cdots)(w,v)\,dw
  =-2is A+s^2(-2iLA-2A'-2iH_1(v,v))+o(\epsilon^2).
$$
Here $\partial_z H_0(v,v)=A'(v)$ and all fixed-order free derivatives needed for the first two terms are bounded to zero. The logarithmic factors in second-order terms are harmless, even uniformly on this interval since $\epsilon|\log\epsilon|^j\to0$ for each fixed $j$. Applying $P_{vz}/4$ supplies exactly the sources of (T3), (GF5) and $H_L$. The bounded inverse gives the free-variable expansion with error $o(\epsilon^2)$.

At fixed $b=y$ substitute $z=y-i t_N$ in that expansion. The last segment $v=y$ to $y+i t_N$ contributes
$$
 -\tfrac14 P_0 A(y)\int_y^{y+i t_N}
                 \{y-i t_N-v+2is\}\,dv
                  =\tfrac18 s^2 P_0 A(y)+o(\epsilon^2).
$$
The contribution has the indicated accuracy since the endpoint shift error is $O_y(\epsilon^2)$, the inner integrand is $A(y)+O_y(\epsilon)$ on that segment, and the same holds with the fixed angular derivative losses before the final substitution. Use the angular strip at **fixed free** $b,z$, then substitute the angle-specific endpoints after differentiation. The free-variable Taylor term here involves $\partial_{zz}H_0$, which must be distinguished from $A''$. Indeed $\partial_z H_0(y,y)=A'(y)$ and by direct differentiation of (T3) we have $\partial_{zb}H_0(y,y)=-P_0 A/4$. Thus $\partial_{zz}H_0(y,y)=A''+P_0 A/4$. The resulting $-s^2 P_0 A/8$ exactly cancels the displayed positive segment contribution. This corrects the former (GF7), as noted in mirror-free-check.md. Together with $sH_1=t_N H_1-s^2 L(y,\phi)H_1+o(\epsilon^2)$ this proves (GF6)–(GF7).

## 4. The obstruction independent of the initial scalar

Take a subsequence with $\delta_N\to\delta_*$. At each point with $Y_0^{(1)}\ne0$ the ratio of the second to the first component of (GF6) is the ratio for the actual comparison $Y(y,t_N)$ by the determinant. Its coefficients through degree two in $t_N$ must therefore be real, since the latter ratio has an ordinary holomorphic expansion in $t$ with real coefficients. Here $s^2=t_N^2+o(\epsilon^2)$, and the ratio comparison takes the constant term first, then the first-order coefficient, then the second. The resulting identities of imaginary parts extend by continuity on each smaller chart for $y>0$: $A^{(1)}\ne0$ there, and $Y_0$ is nonzero on a dense set and parallel to $A$.

Write $V^\perp=V^{(2)}-R V^{(1)}$ at $(y,\phi)$ and $R_1=B_1^\perp/A^{(1)}$. Thus the imaginary part of
$$
 \frac{ B_2^\perp+\delta_* T_*^\perp+
              (H_L-L(y,\phi)H_1)^\perp}{A^{(1)}}
              -R_1 B_1^{(1)}/A^{(1)}                           \tag{GF8}
$$
must vanish. The following estimates show why the logarithmic test survives this time.

* By (GF3), $R_1=O(y^3)$ and $B_1^{(1)}/A^{(1)}=O(1/y)$.
* The terms $B_2^\perp/A^{(1)}$ and $T_*^\perp/A^{(1)}$ are $O(y^2)$. For the first, $A''$ has projected size $O(y^{j+2})$ since $R-R_0=O(y^4)$. For $P_0 A$ the two lowest coefficients, even before the cancellation in §3, are parallel to $q$ since $\alpha$ is constant and $q''$ is parallel to $q$. On the square of size $y$, the same observation for the source of $H_1$ leaves its $\pi$ projection $O(y^{j+3})$ and its free $z$ derivative $O(y^{j+2})$. Each further double integration gains two powers before differentiation. In $T_2$ the first two terms of $A'$ again give parallel vectors under $P_{vz}$, and its remaining contribution is $O(y^{j+2})$ after integration. Integrating $H_1$ costs at most that order as well. The next iteration gains two powers on a source of size $O(y^j)$. Replacing projection at $R_0$ by that at $R$ costs at most $O(y^4)$ times the unprojected size. Finally $T_*$ is zero if $j>0$ and its first term is parallel to $q$ for $j=0$, with remainder $O(y^2)$ in that case.
* The scalar radial part of $L$ gives a contribution at most $O(y^2(1+|\log y|))$ to the projected quotient, by the leading parallel vector. For its angular part one must evaluate the commutator. Directly from the source of $H_L$ the leading term of the quotient from $H_L-L(y,\phi)H_1$ is
$$
 \frac {i y}{2a(j+1)}\pi\{P_0(\Lambda q)-\Lambda P_0 q\}
       =\frac {i y}{a^3(j+1)}\Lambda'(\phi)\pi q',
$$
up to $O(y^2(1+|\log y|))$. The double integrations make no contribution at the indicated order.

Thus the imaginary part of (GF8) divided by $y$ tends to a nonzero real number wherever $\Lambda'\ne0$ on our chart, since $\pi q'=C_* /(q^{(1)})^2$. Such points exist by (G5). This contradiction proves the theorem.

The argument needs the angular variation of the *actual* multiplier at the first exponential order. If that multiplier is constant and parity is absent, this last row gives no contradiction. For a family losing $J$ we make no claim about parity-specific estimates for other mechanisms or about a positive lower bound uniform in the unlimited controls.
