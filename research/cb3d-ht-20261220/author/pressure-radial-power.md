# A linear volume gap for the radial half-turn search

Author derivation following [radial-gap.md](radial-gap.md), especially its radial stress estimate. We use a directly polarized outgoing identity and a radial selector normalized by the first sine. The first argument yields a squared-volume power. Section 7 sharpens this to a linear volume bound and a size term by using half-turn separation at each latitude. The strongest conclusion here is (RP13), with no uniform lower bound imposed on the volume fraction or the core radius. No new illumination, angular observations or uniform wall chart is used.

## 1. Statement and setup

Keep the original three-dimensional sound-soft problem with the single prescribed coefficient-one plane $p(x)=e^{ikd\cdot x}$, $k>0$, $|d|=1$, and the full complex FF4 column of the outgoing solution. Take a legal smooth positive radial graph $A$ about a point on the half-turn axis parallel to $d$, $B=RA$, and suppose $b-a$ is transverse to zero for the two radius functions, with any number of seams. Let $L_{\rm phys}=\max a$ and $W_{\rm phys}=\max|b-a|$.

**Claim.** There is a numerical $c>0$ such that equality of the complete columns implies
\[
        k W_{\rm phys}>\pi+c\left(\frac{|A|}{L_{\rm phys}^3}\right)^2. \tag{RP1}
\]
All constants here are independent of the minimum radius, slopes, number of rooms, and frequency. The conclusion weakens as the dimensionless material volume tends to zero. In particular (RP1) does not settle the full half-turn question.

Normalize as in §1 of radial-gap.md to $k=1$, $d=e_3$, axis through the origin, $p=e^{ix_3}$. Write $L=\max a$, $W=\max|a-b|$. We use $r=|x|$, $\omega=x/r$, $\theta$ the polar angle from $e_3$, $X=x/L$, and $R_0=r/L$. The half-turn itself remains denoted by $R$. Set
\[
           \lambda=\pi^2/W^2,\qquad \epsilon=1-\lambda .
\]
For a match, $w=U_A|_{Q}$ in $Q=B\setminus\bar A$, extended by zero, is a nonzero chamber mode with actual exposed conormal $q_B$ as in §2 there. The common exterior is connected by radial paths. We use $u=r w$ and
\[
        M=\int|u|^2,\quad N=\int r|u|^2,\quad
        D=\int r^{-1}|\nabla_\omega u|^2
\]
in $dr\,d\omega$. In particular $\|w\|_{L^2(dx)}^2=M$. By the unweighted radial Dirichlet inequality and the angular inequality in (150)–(151),
\[
                  \epsilon\ge L^{-2}>0 .
\]
Indeed $M$ dominates $\lambda M+\int r^{-2}|\nabla_\omega u|^2\ge(\lambda+L^{-2})M$. We need only treat $\epsilon$ below a sufficiently small numerical constant. The complementary case of (RP1) follows by $|A|/L^3\le4\pi/3$ with a sufficiently small $c$.

Write
\[
 \begin{split}
  \mathcal B&=\int_{\partial A}(x\cdot\nu_A)|q_A|^2dS
          =\int_{\partial B}(x\cdot\nu_B)|q_B|^2dS,\\
  F&=\widetilde U_A-p,\qquad
  \mathcal E=L^{-3}\big(\mathcal B+\|F\|_{H^1(B_{4L})}^2\big),
      \qquad \alpha=(N/L^3)^{1/2}.
 \end{split}
\]
Here $F$ denotes a physical-space difference, not the far-field column. The tilde means zero extension. The equality of the two walls' pressure energies follows by the rotation preserving the plane. The energies (150), the weighted radial inequality and §4 of radial-gap.md give
\[
   D\le C\epsilon N,\qquad M\le C\sqrt\epsilon\,N,\qquad
               N\le C\mathcal B,\qquad \alpha\le C\sqrt{\mathcal E}. \tag{RP2}
\]
For the third bound use (155)–(156) **before** invoking (152): the stress lower bound is $cN-C(M+D+\sqrt{ND})$ with numerical constants for $W\le4$, and the upper bound is $\mathcal B$. The errors are absorbed by the first two estimates in (RP2). We also have
\[
                     \mathcal E\ge 2|A|/L^3                          \tag{RP3}
\]
since $F=-p$ inside $A$. We prove $\sqrt{\mathcal E}\le C\epsilon^{1/4}$.

## 2. A comparison at the true incident plane

Use the notation of (153) with $T=4L$, and put $\mathcal H=\Delta+1$, $V^0=\chi(x/L)p$, $f_0=\mathcal H V^0$. Then $V=V^0+F$ also after extension by zero in $A$. Inequality (153) holds for $V$ and its right side with $V^0$ in place of $V$ is exactly $\|V^0\|_{H^1(B_{4L})}^2$ by the same divergence identity on all of space. Subtract this equality and expand the square. We obtain
\[
 L^3\mathcal E\le -2\Re
   \int \left(\overline{\mathcal M F}\, f_0
                +\nabla\bar F\cdot\nabla V^0+\bar F V^0\right)\,dx .
\]
All tests are compactly supported inside $r<T$. In this region the formal adjoint of the multiplier is $\mathcal M^*=-x\cdot\nabla-2+iT$. Using $[\mathcal H,\mathcal M^*]=-2\Delta$,
\[
       \mathcal M^* f_0+(-\Delta+1)V^0
             =(\mathcal M^*-1)f_0+2V^0
             =\mathcal H(\mathcal M^*+1)V^0 .
\]
The zero trace of $U_A$ makes $F$ locally $H^1$ with $\mathcal H F=q_A\,dS$ distributionally. On the wall $(\mathcal M^*+1)V^0=(-1+i(T-x_3))p$. Integrating by parts, conjugating inside the real part and rescaling the coefficient give
\[
       \mathcal E\le 2 L^{-2}\Re
              \int_{\partial A} e^{-ix_3}\Psi(X)\,q_A\,dS,\qquad
          \Psi(X)=\chi_0(X)\big(L^{-1}+i(4-X_3)\big),               \tag{RP4}
\]
where $\chi_0$ is a fixed smooth cutoff supported in $B_2$ and equal to one on the housing. All scaled derivatives of this test needed below are bounded numerically. This polarization uses the actual coefficient-one incident plane and the sign of the outgoing bulk energy. No limit of varying wall charts occurs.

## 3. Removing the axis and the signed room contribution

Let
\[
       \tau=\epsilon^{1/4},\qquad L^{-1}\le \tau^2 .
\]
Use a smooth cutoff $\chi_\tau(X_\perp)$ equal to one on $|X_\perp|\le\tau$, zero for $|X_\perp|\ge2\tau$, scaled from a fixed smooth radial cutoff. Write $\Psi_{\rm near}=\Psi\chi_\tau$, $\psi=\Psi(1-\chi_\tau)$. For any compactly supported scaled amplitude $P$ in $B_2$ and locally $H^1$ function $Y$,
\[
 L^{-2}\left\langle\mathcal H Y,e^{-ix_3}P(x/L)\right\rangle
   =\int Y(LX)e^{-iLX_3}\big(L^{-1}\Delta_X P-2i\partial_{X_3}P\big)dX. \tag{RP5}
\]
Pairings here are bilinear. The $L^2(dX)$ norm of the differentiated amplitude for $P=\Psi_{\rm near}$ is $O(\tau+(L\tau)^{-1})=O(\tau)$ because the narrow cutoff is independent of $X_3$. For $P=\psi$ it is $O(1)$. Taking $Y=F$ handles the near term of (RP4) at cost $C\tau\sqrt{\mathcal E}$.

As in (157) let $Z$ be the zero-extended common exterior field on the complement of the union, $\beta=\mathcal H Z$, $\mu=\mathcal H w$. Then
\[
            q_A\,dS=\beta+\mu,\qquad
            \beta=(q_B\,dS)|_\Sigma+R_*((q_B\,dS)|_\Sigma).
\]
On $\Sigma$ the density of $\mu$ is $-q_B$, and $\mu$ has an additional term on the lower face. There is no line conormal. In (RP5) take $Y=w$ for the far part involving $\mu$. Its cost is at most $C(M/L^3)^{1/2}\le C\tau\alpha$ by (RP2). It remains to show
\[
         \left|\int_\Sigma e^{-ix_3}\psi(X)q_B\,dS\right|
                                       \le C\alpha L^2\tau.          \tag{RP6}
\]
Rotation preserves all the test bounds below, so the same holds on the other copy.

## 4. A selector adapted to the actual radial energy

In this section use $d\sigma=L^2d\omega$ and $D_s=L^{-1}\nabla_\omega$. Normalize the room by
\[
           v=R_0^{3/2}w/\alpha=\sqrt r\,u/\sqrt N,
       \qquad
       a_0(\omega)=\|v\|_{L^2(dr)},\quad
       b_0(\omega)=\|v_r\|_{L^2(dr)},\quad
       d_0(\omega)=\|D_s v\|_{L^2(dr)} .
\]
On each ray let $e_0=(b_0^2-\lambda a_0^2)^{1/2}\ge0$. All norms in the next display are in $d\sigma$. We have
\[
  \|a_0\|_2=L,\quad \|b_0\|_2\le L,\quad
  \|e_0\|_2+\|d_0\|_2\le C\sqrt\epsilon\,L,\qquad
                          b_0\le a_0+e_0 .                          \tag{RP7}
\]
Indeed $\int |(\sqrt r\,u)_r|^2=N-D+\tfrac14\int |u|^2/r\le N$, so the total deficit for the first radial Dirichlet constant is at most $\epsilon N$. For the angular derivative use $\int r|\nabla_\omega u|^2/N\le L^2 D/N$. Each occupied interval has length at most four.

Let $c_0(\omega)=\int|v|\,dr$ and $\gamma=\pi/(2\sqrt{2W})$. Then on every ray
\[
                       |a_0-\gamma c_0|\le C e_0 .                 \tag{RP8}
\]
To verify it, take an occupied interval of length $h\le W$ and expand in its orthonormal Dirichlet sines. The $L^2$ norm of the part orthogonal to the first sine is at most $e_0/(4\pi^2/h^2-\lambda)^{1/2}\le C e_0$. The first normalized sine has integral $2\sqrt{2h}/\pi$. By the reverse triangle inequality on the complex field and by Cauchy–Schwarz on an interval of length at most four, replacing $c_0$ by $a_0\,2\sqrt{2h}/\pi$ costs $C e_0$. Also $(W-h)a_0^2\le C e_0^2$ by the first eigenvalue on that interval. This permits replacing $h$ by $W$ in the square root. Empty rays cause no difficulty. This step uses the full mode, with no nonvanishing or constant-phase assumption.

Set $\delta=\tau$ and define
\[
            f(r,\omega)=\frac{\gamma\int_0^r|v(t,\omega)|\,dt}{\delta+a_0},
                    \qquad l=1-\frac{\gamma c_0}{\delta+a_0}.
\]
The value of $f$ is zero at the lower face and $1-l$ at the upper face. The error $l$ can have either sign. The bounds needed are
\[
 \begin{split}
      & |f|+|l|\le C,\qquad |l|a_0\le C(\delta+e_0),\\
      & |D_s f|+|D_s l|\le C d_0/(\delta+a_0),\\
      & \|f_r\|_{L^2(dr)}\le C,\qquad
        \|\partial_r f_r\|_{L^2(dr)}\le C b_0/(\delta+a_0),\qquad
        \|D_s f_r\|_{L^2(dr)}\le C d_0/(\delta+a_0).
 \end{split}                                                       \tag{RP9}
\]
The first line follows from (RP8) and $c_0\le2a_0$. For the others use $|D_s a_0|\le d_0$ by the Hilbert norm inequality, $\int |D_s v|\,dr\le2d_0$ and the derivative bounds for the absolute value. The displayed **radial** norm on $D_s f_r$ is important for the denominator derivative. No pointwise lower bound on $a_0$ is imposed. For each fixed geometry the zero-extended field is Lipschitz and supported away from the origin. The one-dimensional norms and integrals defining the multipliers are Lipschitz in angle, with no uniform Lipschitz constant required. The identities hold weakly through zeros.

## 5. Quantifying the upper conormal

Use the polar volume $R_0^2\,dr\,d\sigma$ and the identities
\[
   w=\alpha R_0^{-3/2}v,\qquad
   w_r=\alpha R_0^{-3/2}(v_r-3v/(2r)),\qquad
   \nabla_{\rm tan} w=\alpha R_0^{-5/2}D_s v .
\]
Every integral below involving the room or its first derivatives is supported on at most four units of radial length per ray.

### 5.1. The endpoint error

As in §5 of radial-gap.md the distribution $\mathcal H|w_i|$ for each real component dominates its absolute conormal measure on the upper face. This follows from convex approximation of the absolute value, the zero trace and the one-sided normal derivative at nonzero derivative points. Use the nonnegative test $|l|\zeta_\tau(R_0)$ where the radial cutoff equals one on $[\tau,1]$, vanishes below $\tau/2$ and above two, and has derivative $O(1/\tau)$. Test by approximation in $H^1$ and uniformly at fixed geometry. This controls the upper measure with amplitude $|\psi|\,|l|$ up to a constant, since $R_0\ge\tau$ on the support of $\psi$ in the housing.

The volume term is bounded by $C\alpha\int|l|a_0\,d\sigma\le C\alpha L^2(\delta+\sqrt\epsilon)$. The radial cutoff derivative costs $C\alpha L^2/(L\tau)$ by (RP7) since $r\ge L\tau/2\ge1$ for sufficiently small $\epsilon$. The angular term is bounded by
\[
       C\alpha\tau^{-3/2}\int \frac{d_0^2}{\delta+a_0}\,d\sigma
                      \le C\alpha L^2\tau^{-3/2}\epsilon/\delta .
\]
Thus
\[
      \int_\Sigma|\psi|\,|l|\,|q_B|\,dS
     \le C\alpha L^2\left(\delta+\sqrt\epsilon+
                  \frac1{L\tau}+\frac{\epsilon}{\delta\tau^{3/2}}\right)
     \le C'\alpha L^2\tau.                                          \tag{RP10}
\]
We used $\delta=\tau$, $\epsilon=\tau^4$ and $L^{-1}\le\tau^2$.

### 5.2. The selected part

Pair $\mu=\mathcal H w$ with $e^{-ix_3}\psi(X) f$. On the lower face the multiplier vanishes, so this selects the upper density $-q_B$ with factor $1-l$. Use the weak pairing
\[
         \int w e^{-ix_3}\psi f-\nabla w\cdot\nabla(e^{-ix_3}\psi f)\,dx .
\]
Where the angular derivative falls on the modulated smooth test alone its physical magnitude is $O(1)$, since $(L\tau)^{-1}\le1$. The corresponding integral is bounded by $C\alpha L^2\tau^{-1/2}\sqrt\epsilon$. Where it falls on $f$, the estimate is the same as for the angular term in (RP10). Both costs are $O(\alpha L^2\tau)$.

After factoring out $\alpha$, the remaining radial and volume expressions have the form
\[
   \int e^{-ir\omega_3}B(r,\omega)P(r,\omega)\,dr\,d\sigma,
       \qquad P\in\{v f,\ v_r f,\ v f_r,\ v_r f_r\}.                 \tag{RP11}
\]
Here $B$ is a bounded linear combination of $R_0^{1/2}$ times $\psi$, $\partial_r\psi-i\omega_3\psi$ or one of these times $1/r$. Its support avoids $R_0\sin\theta<\tau$. On its support within the housing,
\[
 \begin{split}
      |B|+|\partial_r B| &\le C R_0^{1/2},\\
      |D_s B|&\le \frac{C R_0^{1/2}}L
           \left(1+\frac{R_0}{\tau}\mathbf1_{\{\tau\le R_0\sin\theta\le2\tau\}}\right).
 \end{split}                                                       \tag{RP12}
\]
Indeed $\psi$ is a fixed uniformly smooth profile multiplied by a transverse cutoff of scale $\tau$. In the angular derivative of $\partial_r\psi=L^{-1}\omega\cdot\nabla_X\psi$ the derivative on $\omega$ costs at most $C/(L\tau)$ before the extra factor $L^{-1}$ of $D_s$. The second scaled derivative of the cutoff costs $C R_0/(L\tau^2)$ there, bounded by $C R_0/\tau$ because $L\tau\ge1$. Radial derivatives of $R_0^{1/2}$ and $1/r$ are controlled since $r\ge L\tau\ge1$.

Use the exact angular vector field
\[
 Y=R_0^{-1}\frac{\nabla_\omega\omega_3}{|\nabla_\omega\omega_3|^2},
 \qquad e^{-ir\omega_3}=iY\cdot D_s e^{-ir\omega_3}.
\]
Away from the poles $\operatorname{div}_\omega Y=0$ since $Y=-(R_0\sin\theta)^{-1}\partial_\theta$. On the support of $B$ both $|Y|$ and $|\partial_rY|$ are bounded by $C/\tau$. The vector is used only multiplied by the cutoff, so there is no pole contribution. After angular integration by parts there are three estimates.

1. If the derivative hits $B$, note that $\int|P|\,dr\le C(a_0+b_0)$ by the length bound and (RP9). The first part of (RP12) for $D_s B$ then costs $C L^2/(L\tau)$. For the transition term the pointwise bound for the multiplier is $C R_0^{3/2}/(L\tau^2)$ on the indicated band. At each angle the largest possible $R_0^{3/2}$ there is at most $\min(1,(2\tau/\sin\theta)^{3/2})$ in the housing. Its squared integral on $S^2$ is $O(\tau^2)$ since the caps have area $O(\tau^2)$ and the rest costs $C\tau^3\int_{\sin\theta>2\tau}(\sin\theta)^{-2}d\theta=O(\tau^2)$. Cauchy–Schwarz with (RP7) therefore gives the same $C L^2/(L\tau)$ bound. The extra power of $\tau$ in this step avoids using a uniform amplitude estimate for the derivative of the narrow cutoff.

2. If the derivative hits $v,f$ or $f_r$, the radial integral of the absolute product after that derivative is bounded by
\[
              C d_0\left(1+\frac{a_0+b_0}{\delta+a_0}\right)
                         \le C' d_0(1+e_0/\delta)
\]
by (RP9), using radial Cauchy–Schwarz with $f_r$ or $D_s f_r$. Multiplying by $C/\tau$ for the vector and integrating in $d\sigma$ costs $C L^2(\sqrt\epsilon+\epsilon/\delta)/\tau$ by (RP7).

3. If the derivative hits $v_r$, use $D_s v_r=\partial_r D_s v$ in distributions and integrate by parts in $r$. Derivatives of the phase, $Y$ and $B$ cost at most $C/\tau$ together by (RP12). The differentiated factors $f_r,\partial_r f_r$ have radial norms bounded by $C(1+e_0/\delta)$ by (RP9) and $b_0\le a_0+e_0$. This gives the same estimate as in step 2. The integrations apply to the zero extension: for fixed geometry the compactly supported tests times $f$ or $f_r$ are in $H^1$, and distributional derivatives of the $L^2$ first derivatives act continuously there. No estimate of a second derivative of $v$ is needed.

After restoring $\alpha$, (RP11) is thus bounded by
\[
     C\alpha L^2\left(\frac1{L\tau}
                      +\frac{\sqrt\epsilon+\epsilon/\delta}{\tau}\right)
             \le C'\alpha L^2\tau.
\]
Combining the angular terms, the selected part, and (RP10) gives (RP6).

## 6. Conclusion

Insert (RP6) and the estimates of §3 into (RP4). We obtain
\[
         \mathcal E\le C\tau(\alpha+\sqrt{\mathcal E})
                          \le C'\tau\sqrt{\mathcal E}
\]
by (RP2). Hence by (RP3)
\[
                |A|/L^3\le C\sqrt{\epsilon}
                       =C\sqrt{1-\pi^2/W^2}.
\]
Since $1-\pi^2/W^2\le(2/\pi)(W-\pi)$ for $W\ge\pi$, lowering the numerical constant once gives (RP1) with the strict sign, including the complementary case in §1. In addition the normalized physical scattered energy, including the interior subtraction and weighted actual pressure, is itself bounded by $C\sqrt{\epsilon}$. The proof relies on the conormal of the second real wall, the first-sine comparison near the radial threshold, and the polarized multiplier for the actual outgoing solution. It does not turn a small angular deficit of an arbitrary chamber eigenfunction into a scattering contradiction.

## 7. A linear volume bound and a bound independent of volume

We now strengthen (RP1) using angular separation at **each latitude**. Write $\mathcal V=|A|/L^3$ in the normalized units and $L=kL_{\rm phys}$. We claim the following stronger estimate under exactly the same assumptions:
\[
 \boxed{\quad kW_{\rm phys}>
   \pi+c\left(\frac{|A|}{L_{\rm phys}^3}
                           +(kL_{\rm phys})^{-6/5}\right).\quad}      \tag{RP13}
\]
Here and below constants are numerical. In fact $\mathcal E\le C\epsilon$ for sufficiently small $\epsilon$. We give the changes to the proof of (RP1) in detail. The simpler estimate (RP1) is not used as an input.

### 7.1. Angular and radial weights

Keep (RP2)–(RP5) and (RP7)–(RP8), but replace the cutoff and regularization parameters of §§3–5. Write
\[
  \tau=\sqrt{\epsilon},\qquad L^{-1}\le \tau,\qquad
  t=\sin\theta,\qquad \langle g\rangle=\int_{S^2}g\,d\omega
                          =L^{-2}\int g\,d\sigma .
\]
Norms of angular functions in this section use $d\omega$, so (RP7) gives
$\|a_0\|_2+\|b_0\|_2\le2$, $\|e_0\|_2\le C\tau$. On each occupied ray put
$\rho=b(\omega)/L$, and elsewhere set $\rho=0$. In particular
\[
            0\le\rho\le1,\qquad \langle\rho^3\rangle\le3\mathcal V
                                                                    \tag{RP14}
\]
by the radial formula for $|B|=|A|$. No derivative of $\rho$ will be taken. Introduce
\[
 A_*(\omega)=\|R_0^{-1}v\|_{L^2(dr)},\qquad
 H_*(\omega)=\|R_0^{-1}D_s v\|_{L^2(dr)}.
\]
We have, almost everywhere,
\[
 \begin{split}
 a_0&\le\rho A_*,\qquad d_0\le\rho H_*,\\
 \|H_*\|_2^2&=D/N\le C\tau^2,\qquad
                  \|A_*/t\|_2\le L\|H_*\|_2\le C L\tau .          \tag{RP15}
 \end{split}
\]
Indeed $R_0\le\rho$ in each room. For the last estimate fix almost any latitude and use the azimuth $\phi$. The support of $A_*$ is disjoint, up to null sets, from its shift by $\pi$ on that circle since the open occupied ray set is $\{b>a\}$. The difference with its shift has mean zero. Its squared mass and squared derivative norm are twice those for $A_*$, respectively, because Sobolev gradients vanish almost everywhere on the zero set. The first positive circle eigenvalue is one. Thus
$\int A_*^2\,d\phi\le\int|\partial_\phi A_*|^2\,d\phi$.
The norm derivative inequality gives $|\partial_\phi A_*|\le L t H_*$. Integrate with the spherical area measure after division by $t^2$. Each individual mode stays away from the radial origin and has the needed weak derivatives by zero extension. No bound uniform in the minimum radius is used.

A ray on which some part of the room has $r\ge8$ satisfies $\rho\ge8/L$, and the entire room interval satisfies $R_0\in[\rho/2,\rho]$, since $W\le4$. On these rays
\[
    \rho^{-1/2}(a_0+b_0)\le C\big(\sqrt\rho\, A_*+\mathfrak e\big),
    \qquad \|\mathfrak e\|_2\le C \tau\sqrt{L\tau}.                 \tag{RP16}
\]
To see this, take $\mathfrak e=\sqrt{L/N}\big(\int (|u_r|^2-\lambda|u|^2)dr\big)^{1/2}$. It is real by the unweighted radial inequality. Its squared norm is at most $(L/N)\epsilon M$ by (150), giving the claimed estimate by (RP2). On the indicated rays differentiation of $v=\sqrt r\,u/\sqrt N$ yields
\[
 b_0\le \sqrt{b/N}\,\|u_r\|_{L^2(dr)}+C a_0
                 \le C'a_0+\sqrt\rho\,\mathfrak e ,
\]
using $r\ge b/2$ throughout. This verifies (RP16). On the other hand, on rays on which the room meets $r\le16$, the entire room satisfies $r\le20$. There $a_0\le (20/L)A_*$, and
\[
     \|a_0+b_0\|_{L^2(\{\text{room meets }r\le16\},d\omega)}
                     \le C\tau                                      \tag{RP17}
\]
by $b_0\le a_0+e_0$ and (RP15).

The only growing factor we retain is
\[
                J=\left\langle
                    \frac{\rho}{t^2}\mathbf1_{\{t\ge\tau\}}
                               \right\rangle^{1/2}.
\]
It obeys
\[
                     J^2\le C(1+\log_+(\mathcal V/\tau^2)).         \tag{RP18}
\]
For $s=\max(\tau,\sqrt{\mathcal V})$, if $s<1/2$, integrate over $\tau\le t<s$ using $\rho\le1$ and the cap area element $O(t\,dt)$ after azimuthal integration. This costs at most $C\log(s/\tau)$. On $t\ge s$ use (RP14) and Hölder to bound the integral by
$C\mathcal V^{1/3}\langle t^{-3}\mathbf1_{\{t\ge s\}}\rangle^{2/3}\le C\mathcal V^{1/3}s^{-2/3}\le C$.
If $s\ge1/2$ and $\tau<1/8$, then $\mathcal V\ge1/4$ and the bound follows by integrating $\rho\le1$ everywhere on $t\ge\tau$.

### 7.2. Axial caps and small radii

Use the **full** $\Psi$ in (RP4) and split $q_A\,dS=\beta+\mu$ before doing any cutoff. The cost of $\mu$ in this inequality is $\le C\tau\alpha$ by (RP5). Indeed the differentiated test there is bounded, and
\[
 \|w(L\,\cdot)\|_{L^1(B_2)}
       \le C L^{-1/2}(M/L^3)^{1/2}
       \le C L^{-1/2}\sqrt\tau\,\alpha\le C\tau\alpha .
\]
The $L^{-1/2}$ comes from scaled room volume $O(L^{-1})$ by the radial length and housing bounds. We prove
\[
     \left|\int_\Sigma e^{-ix_3}\Psi(X)q_B\,dS\right|
                            \le C\alpha L^2\tau(1+J).               \tag{RP19}
\]
All bounds also apply to the rotated test. Below all costs of upper pressure or weak volume integrals are reported **after division by $\alpha L^2$**. Angular brackets involving negative powers of $\rho$ are restricted to the occupied rays with some $r\ge8$ in the room.

Take a radial cutoff $h(r)$ equal to zero for $r\le8$ and one for $r\ge16$, and a polar cutoff $\chi_\tau(t)$ equal to one for $t\le\tau$ and zero for $t\ge2\tau$. Use $0\le h,\chi_\tau\le1$ with $|h'|+|h''|\le C,\ |\chi_\tau'|\le C/\tau$. For the pressure with factor $1-h$, the Kato argument of §5.1 with test $1-h$ gives cost $C\tau$. In fact the mass and radial derivative terms cost at most
$C\langle(a_0+b_0)\mathbf1_{\{\text{room meets }r\le16\}}\rangle$
by the polar formulas of §5, with $h'$ supported away from zero. Apply (RP17).

For the pressure with factor $h\chi_\tau$ use that nonnegative test, also cutting off beyond the housing. The radial terms and mass cost at most
$C\langle(a_0+b_0)\mathbf1_{\{t\le2\tau\}}\rangle\le C\tau$
by the cap area and (RP7). The angular term costs at most
\[
   \frac C{L\tau}
    \left\langle\rho^{-3/2}d_0\mathbf1_{\{\tau\le t\le2\tau\}}\right\rangle
      \le \frac C{\sqrt L\,\tau}
          \left\langle H_*\mathbf1_{\{t\le2\tau\}}\right\rangle
      \le C\tau .                                                   \tag{RP20}
\]
Here we used $\rho\ge8/L$, (RP15), and cap area again. Bounded factors $|\Psi|$ on these two parts of the conormal can be discarded before Kato testing.

### 7.3. Selection away from the poles

Use the definitions of $f,l$ in §4 with
\[
                  \delta(\omega)=\frac{\tau}{\sqrt{\tau^2+t^2}} .
\]
Thus $\langle\delta\rangle\le C\tau$, $\delta\ge c\tau$, $|D_s\delta|\le C\delta/[L(t+\tau)]$, and $t\delta\ge c\tau$ for $t\ge\tau$. The radial estimates and first line of (RP9) remain valid ray by ray. The angular estimates become
\[
  |D_s f|+|D_s l|+\|D_s f_r\|_{L^2(dr)}
      \le C\left(\frac{d_0}{\delta+a_0}+\frac{1}{L(t+\tau)}\right).   \tag{RP21}
\]
Indeed the extra derivative in each quotient costs at most
$C a_0|D_s\delta|/(\delta+a_0)^2$. All tests are Lipschitz for each geometry with $\tau>0$ fixed.

The lost part of the upper conormal is bounded by Kato with test $h|l|$, again cut off beyond the housing. Its mass costs at most $C\langle\delta+e_0\rangle\le C\tau$, and the radial derivative costs at most $C\tau$ by (RP17). The angular term is bounded by
\[
 \begin{split}
 C\left\langle \rho^{-3/2}d_0
             \left(\frac{d_0}{\delta+a_0}+\frac{1}{L(t+\tau)}\right)\right\rangle
 &\le C\tau^{-1}\langle H_*^2\rangle
              +C L^{-1/2}\langle H_* /(t+\tau)\rangle\\
 &\le C\tau .                                                      \tag{RP22}
 \end{split}
\]
For the last step use $\|(t+\tau)^{-1}\|_2\le C\sqrt{\log(e/\tau)}$ and $L^{-1}\le\tau$.

For the selected part use the weak pairing in §5.2 with the amplitude now given by
\[
            \psi=h(r)(1-\chi_\tau(t))\Psi(X).
\]
The angular derivative on $f$ costs (RP22). On the modulated amplitude alone, the physical angular derivative is bounded by
$C(1+(r\tau)^{-1}\mathbf1_{\{\tau\le t\le2\tau\}})$.
The first term costs $C\langle \rho^{-1/2}d_0\rangle\le C\tau$ by (RP15), and the second costs (RP20).


### 7.4. The angular integration by parts with latitude weights

Use (RP11) and the vector field $Y$ of §5.2. The coefficient $B$ now obeys, on the support where $r\ge8,\ t\ge\tau$ and within the housing,
\[
 \begin{split}
       |B|+|\partial_r B|&\le C R_0^{1/2},\\
       |D_s B|&\le C R_0^{1/2} L^{-1}
                \left(1+\tau^{-1}\mathbf1_{\{\tau\le t\le2\tau\}}\right),\\
       |Y|+|\partial_rY|&\le C/(R_0 t).
 \end{split}                                                       \tag{RP23}
\]
These follow by differentiating $h,\chi_\tau,\Psi$ separately; the angular cutoff has zero radial derivative. In contrast with a fixed window off the poles, the factor $1/t$ in (RP23) must be retained in the angular integrals. Put $\mathcal D=\{t\ge\tau\}$ and $\mathcal C=\{\tau\le t\le2\tau\}$.

When the angular derivative hits $B$, radial Cauchy–Schwarz using (RP9) bounds the cost by
\[
  \frac{C}{L}
   \left\langle
       \frac{\rho^{-1/2}(a_0+b_0)}{t}
                      (\mathbf1_{\mathcal D}+\tau^{-1}\mathbf1_{\mathcal C})
   \right\rangle
       \le C\tau .                                                 \tag{RP24}
\]
In fact, for the $\sqrt\rho\, A_*$ part of (RP16), use $\|A_*/t\|_2\le CL\tau$ and $\|\mathbf1_{\mathcal C}\|_2\le C\tau$. For the $\mathfrak e$ part, the $L^2(d\omega)$ norm of $(\mathbf1_{\mathcal D}+\tau^{-1}\mathbf1_{\mathcal C})/t$ is at most $C/\tau$. The contribution is thus at most $C\sqrt{\tau/L}\le C\tau$.

When the derivative hits $v,f,f_r$, the radial integral of the differentiated products is bounded by
\[
  C\left(
       d_0(1+e_0/\delta)+\frac{a_0+b_0}{L(t+\tau)}
                                                     \right).
\]
This follows term by term from (RP21) and the radial norms of (RP9), since $(a_0+b_0)/(\delta+a_0)\le C(1+e_0/\delta)$. For the derivative on $v_r$, use the distributional interchange with $\partial_r$ from §5.2. Differentiating the phase or $BY$ costs at most $C R_0^{-1/2}/t$ including the undifferentiated coefficients, by (RP23). Differentiating $f$ or $f_r$ costs a radial norm bounded by $C(1+e_0/\delta)$. Thus all these terms are bounded in total by
\[
 C\left\langle\frac{\mathbf1_{\mathcal D}}{t\sqrt\rho}\,
               d_0(1+e_0/\delta)\right\rangle
    +\frac{C}{L}\left\langle
          \frac{\mathbf1_{\mathcal D}(a_0+b_0)}{t^2\sqrt\rho}\right\rangle .
                                                                    \tag{RP25}
\]
All differentiations preceded the use of the raywise comparison $R_0\asymp\rho$. The fixed-geometry $H^1$ justifications of §5.2 apply unchanged.

For the first term in (RP25), (RP15) and $t\delta\ge c\tau$ give an upper bound
\[
 C J\|H_*\|_2+C\tau^{-1}\|H_*\|_2\|e_0\|_2
              \le C\tau(1+J).
\]
For the second term use the two parts of (RP16) to obtain
\[
 \frac{C}{L} J\|A_*/t\|_2
        +\frac{C}{L}\|\mathfrak e\|_2\|\mathbf1_{\mathcal D}/t^2\|_2
          \le C\tau J+C\sqrt{\tau/L}\le C\tau(1+J)
\]
since $\|\mathbf1_{\mathcal D}/t^2\|_2\le C/\tau$. This proves (RP19) by adding the previous estimates and restoring $\alpha L^2$.

### 7.5. Closing the volume estimate

Combining the full $\mu$ bound, (RP19) on both copies, and (RP4) gives
\[
              \mathcal E\le C\alpha\tau(1+J)
                       \le C\sqrt{\mathcal E}\,\tau(1+J)
\]
by (RP2). Hence (RP3) and (RP18) imply
\[
      2\mathcal V\le\mathcal E\le
                   C\epsilon\big(1+\log_+(\mathcal V/\epsilon)\big).
                                                                    \tag{RP26}
\]
The constant is independent of $\mathcal V,\epsilon,L$. Since $x/(1+\log_+ x)$ tends to infinity as $x\to\infty$, the ratio $\mathcal V/\epsilon$ is bounded by a numerical constant. Substitution back in (RP26) gives $\mathcal E\le C'\epsilon$. Keeping the factor $\sqrt\rho$ in (RP25) is important to this conclusion. Bounding it everywhere by one would leave a logarithm of $1/\epsilon$.

### 7.6. Removing the volume from a second term

At radius $r$ the occupied set of directions has area
\[
       m(r)\le \min(2\pi,\,3|A|/r^3).
\]
The first bound uses the half-turn, and the second follows since every occupied ray lies in $B$ from the origin up to radius $r$ and $|B|=|A|$. On the sphere, any $H^1$ function $g$ supported on a set of area $0<m\le2\pi$ satisfies
\[
       \int|\nabla_\omega g|^2\,d\omega
                    \ge c m^{-1}\int|g|^2\,d\omega .
\]
Indeed the projection onto harmonics of degrees through $n$ has kernel with constant diagonal $(n+1)^2/(4\pi)$ by rotation invariance and dimension. Cauchy–Schwarz against an orthonormal basis on the support bounds the squared norm of this projection by $m(n+1)^2/(4\pi)$ times the full squared norm of $g$. Choose $n+1=\lfloor\sqrt{2\pi/m}\rfloor\ge1$. At least half the mass remains at eigenvalues $\ge(n+1)(n+2)\ge c/m$.

Applying this to $u(r,\cdot)$ on nonempty slices gives
\[
 r^{-2}\int|\nabla_\omega u|^2\,d\omega
       \ge c\max(r^{-2},r/|A|)\int|u|^2\,d\omega
       \ge c' |A|^{-2/3}\int|u|^2\,d\omega.
\]
The unweighted radial inequality in (150) now yields
\[
               \epsilon\ge c' |A|^{-2/3}
                            =c'L^{-2}\mathcal V^{-2/3}.             \tag{RP27}
\]
In the small deficit regime $\mathcal V\le C\epsilon$, so (RP27) gives $\epsilon^{5/3}\ge c''L^{-2}$. Together, $\epsilon\ge c(\mathcal V+L^{-6/5})$. For the complementary deficit regime the same last inequality holds after decreasing $c$, since $\mathcal V\le4\pi/3$ and $L\ge W>\pi$. Use $W-\pi\ge(\pi/2)\epsilon$ and lower the constant once to obtain the strict sign in (RP13).

This proves a quantitative exclusion for real matches, including a size-dependent improvement even with no positive lower volume fraction. It leaves the unrestricted width range open. No asserted exponent here is an optimality statement.
