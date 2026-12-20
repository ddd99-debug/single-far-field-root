# A one-point test for exact physical symmetry at a smooth edge

**Original question.** At any fixed $k>0$ and real unit $d$, does the full complex FF4 column for the single coefficient-one plane $p(X)=e^{ikd\cdot X}$ distinguish all legal smooth three-dimensional sound-soft materials? See [the precise class](../problem.md). Here we give author-side obstructions for the half-turn search, not a decision on CB. Neither an analytic wall nor a mirror of either actual material is required.

## 1. Three consequences

Write $\Phi(v)=v/\log(e+v)$. We use the following local comparison. At a point put the origin there and take the common inward-to-fluid normal $n$ for two compared walls. Graph them by $x_n=h_j(Y)$ over their common tangent plane. Say the graphs satisfy the estimate
\[
            |h_1(Y)-h_2(Y)|\le C e^{-c\Phi(1/|Y|)},\qquad c>0 .            \tag{C1}
\]
At zero the right side means zero. A sufficient condition is identical full Taylor series and the following one-point remainder estimate on both graphs, for all $N\ge1$ on a common disk,
\[
       |h_j(Y)-T_{N-1}h_j(Y)|
         \le C^{N+1} N! \,(\log(e+N))^N |Y|^N .                             \tag{C2}
\]
Indeed take $N$ the integer part of $\delta\Phi(1/|Y|)$ for fixed sufficiently small $\delta>0$. The stronger Gevrey-2 condition $\sup |D^\alpha h_j|\le C^{|\alpha|+1}(|\alpha|!)^2$ on the disk implies (C2) by Taylor's theorem. Condition (C1) concerns the **difference** only. Arbitrarily rough common terms in the smooth graphs are allowed.

**I. Boundary field comparison.** Let $u_1,u_2$ be smooth to their respective walls from the same side in this local graph comparison. Each solves $(\Delta+k^2)u_j=0$ in its own fluid and is zero on its own wall. Suppose (C1) and equality of the complete one-sided field jets at the point. Then the fields coincide in a common open fluid neighborhood on that side. If the common field jet is nonzero, the two wall germs coincide as well. No incident field assumptions are needed for I.

**II. A plane to infinite order at a single seam point.** Suppose two legal materials $A,B$ have equal physical columns. At **one** exposed transverse crossing point $P$ with perpendicular normals suppose that the $B$ wall has infinite order contact with its tangent plane $\Pi$. Let $M$ be reflection in $\Pi$. Assume (C2) on $A$ at this point, or directly (C1) for $A,MA$. Then the actual $A$ wall is locally preserved by $M$, and $U_A$ is locally odd across $\Pi$ in the common fluid of $A,MA$. On the exposed side the $B$ wall contains an open planar patch. This excludes matching for either [half-turn template](core.md) by [one-patch.md](one-patch.md), §1. It also excludes matching whenever this common fluid of $A,MA$ near $P$ reaches the unbounded component of $G_A\cap M G_A$.

The plane need only be a Taylor comparison at one point, not along a seam arc. The hypothesis (C2) does not require *any* symmetry at the start. In particular II does not follow by testing the $B$ wall with [the one-sided fast-ray result](pressure-ray.md), whose decay is unavailable here. Nor does it require (W1) from [spectrum-wave.md](spectrum-wave.md), which compares to an entire plane or sphere and controls a second wall that may be a curved cylinder or a radial cone.

**III. The parity obstruction with no true mirror.** In §6 we apply I to a twisted smooth right-angle seam in the one-circle radial template. Both wall jets are allowed to agree with their horizontal reflections along the seam while the actual walls differ arbitrarily close to it. Only **one** comparison (C1) is needed, on $A$ at one chosen reflection-fixed point. The incident plane rules out matching. The transported jet parity and the estimate are both essential to the argument.

## 2. A tilted boundary estimate

We give details of the quantitative ingredient for I. Let $\mathcal D$ be any smooth fluid side at $0$, with normal $n$ pointing into this fluid. For $r=|X|$, $t=-\log r$ and $\omega=X/r$ put
\[
           \varphi=t+r^{1/2}+K\, n\cdot X .
\]
Take $K$ a sufficiently large fixed positive constant. On the physical boundary $\nu$ pointing **out of the fluid** satisfies $\nu\cdot n\le-1/2$ and $|X\cdot\nu|\le C r^2$. Hence
\[
   \partial_\nu\varphi=(-1+r^{1/2}/2)\frac{X\cdot\nu}{r^2}
                     +K n\cdot\nu\le0
\]
near $0$. The same sign holds in the product metric $dt^2+g_{S^2}=r^{-2}dX^2$. The tilt is used only to give the correct sign on an arbitrary curved smooth boundary.

Use product measure $dt\,d\omega$ and write $\nabla,\Delta_c$ and $\operatorname{Hess}$ for the cylindrical gradient, Laplacian and Hessian. With $w=r^{1/2}v$,
\[
          (\Delta_c-1/4+k^2r^2) w=r^{5/2}(\Delta+k^2)v .
\]
We claim that for sufficiently small fixed $r_0$, sufficiently large $\tau$, smooth $v$ compactly supported in $0<r<r_0$ up to this boundary and zero on it,
\[
     \tau^3\int r^{1/2}|e^{\tau\varphi}w|^2
        \le C\int e^{2\tau\varphi}r^5 |(\Delta+k^2)v|^2 .                   \tag{C3}
\]
Both integrals are over the fluid in cylindrical measure. For $V=e^{\tau\varphi}w$ split the conjugate of $\Delta_c-1/4$ into
\[
     S=\Delta_c+\tau^2|\nabla\varphi|^2-1/4,\qquad
     B=-2\tau\nabla\varphi\cdot\nabla-\tau\Delta_c\varphi .
\]
Integration by parts gives
\[
\begin{split}
 2\Re\langle SV,BV\rangle
   &=4\tau\int \operatorname{Hess}\varphi(\nabla V,\nabla\bar V)
     +4\tau^3\int\operatorname{Hess}\varphi(\nabla\varphi,\nabla\varphi)|V|^2\\
   &\quad-\tau\int(\Delta_c^2\varphi)|V|^2
        -2\tau\int_{\partial\mathcal D}(\partial_{\nu_c}\varphi)
                                      |\partial_{\nu_c}V|^2 .
\end{split}                                                               \tag{C4}
\]
Here $\nu_c$ and boundary measure are cylindrical. Indeed the derivative of $|\nabla V|^2$ from the transport term cancels the $\Delta_c\varphi\,|\nabla V|^2$ term after one integration. On the boundary the tangential derivatives vanish and the remaining normal term has the displayed sign. The potential term comes from differentiating $\tau^2|\nabla\varphi|^2-1/4$ along $\nabla\varphi$. These scalar integrations work on the product manifold without commuting a Laplacian past a vector field.

The Hessian is $(r^{1/2}/4)\,dt\otimes dt+O_K(r)$, $|\Delta_c^2\varphi|\le C_K r^{1/2}$, $\nabla\varphi=\partial_t+O_K(r^{1/2})$. Thus the large cubic term dominates $c\tau^3\int r^{1/2}|V|^2$. The only troublesome gradient contribution is at most $C_K\tau\int r|\nabla V|^2$. For every $\delta>0$ it is bounded by
\[
     \delta\|SV\|^2+C_{K,\delta}\tau^3\int r|V|^2 .
\]
For this, integrate $-\Re\int r\bar V\Delta_c V$ by parts. The extra term uses $\Delta_c r=r$, and replacing $\Delta_c V$ by $SV$ costs at most $C\tau^2\int r|V|^2$ before multiplication by $\tau$. Apply Cauchy to $\tau\int r|V||SV|$. Choose $\delta<1/2$ and then $r_0$ small. The sum $\|SV\|^2+\|BV\|^2+2\Re\langle SV,BV\rangle$ now controls the left of (C3), first for $k^2r^2$ omitted. Its squared cost $k^4\int r^4|V|^2$ is absorbed after shrinking or increasing $\tau$. This proves (C3) with constants independent of the power $\tau$.

## 3. From zero jet to a uniform exponential bound in the fluid

Extend $u_2$ smoothly across its own wall locally and let $W=u_1-\widetilde u_2$ on $\mathcal D$, the fluid of wall 1. Such an extension follows by the smooth graph chart, for instance summing the Taylor terms at the wall with successively smaller cutoffs on the missing side for convergence in each fixed differentiability order. It is used for estimates only. We have
\[
    |(\Delta+k^2)W|\le C e^{-c_1\Phi(1/r)}\text{ on }\mathcal D,\qquad
    |W|\le C e^{-c_1\Phi(1/r)}\text{ on }\partial\mathcal D .              \tag{C5}
\]
Indeed the extended residual vanishes in fluid 2 and on its wall, and outside that fluid in $\mathcal D$ the vertical displacement to wall 2 is bounded by (C1). The smooth residual is Lipschitz, and the same argument with the zero trace bounds the wall value. This does not assert the extended function solves the equation on the wrong side.

Let $L(X)=W(h_1(Y),Y)$ with $Y$ the projection onto the common tangent plane. It is a smooth function of $Y$ alone, with (C5) decay and zero jet. Its first and second derivatives have the same type of bound with decreased exponent. Indeed at $Y\ne0$ the bound is uniform with decreased exponent throughout the disk of radius $|Y|/2$, since $\Phi(v/2)\ge\Phi(v)/2$. A difference stencil of order $m\in\{1,2\}$ at step $\epsilon^{1/(m+1)}$, where $\epsilon$ is this small supremum bound, costs $O(\epsilon^{1/(m+1)})$ by Taylor's formula and the bounded next derivative. The step fits the disk. These bounds on $Y$ imply the corresponding bounds in $r$.

Consequently $v=W-L$ is smooth up to the boundary, is flat to every order at the origin by hypothesis, is zero on the boundary, and has residual bounded by $C e^{-c_2\Phi(1/r)}$. Use a fixed outer cutoff equal to one near the origin in (C3). An additional inner cutoff excluding $r<\epsilon$ may first be used and then sent to zero for each fixed $\tau$. All its commutators vanish in the limit by the full zero jet. The outer cutoff costs only $C^{\tau+1}$ in the weighted norm. On the support $\varphi=-\log r+O(1)$ and $\varphi\ge-\log r$ by shrinking $r_0$. The remaining right side is bounded for positive integers $\tau$ by
\[
               \big(C\tau\log(e+\tau)\big)^{2\tau}.
\]
For example the radial integral is bounded by $C^{2\tau+2}\int_1^\infty v_*^{2\tau}\exp[-c_2\Phi(v_*)]\,dv_*$ with $v_*=1/r$. Substitute $u=\Phi(v_*)$ and use $v_*\le C(1+u)\log(e+u)$ and $dv_*/du\le C\log(e+u)$. The bound follows from
$\log(e+u)\le\log(e+2\tau)+u/(e+2\tau)$ and the factorial moment of $e^{-c_2u/2}$, as in [spectrum-wave.md](spectrum-wave.md), §2.

On $r<\rho$ in the inner fixed chart the left of (C3) bounds $\tau^3\rho^{-2\tau}\int |v|^2\,dX$ since $r^{1/2}|w|^2 dt\,d\omega=r^{-3/2}|v|^2\,dX$. Therefore
\[
     \|v\|_{L^2(\mathcal D\cap B_\rho)}
            \le (C \rho\tau\log(e+\tau))^\tau .
\]
Take $\tau=\lfloor\delta\Phi(1/\rho)\rfloor$ for a sufficiently small fixed $\delta>0$. Adding $L$ yields
\[
       \|W\|_{L^2(\mathcal D\cap B_\rho)}
                           \le C e^{-c_3\Phi(1/\rho)} .                    \tag{C6}
\]
This also gives a uniform pointwise bound of this type in $B_{\rho/2}\cap\overline{\mathcal D}$ with another exponent. One can average in balls of radius $e^{-c_3\Phi(1/\rho)/4}$, using uniform positive volume fraction on the smooth side and a bounded first derivative. Thus the power estimate has been optimized *after* the flat cutoff was removed. No control on the growth of individual derivatives of either true field was required.

## 4. Returning to a homogeneous equation and proving I

Work now with the actual difference $W=u_1-u_2$ only where both fields are genuine solutions. The previous bound says that throughout this common fluid near the point
\[
                       |W(X)|\le C e^{-c_4\Phi(1/|X|)} .                   \tag{C7}
\]
Write $x=X\cdot n$. Both walls satisfy $|h_j(Y)|\le C|Y|^2$. Let $z=x+i t_*$ and $\Re(1/z)>D$ for a sufficiently large constant $D$. Thus $x>D|z|^2$ and $|z|<1/D$. The whole real disk $(x,Y)$ with $|Y|\le2|z|$ lies in both fluids with a three-dimensional ball of radius at least $c |z|^2$ available at each such point. On those balls (C7) holds with $|z|$ in place of $|X|$ and smaller exponent. Interior Helmholtz estimates there give the same exponential scale for every **fixed** order of derivative at the disk, with a possibly decreased exponent, since the derivative losses are only powers of $|z|^{-1}$. These estimates follow directly by harmonic lifting and the Poisson formula on the smaller balls.

For any fixed Cartesian derivative $w=D_X^\alpha W$ use the Cauchy wave on the base plane
\[
        V_{t_*t_*}=(\Delta_Y+k^2)V,\qquad
        V(x,0,Y)=w(x,Y),\quad V_{t_*}(x,0,Y)=i w_x(x,Y).
\]
It gives a holomorphic function $f_\alpha(z)=V(x,t_*,0)$ on this region with
\[
                 |f_\alpha(z)|\le C_\alpha e^{-c_\alpha\Phi(1/|z|)} .       \tag{C8}
\]
Here are details of both assertions. Finite propagation uses only the disk of radius $|t_*|$, where both true fields solve Helmholtz. The difference $V_{t_*}-iV_x$ solves the same wave equation with both data zero there. Use fixed smooth extensions locally in the parameter $x$ before differentiating, with the final value independent of extensions by the strict disk margin. For the bound, cut off the data at radius $2|z|$ equal to one on the smaller disk and apply wave energy after finitely many base derivatives followed by Sobolev embedding in dimension two. The cutoff costs polynomial factors only. The time interval is bounded and the constant potential adds only a bounded growth factor. These wave arguments are also spelled out in [spectrum-wave.md](spectrum-wave.md), §3.

The bounded holomorphic function $F(w_*)=f_\alpha(1/w_*)$ on $\Re w_*>D$ is zero. Indeed if nonzero choose a real $w_0>D+1$ with $F(w_0)\ne0$ and map the disk by
\[
            w_*=D+1+(w_0-D-1)\frac{1+\zeta}{1-\zeta}.
\]
Normalize by an upper bound so the modulus is at most one. The circular means of minus the logarithm of the modulus are bounded above by its center value by subharmonicity of the logarithm. But at boundary angles $\theta\ne0$ the values lie on the interior line $\Re w_*=D+1$, where (C8) gives a lower bound $c'\Phi(1/|\theta|)-C'$ for the negative logarithm as $\theta\to0$. Its integral diverges. Fatou contradicts the mean bound. This argument requires the uniform tangential decay of (C8), and would fail using only decay on the inward real ray.

It follows for each $\alpha$ that $D_X^\alpha W(x,0)=0$ for $0<x<1/D$ with a common geometric $D$. Real interior analyticity gives equality in the local common open fluid. To deduce equality of the wall germs when the common field jet is nonzero, suppose for instance $h_1>h_2$ at a sequence approaching zero. The common equality extends to $h_1$ by continuity and gives $u_2(h_1(Y),Y)=0=u_2(h_2(Y),Y)$ on the open set of strict inequality near the point. We use the connected local graph epigraph of $\max(h_1,h_2)$ in a small box. Dividing the Taylor identity by $h_1-h_2$ gives
\[
 \partial_x u_2(h_2(Y),Y)=-(h_1-h_2)(Y)
       \int_0^1(1-\lambda)\partial_x^2 u_2(h_2+\lambda(h_1-h_2),Y)\,d\lambda .
\]
All derivatives of $h_1-h_2$ vanish at zero by (C1). Differentiating on this open set and taking limits forces the left side to have zero jet in $Y$. Together with the zero trace this gives zero full jet by the elliptic equation in the graph coordinates, impossible. The reverse strict inequality is treated with the fields exchanged. This proves I.

## 5. A crossing can supply the required field jets

Assume II and let $F$ be the formal Taylor series of $U_A$ at $P$. This series is nonzero. Here is a direct verification using §2. A flat $U_A$ would satisfy (C3) after cutting off as in §3, with right side only the outer cutoff term $C^{2\tau+2}$. Taking $\rho$ fixed with $C\rho<1$ and sending $\tau$ to infinity gives zero in an open part of $G_A$, contradicting connectedness and $U_A=p+O(1/|X|)$ at infinity.

The two true field jets at the seam agree by limits from the unbounded common component, using equality there by Rellich and unique continuation. Thus $F$ vanishes formally on both walls. Since the full $B$ graph is tangent to $\Pi$ to infinite order at the point, $F|_\Pi=0$ formally. The series $F+F\circ M$ has zero value and zero normal derivative on $\Pi$, so vanishes as a formal series by the Helmholtz recursion in the normal variable. These are Cauchy jets only.

In particular $F$ is also formally zero on $MA$. The tangent planes of $A$ and $MA$ agree with the same oriented normal by perpendicularity. The graphs $h_1,h_2$ of $A,MA$ then have equal Taylor series. Indeed write $H_m$ for the first homogeneous term of $F$. It is harmonic and vanishes on $x=0$ in these graph coordinates. The polynomial $\partial_x H_m(0,Y)$ cannot vanish identically by the harmonic recursion. The formal divided difference
\[
 \int_0^1\partial_x F(h_1+\lambda(h_2-h_1),Y)\,d\lambda
\]
has this polynomial as its first nonzero term, since both graphs start in degree at least two. Multiplying by $h_2-h_1$ gives the zero series, proving the claim by absence of zero divisors. Reflection acts orthogonally on the tangent plane, so (C2) on $A$ implies (C2) also on $MA$, with the same remainder bound in a Euclidean norm. Thus (C1) follows if not directly assumed.

Apply I to $U_A$ and $-U_A\circ M$. The two fields are genuine homogeneous solutions on the respective sides, and their one-sided jets agree. This gives local equality of the two wall germs and the claimed oddness. Within any sufficiently small closed angular cone about the inward-to-fluid normal of $A$ both fields are then genuine solutions and $U_A$ vanishes on $\Pi$. Use a narrower such cone about that normal **in** $\Pi$ and graph $B$ there over $\Pi$. The graph and the joining segments to $\Pi$ lie strictly inside $G_A$ away from $P$, since the graph has infinite order contact. This is the exposed side with $U_A=0$ on $B$. Were there points of strict discrepancy arbitrarily close to $P$ within that cone, the divided Taylor argument at the end of §4, now on an open subset of this cone, would force the full field jet to vanish. The discrepancy therefore vanishes on an open planar patch.

The half-turn conclusion follows from the zero-curvature argument cited in §1. More generally, if this local comparison component reaches infinity, unique continuation would give $p(X)+p(MX)=O(1/|X|)$ throughout the end. A plane reflection either leaves the phase unchanged, or changes its direction. In the first case the sum is $2p$ and in the second case the two different real wave vectors cannot cancel throughout the end, for example by averaging the squared modulus on large balls. This proves II.

## 6. Transport of two formal parities without a physical mirror

Keep the radial geometry of [core.md](core.md), $R(X_1,X_2,z)=(-X_1,-X_2,z)$, $B=RA$, $d=e_3$. Denote the single seam by $\Gamma$, and the connected exposed open faces by $S_A,S_B$. Assume the crossing is perpendicular throughout $\Gamma$. Use arclength with normal frame
\[
              e_1=N_B,\quad e_2=N_A,\quad T=e_1\times e_2,
                \qquad \omega=e_1'\cdot e_2 ,
\]
where $N_A,N_B$ are outward unit normals. The hypotheses of III are the following.

* The twist $\omega$ has only finite-order zeros.
* Some reflection $M(X_1,X_2,z)=(X_1,X_2,2b-z)$ maps $\Gamma$ to itself with a fixed point $Q$ there. At every $P'\in\Gamma$, the Taylor germs of $MA$ and $A$ agree as **oriented** wall graphs at $P'$. This is an equality of formal series only. It holds then also for $MB,B$ since $R,M$ commute.
* At $Q$, (C1) holds for $A,MA$. For example (C2) there suffices. We impose no control away from that point on the rate of flatness of the mirror discrepancy.

**Claim.** No such radial half-turn pair can match. We do not need $G_A\cap M G_A$ to be connected. Compared to [spectrum-skew.md](spectrum-skew.md), §2, this replaces the actual mirrored collar by formal data, and the end-accessibility condition by the geometry of the connected open faces.

Assume equality and let $U$ be the common total on the unbounded common fluid $E$. It is $R$-even. Use at every point of $\Gamma$ the two formal field germs
\[
            W_\pm=U_A\pm U_A\circ M .
\]
They may be obtained by any smooth local extensions of $U_A$ at the two points in question. All differential relations below are statements about their jets along the seam. Each series solves Helmholtz formally, is $R$-even as a family along the seam, has respectively even or odd $M$ parity, and vanishes formally on both wall germs. For $R$-evenness, the jets of $U_A$ at seam points equal those of $U$ by limits in $E$, and $R$ commutes with $M$. The mirror terms in the Dirichlet conditions use exactly the formal wall hypothesis. There is no assumed sector on which the actual sums vanish on both faces.

### 6.1. Both formal series at $Q$ are nonzero

If either full series vanished there, I would give $A=MA$ as wall germs at $Q$ and $U_A=\mp U_A\circ M$ in their common local fluid. The ordinary field jet of $U_A$ is nonzero by §5. At $Q$, $M$ fixes each oriented normal, hence fixes the transverse direction $N_B$ of the exposed $A$ side. Since $M\Gamma=\Gamma$ and $A=MA$ locally, $M S_A$ and $S_A$ agree on an open patch adjacent to $Q$. Both are connected analytic surfaces in their interiors by [one-patch.md](one-patch.md), §1. Their compact closures have the identical omitted rim $\Gamma$. Equality of germs is open and also closed on $S_A$. At a limit point of such germs in $S_A$ one also lies in $M S_A$ by compactness and exclusion of the rim. The tangent planes agree by passage to the limit and the analytic graphs agree by the identity theorem. Thus $M S_A=S_A$, using the involution. Also $M S_B=S_B$. The outer boundary is preserved, so its unbounded exterior $E$ is preserved. The actual local identity of fields on the common side now propagates through $E$ to infinity, contrary to $e^{ikz}\pm e^{ik(2b-z)}$ not decaying. This proves the assertion for both signs.

### 6.2. How to cross all the other zeros of twist

We recall the exact right-angle finite Taylor calculation of [spectrum-skew.md](spectrum-skew.md), §2.1, following R147. In the normal plane take wall angles along the positive frame rays to be $j\pi/2+b_j r+c_j r^2+O(r^3)$ for $j=0,1$, and put $J=c_0+c_1$. For the first transverse section not identically zero along the seam of a smooth jet family solving Helmholtz with both wall trace jets zero, the section has the form $r^m A_m(s)\sin(m\theta)$ with even $m\ge2$. Its coefficient satisfies
\[
         2\omega A_m'+(\omega'+2(m+1)J)A_m=0 .                             \tag{C9}
\]
This is a jet identity. For clarity, conjugation by the square root of the tubular longitudinal factor removes transverse first derivatives. The longitudinal operator on the first section, through its own degree, is $(\partial_s-\omega\partial_\theta)^2$ plus a scalar. The degree $m+1$ correction is harmonic, $-mA_m[b_0\cos((m+1)\theta)+b_1\sin((m+1)\theta)]$, fixed by the two traces. Projecting the degree $m$ equation on $\sin((m+2)\theta)$ over the right angle gives the two contributions $-m(m+2)A_mJ$ from the shifted endpoints and $-m(m+2)(2\omega A_m'+\omega'A_m)/(2(m+1))$ from the longitudinal derivative. Their sum is zero. The same computation in formal series at an individual point is valid for the first transverse section with a nonzero arclength Taylor series there. Lower sections with zero Taylor series drop out after every finite differentiation.

One cannot merely presume the formal $W_\pm$ have finite order everywhere. For this next step use **the true $U_A$ by itself**. It has finite order at each point by §5 and satisfies the two formal traces. At every twist zero of order $h\ge1$ at $s_0$, apply the pointwise formal version to $U_A$. If the section used has arclength order $\ell$, (C9) forces $J$ to vanish through order $h-2$ and gives
\[
           (2\ell+h)/(m+1)=-2\lim_{s\to s_0}(s-s_0)J(s)/\omega(s).           \tag{C10}
\]
In particular $J/\omega$ has at most a simple pole with smooth remainder at each twist zero, as a fact about the geometry alone.

For each sign now choose the least transverse degree $m_\pm$ not identically zero somewhere along the connected seam. Such degrees exist by §6.1. Their coefficients solve (C9) exactly as smooth functions on the seam. Off the twist zeros a nonzero branch is a constant times
\[
        |\omega|^{-1/2}\exp\!\left(-(m+1)\int^s J/\omega\right).
\]
At every endpoint its logarithmic derivative has at most the simple pole just proved. The solution there is a real power of distance times a smooth nonvanishing factor on the one side. Smoothness forces a nonnegative integer order and a nonzero derivative of that order. It cannot die on the next interval. There are only finitely many zeros by compactness and their finite orders. Thus both leading coefficients have finite order everywhere, and (C10) applies to them at every zero. This avoids any use of boundary uniqueness for a field combination on a nonexistent reflected collar.

### 6.3. Parity contradiction

Take a pole $P$ on the incident axis. There $R$ reverses arclength and interchanges the two frame vectors, so $\omega$ is even there. Write $h_P$ for its order, even and possibly zero. The two orders $\ell_{\pm,P}$ of the leading coefficients have the same parity. For $h_P=0$ both are zero by the regular equation. Otherwise cross-multiply (C10) for the two signs after dividing the even numerators by two, using odd $m_\pm+1$. Interchanging the normal variables multiplies $\Im(\xi+i\eta)^m$ by $-(-1)^{m/2}$. Since both families are $R$-even, $(-1)^{\ell_{\pm,P}}=-(-1)^{m_\pm/2}$. Hence $m_+\equiv m_-\pmod4$.

At $Q$ the reflection reverses arclength and fixes both oriented normals. Thus $\omega$ is odd, with odd order there. Cross-multiplying (C10) modulo four with $m_++1\equiv m_-+1\pmod4$ gives $\ell_{+,Q}\equiv\ell_{-,Q}\pmod2$. The two $M$ parities require opposite orders modulo two, a contradiction. This proves III.
