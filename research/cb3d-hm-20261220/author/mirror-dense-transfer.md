# Actual field near the marked point and the moving endpoint equation

HM author proof for mirror-dense-body.md. Here the reference circle is not the central real section of the wall. A uniform initial rectangle in the complex normal variable, including a small negative part, is needed. We also use a shrinking angular width much **larger** than the length of the continuation path. We give the details.

## 1. Initial analytic rectangle for the actual solution

Retain the notation of (D2)–(D11). In the cylindrical coordinates of the tangent ball let $u=\sqrt h\,U_T$, with the two real components continued separately. The full Helmholtz equation is
$$
      u_{nn}+u_{zz}+\mathcal P(n)u=0,\qquad
          \mathcal P(n)=k^2+h^{-2}\left(\partial_\phi^2+\frac1{4R^2}\right),
       \qquad h=1+n/R .                                               \tag{D12}
$$
This follows by conjugating the normal divergence $h^{-1}\partial_n(h\partial_n)$ with $\sqrt h$ and retaining the angular term $h^{-2}\partial_\phi^2$. The actual field is represented also in the chart $r=n-F_T(z,\phi)$, with fluid $r>0$. The following initial functions have a joint holomorphic continuation:
$$
    u_0(n,\phi)=u(n,0,\phi),\qquad
        g_0(n,\phi)=\tfrac12(u_n+i u_z)(n,0,\phi),
$$
$$
  n\in\mathcal D_T=\{-cT<\Re n<2T,\quad|\Im n|<cT\},\qquad
                              |\phi|<c\ell,\quad \ell=T^{2/3} .        \tag{D13}
$$
The positive constant $c$ is uniform for small $T$. The functions are bounded there with bounds allowed to depend on $T$. Near $n=z=0$ the actual $u$ itself extends for $|n|,|z|<cT,\ |\phi|<c\ell$ after shrinking $c$.

We justify this from the true exterior problem. In a fixed small real chart of $(r,z,\phi)$ use the tangential translations
$$
    r'=r,\qquad z'=z+\lambda_1\zeta,\qquad
            \phi'=\phi+\lambda_2\zeta
$$
where $\zeta=\zeta(r,z,\phi)$ is a smooth cutoff supported strictly within the chart and equal to one in a smaller fixed chart. This preserves the wall and is identity elsewhere. For real small parameters it is a diffeomorphism. Pull back the weak problem for the total field truncated on a fixed enclosing sphere with the exact outgoing operator. The unperturbed inverses on $H^1$ with zero obstacle trace are uniformly bounded. Indeed at each fixed obstacle the sphere multipliers $k h_l^{(1)\prime}(kR_s)/h_l^{(1)}(kR_s)=-(l+1)/R_s+O(1)$ at fixed sphere radius $R_s$ give a compact perturbation of the coercive form with positive mass and positive boundary multiplier $(l+1)/R_s$. The kernel vanishes by radiation uniqueness. The changes (D4) bring the forms on the nearby exteriors back to the original one in operator norm, proving the uniform bound.

For complex $|\lambda_1|<c_0 T,\ |\lambda_2|<c_0\ell$ the pulled-back form depends holomorphically on the parameters by (D7). Its coefficients use the analytic metric at the translated coordinates and the Jacobian with cutoff evaluated at the original point. The complex dependence is defined by the real formulas, not by conjugating parameters. The forms are uniformly bounded there for a fixed small $c_0$, including first spatial derivatives of the coordinate changes wherever needed. Thus on a smaller fixed fraction of this bidisk they differ from the unperturbed form in operator norm by a uniformly small amount by Cauchy estimates. The data on the sphere do not change. The inverse is holomorphic there by the Neumann series. Consequently the translated solution is analytic in the parameters in $H^1$. The same is true for $u$, since the translated $\sqrt h$ poses no loss. On the smaller chart where translation is exact this bounds tangential derivatives by
$$
 \|\partial_z^j\partial_\phi^l u\|_{H^1}
                   \le C_T j!\,l!\,(C/T)^j(C/\ell)^l                \tag{D14}
$$
in flattened coordinates. We use $C_T$ for bounds allowed to depend on $T$, and $C$ or other fixed constants for bounds independent of small $T$.

To convert (D14) into an initial normal radius, scale
$$
                          r=T\xi,\qquad z=T t,\qquad \phi=\ell v .
$$
On fixed-size charts about $0\le\xi\le3,\ t=v=0$, the scaled equation solves for the second $\xi$ derivative as
$$
              \partial_\xi^2 u=
            \sum_{j\le1,\ j+|\alpha|\le2}
                    a_{j\alpha}\partial_\xi^j\partial_{t,v}^\alpha u .     \tag{D15}
$$
All coefficients are analytic and uniformly bounded in a fixed complex neighborhood of these points. To check this substitute $\partial_n=T^{-1}\partial_\xi$, $\partial_z=T^{-1}(\partial_t-(F_T)_z\partial_\xi)$ and $\partial_\phi=\ell^{-1}\partial_v-T^{-1}(F_T)_\phi\partial_\xi$ in (D12) before expanding. In $T^2$ times the equation the coefficient of $\partial_\xi^2$ is $1+(F_T)_z^2+h^{-2}(F_T)_\phi^2$, close to one here by (D5)–(D7), and $T/\ell$ is bounded. The first derivatives of $F_T$ have uniform analytic bounds in the scaled tangential coordinates and so do their first scaled derivatives on a smaller neighborhood.


In scaled coordinates (D14) gives $H^1$ estimates $C_T L^{|\beta|}|\beta|!$ for every tangential derivative of order $\beta$, with a fixed $L$. Equation (D15) gives estimates of the same type in $L^2$ for the derivatives of $\partial_\xi^2 u$, increasing $L$. This follows by the product rule and analytic coefficient bounds, with at most two extra tangential differentiations. Taking the $L^2$ trace in the $\xi$ direction by the one-dimensional $H^1$ estimate, then tangential Sobolev embedding using a fixed number of further derivatives, gives
$$
 |\partial_\xi^j\partial_{t,v}^\beta u(\xi_0,0,0)|
                   \le C_T L_1^{|\beta|}|\beta|!,\qquad
                      j=0,1,\quad 0\le\xi_0\le3 .
$$
These bounds hold also for $(t,v)$ in a smaller real rectangle, so the tangential data are analytic. The same estimates apply at the wall by one-sided regularity.

For clarity, a direct recursion gives the needed uniform normal radius without an assumption on the size of the field. The coefficient derivatives of total order $p$ in (D15) are bounded by $C L_2^p p!$ at these points. By induction in $j$ using (D15),
$$
 |\partial_\xi^j\partial_{t,v}^\beta u(\xi_0,0,0)|
         \le C_T A^{j+|\beta|} B^j (j+|\beta|)!
$$
with fixed large $A,B$. For the induction step at total order $N=j+|\beta|$, $j\ge2$, differentiate the right side $N-2$ times. A term with $p$ derivatives on the coefficient uses at most $N-p$ derivatives on the solution with at most $j-1$ normal ones. For each coefficient the sum of product-rule binomial factors at $p$ is $\binom{N-2}{p}$. After division by the claimed bound the total is at most a fixed constant times
$$
                     B^{-1}\sum_{p=0}^{N-2}
                            (L_2/A)^p\binom{N-2}{p}p!(N-p)!/N! .
$$
Take $A$ large relative to $L_1,L_2$, then $B$ large. This proves the induction. Taylor summation gives an analytic solution on a fixed-size scaled polydisk about each point. It has the same analytic Cauchy data as the true field on the real slice $\xi=\xi_0$, so it agrees on the physical side by zero Cauchy uniqueness, for example by zero extension and interior uniqueness in physical variables. The germs agree on overlaps by this identity.

Finally $F_T(0,\phi)=O(\ell^2)=o(T)$ for $|\phi|\le c\ell$ by (D5)–(D7). The same holds for $|z|<cT$. Transforming back and shrinking constants gives (D13) and the claimed initial germ for $u$. It is unnecessary for this germ alone to reach the complex endpoint $q=T$.

## 2. Continuing the actual derivative

Use $s=n-i z,\ t=n+i z=-q$, so (D12) reads $4u_{st}+\mathcal P((s+t)/2)u=0$. Define
$$
 \begin{aligned}
 H_+(s,t)&=g_0(s)+\tfrac14\int_t^s\mathcal P((s+b)/2)
              \left(u_0(b)+\int_b^s H_+(a,b)\,da\right)db,\\
 H(s,q)&=H_+(s,0)+\tfrac14\int_0^q\mathcal P((s-b)/2)
                          \left(\int_{m(b,\phi)}^s H(a,b)\,da\right)db,\\
                 \mathsf P(q,\phi)&=H(m(q,\phi),q,\phi).
 \end{aligned}                                                       \tag{D16}
$$
Angular dependence is implicit. All angular derivatives act on the **whole** parenthesis, including the lower endpoint. The variable $s$ stays fixed until this action is complete. For the first equation use ordered integrals along the segment from $0$ to $s$ in the convex rectangle $\mathcal D_T$ of (D13). For the second use real $0\le q\le T$ and $s\in\mathcal D_T$. Every endpoint lies in this rectangle by (D10) since $\ell^2=o(T)$.

Near the origin the equations give the actual $u_s$. The first follows by integrating the PDE from $t=s$ along $t$, with $u(s,b)=u_0(b)+\int_b^s u_s(a,b)\,da$. The second integrates from $t=0$, using $u(s,-b)=\int_{m(b,\phi)}^s u_s(a,-b)\,da$ by the initial analytic Dirichlet germ. In particular $m(0,\phi)$ need not be zero. It and the nearby wall germ are inside the initial rectangle by (D10) and §1. The zero Dirichlet identity there holds by complexifying (D6) from real $z,\phi$ where it is physical. This is the only place requiring evaluation of the physical germ on both sides of the reference circle.


Here is the convergence argument. In the angular disk allow a total radius loss $\Delta$ equal to a fixed small multiple of $\ell$. For $N$ successive angular operators use Cauchy formulas of radii $\Delta/N$ for the derivatives of orders at most two. This costs at most $(C N^2/\Delta^2)^N$ including all coefficients. For $H_+$ include the term involving $u_0$ in its source, allowing a separate fixed fraction of the disk for that one differentiation. Each iteration of the double integral adds two ordered variables, so the $N$th volume is at most $(C T)^{2N}/(2N)!$. This gives convergence with a geometric bound because $T/\ell\to0$. The holomorphic source $H_+(s,0)$ is therefore defined on the entire rectangle with a smaller disk of angles.

For the second equation first apply each Cauchy formula **before** opening the moving inner integral. The successive angles $\phi_i$ change by at most $\Delta/N$ at each step. At fixed contour increments the $b_i$ are ordered from $q$ towards zero, with volume $T^N/N!$. For fixed such list let $S_i=m(b_i,\phi_i)$ and $a_0=s$. The successive inner variables $a_i$ run on the straight segments joining $a_{i-1}$ to $S_i$, ignoring orientation for absolute values. Then
$$
 \sum_{i=1}^N|a_i-a_{i-1}|
     \le |s-S_1|+\sum_{i=2}^N |S_i-S_{i-1}|
     \le C T+C\ell\,\Delta\le C' T .                                \tag{D17}
$$
The first inequality sums $|a_i-a_{i-1}|+|a_i-S_i|=|a_{i-1}-S_i|$ with the triangle inequality, and the second uses (D10) and the two variation bounds for $b_i,\phi_i$. Parametrizing each segment by length from the preceding point, these nonnegative successive lengths lie in a simplex of volume at most $(C'T)^N/N!$. All bounds are uniform in the angular contour increments, which are independent of the integration lengths. This gives the absolute double-integral bound times the stated Cauchy cost. Since $N^{2N}/(N!)^2\le e^{2N}$, the resulting series is geometric for small $T$. These estimates apply to each finite iterate, holomorphic in $s,\phi$ by the analytic endpoint integrals. The sums are continuous in real $q$, holomorphic in $s,\phi$ and solve the equations by differentiated convergence on slightly smaller disks.

The same estimates applied to the homogeneous difference prove uniqueness for solutions bounded on the wider angular disk, first on a smaller one. Use a fixed finite number of radius shrinks throughout. On a smaller initial rectangle $|s|<c' T$ and $0\le q<c'T/2$ the estimates therefore prove agreement with the actual derivative from §1. All initial endpoints are inside by (D10), and the germ can use a further fixed shrink of the angular disk. This proves that $\mathsf P$ is the continuation of the genuine derivative at the wall.

At each $0<q_0<T$, restart the second equation of (D16) at $q_0$ with the known $H(s,q_0)$, letting $q$ vary in a sufficiently small complex disk about $q_0$. The $b_i$ are ordered on the segment of length $|q-q_0|$ and the $S_i$ remain inside the rectangle by local analyticity. Their total variation in (D17) is bounded by a local constant by bounded local derivatives of $m$. For the small enough $q$ disk the same estimates give holomorphic convergence, with equality on the real interval by uniqueness. This proves real analyticity of $\mathsf P$ along the full open path. One can keep an angular disk around zero of fixed smaller fraction of $\ell$ for this assertion, using a local $q$ radius on the compact smaller angular disk at each $q_0$. This does not require iteratively shrinking the angular interval along the path, since the solution on the whole real interval was obtained first.

## 3. Analytic model and an estimate from the terminal value

Use the analytic endpoint $m_0$ instead of $m$ to start backwards from the actual terminal data:
$$
 \bar H(s,q)=H(s,T)-\tfrac14\int_q^T\mathcal P((s-b)/2)
                          \left(\int_{m_0(b,\phi)}^s\bar H(a,b)\,da\right)db,
 \qquad \mathsf P_0(q,\phi)=\bar H(m_0(q,\phi),q,\phi).                 \tag{D18}
$$
The bar denotes a model. Since $H(s,T)$ is holomorphic in the rectangle, the same local proof through $q_0=T$ with $m_0$ gives joint analyticity of the model near the terminal graph. The actual $m$ need not be analytic across $T$.

On $T-x\le q\le T$ for small $x>0$ and the whole rectangle in $s$, the backwards real equations for **either** endpoint have a further bound. The $b$ volume is $x^N/N!$, whereas (D17) still costs $(C T)^N/N!$ for the inner volume. Thus the sum of all terms beyond a bounded holomorphic source is bounded by $C_T x$ times its wider-disk norm on a smaller angular disk. This follows by the geometric series and uniqueness as above. We do not replace the $s$ diameter by $O(x)$ because the terminal graph varies in $\phi$.


Finally **every** constant nonzero complex linear combination of the two model components is nonzero as an analytic germ of $(q,\phi)$ at $(T,0)$. Suppose a combination vanished, and work in that scalar combination. The model primitive
$$
                       V(s,q)=\int_{m_0(q,\phi)}^s\bar H(a,q,\phi)\,da
$$
satisfies $V_s=\bar H$, $4V_{sq}=\mathcal P((s-q)/2)V$. On the model graph $V=V_s=0$. Its characteristic symbol on the graph covector is $-4(m_0)_q-h^{-2}(m_0)_\phi^2$, nonzero at the terminal point by (D10). Thus its full Cauchy data vanish on a noncharacteristic analytic graph, giving $V=\bar H=0$ locally by analytic Cauchy uniqueness. It follows that $H(s,T)=0$ locally in $s,\phi$ and hence throughout the connected rectangle and smaller angular disk by analytic identity. The backwards estimate for the actual endpoint with zero source now gives $H=0$ for $q$ near $T$. The actual $\mathsf P$ therefore vanishes for $0<q<T$ by analyticity in the combination under consideration.

By the initial analytic germ this implies a zero combination of real pressure components on the actual wall near $P$. Indeed the wall parameter $q=-F_T(z,\phi)-iz$ is locally invertible in $z$ near $P$ by (D2), (D5) and (D6). On the real wall
$$
               u_s=\tfrac12(1-i\,\partial_z F_T)u_n ,
$$
where $u_n$ is the actual pressure pair times a common nonzero real factor by transversality, the density factor $\sqrt h$ and the Dirichlet condition. The combination has zero Cauchy data, then vanishes on the entire connected own exterior by continuation. At infinity its leading term is $a_1\cos(kd\cdot X)+a_2\sin(kd\cdot X)$ for the constant complex coefficients. Two real sequences along $d$ and the outgoing $O(|X|^{-1})$ remainder force $a_1=a_2=0$. This contradiction proves the assertion for the true incident plane without changing direction to the local $e_3$.

