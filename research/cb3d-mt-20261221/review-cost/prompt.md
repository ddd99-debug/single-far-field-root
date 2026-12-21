Run_id: 20261221T084657Z_f3fbf845a28e. Statement: Use the following precise local source representation. This is an obstruction for a particular critical interpolation algorithm. It is not a conclusion about arbitrary physical materials.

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
. Proof:
# theorem thm:cost_of_critical_circular_source_inverse

## statement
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

## proof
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

## 2. Uniform estimates on the positive side of the source layer

Write \(V=Z/\sqrt\rho\). For each seam point \(P=b e_\rho\), in a small fixed neighborhood with \(a\ge0\), every physical derivative \(G\) of \(V\) of order at most two has a smooth one-sided jet at \(P\). Its Taylor coefficients of degree \(m\), measured by their absolute sum, and for \(m\ge1\) the remainder after degrees \(<m\) obey
\[
 \begin{split}
      &\sum_{|\alpha|=m} |[\xi^\alpha]G(P+\xi)|
               \le C^{m+1} L M_m,\\
      &|G(P+\xi)-T_{m-1}G(P+\xi)|
               \le C^{m+1} L M_m |\xi|^m,\qquad
      M_m=[m!\log^{\lambda m}(e+m)]^{1/2}.                       \tag{RQ5}
 \end{split}
\]
Here \(M_0=1\). Smoothness alone holds for all fixed additional derivative orders. We check these bounds also for the critical weight. For \(B/\sqrt\rho\) use the interior estimate by the harmonic lift \(e^v B/\sqrt\rho\) in four real variables and the analytic Poisson kernel on small balls. For the source field, the kernel in physical space is the real fundamental solution \(\cos|Z'-Y'|/(4\pi|Z'-Y'|)\) plus a homogeneous correction for the artificial boundary, using \(Z',Y'\) for spatial points. The correction is uniformly bounded with analytic interior estimates. Indeed the negative fundamental boundary value has uniformly bounded smooth extensions in a fixed outer collar for all source points, and coercivity gives the uniform \(L^2\) bound before applying the harmonic lift in an interior tube. The source multiplier in physical volume is bounded apart from \(w_\lambda X\).

At a source point with \(d(Y')=s\), we have \(|P-Y'|\ge s\), and throughout the real observation region \(a\ge0\) the distance to \(Y'\) is at least \(c K s^2\) by the Lipschitz bound for \(a\). Hence each fixed derivative of the kernel is bounded there by \(Cs^{-A}\) for a fixed power \(A\), and in a complex ball of radius \(c s\) at \(P\) by the same type of bound. For the latter use the branch of the distance near its positive value. Cauchy gives the coefficient estimate before integration with majorant \(C^{m+1}s^{-A-m}\). The real remainder has this majorant times \(|\xi|^m\), first by Taylor summation for \(|\xi|<c s/2\), then by bounding the value and the finite sum separately when \(|\xi|\ge c s/2\). Every fixed derivative passes under the integral continuously to the seam by the real bound times the weight. This also gives the claimed angular smoothness and identifies (RQ1) with the finite Green tests.

For completeness
\[
        \sup_{0<s<r} s^{-A-m} w_\lambda(s)
                              \le C_A^{m+1} M_m                 \tag{RQ6}
\]
uniformly on the displayed interval of \(\lambda\). With \(v=s^{-2}/\log^\lambda(e+1/s)\) one has \(s^{-1}\le C\sqrt v\log^{\lambda/2}(e+v)\), since \(\log(e+v)\) is comparable to \(\log(e+1/s)\). Put \(l=m+A\), taking \(A\) a positive integer. For \(v\le l^2\) bound \(\log(e+v)\le 2\log(e+l)\) and maximize \(v^{l/2}e^{-v}\). For \(v>l^2\), \(\log^l(e+v)\le C^l e^{v/2}\), since \(\sqrt v\,\log\log(e+v)=o(v)\). Maximize \(v^{l/2}e^{-v/2}\) in the remaining factor. The fixed extra \(A\) costs only an exponential constant in \(m+1\), giving (RQ6). Cauchy–Schwarz over the bounded layer proves (RQ5).

## 3. The shifted windows and the small opening

For a fixed large \(D\) use
\[
  \tau=(D+\sqrt w)^{-1},\quad \Re w>0,\qquad
  f_\theta(w)=\sqrt{b+\tau}\,\partial_x V(0,\tau,\theta).          \tag{RQ7}
\]
Use the principal root in \(w\), and the observation coordinates \(x,t,\theta\) in \(V\). For \(\tau=\tau_1+i\tau_2\), we have \(\tau_1-|\tau_2|\ge D|\tau|^2\). At the angle \(\theta\) choose the orthonormal polar directions \(e_\rho,e_\theta\) in the mirror plane. Write \(G=\partial_x V\) and
\[
  P=b e_\rho,\qquad \xi_\omega=\tau_1 e_\rho+
                         \tau_2(\omega_1 e_x+\omega_2 e_\theta).
\]
The real observation disks \(P+\xi_\omega\), \(\omega\in S^2\), lie in \(a\ge(\tau_1-|\tau_2|)/\sqrt2>0\), within the local tube by taking \(D\) large. For the derivative in (RQ7) the wave formula is
\[
 \operatorname{avg}_{S^2} e^{\tau_2\omega_3}
 \left[
    (1+\tau_2\omega_3)G(P+\xi_\omega)
   +\tau_2(\omega_1 e_x+\omega_2 e_\theta+i e_\rho)
                               \cdot\nabla G(P+\xi_\omega)
 \right].                                                       \tag{RQ8}
\]
Indeed expansion at \(\tau_2=0\) using the Helmholtz equation and the spherical moments gives the holomorphic Taylor series in the radial direction. Equivalently differentiate \(\tau_2\operatorname{avg}e^{\tau_2\omega_3}G\) at fixed \(\tau_1\) and add the initial velocity term \(i\tau_2\operatorname{avg}e^{\tau_2\omega_3}\partial_{e_\rho}G\), the ordinary three-dimensional wave formula with one auxiliary coordinate. Interior real analyticity on the disks and continuation down the subdisks to \(\tau_2=0\) give holomorphy throughout \(\tau_1>|\tau_2|\) at small enough \(|\tau|\). In particular \(f_\theta\) is holomorphic and bounded by \(CL\) in the right half-plane with continuous values at finite boundary points.

As a function of \(\tau\) the quantity on the right of (RQ7) has the estimate
\[
  \left|f_\theta(w)-\sum_{h<m} \frac{J_h(\theta)}{h!}\tau^h\right|
                 \le C^{m+1} L M_m |\tau|^m .                    \tag{RQ9}
\]
For this, insert the real Taylor expansions (RQ5) for \(G,\nabla G\) in (RQ8). Their arguments are linear in \(\tau_1,\tau_2\) with uniformly bounded coefficients. Multiply by the analytic prefactors including \(\sqrt{b+\tau}\) and truncate at total degree \(m-1\). The tails cost the displayed bound by \(M_j\le M_m\) for \(j\le m\) and geometric estimates for the prefactors. To identify the polynomial, all real derivatives of (RQ8) have limits at the origin from \(\tau_1>|\tau_2|\), by the one-sided smoothness in §2. The Cauchy–Riemann equations and their derivatives therefore hold on the limiting jets. The polynomial is holomorphic in \(\tau\), with coefficients fixed by the positive real ray. On that ray the factor \(\sqrt{b+\tau}\) restores precisely the conjugated rows \(J_h\). This proves (RQ9) without analytic continuation of the source field through the seam.

For dyadic \(m=2^j\) use the windows
\[
            w=iv,\quad A Q_m^2\le v\le 2A Q_m^2                 \tag{RQ10}
\]
with \(A\) fixed large. Their interiors are disjoint since \(Q_{2m}^2\ge2Q_m^2\). Here \(|\tau|\le A^{-1/2}Q_m^{-1}\), and \(M_m\le Q_m^m\). Thus on the window, by (RQ9),
\[
       |f_\theta(iv)|\le C L(e^{-c m}+\epsilon_m).
\]
Combined with the global bound this is at most
\(C' L\exp[-c'\min(m,\log^+(1/\epsilon_m))]\).
For \(|w-1|\le1/4\) the harmonic measure of (RQ10) is comparable to \(Q_m^{-2}\) by the half-plane Poisson kernel. The submean inequality for \(\log|f_\theta|\) on the disk after a conformal change gives
\[
          \sup_{|w-1|\le1/4,\ \theta\in S^1}
                 |f_\theta(w)|\le C L e^{-c I_N^{\rm res}(\lambda)} .
                                                                    \tag{RQ11}
\]
Indeed apply the same upper constant \(C'L\) on the complement and use the uniform upper bound in passing to the integral limit. Here \(\log^\lambda(e+2^j)\asymp j^\lambda\) uniformly for \(0\le\lambda\le2\). The exact rows give \(I_N^{\rm res}=I_N\).

We record the conversion to a real ball. Set \(t_*=(D+1)^{-1}\), with \(D\) large enough that \(t_*<R_0/4\), and write \(I=I_N^{\rm res}(\lambda)\). Near the real circle \(x=0,\ t=t_*\) there is a fixed source-free collar, where the harmonic lift of \(V\) gives a holomorphic extension with norm \(CL\) on \(|t-t_*|<c_0,\ |\Im\theta|<c_0\) of its mirror derivative. This follows by the analytic Poisson kernel on smaller balls and the analytic polar substitution. Use \(\|Y\|_{L^2}\le C\|X\|_2\) by coercivity. Choose \(c_0\) small so that \(|(1/t-D)^2-1|\le1/4\). By (RQ11) each angular Fourier coefficient of the derivative is at most \(C L e^{-c I}\) there for complex \(t\). The strip estimate also bounds it by \(C L e^{-c_0|n|/2}\) via contour translation. The geometric mean and summation give \(C L e^{-c' I}\) on a smaller complex angular strip, hence on a fixed Cartesian tangential bidisk about \(P_*=(b+t_*)e_z\). The odd field \(V^-\) has zero trace on the mirror and mirror derivative \(G_0=G|_{x=0}\). On a small real ball about \(P_*\),
\[
       V^-(x,y,z)=x\operatorname{avg}_{S^2}
                        G_0(y+i x\omega_1,z+i x\omega_2)
                                                    \cos(x\omega_3).
\]
The moments give the successive coefficients \((-1)^j(\partial_y^2+\partial_z^2+1)^j G_0/(2j+1)!\) at \(x^{2j+1}\), matching the Helmholtz Cauchy recursion. This proves the real ball bound \(C L e^{-c' I}\).

## 4. The surrounding annulus and recovery of the input

The field \(V^-\) solves the homogeneous Helmholtz equation where both the original and reflected layers are absent inside \(D_{\min(R_*,R_1)}\). The positive opening \(a,u>0\) connects the ball of §3 to the whole annulus \(R_0\le d\le R_2\) in that region. Indeed follow \(x=0,\ t>0\) out to an intermediate radius, then use \(d>r\) where both layers are absent. A finite family of chains of fixed interior balls covers the compact annulus. Its size and clearances can be fixed using only the geometry, since the closed supersets of both possible source supports avoid the indicated paths. The a priori bounds on slightly enlarged chains are \(CL\) by interior estimates. The harmonic lift \(e^v V^-\) gives on each step a bound by a constant times the geometric mean of the previous and a priori bounds, taking balls of radii \(h,2h,4h\) with steps at most \(h/2\). This follows from log convexity of spherical quadratic means by orthogonal homogeneous harmonics, followed by the mean value estimate in balls of radius \(h/2\). The gradient estimate on smaller balls gives
\[
             \|V^-\|_{C^1(R_0\le d\le R_2)}
                                  \le C L e^{-c I}.             \tag{RQ12}
\]

The exterior zero Dirichlet condition now identifies the **whole inner odd input**, even when \(B\) need not extend to the artificial boundary. Let \(\chi(d)=1\) for \(d\le R_0\), zero for \(d\ge R_2\), with smooth transition. The function
\[
                 H_*=\chi V^- -Y^-/\sqrt\rho
                    \quad\text{on all of }D_{R_*}
\]
has zero outer trace, where the first term is extended by zero. Since \(\chi=1\) on both source supports and the physical operator commutes with reflection,
\[
    (-\Delta-1) H_*=[-\Delta,\chi]V^-
                 =-(\Delta\chi)V^- -2\nabla\chi\cdot\nabla V^- .
\]
This distributional identity cancels the two inhomogeneous contributions exactly. Its right side has \(L^2\) norm at most \(C L e^{-c I}\) by (RQ12). Apply the coercive Dirichlet inverse and observe \(H_*=B^-/\sqrt\rho\) in \(D_{R_0}\). This proves (RQ2) and (RQ4). In particular every fixed odd derivative of the input on the seam has the same bound with a constant depending on the derivative, by the homogeneous interior estimate. If just one Fourier number is tested, project both fields and the source onto that number at the start. The domain, Dirichlet inverse, weight and reflection commute with the projection, and this proof applies without any angular-frequency loss.

## 5. Dual formulation for the truncated test span

Fix a Fourier number \(n\) and a real meridian input \(B_n\) whose odd part is nonzero. Real and imaginary quadratures can be selected separately from complex inputs. Let \(\mathcal D_N\) be the real span of \(\partial_x\partial_t^h\), \(0\le h<N\), acting at the center, and \(Y_D\) the Dirichlet test of **ring-low**. The minimum \(L^2\) norm of an exact source for the truncated odd equations is
\[
       \sup_{D\in\mathcal D_N,\ w_\lambda Y_D\ne0}
          \frac{|D B_n(0)|}{\|w_\lambda Y_D\|_{L^2(\mathcal H_r)}} .
                                                                    \tag{RQ13}
\]
To justify compatibility, a test combination vanishing in the weighted measurements is zero on the open layer since the weight is positive. The homogeneous equation for \(Y_D\) away from the center and unique continuation give zero throughout the punctured disk. Pair its distributional equation with \(B_n\) times a cutoff equal to one near zero and supported inside \(d<R_1\) and \(d<R_*\). The commutator is supported where \(Y_D=0\), so \(D B_n(0)=0\). Thus the functional is well defined in the finite-dimensional measurement span and the minimum-norm assertion follows by Riesz representation with the sign of (RG8). This argument does not need independence of any additional low tests.

By (RQ2), (RQ13) is at least
\[
       C^{-1}e^{c I_N(\lambda)}
                    \|B_n^-\|_{L^2(d<R_0)}-\|B_n\|_{L^2(d<R_1)}.
\]
Also for fixed \(r<R<\min(R_1,R_*)\), Green's identity gives
\[
     D B_n(0)=\int_{d=R}
                    (Y_D\partial_\nu B_n-B_n\partial_\nu Y_D)\,ds .
\]
The same integral for the source response alone vanishes because the two functions solve the same homogeneous equation outside \(d=R\) and both have zero trace at \(d=R_*\). Thus the lower bound witnesses divergence of the finite odd analogue of the best constant in (RG4) at \(\lambda=1\), even for this one fixed angular frequency. At \(\lambda\downarrow1\) the corresponding full-order constants for fixed radii cannot stay bounded.

## 6. An additional penalty for sources separated from the seam

If \(X\) vanishes on \(d<\varepsilon\), \(0<\varepsilon<r\), then under (RQ1) the estimate improves to
\[
    \|B^-\|_{L^2(D_{R_0})}
               \le C L\exp[-c I_N(\lambda)-c N\varepsilon^2].    \tag{RQ14}
\]
Indeed at every seam point \(P\) the source for \(V\) is now at distance at least \(\varepsilon\). The kernel argument in §2 extends the derivative in (RQ7) holomorphically in \(|\tau|\le c_0\varepsilon\), with norm at most \(CL\). The kernel powers \(s^{-A}\) against the weight cost only fixed constants by (RQ6) at \(m=0\). Choose \(c_0\) sufficiently small also for the artificial correction and \(B\). This is the same continued value by agreement on the positive real ray. Use the single extra window
\[
          w=iv,\qquad A'/\varepsilon^2\le v\le 2A'/\varepsilon^2
\]
with \(A'\) large enough for \(|\tau|\le c_0\varepsilon/2\). Its harmonic measure on the disk of (RQ11) is at least \(c\varepsilon^2\). The vanishing \(N\)-jet in the sense (RQ1) and the geometric Taylor tail bound yield \(|f_\theta|\le C L 2^{-N}\) there. Thus (RQ11) holds separately with \(N\varepsilon^2\) in place of \(I_N^{\rm res}\). Take the geometric mean with (RQ11) before propagating. This argument does not count any window twice. For an exact finite test system on the punctured layer, (RQ13) applies with that layer in the denominator whenever it contains an open subset. In particular the logarithmic cost for \(B=\sqrt\rho\sin x\) is at least \(c(\log\log N+N\varepsilon^2)-C\) at \(\lambda=1\) for large \(N\).

There is a version for small tails. Take any integer \(1\le m\le N\) and put
\[
 \begin{split}
   \delta_{m,\varepsilon}
   &= L^{-1}\sum_{h<m}\frac{\|J_h\|_\infty}{h!}
                                      (c_0\varepsilon/2)^h \\
   &\qquad+\frac{\|X\,{\bf1}_{d<\varepsilon}\|_2}{L}
                    (1+C_1\varepsilon Q_m)^m .
 \end{split}
\]
Then (RQ14) holds with \(I_N^{\rm res}\) and
\(\varepsilon^2\min(m,\log^+(1/\delta_{m,\varepsilon}))\) in the exponent in place of \(I_N\) and \(N\varepsilon^2\), respectively. To check this, split \(X\) at \(d=\varepsilon\). The close part contributes at most \(C\|X\,{\bf1}_{d<\varepsilon}\|_2\) on the extra window by (RQ8). The Taylor coefficients of its conjugated ray derivative are bounded at each degree \(h\) by \(C^{h+1}M_h\|X\,{\bf1}_{d<\varepsilon}\|_2\) by (RQ5) and the analytic factor in (RQ7). The analytic far part together with the input has a tail at most \(C L 2^{-m}\). Its first \(m\) coefficients are the total minus those of the close part. Use \(M_h\le Q_m^h\) for \(h<m\), sum the resulting geometric powers by the binomial bound, and take \(C_1\) sufficiently large. This gives \(CL(2^{-m}+\delta_{m,\varepsilon})\) on the extra window, proving the stated variant.

For example, if \(1<\lambda\le2\), the fixed datum has \(b_0>0\), and some finite-norm source solves the full odd system, its norm on each small inner tube must satisfy
\[
    \frac{\|X\,{\bf1}_{d<\varepsilon}\|_2}{L}
         \ge \exp[-C_{L/b_0}\varepsilon^{-2}
                                (1+\log\log(e^e+1/\varepsilon))].
                                                                    \tag{RQ15}
\]
Indeed let \(A_0=1+c^{-1}\log(C L/b_0)\) with the constants of the preceding bound, increasing \(C\) if needed. Use \(m=\lceil 2A_0/\varepsilon^2\rceil\) and any \(N\ge m\). Then the minimum must be at most \(A_0/\varepsilon^2<m\), so \(\delta_{m,\varepsilon}\ge\exp[-A_0/\varepsilon^2]\). The first sum vanishes, and \(\varepsilon Q_m\le C_{A_0}\log(e^e+1/\varepsilon)\). This proves (RQ15).

## 7. What the finite rows require in nested source layers

There is a cumulative version of the gap estimate. Fix \(\varepsilon_*<\min(1,r)\), let \(\varepsilon_j=\varepsilon_* 2^{-j}\) for \(j\ge0\), and define
\[
 \begin{split}
  \mathcal A_i&=\{\varepsilon_{i+1}\le d<\varepsilon_i\},\\
  T_i&=\log(L/\|X\,{\bf1}_{\mathcal A_i}\|_2),\qquad
  \Psi_i=\varepsilon_i^{-2}/\log^\lambda(e+1/\varepsilon_i),\\
  H_j&=\inf_{i\ge j}\frac{T_i+\Psi_i}{1+i-j}
 \end{split}
\]
with \(T_i=+\infty\) on an empty layer. Under (RQ1) and \(b_0>0\),
\[
       \sum_{j\ge0}\varepsilon_j^2\min(N,H_j)
                              \le C\log(C L/b_0).                \tag{RQ16}
\]
Indeed apply the extra windows of §6 to all these radii together. They have disjoint interiors. For the \(j\)-th window split the response into the analytic far part with the input, and the contributions of layers \(i\ge j\). On a single layer the proof of (RQ5) before (RQ6) bounds the derivative in (RQ8) by
\(C L e^{-T_i-c\Psi_i}\) and the degree \(h\) Taylor coefficient of the conjugated ray derivative by
\[
             C L e^{-T_i-c\Psi_i}(C/\varepsilon_i)^h .
\]
The fixed kernel powers are absorbed by a fraction of \(\Psi_i\), using comparability of \(d\) with \(\varepsilon_i\). Thus for \(1\le m\le N\) the total absolute cost of the near terms and their Taylor polynomials up to degree \(m-1\) on this window is at most
\[
       C L\sum_{i\ge j}
               \exp[-T_i-c\Psi_i+C_2 m(1+i-j)] .
\]
Choose \(m=\lfloor c_2\min(N,H_j)\rfloor\) with \(c_2>0\) small enough. For \(m\ge1\) the last sum is \(O(e^{-c_3m})\) by retaining an extra factor \(e^{-c\Psi_i/4}\), summable uniformly. The Taylor polynomials cancel those of the analytic far part by (RQ1), with geometric tail \(O(L2^{-m})\). For \(m=0\) take the global bound. The same Poisson and propagation proof as for (RQ11)–(RQ12), with the cost of rounding bounded by \(C\sum\varepsilon_j^2\), proves (RQ16). One can first use finitely many windows and then pass to the increasing sum.

For a full finite-norm solution above the critical exponent this implies, writing \(\tau_j=\log(L/\|X\,{\bf1}_{d<\varepsilon_j}\|_2)\),
\[
           \sum_{j\ge0}\frac{\varepsilon_j^2\,\tau_j}
                                      {\log(e+j)}<\infty .
                                                                    \tag{RQ17}
\]
To see this take \(N\to\infty\) in (RQ16). For each \(j\) select \(i\ge j\) with \((T_i+\Psi_i)/(1+i-j)\le2H_j\). Then \(H_j\le C_{L/b_0}\varepsilon_j^{-2}\), while
\(\Psi_i\ge c\varepsilon_j^{-2}4^{i-j}/(1+i)^2\).
Writing \(q=i-j\) gives \(4^q\le C_{L/b_0}(1+q)^3(1+j)^2\), hence \(1+q\le C_{L/b_0}\log(e+j)\). As \(\tau_j\le T_i\le2(1+q)H_j\), the summability follows. In particular along some sequence one has \((1+j)\varepsilon_j^2\tau_j\to0\), since \(\sum[(1+j)\log(e+j)]^{-1}=\infty\). This is a restriction on the actual source mass and does not require a particular Riesz choice.

All these conclusions concern the prescribed source representation with zero artificial outer data. If the homogeneous input varies, (RQ2) allows its odd part to tend to zero. No positive uniform lower bound on the odd input of a physical feedback problem is assumed. The estimates alone do not exclude a different exact geometry, another representation, or full-data matching.


Use AGENTS.md to verify the above proof for the statement.