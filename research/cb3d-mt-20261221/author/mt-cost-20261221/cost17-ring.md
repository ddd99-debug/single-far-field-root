# An obstruction to exact matching in the circular auxiliary return

This is a restriction on the calibrated family of (RG10)–(RG22), even if the remote reflecting plates and every remote signal constraint are discarded. It uses the **actual real equation** on the auxiliary fluid. The local analytic comparison has angular frequency zero as in (RG10). No restriction on a general physical wall outside this family is asserted.

## 1. Local assumptions

Use $M(x,y,z)=(-x,y,z)$, $z+iy=\rho e^{i\theta}$, $t=\rho-b$, $a=(t-x)/\sqrt2$, $u=(t+x)/\sqrt2$. The mirror interchanges $a$ and $u$. Let $U$ be a physical exterior total for a bounded smooth Dirichlet solid with connected fluid and with incident $p=e^{iz}$. Let $\eta$ be one fixed unit scalar and $f=\Re(\eta U)$. In the ring application $\eta=1$. Write
$$
       T=T(x,t),\qquad T_{xx}+T_{tt}+(1+1/(4\rho^2))T=0,
                 \qquad T(h_0(u),u)=0.                         \tag{RF1}
$$
Here the last expression uses $(a,u)$ coordinates and $T,h_0$ are the analytic data of (RG10), with $h_0=O(u^3)$. In particular $T/\sqrt\rho$ is a genuine real Helmholtz solution independent of $\theta$.

In the working strip about the full seam let the actual wall be $a=H(u,\theta)$ with fluid above. Let the auxiliary real field $F$ solve the same real Helmholtz equation above
$$
               h_-(u)=h_0(u)-\sigma u^2\chi(u),\qquad
               \sigma>0,\quad 0\le\chi\le1.                   \tag{RF2}
$$
The cutoff is smooth, equals one near zero and is compactly supported inside the analytic collar. As at a physical zero of (RG21) suppose $H\ge h_-$ and $F=f$ in the actual fluid in this tube. Assume continuity up to the auxiliary wall. The graph bounds used below are just small slopes and a fixed housing for both walls. In particular on the small strip in question one may take $|H(v,\theta)|,|h_-(v)|\le |v|/8$, shrinking the original calibration strip in advance. Any fixed bound strictly below one works with corresponding adjustments of the intervals. The positive opening in the mirror plane belongs to the unbounded common exterior.

Let $u_*>0$ be the right endpoint of the support of $\chi$. The only additional data needed for the first obstruction are
$$
     F(h_-(u),u,\theta)=T(h_-(u),u)/\sqrt\rho
            \quad \text{on a neighborhood of }u_* .            \tag{RF3}
$$
They are automatic from (RG17) for every auxiliary density, since $\chi_0$ is supported within $\{\chi=1\}$. No assumption of smooth dependence on that density, and no smallness of its weighted cost, will be needed.

## 2. A local taper which cannot be paid at exact matching

**Claim.** Under these assumptions $f$ cannot equal $f\circ M$ on any nonempty open subset of the unbounded common exterior. In particular neither an exact full complex match nor any exact real mirror patch is possible in this family. This conclusion uses no remote test of $U$ at any point, no choice of pressure signs and no spectral information.

Suppose such equality holds. Real unique continuation gives it on the common unbounded component $E$. Equality of the two complex far fields would give the premise by the exterior outgoing uniqueness argument. So would zero of $\partial_x f$ on an exposed open mirror patch, by the real Cauchy argument with the automatically zero value of $f-f\circ M$ there.

The reflected function $f\circ M$ is defined and real analytic in the reflected physical fluid $u>H(a,\theta)$. This fluid contains the band $u>0$, $|a|<u/2$ in the small chart. Its portion $u/4<a<u/2$ is in both physical fluids and joins $a=u>0$ by increasing $a$ at fixed $u,\theta$. These diagonals connect inside the visible mirror opening along the whole circle and along decreasing positive radii. Thus the indicated portion is in $E$. On it $F=f=f\circ M$. For each sufficiently small positive interval about $u_*$ the set
$$
             h_-(u)<a<u/2,\qquad u\ \text{in the interval}
$$
with all angles is connected, is inside the auxiliary and reflected fluids, and meets that portion. Both $F$ and $f\circ M$ solve the homogeneous real equation there. They agree throughout by unique continuation. Hence the real field in (RF3) is the restriction of a field analytic across the auxiliary wall. This is where it matters that the mixed real component has been solved down to the auxiliary wall and must coincide with the physical real field on the returned domain.

Set $\zeta=a-h_0(u)$ and $v=u-u_*$. The function
$$
 D(\zeta,v,\theta)
       =\left(\sqrt\rho\,f\circ M-T\right)(h_0(u)+\zeta,u,\theta)
$$
is real analytic in a neighborhood of $\zeta=v=0$ for each angle, jointly with the angle in an angular chart. By (RF3) and continuity,
$$
                D(c(v),v,\theta)=0,\qquad
                c(v)=-\sigma (u_*+v)^2\chi(u_*+v).             \tag{RF4}
$$
The function $c$ is zero for $v\ge0$, flat at zero, and nonzero on a sequence $v_j<0$ tending to zero. This is true even for a cutoff with many disjoint nonzero intervals. We give the analytic implication explicitly. If $D=\zeta^m D_m$ for an analytic $D_m$, then $D_m(c(v_j),v_j,\theta)=0$ for every $j$ sufficiently large. Thus $|D_m(0,v_j,\theta)|\le C|c(v_j)|$ by the first derivative bound. A real analytic function of $v$ with this decay along the sequence must vanish identically near zero, by its lowest nonzero Taylor coefficient. This applies for every fixed angle. Hence the analytic coefficient $D_m(0,v,\theta)$ vanishes and another factor $\zeta$ can be removed. Starting with $m=0$ proves that every Taylor coefficient in $\zeta$ vanishes and $D=0$ on an open set.

Consequently $f$ agrees on an open subset of its own fluid with $T/\sqrt\rho$ up to reflection, which has no angular dependence. The generator $\mathcal L=z\partial_y-y\partial_z$ commutes with $\Delta+1$. Therefore $\mathcal L f=0$ everywhere on the connected own exterior. For arbitrarily large $\rho$, the circle $x=0$, $y^2+z^2=\rho^2$ lies in that exterior and $f$ must be constant on it. Choose two fixed $z_1,z_2$ with $\Re(\eta e^{iz_1})\ne\Re(\eta e^{iz_2})$, and on each such circle take the two corresponding points with positive $y$. The actual radiation condition gives
$$
       f(0,\sqrt{\rho^2-z_i^2},z_i)=
                      \Re(\eta e^{iz_i})+O(\rho^{-1}) .
$$
This contradicts constancy. In particular even if the exterior response were redesigned without any plate, the coefficient-one physical plane still forbids (RF4) at a match. The argument uses the full observable real component of the physical total through its radiation asymptotic. A general incident field with rotation-invariant real projection does not give this contradiction.

## 3. Consequence for the critical moment return

Suppose $B$ denotes the analytic homogeneous extension in (RG18) and $J=\mathcal P X$ the actual conjugated local potential for a density in the auxiliary tube. The notation $J$ here denotes the resulting field. On the small common region one has $\sqrt\rho F=T+B+J$. If $B$ is even under $M$ and $J$ is even on any open piece of the common exterior in this chart, then the contradiction of §2 applies. In particular this covers an even source supported in the negative-negative sector, since the full tube inverse is reflection invariant. It also covers a correction whose odd part vanishes only on a common source-free annulus. In fact it suffices for $B+J$ to be even on any visible open piece there. Merely choosing a different kernel representative to pay the even low jets cannot affect this argument while (RF3) is retained.

There is a stronger description of the impossible zero. At a putative match (or an even real patch) the above proof first gives $F=T/\sqrt\rho$ on an open set and hence on the connected upper auxiliary chart by continuation. Thus $B=-J$ on an open part of the annulus $r<d<R_1$, where $d=(a^2+u^2)^{1/2}$, $r$ bounds the source support and $B$ extends through the full tube $d<R_1$. By analyticity this holds throughout that annulus. Glue $B$ inside and $-J$ outside to obtain a homogeneous conjugated solution on the full tube $d<R_*$ with zero Dirichlet data at $d=R_*$. Coercivity of (RG1) gives $B=0$ and $J=0$ on its exterior annulus. No assertion that $X=0$ follows for unrestricted source densities. This reasoning goes through without identifying the orthogonal complements of any completed test spaces.

At the critical weight, if a choice pays the full real jet and gives the critical graph estimate (RG16) with $\lambda=1$, then the running costs in (TC10) are bounded by restricting the actual local graph to the transverse parameter. For an estimate originally in tangent coordinates use the same analytic change of variables and implicit polynomial proof as in (RG16), or take the cylindrical estimate directly from (RG14). The criterion (TC11) then forces equality and the contradiction in §2. The kernel estimate and root division in (RG12)–(RG16) for a *given* finite-norm source still work at $\lambda=1$. The inverse inequality yielding existence of such sources is not being used. If criticality has already furnished the evenness on an annulus, the first paragraph of this section is independent of (TC11).

## 4. The local even subspace on the auxiliary sheet

There is another obstruction that tests $B$ itself. It does not use (RF3). Suppose only that $B$ is a homogeneous conjugated real solution on a full tube around the circle, even under $M$ and zero on
$$
                    a=h_0(u)-\sigma u^2                           \tag{RF5}
$$
near $u=0$. These are precisely the conditions at the seam in (RG18) if the critical test has forced evenness. For any fixed $b>0$ and all but countably many $\sigma>0$ one has $B=0$. If $b^2>23/4$, the conclusion holds for **every** sufficiently small positive $\sigma$, with a single threshold for all transverse orders and angular modes.

Here is the explicit computation. It specializes the constant-coefficient angular case of (PC2) of **ring-pencil** to the **auxiliary** wall. We give a direct independent recurrence to show the signs and the fourth-order dependence on the retreat. Write
$$
 \begin{split}
   h_0(u)&=q u^3+w u^4+s u^5+O(u^6),\qquad c=-\sigma,\\
   1+\frac{1/4-n^2}{(b+(a+u)/\sqrt2)^2}
        &=\nu_n+\gamma_n(a+u)+\delta_n(a+u)^2+O_3,\\
   \nu_n&=1+(1/4-n^2)b^{-2},\qquad
   \gamma_n=-\sqrt2(1/4-n^2)b^{-3},\qquad
   \delta_n=\tfrac32(1/4-n^2)b^{-4}.
 \end{split}
$$
If a Fourier mode $B_n$ is nonzero it is real analytic in $(a,u)$, possibly complex-valued. Its least homogeneous term has degree $l\ge1$, is harmonic and vanishes on $a=0$. Put $z'=u+ia$, $C_m=\Re(z'^m)$, $S_m=\Im(z'^m)$ and $d^2=u^2+a^2$. Mirror evenness forces $l=2\bmod4$ and the initial polynomial is $S_l$ after dividing by a nonzero scalar. With $Q_l=(l+1)(l+3)$ the compatibility at degree $l+4$ is
$$
 0=\mathcal C_{l,n}(c)=
 s-2wc-3qc^2+2c^4+
          \frac{\delta_n-6\nu_n q-6\gamma_n c+12\nu_n c^2}{12Q_l}.
                                                                  \tag{RF6}
$$
For comparison with (PC1), there $d_{\rm PC}=q-2c^2$, $c_4=c^3-3cq+w$, and $\mu=s-2wc-3qc^2+2c^4$. Dividing the constant-coefficient (PC2) multiplier for mode $n$ by $4 b^2 Q_l$ yields (RF6).

For the direct calculation let $P_j$ denote the degree-$l+j$ polynomial, $P_0=S_l$. Omit the mode index on $\nu,\gamma,\delta$. Define a symmetric right inverse of the transverse Laplacian on polynomials by
$$
 \mathcal I(d^{2k}H_m)=
       \frac{d^{2k+2}H_m}{4(k+1)(m+k+1)}
$$
for any harmonic homogeneous $H_m$. The expansion in this basis follows at once from monomials in $z',\bar z'$. Set $P_1=b_1(C_{l+1}-S_{l+1})$. The next terms are
$$
 \begin{split}
 P_2&=b_2 C_{l+2}-\nu\mathcal I P_0,\\
 P_3&=b_3(C_{l+3}+S_{l+3})-
           \mathcal I\left(\nu P_1+\gamma(a+u)P_0\right),\\
 P_4&=b_4 S_{l+4}-
           \mathcal I\left(\nu P_2+\gamma(a+u)P_1+
                                         \delta(a+u)^2 P_0\right).
 \end{split}
$$
The harmonic parts are exactly the mirror-even ones at these orders. If $J_0=\mathcal I((a+u)S_l)$, its trace at $u=1,a=0$ and the $a$ derivative there are
$$
 J_0(1,0)=-\frac{l}{16(l+1)(l+2)},\qquad
 (J_0)_a(1,0)=\frac{l+1}{8(l+2)}+\frac{l-1}{16(l+1)}.
$$
The argument order in these two evaluations is $(u,a)$. Indeed $2(a+u)S_l=S_{l+1}-C_{l+1}+d^2(S_{l-1}+C_{l-1})$. Substitution of the graph $a=c u^2+q u^3+w u^4+s u^5+O(u^6)$ gives
$$
 \begin{split}
  b_1&=-lc,\qquad b_2=-lq-l(l+1)c^2,\\
  b_3&=-lw+\binom l3 c^3
          +b_1\left((l+1)q+\binom{l+1}2 c^2\right)
          +\frac{\nu l c}{4(l+1)(l+2)}+\gamma J_0(1,0).
 \end{split}
$$
In the next trace use
$$
 (a+u)(C_{l+1}-S_{l+1})=C_{l+2}-d^2 S_l,\qquad
 (a+u)^2 S_l=d^2 S_l+(d^4 C_{l-2}-C_{l+2})/2.
$$
The degree-$l+4$ coefficient of the boundary value is therefore
$$
 \begin{split}
 &ls-3\binom l3 c^2 q
   +b_1\left(-(l+1)w-2\binom{l+1}2 c q+\binom{l+1}3 c^3\right)\\
 &\quad-b_2\binom{l+2}2 c^2-\frac{\nu l q}{4(l+1)}
     +(l+3)b_3 c+\frac{\nu b_1(l+1)c}{4(l+2)}
                    -\gamma (J_0)_a(1,0)c\\
 &\quad-\frac{\nu b_2+\gamma b_1}{4(l+3)}
                   +\frac{l\delta}{12(l+1)(l+3)}.
 \end{split}
$$
The free $b_4$ has zero contribution. Collecting terms gives $l\mathcal C_{l,n}(c)$. In particular the fourth-power coefficient is exactly $2l$, independent of both the potential and the comparison. This proves the countable exception assertion since for each $(l,n)$ only four roots are possible.

To obtain the stronger conclusion, (RG10) gives $q=\nu_0/24$ and $w=\gamma_0/48$. In fact in the original $(x,t)$ variables the order-four term of $T/\sqrt b$ is $\nu_0(-x^2t^2/4+x^4/12)$ and the order-five term is $\sqrt2\gamma_0(-x^2t^3/4+x^4t/6)$. Evaluate at $x=t=u/\sqrt2$ using the leading term $au$. Higher corrections from the shift $a=h_0(u)$ start after degree five. At $c=0$ the reference $T$ is itself a solution with $l=2,n=0$. Consequently $s=-D_0/180$, where
$$
 D_0=\delta_0-6\nu_0 q=\frac{3}{8b^4}-\frac{\nu_0^2}4 .
$$
For $b^2>23/4$ one has $D_0<0$. At $n=0$ and $l\ge6$ the constant term $D_0(1/(12Q_l)-1/180)$ is bounded below by a positive constant independent of $l$. It remains positive for all small $|c|$ uniformly. At $l=2,n=0$ one has
$$
    \mathcal C_{2,0}(-\sigma)=
                   (3\gamma_0/40)\sigma+O(\sigma^2),
$$
which is strictly negative for small positive $\sigma$. For every mode
$$
 \mathcal C_{l,n}(c)-\mathcal C_{l,0}(c)=
    \frac{n^2}{12Q_l}\left(\frac{b^2-23/4}{4b^4}
                            -\frac{6\sqrt2}{b^3}c-\frac{12}{b^2}c^2\right).
$$
For sufficiently small $|c|$ the bracket is bounded below by a strictly positive constant. This preserves positivity for $l\ge6$, and for $l=2,n\ne0$ dominates the small negative term. There is no possible nonzero mode of $B$.

The size condition is available in the template in **receiver** without prescribing a different spectral level. For example cut the original radial correction off within $|v|<1/10$ in that construction. Outside it the unscaled radius is $e^v$. The maximum of $e^v\sqrt{1-v^2}$ is attained at $v=(\sqrt5-1)/2$ and is less than $3/2$, and the inner band has radius at most $e^{0.11}$. Thus the unscaled room before spectral scaling, also after the sufficiently small pole bump, lies in $-3<x<0,\ \rho<3/2$. In mode one the meridional substitution $f=\rho g$ gives the four-dimensional radial transverse energy $\int |g_\rho|^2\rho^3\,d\rho$ and mass $\int|g|^2\rho^3\,d\rho$ by integration by parts. Use zero extension to this cylinder and the common core off axis of **receiver**. In a four-dimensional ball of radius $R=3/2$, the positive function $\varphi=(1-\rho^2/R^2)(2-\rho^2/R^2)$ satisfies $-\Delta\varphi\ge12\varphi/R^2$ by differentiation. The ground-state identity on interior tests and then density give this lower bound for the transverse Rayleigh quotient. In the $x$ variable the Dirichlet bound is $\pi^2/9$. Thus the unscaled first mode-one level, which is $b^2$ after the choice of scale, is at least $12/(3/2)^2+\pi^2/9>23/4$. The obstruction of §2 itself needs no condition whatever on $b$.

## 5. Evenness alone if the edge data of the retreat are changed

There is a use for the last calculation even if (RF3) is removed. Keep the local zero trace of $B$ in (RF5), the genuine source decomposition (RG18), and a full Dirichlet inverse tube small enough to be covered by the analytic comparison (RG10). Assume that the auxiliary real equation is homogeneous on the side $a>h_0(u)$ in this tube, with $F$ defined there. Assume that on two open outer strips of the reference sheet $a=h_0(u)$, one with $u>0$ and one with $u<0$, $F$ has zero trace. In the calibrated geometry these two strips lie beyond the support of the measured changes, where (RG17) is zero and the auxiliary and true walls agree. They may be strictly inside the Dirichlet tube. All these statements concern a single fixed choice of charts, with the same inclusion of the real physical field in the auxiliary field as in §1.

For any nonexceptional retreat of §4 the condition $B=B\circ M$ then already forbids the zero, **without** assuming evenness of $J$ or a physical match. Indeed $B=0$. In a neighborhood just on the fluid side of the seam one thus has $\sqrt\rho F=T+J$. The source region of $J$ is excluded from $a\ge h_0(u)$ in the full tube by (RG2), (RG11) and the choice of $K,r$. Continuation proves this identity on the entire connected side $a>h_0(u)$ there. This side is connected for a sufficiently small disk, as the analytic graph tangent to $a=0$ cuts the disk at only two outer points, transversely. Consequently $J$ vanishes on both outer strips of $a=h_0(u)$. Away from the seam the field $J$ is real analytic across this entire reference sheet, because it stays at positive distance locally from the source support. Continuation of its trace along each signed half of the sheet shows that $J$ vanishes on the whole sheet in the tube, up to its measure-zero rim and seam. The two initial strips matter here, since continuation of the trace through the seam itself is not assumed.

On this side $J$ has no source and has the true zero Dirichlet trace at the outer radius of the tube by definition of $\mathcal P$. The trace just proved is zero also on the inner graph side. Its zero extension from this Lipschitz subdomain belongs to the energy space of the full Dirichlet tube. Testing the homogeneous equation by $J$ and applying the full-tube coercive bound gives $J=0$ there. Thus $F=T/\sqrt\rho$ in a region meeting the actual fluid, contrary to the fixed-plane argument in §2. The proof leaves open an altered calibration lacking both (RF3) and the two unperturbed strips, or one using a different comparison operator. It supplies no exclusion of arbitrary smooth mirror configurations.
