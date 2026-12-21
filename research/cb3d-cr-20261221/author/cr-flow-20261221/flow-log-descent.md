# A logarithmic threshold for indefinite continuation of the physical descent

## HL1. Result

Use the experiment of HS1 in [flow-phase-descent.md](flow-phase-descent.md) with fixed $C=i\,\mathrm{Id}$, $O,\Sigma,g$ and the same pure incident plane. Take $g\in H^1_0(\Sigma)^2$ as in [flow-log-transfer.md](flow-log-transfer.md). Write $\tau=\sqrt\Phi=\|t\|_2$ for the actual pair of Robin traces and
$$
                       m=\|t/\tau\|_{H^{-1}(\Sigma)^2}.
$$
Use a safe buried graph neighborhood with fixed sufficiently high **finite** order $M_0$ bounds and positive low-order margins. Suppose there is a regular buried phase rectangle with strict geometric margins as in HS1, now retained on the neighborhood. In fixed graph coordinates one may use the same compact patch, with coordinates $(\theta,y)$ where $\theta$ is the phase of $P=\partial_\nu\Re v$ and $y$ the second coordinate. Take nested rectangles with a common positive coordinate margin for the tests described below. We need $p=|P|$ and $|\nabla_I\theta|$ bounded below and a smooth real level test $Y(\theta,y)$ compactly supported in the interior of the $y$ interval with
$$
   \int_{\{\theta=\mathrm{const}\}}\!
        \left(|\partial_l Y|^2+
                      (w^2-\kappa_c^2/4-1)Y^2\right)\,dl\le -c_0<0
                                                                     \tag{HL.1}
$$
for all the $\theta$ in the larger fixed interval. The notation is that of (HW.9). The $y$ support is inside the smallest rectangle in that variable. These are open conditions on a smaller rectangle with a fixed test, by first extending a strict negative test at one level. The U reservoir selection of HS8 gives such patches on the individual finite members and their sufficiently small neighborhoods. There is no uniformity claimed between different members.

There is a finite number $B_*>0$ with the following property. From a sufficiently small positive starting error with the prescribed margin, there are genuine smooth buried updates with the same fixed envelope and fixed data as long as the states satisfy
$$
                           m\ge\frac{B_*}{|\log\tau|}.             \tag{HL.2}
$$
Either a true physical match is obtained at a finite step or smooth limit, or the strict reverse of (HL.2) is reached after finitely many updates. On the path up to either outcome **all** the geometric costs are summable in every fixed $C^r$ norm. The costs through the initial finite order can be made smaller than any prescribed safety margin by taking the starting threshold small enough relative to the fixed bounds. No compactness assumption on future states in all smooth orders is required. The proof includes a regularity bootstrap for the actual selected sequence.

The test (HL.2) permits normalized traces tending weakly to zero. For instance if at each positive state $\|\nabla_\Sigma t\|_2/\tau=o(|\log\tau|)$ and $t\in H^1_0$, then (HL.2) holds at all sufficiently small levels by duality. When the test fails, **every** $H^1_0$ observation of the normalized pair obeys
$$
              |\langle t/\tau,\psi\rangle|
                     <\frac{B_*}{|\log\tau|}\,\|\psi\|_{H^1}
                            \qquad (\psi\ne0).                    \tag{HL.3}
$$
In particular the $L^2$ projection onto the entire Dirichlet surface Laplacian band of square-root frequencies at most $b|\log\tau|$ has norm at most $B_*\sqrt{b^2+|\log\tau|^{-2}}$. This follows by testing against that projection itself. Thus for sufficiently small fixed $b$ a fixed fraction of the true squared trace mass must be at strictly higher frequencies. The failure alternative is not an exclusion of a physical match elsewhere.

## HL2. Contrast on nested rectangles

All constants in this proof are uniform on the indicated fixed finite neighborhood. It can be made smaller before starting. The finite smooth bounds on the real patch data are as in HS2. For any higher graph bound $M$ available on a sequence, the analogous local conormal estimates hold through $M-d_0$ derivatives with a fixed finite loss $d_0$ independent of $M$. Indeed differentiation in smooth flattened coordinates on the patch uses the differentiated divergence coefficients and nested cutoffs, with starting $H^1$ norm for $\Re v,\Im v/\tau$ uniform by the inverse. For each tangential order use difference quotients with the homogeneous boundary values, then the equation for the other normal derivatives. A fixed number of further orders gives the sup norms by Sobolev embedding and the first derivatives giving the conormal. Each order of the coefficients uses at most that many plus a fixed number of chart derivatives. The regular phase chart and its inverse use the same bounds by differentiation of smooth functions with denominators bounded away from zero, with at most an additional fixed loss. We include these losses in $d_0$. Constants at this stage can depend on $M$ and the bound at that order.

Fix a small constant $\eta>0$, to be chosen below after absolute finite exponents of the descent construction have been fixed. Let $l=\lceil 1+|\log\tau|\rceil$. In the phase rectangle take $l+1$ concentric closed rectangles $K_i$, $0\le i\le l$, with all sides increasing by comparable amounts of order $1/l$ at each step, between two fixed inner and outer rectangles. Shrink the graph neighborhood so that the image of $K_0$ always contains some fixed transported observation patch of HTF1. Put
$$
               s_i=\min_{c\in\mathbb R}
                         \|Q_0-cJP\|_{C^0(K_i)} .
$$
Since $p$ is bounded below, the minimizers exist and are uniformly bounded by the sup norm of $Q_0$ and this lower bound. The same upper bounds give $s_l\le C$. Under (HL.2) choose $B_*$ large enough so that by (HTF.1)
$$
                               s_0\ge\tau^\eta                    \tag{HL.4}
$$
for sufficiently small $\tau$. The required $B_*$ is chosen once for the whole trajectory.

Some $i<l$ then satisfies $s_{i+1}\le C' s_i$ with a uniform $C'$, since the product of all successive ratios is at most $C\tau^{-\eta}$ and $l\ge|\log\tau|$. At such a pair let $c$ minimize for $K_i$, and put
$$
            s=s_i,\qquad Z_0=(Q_0-cJP)/s .
$$
The conormal symbol $Z_0$ here is confined to this proof and is distinct from the exterior field. Then
$$
     \tau^\eta\le s\le C,\qquad
     \min_d\|Z_0-d JP\|_{C^0(K_i)}=1,\qquad
                           \|Z_0\|_{C^0(K_{i+1})}\le C.          \tag{HL.5}
$$
For the last estimate compare the two minimizers on the smaller rectangle. Their difference times $p$ there is at most $s_i+s_{i+1}$, and the upper and lower bounds on $p$ control it throughout the larger rectangle.

Choose a fixed integer $k_0$ sufficiently large for the finite derivatives of the carrier calculation HW1–HW5 and of the tests below. It depends only on the orders used in that calculation. Increase it by the fixed finite number needed in coordinate changes. Measure at the current state
$$
                        D=2+l+\|Z_0\|_{C^{k_0}(K_{i+1})}.         \tag{HL.6}
$$
The choices of the next updates will use this measured number, not an exponent computed from estimates on unknown later graphs.

## HL3. A polynomially conditioned negative carrier test

We give the quantitative statement needed from HW1–HW5. We may take $N=\lceil D^b\rceil$ with one sufficiently large fixed integer $b$. We are free to enlarge $b$ to satisfy all the finitely many lower bounds below. Constants in the bounds denoted by fixed powers of $D$ are independent of $s,\tau$ and of higher smooth bounds. All exponents below are fixed before $M_0$ and $\eta$ are chosen.

Use a rectangle $K'$ with margins comparable to $1/l$ between $K_i$ and $K_{i+1}$. If
$$
                     \sup_{K'}|P\cdot Z_0|\ge N^{-20},            \tag{HL.7}
$$
then a real bump in the reference chart of fixed height and radius $c N^{-21}$ inside $K_{i+1}$ gets the favorable first derivative of size at least $c\tau s N^{-62}$. Indeed the first derivative of the integrand before the factor $\tau s$ is bounded by $C D$, and $P\cdot JP=0$. The area and normal projection are bounded below. The second derivative bound along this direction is $C N^{42}$ by HS3. A step of size $c'\tau s N^{-104}$ gives a decrease at least $c''\tau^2s^2 N^{-166}$.

Otherwise write
$$
     Z_0=a JP+\epsilon_0 P,\qquad
     \|\epsilon_0\|_{C^0(K')}\le C N^{-20},\qquad
     \|a\|_{C^{k_0}(K')}\le C D .
$$
By (HL.5) the oscillation of $a$ on $K_i$ is bounded below by a fixed positive constant. Its absolute value is bounded above by a fixed constant. We seek a negative cross form for $a JP$ with quantitative constants. All references to $e_1,e_2$ in applying (HW.7) refer to its chosen carrier phase $\phi$.

First, if on a rectangle strictly between $K_i$ and $K'$ with both margins comparable to $1/l$ there is a unit tangent $v_0$ giving
$$
                    (v_0\theta)(v_0a)<-D^{-A},                   \tag{HL.8}
$$
choose a linear coordinate phase $\phi$ with gradient at that point perpendicular to $v_0$ and unit length there. This keeps the sign at least half as negative on a disk of radius $c D^{-A-2}$ by the first two derivative bounds. Use a fixed smooth rescaled amplitude $\chi$ of sup norm one there, nonzero on a smaller disk. Then (HW.8) gives a negative coefficient bounded above by $-c D^{-3A-4}$. All data norms and inverse gradient margins needed in (HW.7) are bounded by fixed powers of $D$ for each fixed $A$. Thus for $b$ sufficiently large after $A$ the resulting cross form is bounded above by $-c N^{-2}$.

If (HL.8) fails, resolving the lower bound on this quadratic form in the frame of $\theta$ gives
$$
          |\partial_y a|\le C D^{(1-A)/2},\qquad
                      \partial_\theta a\ge -C D^{(1-A)/2}.        \tag{HL.9}
$$
In detail write the matrix in the orthonormal gradient and level frame of $\theta$. Its off-diagonal entry is half $|\nabla\theta|$ times the level derivative of $a$, the second diagonal is zero and the first diagonal has absolute value at most $C D$. Adding $D^{-A}$ times identity gives a positive matrix, proving the first bound by its determinant and a lower bound on the derivative in the gradient direction. The coordinate derivative at fixed $y$ differs from the normalized gradient derivative by a bounded multiple of the level derivative. This proves (HL.9).

Put $A_0(\theta)=a(\theta,0)$ with $y=0$ through the nested rectangles. The uniform oscillation on $K_i$ and (HL.9) give a $\theta_0$ in its level interval where $A_0'(\theta_0)\ge c>0$, with $A_0'(\theta_0)\le C D$. The difference $a-A_0(\theta)$ is $O(D^{(1-A)/2})$ in sup norm on the rectangle where (HL.9) holds. By derivative interpolation with the $C^{k_0}$ bound it is $O(D^{2-A/4})$ through each needed order at most $k_0/2$. Here $k_0$ is taken at least twice the fixed orders needed for this comparison. The rectangles have uniform side lengths bounded above and below, so ordinary interpolation up to their own boundaries has uniform constants. For instance use the scaled finite difference estimate of HR7 with one-sided stencils there.

Use the tilt of HW5,
$$
                 \lambda=1/A_0'(\theta_0),\qquad
                         \phi=\theta+\lambda a .
$$
Then $c/D\le\lambda\le C$. For the comparison profile $A_0$ take an interval of width $c D^{-10}$ around $\theta_0$. There $|1-\lambda A_0'|\le C D^{-9}$, since its second derivative costs at most $C D$. Thus $1+\lambda A_0'$ stays bounded above and below and $A_0'$ stays positive with a fixed lower bound. Use
$$
       \chi=|\nabla\theta|\,Y(\theta,y)
                   \,\zeta(D^{10}(\theta-\theta_0))
$$
with a fixed smooth cutoff supported in that interval in the rescaled coordinate and equal to one on a smaller interval. The level test (HL.1) and (HW.11) yield a coefficient at most $-c D^{-10}$ at order $N^{-3}$ for the comparison phase $\theta+\lambda A_0$ and corresponding $a=A_0$. The fourth variation term in (HW.7) vanishes for that comparison. The absolute change in the two coefficients together at this order on replacing $A_0$ by $a$ is at most
$$
                           C D^{C_2}D^{2-A/4}.
$$
Indeed (HW.6), the definitions of the frame and the displayed phase derivatives in (HW.7) express the integrands using finitely many derivatives, products and inverse powers of the gradient length and metric density. The needed norms of the cutoff are bounded by fixed powers of $D$ determined by the fixed exponent ten. The comparison gradient length is bounded below and this persists on the segment to the actual phase by the interpolation bound. Thus $C_2$ is independent of $A$. Choose $A$ sufficiently large to make this change $o(D^{-10})$ and to retain $|e_1\theta-\lambda e_1 a|\le C D^{-9}$ on the amplitude support.

Now (HW.12) gives a first negative term at least $c D^{-1} N^{-1}\int \chi^2(e_2a)^2$ in magnitude. After absorbing the quadratic part of the $N^{-2}$ term by taking $N$ large, the remaining mixed part costs at most half the remaining first term plus $C D^{-17}N^{-3}\int\chi^2$, by completing the square. The total cross form is therefore at most $-c D^{-10}N^{-3}$ for $b$ sufficiently large, including the error in (HW.7).

We spell out the uniformity of these power choices. In both cases all derivatives for the finite boundary layer expansion HW2, integration by parts in HW5 and smoothing of the velocity are bounded by powers of $D$ after fixing $A$. The fixed carrier gradients stay bounded below and above on the supporting regions. The transport polynomials in HW2 are obtained by finitely many additions, products, differentiations and divisions by the phase gradient length. Their fixed integrals and derivative remainders are bounded by fixed powers of $D$ there, since $e^{-g t}$ decays at a uniform rate. The real PDE inverse and the fixed local Dirichlet estimates in that proof concern the geometry and have uniform constants. Thus the erroneous contribution of order $N^{-4}$ in the single-carrier expansion is bounded by $C D^{C_3} N^{-4}$ for a finite $C_3$. The off-diagonal bounds of HW5 at distinct frequencies are $C D^{C_3} N^{-6}$ after increasing $C_3$. If supports shrink one can keep a fixed ambient patch for the Dirichlet estimates and extend the coefficient products by zero where the amplitudes vanish. The lower gradient margin is needed only on a neighborhood of the supports. This proves that the one fixed integer $b$ can be chosen after all the preceding constants of degree have been specified. None of these exponents uses $\eta$ or the number of higher norms to be paid.

## HL4. Control costs at measured contrast

Use the same carrier array $N_i=N+i\lfloor\sqrt N\rfloor$, $1\le i\le\lfloor N^{1/3}\rfloor$, as in HW5. Unless the first derivative (HL.7) was used, choose the array for the appropriate case of HL3. For $b$ sufficiently large its real unit coefficient sphere has the negative upper bound $-c N^{-4}$ for the cross term with $a JP$, including off-diagonal entries. Indeed the loss $D^{-10}$ is larger than $N^{-1}$ by a power, and the off-diagonal sum is bounded by $C D^{C_3}N^{-6+1/3}$.

As in HS4 divide the desired room-normal speeds by the reference normal projection, pull them to the fixed chart and mollify there at scale $N^{-64}$. Before smoothing, the bounds at order $j\le3$ per carrier are $C D^{C_4}N^j$ for fixed $C_4$. Enlarge $b$ so this is at most $C N^{j+1}$. Thus a coefficient vector of norm one gives a reference speed $\xi_0$, with actual room-normal component $h$, satisfying
$$
        \|\xi_0\|_{C^2}+\|h\|_{C^2}\le C N^4,\qquad
                   \|\xi_0\|_{C^r}\le C_r N^{64r+2}               \tag{HL.10}
$$
for all fixed $r$ by the sup norm and the mollifier. The smoothing error in $C^2$ is $O(N^{-59})$ by the $C^3$ bound and summing absolute coefficients. The support remains in $K'$ in the case using (HL.8), by the margins, and in the other case by taking the comparison inside the fixed level-test support region and the intermediate rectangles. In particular the plan can use strict intermediate margins comparable to $1/l$ throughout. By the local $L$ estimate of HW1 the cross bound persists after smoothing. The extra $\epsilon_0 P$ in $Z_0$ contributes at most $C N^{-12}$ by (HL.10). In the physical cross term the subtracted constant $cJP$ contributes **exactly zero** since
$$
                     \int_I h JP\cdot L(hP)=0
$$
by symmetry and the constant skew matrix $J$. Thus
$$
                     \int_I h Q_0\cdot L(hP)\le -c' s N^{-4}.
$$
Likewise the geometric remainder in (HS.5) is bounded by $C\tau s N^{-12}$ because $P\cdot Q_0=sP\cdot Z_0$ on these supports.

One may increase $b$ so that $b\ge20$. Apply the cube-average selection of HS5 with the same number $\lceil10l\rceil$ of layers. Since $D\ge l$ there are enough carriers, and the fixed separating neighborhood can use the whole reference patch. We explain the size control on $N$ in this choice, including the case when it is larger than a power of $l$.

Suppose a bound of order $M$ on the graphs is known, where $M\ge M_0$ and $M_0$ is sufficiently large relative to $d_0,k_0$. Apply interpolation to $Z_0$ on $K_{i+1}$ with the fixed sup norm from (HL.5) and the $C^{M-d_0}$ bound $C_M/s$ from HS2 and HL2. The constants of interpolation are uniform on these rectangles. This gives
$$
             D\le C_M\big(2+l+s^{-k_0/(M-d_0)}\big)
                         \le C'_M\,\tau^{-2k_0\eta/M} .            \tag{HL.11}
$$
For the second estimate use $M\ge2d_0$, (HL.4), and absorb $l$ for each fixed $M,\eta$. Constants may depend on the bound at order $M$. For the initial $M_0$ the constants are fixed by the neighborhood. Choose $\eta>0$ sufficiently small to give $N\le \tau^{-1/100}$ at small $\tau$ by (HL.11) at $M_0$. In HS5 the last error is now at most $C 2^{-\lceil10l\rceil}N^4\le\tau^2$. The imposed conditions are evaluated on the actual physical profiles after smoothing, so this smallness is not subject to a further smoothing error. They make $\|\gamma w_{hP}\|_2\le\tau^2$.

The positive dissipative term is therefore negligible compared with $\tau s N^{-4}$ by (HL.4), taking also $\eta<1/4$. We have
$$
        \Phi''\le-c\tau s N^{-4},\qquad
                     \|t'\|_2\le C\tau N^4 ,
$$
from (HS.5), (HL.10) and the uniform full $Q_0$ bounds on the original chart. The sign of the real carrier combination is chosen with $\Phi'\le0$. The trace Taylor argument of HS6 now gives the error at a step size $z$ bounded by
$$
                    C\big(\tau z^3 N^{12}+z^4 N^{16}\big).
$$
Taking $z=\sqrt{\tau s}\, N^{-24}$ makes this $o(\tau s z^2 N^{-4})$, since $zN^{16}/s=\sqrt{\tau/s}\,N^{-8}$ and $z^2N^{20}/(\tau s)=N^{-28}$. We obtain a true decrease at least $c\tau^2 s^2 N^{-52}$.

Including the first derivative case in (HL.7), there are fixed exponents $p_0,p_1<\infty$ giving in both cases an actual reference increment $\xi$ with
$$
 \begin{split}
                \Phi-\Phi_{\rm new}&\ge c\tau^2 s^2 D^{-p_0},\\
                \|\xi\|_{C^r}&\le C_r\sqrt{\tau s}\,D^{p_1(r+1)}
                                  \qquad(r\ge0).                  \tag{HL.12}
 \end{split}
$$
For example after the fixed choice of $b$, one may take $p_0=170b$ and $p_1=70b$. The constants $C_r$ in the second line do not require a bound of order $r$ on the current chart. This is because the smoothed carrier speeds or fixed rescaled bumps are taken in the original reference coordinates. The powers are uniform in the chosen nested rectangles.

## HL5. Increasing the regularity bound without changing the updates

First choose all finite powers $k_0,b,p_0,p_1$ and then $M_0$ sufficiently large for the estimates above. Make $\eta$ so small that all the earlier restrictions hold and
$$
        \frac12-2\eta
          -2 k_0\eta \left(\frac{p_0}{M_0}+3p_1\right)>0 .       \tag{HL.13}
$$
This order of choice is legitimate. The successive-ratio bound in HL2 can use one fixed constant for $0<\eta\le1/4$. The only estimate needed before choosing $\eta$ is the first growth estimate in (HL.11) with its indicated exponent. Now fix $B_*$ in (HL.2) to obtain (HL.4). Fix the rule of HL2–HL4 at the actual states, using the measured $D$ and $N=\lceil D^b\rceil$. No smoothing scale is chosen using an unknown later higher regularity constant.

Suppose first that graphs satisfy the initial fixed $C^{M_0}$ bounds. In any run starting with errors in $a/2<\tau\le a$, the step count is at most
$$
             C_{M_0}a^{-2\eta-2k_0\eta p_0/M_0}
$$
by (HL.11), (HL.12), (HL.4) and telescoping. Including the last step starting there, the total movement in order $r$ is bounded by
$$
      C_{M_0,r}\,
           a^{1/2-2\eta-(2k_0\eta/M_0)(p_0+p_1(r+1))}.             \tag{HL.14}
$$
We used just $s\le C$ in the cost. The exponent is positive for $r\le2M_0$ by (HL.13). In particular one can take the initial threshold so small that the sum of the costs through $M_0$ over all dyadic ranges is below half the geometric and test margins, and the single-step bounds stay inside the remaining margin. As in HS7 this proves the uniform continuation and validity of these estimates by induction for as long as (HL.2) holds. The sum at order $2M_0$ is also finite. Since the starting graph is smooth, this gives a finite uniform bound at order $2M_0$ along the actual run. Its value need not have been prescribed in advance.

Now suppose the same run has a bound through some $M\ge M_0$. Use (HL.11) with that $M$ on the **same** chosen $Z_0,D$. It is immaterial which adjacent pair of rectangles satisfying HL2 was used at any one step. Repeating the telescoping estimate gives (HL.14) with $M$ in place of $M_0$. Its exponent is positive for $r\le2M$ by the same (HL.13), so the actual graph sequence is bounded in $C^{2M}$. Iterating this argument gives all the required sums in every fixed order. Constants at each increase may depend on already established higher bounds. The low-order validity of the steps was established before this iteration and is unchanged.

The remaining alternatives now follow as in HS7, including actual recomputation on each graph and the smooth complete-wall conclusion if the sequence reaches zero. Quantitative failure is the strict reverse of (HL.2), hence (HL.3), not merely the loss of one finite list. Neither (HL.2) on a full trajectory nor entrance below the guaranteed threshold with a suitable physical anchor has been proved. No conclusion about a general positive lower bound on $\Phi$ follows from failure of this particular trajectory test.
