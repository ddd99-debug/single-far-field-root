# The full singular pressure response through growing grades on a fixed real analytic collar

## HS1. Scope of the estimate

We now keep **all** logarithms, the true bulk terms, the frame, the spectral correction and the actual regular fields, on the buried side with fixed outer envelope. We prove a quantitative linear theorem for a growing, finite collection of angular readings of every radial order through $M$. The readings are triangular Green pairings, not bare Fourier coordinates of the higher free coefficients. This distinction and the remaining nonlinear limitations are given precisely below.

Use the physical room convention of F1 and U, $J$ even, with the original fixed unit plane. In the scaled chamber write $p=-u,\ q=a$, $R_c=1+(q-p)/\sqrt2$. The operator after conjugation is
$$
            \mathcal L=\partial_p^2+\partial_q^2+
                 b^2+R_c^{-2}(\partial_\theta^2+1/4) .
                                                               \tag{HS.1}
$$
The angular measure in this equation is ordinary $d\theta$ after conjugation. Assume a **fixed** actual isolated doublet at eigenvalue one in this real symmetry class, with a fixed real frame, retuned by three remote buried controls with invertible symmetric spectral matrix, as in U. The frame can be specified by two dual interior moments supported away from the rim. This can always be done at the base pair by unique continuation and testing with smooth compactly supported functions. We use the conjugated scaled representation near the edge and the ordinary physical operator globally, identifying them by the same change and density in Green's formula. The real pair is denoted $W$ in scaled notation.

Use one jointly analytic signed germ at the circle, with the fixed cubic through sixth coefficients of F (and (E7) in the scaling of F). We need only the actual ordinary regular expansion through degree eight with $c=y_2$, $y_4=0$ and $|c|>0$. As in LM put $\omega=\det(c,c')$ and assume $\omega/\sin\theta$ has no zeros. Assume $c$ is analytic on the circle. This last regularity also follows locally by the angular estimates below. No agreement of the higher pressure jets or absence of higher logarithms is assumed. In particular one can use a single finite signed member of SN with these low properties, fixing that member before sending $M$ to infinity. Constants may depend on it.

The two walls near the edge are $q=h(-p,\theta)$ (buried) and $p=-h(q,\theta)$ (exposed). We use the analytic real parameter $s$ along the first wall constructed in HS2, with $p=s+O(s^4)$. Let $\Xi_{n,\psi}$ be the zero-side singular pair of HS3 with leading $r^{-n}\sin(n\phi)\psi(\theta)$ for even $n\ge2$ and real pair $\psi$. The polar coordinates here are in the straight chart of HS2. We define a scalar reading $\mathcal C_{n,\psi}$ of a physical chamber pair by the **constant term** of the inner Green cylinder pairing with $\Xi_{n,\psi}$, with sign chosen so the contribution of the free coefficient of degree $n$ is positive. The Green form uses the pulled-back operator and density, the cylinder $r=\epsilon$, and the constant means the coefficient of $\epsilon^0(\log\epsilon)^0$. As in K3, the reading is
$$
        \mathcal C_{n,\psi}(W)=
           \frac{n\pi}2\int\psi\cdot y_n\,d\theta+
                 \text{a linear functional of earlier coefficients}.
                                                               \tag{HS.2}
$$
Indeed only the leading term of the singular pair can couple to the new free harmonic. The radial derivatives give $2n$ and the integral of $\sin^2(n\phi)$ gives $\pi/4$. A chart tangent to the identity preserves that term. The regular recurrence fixes the rest from the preceding data. The statement refers to the homogeneous equation with fixed zero sides. In the variations below the chart and graph jets at zero are fixed and the retuning is remote, so the same reading and (HS.2) apply to the actual derivative. These are also tests of the full pressure difference when the corresponding true exterior has the ordinary matching reference jets. The variations never change the exterior.

**Theorem HS.** Fix $1/2<\sigma<1$. There is $\kappa>0$ such that for all sufficiently large even $M$ put
$$
               \delta=M^{-\sigma},\qquad
                 K=\lfloor\kappa\log M\rfloor .
$$
In every degree $n=2,4,\ldots,M$ take the orthonormal real even Fourier tests through $K$ on each component. Use a real buried graph variation with speed $P(s/\delta,\theta)$ in the increasing $q$ direction at fixed $p$, supported within $\delta/2<s<2\delta$. Include all three compensations and the fixed dual frame. Then the map
$$
              P\longmapsto
          \left(\frac{\delta^{n-1}}{n}
                    \dot{\mathcal C}_{n,\psi}\right)_{n,\psi}
                                                               \tag{HS.3}
$$
has a real linear right inverse with
$$
             \|P\|_{C^a(t,\theta)}
                    \le C_a M^{C_a} C^M \|\text{data}\|_2
                                    \qquad(t=s/\delta)
                                                               \tag{HS.4}
$$
for every fixed $a$, with common base $C$. The profiles are smooth and compactly supported and the compensated direction is tangent to actual retuned rooms. The norms in (HS.4) are before returning to the physical scale, which costs at most $C_a\delta^{-a}$ for fixed $a$. No finite moment truncation of an error kernel is being substituted for (HS.3).

## HS2. Straightening and the graded equation

In the meridian plane use the conformal map
$$
      p+iq=\Phi(\zeta)=\zeta+i k_3\zeta^3+
                                (k_{42}+i k_{41})\zeta^4 .
$$
Here $k_3=-1/4$ is the common cubic coefficient in the chamber and $k_{41}=h_4$, $k_{42}=-h_4$ the coefficients on the first and second rays. The two inverse images of the real walls are graphs of heights $f_1,f_2$ starting at degree five, by direct substitution of real and purely imaginary arguments. Finish with the additive chart
$$
               \zeta=S+f_2(T,\theta)+i(T+f_1(S,\theta)).
$$
Use $S+iT=r e^{i\phi}$, $s=S$ at $T=0$, and $0<\phi<\pi/2$. These operations are uniform around the circle on a fixed small disk with an angular strip. On $T=0$ the representation for $p$ has the asserted expansion. The wall velocity in HS1 is well-defined because $dp/ds>0$ there. Interchanging $S,T$ and negating both interchanges and negates the physical $p,q$. This follows from $\Phi(-i\bar\zeta)=-i\overline{\Phi(\zeta)}$ and the signed relation of the walls, using analytic continuation to the signed arguments. Consequently each coefficient of relative order $j$ has the exchange rule of LM2, namely factor $(-1)^j$ in addition to the input exchange parity.

Multiply (HS.1) by the conformal factor $|\Phi'|^2$ before the final pullback, and then by $r^2$. The expression is
$$
   \mathcal B=D_r^2+\partial_\phi^2+
            \sum_{j\ge2} r^j P_j(\phi,\theta,D_r,\partial_\phi,
                                                  \partial_\theta),
                 \qquad D_r=r\partial_r.                        \tag{HS.5}
$$
All derivatives in $P_j$ are to the right and of total order at most two. The coefficients are bounded by $C^j$ in a common complex angular strip, uniformly in real $\phi$. The first two terms are multiplication in the meridian variables followed by angular operators,
$$
        P_2=L_0=b^2+Y,\qquad
        P_3=-\sqrt2(\sin\phi-\cos\phi)Y,\qquad
                           Y=\partial_\theta^2+1/4 .
$$
Indeed $|\Phi'|^2=1+O(r^2)$ and the displacement in the final additive chart is $O(r^5)$. Thus changes to the transverse second-order part start at relative four. These claims follow by the ordinary chain rule with $\partial_S,\partial_T$ equal to $r^{-1}$ times linear combinations of $D_r,\partial_\phi$. Analyticity of the charts gives the coefficient bounds by Cauchy's inequality in radius.

The product on the first face in the physical Green identity, after removing the global sign for the speed, is
$$
              J(s,\theta)\,\partial_T W\cdot\partial_T K\,ds\,d\theta,
 \qquad
      J=\frac{(dp/ds)(1+f_p^2+R_c^{-2}f_\theta^2)}
                       {(q_T-f_p p_T)^2}=1+O(s^3),              \tag{HS.6}
$$
where $f(p,\theta)=h(-p,\theta)$ in physical scaled coordinates and $K$ denotes a test pair here only. Indeed both traces are zero, so $\partial_T=(q_T-f_p p_T)\partial_q$ on their derivatives. The factor is real analytic. There is no quadratic term in $J$ because the correction $i k_3\zeta^3$ is purely imaginary on the first ray.

## HS3. Constructing the actual singular pair

For the finite singular expansion use
$$
         \Xi_{n,\psi}
          =\chi(r/h_n)\sum_{i=0}^{n+2} r^{-n+i}
                    U_i(\phi,\theta,\log r),
             \qquad h_n=\frac{c_0}{\sqrt{n+1}} .
                                                               \tag{HS.7}
$$
The fixed smooth cutoff equals one below $1/2$ and zero above one. Take $c_0$ small in the analytic chart. Each $U_i$ is polynomial in its last argument, vanishes at both straight rays, $U_0=\sin(n\phi)\psi$, and the recurrence cancels the $\mathcal B$ residual through relative index $n+2$. At each later resonance take zero constant on the orthogonal Dirichlet sine of the relevant frequency. The choice commutes with exchange, giving parity $\epsilon_n(-1)^i$, $\epsilon_n=-(-1)^{n/2}$.

Here and below write $\Lambda\ge1$ for an upper bound on the Fourier degree of the input $\psi$, normalized in $L^2(d\theta)$. The estimates are linear in its norm otherwise. We record bounds with a fixed constant $C_1$ independent of all indices. Write a polynomial in $L=\log r$ as $\sum V_d L^d/d!$ and give it norm $\sum A^d\|V_d\|$ for sufficiently large fixed $A$. For $U_i$ use $H^2$ in $\phi$, with its derivative of order $j\le2$ weighted by $(1+|-n+i|)^{-j}$, and supremum on a fixed smaller angular strip. Then
$$
                 \|U_i\|\le C_1^{i+1} e^{C_1\Lambda}
                                      (1+n)^{i/2}.              \tag{HS.8}
$$
For $i=0$ this is immediate by the Fourier bound. The degree in $L$ is at most $i$.

Indeed at degree $v=-n+i$ solve with the pencil
$$
                     (\partial_L+v)^2+\partial_\phi^2 .
$$
Off its sine kernel at $\partial_L=0$ the inverse of $v^2+\partial_\phi^2$ maps $L^2$ to the weighted angular norm just specified with norm at most $C/(1+|v|)$. Expand in the Dirichlet frequencies $2,4,\ldots$ and use the integer separation of the frequencies and the factorization of the denominator. Since $\partial_L$ costs $1/A$, the terms $2v\partial_L+\partial_L^2$ are absorbed for large $A$. On the kernel use $(2v+\partial_L)^{-1}$ followed by taking a primitive of zero constant, which costs at most $C A/(1+|v|)$ since the kernel occurs only at $|v|\ge2$. This proves the log degree bound as well. For a prescribed last index $i$ distribute a fixed total angular strip loss equally over at most $i$ inversions. Each $P_j$ costs at most $C^{j+1}(1+n+i)^2$ by Cauchy's inequality and the weighted norm. Along any path of $l\le i/2$ such shifts, the product of inverse and derivative costs is bounded by
$$
           C^{i+1}(1+n)^l
             \prod_{\text{visited }d}
                   \frac{1+n}{1+|-n+d|}.
$$
The product is at most $C^{i+1}$. If $i\le n/2$ use a constant at each step. Otherwise bound by the product over both sides of zero through distance $n$, using $(1+n)^{n+1}/(n+1)!\le e^{n+1}$. There are at most $2^i$ paths. This proves (HS.8). The same proof with a fixed finite number of extra angular derivatives is valid after a fixed further loss.

The residual $F=\mathcal L\Xi_{n,\psi}$ on the punctured room, interpreted in the scaled coordinates and with the corresponding global density, is in $L^2$ and satisfies
$$
                  \|F\|_{L^2}\le C^{n+1}e^{C\Lambda}(1+n)^{n/2}.
                                                               \tag{HS.9}
$$
In the inner half the first possible power after division by $r^2$ is $r^1$. Use (HS.8), the geometric tail of (HS.5), and the estimate $|V(\log r)|\le r^{-1/A}\|V\|$ there. On the cutoff annulus each derivative of the cutoff in $D_r$ is bounded and $r^{-n}\le (2/h_n)^n$. Polynomial factors of $n$ and fixed powers of $h_n^{-1}$ can be absorbed into $C^{n+1}$. All these bounds also hold in the core translated by a small fixed complex angular shift, including the radial transition of the cutoff in the same chart.

Choose the dual frame functions $\xi_i$ with integrals against the chamber fields equal to the identity. By subtracting from each component of $F$ a linear combination of the $\xi_i$, solve the global zero-boundary equation for a regular correction $T$ with the regular solution normalized by the same two dual moments at zero. The frame functions can be supported off the whole shifted core. The shifted inverse estimate is the same as for the ordinary bordered inverse. In detail use the angles of the fixed chart in the core, make a small constant translation cut off radially outside the support of (HS.7) and inside the analytic collar, and hold the rest of the room fixed. For real translations this is a reparametrization. The gradient form, the density and the right side, after pullback, extend analytically in the translation. The inverse in the full chamber can be taken on the full symmetry space at the real base. For angular translations, which need not preserve $J$ symmetry, one may instead border on the complete physical kernel, assuming as in U that the odd space has no eigenvalue at one. If there were an extra odd kernel one would include its finite dual tests as well in this auxiliary inverse. Bounded invertibility at zero and the small form perturbation give a uniform inverse on a small complex disk. This proves the fixed-strip energy bound for $T$ with the right side of (HS.9). The same argument for the base fields, or FR2, gives their fixed-strip bounds.

Set $K_{n,\psi}=\Xi_{n,\psi}-T$. Its remaining source is supported away from the rim, a combination of the frame moments. In the exact Green identity with the Eulerian variation $Y_*$ of the normalized pair this source integrates to zero by the fixed dual moment conditions. The inner pairing with $T$ has zero limit in constant term since both $T$ and $Y_*$ are regular and have zero side values near the rim. More explicitly, the two-dimensional radial gradient energies and angular Poincaré on shrinking annuli imply that their surface Wronskian has integral tending to zero along a sequence of radii. Its limit exists by Green's identity and the integrable bulk sources, proving zero. For the pairing with $\Xi$ the limit exists by the same identity on punctured collars since its residual is $L^2$ and both traces are zero there. Its constant is (HS.2) with the indicated sign.

The remote retuning contributes three scalar responses times the coefficients of the remote controls. Each response is bounded by (HS.9) with a larger fixed constant by local smooth estimates off the edge. The three control coefficients are fixed linear combinations of the local integrals against products $\partial_T W_i\partial_T W_j$ with the **same** Jacobian $J$ of (HS.6). This follows directly by Green testing $Y_*$ against each real eigenfunction, using its Dirichlet trace from the moving wall and the invertibility of the three remote symmetric spectral rows. Consequently we can absorb those three integrals by adding a constant matrix times $W$ to $K_{n,\psi}$, with matrix bounded by (HS.9). Denote the resulting test by $\mathcal K_{n,\psi}$. It solves the homogeneous equation on the punctured collar near zero and has exact zero side traces. The global correction and any such additions obey (HS.9) in energy there. We have obtained the **exact** density for (HS.3), up to a common sign,
$$
     \frac{\delta^n}{n} J(\delta t,\theta)\,
                  \partial_T W(\delta t,\theta)\cdot
                         \partial_T\mathcal K_{n,\psi}(\delta t,\theta)
                                                               \tag{HS.10}
$$
integrated against $P(t,\theta)\,dt\,d\theta$. The factor $\delta$ from $ds$ is included. This calculation keeps the actual global inverse and avoids estimating the error in a purely local derivative after an exponentially expensive interpolation.

## HS4. Bounds on all coefficients by a Mellin contour

We supply the uniform expansion estimates used on (HS.10). Use the true solution $V=\mathcal K_{n,\psi}$ and also $V=W$ with index $n=0$, $\Lambda=1$. Work near radius
$$
                    h=c_2 (1+n)^{-1/2},
$$
with $c_2>0$ sufficiently small. On each real annulus $r\asymp r_0\le h$ we have the scaled $H^2$ bound in $(\log r,\phi)$,
$$
           \|V\|_{H^2}\le C^{n+1}e^{C\Lambda} r_0^{-n},
                                                               \tag{HS.11}
$$
uniform on a fixed smaller angular strip. To see it use (HS.8) on the singular terms. For $i\ge1$ the factor $r_0^{-1/A}$ is paid by the first power of $r_0$ with an extra polynomial cost in $n$, and the $i=0$ term has no log. Use the shifted energy bound for the regular correction. By angular Poincaré in $\phi$, its value and first log-radial and $\phi$ derivatives on any scaled annulus have norm at most that energy, before including the harmless $C^{n+1}e^{C\Lambda}$ factors. The factor $(1+n)^{n/2}$ is paid by $r_0^{-n}$.
 Fixed angular derivatives for this argument are available by narrowing the translation disk. For pointwise $\theta$ use one more such derivative and Sobolev embedding on the real circle, at each translated angle. To get second derivatives in $(\log r,\phi)$ use (HS.5) for the total homogeneous $V$ on a slightly larger annulus. Treat angular derivatives and first derivatives with angular derivatives as known from the preceding bounds. On the log cylinder the small second-order transverse perturbations are absorbed in the zero-side $H^2$ estimate for the constant Laplacian, which follows by Fourier transform in log radius and the sine series in $\phi$ after cutting off the log radius. Cutoff derivatives use the first-order bounds. Equivalently this estimate follows by the small perturbation inverse with the operator shifted by $-1$ and the known value placed on the right. Weak uniqueness on the strip for this shifted equation follows by energy and smallness of the coefficient perturbations including their first derivatives. This justifies (HS.11) also for the translated equations.

Let $\chi_0(r/h)$ be a cutoff equal to one below $h/3$ and zero above $2h/3$. Form the meromorphic continuation of
$$
                 \widehat V(z)=\int_0^\infty r^{-z}
                                     \chi_0(r/h)V\,\frac{dr}{r}
                                        \qquad(\Re z<-n).
$$
With $G=[\mathcal B,\chi_0]V$, equation (HS.5) gives
$$
       (\partial_\phi^2+z^2)\widehat V(z)
           =\widehat G(z)-
                 \sum_{j\ge2}P_j(\phi,\theta,z-j,
                              \partial_\phi,\partial_\theta)
                                        \widehat V(z-j).        \tag{HS.12}
$$
Here $\widehat G$ uses no second cutoff. The formula initially holds in the convergent half-plane by integrating derivatives against $r^{-z}$ and using (HS.11). It continues the transform by induction, with possible poles only at real integral points. The tail with $\Re(z-j)<-n-1$ is normally convergent because $h$ is small and the Taylor coefficients of the operator are exponentially bounded. New poles are simple for the inverse Dirichlet operator, with no pole at zero.

For $z=x+i\tau$ use the norm
$$
                \|B\|_{z}=\sum_{l=0}^2
                       (1+|z|)^{2-l}\|\partial_\phi^l B\|_{L^2_\phi}.
$$
On the lines $x=-n+d+1/2$, $d\ge0$ integral, take $L^2$ also in $\tau$, and on the circles of radius $1/4$ about $-n+d$ use the pointwise norm. Both bounds in a fixed smaller angular strip are
$$
      \|\widehat V\|\ \le\
           C^{n+d+1} e^{C\Lambda}(1+n+d)^{(d+1)/2}.            \tag{HS.13}
$$
We give details of the dependence on $d$, since losses from the log lengths cannot be absorbed into a fixed-grade estimate here.

For the initial lines $x\le-n-1/4$ use Plancherel and (HS.11) on dyadic annuli, differentiating the radial weight for the two powers of $\tau$. The norm is bounded by
$$
             C^{1+n} e^{C\Lambda}(1+|x|)^2 h^{-n-x}.
$$
For pointwise evaluation at bounded imaginary argument the same estimate follows by direct integration. If the annuli are used with upper radius $h$ the factor from variation of $r^{-x}$ for $x$ negative is bounded by using the upper annular radius first, with only the factor $2^n$ for (HS.11). For $G$ on the fixed cutoff annulus, the $L^2_{\phi,\tau}$ bound on the lines, or the pointwise $L^2_\phi$ bound on circles, is at most $C^{n+d+1}e^{C\Lambda} h^{-n-x}$. This uses the first-order commutator and the fixed angular margins in (HS.11). Both types of initial estimates hold on an angular strip that leaves a fixed margin for the recursion.

On every indicated shifted line or shifted circle away from the integers, the pencil inverse from $L^2_\phi$ to $\|\cdot\|_z$ has norm at most
$$
                        C\frac{1+|z|}{1+|\tau|}.
$$
Indeed use the two factors $z\pm2l$, $l\ge1$, with the distance to the relevant integer at least $1/4$. At very high or very low frequencies compared with $|z|$ the estimate follows immediately by the full quadratic denominator.
 For a requested terminal $d$ take $B=1+n+d$ and spend a strip loss of size $c/B$ for each application of $P_j$, with sufficiently small fixed $c$. The cost for that operator followed by the pencil inverse is at most
$$
      C^{j+1}(1+|x|)
           \left(1+\frac{B}{1+|z-j|}\right)^2
                 \ \le\ C_3^{j+1}\frac{B^2}{1+|x|}
                                                               \tag{HS.14}
$$
at all visited real parts $|x|\le B+1$. This follows from Cauchy's estimate for angular derivatives, the definition of the shifted norm, and $(1+|z|)/(1+|z-j|)\le 1+j$. The constants do not grow at large $|\tau|$.

Along a path ending at an initial line or circle, or a cutoff source, let $a$ be the total shift and $l$ the number of applications of (HS.14). Before the final shift all visited real parts are at least $-n-1/4$ and at most $-n+d+1/2$, and $2l\le a$. The product of the extra ratios $B/(1+|x|)$ is at most $C^B$ by separation of the successive real parts and $B^{\lceil B\rceil}/\lceil B\rceil!\le e^{\lceil B\rceil}$. Thus the cost along the path, before the initial bound, is at most $C^{B+a}B^l$. For $a\le d$ the remaining cutoff power is bounded by $C^{d+1}B^{(d+1-a)/2}$. A final pencil inversion on a cutoff term costs a polynomial in $B$, absorbed into $C^B$. For $a>d$ the last shift is the only one crossing the initial range, so $l\le (d+2)/2$. Use the extra factor $h^{a-d-1}$ there, with any polynomial in the overshoot absorbed into $C^{a-d}$. The number of paths of sum $a$ is at most $2^a$. The geometric tail is summable on choosing $c_2$ sufficiently small (the constants per unit **overshoot** use just the operator coefficients and the initial estimate at negative real parts, independently of that small choice). This proves (HS.13).

Move the Mellin contour from $x=-n-1/2$ to $x=-n+d+1/2$. This gives the finite expansion by residues through relative order $d$. For a direct justification integrate first against a smooth compactly supported test in log radius. The horizontal integrals vanish on sending their height to infinity, since its transform decays faster than any power there. Polynomial bounds on $\widehat V$ on this finite slab at large $|\tau|$ follow directly from (HS.12) in finitely many steps with the foregoing tail bound, starting with (HS.11). On the new vertical line Plancherel gives equality with a remainder in the weighted $L^2$ norm in log radius with $H^2$ in $\phi$. In particular one can take the side derivative $\partial_\phi$ in $L^2$ of log radius by the one-dimensional trace estimate. On $r=\delta t$, $1/2<t<2$, the norm of this remainder for $V$ and its $\partial_\phi$ trace is bounded by
$$
      C^{n+d+1}e^{C\Lambda}(1+n+d)^{(d+1)/2}
                                             \delta^{-n+d+1/2}
                                                               \tag{HS.15}
$$
when $2\delta<h/3$. The coefficients at the relative integer index $i$ are bounded, in $H^2_\phi$ and for the derivative trace, by
$$
                  C^{n+i+1} e^{C\Lambda}(1+n+i)^{i/2}
                                                               \tag{HS.16}
$$
in the polynomial norm with any fixed $A$. Indeed apply (HS.13) on the small circle about that pole. Residue coefficients in the divided log basis are contour integrals with the corresponding power of the offset from the center. The possible log degree is at most $i$ since each inversion can add at most one and all shifts are positive. A fixed polynomial factor and a fixed exponential in $i$ are harmless in (HS.16).

For the singular test at $0\le i\le n$, use the sharper (HS.8) instead of (HS.16), allowing the factor $1+|-n+i|$ for the derivative trace. To see the latter factor, one can use the ODE rather than a Sobolev trace with scaled weights. Off the sine kernel the endpoint derivative of the homogeneous Dirichlet inverse of $\partial_\phi^2+v^2$ has norm bounded uniformly from $L^2$ for integral $v$. In the sine series its squared norm is at most a constant times
$$
              \sum_{2l\ne |v|}\frac{(2l)^2}{((2l)^2-v^2)^2}
                     \le C.
$$
The log perturbation is absorbed as in HS3 on its $L^2$ source, and the primitive on the kernel costs only a fixed constant for the derivative. Thus the sharper bound is
$$
       C^{i+1} (1+|-n+i|) e^{C\Lambda}(1+n)^{i/2}
                                                               \tag{HS.17}
$$
for the trace. The use of (HS.8) here is valid because $\mathcal K_{n,\psi}-\Xi_{n,\psi}$ has finite energy. No differing coefficients through degree zero are possible. A nonzero negative leading polynomial-log term or a constant-degree term nonconstant in $\phi$ has infinite angular gradient energy in log radius, and a constant in $\phi$ cannot satisfy the two Dirichlet traces. The weighted remainder estimate also gives this comparison directly by integrating on shrinking log annuli.

## HS5. The exact product and its first terms

Normalize (HS.10) by writing it on the scaled interval in the form
$$
     t^{-n}\sum_{i=0}^{2M}(\delta t)^i
                   A_{n,i}(\log(\delta t),\theta;\psi)
                              +\mathcal E_{n,\psi}.
                                                               \tag{HS.18}
$$
With a different fixed $C$ the following bounds hold for $2\le n\le M$, on a fixed smaller angular strip in the coefficient estimate:
$$
 \begin{split}
        \|A_{n,i}\|&\le C^{i+1}e^{C\Lambda}(1+M)^{i/2},\\
        \|\mathcal E_{n,\psi}\|_{L^1(dt\,d\theta)}
                       &\le \exp[-c M\log M]
                \quad\text{if } \Lambda\le 1+\log M .
 \end{split}                                                     \tag{HS.19}
$$
Use a smaller fixed $A>1$ for the product polynomial norm. In fact a bound in the individual norms with parameter $2A$ suffices, by the binomial formula. The factor $C$ multiplying $\Lambda$ can be fixed independently of $\sigma,M$. At index $i$ the log degree is bounded by $i+2$, which suffices.

Indeed $s\,\partial_T=\partial_\phi$ at the ray. The regular term of $W$ starts at degree two. At relative order $j$ after removing that degree, (HS.16) for $n=0$ costs at most $C^{j+1}(1+j)^{j/2}$, absorbing the two extra fixed orders. In the singular derivative divided by $n$ use (HS.17) through index $n$, and (HS.16) afterwards, absorbing $C^n$ into $C^i$ when $i>n$. Multiply by $J$ of (HS.6). This gives the coefficient bound. For the actual product use (HS.15) at $d=2M+2$ for $W$ and $d=2M$ for the singular pair. Here $\delta/h\to0$. After removing the leading radial powers the remainder bounds are at most $C^M e^{C\Lambda}$ times $(C\delta\sqrt M)^{2M}$ times a fixed polynomial in $M$. The other factors in the product have $L^2$ norms at most $C^M e^{C\Lambda}$ using the finite formulas and $|V(\log(\delta t))|\le (2/\delta)^{1/A}\|V\|$. The products of two remainders are controlled by Cauchy–Schwarz. The omitted finite products of higher total degree and analytic tails of $J$ have the same bound. Since $\sigma>1/2$, this proves (HS.19).

We need additional structure only at fixed low relative orders. Set
$$
 \begin{split}
    P(\psi)&=c\cdot\psi,\qquad
       B_n(\psi)=\frac{c\cdot L_0\psi}{2(n-1)}
                           -\frac{(L_0 c)\cdot\psi}{6},\\
    \lambda_n&=\frac{n-4}{n}\frac{4b^2 n(n+2)(n-6)}
                                     {120\pi(n-1)(n-3)}
                                   \quad(n\ge4).
 \end{split}
$$
For $i\le n$ the following identities hold, writing $[L^j]$ for ordinary polynomial coefficients:
$$
 \begin{array}{ll}
    A_{n,0}=2P(\psi), \qquad A_{n,1}=0,\qquad
                       A_{n,2}=B_n(\psi),\\
    A_{n,3}=\sqrt2 B_n(\psi)+b_n P(\psi),\\
    [L] A_{n,4}=2\lambda_n P(\psi),\qquad
    [L] A_{n,6}=\lambda_n B_{n-4}(\psi)\quad(n\ge8).
 \end{array}                                                     \tag{HS.20}
$$
The real constants $b_n$ are bounded. At relative order six there is no squared log. At $n=6$ the coefficient $[L] A_{6,6}$ is zero.

Here is a check on normalization and chart dependence. Relative two uses the sine solution against the constant potential in (HS.5), with coefficient $L_0\psi/[4(n-1)]$ multiplying $\sin(n\phi)$ for the singular test and $-L_0 c/12$ multiplying $\sin(2\phi)$ for the regular one. The relative-two extra sine is forbidden by parity for the former and $y_4=0$ for the latter. This includes the singular degree zero at $n=2$. The conformal cubic change produces no new sine there or in degree four for $W$ since its coefficient is imaginary. At relative three the only source is $P_3$. Its two ray derivative ratios to the constant operator correction, with $Y$ replacing $L_0$, are $+\sqrt2$ on the first chamber ray, by L2 and the sign of $p$ (also for $n=4$ by BL2). There is no quartic boundary correction in this chart. The remaining scalar potential difference and the cubic coefficient of $J$ contribute bounded multiples of $P(\psi)$.

For the first log use LM2, including its calculation for $n=6$. It is unaffected by analytic substitution tangent to the identity since no earlier log occurs. Possible changes of earlier homogeneous choices do not alter the coefficient by the relative-two compatibility and parity. For $n=4$ the zero-degree angular operator has no kernel. In (HS.10) the derivative brings the ratio $(n-4)/n$, giving $\lambda_n$. At relative six the log term is precisely the relative-two correction for this new sine, including the regular correction of $W$. The potential $P_2$ and zero-side traces give that correction uniquely in the indicated parity as in LM2. This proves (HS.20).

For any fixed $I$ and $0\le i\le I$, $i\le n$, we have the sharper bound with constants allowed to depend on $I$
$$
  \|A_{n,i}\|\le C_I e^{C_1\Lambda}
                   (1+n)^{\lfloor i/4\rfloor}.
                                                               \tag{HS.21}
$$
At $i=4,8$ the part costing $(1+n)^{i/4}$ can be taken as a polynomial-log scalar multiplier of $P(\psi)$. More precisely,
$$
       \|A_{n,i}\|_{L^2_\theta}
            \le C_I(1+n)^{i/4}\|P(\psi)\|_2+
                    C_I e^{C_1\Lambda}(1+n)^{i/4-1}\|\psi\|_2
                           \qquad(i=4,8).                      \tag{HS.22}
$$
Use these bounds for the finite set of log coefficients as well.

For the proof it suffices to take $n>2I+2$ since the finite exceptions are absorbed into $C_I$. In the recurrence of HS3 each inverse then costs $C_I/n$ and transverse derivatives cost $C_I n$ apiece. Angular derivatives through fixed orders cost $C_I e^{C_1\Lambda}$ in total by the initial strip bound. Relative indices two and three in (HS.5) have no transverse derivatives. Thus each growth factor $n$ requires at least four units of relative order, proving (HS.21) including the endpoint derivative by (HS.17). At $i=4,8$ the maximal count requires using only shifts by four and terms with two transverse derivatives, with no angular differentiation on the test. The entire regular factor must then be its leading $c$, and the resulting contribution is scalar times $P(\psi)$. All other terms have one fewer such power of $n$. This proves (HS.22). These estimates do not ask for vanishing of a higher regular pressure logarithm.

## HS6. Separating the two phases on a complex contour

Use a real dual vector, represented at each grade by an even trigonometric pair $\psi_n$ through degree $K$, and normalize $\sum_{n=2,4,\ldots,M}\|\psi_n\|_2^2=1$. Use (HS.18) without the remainder and sum over $n$, obtaining a scalar function $B(t,\theta)$. We claim for some fixed integer $I$ and all sufficiently large $M$
$$
       \|B(e^{iv},\theta)\|_{L^2(0\le v\le 2\pi(I+4),\,d\theta)}
                                                     \ge M^{-20}.
                                                               \tag{HS.23}
$$
The contour is on the logarithmic covering. No reality or positivity on the contour is assumed.

Put $\gamma=2\sigma-1>0$. Fix $I\ge10$ so large that $\gamma I/2>50$. By (HS.19) and the log norm, omitting relative indices above $I$ costs less than $M^{-30}$ on the contour, for sufficiently small $\kappa$ and sufficiently large $M$. Indeed each $i$ costs at most a fixed power of $M$ times $(C_I M^{-\gamma/2})^i$, and the bounded number of turns costs just a constant from $e^{|\log(\delta t)|/A}$. The retained expression has the form
$$
                   \sum_{k,j} b_{k,j}(\theta)\,
                            t^{-k}(\log(\delta t))^j ,
                     \qquad 0\le j\le I+2 .
$$
If (HS.23) fails, each vector of ordinary coefficients has norm
$$
                \left(\sum_k \|b_{k,j}\|_2^2\right)^{1/2}
                                      \le M^{-19}.
                                                               \tag{HS.24}
$$
Indeed use the points $v+2\pi l$, $l=0,\ldots,I+2$, for $0\le v\le2\pi$, and interpolate the bounded-degree polynomial at the log arguments $\log\delta+iv+2\pi i l$. The inverse costs at most $C_I(1+|\log\delta|)^{I+2}$. Apply Fourier orthogonality in the remaining $v$ variable.

Use the combined $\ell^2_n L^2_\theta$ norm below, extending data by zero outside the grade list. Write $P_n=P(\psi_n)$, $B_n=B_n(\psi_n)$ when no argument is displayed. Put $E_K=e^{C_2 K}$ with $C_2$ large enough to cover the fixed angular estimates. We may take $E_K\le M^{\gamma/10}$ by the choice of $\kappa$. Constants in $O(\cdot)$ are independent of $M$. Only exponents $k\ge0$ in (HS.24) will be needed, so every term used has $i\le n$ at its own contributing grade. Thus the true regular correction to the singular test cannot affect these particular coefficients.

1. At $k=n,\ j=0$, for $n\ge2$ even, one gets
$$
                          \|P\|\le C\delta^2 E_K .
                                                               \tag{HS.25}
$$
The leading term is $2P_n$, the next $\delta^2 B_{n+2}$. The terms from $i=4,6,\ldots,I$ cost at most $C_I\delta^4 M E_K$ by (HS.21) and $\delta^2 M=M^{-\gamma}$. At $k=0$ similarly the first term is $\delta^2 B_2$. Hence $\|B_2\|\le C M^{-\gamma} E_K$.

2. For $n\ge4$ use $k=n-3,\ j=0$. Relative order one contributes zero. The order three term is $\delta^3(\sqrt2 B_n+b_n P_n)$. The higher terms start at five and are bounded in total by $C_I\delta^5 M E_K$. Thus
$$
                               \|B\|\le C M^{-\gamma} E_K .
                                                               \tag{HS.26}
$$

3. At $n\ge8$ form
$$
        \delta^{-6} b_{n-6,1}
                   -\lambda_{n-2}\delta^{-2} b_{n-2,0}.
$$
The two contributions from $P_{n-2}$ cancel. The result is
$$
      \lambda_n B_{n-4}(\psi_n)-\lambda_{n-2} B_n(\psi_n)
                                      +O(M^{-\gamma}E_K).
                                                               \tag{HS.27}
$$
For clarity, on the first line of this subtraction the next relative index is eight. After scaling its cost by (HS.22) is at most $C\delta^2(M^2\|P\|+M E_K)$. Index ten and higher even indices cost at most $C_I\delta^4 M^2 E_K$. On the second line the next relative index is four. Its cost including $\lambda_{n-2}$ is bounded by $C M\delta^2(M\|P\|+E_K)$ by (HS.22), and higher terms by $C_I\delta^4 M^2 E_K$. These are the errors stated by (HS.25). The small coefficient bound (HS.24) is more than sufficient after the two scalings.

Since $\lambda_n-\lambda_{n-2}$ stays bounded, (HS.26) and (HS.27) imply
$$
    \left\|\lambda_n \frac{2 c\cdot L_0\psi_n}
                                  {(n-5)(n-1)}\right\|
                           \le C M^{-\gamma}E_K\quad(n\ge8).
$$
Here we subtracted the same $B_n$ at the two different exponents and used the actual formula (HS.20). The ratio $\lambda_n/(n-5)$ has a positive lower bound for $n\ge8$ by $b>0$. Using (HS.26) again gives
$$
            \|(L_0 c)\cdot\psi_n\|
                           \le C M^{-\gamma}E_K\quad(n\ge8).
                                                               \tag{HS.28}
$$
Thus $\|\omega'\psi_n\|\le C M^{-\gamma} E_K$ for those indices, by $\det(c,L_0 c)=\omega'$ and the bounded entries of the cofactor matrix.

The real analytic $\omega'$ is nonzero at the simple zeros of $\omega$, so its zero set is finite of finite multiplicities. A trigonometric pair of degree $K$ has supremum norm at most $C\sqrt{1+K}$ times its $L^2$ norm by Cauchy–Schwarz. Remove intervals of total length $c/(1+K)$ about those zeros, equally divided, with $c$ small. At least half the squared mass remains, and on the remainder $|\omega'|\ge c'(1+K)^{-C'}$. It follows from (HS.28) that the total squared input mass for $n\ge8$ tends to zero.

4. At $n=2,4,6$ write
$$
                   \psi_n=c P_n/|c|^2+J_0 c\,v_n,
                          \qquad J_0(c_1,c_2)=(-c_2,c_1).
$$
The first term tends to zero in $H^2$ by (HS.25) and interpolation with the bound $C(1+K)^4$ in $H^4$. The second has
$$
       B_n(J_0 c\,v_n)
           =-\frac1{n-1}\left(\omega v_n'
                            +\frac{n+2}{6}\omega' v_n\right).
$$
For each fixed $a>1/2$ there is a bound
$$
                  \|v\|_2\le C_a\|\omega v'+a\omega'v\|_2
                                                               \tag{HS.29}
$$
for smooth periodic $v$. On $(0,\pi)$ let $f=\omega v'+a\omega'v$. Near zero integrate $(|\omega|^a v)'=|\omega|^a f/\omega$ from zero. Thus the modulus of $v(x)$ there is bounded by $C\int_0^1 t^{a-1}|f(tx)|\,dt$. Minkowski's inequality gives the norm bound by $\int_0^1 t^{a-3/2}dt<\infty$. The other endpoint uses the same estimate integrating backwards. The compact middle interval follows from the integrated formula or the ordinary bounded-coefficient equation there. The other half of the circle is identical. All three coefficients $(n+2)/6$ exceed $1/2$. Thus (HS.26) forces these remaining input norms to tend to zero.

This contradicts normalization and proves (HS.23). In particular this argument did not invert a first-order transport with a smooth endpoint condition on arbitrary data. The low rows here are dual estimates on a restricted test family. They are consistent with the real scalar compatibility tests of BL2 on the unrestricted range.

## HS7. Actual interpolation on a real annulus

On a fixed rectangle in $\log t$ containing a real interval about zero and the contour of (HS.23) with room, the finite expression $B(t,\theta)$ is bounded by $C^M$ on a fixed angular strip. This follows by summing (HS.19) with the fixed-contour bound for the log polynomial, using $\delta\sqrt M\to0$. It is real on the physical rectangle and even in the real angle. The real transfer in HL4, now with a fixed larger number of turns, gives on any fixed sufficiently small interval $I_0$ about $t=1$
$$
                  \|B\|_{L^2(I_0\times S^1)}\ge e^{-C_0 M}.
                                                               \tag{HS.30}
$$
For a scalar reduction in that argument choose a contour point where the $L^2_\theta$ norm is at least $c M^{-20}$. Pair the angular dependence with a unit complex $L^2$ vector attaining that norm at this point, fixed over the rectangle. The scalar estimate applies, and its real norm is bounded above by the stated full one. This proves (HS.30) without assuming control of analytical continuation by real data on an arbitrary infinite-dimensional unit ball.

Use a fixed nonnegative cutoff $\chi_1(t)$ supported in $|t-1|<1/4$ and equal to one on $I_0$. On this support approximate $B(t,\theta)$ by a real even Fourier polynomial of degree $L M$ in angle, with coefficients polynomials through degree $L M$ in $t-1$. On enlarging the original rectangle, the same $C^M$ estimate holds on $|t-1|\le1/2$ and a smaller angle strip. Taylor and Fourier truncation therefore have uniform combined error $C^M e^{-c L M}$ and coefficient Euclidean norm at most $C^{(1+L)M}$. Take $L$ fixed sufficiently large. Calling this polynomial $Q$, pair the dual density (HS.10) with the real speed $\chi_1 Q$. The contribution of the finite expression (HS.18) is at least
$$
                 \int\chi_1 |B|^2\,dt\,d\theta
                                     -C^M e^{-c L M}.
$$
The true omitted remainder costs at most $C^M e^{-c' M\log M}$ by (HS.19) and the supremum bound for $Q$ on the support. Thus the actual transpose on the indicated finite coefficient space has lower singular bound $e^{-C_3 M}$, including the cost of the norm of $Q$. Finite-dimensional singular value decomposition now gives the right inverse. Each fixed derivative of the cutoff basis costs at most a fixed polynomial in $M$ times a constant depending on its order, with a fixed exponential allowance independent of derivative order. This proves (HS.4). The retuning coefficients and retuned physical directions obey the same kind of bounds by the real spectral matrix formula. All operations were on the chamber while keeping the physical exterior plane experiment fixed.

## HS8. The scale and the remaining questions

For example any unscaled derivative targets supported at $M-6<n\le M$ with size at most $C_4^M M^{M/2}$ on this angular test family cost, in any fixed physical graph order,
$$
                C_a M^{C_a}(C_5 M^{1/2-\sigma})^M .
$$
These costs are summable over $M$ for the fixed background. This consequence follows from (HS.3)–(HS.4) including all real lower responses for the prescribed Green tests. The target growth is of the size permitted by FM for individual accessible regular trace coefficients on a fixed signed box, though FM alone does not supply such a bound for a sequence of nonlinear errors in these Green coordinates.

The theorem permits angular bandwidth increasing logarithmically in grade. It does **not** give an angularly unrestricted inverse, nor a path of genuine rooms whose nonlinear errors obey the indicated bounds. In particular the test in (HS.2) includes functionals of lower angular coefficients, possibly outside the measured Fourier range. Fixed spectral and analytic constants in the proof need not persist as a sequence of directions is integrated. A sequence of smooth buried motions avoiding the vertex at their respective finite steps can lose the original signed analytic radius. The estimates do not show that the analytic neighborhoods in FR survive or that all lower angular readings are restored. Thus the full pressure on the open face and a legal limiting matched room remain unresolved.
