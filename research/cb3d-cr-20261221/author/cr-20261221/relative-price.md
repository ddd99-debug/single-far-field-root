# Relative price at one point of the fixed rim

## RR1. A restriction on where a paid descent must act

Use PD1 with the following localized analytic assumption. The open face $\Sigma$ is connected and analytic. Use the circular chart and $y=b(\theta-\theta_0)$ about a single point of the rim. Write the graph on the positive arm as $H(z,y)$. We need
$$
  0<|z|<d,\quad \Re z>D|z|^2,\quad
  |\Re y|<d,\quad |\Im y|<c\Re z,
 \qquad H(z,y)=a_2(y)z^2+O(|z|^3) .                         \tag{RR.1}
$$
Use joint holomorphy there, with $a_2$ analytic near zero. The cubic bound in PD is an instance. We use no bounds on complex arguments of the buried arms. Consider two rooms of this **same** envelope, with buried graphs $u=H_i(-Y,y)$, $Y\ge0$, $i=1,2$ in the reflected coordinates of PD, so $a=-Y$ on the parameter line of this graph. Let $v_i$ be any real Dirichlet solution of $(\Delta+1)v_i=0$ on its room, smooth up to the respective quadrant near this point. Write $B_i$ for its conormal on $\Sigma$, normal into the exterior. Suppose
$$
                   j^\infty_{(0,0)}(B_1-B_2)=0.                \tag{RR.2}
$$
The notation means all mixed derivatives in $u,y$ on that closed face. For the **difference only**, put
$$
  h(Y,y)=H_1(-Y,y)-H_2(-Y,y),\qquad
  m(s)=\sup_{Y\ge0,\ Y+|y|\le s}|h(Y,y)|.
$$
For every integer $N\ge 1$ and a small fixed $d_0>0$ define
$$
  R_N=\sup\{0<R\le d_0:\ 
        m(s)\le e^{-N}(s/R)^N\text{ for every }0<s\le R\}.    \tag{RR.3}
$$
The smooth signed joins give infinite flatness of $h$, so $R_N>0$ and the condition holds at the supremum. These radii are nonincreasing.

**Theorem RR.** If
$$
                    \sum_{j\ge1}2^j R_{2^j}=\infty,              \tag{RR.4}
$$
then $B_1=B_2$ on the whole open face. In particular this holds when $h$ vanishes on a neighborhood of the point or when
$$
            m(s)\le C\exp[-c/(s\log(1/s))] .                    \tag{RR.5}
$$
There is no growth requirement on the two individual Taylor series of the signed walls. No angular invariance, eigenvalue multiplicity, or relation between the two spectra beyond the stipulated solutions is imposed.

Take as probe one room with two Dirichlet solutions smooth there and giving **both** actual pressure jets at the point but at least one nonzero discrepancy somewhere on the open face. Every legal matching replacement of this envelope must satisfy
$$
                    \sum_{j\ge1}2^j R_{2^j}<\infty               \tag{RR.6}
$$
relative to this probe. In particular an arbitrary sequence of physical changes confined away from that point cannot give a matching smooth limit if its total change satisfies (RR.4). Even moving arbitrarily close can fail this test. For example, in common signed height coordinates let successive increments be bounded by $C e^{-a n}$ in supremum norm, $a>0$. If for all large $n$ their supports avoid
$$
                    Y+|y|<\frac{c_0}{n\log(e+n)}                \tag{RR.7}
$$
and each earlier change is supported away from the point, a matching smooth limit is impossible. The support distances may be measured in any uniformly comparable smooth coordinates centered there. These are conditions on the endpoints and the actual heights, independent of the particular auxiliary impedance used on the way. The test applies, in particular, to a nonmatching smooth full-jet anchor. One must still prove nonmatching when using this implication.

## RR2. A frequency estimate for a flat solution with a small error

Here is the local estimate used to avoid a condition on the common background. Work on a three-dimensional unit ball. Let $A$ be real symmetric uniformly elliptic Lipschitz, $A(0)=1$ (identity). Suppose $w$ is real $C^{1,1}$, flat in value at the center to all orders, with $|w|+|\nabla w|\le K$, and
$$
     \operatorname{div}(A\nabla w)=f,\qquad
         |f(X)|\le K e^{-c_1 N}|X|^{c_1 N},\quad c_1>0 .
$$
With constants independent of $N$ for fixed bounds, one has
$$
                       \|w\|_{L^2(B_{1/2})}\le C e^{-c_2N}       \tag{RR.8}
$$
for some $c_2>0$. It is enough to prove this for large $N$.

Write $r=|X|,\ n=X/r,\ \mu=n^t A n,\ L=A X/\mu$, and
$$
 H(r)=\int_{\partial B_r}\mu w^2,\quad
 D(r)=\int_{B_r}\nabla w\cdot A\nabla w,\quad
 I(r)=\int_{\partial B_r} w\, n\cdot A\nabla w .
$$
In this argument the height $H(r)$ is unrelated to a graph. We have $\mu=1+O(r)$, $\nabla\mu=O(1)$, $L=X+O(r^2)$, $DL=1+O(r)$ almost everywhere and $n\cdot L=r$. With $b=c_1N$, put $e(r)=e^{-b}r^b$. Then for almost all $r$,
$$
 \begin{split}
 |I-D|&\le C r^3 e(r),\\
 H'&=2H/r+2 I+O(H),\\
 D'&\ge D/r-CD+
       2\int_{\partial B_r}(n\cdot A\nabla w)^2/\mu-C r^3 e(r).
 \end{split}                                                     \tag{RR.9}
$$
The first identity with its error follows by integration by parts. For the second, the difference between $A n$ and $\mu n$ is tangential, of size $O(r)$ with bounded surface divergence. Integrate its pairing with the gradient of $w^2$ by parts on the sphere. The radial derivative of $\mu$ is bounded. For the third use the divergence of
$$
       L(\nabla w\cdot A\nabla w)-2(L\cdot\nabla w) A\nabla w .
$$
The boundary integral is $rD'-2r\int(n\cdot A\nabla w)^2/\mu$. The volume integrand is $\nabla w\cdot A\nabla w+O(r)|\nabla w|^2-2(L\cdot\nabla w)f$ by cancellation of the second derivatives. These integrations are valid by Lipschitz regularity.

Let $h_0=H/r^2$, $F=rD/H$ wherever $H>0$. On intervals where
$$
                   h_0(r)\ge e^{-b/2} r^{b/2}                    \tag{RR.10}
$$
we have
$$
             |(\log h_0)'-2F/r|\le C,\qquad F'\ge-C(F+1).
                                                                    \tag{RR.11}
$$
Indeed $|I-D|/H\le C r$. The remaining surface square in $F'$ is bounded below using $\int(n\cdot A\nabla w)^2/\mu\ge I^2/H$. This leaves $2r I(I-D)/H^2$, bounded below by $-C(F+1)$. The other terms follow from (RR.9).

Suppose $h_0(r_*)>e^{-\epsilon b}$ for some $r_*\le1/2$, where $\epsilon>0$ is small. The first inequality of (RR.11) and $F\ge0$ extend (RR.10) out to radius one for large $b$ by continuity. Integrating on $[r_*,2r_*]$, using $h_0\le C$ and the lower bound $F(r)+1\ge e^{-C(r-r_*)}(F(r_*)+1)$, gives $F(r_*)\le C'(1+\epsilon b)$. On going inward from $r_*$ while (RR.10) holds, the second inequality of (RR.11) bounds $F$ above by $C''(1+\epsilon b)$. Choose $\epsilon$ so small and $b$ so large that $2F\le b/4$ there. Hence
$$
              h_0(r)\ge e^{-\epsilon b-C}(r/r_*)^{b/4}.
$$
This is strictly above the lower threshold in (RR.10). The interval therefore reaches zero, contradicting flatness. This proves (RR.8) by integrating the height.

## RR3. Comparison in a common quadrant

Use two copies of the real quadrant charts of PD2 for $Q$ at $y=0$:
$$
     u=X+H_i(-Y,y),\qquad a=-Y+H(X,y).
$$
Use $y$ as third coordinate; the weak principal matrix at the origin is the identity after constant normalization. Denote the pulled solutions by $W_i$, and the real pulled equations by $\mathcal L_i W_i=0$ in divergence form, with their mass terms. The coefficients depend smoothly on the charts and their first derivatives. Their differences and all derivatives are flat at the point. Both solutions have zero values on $X=0$ and $Y=0$. Since $H_{i,u}(0,y)=0$, the $Y$ derivatives at $Y=0$ are $-\partial_a$ in physical chart coordinates. The normal derivative is this signed derivative times a common smooth nonvanishing factor, using the zero boundary value. Thus $W=W_1-W_2$ has zero Taylor series in value and in $Y$ derivative along $Y=0$ at the point. The equation
$$
                   \mathcal L_1 W=(\mathcal L_2-\mathcal L_1)W_2
                                                                    \tag{RR.12}
$$
has flat right side there. Solving for $W_{YY}$ and differentiating inductively in $Y$ proves that every derivative of $W$ vanishes there.

Here and below a subscript $i$ on the variable coefficient operators includes their volume density. With $R=R_N$, on $Y+|y|\le s\le R/4$ the first and second derivatives of $h$ are bounded by
$$
             C \big(e^{-N}(2s/R)^N\big)^{1/2} .                  \tag{RR.13}
$$
Indeed take the fourth root of the parenthesized bound as the step size in one-sided finite differences using polynomials exact through degree three, including mixed derivatives by directional polarization. To control this step uniformly, we restrict the indices as follows. **Use only indices with $R_N\ge N^{-2}$** throughout the proof of (RR.4). Dropped dyadic indices contribute at most $\sum 2^{-j}$. For the retained indices the ratio of step to $s$ is at most $C N^2 e^{-N/4}$, tending to zero. The stencils can point toward increasing $Y$; their Taylor errors after differentiation of order at most two are controlled by the bounded fourth derivatives times the step squared or smaller. This gives (RR.13). In particular, on a ball of radius $r_0=c_* R$ in the quadrant the right side of (RR.12) is bounded by $C e^{-cN}(|(X,Y,y)|/r_0)^{cN}$ with $c>0$, reducing $c_*$ if necessary. Only the corresponding fixed derivatives of $W_2$ are needed.

For clarity, the frequency lemma is applicable to (RR.12) even at the edge. First remove the mass of $\mathcal L_1$ by dividing $W$ by a positive local real solution $v$ of $\mathcal L_1v=0$ equal to one at the center. For example take the pullback of $\cos(X_{\rm phys,1}-X_{\rm center,1})$. The new weak gradient matrix is the old one multiplied by $v^2$ and the source is multiplied by $v$. In coordinates $x_1=X,x_2=Y,x_3=y$ denote this matrix by $A$. It equals identity on the edge in these arclength coordinates. Near $x_i=0$, $i=1,2$, add to each other coordinate $x_k$ the correction
$$
    -x_i \zeta(x_i/x_{3-i})\,
          A_{ik}(x|_{x_i=0})/A_{ii}(x|_{x_i=0}),
$$
with $\zeta$ smooth, one near zero and supported on $(-1/3,1/3)$. The quotient is $O(x_{3-i})$ with bounded derivatives. The corrections have disjoint collars, are $C^{1,1}$ with zero first derivatives along the edge by differentiation, and preserve both faces. Their near-identity change eliminates the mixed normal entries on each side by conjugation with its derivative followed by division by the Jacobian determinant. The transformed matrix is Lipschitz, still identity at zero. The scalar source is changed only by a bounded Jacobian factor and change of arguments. Extend the transformed function and source oddly across the two planes and reflect both indices of the matrix. The matrix stays Lipschitz by the vanishing entries, and the equation holds by testing against the doubly odd part. The reflected solution is $C^{1,1}$ since tangential derivatives of the zero trace vanish and the normal derivative is reflected evenly. It is flat in value at the center.

Choose a sufficiently small fixed multiple of $R$ as radius, now in the new coordinates. The source after rescaling satisfies the bound of RR2 by (RR.13) and the fixed bi-Lipschitz constants, reducing the multiple to absorb all constant factors inside powers. The rescaled Lipschitz bounds and solution and gradient bounds are uniform. By (RR.8) and return to the real quadrant,
$$
         \|W_1-W_2\|_{H^1(\{|(X,Y,y)|<c_3 R\})}
                               \le C e^{-c_4 N}.                 \tag{RR.14}
$$
Here use first the $L^2$ estimate, then interpolation on a scaled quarter ball with bounded higher derivatives, or the energy inequality for (RR.12) on a smaller ball with its two homogeneous faces. Fixed powers of $R^{-1}$ are absorbed on the retained indices.

## RR4. The tangent disk of the difference

A real flat estimate on the radius alone would not suffice. We prove the needed smallness on arcs reaching the tangent boundary. Take the same small real quadrant box for both comparisons near the point. With $t>0$ small, $\delta=\kappa\sqrt t$, use
$$
   f_t=\delta\eta(X/t)\beta(Y/(L\delta))\psi(y/(L\delta)),
 \qquad Z_\lambda=X+\lambda f_t,\qquad
      |\Re\lambda|<c_0 t/\delta,\quad |\Im\lambda|<1 .
$$
Here the smooth real cutoffs bounded by one equal one near $1,0,0$ and vanish outside $(1/2,2),[0,1),(-1,1)$ respectively. Choose $L$ large to ensure $|\nabla_{Y,y}f_t|<1/10$ and then $\kappa,c_0$ small. This is the localized version of PD2–4. The argument in $H$ lies in (RR.1) with margins comparable with $t$ in both complex variables. Its first derivatives are $O_L(\delta)$ by separating the quadratic term and using Cauchy on the cubic remainder. All higher fixed derivatives have polynomial bounds in $1/t$. The negative graph is used only on the real variables $-Y,y$.

For the extra cutoff in $y$ the principal blocks from the central identity matrix are
$$
      (1+h_1^t h_1)/d_1,\quad -h_1^t,\quad -h_1,\quad d_1\,\mathrm{Id},
 \qquad h_1=\lambda\nabla_{Y,y} f_t,\quad d_1=1+\lambda(f_t)_X .
$$
Weight the first variable by $|d_1|$. The real first entry is
$$
 (1+\Re(\lambda^2)|\nabla_{Y,y} f_t|^2)\Re d_1+
      2\Re\lambda\Im\lambda |\nabla_{Y,y} f_t|^2\Im d_1 .
$$
The real mixed entries are $O(c_0)$ and $\Re d_1=1+O(c_0)$, $|\Re\lambda||d_1|\le C c_0$. The errors from actual geometry are bounded in these weights by $C_L|d_1|\delta=O_L(\delta+\kappa^2)$, as in PD3. The real mass is bounded, absorbed by the $Y$-derivative on a small box. Thus the deformed operators $\mathcal L_{i,\lambda}$ have zero-boundary inverses from $H^{-1}$ to $H^1_0$ of polynomial norm in $1/t$. Use the actual lifts $W_i$ on all sides as in PD4 and denote the solutions by $W_{i,\lambda}$. For real $\lambda$ these are the physical compositions. They are holomorphic in $\lambda$, with all fixed smooth bounds polynomial in $1/t$ on half balls of radius comparable to $t$ about $(t,0,0)$ by the tangential estimates of PD4.

For $\sqrt t\le c_5 R$, with $c_5$ sufficiently small, the entire support of the change lies in the ball in (RR.14), with $Y+|y|\le R/4$. Write $D_i=W_{i,\lambda}-W_i$. We verify an important locality detail here. It is **not** generally true that $\mathcal L_{1,\lambda}-\mathcal L_{2,\lambda}$ is small throughout the fixed box. Therefore for the comparison use instead a box of side $C_L\delta$ about the point, $0<X,Y<C_L\delta,\ |y|<C_L\delta$, containing the support with a margin, chosen inside the same ball. Take the actual real lifts on its boundary. The inverse estimates hold there with the same polynomial bounds. The resulting holomorphic **readings** coincide with those on the fixed box by identity for real $\lambda$, so no analytic continuation is lost. On this box
$$
 \mathcal L_{1,\lambda}(D_1-D_2)=
       (\mathcal L_1-\mathcal L_{1,\lambda})W
     +[(\mathcal L_1-\mathcal L_{1,\lambda})
         -(\mathcal L_2-\mathcal L_{2,\lambda})]W_2
     +(\mathcal L_{2,\lambda}-\mathcal L_{1,\lambda})D_2 .
$$
The notation $D_i$ in this formula refers to the new box. The first term has $H^{-1}$ norm at most $C t^{-M}e^{-c_4 N}$ by (RR.14). The second and third have the same type of estimate by (RR.13), the polynomial bounds on the inverses and the explicit dependence of the weak coefficients on the two graphs and first derivatives. In particular their complex arguments on the positive side are identical. Hence
$$
                  \|W_{1,\lambda}-W_{2,\lambda}\|_{H^1}
                                  \le C t^{-M'} e^{-c_6N}.       \tag{RR.15}
$$
Use local interpolation in the rescaled half balls with sufficiently high polynomially bounded Sobolev norms to obtain this form of bound for any fixed number of derivatives at $(t,0,0)$, decreasing $c_6$ if necessary. The box side is much larger than $t$ for small $t$.

## RR5. Consequences of holomorphy

At $(t,0,0)$ the localized shift is constant in a neighborhood. Thus the $l$th $y$ derivative of the difference of the signed $Y$ derivatives gives the continuation $D_l(z)$ of that test in the physical $u$ variable at $y=0$, with $z=t+\lambda\delta$. These functions are well-defined by overlapping rectangles (an overlap also contains a real interval), in a disk $\Re z>D_1|z|^2$ after increasing $D_1$. They have at most polynomial growth at zero by the fixed-box bounds. On multiplying by an adequate power of $z$ one obtains bounded holomorphic functions there and, for each fixed $l$, from (RR.15) the bound
$$
    |z^{M_l}D_l(z)|\le C_l e^{-c_lN}
   \quad\text{for }\sqrt{\Re z}\le c_5 R_N
                      \quad(N\ \text{retained}).                 \tag{RR.16}
$$
This uses $t^{-1}\le C |z|^{-2}$. If such a function is nonzero take a sufficiently small positive $p$ with nonzero value there and $|z-p|\le p$ contained, except at zero, in the holomorphy disk. Normalize to modulus at most one. The integral on that circle of minus its log modulus is finite by the submean inequality on smaller concentric circles and Fatou's lemma. But on an upper arc at zero of length at least $c' R_N$ it is bounded below pointwise by $c'_l N$, for all large retained dyadic $N$, since $\Re z=|z|^2/(2p)$ there. Use layer integration over **value** intervals $[c'_l N/2,c'_l N]$, disjoint up to endpoints. The integral is therefore infinite by (RR.4), a contradiction. This handles arbitrary plateaux in the radii. All $D_l$ vanish, so all tangential $y$ derivatives of the conormal difference vanish on a real interval on the chosen meridian. The open face is analytic, and both conormals are real analytic there by local elliptic analytic boundary regularity with zero data. Thus $B_1=B_2$ throughout the connected open face.

For (RR.5) take $R=c'/(N\log N)$ for large $N$. At $s=R e^{-v}$, $v\ge0$, the reciprocal $1/(s\log(1/s))$ is bounded below by $c'' N e^v/(c'(1+v))$ for $N$ sufficiently large at fixed $c'$. Since $\inf_{v\ge0}e^v/(1+v)^2>0$, decreasing $c'$ gives (RR.3) and harmonic divergence on the dyadic indices. Under (RR.7) all increments through $\lfloor b/(s\log(1/s))\rfloor$ vanish on the region defining $m(s)$ for small enough $b>0$ and small $s$. Summing the remaining exponential tail gives (RR.5).

Finally if a completion matches the true plane, equality of far fields by Rellich identifies both totals on the envelope exterior. The common total has zero Dirichlet data there on both faces and hence is $Z$. Its two real components on the room are genuine Dirichlet solutions with conormals $g_1,g_2$ by interior regularity across $\Sigma$. They are smooth in the quadrant even at the edge because the original physical wall is smooth and the field is smooth up to it. Apply RR to each and its probe counterpart. A single strict discrepancy therefore implies (RR.6), as claimed. This comparison does not depend on there being only two modes in a putative replacement.
