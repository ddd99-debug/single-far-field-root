# Additional two-phase test and its failure to close

This is a diagnostic, not an input to the physical exclusions. It records the endpoint of the further author test on the common-wall condition.

## A constant and linear ratio model

In a small half-ball $a>0$ let $W_1,W_2$ be smooth to the flat face, Helmholtz, even under $u\mapsto-u$, and flat at the center. Write $g_j(u,s)=W_j(0,u,s)$ and $Y_j(a,s)=W_j(a,0,s)$. Suppose the two **exact** ratios, expressed without division, obey
$$
          g_2=s g_1,\qquad Y_2=sY_1.
$$
Define $I W_1(a,u,s)=\int_0^u W_1(a,v,s)\,dv$. This is Helmholtz by evenness. Since
$$
    (\Delta+k^2)(sW_1)=2\partial_sW_1,\qquad
    (\Delta+k^2)(u I\partial_s W_1)=2\partial_s W_1 ,
$$
the solution $W_2-sW_1+u I\partial_s W_1$ has zero value and first normal derivative at $u=0$ inside the half-ball. Hence it vanishes by the equation and analyticity. Restrict to $a=0$ to get $u I\partial_s g_1=0$, so $\partial_s g_1=0$ by differentiation. The flat $\partial_s W_1$ has zero trace on the flat face, and odd reflection and analyticity give $\partial_s W_1=0$ locally. No unstable inverse of the meridian transfer entered. Subtracting a constant ratio and dividing by a nonzero real slope gives the same conclusion for a fixed affine ratio in $s$.

For a quadratic ratio the exact algebra already changes. On even solutions the operations
$$
      M_s B=sB-u I\partial_s B,\qquad
      M_a B=aB-u I\partial_a B
$$
preserve Helmholtz and induce multiplication by $s,a$ on the meridian. On the face $a=0$ the trace of $M_a^2 B$ equals
$$
                  -u^2 g-(uI)^2(\partial_s^2+k^2)g .
$$
Indeed $M_a^2 B=a^2B-2a u I B_a-u I B+(uI)^2 B_{aa}$, and integration by parts gives $(uI)^2 g_{uu}=u^2g-uIg$ for even $g$. Thus exact ratios $s+\alpha u^2$ on the face and $s+\alpha a^2$ on the meridian give the necessary equation
$$
     u I\partial_s g_1+
       \alpha\big(2u^2g_1+(uI)^2(\partial_s^2+k^2)g_1\big)=0.
$$
The additional terms involve tangential derivatives and need not be small relative to the first one on flat data.

## Why the actual two phases are different

In the physical setting of (U1) let $V_1,V_2$ be the actual real projections with first one of positive mixed slope, and let $W_j=V_j+V_j\circ R$ with $R(a,u,s)=(a,-u,s)$. At fixed $s$ the second graph is genuinely common, but it imposes no given affine ratio on a face. At the midpoint the trace of $-W_j/2$ equals $Dq_{j,o}+O(D^2)$, with the notation of (U5), and the transformed equation also has the small residual (U4). On the meridian the exact identity for $a>\max\{\gamma(s),H(0,s)\}$ is
$$
  -W_j(a,0,s)/2
    =(a-H(0,s))\,H(a,s)
                   \int_0^1 Q_{j,u}(a,vH(a,s),s)\,dv .
$$
Here $V_j=(a-H(u,s))Q_j$. These formulas use the same true second wall but different coefficient functions. The leading coefficients of the ratios can be aligned in the presence of a nonzero phase slope. This alone does not yield either exact trace identity in the linear model. A small mismatch on the meridian may be unstable as Cauchy data for continuation up to the face. For example the free angular transfer at a real Mellin parameter contains the multiplier $1/\cosh(\pi\sqrt x/2)$ on its unbounded nonnegative spectrum (§3 of **edge-plane-turn.md**). It has no bounded inverse there, as the spectral theorem or translated free wave packets show. Therefore error estimates in the ordinary meridian trace norm do not by themselves transfer back to the face.

The separated local pair in **edge-plane-countertest.md** is an additional check: both quadratures are genuine solutions on the whole local union, the second zero wall is exact and the ratio can vary to first order in $s$. The physical obstruction of that example uses a separate global differential identity. No such identity, or closed propagation estimate for the variable-ratio residuals, has been deduced here.
