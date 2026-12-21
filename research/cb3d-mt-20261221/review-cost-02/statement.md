Use the following precise local source representation. This is an obstruction for a particular critical interpolation algorithm. It is not a conclusion about arbitrary physical materials.

# Completing the full-circle moment estimate with the low jets

## 1. Conventions and ranges

Use a circle of fixed radius $b>0$ in $x=0$, $\rho=\sqrt{y^2+z^2}$, $t=\rho-b$, $z+iy=\rho e^{i\theta}$, $a=(t-x)/\sqrt2$, $u=(t+x)/\sqrt2$, $d=\sqrt{a^2+u^2}$. The physical frequency is 1. The real field times $\sqrt\rho$ has scalar Fourier equations
$$
        L_n=\partial_x^2+\partial_t^2
                    +1+(1/4-n^2)/(b+t)^2 .                      \tag{RG1}
$$
Choose a fixed disk $d<R_*$ small compared to $b$ with the first Laplace Dirichlet eigenvalue exceeding $2+1/b^2$ after shrinking further if needed for coercivity of $-L_n$ for every $n$. We can take $|t|<b/2$ and any further smallness in the preceding antisymmetric estimate. The disk is the meridional cross-section of the entire solid tube. Take its **zero Dirichlet** Green function for $-L_n$. Use the source region and radial weight
$$
  \mathcal H_r=\{d<r,\ a<-K d^2\},\qquad
  w(d)=\exp\big(-d^{-2}\log^{-\lambda}(e+1/d)\big),
                 \qquad \lambda>1,                               \tag{RG2}
$$
for a fixed $K>0$ chosen later and sufficiently small $r$. A constant positive multiplier of the exponent or a further fixed shrinking of the working radii makes no difference in the argument. For a real linear functional $D$ on finite derivatives at the origin, let $Y_D$ be that functional in the first argument of the Green kernel, viewed as a function of the second argument away from zero. Use as tests the span of
$$
 \partial_x\partial_t^j\quad(j\ge0),\qquad
 \partial_t^j\quad(0\le j\le4).                                  \tag{RG3}
$$
Only finite combinations are taken. 
In the estimate to be proved replace the indicated weight exponent by the full range $0\le\lambda\le2$. Use $R_1<b/2$. For a given homogeneous input, (RG8) on odd tests means the moments of the source response at the center cancel those of the input. For each meridional Fourier number, the best constant in the **odd version of (RG4)** means the best $C$ in $\|Y_D\|_{C^1(d=R)}\le C\|w_\lambda Y_D\|_{L^2(\mathcal H_r)}$ on the indicated odd test span, at fixed radii. Here both derivatives are included on the left. There is no assumed upper bound. Use only the odd rows.

# The cost of truncating the critical circular source inverse

## 1. Quantitative estimate including a variable input

Use (RG1)–(RG3) of **ring-low**. Thus \(\rho=\sqrt{y^2+z^2},\ z+iy=\rho e^{i\theta}\), \(t=\rho-b,\ a=(t-x)/\sqrt2,\ u=(t+x)/\sqrt2\), \(d^2=x^2+t^2\). Write \(D_R=\{d<R\}\) for the whole solid tube. Keep the artificial zero Dirichlet boundary at \(d=R_*\) with the coercivity there, and the source region \(\mathcal H_r=\{d<r,\ a<-K d^2\}\) at all longitudes, \(K>0\) fixed. Use
\[
             w_\lambda(s)=\exp[-s^{-2}/\log^\lambda(e+1/s)],
                                   \qquad 0\le\lambda\le2 .
\]
The principal case here is \(\lambda=1\). Allow \(X\) in the full \(L^2\) of the source region, with measure \(dx\,dt\,d\theta/(2\pi)\). The bounds therefore hold on the closed test spaces as well. For
\[
    Y=\mathcal P_\lambda X,\qquad Z=B+Y
\]
use the conjugated convention. Thus \(Y/\sqrt\rho\) solves the zero Dirichlet problem for \(-\Delta-1\) in \(D_{R_*}\) with right side \(w_\lambda(d) X/\sqrt\rho\) extended by zero. The physical input \(B/\sqrt\rho\) is homogeneous for this operator in \(D_{R_1}\), with no boundary condition. Require
\[
      r<R_0<R_2<\min(R_*,R_1)
\]
with fixed strictly positive gaps. Write \(B^-=(B-B\circ M)/2\), \(M:x\mapsto-x\), and likewise for the other fields. We use conjugated \(L^2\) norms with the same product measure as above. Physical \(L^2\) norms differ only by the normalization of the angular measure. Put
\[
    L=\|B\|_{L^2(D_{R_1})}+\|X\|_2,\qquad
    I_N(\lambda)=\sum_{j=1}^{\lfloor\log_2 N\rfloor}j^{-\lambda}.
\]
The zero input and source are trivial. Suppose the odd tests of (RG8) are solved only through order \(N\), in the sense
\[
    J_h(\theta)=\partial_t^h\partial_x Z(0,0,\theta)=0,
                       \qquad 0\le h<N,\quad\theta\in S^1 .     \tag{RQ1}
\]
To include index \(h=N\), replace the row count by \(N+1\). This is equivalent to the equations on all Fourier coefficients by the seam estimates below. We make no use of the five even tests. Then
\[
 \boxed{\displaystyle
      \|B^-\|_{L^2(D_{R_0})}
                      \le C L\exp[-c I_N(\lambda)] .}            \tag{RQ2}
\]
The constants can be chosen independently of \(N,\lambda,B,X\), with the stated radii, \(b,K\) and coercive inverse fixed. The same result holds when testing just one Fourier number and considering just that mode of \(B,X\), with constants independent of that number.

For a fixed input with at least one nonzero odd row, \(b_0=\|B^-\|_{L^2(D_{R_0})}>0\). In particular at \(\lambda=1\)
\[
          \|X\|_2\ge C^{-1} b_0\exp[c I_N(1)]-\|B\|_2,
       \qquad \log\|X\|_2\ge c'\log\log N-C_B                  \tag{RQ3}
\]
for sufficiently large \(N\). For \(1<\lambda\le2\) the lower bound on \(\log(L/b_0)\) is at least \(c\min(\log\log N,1/(\lambda-1))-C\) by integral comparison. Thus even a full inverse above the critical exponent has a diverging cost as \(\lambda\downarrow1\) for such a fixed datum.

Here is a version allowing residuals. For positive integers \(m\) (sampled at \(m=2^j\le N\) below) use
\[
  Q_m=\sqrt{m\log^\lambda(e+m)},\qquad
  \epsilon_m=\max_{h<m}
             \frac{\|J_h\|_{L^\infty(S^1)}}{L\, h!\,Q_m^h}.
\]
Without (RQ1) the same estimate (RQ2) holds with
\[
       I_N^{\rm res}(\lambda)
          =\sum_{1\le j\le\lfloor\log_2 N\rfloor}
                j^{-\lambda}
                  \min\{1,2^{-j}\log^+(1/\epsilon_{2^j})\}       \tag{RQ4}
\]
and infinite log at zero. All proofs below apply to complex as well as real data.


Prove (RQ2), (RQ3), the residual estimate with (RQ4), the dual identity (RQ13), and the additional conclusions (RQ14)–(RQ17) of the manuscript under their indicated assumptions. In restrictions involving $b_0$ in a logarithm or denominator assume $b_0>0$. There is no claim that the odd input remains bounded below when a physical geometry is allowed to vary.
