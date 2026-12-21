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

