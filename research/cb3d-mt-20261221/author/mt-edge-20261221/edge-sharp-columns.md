# Simultaneous real and imaginary transverse columns on one physical ray

Use §§1–4 of **edge-sharp-rays.md**. Write $D_*$ for the positive right side of (B2), or of the improved (B2) for a matched orthogonal mirror pair. For the material in the question the corresponding bound on a clear mirror ray is (B3). Here the independent coefficients can test both phases of the *same* actual experiment. The mirror-even derivatives and the measurement $\partial_x$ play distinct roles.

## 1. The column test

Take any unit $t\perp e$. Write $\mathcal A(\omega)$ for the true far-field coefficient, so that $v(r\omega)=e^{ikr}\mathcal A(\omega)/(4\pi r)+O(r^{-2})$. Suppose first $\mathcal A(e)\ne0$. Let $V=U$ or $v$ and let
$$
           V_T=\sum_{q=0}^Q c_q\,\partial_t^{2q}V ,
                  \qquad c_q\in\mathbb C
$$
with arbitrary finite $Q$ and not all $c_q$ zero. Then
$$
      \limsup_{L\to\infty}\frac{1}{L}
       \#\{0\le j\le L:\ \Re\partial_e^j V_T(P)\ne0\}\ \ge\ D_* .     \tag{C1}
$$
Equivalently, after deleting **any** row set of upper density less than $D_*$ from the array
$$
        \left(\Re\partial_e^j\partial_t^{2q} V(P),\
                    \Im\partial_e^j\partial_t^{2q} V(P)\right)
                            _{j\ge0,\ q\ge0},
$$
the entire collection of its real columns, both entries for every $q$, is linearly independent over the reals. This includes $q=0$, allows the coefficients to depend on the choice of removed rows and uses no uniform lower bound on their magnitudes. If $\mathcal A(e)=0$, the same assertion holds starting at some finite $q_0$ for the selected $t,e$ and actual material, with all coefficients $c_q$ below $q_0$ taken zero.

In particular a matched mirror pair has **all** odd mirror-normal columns zero on the visible mirror and at $P$ by smooth limits, whereas at each clear direction in (3) with nonzero $\mathcal A(e_m)$ the even mirror-normal columns ($t=e_x$) have the independence (C1). All but finitely many $m$ have nonzero $\mathcal A(e_m)$, whether or not matching holds, by §4. The assertion on the odd columns only uses matching. The conclusion on all even columns is independent of a formal-wall row restriction and does not prescribe the undetermined columns in an inverse construction.

## 2. The outgoing derivative calculation

For complex $z$ of large modulus and bounded $s$ one has the convergent expansion
$$
             v(P+ze+st)
                 =e^{ikz}\sum_{m\ge1} z^{-m}A_m(s).                \tag{C2}
$$
The $A_m$ are polynomials of degree at most $2(m-1)$, with $A_1=e^{ik e\cdot P}\mathcal A(e)/(4\pi)$. To verify this more precisely put $y=1/z$ and write
$$
      e^{-ikz}v(P+ze+st)
         = y B(y,ys)
           \exp\!\left[ik\,\frac{\sqrt{1+y^2s^2}-1}{y}\right],
                                                                  \tag{C3}
$$
where $B$ is analytic near $(0,0)$. In fact the radius about $P$ is $z\sqrt{1+y^2s^2}$ and the direction is $(e+ys t)/\sqrt{1+y^2s^2}$. Green's formula on the compact wall gives the usual expansion at inverse radius zero analytically in this complex direction as well. Each compact-source distance is the radius times a square root tending to one, with difference from the radius analytic in the inverse radius. This proves (C3) and the coefficient at zero by the given far-field convention. The exponential has exponent beginning with $(ik/2)y s^2$, with later terms of the form $c_l y^{2l-1}s^{2l}$, $l\ge2$. The factors in $B$ pay at least one power of $y$ per power of $s$. These facts prove the degree bound and, for $B(0,0)\ne0$,
$$
      \partial_t^{2q}v(P+ze)
        =e^{ikz} z^{-q-1}
             \left(\frac{(2q)!}{q!}(ik/2)^q B(0,0)+O_q(1/z)\right).
                                                                  \tag{C4}
$$
In particular the first nonzero term of every such finite combination is supplied by the smallest selected $q$.

For the possible exceptional direction, replace $B$ by its even part $B_{\rm ev}$ in the second variable, with no change to any even column. This part is nonzero as an analytic germ: even $B(y,0)$ is not identically zero, by (B6) and $v(P)=-e^{ikd\cdot P}$. Write $B_{\rm ev}(y,w)=\sum b_{p,l} y^p w^{2l}$ and take
$$
       h=\min\{p+l:b_{p,l}\ne0\},\qquad
       R(\lambda)=\sum_{p+l=h} b_{p,l}\lambda^{2l}\ne0 .
$$
Substituting $s=\lambda/\sqrt y$ in the even part of (C3) gives a convergent analytic expression in $y,\lambda$ near zero of the form
$$
              y^{1+h}e^{ik\lambda^2/2}\big(R(\lambda)+O(y)\big).
$$
In particular the coefficient of $s^{2q}$ in that even part starts no earlier than $y^{1+h+q}$. Its coefficient at that order is $[\lambda^{2q}]e^{ik\lambda^2/2}R(\lambda)$. For $q\ge h$ this number is $(ik/2)^q/q!$ times
$$
                   \sum_{p+l=h} b_{p,l}(ik/2)^{-l}
                              q(q-1)\cdots(q-l+1),
$$
a nonzero polynomial in $q$. The empty product is one. Thus for all $q$ beyond a finite threshold it is nonzero. The leading orders are again strictly increasing, proving that no permitted nonzero combination cancels the outgoing analytic germ. The calculation does not assume that $B(y,w)$ is even.

## 3. Applying the multiplier and handling the actual incident wave

In the sector comparison (B5) one may take any finite number of fixed transverse derivatives before restricting to the ray. Indeed the disks and their collars used there lie strictly inside the real fluid or true glued union. Interior estimates on these collars for the error of the two Helmholtz solutions and the scaled wave energy give the same estimates at the cost of powers of $\rho_l^{-1}$, absorbed in the exponent. On the cap balls Cauchy gives the corresponding bound for successive derivatives and the same fixed-order Taylor convergence. Thus §3 of **edge-sharp-rays.md** applies directly to $\Re V_T$. In §4 the wall-kernel continuation after differentiation has exactly the same angular clearance, by compactness and the same distance roots. The outgoing term now has the form (B6) with a nonzero germ by §2 here.

For the total the incident contribution is the real part of
$$
        e^{ik d\cdot P}\exp(ik z d\cdot e)
                 \sum_q c_q(-k^2(d\cdot t)^2)^q
$$
on the real axis, continued with its conjugate partner. If its complex coefficient vanishes we use only the outgoing comparison. If nonzero and $|d\cdot e|=1$, this term provides a dominant parity of positive Laurent coefficients. If $|d\cdot e|<1$, it is exponentially smaller at the normalization of (B7). That equation for the nonzero outgoing combination therefore gives a whole parity in the remaining cases. The contradiction of §4 proves (C1). Notice that no auxiliary illumination was used to test imaginary components: choosing complex constants $c_q$ merely takes real linear combinations of derivatives for one physical solution.

## 4. Why the tested mirror directions have only finitely many exceptions

The complete far field is real analytic on the sphere by the wall integral. It is nonzero in the forward direction $d$. Here is a check of that fact and the sign in the convention above. Let $p=e^{ikd\cdot X}$ and $v=U-p$. For an enclosing sphere $S_R$, the imaginary flux of $U$ is zero by Green and the true Dirichlet trace. The plane has zero total imaginary flux by symmetry of the sphere. The scattered flux tends to $k(16\pi^2)^{-1}\int_{S^2}|\mathcal A|^2$. The mixed imaginary flux is exactly
$$
 \Im\int_{S_R}(\bar p\partial_r v-v\partial_r\bar p)\,dS
                         =-\Im \mathcal A(d).
$$
The first equality with the mixed terms follows by conjugating the second product. The last follows from the free outgoing exterior representation
$v(X)=\int_{S_R}(v(Y)\partial_{\nu_Y}\Gamma(X-Y)-\Gamma(X-Y)\partial_\nu v(Y))\,dS_Y$,
$\Gamma(Z)=e^{ik|Z|}/(4\pi|Z|)$, with $\nu$ pointing out of the enclosed ball, by taking its far field in direction $d$. Hence
$$
           \Im\mathcal A(d)
             =\frac{k}{16\pi^2}\int_{S^2}|\mathcal A(\omega)|^2\,d\omega
             >0 .
$$
If the norm were zero, Rellich and continuation would give $v=0$ in $G_A$, impossible at the actual wall. The mirror great circle contains $d$. Thus the far-field restriction there is a nonzero real analytic function, with at most finitely many zeros on that compact circle. In particular for all but finitely many indices of the distinct listed directions (3) the nonexceptional assertion of §1 holds whenever the given ray escapes.

These restrictions do not imply a sign for any odd derivative, and in particular do not rule out (1). They exclude among proposed matching states a fixed finite linear dependence of even transverse derivatives even after arbitrary changes confined to a sufficiently thin set of transverse Taylor orders in the tested radial direction.
