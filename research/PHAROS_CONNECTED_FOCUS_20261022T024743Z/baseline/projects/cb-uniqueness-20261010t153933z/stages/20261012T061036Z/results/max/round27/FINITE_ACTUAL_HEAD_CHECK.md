# Finite actual heads obstruct uniform short-arc observation

Worker max, round27, stage05, 2026-10-12. **Targeted independent check and derivation of exposed MAIN02; AUTHOR-UNVERIFIED. Zero fact submissions.** This manuscript is one integrated proposed structural result. Its internal steps are not separately promoted facts. MAIN02, MAIN11, and MAIN01 V2 are acknowledged advice, not correctness premises.

## 1. Complete statement and scope

Fix real parameters $k,\kappa>0$, $\alpha\in\{\pi/3,2\pi/3\}$, $a,a_2,\epsilon$, with $\epsilon\ne0$, and an integer $r\ge1$. Set
\[
 \eta=\cos(3\alpha),\quad \zeta=\sin\alpha=\sqrt3/2,\quad
 D=a_2-\eta a<0,\quad b=-\frac{8D}{\kappa^3\zeta},\quad
 \beta=\sqrt b,\quad c=r/3,
\]
\[
 g(\theta)=\epsilon\cos(r\theta),\quad
 \mu(x)=\sqrt{\tfrac14+b(x+1)(x+2)},\quad
 L=\kappa^2(\partial_\theta^2+\tfrac14),\qquad
 \theta\in\mathbb T=\mathbb R/(2\pi\mathbb Z).
\]
Let $n\ge3$ be divisible by three, with $\mu(n)\in\mathbb N$, and assume
\[
 \mu'(x)\ge c+\delta\quad(x\ge n),\qquad \delta>0.
\]
The fixed allowed origin set is
\[
 \mathcal A=\{q\ge n:q\in3\mathbb N,\ \mu(q)\in\mathbb N\}.
\]
Neither this set nor any actual seed support is presumed infinite.

Use the entire two-wall problem in independent complex transverse variables $z=X+iY,w=X-iY$:
\[
 4V_{zw}+\{k^2+[1-\kappa(z+w)/2]^{-2}L\}V=0,
\]
\[
 V(\theta,u+iau^4,u-iau^4)=0,
\]
\[
 V\bigl(\theta,e^{i\alpha}(u+ia_2u^4+ig(\theta)u^5),
 e^{-i\alpha}(u-ia_2u^4-ig(\theta)u^5)\bigr)=0.
\]
Define $\Phi_+(x)=x+iax^4,\Phi_-(y)=y-iay^4$, their inverse germs $\Psi_\pm$, and $W(\theta,x,y)=V(\theta,\Phi_+(x),\Phi_-(y))$. The axis is the original first-wall plus axis $h(\theta,x)=W(\theta,x,0)$, without the later joint angular shear. For clarity, the complete first-wall solution operator used below is
\[
 A=k^2\Phi_+'(x)\Phi_-'(y),\qquad
 B=\Phi_+'(x)\Phi_-'(y)
 [1-\kappa(\Phi_+(x)+\Phi_-(y))/2]^{-2},
\]
\[
 (\mathcal R C)(\theta,x,y)=\frac14\int_y^x ds\int_0^y dv\,C(\theta,s,v),
 \qquad
 S h=\sum_{j\ge0}[-\mathcal R(A+BL)]^j[h(\theta,x)-h(\theta,y)].
\]
Each coefficient uses finitely many terms; angular differentiation precedes every wall evaluation. Write $T_p=L+\kappa^2b(p+1)(p+2)$ for the angular indicial operator.

Let $\mathcal K$ be the complete analytic kernel in a fixed permitted axis domain, for example the closed kernel of the full wall map in
\[
 \mathcal X_{R,\tau}=\left\{h=\sum_{p\ge n,\ell}h_{p,\ell}x^pe^{i\ell\theta}:
 |\ell|\le\mu(p)\text{ on its support},\quad
 \sum|h_{p,\ell}|R^pe^{\tau|\ell|}<\infty\right\},
 \quad R>0,\ \tau\ge0.
\]
Here the full map means the first-wall solution $W=S h$ followed by evaluation on the complete second wall, as in fact `652aba28e912217b`. Equivalently, $E h$ is this full field evaluated at $y=\beta_{\rm wall}(\theta,x)$, where $\beta_{\rm wall}$ is the complete second wall, pulled back by $\Psi_+,\Psi_-$ and written as a graph over $x$; its nonzero linear $x$ derivative makes that graph well defined. The zero condition is $E h=0$. Fixed radius and strip losses in that fact give a common smaller analytic germ for all $h\in\mathcal K$; this is supplied-input reconstruction, not convergence of any individual canonical formal column. The physical local field is
\[
 U_h(\theta,X,Y)=(1-\kappa X)^{-1/2}
 [S h](\theta,\Psi_+(X+iY),\Psi_-(X-iY)).
\]
It solves the physical Helmholtz equation in cylindrical coordinates $\rho=1/\kappa-X>0,Z=Y$.

Choose a nonempty open meridian rectangle $V_0$ whose full circle product belongs to the common genuine fluid and lies in this smaller germ neighborhood. Let
\[
 \mathcal M=\overline{\operatorname{span}}^{L^2(\mathbb T)}
 \{U_h(v,\cdot):v\in V_0,\ h\in\mathcal K\}.
\]
All spans and dimensions are complex. The same argument applies to a specified family of actual fields in this domain, including a single field, with its corresponding common hull.

By fact `c3b12ad171482057`, the formal Taylor series of each member has unique seed coordinates $c_{q,+}(h),c_{q,-}(h)$, relative to columns with leading
\[
 e^{i\sigma\mu(q)\theta}H_q(X,Y),\quad
 H_q=(z^q-w^q)/(2i),\quad \sigma\in\{+1,-1\}.
\]
The sum over origins is only a coefficientwise formal decomposition. Define the **actual support union**
\[
 B_{\mathcal K}=\{q\in\mathcal A:\exists h\in\mathcal K,
 (c_{q,+}(h),c_{q,-}(h))\ne(0,0)\}.
\]

**Proposed conclusion.** If $B_{\mathcal K}$ is unbounded, then on the one fixed arc
\[
 I=(-1/(4r),1/(4r))\pmod {2\pi}
\]
there is no constant $C_I<\infty$ such that
\[
 \left\|\sum_{j=1}^N U_{h_j}(v_j,\cdot)\right\|_{L^2(\mathbb T)}
 \le C_I\left\|\sum_{j=1}^N U_{h_j}(v_j,\cdot)\right\|_{L^2(I)}
 \tag{Obs}
\]
for all finite trace sums. Scalar coefficients may be absorbed in the linear kernel elements; for a specified non-linear family they are explicitly permitted in the span. Consequently, the consumer requiring (Obs) on every nonempty short arc forces $B_{\mathcal K}$ to be bounded. In that case
\[
 \dim\mathcal K\le2|B_{\mathcal K}|<\infty.
\]
This last consequence does not assert finite dimension of $\mathcal M$, or a converse from finite dimension of $\mathcal K$ to bounded seed support.

This is conditional on an actual support property. It supplies neither an unbounded $B_{\mathcal K}$ nor an entrance of an arbitrary physical boundary germ into this analytic domain. It constructs no scattering field, obstacle pair, new origin, incident wave, or source. General N/X/CB/SC uniqueness remains open.

## 2. Finite logarithmic coefficients: the complete branch construction

For an existing origin $q\in\mathcal A$, put $m=\mu(q)$, $F_\sigma=e^{i\sigma m\theta}/(2i)$. Let $h^{q,\sigma}$ be its formal canonical first-wall axis, with all later independent kernels left as other columns in the complete product. Define its unit logarithm by
\[
 h^{q,\sigma}=F_\sigma x^q\exp(q f^{q,\sigma}),\qquad f^{q,\sigma}(0)=0.
 \tag{2.1}
\]
There is no logarithm of an actual multi-seed superposition anywhere in this proof.

The finite-degree assertion needed below is:

**FD.** For every fixed excess degree $s$, the trigonometric polynomial $f^{q,\sigma}_s=[x^s]f^{q,\sigma}$ is bounded as existing $q\to\infty$, for both signs. If $\mathcal A$ is unbounded, its coefficients are in fact restrictions of functions analytic in $t=1/q$ near zero, with the neighborhood allowed to depend on $s$. Also $f_1=f_2=0$.

If $\mathcal A$ is bounded, the boundedness assertion has only finitely many values and no asymptotic content. We prove the nonvacuous case, so throughout this section $\mathcal A$ is unbounded. This is implied by the hypothesis of the proposed conclusion.

Use the exact ordered coefficients
\[
 A(x,y)=k^2\Phi_+'(x)\Phi_-'(y),\quad
 B(x,y)=\Phi_+'(x)\Phi_-'(y)
 \left[1-\frac\kappa2(\Phi_+(x)+\Phi_-(y))\right]^{-2}.
\]
For two supplied pure log axes, fact `3a277d1db76a1842`, assertion 1, gives the two normalized Goursat branch logs $\chi_+,\chi_-$. Explicitly, set
\[
 \mathcal I C=\tfrac14\int_0^x ds\int_0^y dv\,C(\theta,s,v),\qquad
 \mathcal G H=\sum_{j\ge0}[-\mathcal I(A+BL)]^jH.
\]
If $h_+=F_\sigma x^q e^{qf_+}$ and $h_-=F_\sigma y^q e^{qf_-}$, then
$\chi_+=q^{-1}\Log(\mathcal G h_+/(F_\sigma x^q))$ and
$\chi_-=q^{-1}\Log(\mathcal G h_-/(F_\sigma y^q))$.
Both logs are expanded at the unit constant. Write
\[
 \nu(t)=\sqrt{b(1+3t+2t^2)+t^2/4},\qquad \nu(0)=\beta.
\]
At actual $t=1/q$, this is $m/q$. Their equations, now viewed only as a device for interpolating finite coefficient formulas, are
\[
 4\chi_{+,y}+4x\chi_{+,x}\chi_{+,y}+4t x\chi_{+,xy}
 +\kappa^2 xB\{\chi_{+,\theta}^2+2i\sigma\nu(t)\chi_{+,\theta}
       +t\chi_{+,\theta\theta}-b(1+3t+2t^2)\}+t^2xA=0,
 \tag{2.2+}
\]
\[
 4\chi_{-,x}+4y\chi_{-,y}\chi_{-,x}+4t y\chi_{-,xy}
 +\kappa^2 yB\{\chi_{-,\theta}^2+2i\sigma\nu(t)\chi_{-,\theta}
       +t\chi_{-,\theta\theta}-b(1+3t+2t^2)\}+t^2yA=0.
 \tag{2.2-}
\]
Both equations have the same $A(x,y),B(x,y)$; no symmetry under $x\leftrightarrow y$ is imposed. In particular general $a\ne0$ is retained. There are no negative powers of $t$ in these equations.

For the plus branch, its pure $y=0$ log is prescribed and $\chi_+(0,y)=0$. At total degree $d=i+j$, $j\ge1$, the coefficient $[x^iy^j]\chi_+$ has diagonal
\[
 4j(1+it).
 \tag{2.3}
\]
Every other occurrence at that coefficient uses smaller total-degree unknowns: in the quadratic transverse term the two positive log degrees sum to $d$ and neither can be zero; in the angular terms the factor $x$ lowers the required input degree. The minus branch has diagonal $4i(1+jt)$ for $i\ge1$. These finite denominators are nonzero near $t=0$. Thus at any finite cutoff, branch coefficients are finite differential polynomials in the supplied axis coefficients, with coefficient functions analytic in $t$. This assertion is about a fixed finite cutoff only.

The exact second wall in the first-wall coordinates is
\[
 \xi(\theta,u)=\Psi_+\bigl(e^{i\alpha}(u+ia_2u^4+ig u^5)\bigr),\quad
 \upsilon(\theta,u)=\Psi_-\bigl(e^{-i\alpha}(u-ia_2u^4-ig u^5)\bigr),
\]
with units $a_+=\xi/(e^{i\alpha}u),a_-=\upsilon/(e^{-i\alpha}u)$. The full two log wall equations are
\[
 \chi_+(\theta,u,u)=\chi_-(\theta,u,u),
 \tag{2.4}
\]
\[
 \mathcal B_t(f)=\Log a_+-\Log a_-+
 \chi_+(\theta,\xi,\upsilon)-\chi_-(\theta,\xi,\upsilon)=0.
 \tag{2.5}
\]
At each degree, (2.4) determines the minus pure-axis coefficient from the plus coefficient and already known lower terms, with coefficient $-1$. The mixed coefficients at that degree use only axes of lower degree, so this is a triangular determination. This reproduces the exact $M_a$ axis at actual $t=1/q$, by uniqueness of the first-wall solution. It uses no estimate on an unknown minus-axis input.

Every wall inverse, composition and logarithm in (2.5) has a fixed unit constant and is coefficientwise finite. Its finite coefficients are therefore analytic in $t$, polynomial in a finite number of axis coefficients and their angular derivatives. The full $g,g',g''$ dependence is retained by differentiating branches before substitution. All Fourier supports are finite at each cutoff. No field with nonintegral origin degree or noninteger carrier frequency is asserted.

Let $P_0$ keep positive excess degrees divisible by three and $Q_0=1-P_0$. The unshifted coefficient diagonal of (2.5) on $f_s$ is $2i\sin(s\alpha)$. Thus both $Q_0$ characters are uniquely eliminated, giving
\[
 f=\mathfrak f_t(\mathbf x),\qquad P_0f=\mathbf x,
\]
where $\mathbf x$ is the arbitrary positive resonant log state. Every finite coefficient of this map is polynomial in finitely many coefficients of $\mathbf x$, with coefficients analytic near $t=0$. Keep the full nonlinear resonant residual
\[
 G_t(\mathbf x)=\Theta P_0\mathcal B_t(\mathfrak f_t(\mathbf x)),\qquad
 (\Theta v)_u=e^{-i(u-3)\alpha}v_u.
 \tag{2.6}
\]
No Schur forcing character or lower residual is set to zero by definition.

## 3. Off-zero triangularity, the cubic row, and FD

The accepted additional input is fact `d293f2d5cf2747e2`, assertion 4 and proof supplement B. At **every** formal resonant state $\mathbf x$, not just at a zero, it establishes
\[
 [G_{1/q}(\mathbf x)]_3=0,
\]
and the derivative entry from input degree $s\in3\mathbb N$ to output degree $s+3$ is
\[
 c_{q,s}A_{q,s},\quad
 c_{q,s}=-\frac{i\kappa\zeta(q+s)}{4(q+s+1)(q+s+2)},
\]
\[
 A_{q,s}=\kappa^2\{\partial_\theta^2+2i\sigma m\partial_\theta
                         +bs(2q+s+3)\}.
 \tag{3.1}
\]
All derivative entries with output degree less than input degree plus three vanish. The displayed diagonal is independent of every coefficient of $\mathbf x$. These are statements about the original log after elimination of both $Q_0$ characters, not the changed resonant amplitude log.

Here is the bottom and first-row content that is essential for this use. The accepted proof gives $f_1=f_2=0$ throughout this nonresonant solution manifold. The degree-three wall residual is the leading indicial residual $T_qF_\sigma=0$. Degrees four and five vanish by their own nonresonant equations, so
\[
 \mathcal B_{1/q}(\mathfrak f_{1/q}(\mathbf x))=O(u^6)
\]
for every $\mathbf x$. To specify the complete derivative, let $h=F_\sigma x^q e^{qf}$, $M_a h=-(S h)|_{x=0}$, and let $\varphi$ be a log variation first occurring in degree $s$. Write $Y_-=(\mathcal G M_a h)|_{\rm wall}$ and $Z_-=(\mathcal G M_a(h\varphi))|_{\rm wall}$, with the same second-wall evaluation as in (2.5). In the complete off-zero derivative, writing $v_f=\exp(q\mathcal B(f))-1$, the numerator correction $v_f Z_-/Y_-$ begins at degree $s+6$, and the denominator correction $(1+v_f)^{-1}-1$ begins at six. Neither contributes to $s+3$. The background factor $\exp(qf)$ first changes the input variation at $q+s+3$; that new axis degree is resonant and has zero unshifted wall diagonal. Both intervening nonresonant equations are retained. Thus this use of (3.1) does not replace a nonlinear residual by its tangent at a solution.

Rewrite the complete product (3.1), before taking a limit, as
\[
 D_s(t)=-\frac{i\kappa^3\zeta}{4}
 \frac{1+st}{(1+(s+1)t)(1+(s+2)t)}
 \{t\partial_\theta^2+2i\sigma\nu(t)\partial_\theta
                   +bs(2+(s+3)t)\}.
 \tag{3.2}
\]
This is the **phased** residual convention (2.6). The unphased formula has the additional $e^{is\alpha}$, which never changes invertibility. At zero,
\[
 D_s(0)=-\frac{i\kappa^3\zeta}{2}
                 (i\sigma\beta\partial_\theta+bs).
 \tag{3.3}
\]

For completeness, applying the accepted identities at virtual $t$ needs justification. At each fixed cutoff, section 2 already constructed the residual and its derivative as finite polynomials in finitely many angular Fourier coefficients of $\mathbf x$, with analytic functions of $t$ as coefficients. This construction has no $t^{-1}$. The difference between the claimed triangular identities and these actual expressions is therefore analytic near zero, coefficient by coefficient, including each polynomial coefficient in $\mathbf x$. It vanishes at every sufficiently large existing $q$, at $t=1/q$, by the accepted fact. Unbounded $\mathcal A$ supplies an accumulation at zero. An analytic function with such zeros is identically zero: if its Taylor series had a first nonzero term of order $j$, division by $t^j$ would be nonzero on a punctured neighborhood. Therefore the identities hold for this finite-coefficient interpolation near zero. This argument introduces no physical origins at virtual values of $q$.

The independence of (3.2) from the state, and the absence of derivative entries from degrees $\ge s+3$, give the exact finite-polynomial identity
\[
 [G_t(\mathbf x)]_{s+3}=D_s(t)\mathbf x_s+R_s(t;\mathbf x_{<s}),\qquad s\in3\mathbb N.
 \tag{3.4}
\]
It follows by integrating the derivative in the coefficient variables. $R_s$ is the **complete** residual obtained with $\mathbf x_s$ and higher resonant coordinates zero, after solving both nonresonant characters to the required cutoff. It includes the seed residual and all contributions of lower log coefficients. No positivity, termwise path norm or arbitrary-forcing estimate is used.

At $s=3$, this reads
\[
 [G_t(\mathbf x)]_6=D_3(t)\mathbf x_3+[G_t(0)]_6.
 \tag{3.5}
\]
The degree-three compatibility is identically zero; degree six determines $\mathbf x_3$, not $\mathbf x_6$. In particular, (3.5) contains no quadratic $\mathbf x_3^2$. Its derivative in $\mathbf x_3$ is the state-independent (3.2); the apparent degree-six square from exponentiating a cubic axis term has zero unshifted resonant wall character. The nonresonant degrees four and five have already been included in $[G_t(0)]_6$. This explicitly pays the starting nonlinear row rather than assuming an induction begins there.

Let
\[
 E_s=\operatorname{span}\{e^{i\ell\theta}:\ell\in r\mathbb Z,
                                      |\ell|\le r\lfloor s/3\rfloor\}.
\]
The accepted origin cone, the theta-independent first-wall substitution, and the additive degree property of the formal logarithm put the actual canonical $f_s$ in $E_s$. For $s\in3\mathbb N$ and $|\ell|\le cs$, the real scalar in (3.3) satisfies
\[
 bs-\sigma\beta\ell\ge\beta(\beta-c)s\ge\beta\delta s>0.
 \tag{3.6}
\]
The last inequality follows by sending a real variable $v$ to infinity in the slope assumption, since $\mu'(v)\to\beta$. Thus $D_s(t)^{-1}$ on the fixed finite-dimensional space $E_s$ is analytic near zero.

Induct over positive resonant $s$. Given the already constructed analytic coefficients $\mathbf x_{<s}(t)$, form the **entire** finite polynomial $R_s$ in (3.4), and initially define
\[
 \mathbf x_s(t)=-D_s(t)^{-1}\operatorname{pr}_{E_s}R_s(t;\mathbf x_{<s}(t)).
 \tag{3.7}
\]
At every sufficiently large existing $q$, the earlier coefficients agree with those of the accepted canonical column by induction. Equation (3.4) at that $q$, canonical existence, and its cone then imply that (3.7) is exactly the canonical $\mathbf x_s$. They also imply
\[
 (1-\operatorname{pr}_{E_s})R_s(1/q;\mathbf x_{<s}(1/q))=0.
\]
This last expression has finitely many Fourier coefficients, all analytic near zero. Their zeros accumulate at zero, so they vanish identically there. Hence (3.7) has not discarded a compatibility equation or outside-cone forcing: all such equations are proved zero, and the full (3.4) is solved. This step avoids presuming a sharpened support statement for an arbitrary off-zero lower residual.

Reconstruct both $Q_0$ coefficients using section 2. At every fixed degree the result is analytic in $t$, agrees with the canonical log at all sufficiently large actual $q$, and retains both branch equations and both complete walls. For a final desired log degree $S$, compute the residual through at least $S+3$; each such finite construction uses only finitely many analytic denominators. There is no common complex $t$ neighborhood over all degrees. This proves FD and $f_1=f_2=0$. It proves no transverse convergence, uniform radius, degree-growth bound, or bounded transformation on an infinite analytic sequence space.

## 4. The original-axis cubic coefficient and exact reflection

The amplitude convention matters. In fact 9186596065d1c965, assertions 1–3, for a canonical origin with $A=e^{i\sigma m\theta}$ one has
\[
 V_{q+3}=A P_3+B_q(\theta)H_{q+3},
\]
\[
 P_3=-\kappa\lambda_q\left\{
 \frac{(zw)H_{q+1}}{4(q+2)}+\frac{(zw)^2H_{q-1}}{8(q+1)}
 \right\}-qaC_{q+3},\quad
 C_j=(z^j+w^j)/2,\quad \lambda_q=-\kappa^2b(q+1)(q+2).
\]
The original pure $z$ coefficient at degree $q+3$ is consequently
\[
 -qa A/2+B_q/(2i).
\]
In the first-wall plus coordinate $z=x+iax^4,w=0$, the leading term $A z^q/(2i)$ adds exactly $+qa A/2$ at degree $q+3$. Mixed monomials remain mixed under the separate-variable substitution and vanish on this plus axis. Thus
\[
 h^{q,\sigma}_q=A/(2i),\qquad
 h^{q,\sigma}_{q+1}=h^{q,\sigma}_{q+2}=0,\qquad
 h^{q,\sigma}_{q+3}=B_q/(2i).
 \tag{4.1}
\]
It follows that $f^{q,\sigma}_3=B_q/(qA)$. No harmonic-amplitude/axis identification is assumed at other degrees.

Use the exact finite-$q$ formula (6) in assertion 3 of fact 9186596065d1c965. For the inward wall shift $-\sigma r$, the coefficient
\[
 a_q=[e^{-i\sigma r\theta}]f^{q,\sigma}_3
 =\frac{\epsilon(q+4)}{\kappa\eta\zeta(q+3)}
 \frac{2mr-r^2+4b(q+2)-4(k/\kappa)^2/(q+1)}
      {6b(q+3)+2mr-r^2}.
 \tag{4.2}
\]
Here the notation $[e^{i\ell\theta}]$ means a Fourier coefficient. The denominator is strictly positive by the origin cone at excess three. Formula (4.2) retains the full finite-$q$ $k$ term and is the same for both signs. Since $m/q\to\beta$,
\[
 a_q\longrightarrow
 a_*=\frac{\epsilon}{\kappa\eta\zeta}
             \frac{r+2\beta}{r+3\beta}\ne0.
 \tag{4.3}
\]
The inward direction avoids any putative cancellation in an outward coefficient. Constants from the rotational background have zero angular offset and do not enter (4.2).

Reflection $\theta\mapsto-\theta$ preserves the full PDE, both exact walls, and the first-wall coordinate maps: $g$ is even and the PDE uses $\partial_\theta^2$. It sends the positive leading frequency and its complete cone to the negative one. By canonical uniqueness within the cone in fact c3b12ad171482057,
\[
 V^{q,-}(\theta,X,Y)=V^{q,+}(-\theta,X,Y),\quad
 h^{q,-}(\theta,x)=h^{q,+}(-\theta,x),\quad
 f^{q,-}(\theta,x)=f^{q,+}(-\theta,x).
 \tag{4.4}
\]
This is literal reflection, without conjugating coefficient scalars. Both plus-axis leading coefficients are $e^{i\sigma m\theta}/(2i)$ in the real-polynomial $H_q$ convention. Complex conjugation of a real-transverse polynomial interchanges $z,w$; it must not be confused with conjugating a fixed complex plus axis.

For a fixed integer $j\ge0$, define
\[
 A_{q,j}=[x^{3j}e^{-i\sigma jr\theta}]\exp(qf^{q,\sigma}).
\]
It is independent of $\sigma$ by (4.4), and $A_{q,0}=1$. Since $f_1=f_2=0$, at degree $3j$ the exponential has at most $j$ positive-degree factors. The term with $j$ factors is $q^j f_3^j/j!$; every other term has at most $j-1$ factors. FD bounds every coefficient needed in these finitely many remaining products. Moreover $f_3$ has offsets in $\{-r,0,r\}$, so its inward extreme $-\sigma jr$ in the $j$-fold product comes only from $j$ inward extreme factors. Therefore
\[
 A_{q,j}=\frac{q^j a_q^j}{j!}+O_j(q^{j-1})
        =\frac{q^j a_*^j}{j!}+o_j(q^j).
 \tag{4.5}
\]
For each prescribed finite $J$, all $A_{q,j}$, $0\le j\le J$, are nonzero at every sufficiently large existing $q$. The threshold may depend on $J$. This assertion does not concern $j$ growing with a fixed $q$, or a common analytic radius.

## 5. Allowed origins separate, and every older contribution is exactly absent

We include the arithmetic gap argument rather than use historical C076 as a fact. The identity
\[
 \mu(q)^2=b(q+3/2)^2+(1-b)/4
 \tag{5.1}
\]
implies $\mu(q+h)-\mu(q)\to\beta h$ for each fixed positive integer $h$. Also $\mu'$ is bounded above on $[n,\infty)$.

If $\beta$ is irrational and infinitely many distinct allowed pairs $q<q'$ had bounded difference, some subsequence would have a fixed positive integer difference $h=q'-q$. The integer differences $\mu(q')-\mu(q)$ are bounded, so another subsequence has a fixed integer value $v$. Taking its limit gives $v=\beta h$, a contradiction.

If $\beta=u/v$ is rational, take relatively prime positive integers $u,v$ in this representation. For each allowed $q$ with $m=\mu(q)$, (5.1) gives the integer factorization
\[
 (2vm-u(2q+3))(2vm+u(2q+3))=v^2-u^2.
 \tag{5.2}
\]
If $u\ne v$, the fixed nonzero integer on the right has only finitely many signed integer divisor pairs: any divisor has absolute value at most $|v^2-u^2|$, and its partner is determined. Each pair determines $m,q$, so $\mathcal A$ is finite. If $u=v$, then $\beta=1$ and $\mu(q)=q+3/2$ is never an integer for integer $q$; there is no origin. Therefore unbounded $\mathcal A$ has irrational $\beta$ and the gap property just proved.

Consequently, for any fixed $G>0$, all sufficiently large $q\in\mathcal A$ have distance greater than $G$ from every other allowed origin. Indeed a contrary sequence gives infinitely many bounded-gap pairs with the smaller member tending to infinity. This proves both the preceding-origin and following-origin separation, including comparison with the finite low tail.

Now fix $J$, put $L=3J$ and $W_*=Jr$, and choose an actual $q\in B_{\mathcal K}$ so large that

1. every later allowed origin is greater than $q+L$;
2. $\delta(q-q')>cL+W_*$ for every earlier $q'\in\mathcal A$;
3. $m=\mu(q)>Jr$ and all coefficients (4.5), $j\le J$, are nonzero.

Such a choice is available because $B_{\mathcal K}$ is unbounded and the thresholds are finite after $J$ has been fixed.

For a degree $p\in[q,q+L]$, either sign of an older seed $q'$ has entire frequency support bounded by
\[
 |\ell|\le\mu(q')+c(p-q')
 \le\mu(q)-\delta(q-q')+c(p-q)
 <m-W_*.
 \tag{5.3}
\]
The middle inequality is the integrated strict slope bound. This is an exact support statement for the whole contribution, regardless of its scalar amplitude. It survives the theta-independent first-wall substitution, by fact 652aba28e912217b. Therefore no earlier seed contributes to any block $|\ell|=m-jr$, $0\le j\le J$, in that finite head. Later seeds have not begun. The two signs at $q$ have disjoint windows there, since $m>Jr$.

Equation (5.3) has retained all older and later origins. It does not replace them by a small error or set any actual seed coordinate to zero.

## 6. What belongs to the actual common trace hull

First, every angular Taylor coefficient of every actual germ $U_h$, and hence every coefficient of its first-wall plus axis $h$, belongs to $\mathcal M$.

Here is a proof that also covers a generating rectangle $V_0$ which does not approach the transverse origin. Pair with any $\psi\in\mathcal M^\perp$ using the inner product $\langle f,\psi\rangle=\int f\overline\psi$, linear in $f$. In the common analytic germ neighborhood, the scalar meridian function
\[
 (X,Y)\longmapsto\langle U_h(\cdot,X,Y),\psi\rangle
\]
is real analytic: the locally uniformly convergent angular/transverse series and Cauchy–Schwarz justify termwise pairing. It is zero on $V_0$. It is therefore zero throughout the connected smaller meridian neighborhood containing $V_0$ and the origin. One can prove this continuation by overlapping Taylor balls along a finite polygonal path in the neighborhood: all derivatives vanish at a point in the initial zero ball, and the convergent Taylor series extends that zero ball successively. All transverse Taylor coefficients at the origin are orthogonal to $\psi$. Since $\psi$ was arbitrary, they lie in closed $\mathcal M$.

This uses the analytic germ already supplied by membership in $\mathcal K$; it is not a new boundary-regularity or physical entrance theorem. No auxiliary value in material is used in a physical propagation argument. Alternatively, if the chosen generating product contains a sector approaching the origin, scaled difference quotients along its rays recover each homogeneous coefficient, and a finite Vandermonde system recovers all its monomials.

The physical multiplier, its inverse, the real-to-complex linear transverse substitution, and $\Phi_\pm,\Psi_\pm$ have coefficients independent of $\theta$ and nonzero constant or linear terms as appropriate. Every coefficient after one of these operations is a finite scalar linear combination of original coefficients. The inverse operations have the same property. Thus the closed coefficient span of $U_h$, of $V_h$, of $W_h$, and of the coefficients needed for $h=W_h|_{y=0}$ gives the asserted membership of every $h_p(\theta)$ in $\mathcal M$. No evaluation of an infinite formal canonical column in $\mathcal K$ is made.

Second, $\mathcal M$ is invariant under every physical absolute-frequency block projection
\[
 \Pi_0:L^2(\mathbb T)\to\operatorname{span}\{1\},\qquad
 \Pi_m:L^2(\mathbb T)\to
       \operatorname{span}\{e^{im\theta},e^{-im\theta}\},\quad m\ge1.
 \tag{6.1}
\]
We reconstruct this part of exposed MAIN01 V2 internally. For any generating field $u=U_h$ on the actual full-circle fluid product, the map $(\rho,Z)\mapsto u(\rho,\cdot,Z)$ is smooth with values in $L^2(\mathbb T)$. Difference quotients at interior meridian points, and their repeated limits, place every meridian derivative in $\mathcal M$. The exact physical equation gives
\[
 \partial_\theta^2u=B_{\mathrm{mer}}u,\qquad
 B_{\mathrm{mer}}=-\rho^2
       (\partial_\rho^2+\rho^{-1}\partial_\rho+\partial_Z^2+k^2).
 \tag{6.2}
\]
Its coefficients are theta independent, so
$\partial_\theta^{2j}u=B_{\mathrm{mer}}^ju\in\mathcal M$ at each interior meridian point.

Fix one generating trace $f$ and $\psi\in\mathcal M^\perp$. This actual analytic trace has some positive complex angular strip, by compactness of the real circle and local analyticity. Hence
\[
 A_\psi(t)=
 \left\langle\frac{f(\cdot+t)+f(\cdot-t)}2,\psi\right\rangle
\]
is holomorphic in a strip about the real $t$ axis. Its even derivatives at zero vanish by (6.2), and its odd derivatives vanish by evenness. Its Taylor series vanishes, so the same overlapping-disc continuation makes $A_\psi(t)=0$ for all real $t$. Its cosine series is
\[
 A_\psi(t)=\langle\Pi_0f,\psi\rangle+
              \sum_{m\ge1}\cos(mt)\langle\Pi_mf,\psi\rangle.
\]
The analytic Fourier decay of $f$ and Cauchy–Schwarz justify integration term by term. Taking each cosine coefficient gives $\langle\Pi_mf,\psi\rangle=0$. Thus $\Pi_mf\in\mathcal M$. Boundedness of $\Pi_m$ and density of the generating span extend this to $\Pi_m\mathcal M\subset\mathcal M$.

This proves only the two-sign block projection. It does not presume that the individual rotations, or the separate signs of a block, preserve the hull. The proof uses the original physical cylindrical coordinate and full Helmholtz equation, not the normalized logarithmic axis equation.

## 7. Actual finite clusters and the failure on one fixed arc

Choose $q$ as in section 5 and choose an actual $h\in\mathcal K$ with its seed pair $(c_+,c_-)=(c_{q,+}(h),c_{q,-}(h))$ nonzero. All other seed coordinates of this same field are left unchanged. Its degree-$q+3j$ axis coefficient has, by the coefficientwise formal decomposition, (4.4), (4.5), and exact isolation (5.3),
\[
 \Pi_{m-jr}h_{q+3j}
  =\frac{A_{q,j}}{2i}
       \{c_+e^{i(m-jr)\theta}+c_-e^{-i(m-jr)\theta}\}.
 \tag{7.1}
\]
Section 6 puts the left side in $\mathcal M$. Dividing by the nonzero scalar $A_{q,j}/(2i)$ and normalizing the one seed pair gives
\[
 v_j(\theta)=d_+e^{i(m-jr)\theta}+d_-e^{-i(m-jr)\theta}\in\mathcal M,
 \quad 0\le j\le J,\qquad |d_+|^2+|d_-|^2=1,
 \tag{7.2}
\]
with exactly the same $d_+,d_-$ in every block. The pair can depend on $q$ and $J$, and no lower bound on its unnormalized size is required.

Form the finite sum
\[
 v^{(J)}=\sum_{j=0}^J(-1)^j\binom Jj v_j
 =d_+e^{im\theta}(1-e^{-ir\theta})^J
   +d_-e^{-im\theta}(1-e^{ir\theta})^J.
 \tag{7.3}
\]
Because $m>Jr$, all its positive and negative frequencies are distinct. Orthogonality on the circle gives
\[
 \|v^{(J)}\|_{L^2(\mathbb T)}^2
   =2\pi\sum_{j=0}^J\binom Jj^2\ge2\pi.
 \tag{7.4}
\]
On the fixed arc $I=(-1/(4r),1/(4r))$, one has
$|1-e^{ir\theta}|\le r|\theta|\le1/4$. Also
$|d_+|+|d_-|\le\sqrt2$, by Cauchy–Schwarz. Thus
\[
 \|v^{(J)}\|_{L^2(I)}
       \le\sqrt{2|I|}\,4^{-J},\qquad
 \frac{\|v^{(J)}\|_{L^2(I)}}{\|v^{(J)}\|_{L^2(\mathbb T)}}
       \le\sqrt{|I|/\pi}\,4^{-J}\longrightarrow0.
 \tag{7.5}
\]
The normalized vectors are nonzero members of the **actual** common hull. The construction may use a different existing $q$ and a different actual field for each $J$. If one actual field has unbounded seed support, that one field suffices throughout. If every individual field has bounded support but their actual union is unbounded, the choice of a different field is legitimate. This covers both quantifier patterns.

Finally, an inequality with one constant on all finite original trace sums extends to their $L^2(\mathbb T)$ closure, since restriction to $I$ is a bounded operator. It would therefore hold for all vectors in (7.3), contradicting (7.5). For an explicit finite-sum version, normalize (7.3) to full norm one, and approximate it in full norm within $\varepsilon_J\to0$ by a finite trace sum $w_J$. Then
\[
 \|w_J\|_{\mathbb T}\ge1-\varepsilon_J,\qquad
 \|w_J\|_I\le \sqrt{|I|/\pi}\,4^{-J}+\varepsilon_J,
\]
so the finite trace sums themselves have restriction/full norm ratio tending to zero. The scalar divisions and approximation errors may be arbitrarily large or small before normalization; the proposed uniform inequality permits all finite sums and imposes no coefficient-size restriction.

We have proved the proposed implication in the author draft. If (Obs) is required on every nonempty short arc, its validity on this fixed $I$ forces $B_{\mathcal K}$ bounded. The canonical coefficient map then injects $\mathcal K$ into the finite vector space $\mathbb C^{2|B_{\mathcal K}|}$: zero seed coordinates imply zero complete formal series by fact c3b12ad171482057 and hence zero analytic germ. This proves the dimension bound. Finite dimension of $\mathcal K$ alone would not justify bounded support, since a single analytic field could in principle carry infinitely many seed coordinates.

## 8. Audit of the implication and remaining limitations

The proposed MAIN02 implication survives this targeted check. The previously unpaid FD step is proved here at exactly the finite-degree scope required. The only accumulation argument is on finite coefficient functions analytic near $t=0$, along unbounded **existing** origins; it is never an assertion of physical fields for real noninteger $q$. Both nonresonant characters, the degree-three bottom equation, the nonlinear degree-six row determining $f_3$, every inherited residual, and the final three-degree delay remain in the construction. Potential outside-cone residual coefficients are shown identically zero, not discarded.

The original-axis correction in (4.1) cancels exactly. Reflection fixes the two-sign seed ratio without assuming rotations of the nonrotating kernel. Arithmetic gaps and strict cones remove every other origin from the chosen finite head exactly. The physical PDE supplies the block projections, while analytic-germ coefficient extraction supplies the actual axis coefficients. These are two different steps.

The proof establishes a necessary condition for the specified short-arc consumer. It does not establish that the actual kernel has unbounded seed support. Nor does bounded support prove short-arc observation, mean exclusion, finite-dimensional trace hull, a physical entrance theorem, or an outgoing/source contradiction. No source has been altered or replaced: the fixed unit plane and complete outgoing response remain the data of the main problem, and this local conditional method statement does not impose a new equation on either. The original physical wall/fluid entrance remains the separate task assigned to max2.

All new claims in this manuscript remain AUTHOR-UNVERIFIED until any later whole native review allocated by main. No fact was submitted, no partial lemma was promoted, and no mathematical computation or helper was used. The exact dependency and reading ledger is SOURCE_READING_LEDGER.md in this directory.
