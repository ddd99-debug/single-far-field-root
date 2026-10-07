# A002 — exact tail and all-order real-cap equations

AUTHOR_RESEARCH. Object and normalization are A001. No matched geometry is assumed. All formulas below use the complete density h, not a finite source/mode replacement.

## 1. Full field and a uniform convergent expansion

Let H=||h||L1 <= sqrt(2L)||h||L2. For a real x with r=|x|>L define

    K(x,t)=exp(i sqrt(r^2-2zt+t^2))/sqrt(r^2-2zt+t^2),

with the branch equal to r at t=0. Its complex t branch points have modulus r. If L<R<r, then on |t|=R,

    |sqrt(r^2-2zt+t^2)| >= r-R,
    |Im sqrt(r^2-2zt+t^2)| <= |Im t| <= R.

For the second inequality write t=u+iv and the square root alpha+i beta. Squaring and eliminating alpha yields beta^2<=v^2 since rho^2>=0. Thus

    |K(x,t)| <= exp(R)/(r-R).

Write K=sum_{n>=0} K_n(x)t^n, K_n=(-1)^n partial_z^n(exp(ir)/r)/n!, and m_n=int h(t)t^n dt. The exact scattered field is

    w(x)=sum_{n>=0} m_n K_n(x).

For every fixed r0>R>L, its entire remainder after n=N obeys

    |w-sum_{n=0}^N m_n K_n|
      <= H exp(R)/(r0-R) * (L/R)^(N+1)/(1-L/R),    r>=r0.       (T)

This is a derivative-multipole expansion with every n retained; a derivative multipole can contain more than one angular order. It is not a declaration that only finitely many angular modes occur. Derivatives converge on every compact set disjoint from the segment by differentiated kernel bounds. In particular the original integral is C-infinity/real analytic off the segment and solves (Delta+1)w=0 there. Since r-r*theta.t stays large uniformly for bounded t,

    w(r theta)=exp(ir)/r [f_infty(theta)+O(r^-1)],
    f_infty(theta)=int h(t)exp(-it theta_3)dt.

Differentiating the same bounded-t expansion gives the Sommerfeld condition. The complete angular far field is this Fourier transform, an entire function of s=theta_3 with |f_infty(s)|<=H exp(L|Im s|). Its values outside real s in [-1,1] are analytic continuation data, not new physical observation directions.

## 2. Axis jets determine the complete local field

For an axis point away from the source let f(z)=U(0,z). Smooth axisymmetry and Helmholtz yield the CONVERGENT local series

    U(rho,z)=sum_{n>=0} (-1)^n rho^(2n)/(4^n(n!)^2)
                           (partial_z^2+1)^n f(z).               (J)

Indeed writing U=sum u_n(z)rho^(2n), the cylindrical Laplacian gives
4(n+1)^2 u_(n+1)+(partial_z^2+1)u_n=0. Analyticity of the integral in a neighborhood disjoint from the segment establishes convergence; the formula is not merely a formal Taylor solution.

At a regular pole c, f(c)=0 and f'(c)!=0. The complex analytic implicit function theorem gives one convergent germ

    z=c+alpha s+beta s^2+..., s=rho^2,

on which the complexified U vanishes. It represents a REAL zero cap precisely when ALL its coefficients are real. The first two coefficients are

    alpha=f''/(4f'),
    beta= -[ (f''/2)alpha^2 -(f'''+f')alpha/4
                                  +(f''''+2f'')/64 ]/f',        (C)

evaluated at c. Later coefficients follow by substituting the full series (J). Checking alpha alone or any fixed number of coefficients does not produce a real cap. A critical pole f'=0 is outside this regular-germ calculation and remains allowed by the original task.

## 3. North and south conditions from the SAME density

For c>L define M_n(c)=int exp(-it)h(t)/(c-t)^n dt. Then

    f(c)=exp(ic)(1+M1),
    at a zero: f'=-exp(ic)M2,
               f''=exp(ic)(2M3-2iM2).

Thus regular north poles satisfy M1=-1, M2!=0, Im(M3/M2)=1. Two nested walls require this at two distinct north poles, in addition to all higher conditions (C),(J).

For c<-L put N_n(c)=int exp(it)h(t)/(t-c)^n dt. Then

    f(c)=exp(ic)+exp(-ic)N1,
    at a zero N1=-exp(2ic),
    f'=exp(-ic)(N2+2i exp(2ic)),
    f''=exp(-ic)(2N3-2iN2).

The south regularity/curvature constraint is therefore

    N2+2i exp(2ic)!=0,
    Im[(2N3-2iN2)/(N2+2i exp(2ic))]=0.            (S)

The same h must satisfy all four pole hierarchies, and those are only necessary local conditions for two global radial walls. No equatorial reflection, h-parity, or small source/wall perturbation is imposed.

## 4. Actual domain identification, conditional on the missing wall step

If TWO disjoint smooth radial walls outside r0>L are found with full complex trace zero, their bounded interiors A and B are ball-like, strictly nested, and have connected exteriors. The segment lies in A. On the whole G_A, (A1) is homogeneous Helmholtz and w outgoing. Thus U is the actual original-p exterior solution of A by Dirichlet exterior uniqueness. Its restriction to G_B is likewise B's original-p solution. Their complete complex far fields coincide. No one evaluates a physical opponent field in solid; the explicit source construction is defined off its own interior segment.

This conditional identification is standard and is not the result. The unpaid step is a SINGLE h producing all real cap coefficients and their two global closures. Tail estimate (T) controls evaluation for a given h; it does not bound the h needed to satisfy increasing cap constraints.

## 5. Steering and dependencies

Read lead/001_SOURCE_REVERSAL_AND_PHASE_TEST in full. Its correlated companion source is p_-+H_w, never p_- alone; no source-multiplication argument is used here. No zero-free phase in the shell is imposed. Vortices and boundary critical normals are admitted; this cap parametrization covers only regular axis poles.

Dependencies used: explicit fundamental solution, elementary complex Taylor/Cauchy estimates, local analytic implicit function theorem, and exterior Dirichlet uniqueness. Equations (T),(J),(C),(S) are derived above. No prior verdict, spectral inverse, C119 estimate or external paper is a premise. No global novelty claim. Reproduce by differentiating the integral and inserting (J), retaining all orders.
