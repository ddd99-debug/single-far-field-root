# The physical union at the rim restores the winding test for the original (W5)

HM author proof extending turn.md and turn-transfer.md. **Use the original body in wave-body.md with the original sine on both sides.** In particular this concerns the same genuine plane experiment at $K=8$ and the same finite body, without passing to a limit or changing the exposed pressure. The earlier sufficient overlap of two separate Green representations is replaced by a single representation on their actual local union and a short complex detour. This supplies the entire missing continuation for the comparison in (T4).

## 1. Statement and local fluid

For the unmodified (W5) let $U=U_A$ be the true total and $W=\lambda U+V$ with $\lambda$ real and $V$ outgoing, smooth up to the wall, Helmholtz in the whole own fluid. Suppose
$$
            W=W\circ M\quad\text{in }E,\qquad
            [W\circ M,q_A]=0\quad\text{on the positive exposed collar}.    \tag{J1}
$$
Then $W=0$ and $\lambda=0$. Thus the real projection $\lambda\mathcal L+\mathcal L'H$ on any visible open plane patch cannot vanish identically for any nontrivial pair of real $\lambda$ and smooth real normal velocity $H$ on the whole wall. This covers unlimited bandwidth and velocities flat at the rim. It includes $\lambda=1,H=0$ but makes no assertion that a one-step correction obstruction alone would imply general nonlinear uniqueness. We use neither a pressure lower bound from (5) nor any angular analyticity of the control field.

Use the coordinates of turn.md. The variable $y=-x$ in this argument is the signed mirror coordinate, $t=r-a$ the real radial offset from the outer rim, and $\phi$ the real polar angle in the mirror plane. The transverse complex characteristics are $z=y-it,\ b=y+it$ and the density factors on both fields are $\sqrt{a+t}$. In a sufficiently small tube about the whole rim write $y=f_*(t,\phi)$ for the lower sheet of $A$, so $f_*=-t+O(t^2)$ uniformly. The upper sheets stay away. In this tube the own fluid of $A$ is $y>f_*$, and the own fluid of $MA$ is $-y>f_*$. They overlap only where $t>0$, in the interval $f_*<y<-f_*$. This is the **unbounded** common component by the fiber geometry in wave-body.md, since the gap connects to infinity along the plane outside the outer rim.

Consequently (J1) defines a single physical solution $W^\cup$ on the open local union
$$
        \mathcal U=\{y>f_*(t,\phi)\}\ \cup\ \{-y>f_*(t,\phi)\},
        \qquad W^\cup=
        \begin{cases}
                   W(y,t,\phi),& y>f_*,\\
                   W(-y,t,\phi),&-y>f_* .
        \end{cases}                                                   \tag{J2}
$$
The right sides use $W$ in the signed coordinates just specified. They agree on their open overlap. The solution is smooth in this union and has bounded derivatives of every fixed order up to both sides of its local boundary from within the union. Near the edge these bounds follow from the two smooth own solutions on their respective sides, not from regularity imposed on a general nonconvex wedge. The union did not fill the common material sector. It uses no identification of fields on any part of the hidden common fluid.

## 2. The actual Green domain for this one solution

Fix a real angle. For complex $y,t$ the Cartesian complex evaluation point is
$$
                 X=y e_y+(a+t)e_r(\phi),
$$
where $e_y$ denotes the direction of the signed coordinate $y=-x$ and $e_r$ the real radial unit vector of the transverse plane. Write $X_R,X_I$ for its real and imaginary parts and $u=|y|+|t|$. A sufficient open condition for the continued $W^\cup$ by Green representation near this point, for any fixed $\delta_0>0$ and $u$ sufficiently small, is
$$
 \min_{-1\le s\le1}
      \max\left\{
       \Re(t+y)+(\Im t-\Im y)s,\
       \Re(t-y)-(\Im t+\Im y)s
             \right\}>\delta_0 u .                                  \tag{J3}
$$
This is a minimum of the maximum. It does not require one fixed half-plane condition to hold for all $s$.

Here is the proof. Use a fixed small real truncation of (J2) near the chosen angle, with the artificial boundaries a positive distance from the evaluation neighborhood, and the real Green formula for $W^\cup$ there. The true boundary is piecewise smooth with a transverse edge. The formula follows also by cutting out a tube of radius $\delta$ about the edge before applying Green's identity at a fixed interior real point. The new area is $O(\delta)$ and the field and its first derivatives are bounded. No edge term remains.

For $X_R+i\lambda X_I$, $0\le\lambda\le1$, a singular real point of the complex kernel must be $X_R+v$ with $v\perp X_I$ and $|v|=\lambda|X_I|$ (at $\lambda=0$ use $v=0$). The two projected coordinates of $v$ along $e_y,e_r$ have the form
$$
                     (v_y,v_r)=(\Im t,-\Im y)s,\qquad |s|\le1 .
$$
This follows by orthogonality and the bound on length, also allowing the third angular component. The actual radial coordinate at $X_R+v$ differs from $a+\Re t+v_r$ by $O(u^2)$ since $a>0$. The actual angular change is $O(u)$, and $f_*=-t+O(t^2)$ uniformly. Thus (J3) puts **every** such point inside the real union (J2), including $X_R$ itself, for sufficiently small $u$. The artificial boundary remains away.

For every point $P_b$ on the integration boundary the complex squared distance $(X-P_b)\cdot(X-P_b)$ therefore avoids the whole nonpositive real axis. Indeed a nonpositive real value would require $X_R-P_b$ orthogonal to $X_I$ with length at most $|X_I|$, which was just excluded at some $\lambda$. Hence the principal square root in the three-dimensional Green kernel and its derivatives is holomorphic in a neighborhood of the evaluation point and throughout the admissible path, agreeing with the positive real branch. Shrinking imaginary parts to zero also preserves the condition. This supplies a single analytic continuation with **no branch choice left at any crossing of the two former half-plane tests**. Multiply by the common holomorphic factor $\sqrt{a+t}$ afterwards. The representation is needed only at fixed real angles, whereas the actual pressure continuation below uses its own angular strip.


## 3. Characteristic data and the actual sine

Retain (T2), (T3), (T7) and §§1–2 of turn-transfer.md for the true own field $U$ of (W5). The only input changed from (W6) is the positive-side oscillation. Define
$$
 \beta=40^{1/3},\qquad \mu=-1+i\beta,\qquad
 \theta=3\arctan(1/\beta),\qquad R=\cos\theta,\quad I=\sin\theta .
$$
Here $R,I$ are scalar constants, unrelated to the rotation and the aperture of the problem. We have $\pi/4<\theta<\pi/2$, in particular $R,I>0$. In the positive collar
$$
 S=C-\sqrt{1-(a+t)^2},\quad v=(.0005/S)^{1/3},\quad
 \alpha=.0005 C/a,\qquad t=\alpha v^{-3}(1+O(v^{-3})).
$$
We use $v$ here for the large root variable called $u$ in (T8). The sine in (W5) is exactly $\sin(\beta v)$. The exact lower graph in the signed coordinates is
$$
 \begin{split}
 f_*(t,\phi)&=-t-t^2/(2a)+L(t)+L_-(t)+L_e(t,\phi),\\
 L(t)&=\ell_0 v^{-6}e^{\mu v},\qquad
              \ell_0=-.2(.0005)^2/(4ia),\qquad
 L_-(t)=\overline{\ell_0}v^{-6}e^{\bar\mu v}.
 \end{split}                                                       \tag{J4}
$$
The last term $L_e$ has the analytic angular coefficient of size $O(v^{-6})$ times $e^{-2^{1/3}v}$. This follows by $S(2C-S)=2at+t^2$ and the two exponential terms of the original sine. The positive real root is used initially. All flat terms have the same analytic strip and smoothness properties required in §1 of turn-transfer.md. On disks $|\Delta t|<c t$ about small positive real $t$ the arguments of $v$ are sufficiently small that the real parts of $\mu v,\bar\mu v,-2^{1/3}v$ are all at most $-c'|v|$ for fixed $c,c'>0$ chosen small. The negative side is unchanged. In particular the proof of holomorphy and smooth tip estimates for the actual $G(z)$ applies with some fixed sector
$$
              D=\{0<|z|<l,\quad -3\pi/4-\delta<\arg z<\delta\},
                    \qquad 0<\delta<\pi/8.
$$
The sector is convex. The characteristic derivative of the actual density-weighted field at the wall is obtained from (T7), with all angular derivatives acting before endpoint substitution. The only contour requirements needed in that equation are checked next.

For a large positive integer $N$ put
$$
 v_*=\frac{2\pi i N}{\mu},\qquad
 \epsilon=|\alpha v_*^{-3}|,\quad
 d_N=-3\alpha v_*^{-4}/\mu,\qquad
 c_N=\alpha v_*^{-3}+d_N(6\log v_*-\log\ell_0).
$$
Choose a fixed logarithm of $\ell_0$ and the branch near $v_*$ with $\arg v_*=-\arctan(1/\beta)$. Solve $L(t)=h$ by
$$
                    v=v_*+\mu^{-1}(\log h-\log\ell_0+6\log v)
$$
for $h$ in the right half-plane along the paths below, with $\epsilon^4\le |h|\le l'$ for small fixed $l'$ and with small relative neighborhoods of those paths. Use the logarithm real on the positive axis. The map is a contraction on $|v-v_*|\le C\log N$ for fixed large $C$ since $|\log h|\le C'\log N$ and $|6/(\mu v)|=O(N^{-1})$. Expansion of $t$ through the first displacement and differentiation give
$$
 \begin{split}
 t(h)&=c_N+d_N\log h+O(N^{-5}\log^2 N),\\
 h\,t'(h)&=d_N(1+O(N^{-1}\log N)),\\
 \alpha v_*^{-3}&=\epsilon(R+i I),\qquad \arg d_N=\theta+\pi/2 .
 \end{split}                                                       \tag{J5}
$$
In particular $\epsilon\asymp N^{-3}$ and $|d_N|\asymp N^{-4}$.

## 4. The short detour and both inverse maps

Use the angle-independent reference graph $f_0=f_*-L_e$ and the path in $b=f_0(t)+it$ as follows. First follow the positive real $t$ ray up to the modulus of $t(\epsilon^4)$, then the circular arc to $t(\epsilon^4)$. Next use (J5) from $h=\epsilon^4$ towards the fixed $l'$. In the formerly problematic interval replace the real segment by the three sides
$$
   H_0\epsilon
       \longrightarrow (H_0+i I)\epsilon
       \longrightarrow (H_1+i I)\epsilon
       \longrightarrow H_1\epsilon,
        \qquad H_0=R/2,\qquad H_1=2I+1 .                             \tag{J6}
$$
The remainder uses positive real $h$. Take $N$ large enough that (J6) lies strictly between the endpoints. This detour remains in the right half-plane, with $|h|$ comparable to $\epsilon$ on it. It does not wind about zero, so (J5) uses the same logarithm upon returning to the real segment.


Here are the estimates of both derivatives and the free characteristic domain.

* On the circular arc $|L|\le C\epsilon^4$. Indeed $v=(\alpha/t)^{1/3}(1+O(t))$ there, so replacing it in the exponent by its leading expression costs $O(\epsilon^{2/3})$. The real part of the leading $\mu v$ increases up to the terminal argument since the argument of $\mu v$ approaches $\pi/2$ from near $\pi/2+\arctan(1/\beta)$. More precisely its sine stays positive and bounded away from zero along this short angular interval, so the cosine increases as $\arg t$ increases. The size at the terminal point is given by $L=\epsilon^4$. The other oscillatory exponential and $L_e$ there have bounds $C e^{-c N}$, as on (J5) since $v=v_*+O(\log N)$ and $\Re(\bar\mu v_*),\Re(-2^{1/3}v_*)<-c N$. These exponential estimates allow any fixed polynomial loss by shrinking $c$. On the starting real ray the smallness is exponential in $t^{-1/3}$. The first $t$ derivative of $L$ on the arc is $O(\epsilon^4 N/\epsilon)=o(1)$. Thus both $b=f_0+it$ and $z=f_0-it$ have derivatives $-1\pm i+o(1)$ with respect to $t$ on the ray and arc. The leading $z=(-1-i)t+o(|t|)$ stays inside $D$.
* For real $h$ on (J5) the two derivatives with respect to $h$ are
$$
                   1+(-1\pm i+o(1))d_N/h .
$$
The limiting directions $(-1\pm i)e^{i(\theta+\pi/2)}$ are not negative real, so the moduli are comparable to $1+|d_N|/h$. On (J6) these derivatives are both $1+O(N^{-1})$ since $|h|\asymp\epsilon$. This proves no stationary point on any piece, including in the change from $b$ to $z$ or conversely. Also $db/dt$ is bounded away from zero, by division by $t'(h)$ in (J5).
* On the real $h$ portions,
$$
         z=h+(-1-i)\epsilon e^{i\theta}+o(\epsilon)
$$
uniformly, with size comparable to $h+\epsilon$ and argument within a small error of the interval $[-3\pi/4+\theta,0]$. On (J6), writing $h=\epsilon(H+i J_0)$, the complex characteristic instead has
$$
   z=\epsilon\{H-R+I+i(J_0-R-I)\}+o(\epsilon),\qquad
                    H_0\le H\le H_1,\quad 0\le J_0\le I .            \tag{J7}
$$
The imaginary part is at most $-R\epsilon+o(\epsilon)$ and $\Re z-\Im z\ge (H_0+I)\epsilon+o(\epsilon)$. Thus it lies strictly in $D$, with a fixed angular margin and size comparable to $\epsilon$. The same is true on the short joining segments used below near $b=\eta$ and near the final fixed positive $y$, then with arguments close to zero. Choose the positive $l'$ sufficiently small relative to $l$.
* Total lengths in $b,z$ are $O(l')$. On the real $h$ pieces integrate the bound $C(1+|d_N|/h)$, on (J6) the lengths are $O(\epsilon)$, and the starting real and circular pieces cost $O(\epsilon)$. On (J6) the total variation of $t$ itself is $O(|d_N|)$.

The actual inverse $\widehat t(b,\phi)$ solves $b=f_*(\widehat t,\phi)+i\widehat t$, and $m(b,\phi)=b-2i\widehat t$. The estimates persist for these actual inverses on a fixed angular strip. For clarity, on the arc and (J5)–(J6) use complex $t$ disks of radius $N^{-C}$ for a sufficiently large fixed $C$. The explicit powers and exponentials in (J4) give polynomial bounds on the first two derivatives of the reference expression there, independent of the chosen large exponent $C$, since changing the exponent by $O(N^4 N^{-C})$ is harmless. The $L_e$ term and its first two derivatives are $O(e^{-c N})$. The lower bound on $|db/dt|$ and linear dominance on these disks give inverse germs on disks of inverse polynomial radius in $b$ by the analytic inverse theorem or Rouché's theorem. On a smaller disk their perturbations and the first derivatives of those perturbations are $O(e^{-c' N})$ uniformly on the angular strip. Follow the inverses along the given parameter path even at any self-intersection of its image. On the initial real ray use relative disks of radius $c t$ and the uniform flat bounds there. These also justify starting the actual wall identity on the reference ray by a small deformation within the initial sector.

In particular the angularly moving $m$ stays in $D$ and has size and total variation $O(l')$ with the supremum over the angular strip taken inside the length estimate. The angular derivative on a smaller strip has size $O(l')$ by Cauchy estimates. Both factorial bounds of §2 of turn-transfer.md apply. Indeed in an $n$-fold integral, angular contours of radius a fixed strip loss divided by $n$ give total variation of angles bounded independently of $n$. Together with the parameter length bounds this makes the endpoint variation $O(l')$, including during (J6). Straight segments joining successive values stay in the convex $D$. The two ordered length volumes are each at most $(C l')^n/n!$ and absorb the angular cost $(C n^2)^n$ for small $l'$. This is the continuation used for the true $w_z$. The pressure was not evaluated via (J2).


## 5. Continuation of the comparison on the entire detour

At a fixed real angle the actual points on the inverse wall path have $y=b-i\widehat t$, $t=\widehat t$. On the first real ray and the arc one has $y=-t+o(|t|)$ and $\Re t\ge c |t|$. In (J3) the second entry alone then suffices. On (J5)–(J6),
$$
             t=\epsilon(R+iI)+o(\epsilon),\qquad
                                  y=h-t+O(\epsilon^2),
$$
with uniform errors by (J4)–(J5) and the inverse perturbation estimate. For $h=\epsilon(H+i J_0)$ the two entries in (J3), divided by $\epsilon$, are therefore
$$
             H+(2I-J_0)s+o(1),\qquad 2R-H-J_0s+o(1).              \tag{J8}
$$
For each $s\in[-1,1]$ at least one is positive with a uniform margin as follows.

1. On the real $h$ part before (J6), the second is at least $2R-H_0+o(1)$.
2. On the vertical ascent $H=H_0$, if $s\ge0$ the first is at least $H_0+o(1)$, while if $s\le0$ the second is at least $2R-H_0+o(1)$.
3. On the horizontal crossing $J_0=I$, the sum is $2R+o(1)$ independently of $s$. Equivalently, to leading order the imaginary part of $y$ is zero and the entire singular circle has the same strictly positive radial offset.
4. On the descent $H=H_1$, the first is at least $H_1-2I+o(1)=1+o(1)$. On the positive real $h$ part thereafter it is at least $H-2I+o(1)$, comparable to $1+H$ for $H\ge H_1$.

All bounds give (J3) with a fixed $\delta_0>0$ since $|t|+|y|\le C\epsilon(1+H)$ on these pieces. In particular every genuine **complex** point of the detour has a common Green determination. The bound persists on open neighborhoods of the contour points. There is no need to choose between two incompatible values at a switch.

The initial comparison in (J1) is $W(-y,t)$ at the actual positive exposed wall $y=f_*(t,\phi)<0$. Here $(y,t)$ belongs to the reflected side of (J2) and is away from the wall of that representation for $t>0$. Hence the continued density-weighted comparison starts as the reflected field. After the crossing, in particular on the final part near fixed real $y>0$ and small $t$, it is the analytic germ of the direct field $W(y,t)$ because that real side belongs to the direct part of (J2). This last identification follows either by the same Green formula near that real point or by shrinking imaginary parts to zero where the first entry in (J3) alone suffices. Thus (J1) continues as a bilinear determinant with the actual pressure derivative from (T7) and precisely the comparison $Y$ required in (T4). The pressure's nonzero scalar multiplier is needed on the initial real wall only.

## 6. Two orders and conclusion

For clarity the short detour does not add a term to the logarithmic variation. Put $\eta_*=\epsilon^{4/5}$ and stop (J5) at $h=\eta_*$ after (J6). Join to $b=\eta_*$ by the short $O(\epsilon)$ segment and use the real $b$ interval up to a fixed small $y>0$, followed by the final continuation to the point $b_N=y+i t_N$ of the actual inverse wall with real coordinate $y$. On these added segments $db/dh=1+o(1)$ and $df_*/dh=1+o(1)$ in the implicit parametrization, by (J5) for $h$ in relative disks about the real interval above $\eta_*$. In particular the endpoints are defined by analytic inverses, and the direct part of (J3) holds with uniform margin. One obtains
$$
 \begin{split}
         t_N&=c_N+d_N\log y+o(N^{-4}),\\
         m(v,\phi)&=v-2i(c_N+d_N\log v)+o(N^{-4})
                                  \qquad(\eta_*\le v\le y)
 \end{split}                                                       \tag{J9}
$$
with $v$ now the variable of integration in $b$. In fact $h=v+O(\epsilon)$ on the interval and $|d_N|\epsilon/\eta_*=o(N^{-4})$. There is no change of logarithm across (J6).

The initial contour up to $b=\eta_*$ has length and endpoint variation $O(\eta_*)$, and $|m|\le C\eta_*$ there. At fixed free $z$ in the small sector the actual continued characteristic derivative differs from $G$ by $O(\eta_*)$ along this contour, with a fixed strip shrink in (T7). Hence its value at the end is
$$
           G(z)-\tfrac14\int_0^{\eta_*}P((v-z)/(2i))
                               \int_0^z G(s)\,ds\,dv+O(\eta_*^2).
$$
Here replacing $m$ by zero and the integrand by $G$ costs $O(\eta_*^2)$ after integration, and the main term is independent of the contour by holomorphy in $v$ through zero. This equals $H_0(z,\eta_*)+O(\eta_*^2)$ with (T3). Since $\eta_*^2=o(N^{-4})$, neither the detour nor the earlier arc supplies a retained term.

On the remaining real interval the proof in §4 of turn-transfer.md now applies verbatim at the orders in (J9). In detail, the endpoint change is $O(\epsilon)$ uniformly, so the difference of solutions is $O(\epsilon)$ after a strip shrink. On the short endpoint integral from $v$ to $m(v)$ replace its integrand by $A(v)=H_0(v,v)$ at a cost $O(\epsilon^2)$ by the bounded $z$ derivative of $H_0$. The term has sign $+1/4$ after subtraction in (T7), hence gives precisely the forcing $-i P((v-z)/(2i))(c_N+d_N\log v)A(v)/2$ in (T3). Extension of that forcing down to zero costs $O(\epsilon\eta_*)$ by integration of the logarithm. The two-factorial estimate of §4 above inverts the remaining common equation with the errors $o(N^{-4})$. Finally at $z=y-i t_N$ the change from $b=y$ to $b_N$ costs $O(\epsilon^2)$ since the outer and inner segments are both that short. Taylor expansion in $z$ uses $\partial_z H_0(y,y)=A'(y)$. We have proved (T4) for the original (W5), with (J5) and (J9).


For completeness the last contradiction of turn.md uses only (T2)–(T4) and the actual body. If $Y(y,0,\phi)$ vanishes identically on the generator cylinder for a short interval of $y>0$, analyticity along that entire free half-cylinder and the specified plane at infinity force $\lambda=0$. The outgoing expansion at large positive $y$ with transverse Cartesian variables in the disk $r\le a$ is $e^{iKy}y^{-1}$ times a convergent series in $y^{-1}$ there, by the Green formula on a large sphere. The first nonzero coefficient would be harmonic on the transverse disk by the equation and zero on its boundary, impossible. Thus $W=0$. Otherwise $Y_0=Y(y,0,\phi)$ is a nonzero real pair on a dense open set. Using $|c_N|^2=o(|d_N|)$ and extracting the successive constant, $c_N$ and $d_N$ terms of (T4) gives exactly (T5). In the last row subtract $\log y$ times the preceding constant-displacement row. This yields
$$
       [A,\bar A]=0,\qquad [A,H_{\log(v/y)}(y,y)]=0 ,
$$
using realness of $Y_0$ and continuity.

Each real nonzero projection of the true $U$ has finite first transverse order around the rim by the finite boundary order argument used in turn.md, since its incident sinusoid cannot decay at infinity. Its leading harmonic polynomial in the real transverse plane vanishes on $y=-t$. Thus the actual $G$ and $A$ have the scalar leading terms $\gamma_j y^j q(\phi)$ specified in §3 of turn.md, with the coefficient $q$ real analytic and real. For the two-component least order, the last determinant above and $\int_0^1 s^j\log s\,ds=-(j+1)^{-2}$ give $[q,\partial_\phi^2 q]=0$. The constant $[q,\partial_\phi q]$ is zero by $J$ symmetry of $U$. Hence $q$ lies on a fixed real line. A real basis rotation gives component orders $j<n$, both finite. On an interval with both leading coefficients nonzero, $r_*=A_2/A_1$ is real. The imaginary part of the middle equation (T5) divided by $A_1$, using $Y_{02}=r_*Y_{01}$ and the real $Y_t$, gives
$$
         r_*'=\Im\big((H_{1,2}-r_* H_{1,1})/A_1\big)
                                     =O(y^{n-j+1}).
$$
The identity holds first where $Y_{01}\ne0$ and then by continuity. It contradicts $r_*(0)=0$ and the nonzero limit of $r_*/y^{n-j}$. This proves (J1) forces the stated vanishing. For a real shape velocity use the trace $V=-Hq_A$ and the outgoing recovery of (J1) in §1 of turn.md. All components in the proof arise from the actual one prescribed plane, with $K=8$ in these units. No equality in a hidden component was used.

