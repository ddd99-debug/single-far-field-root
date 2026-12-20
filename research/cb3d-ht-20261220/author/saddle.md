# Does the full complex column of a single prescribed plane determine the material?

## Paying both real rows on a resonant illuminated patch

The actual three-dimensional hypotheses, the incident wave of coefficient one, and the normalization in [ray.md](ray.md) are in force. The local zero pair constructed here is exact as a Helmholtz model. It does **not** have compact outgoing scattering. We first derive necessary conditions on actual solutions with unrestricted fields on the rest of their own exteriors. The new terms are needed even after both conditions (17) have been met.

### 1. A change of the unknowns

Use $h\downarrow0$, the reciprocal of the physical size after normalization to frequency one. In scaled coordinates $X=(y,z)$ the incident wave is $p=e^{iz/h}$. Suppose actual matches have a visible lower boundary of $A$ at $u_h(y)$ and of $B$ at $v_h=u_h-hg_h$, with the two fixed clear and occupied collars and polynomial field bounds of [ray.md](ray.md). Here lower refers to the first boundary of a solid as $z$ increases. Let $u_h,g_h$ converge smoothly on compact subsets of an open disk with $g_h>0$. Work on smaller disks as needed. The comparison applies in particular to either half-turn template when these hypotheses hold on a single pair of patches, with no conditions on pressure nonvanishing there. We can assume the surviving case of (17), with limiting $g=\pi m(1+|\nabla u|^2)$, $\Delta u=0$, $m>0$ an integer. In the formulas below abbreviate
\[
 q=\nabla u_h,\quad H=\nabla^2u_h,\quad S=1+|q|^2,\quad
 c=\operatorname{tr} H,\quad K=-\det H,\quad s=\pi m h.
\]
All derivatives in $y$ are on the physical transverse plane in scaled coordinates. Introduce the **reflected** coordinates
\[
  X(y,t)=(y+2tq,\ u_h+t(|q|^2-1)),\qquad
   D=\det(I+2t H)=1+2tc-4t^2 K,\qquad \Phi=z+2t .                 \tag{175}
\]
Their absolute Jacobian is $S D$ near $t=0$, and
\[
 \nabla_X t=(q,-1)/S,\quad
       \nabla_X\Phi\cdot\nabla_X=S^{-1}\partial_t,\quad
       |\nabla_X\Phi|=1,\qquad
       S\Delta_X t=\frac{D_t}{2D}.                                 \tag{176}
\]
Indeed $dX_\perp=(I+2t H)dy+2q\,dt$ and $dz=q\cdot(I+2t H)dy+(|q|^2-1)dt$. This gives the determinant, the gradients and the second identity, since $\partial_t X=(2q,|q|^2-1)$. Take the divergence of $\nabla_X\Phi$ in these coordinates for the last one. The opposite graph is met at $t=T(y)$ with $T/h\to\pi m$ smoothly by the implicit function theorem applied after dividing the height equation by $h$ and using $t/h$ as variable. The rays cover the intervening strip locally, with both graphs transverse to them.

Define the ray midpoint function $f_h$ by the prescription
\[
         x=y+s q(y),\qquad
               f_h(x)=u_h(y)+(s/2)(|q(y)|^2-1).                     \tag{177}
\]
This uses the **nominal** phase interval $s$, even if the actual $T$ differs from it. We have
$\nabla_x f_h=q$ and $\nabla_x^2 f_h=H(I+s H)^{-1}$.
Conversely an arbitrary smoothly bounded $f_h$ determines the first graph locally by these formulas, solving $y=x-s\nabla f_h(x)$ first. Thus (177) imposes no condition at all if $f_h$ is free.

**Physical obstruction.** Any true equality requires, in every fixed smooth norm locally,
\[
 \begin{split}
 T&=s-h^2s K+O(h^4),\\
 \Delta_x f_h(x)&=4h^2\,\nabla_x f_h(x)\cdot
                   \nabla_x(-\det\nabla_x^2 f_h(x))+O(h^3).
 \end{split}                                                        \tag{178}
\]
In particular if $u_h$ itself stays harmonic then its limit must be affine. If we instead allow the first wall to move so $f_h$ stays harmonic, or even $\Delta_x f_h=o(h^2)$, the only nonaffine possibilities for its limit are a harmonic quadratic or a function
\[
        f(x)=a\arg W(x_1+i x_2)+b,\quad
          W''=\gamma W,\qquad a\in\mathbb R\setminus\{0\},\
          b\in\mathbb R,\quad \gamma\in\mathbb C                    \tag{179}
\]
on the disk with a fixed real branch. These tests leave the second wall free. They apply to sequences of **actual** matches, rather than only to a formal family of reflected solutions.

### 2. A full physical justification of the reflected expansion

Write $L_h=h^2\Delta_X+1$. Use the reflected wave of order $J$
\[
 V=e^{i\Phi/h}A,\qquad
 A=D^{-1/2}\sum_{j=0}^J(ih)^j a_j,\qquad a_0=1,\qquad
 \partial_t a_j=\frac S2 D^{1/2}\Delta_X(D^{-1/2}a_{j-1}),
                         \quad a_j|_{t=0}=0\quad(j\ge1).            \tag{180}
\]
The coefficients are real, uniformly smooth through every fixed order on fixed small coordinate tubes, by integration and the smooth bounds. This solves $L_h V=O(h^{J+2})$ after removal of the phase by (176). The Dirichlet comparison $p-V$ vanishes at $t=0$. The important conclusion is
\[
       \left.1-e^{2iT/h} A(y,T)\right.=O(h^n)
              \quad\text{in }C^l_{\rm loc}\text{ for any fixed } n,l
              \text{ when } J\text{ is sufficiently large}.         \tag{181}
\]
We prove this carefully, since neither a radiation condition for $V$ nor stability of the elliptic Cauchy problem can be assumed.

#### 2.1. The pressure seen from inside the material

Use bilinear Wronskians with integrand
\[
                    h(W\partial_\nu U-U\partial_\nu W).
\]
On $A$ the normal is out of material. For a given smooth transverse test supported on a smaller disk, the incoming filters of [ray.md](ray.md) §2 have the form
\[
 W(X)=h^{-1}\int\frac{e^{i|X-Y|/h}}{4\pi|X-Y|}
                        e^{-iY_3/h}B(Y)\,dY,
\]
with $B$ smooth inside the solid in the collar above the graph. They are outgoing, and solve $L_hW=0$ near the graph. The Wronskian of $W$ with $U_A-p$ on the whole physical boundary is zero by the exterior equation and the outgoing signs of **both scattered waves**. At infinity the leading radial terms cancel. In particular the pairing with the actual normal derivative is the full Wronskian with $p$ since $U_A=0$ there.

The filters allow arbitrary $W=e^{-iu_h/h}b(y)$ on the graph through any prescribed finite order in $h$, with smooth expansions of the envelope $e^{iz/h}W$ in a two-sided fixed tube near the graph. Here and below arbitrary order means a new choice of filter for each requested order. To recall the proof, take $B$ to be an adjustable transverse test times a fixed unit-mass bump of $Y_3-u_h(Y_\perp)$ in the collar. In the kernel integral use $Y_3-X_3>0$ near stationary points. The phase after demodulation is $\rho=|X-Y|-(Y_3-X_3)$. The polar area factor in $Y_\perp$ cancels the kernel denominator in $d\rho\,d\varphi$. The smooth polar mean of $B$ has a Taylor expansion in $\rho$ with uniform derivatives to any specified order, by cancellation of odd transverse powers. Integration by parts gives leading term $i/2$ times the transverse test, with higher terms differential operators supported over the same disk. This holds with all needed derivatives by taking extra terms. All other points near the walls have nonstationary phase and positive distance to the sources, so the error there is arbitrarily small in powers of $h$ with derivatives. The leading nonzero scalar permits recursive correction to the desired graph trace. The estimates at fixed orders cost only finite test seminorms. In particular the normal derivative near the patch has its own expansion after multiplication by $h e^{iz/h}$.

Cut $W$ off smoothly near the illuminated patch for the wall calculation, retaining its stationary portion there. The error on the actual derivative is arbitrarily small by the polynomial total variation bound of [ray.md](ray.md) §2. No area bound on the rest of $\partial A$ is needed on the $p$ side either. One can localize the Wronskian with $p$ by cutting off its **flux vector inside $A$** near $\partial A$ away from the patch and using the divergence theorem. More explicitly, take a smooth function on space equal to one in a small tube of the stationary patch, zero outside a larger tube and with derivative bounds uniform in $h$. On the rest of the wall and a uniform neighborhood of that rest outside the inner tube the wave $W$ and its derivatives are smaller than any power. Indeed above the sources the phase is nonstationary, and below them the only stationary vertical columns reaching the wall do so on the chosen first graph by the two clearances. The part of the columns staying inside the occupied collar away from the graph and the sources has a fixed distance to the boundary. Thus a second cutoff can leave the remaining wall integral unchanged and make its flux vector supported where the nonstationary bounds hold. Such a cutoff with uniformly bounded derivatives is obtained by smoothing a distance cutoff at a fixed scale. The integral of the divergence is then negligible by the bounded housing volume.

The Wronskian of this local $W$ with $V$ on the graph vanishes to arbitrary order as $J$ is increased. Here is a direct argument for the oscillatory separation. Compare the graph to fixed $t$ slices with $0<t_0<t<2t_0$ in a smaller ray tube on the exterior side. There are no sources there. Make the transverse tube cutoff one on all contributing stationary points, with derivative supported in the nonstationary region, by choosing small enough $t_0$ and enlarging the transverse chart with a margin. The Wronskians agree to $O(h^{J+1})$ by Green's formula up to negligible errors. Average the outer slices with a smooth unit-mass bump of $t$. The product phase is $2t/h$ and after factoring it out all amplitudes have uniformly bounded derivatives to every required fixed order, by the incoming expansion and (180). Integration by parts in $t$ proves the assertion. This comparison takes place in a local tube and presumes nothing about $V$ beyond it.

Since $p-V$ and $U_A$ vanish on the graph, subtraction now gives
\[
   \int e^{-iu_h/h} b(y)\,h\partial_{\nu_A}(U_A-p+V)\,dS
                               = O(h^n)                              \tag{182}
\]
for arbitrary $n$ if $J$ and the filter order are large enough. This argument detects the prescribed plane even if there are additional incident-looking waves from other pieces of the obstacle. Their outgoing global correction is essential in the first Wronskian.

#### 2.2. Testing the strip, with no Cauchy estimate

Between the graphs put $E=U_A-p+V$. Under equality the trace of $U_A$ on $v_h$ is zero by continuity from the unbounded common fluid, and the entire open strip is in $G_A$. Test the equation of $E$ by $e^{-iz/h}b(y,t/h)$ on this strip, using a finite expansion for $b$ with smooth, uniformly bounded coefficient functions of compact transverse support. We want zero trace and arbitrary demodulated normal derivative (scaled by $h$) on the opposite graph, with equation error $O(h^N)$ for a freely chosen $N$. After conjugation the operator on $b$ is $h^2\Delta_X-2ih\partial_z$. In the variables $(y,\xi=t/h)$ its leading operator is
$S^{-1}(\partial_\xi^2+2i\partial_\xi)$, by (176). All other terms have a factor $h$ with bounded smooth coefficients, since horizontal derivatives of labels are bounded and $|\xi|$ stays bounded. At $\xi=T/h$ impose zero value. The scaled normal derivative of a zero-trace $b$ on this graph is $\partial_\xi b$ times a real smooth factor of modulus bounded below, by transversality with uniform margins. Prescribe $\partial_\xi b$ accordingly, incorporating the smooth area Jacobian if needed. Solve the leading ordinary equation from that end, then successively solve it with the negative of the new error divided by its next power of $h$, imposing zero value and derivative there on each correction. The coefficients may depend on $h$ with uniform smooth bounds in the space variables. No support is gained in $y$.

Green's identity divided by $h$, (182), the polynomial $L^2$ bound on $U_A$ and the equation error of $V$ give (181) against arbitrary compactly supported smooth tests. The errors for any chosen power are bounded by a finite smooth test norm. To upgrade on smaller disks, fix the desired $n,l$, get the weak estimate to a strictly higher power $n'$, then average on scale $h^\delta$ with a smooth compact kernel of integral one and enough vanishing moments. Choose $\delta>0$ so small that the cost of the finite test norm, including $l$ derivatives of the kernel, is below $h^{-(n'-n)}$. Taylor's theorem and uniform smooth bounds of the **explicit** endpoint function in (181) give the remaining error $O(h^n)$ by taking enough moments. Uniformity here uses the bounds on $T/h$, not a uniform high-derivative bound for the actual scattered field.

### 3. The diffraction term and the harmonic test

Use the logarithm of the sum in (180) near one. Equating the phase in (181) to $2\pi m$ and the logarithmic modulus to zero gives
\[
 \begin{split}
 2T/h+h a_1(y,T)&=2\pi m+O(h^3 T),\\
 -\tfrac12\log D(y,T)-h^2(a_2-a_1^2/2)(y,T)&=O(h^4 T).
 \end{split}                                                        \tag{183}
\]
Indeed every $a_j$, $j\ge1$, is real and vanishes at zero. All estimates hold smoothly, including after division by $T\asymp h$. First $T=s+O(h^3)$ and $c=2T K+O(h^2)$, in particular $c=O(h)$ with derivatives. In evaluating the first terms of $a_1,a_2$ at zero discard terms containing $c$ and its derivatives at cost $O(h)$. Thus near $t=0$,
\[
 D^{-1/2}=1+2Kt^2+O(t^4)+O(h)
\]
where $O(h)$ tracks the discarded smooth coefficients through all needed derivatives. The identities (176), and $\nabla_X t\cdot\nabla_X K|_{t=0}=-q\cdot\nabla K/S$ for $K$ extended along rays, give
\[
 (a_1)_t(0)=2K+O(h),\qquad
 (a_1)_{tt}(0)=-4q\cdot\nabla K+O(h).
\]
For example $\Delta_X(2Kt^2)$ contributes $4K/S$ and $-8t q\cdot\nabla K/S$ at orders zero and one up to these errors. Applying (180) again,
\[
 (a_2)_t(0)
 =\tfrac12 (a_1)_{tt}(0)-q\cdot\nabla(a_1)_t(0)+O(h)
 =-4q\cdot\nabla K+O(h).
\]
Substitution in (183) yields the first equation of (178) and
\[
              c-2sK=4h^2 q\cdot\nabla K+O(h^3).
\]
As $\operatorname{tr}(H(I+sH)^{-1})=(c-2sK)/\det(I+sH)$, the second equation follows.

If $c=0$ identically we obtain $K\to0$, so harmonicity makes the limiting Hessian zero. For a harmonic limit $f$ with $\Delta_x f_h=o(h^2)$ we obtain $\nabla f\cdot\nabla K_f=0$ with $K_f=-\det\nabla^2 f$. Write $f=\Re F$ for a holomorphic $F$ of $\zeta=x_1+i x_2$. Unless $f$ is affine, work first where $F',F''\ne0$. Then $K_f=|F''|^2$ and
\[
          \frac{\nabla f\cdot\nabla K_f}{|F'F''|^2}
                =2\Re\frac{F'''}{F' F''}.                          \tag{184}
\]
Thus $F'''=i b_1 F' F''$ for a real constant $b_1$, by holomorphicity on the disk. When $b_1=0$ we have the quadratic alternative. Otherwise $F''=i b_1 (F')^2/2+b_2$ with $b_2$ complex constant, so $W=\exp(-i b_1 F/2)$ satisfies $W''=-i b_1 b_2 W/2$. This yields (179). In particular the logarithm of a linear function does not exhaust the alternatives.

### 4. An obstruction even to moving harmonic ray midpoints

**Stronger result.** Suppose $\Delta_x f_h=o(h^3)$ in smooth norms locally. Then the limiting $f$ must be affine. In particular moving through arbitrary harmonic midpoints cannot pay the two exact physical conditions for a nonflat limiting shape. This assertion still allows free motion of the opposite face, with no prescribed asymptotic series for either wall.

We give the next coefficient. In this section $q,H,K$ refer to $f_h$ at $x$, so $q$ agrees with the previous one at $y$, while $H,K$ now use the midpoint Hessian. Use the same rays, labeled by $x$ with parameter $\tau=t-s/2$. Formula (175) holds with graph $f_h$ and parameter $\tau$. In the computation through order four in the endpoint relation we may replace $f_h$ with a harmonic function differing by $o(h^3)$ in all fixed smooth norms on smaller disks. Indeed subtract the logarithmic Newton potential of a smoothly cut off $\Delta f_h$ equal to $\Delta f_h$ there. Its fixed derivatives have the same smallness by transferring derivatives to the source. For an explicit check, in the leading real logarithm the ratio of determinants is evaluated at parameters $O(h)$, costing $o(h^4)$ in error. Every other transport coefficient is an integral over length $O(h)$ with smooth dependence on a finite jet and uniformly positive denominators. Its change is $o(h^4)$ as well, keeping the actual $\tau$ endpoints as functions of the labels. We use $f_h$ for this harmonic replacement below.

Use
\[
      D_0=1-4K\tau^2,\quad
      a_*=(1-s^2K)^{1/2}D_0^{-1/2},\qquad
       \mathcal L b=\tfrac S2 a_*^{-1}\Delta_X(a_* b).
\]
The amplitude (180) now has prefactor $a_*$, since it starts at one at $\tau_-=-s/2$. Its remaining coefficients satisfy $\partial_\tau a_j=\mathcal L a_{j-1}$ starting at zero there for $j\ge1$. Write $\tau_+=s/2$. The actual endpoint is $\tau_++\delta$, with $\delta=-h^2sK+O(h^4)$ by (178), since the two Hessians differ by $O(h)$. Thus
\[
 \log a_*(\tau_++\delta)=-2h^2s^2K^2+O(h^5),\qquad
             h^2 a_1(\tau_++\delta)^2/2=2h^2s^2 K^2+O(h^5).
\]
For the second equality $\mathcal L1=2K+O(h)$ throughout the interval. The two leading terms **cancel** in the real row of (183). As $a_2$ has bounded derivative we conclude
\[
                         a_2(\tau_+)=O(h^3).                       \tag{185}
\]

Here are details of computing this small quantity. Put $P=(I+2\tau H)^{-1}$, and use $\nabla,\Delta$ for the horizontal $x$ derivatives. Uniformly for $|\tau|\le s$, with a bounded coefficient $B$,
\[
 \begin{split}
 a_1'=\mathcal L1&=2K-4\tau q\cdot\nabla K+O(\tau^2+s^2),\\
 \mathcal L b
 &=\tfrac12 b'' + B b' - (Pq)\cdot\nabla b'
       + \big[\tfrac S2\Delta +2Hq\cdot\nabla+2K+O(h)_{\le2}\big] b,\\
 B&=2K\tau+O(\tau^2+s^2).
 \end{split}                                                        \tag{186}
\]
Primes refer to $\tau$. Remainders in the first line are smooth functions of $\tau,s^2,x$ with uniform derivative bounds, so their difference across symmetric endpoints is $O(s^3)$. The subscript $\le2$ denotes a horizontal operator of order at most two.

To verify (186), the constant term is (176) applied to $a_*=1+2K\tau^2-s^2K/2+\cdots$. The formulas for coordinate gradients give
\[
    \nabla_X\tau\cdot\nabla_X x_i=-(Pq)_i/S,\qquad
            \nabla_X x_i\cdot\nabla_X x_j=(P^2)_{ij}.
\]
At $\tau=0$ one has $\Delta_X\tau=0$ and $\Delta_X x=4Hq/S$ by applying $\Delta_X$ to $X_\perp=x+2\tau q(x)$. Also $B=S\Delta_X\tau/2+S\nabla_X\log a_*\cdot\nabla_X\tau=-2K\tau+4K\tau+O(\tau^2+s^2)$. These identities give all terms of (186).

Integrate $\mathcal L a_1$ from $\tau_-$ to $\tau_+$. The first term gives $-2s q\cdot\nabla K+O(s^3)$ by the difference of the endpoint derivatives, the second is $O(s^3)$ by oddness of the lead, and the mixed term gives $-2s q\cdot\nabla K+O(s^3)$ by the same symmetry. Finally $a_1=2K(\tau+s/2)+O(s^2)$ in all fixed horizontal norms. Therefore (185) gives
\[
         4 q\cdot\nabla K
            =s\big(\tfrac S2\Delta K+2Hq\cdot\nabla K+2K^2\big)
                 +O(h^2).                                         \tag{187}
\]
For moving harmonic midpoints, merely passing to the limit in the left side would lose the new condition.

Write $f_h=\Re F_h$, $G=F_h'$, $P_0=F_h''$, $B_0=F_h'''$. Identify a horizontal vector with a complex number. Then $q=\bar G$, $Hq=\bar P_0 G$, $K=|P_0|^2$, $\Delta K=4|B_0|^2$, and the large parenthesis in (187) is
\[
                 2\left(|B_0|^2+|G B_0+P_0^2|^2\right).           \tag{188}
\]
Assume the limit is nonaffine and choose a smaller disk where $G$ and $P_0$ stay uniformly away from zero. Divide (187) by $s|G P_0|^2$. The left hand side is harmonic for **each** $h$ by (184), so the limit of
\[
                  2\left(\left|\frac{B_0}{G P_0}\right|^2+
                     \left|\frac{B_0}{P_0}+\frac{P_0}{G}\right|^2\right)
\]
is harmonic. Both limiting holomorphic quotients must be constant by taking the Laplacian. Dropping indices on the limit, write $B/(G P)=\alpha$ and $B/P+P/G=\beta$. Then $P=\beta G-\alpha G^2$ with $G'=P$ and $P'=B$. Differentiation gives $\alpha G=\beta-2\alpha G$, forcing $\alpha=\beta=0$ by nonconstancy of $G$. This contradicts $P\ne0$ and proves the stronger result. In this last paragraph the holomorphic letters denote functions, unrelated to the real matrices of (186).

The exact same argument applies locally on every selected disk in a family, with no convergence rate for its harmonic part. The estimates show, more particularly, that for a fixed nonaffine limit an $o(h^3)$ error even just in a sufficiently high finite norm of the harmonicity test cannot occur along a subsequence if the other smooth bounds hold. This estimate is independent of whether the real pressure and its imaginary component are initially carried by a double eigenspace.

### 5. Letting the midpoint move by the missing amount

For a nonaffine harmonic quadratic the obstruction in §4 costs exactly the order of the correction needed to make **both real rows** zero in a local exact Helmholtz solution. Work with the harmonic quadratic $f=\kappa(x_1^2-x_2^2)/2$ with $\kappa>0$ and coordinates
\[
 X=(x+2\tau\nabla f,\ f+\tau(|\nabla f|^2-1)),\qquad |2\kappa\tau|<1 .
\]
Equation (176) holds with $D=1-4\kappa^2\tau^2$. For fixed $m\ge1$ solve for $\sigma$ near $\pi m h$ by
\[
         \int_{-\sigma/2}^{\sigma/2}
                  \frac{e^{2i\tau/h}}{\sqrt{1-4\kappa^2\tau^2}}\,d\tau=0 .
                                                                    \tag{189}
\]
This is one real equation by parity. After division by $h$ and using $\sigma/h$ as variable, the integral at $h=0$ becomes $\sin(\sigma/h)$ in that variable, with a simple zero at $\pi m$. The analytic implicit function theorem gives the branch, and expansion of the denominator gives
\[
                         \sigma=s-h^2s\kappa^2+O(h^5).
\]
Indeed the correction in the divided equation is $2h^2\kappa^2$ times the integral of $r^2\cos(2r)$ over $[-\pi m/2,\pi m/2]$, equal to $h^2\kappa^2\pi m(-1)^m$.

Now take
\[
       U_*(X)=e^{iz/h}\,C_h\int_{-\sigma/2}^{\tau}
                   \frac{e^{2it/h}}{\sqrt{1-4\kappa^2t^2}}\,dt .     \tag{190}
\]
For any nonzero constant $C_h$ this field solves the exact Helmholtz equation on the ray tube. Indeed $S L_h(p G(\tau))/p=h^2(G''+(D'/2D)G')-2ihG'$. The two distinct walls $\tau=\pm\sigma/2$ have zero trace and nonzero normal derivative there. The two real components are independent since the phase of $p$ varies horizontally on a fixed intermediate sheet away from its vertex while the other factor is constant there and nonzero near either endpoint. The two walls are curved, with vertical separation of order $h$ on compact disks. In terms of a nominal ray midpoint (177), they imply
\[
                   \Delta f_h=-2h^2s\kappa^4+O(h^5).
\]
Indeed that midpoint is the leaf at $\tau=(s-\sigma)/2$ with trace of its Hessian $-4\kappa^2\tau/(1-4\kappa^2\tau^2)$. This identifies the actual scale behind the failure of the nominally harmonic design.

There is a natural normalization with the correct local incoming term to all algebraic orders. In the real interval between the coordinate singularities set
\[
       J(\tau)=\int_{\tau}^{\tau+i\infty}
                         \frac{e^{2it/h}}{\sqrt{1-4\kappa^2t^2}}\,dt
\]
using the branch positive on the interval and continuing into the upper half-plane. A rectangular contour gives $J'=-e^{2i\tau/h}/\sqrt{1-4\kappa^2\tau^2}$. On compact subintervals,
\[
       e^{-2i\tau/h} J(\tau)=
           \frac{ih}{2}\big[(1-4\kappa^2\tau^2)^{-1/2}+O(h)\big]
\]
smoothly to every fixed derivative order, with a full expansion in powers of $ih$ by Taylor on the vertical segment and exponential decay on the rest. Thus $C_h=1/J(-\sigma/2)$ is well defined and
\[
                         U_*=p-p J(\tau)/J(-\sigma/2).
\]
This is an exact plane of coefficient one plus a reflected term. The latter has the reflected phase in (180) after starting the phase interval at the first sheet, and obeys the same transport expansion there to all orders by the equation and the exact initial value. The use of the plane in this formula still leaves the genuine Sommerfeld requirement.

### 6. Two separate physical failures

**The field cannot be lifted unchanged.** The demodulated field $p^{-1}U_*$ has real differential of rank at most one. The normalized-field test of the frozen proof ledger, line 133 (branch 35-phase), excludes this. Here is its direct proof. On an open fluid ball the two-by-two minors of the differential of the real and imaginary parts of $p^{-1}U_A$ are analytic, so common vanishing would propagate to infinity. Put $\lambda=r(1-\omega_3)$ away from the forward pole, and $G=(1-\omega_3)F_A(\omega)$. At fixed frequency the normalized total there is
\[
       1+e^{i\lambda/h}\left(\frac{G}{4\pi\lambda}+O(\lambda^{-2})\right).
\]
After the phase has been extracted the remainder differentiates at the same order in angle at fixed $\lambda$ and gains a power under radial differentiation by expansion of the compact wall kernel. For a real angular derivative $Y$ the imaginary part of the conjugated $\lambda$ derivative times the $Y$ derivative has leading coefficient
$-Y(|G|^2)/(32\pi^2h\lambda^2)$. It cannot vanish everywhere, since $G$ vanishes at the forward pole and $F_A$ is not identically zero by Rellich uniqueness and the nonzero incident trace. The same argument excludes local $L^2$ convergence to a **fixed** actual field on a fixed fluid ball by demodulated rank-one Helmholtz fields, by interior derivative estimates at fixed frequency. The estimate is not uniform under the scaling used in this test.

**The two sheets cannot be lifted unchanged even with different pressure data.** Each leaf of (190) is a quadratic graph with indefinite Hessian. If one exposed wall in either two-face template has any open piece of it, analyticity in [one-patch.md](one-patch.md) §1 propagates the quadratic graph equation along that whole connected exposed face at a putative match. The partner face is its rotation. Neither can contain a support point of the union, since the second fundamental form of a saddle is indefinite. No transverse seam is a support point of the union, as a support normal would have to be the normal of both solids. Compactness gives a contradiction. This second obstruction is independent of the representation (190). Arbitrary small real changes destroying the exact saddle patch do not follow from this argument.

The next test goes beyond both failures by allowing the actual field to be replaced completely and the geometry to change on the whole wall, subject to an explicit tolerance on just one short arc.
