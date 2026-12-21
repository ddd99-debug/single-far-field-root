# A phase-level term beyond the rank test in the buried shape Hessian

## HW1. Local wall and notation

This calculation is for the actual mirror room $Q$ at wave number one. Use the fixed local impedance $i\,\mathrm{Id}$ on $\Sigma$ and a compactly supported Dirichlet datum $f$ in a smooth open patch of $I$ at positive distance from $\bar\Sigma$. Write $w_f$ for the Helmholtz solution with that datum on $I$, zero elsewhere on $I$ and homogeneous Robin condition on $\Sigma$. The inverse with zero data on $I$ is bounded by the variational proof of (R1), irrespective of the whole Dirichlet spectrum. Set $\Lambda f=\partial_\nu w_f|_I$ with $\nu$ out of the room. Write $L=(\Lambda+\overline\Lambda)/2$ where $\overline\Lambda f=\overline{\Lambda\bar f}$. Green's identity gives transpose symmetry of $\Lambda$. Hence $L$ is real symmetric and
$$
   \mathcal E(f)=\Re\int_I \bar f\Lambda f
       =\int_I\bar f Lf=\int_Q(|\nabla w_f|^2-|w_f|^2).          \tag{HW.1}
$$
Complex conjugation of the datum leaves this energy unchanged. In estimates only the output on fixed compact patches is needed. The usual local Dirichlet estimates give $\|Lf\|_{L^2(\text{patch})}\le C\|f\|_{C^2}$ for the supported inputs. Indeed extend $f$ smoothly along a short normal collar, cut off and use the bounded variational inverse and local $H^2$ estimate away from the edge.

Use real smooth amplitude $\chi$ compactly supported in the patch and a real smooth phase $\phi$ with $g=|\nabla_I\phi|>0$ there. Use the following orthonormal frame on $I$,
$$
         e_1=\nabla_I\phi/g,\qquad e_2\ \text{tangent to the level}.
$$
Write $\mathbf n=-\nu$ for the inward normal and $S=D\mathbf n$ on tangent vectors, with matrix entries
$$
                     \begin{pmatrix}s&w\\w&v\end{pmatrix}
$$
in this frame. Let $\kappa_c$ be the ordinary space curvature of a level curve of $\phi$ and $l$ its arclength. We prove
$$
 \begin{split}
 \mathcal E(\chi e^{iN\phi})&=
             N E_{-1}(\phi)+E_0(\phi)+N^{-1}E_1(\phi)
                  +N^{-2}E_2(\phi)+N^{-3}E_3(\phi)+O(N^{-4}),\\
 E_{-1}(\phi)&=\int_I g\chi^2,\qquad
 E_0(\phi)=\frac12\int_I v\chi^2,\\
 E_1(\phi)&=\frac12\int d\phi\int_{\{\phi=\mathrm{const}\}}
       \left(\left|\partial_l(\chi/g)\right|^2+
               \left(w^2-\kappa_c^2/4-1\right)(\chi/g)^2\right)\,dl .
                                                                    \tag{HW.2}
 \end{split}
$$
The outer integral in $E_1$ is over level values. The higher coefficients need only be smooth local expressions with bounded fixed derivatives under the bounds given below. The mixed normal curvature $w$ and the last negative unit term will both matter.

All finite expansion and error estimates below hold uniformly under fixed sufficiently high **finite** derivative bounds on the wall charts and data, a positive gradient margin, fixed patch and collar margins and a uniform bound on the Robin inverse. The estimates hold as the phase and amplitudes vary under those bounds. They can also be differentiated once in a uniformly smooth finite parameter on taking a few extra expansion orders first. No assumption on uniform analytic geometry is needed.

## HW2. Boundary layer expansion

Use coordinates $(y,r)$ with $y\in I$ and $r\ge0$ inward normal distance. Put $t=Nr$. The Jacobian $J(r)=\det(1+rS)$ and tangential density matrix $G(r)=J(r)(1+rS)^{-2}$ have expansions
$$
 \begin{split}
   J&=1+Hr+Kr^2,\qquad H=s+v,\quad K=sv-w^2,\\
   G&=1+r(H\,1-2S)+r^2(K\,1-2HS+3S^2)+O(r^3).
 \end{split}                                                       \tag{HW.3}
$$
The tangential gradients and area below are for the base surface. We justify using a cutoff expansion
$$
        w_f\simeq e^{iN\phi(y)}
          \sum_{j=0}^{J_0} N^{-j} U_j(y,t),\qquad
        U_0=\chi e^{-gt},\qquad U_j(y,0)=0\quad(j\ge1),            \tag{HW.4}
$$
where every coefficient is $e^{-gt}$ times a polynomial in $t$ supported over the same patch. Indeed the equation in these coordinates is
$$
      -\partial_r(J\partial_r w_f)
                 -\operatorname{div}_I(G\nabla_I w_f)-Jw_f=0.
$$
After removing the exponential and dividing by $N^2$, the leading operator is $D=-\partial_t^2+g^2$. Taylor expand the coefficients in $r=t/N$. Each next equation has $D U_j$ equal to a known polynomial times $e^{-gt}$. It is solved uniquely with zero value at $t=0$ in this class by the polynomial equation $-P''+2gP'=F$. Thus all calculated terms depend smoothly on finitely many derivatives of the data and metric.

Multiplying by a fixed normal cutoff equal to one near zero costs exponentially small errors on its derivative support. Away from the cutoff derivatives the strong residual before division by $N^2$ is bounded by $C N^{1-J_0}(1+t)^A e^{-c t}$ for some finite $A$, using Taylor's formula in (HW.3) to the needed further orders. These estimates hold also with fixed spatial derivatives at the cost of fixed powers of $N$, and one finite parameter derivative of the original unmodulated expressions costs at most one extra power of $N$ if the phase varies. Taking $J_0$ sufficiently large makes the error between the approximate and true fields smaller than any requested fixed inverse power in $H^1$ by the homogeneous Robin inverse. Local $H^2$ and higher fixed estimates give the same conclusion on the compact patch and for the conormal there, using additional orders. The proof also applies to the conjugate operator with impedance $-i\,\mathrm{Id}$, with exactly the same local expansion. The finite estimates follow directly from this construction. In particular a differentiated expansion for a phase $\phi+\eta/N$ with a parameter-dependent $\eta$ has the same remainder after retaining one or more extra terms and then discarding the unnecessary ones.

For the energy, after removing the exponential use in the collar the integral in $dt\,dS_y$ of
$$
 N J |U_t|^2
  +N\,G\big(i\nabla\phi\, U+N^{-1}\nabla U,
                        \overline{i\nabla\phi\, U+N^{-1}\nabla U}\big)
  -N^{-1}J|U|^2,\qquad U=\sum_j N^{-j} U_j .
$$
All coefficient integrals may be extended to $0\le t<\infty$ by exponential decay. The justified energy expansion follows by substitution. We next compute its first three coefficients.

## HW3. Calculation through inverse first order

With the overall $N$ removed the first quadratic form is
$$
       F_0(U)=\int (|U_t|^2+g^2|U|^2).
$$
Its derivative at $U_0$ on zero-trace variations is zero. The coefficient of $N^{-1}$ in the form is
$$
 F_1(U)=\int\big( t H |U_t|^2+t g^2(v-s)|U|^2
                 +2\Im(\bar U\,\nabla\phi\cdot\nabla U)\big).
$$
Thus $F_0(U_0)=E_{-1}$ and $F_1(U_0)=E_0$ in (HW.2). For the next coefficient write $D=-\partial_t^2+g^2$ with zero boundary value. The real and imaginary linearized sources of $F_1$ at $U_0$, using the convention of dividing the first derivative by two, are
$$
 \begin{split}
   L_R&= (H g-2s g^2 t)\chi e^{-gt},\\
   L_I&= -\left(2\nabla\phi\cdot\nabla\chi+
             \Delta_I\phi\,\chi-2t\nabla\phi\cdot\nabla g\,\chi\right)e^{-gt}.
 \end{split}
$$
The first is obtained by integrating the $t$ derivative in $F_1$ by parts. For an imaginary perturbation $iV$ the cross term gives $2\int(U_0\nabla\phi\cdot\nabla V-V\nabla\phi\cdot\nabla U_0)$, giving the second source. The equation for $U_1$ is $D U_1=-L_R-iL_I$ by the same local expansion of the real Helmholtz equation. The net contribution involving $U_1$ to $E_1$ is therefore
$$
                  -\int\left(L_R D^{-1}L_R+L_I D^{-1}L_I\right).
$$
No $U_2$ term survives since its trace is zero. For $L=(B+Ct)e^{-gt}$ one obtains
$$
 \begin{split}
 D^{-1}L&=e^{-gt}\left[
        \left(\frac{B}{2g}+\frac{C}{4g^2}\right)t+\frac{C}{4g}t^2\right],\\
 \int_0^\infty L D^{-1}L\,dt
     &=\frac{B^2}{8g^3}+\frac{BC}{4g^4}+\frac{5C^2}{32g^5}.
 \end{split}                                                       \tag{HW.5}
$$
The direct term at the next order, from (HW.3) evaluated at $U_0$, is
$$
 \int\left[ t^2g^2(s^2+w^2)\chi^2 e^{-2gt}
                            +|\nabla U_0|^2-|U_0|^2\right] .
$$
In fact the $11$ entry of the quadratic tangential coefficient is $s^2-sv+2w^2$, and adding the normal $K$ gives the displayed coefficient. The curvature contribution after subtracting the $L_R$ cost in (HW.5) is $(2sv-v^2+2w^2)\chi^2/(8g)$ under $dS_y$.

For the rest write $\chi_j=e_j\chi$, $b_j=e_j\log g$ and $c=\operatorname{div}_I e_1$. The direct tangential term, after multiplying its density by $2g$, is
$$
      \chi_1^2+\chi_2^2-(b_1\chi_1+b_2\chi_2)\chi
                               +(b_1^2+b_2^2)\chi^2/2 .
$$
The $L_I$ cost in the same normalization is
$$
         \frac14\left[(2\chi_1+(c-b_1)\chi)^2+b_1^2\chi^2\right].
$$
Subtracting and integrating the term $-c\chi_1\chi$ by parts in measure $dS_y/g$ gives the full expression
$$
 E_1=\frac12\int_I\frac{dS_y}{g}
 \left[\chi_2^2-b_2\chi_2\chi+
   \left(\frac{b_2^2}{2}+\frac{e_1 c}{2}+\frac{c^2}{4}
         +\frac{2sv-v^2+2w^2}{4}-1\right)\chi^2\right].           \tag{HW.6}
$$
For this integration the divergence of $e_1$ in the indicated measure is $c-b_1$.

Use the tangential Levi-Civita connection. Symmetry of the Hessian of $\phi$ gives $\nabla_{e_1} e_1=b_2 e_2$ and by the definition of $c$, $\nabla_{e_2}e_1=c e_2$. The Gauss equation reads
$$
                      e_1 c-e_2 b_2+b_2^2+c^2=-K .
$$
This follows also by computing the $e_2$ component of $R(e_1,e_2)e_1$ from these connection coefficients. In measure $dS_y/g$ the divergence of $e_2$ is $-2b_2$. Substitute the Gauss equation into (HW.6) and integrate $e_2 b_2$ by parts. The result is
$$
       E_1=\frac12\int_I \frac{dS_y}{g}
                \left[(\chi_2-b_2\chi)^2
                     +(w^2-(c^2+v^2)/4-1)\chi^2\right].
$$
Since $\kappa_c^2=c^2+v^2$ and $\chi_2-b_2\chi=g\partial_l(\chi/g)$, the coarea formula gives exactly (HW.2).

## HW4. The cross term and its two possible negative orders

Suppose on the patch $P=p(\cos\theta,\sin\theta)$ is a real two-vector with $p>0$ and $\theta$ a smooth real phase. Write $J$ for the positive quarter turn of pairs in this part and let $a$ be a real smooth scalar. For the real carrier
$$
              h_N=\chi\cos(N\phi)/p
$$
consider the cross term
$$
         \mathcal B(h_N)=\int_I (a J P h_N)\cdot L(P h_N).
$$
Here $L$ acts on each component. For $D^j E_l$ denoting variation in the scalar phase $\phi$ in (HW.2), with $\chi$ kept fixed, one has
$$
 \begin{split}
     4\mathcal B(h_N)
       ={}&N^{-1}D^2 E_{-1}[\theta,a]+N^{-2}D^2 E_0[\theta,a]\\
          &+N^{-3}\left(D^2 E_1[\theta,a]
                     +\tfrac16 D^4 E_{-1}[\theta,\theta,\theta,a]\right)
                                    +O(N^{-4}).                    \tag{HW.7}
 \end{split}
$$
Indeed twice $\mathcal B$ is the derivative at $\delta=0$ of the sum of energies for the two real inputs
$$
              \chi\cos(N\phi)
             \big(\cos(\theta+\delta a),\,\sin(\theta+\delta a)\big).
$$
This sum equals the energy of $\chi\cos(N\phi)e^{i(\theta+\delta a)}$ because $L$ is real symmetric. Expand the cosine. The cross terms between opposite oscillations are smaller than any prescribed fixed inverse power by (HW.4) and integration by parts against $2N\phi$, also after one $\delta$ derivative. Hence the sum is one fourth the sum of the energies in (HW.2) for the two phases $\phi\pm(\theta+\delta a)/N$ up to these errors, using conjugation invariance. Taylor expansion in the phase shifts now proves (HW.7). This derivation retains the subprincipal term even where the leading test degenerates.

The first derivative test from the cross term is
$$
            D^2 E_{-1}[\theta,a]
                 =\int_I\frac{\chi^2}{g}(e_2\theta)(e_2 a).         \tag{HW.8}
$$
If at a point some unit tangent $w_0$ gives $(w_0\theta)(w_0a)<0$, choose $\phi$ with gradient perpendicular to that vector at the point and take $\chi$ supported in a small neighborhood. This gives a strictly negative coefficient at order $N^{-1}$, stable under small perturbations in finite smooth norms.

We give a test for the other case. Suppose $\nabla_I\theta\ne0$ on a coordinate rectangle with one coordinate $\theta$, the other following the level arcs. Assume that on every level in an open subinterval there is a real function $y$ compactly supported in its interior with
$$
           \int_{\{\theta=\mathrm{const}\}}\!
                    \left(|\partial_l y|^2+
                       (w^2-\kappa_c^2/4-1)y^2\right)\,dl<0 .       \tag{HW.9}
$$
The quantities $w,\kappa_c$ in this test belong to the $\theta$ levels. One sufficient condition is a subarc of length $L$ with $L>\pi$ and $\sup |w|^2<1-\pi^2/L^2$ there. Use the first Dirichlet sine and approximate it by smooth compactly supported tests in the first Sobolev norm. The condition is stable with strict margins. If $(w_0\theta)(w_0a)\ge0$ for every tangent at every point of this rectangle, then $da$ is a nonnegative multiple of $d\theta$ at every point. This follows by varying a tangent with fixed nonzero $d\theta$ component and arbitrary component in the kernel. Consequently $a=A(\theta)$ on the rectangle and $A'\ge0$.

Suppose $A$ is nonconstant on the indicated subinterval. Pick $\theta_0$ in it with $A'(\theta_0)>0$, and put
$$
           \lambda=\frac1{A'(\theta_0)},\qquad
                              \phi=\theta+\lambda a .             \tag{HW.10}
$$
For the moment $a=A(\theta)$. On the patch of interest $\phi=B(\theta)$ with $B'=1+\lambda A'>0$. The $N^{-1},N^{-2}$ and fourth-variation terms in (HW.7) vanish there. Indeed the level curves and frame of $\phi$ are unchanged for the indicated phase variations and $E_{-1}$ is affine in $B'$. For $E_1$, (HW.2) gives
$$
 E_1(B(\theta))=\frac12\int\frac{d\theta}{B'(\theta)}
           \int_{\{\theta=\mathrm{const}\}}\!
              \left(|\partial_l y|^2+(w^2-\kappa_c^2/4-1)y^2\right)\,dl ,
                   \qquad y=\chi/|\nabla_I\theta|.
$$
Here $B'$ is constant along each of these level arcs. Differentiating twice in the directions $\theta,a=A(\theta)$ yields
$$
 D^2 E_1[\theta,a]=\int\frac{A'(\theta)\,d\theta}{B'(\theta)^3}
           \int_{\{\theta=\mathrm{const}\}}\!
              \left(|\partial_l y|^2+(w^2-\kappa_c^2/4-1)y^2\right)\,dl .
                                                                    \tag{HW.11}
$$
Choose a test from (HW.9) at $\theta_0$, extend it smoothly in the rectangle, and multiply by a cutoff in a small interval of $\theta$. This gives a strictly negative coefficient of order $N^{-3}$.

## HW5. Stability at the degenerate test

For subsequent application the above rank-one relation is known only in a limit. The order $N^{-2}$ term, if left untreated, could overwhelm (HW.11). We show why the specific tilt (HW.10) prevents this loss.

Consider nearby data in a common chart. Use the same number $\lambda$ from the limiting $\theta_0$ and use $\phi=\theta+\lambda a$ with the **current** $\theta,a$. Keep the amplitude $\chi$ computed in HW4 at the limit, in common chart coordinates. All necessary estimates use finite smooth norms. The first two derivatives in (HW.7) obey
$$
 \begin{split}
    D^2 E_{-1}[\theta,a]&=-\lambda\int_I\chi^2(e_2 a)^2/g,\\
    |D^2 E_0[\theta,a]|&\le C\int_I\chi^2
              \left((e_2 a)^2+
                      |e_1\theta-\lambda e_1 a|\,|e_2 a|\right).  \tag{HW.12}
 \end{split}
$$
Indeed $e_2\theta=-\lambda e_2 a$ identically. For the second line the frame rotates by an angle whose first variation under a phase change $u$ is $e_2u/g$. Its mixed second variation under $\theta,a$ is
$$
             -\frac{(e_1\theta)(e_2a)+(e_1 a)(e_2\theta)}{g^2}.
$$
This follows by differentiating the two-coordinate argument of the gradient. Differentiating $\langle S e_2,e_2\rangle$ in this angle gives (HW.12). The constants are bounded on a fixed smaller patch where $g$ stays positive.

At the limit $e_1\theta-\lambda e_1a=0$ on the entire chosen central level. Restrict the $\theta$ support so that its absolute value is at most $\varepsilon$ there and throughout that support, also for close data with a small extra margin. In doing this the strict negativity in (HW.11) can be kept at least a fixed multiple of $\int\chi^2$. Indeed take the same transported transverse test in a fixed small rectangle and vary only the level-value cutoff. The strict margin on each level before multiplying by that cutoff is uniform on a smaller interval. No derivative of this cutoff occurs along the levels. The fourth-variation term is zero at the limit and all terms at order $N^{-3}$ are continuous in fixed finite norms after this choice of cutoff.

Using (HW.12), absorb the quadratic error of order $N^{-2}$ by the negative first term for large $N$. Absorb the mixed error by that term and $C'\varepsilon^2 N^{-3}\int\chi^2$ by completing the square. Choose $\varepsilon$ small relative to the strict margin, then fix the cutoff and neighborhood. Equations (HW.7) and (HW.11) now give
$$
                        \mathcal B(h_N)\le -c N^{-3}              \tag{HW.13}
$$
uniformly in that neighborhood for large $N$. No convergence rate of the approximate $a$ toward a function of $\theta$ is required. In the nondegenerate case of (HW.8) a fixed phase and amplitude give the stronger negative order $N^{-1}$ in a neighborhood.

One may use either conclusion on an entire real subspace of carriers. For instance take
$$
         N_i=N+i\lfloor N^{1/2}\rfloor,\qquad
                        1\le i\le N^{1/3}
$$
with one common $\phi,\chi,p$. The off-diagonal entries of the polarized form for $h_{N_i},h_{N_j}$ are $O(N^{-6})$ for $i\ne j$. To check this use (HW.4) for $L$ on each modulated amplitude through a remainder of order $O(N^{-8})$ on the patch. The displayed coefficients have size at most $C N$ with fixed derivatives after removing the exponential. Every cross integral has phase $(\pm N_i\pm N_j)\phi$ with absolute coefficient at least $c N^{1/2}$. Repeated integration by parts, for instance twenty times, gives the bound. Coefficient derivatives and the local remainders require only finitely many smooth bounds. Thus the symmetric matrix has a negative bound $-c' N^{-3}$ on each real coefficient vector of Euclidean norm one, by summing the off-diagonal bounds. The same construction without the negative test gives no sign conclusion.

The cross term just estimated is only one part of the physical Hessian. In particular the term from the dissipative face is not included in (HW.13). The separate payment of that term is required before taking a true step.
