# Proof of the pressure transfer (T4)

Use the notation of turn.md. In this proof $i$ denotes the analytic continuation unit, including when the two entries of a real pair are continued separately. No step assumes that a field on one side of a complexified wall is the physical field at a real point reached on another sheet.

## 1. Two characteristic data of the actual solution

There are $\delta,l>0$ such that, for
$$
 D=\{0<|z|<l,\ -3\pi/4-\delta<\arg z<\delta\},
$$
the physical $w(z,\bar z)$ admits an extension as a solution on this real transverse sector through the thin positive wall, smooth up to the tip. It is holomorphic in $\phi$ on a common strip, with all fixed derivatives bounded on a smaller strip. Here and below $\delta$ can be very small. We take the sector convex.

Here is a justification of these uniform assertions. Real analytic dependence under angular translation near the entire circle follows by pulling back the true Dirichlet problem by a small shift of $\phi$ cut off outside a wall chart, shifting $y$ by the corresponding change of the actual graph in a neighborhood of that graph. The two signs of $t$ are used with their actual formulas, with joint flat analytic-in-angle remainders. The resulting ambient map is an analytic function of the shift in $W^{m,\infty}$ for each fixed $m$, using a common strip before taking derivatives. It preserves the domain for real shifts. In a truncating sphere with the exact outgoing condition, the Dirichlet inverse is bounded by uniqueness and Fredholm (the sphere calculation in oblique.md applies without parity). Pullback gives an invertible form on a disk of small complex shifts by the norm series. Thus the solution in wall coordinates has exponential angular coefficients in local $H^1$. Interpolation with physical smoothness gives every fixed derivative bounded on a common smaller strip. The same argument works on full closed subrectangles of fluid in these coordinates.

One needs genuine continuation on the side where $z$ is close in direction to $-1-i$. In a tube $t>0$ of comparable distance to this ray the graph $y=f_*(t,\phi)$ is analytic for $|\Delta t|<c t$, $|\Im\phi|<c$, with flat terms smaller than any power uniformly there. In flattened variables $(t,n=y-f_*,\phi)$ take a real shift of $t,n$ by $t_0$ times small parameters on such a box of scale $t_0$ in the following way. At the wall use only the tangential $t$ shift, cut off in the box with derivatives of size $C/t_0$. The induced ambient map preserves the domain, is analytic in the shift on a common disk in $W^{1,\infty}$ and tends to the identity uniformly there with the parameter. Combining with the angular shift gives a common analytic radius by the same inverse. Specifically the continued wall conormal in these variables is analytic in the two tangential parameters in $H^{-1/2}$ by the weak flux formula, with at most polynomial loss in $1/t_0$ on restriction and rescaling. This also follows by testing the weak equation against an extension supported in the box with cutoff, whose scaled derivatives cost powers of $1/t_0$. Cauchy estimates on parameters give bounds for a fixed number of translated tangential derivatives in that norm, hence by Sobolev embedding pointwise, and give pointwise complex continuation on a smaller box.

Ordinary analytic Cauchy evolution gives a common transverse radius in the scaled coordinates. To detail the uniformity, divide the equation by the nonzero normal leading coefficient. Use first-order unknowns consisting of the solution and its three scaled partials (angular variable can be unscaled). The system is first order in $n/t_0$ with tangential derivatives up to order one and bounded analytic coefficients on fixed complex polydisks. The integral iteration for $N$ steps on a fixed tangential shrink costs $(C N)^N |n/t_0|^N/N!$, by equal disk losses and time ordering. The initial data are zero value and normal derivative recovered from the conormal and the nonzero analytic area factor. This proves the continuation with at worst polynomial bounds.
The solution agrees inside by analytic Cauchy uniqueness or weak zero extension of the difference. To obtain Taylor estimates at the tip to any fixed order, subtract a sufficiently long Taylor polynomial of the physical field. On the positive real subbox the remainder is $O(t_0^M)$ with arbitrary $M$ for sufficiently high subtraction, while the holomorphic bound is polynomial with fixed loss exponent. On a smaller fixed complex box this propagates with an exponent $c_0 M-C$ independent of scale by the two constants inequality in one variable successively (use a real segment in the positive subbox as an interior slit in each disk). Cauchy estimates recover any fixed derivatives. This proves smoothness with the same jets throughout a small extension sector. Outside the tube, in the indicated sector with clearance comparable to radius, interior balls give the complex boxes of proportional transverse radius. Angular analyticity at **fixed** physical coordinates there follows either from the analytic angular pullback keeping $y$ fixed away from the wall by interpolating the small flat shift with a cutoff in normal distance divided by radius, or by interior shifts of the transverse variables on the scale of the same boxes. For the cutoff version take one fixed angular diffeomorphism with shift in $y$ multiplied by a smooth function equal to one at the wall and zero past half that clearance. Its dyadic losses in derivatives are absorbed by the flat factor. This also proves the common angle bounds on the other rays. All these arguments concern only $w$, not any derivative control field.

For clarity we derive its characteristic decomposition without presupposing analytic data at zero. For angular order $m$ use the scalar coefficient $P_m$ in (T2). The Riemann function $\Psi(s,v;z)$ solves (T2) in $s,v$, equal to one on $s=z$ and $v=0$. Iterating its double integral from these two lines on disks of radius $O(l)$ gives a bound $C e^{Cl(1+|m|)}$ by the two ordered factorials. Each fixed derivative obeys such a bound times a polynomial in $1+|m|$ (or use slightly larger disks). Integrate
$$
        \Psi\,w_{m,s}\,ds+w_m\Psi_v\,dv
$$
from the tip to $(z,\bar z)$ on the real slice $v=\bar s$, with solution subscripts now denoting complex partials in the independent coordinates. This form is closed there for each fixed $z$ by (T2). The integral defines a holomorphic function $D_m(z)$ since $\Psi_v$ is zero on $s=z$. The conjugate construction gives $E_m(b)$ in $\bar D$. Both vanish at zero as does $w$. The bounds on $\Psi$ are absorbed in a smaller angular strip for small $l$.

Solve the Goursat double integral from $D_m(z)+E_m(b)$ on $D\times\bar D$ with the same two ordered factorials. The resulting solution gives those same two integrals on the real slice, by moving the path to the coordinate axes and using the boundary values of $\Psi$. To justify the deformation cut off at a small radius and use bounded first derivatives. For fixed $m$ the difference from the original solution thus has both integrals zero. Differentiate in the holomorphic endpoint and in its conjugate for the two respective integrals. The main terms are the two derivatives of the difference at the endpoint. The remaining terms are bounded by $C_m r$ times the sup of its value and first derivatives on the sector truncated at $r$. Since the value vanishes at the tip this proves equality for small $r$, and then on the sector by interior uniqueness. The solutions sum in a fixed angular strip. Thus $G=D'$ is holomorphic in $D$, with Taylor expansions to every fixed order on the closed smaller sectors by the same integral formula. For instance one can Taylor expand the integrand on the radial path to any order, with the exponential angular bound on each fixed derivative. Its Taylor coefficients are exactly those from restricting the formal transverse series to $b=0$ and differentiating in $z$, as the closed-form identity holds also order by order. This proves the assertions on $G$ used in turn.md.

## 2. The true wall law on a contour

Write the positive wall as $y=f_*(t,\phi)$. On it set $b=f_*+it,\ z=f_*-it$. Locally at small real $t>0$ invert the first relation as a holomorphic curve, and put $z=m(b,\phi)=b-2it(b,\phi)$.
At these real points $w_z$ is proportional to the pressure by a common nonzero complex scalar, since $w=0$ on the whole wall, and the real normal has a nonzero $y$ component. As an identity on this initial curve (including the angular variable extended on a smaller strip), its value is $H(m(b),b)$ where
$$
 H(z,b)=G(z)-\tfrac14\int_0^b P((v-z)/(2i))
                    \left(\int_{m(v,\phi)}^z H(s,v)\,ds\right)dv .
 \tag{T7}
$$
All angular derivatives in (T7) are at fixed free variables and act on the **whole** expression inside parentheses. This is just the equation for $w_z$ and the integral of $w_z$ from the zero boundary. The actual wall and the analytic extension in the initial sector agree on the curve, hence also on its small complex continuation. No assertion is made that $w$ remains the physical local value on another sheet of that complex continuation.

We use (T7) on a path from zero of length $\le C l'$ with $m$ continued along it, angular-holomorphic in a fixed strip, of size and total variation $\le C l'$ there and values in $D$, where $l'$ is small compared with the radius of $D$. At the free $z$ take the portion of $D$ of comparable radius. Such bounds suffice, including for self-crossing paths with $m$ followed on its sheet. Indeed use $N$ equal angular strip losses across a term with $N$ operators. Opening each Cauchy derivative first costs at most $(CN^2)^N$. At fixed increments the successive angle arguments $\phi_j$ have total variation bounded, the $v_j$ are path ordered, giving volume $(Cl')^N/N!$. The endpoints $m(v_j,\phi_j)$ have total variation $O(l')$ by the stated bounds (uniform variation here means length measured with the sup over the strip). Integrate each inner variable along a straight segment in $D$ from the preceding one toward the new endpoint. The sum of distances traveled is bounded by the original distance plus the endpoint variation by telescoping the distance that remains at each step.
Thus the inner length coordinates have volume at most $(Cl')^N/N!$ as well. The resulting geometric series converges for small $l'$, also on short terminal extensions of the paths. This proves analytic continuation by termwise integration, uniqueness by applying the iterated operator to the difference, and a uniform bound for the inverse on bounded sources with a fixed strip shrink. This argument is the moving-limit estimate of mirror-global-analytic-transfer.md, written here for general paths. Changes of $m$ of size $\eta$ in the sup strip change the solution by $O(\eta)$ on common paths of the indicated type, by taking one endpoint difference in (T7), shrinking once for $P$ and then inverting. We use extensions of the same conclusions to endpoint deformations by integrating along short added segments.

## 3. The contours of (W6)

Near zero let $S=S(t)=C-\sqrt{1-(a+t)^2}$, $u=(.0005/S)^{1/3}$. Then $t=\alpha u^{-3}(1+O(u^{-3}))$ with $\alpha=.0005C/a$. Write
$$
 f_*(t,\phi)=-t-t^2/(2a)+L(t)+L_-(t)+L_e(t,\phi),
\quad
 L(t)=\ell u^{-6}e^{\mu u},\quad
 \ell=-.2(.0005)^2/(4ia),\quad \mu=-1+6i .
$$
Here $L_-$ is the conjugate formula on the real axis and $L_e$ has the second exponential $e^{-2^{1/3}u}$ times an analytic angular amplitude of size $O(u^{-6})$. The branches start at $t>0$. Take a large integer $N$,
$$
 u_*=\frac{2\pi iN}{\mu},\qquad
 \epsilon=|\alpha u_*^{-3}|,\qquad
 \theta=3\arctan(1/6)<\pi/4 .
$$
For $\epsilon^4\le h\le l'$ (positive real) take the determination $L(t)=h$ given by
$$
 u=u_*+\mu^{-1}(\log h-\log\ell+6\log u).
$$
Fix one logarithm of $\ell$. The map is a contraction on $|u-u_*|<C\log N$ for $C$ large. Thus, uniformly here,
$$
 \begin{split}
 t(h)&=c_N+d_N\log h+O(N^{-5}\log^2 N),\\
 d_N&=-3\alpha u_*^{-4}/\mu,\qquad
 c_N=\alpha u_*^{-3}+d_N(6\log u_*-\log\ell),\\
 h\,t'(h)&=d_N(1+O(N^{-1}\log N)).
 \end{split}                                                       \tag{T8}
$$
The arguments of the leading $t,d_N$ are $\theta,\theta+\pi/2$ respectively.

For the path in $b$ first use the reference graph $f_0=f_*-L_e$, independent of $\phi$, setting $b=f_0(t)+it$. Run on $t>0$ up to the modulus of $t(\epsilon^4)$, rotate $t$ through the circular arc to $t(\epsilon^4)$, then follow (T8) with increasing $h$. On the arc $|L|\le C\epsilon^4$ since the exponential's real part increases up to the terminal argument, up to an immaterial constant from replacing $t$ by the analytic $S$ (the logarithmic exponent error is $O(|t|^{2/3})$). $L_-$ is exponentially small there and on (T8), and $L_e$ is exponentially small throughout on a fixed angular strip. Here and below these latter errors allow polynomial factors in $N$ on the arc and on (T8), still bounded by $C e^{-cN}$. On the real starting ray all the flat terms and each fixed derivative are exponentially small in $|t|^{-1/3}$.

The reference $b$ and $z=b-2it$ have nonzero parameter derivatives along each piece. On the first two this follows from $-1\pm i+o(1)$ for the $t$ derivative. On the last they have $h$ derivatives
$$
             1+(-1\pm i+o(1))d_N/h .
$$
Neither $(-1+i)e^{i(\theta+\pi/2)}$ nor $(-1-i)e^{i(\theta+\pi/2)}$ is negative real. Hence both derivatives have modulus comparable to $1+|d_N|/h$. All lengths and variations are $O(l')$ and $z$ lies in $D$. Indeed the leading $z$ on (T8) is $h+(-1-i)\epsilon e^{i\theta}$ with argument between $-3\pi/4+\theta$ and zero and modulus comparable to $\epsilon+h$. These bounds persist for the **actual** implicit inverse defining $m(b,\phi)$ along this reference path. For detail on the arc and (T8), on disks of radius $N^{-C}$ in $t$ for sufficiently large fixed $C$, the derivatives up to order two are polynomially bounded by fixed powers independent of $C$ by the explicit exponentials. The reference $db/dt$ is bounded away from zero, so the implicit inverse exists on polynomially small disks in $b$ by linear dominance on their boundaries and is perturbed only by $O(e^{-cN})$, also in first derivative after one shrink. These germs follow each other without changing inverse at any self-crossing. Use disks of size a small fixed fraction of $t$ on the initial real ray. The bounds hold on the common angular strip. This proves all conditions for (T7). The first real wall segment for a fixed angle with $L_e$ included can be brought to the reference path by the same small deformation inside the initial sector.

The path is also admissible for the **two different representations of $Y$**. For real angle $\phi$ the actual $Y(y,t)$ is holomorphic at small complex points where
$$
        \Re(t+y)>|\Im(t-y)|+\delta_1(|t|+|y|)
$$
for any fixed $\delta_1>0$ (taking the scale small enough). For the reflected $Y(-y,t)$ interchange the two signs of $y$. To see this, use the physical Green formula in a fixed local truncation of the own domain. The possible singularity circle of a fundamental solution at complex point $X$ consists of the real points $X_R+v$ with $v\perp X_I$ and $|v|=|X_I|$.
For fixed real angle the maximal loss in the linear coordinate $t+y$ along the circle is exactly $|\Im(t-y)|$. The curved real boundary costs $O((|t|+|y|)^2)$, within the margin, and the rest of the truncation stays away. The same avoidance holds when shrinking the imaginary part to zero, determining the branch by the positive real distance. Thus the displayed regions suffice. In their overlap the two holomorphic fields agree by (T1), since the real wedge is exterior and the connected overlap deforms to it by shrinking imaginary parts. The factors $\sqrt{a+t}$ coincide.

On the initial ray and the arc use the reflected field. On (T8) we have $y=h-t+O(\epsilon^2)$, so the reflected condition holds up to $h<2\Re t$ with any fixed relative margin and the direct one holds above $2\Im t$ with such a margin. There is a uniform overlapping interval since $\theta<\pi/4$. Subsequently continue with the direct field. This proves the continuation of the determinant in (T1), starting with the reflected value on the exposed collar. The nonzero multiplier relating the physical pressure and $w_z$ is used only at the start. There is no assumption that its analytic continuation is nonzero along the path.

## 4. Two orders of the actual pressure

It remains to evaluate the pressure on the last part. Put $\eta=\epsilon^{4/5}$. Follow the path to $h=\eta$, then add a short segment to $b=\eta$ and proceed on the real $b$ axis up to a fixed small $y>0$. For the final point take the short continuation to $b_N=y+i t_N$ corresponding to actual wall coordinate $y$, for each fixed real angle. These continuations are allowed by (T8) on disks $|\Delta h|\le h/4$ about each $h\ge\eta$, by the same contraction and the fact that $db/dh=1+o(1)$ there. The inverse for this endpoint gives
$$
 t_N=c_N+d_N\log y+o(N^{-4}).
$$
The strips for estimating $H$ use fixed free $b$ up to evaluation, even at an endpoint selected for one real angle.

Uniformly for $\eta\le v\le y$,
$$
 m(v)=v-2i(c_N+d_N\log v)+o(N^{-4}).
$$
Indeed $h=v+O(\epsilon)$ so the additional error in the logarithm is $O(\epsilon/\eta)$ and the exponentially small angular terms have the same bounds on the strip. Denote the solution along the chosen contour by $H^{(N)}$.

On the initial portion ending at $b=\eta$ the integral has length $O(\eta)$, and $|m|\le C\eta$. In (T7), for all $z$ in the small free sector including fixed nonzero values,
$$
 H^{(N)}(z,\eta)=G(z)-
 \tfrac14\int_0^\eta P((v-z)/(2i))\int_0^z G(s)\,ds\,dv+O(\eta^2)
 =H_0(z,\eta)+O(\eta^2).
$$
Indeed the difference $H^{(N)}-G$ is $O(\eta)$ there by the path bounds and a strip shrink. Replacing the lower limit by zero costs another $O(\eta)$ in the integrand. The remaining integral is independent of the initial path since the coefficients are holomorphic in $v$ through zero. This is why one does not have to compare a curved contour and a real segment with precision better than their lengths. Notice $\eta^2=o(N^{-4})$.

On the remaining real segment first subtract the two equations and invert on a smaller strip to get $H^{(N)}-H_0=O(\epsilon)$. For this and the next comparison extend $H_0$ to free $z\in D$ by the same integrals. In the endpoint difference replace $H^{(N)}(s,v)$ by $H_0(v,v)$ for $s$ between $v$ and $m(v)$. The cost inside the outer integral is $O(\epsilon^2)$ since the strip sup for $\partial_z H_0$ is bounded by differentiating (T3) once, using the bounded derivatives of $G$.
All these bounds precede applying the angular derivatives by one further fixed strip shrink. Thus the resulting source is exactly the one in (T3) with $L=c_N+d_N\log v$ up to uniform $o(N^{-4})$. Including $0<v<\eta$ in that linear equation costs at most $O(\epsilon\eta)$ by log integrability and the small length bounds. Another inversion proves
$$
 H^{(N)}(z,y)=H_0(z,y)+H_{c_N+d_N\log v}(z,y)+o(N^{-4}).
$$
Here $H_{\log v}$ is well defined by using the integrated log as bounded source in (T3). At fixed $y>0$, extending the path from $y$ to $b_N$ with free argument $z=y-i t_N$ costs $O(\epsilon^2)$ in (T7) because both the path and the inner segment have length $O(\epsilon)$. Taylor expansion in the free $z$ variable on a fixed disk about $y$ with $\partial_z H_0=A'$ gives exactly the second argument of (T4). This proves (T4), including both endpoint shifts.

For (W5) the angle in this construction would be $3\arctan(40^{-1/3})>\pi/4$. The two sufficient regions on the path would then not overlap. A missing overlap is not a proof of noncontinuability. We have used only the actual overlap in (W6).
