# The rotational compatibility at order j+8 and at every later resonance

## 1. The remaining jet is a paraboloid

Assume the hypotheses of **normal-modes**, with its flight to infinity through whole circles for the specified incident plane, and suppose there is a true mirror match. Keep only the following consequences proved there.

* The positive arm at the circle is a smooth surface of revolution with graph \(a=H(u)\). In the notation of (PC1) it satisfies \(E=d=\mu=0\), \(\alpha=-1/(4\sqrt2 b)\).
* For **each** angular order \(n\) there are two distinct transverse orders \(j=2\bmod4\) of nonzero smooth reflection-symmetric solution jets with zero wall trace in that order \(n\). This uses the true incident projections and independence of the two real components. The orders may depend on \(n\). Only \(n=1\) and arbitrarily large \(n\) are needed below.

Then the **entire** Taylor jet of the positive arm at the circle is that of
\[
                         \rho^2=b^2+2 b x .                        \tag{PA1}
\]
There is no use of the unknown negative arm beyond smoothness at the seam. In particular any finite-order deviation from this paraboloid, at arbitrarily high order, is impossible. The conclusion is a jet assertion and does not assert equality of a smooth graph to its Taylor series. We give a direct calculation of the next obstruction and prove an induction. At the end we verify that the remaining formal case really does accommodate every pair of leading orders in the local equations.

Use dimensionless parabolic coordinates \(W=s+i y\), where \(y\) is a transverse coordinate in this chapter. Set
\[
  \frac{u+ia}{\sqrt2 b}=Z_0(W)=W+\frac{1-i}{4}W^2,\quad
  \frac{\rho}{b}=(1+s)(1+y),\quad
  \frac{x}{b}=\frac{(1+s)^2-(1+y)^2}{2}.                          \tag{PA2}
\]
Reflection exchanges \(s,y\). The positive wall has \(y=F(s)=O(s^4)\) by the first two coefficients of (PC1) and (NM1). Indeed after rescaling, its parametrization to degree three agrees with \(Z_0\) on the real axis. The surface \(y=0\) is (PA1).

For the conjugated field \(Y=\sqrt\rho\,Y_n\), the separated equation in these coordinates is
\[
 (D_s+D_y)Y=0,\qquad D_z=\partial_z^2+V(z),\qquad
 V(z)=B(1+z)^2+K(1+z)^{-2},
 \qquad B=b^2,\qquad K=\tfrac14-n^2 .                              \tag{PA3}
\]
To check this, the conformal factor of (PA2) in physical lengths squared is \(b^2((1+s)^2+(1+y)^2)\). The conjugated potential before this multiplication is \(1+K/\rho^2\). Thus the full radial weight is retained. Write
\[
            v=V(0)=B+K,\qquad t=V'(0)=2(B-K),\qquad
                          w=[z^3]V(z)=-4K .
\]
All traces in the calculation are taken on **formal jets**. Taking a trace at \(y=0\) does not presume that any point outside the fluid is physically accessible.

## 2. A scalar polynomial for a resonance block

Suppose \(F=O(s^r)\) for \(r=4,8,12,\ldots\). For an allowed \(j\) set
\[
             L=j-1,\qquad Q=L+r,\qquad X=(L+4)(L+r+2).
\]
In particular \(L=1\bmod4\) and \(X>0\) increases strictly with \(j\). Normalize the individual jet so that
\[
      A(s)=Y_y(s,0)=s^L(1+A_1s+\cdots),\qquad H_*(s)=Y(s,0).
\]
This normalization is possible since the leading harmonic is a nonzero multiple of \(\Im(s+i y)^j\). Denote the coefficients of \(F\) at orders \(r,r+2,r+3,r+5\) by \(a_*,c_*,f_*,g_*\), respectively, and put \(\sigma=1\) for \(r=4\), zero otherwise. The two necessary trace conditions at degrees \(j+r\) and \(j+r+4\) are
\[
  [s^{r+1}]F=0,\qquad
  \begin{split}
     0=P_r(X)={}&(g_*+2\sigma a_*c_*)X(X-2r)\\
        &-\frac{r+2}{4}\{t c_*+2v(f_*+4\sigma a_*^2)\}X\\
        &+\frac{r a_*}{8}\{(r-2)(tv+w)-wX\}.
  \end{split}                                                       \tag{PA4}
\]
For \(r=4\) the second equation is precisely the requested \(j+8\) compatibility. It includes the feedback of the lower nonzero wall displacement through \(A\). The free leading coefficient of the next homogeneous resonance makes no appearance.

Here is the derivation. Put \(D=D_s\), \(T=D-v\). The symmetry of \(Y\), the equation and commutation of operators in different variables give
\[
 \begin{split}
    D^\ell H_*(0)&=0,\qquad \partial_sD^\ell A(0)=0
                                   &&(\ell\ \text{odd}),\\
    T^\ell A(0)&=(-1)^\ell\partial_s(T+2v)^\ell H_*(0)
                                   &&(\ell\ge0).
 \end{split}                                                       \tag{PA5}
\]
In the first line the second identity uses the symmetric pair of first derivatives, one in each variable, applied **after** the separated powers. For the second line apply \(\partial_y\) after \(T_s^\ell\), replace \(T_s^\ell Y\) by \((-D_y-v)^\ell Y\) and interchange \(s,y\). This order of operations avoids commuting a derivative through a variable potential.

The zero trace on the actual wall implies
\[
      H_*=-F A+O(s^{Q+6}).                                         \tag{PA6}
\]
Initially \(H_*=O(s^Q)\) from its Taylor expansion in \(y\) and the field order \(j\). Then \(Y_{yy}(s,0)=-D_s H_*-vH_*=O(s^{Q-2})\). The second Taylor term on the displaced wall is therefore \(O(s^{L+3r-2})\), as are all subsequent terms by the field order. Since \(r\ge4\) this suffices, including \(r=4\).

For use in (PA5) record the following coefficient rule. If \(G=\sum g_i s^i\) and \(p\) is positive even, then
\[
 \frac{T^{p/2}G(0)}{p!}
       =g_p+\frac{t}{4(p-1)}g_{p-3}
             +\frac{w(p-2)}{8(p-1)(p-3)}g_{p-5}
             +\text{terms using }g_{p-4}\text{ or }g_{\le p-6}.   \tag{PA7}
\]
Negative subscripts give zero. Indeed changing one \(\partial_s^2\) to a term \(s^k\) of the potential reduces the derivative order by \(k+2\ge3\). For the two displayed corrections use one such insertion, with \(2i\) derivatives on its left. The sums of \((2i)_{\underline 1}\) and \((2i)_{\underline 3}\) for \(0\le i<p/2\), with falling factorials, are \(p(p-2)/4\) and \(p(p-4)(p-2)^2/8\). Multiplication by \((p-3)!/p!\) and \((p-5)!/p!\) gives the stated factors.

Now \(A_1=0\) by the second line of (PA5) at \(2\ell=L+1\). The first line at \(2\ell=Q+1\) therefore forces \([s^{r+1}]F=0\) by (PA6). Put \(x_*=L+2,\ q_*=Q+2=x_*+r\), and
\[
               R(z)=\frac{z+1}{8z(z+2)} .
\]
The first line of (PA5) on \(A\) at \(2\ell=L+1\) uses just the top derivative and one constant \(v\), since all other orders are below \(L\). It gives \(A_2=-v/(2x_*)\). The second line at \(2\ell=L+3,L+5\) gives
\[
 \begin{split}
  A_3&=-\frac{t}{4x_*}-\sigma(L+4)a_*,\\
  A_5&=-\frac{t A_2}{4(x_*+2)}-wR(x_*)
           +\sigma\big\{(L+6)(c_*+a_*A_2)+v a_*\big\}.            \tag{PA8}
 \end{split}
\]
Indeed use (PA7) on the left. On the right the highest derivative possible is \(L+4\) or \(L+6\), so \(r=4\) is the only feedback case. For the first one only \((L+4)![s^{L+4}]H_*\) enters, with sign plus. For the second take minus the sum of \((L+6)![s^{L+6}]H_*\) and \(2v((L+5)/2)(L+4)![s^{L+4}]H_*\), and divide by \((L+5)!\). This proves both formulas.

Finally write \(b_i=[s^{Q+i}]FA\). Then
\[
 \begin{split}
 b_0&=a_*,\qquad b_1=0,\qquad b_2=c_*+a_*A_2,\\
 b_3&=f_*+a_*A_3,\qquad b_5=g_*+f_* A_2+c_* A_3+a_* A_5.
 \end{split}
\]
The first equation of (PA5) at \(2\ell=Q+5\), using (PA7) on \(T^\ell+\ell vT^{\ell-1}\), now reads
\[
       b_5+\frac{t b_2}{4(q_*+2)}+wR(q_*)b_0
            +\frac{v}{2(q_*+2)}
                  \left(b_3+\frac{t b_0}{4q_*}\right)=0.          \tag{PA9}
\]
All other powers of \(T\) use degrees at most \(Q+1\) and give zero. Substitution of (PA8) with \(\sigma=0\) and multiplication by \(x_*(x_*+2)q_*(q_*+2)=X(X-2r)\) gives (PA4) without its \(\sigma\) terms. When \(r=4\), the additional terms in (PA9) combine to
\[
                 2a_*c_*-\frac{12v a_*^2}{x_*(x_*+6)} .
\]
After multiplication these are exactly the two indicated changes of coefficients. Neither \([s^{r+4}]F\) nor \(A_4\) enters, since both possible multipliers at the next degree vanish. This proves the scalar formula.

## 3. Signs, all-order induction and the remaining local freedom

For each fixed \(n\), (PA4) must hold at **two distinct positive** values of \(X\). If its quadratic coefficient is nonzero, the product of these roots is
\[
    \frac{r(r-2)a_*}{8(g_*+2\sigma a_*c_*)}(tv+w),
        \qquad tv+w=2(B^2-K^2-2K).
\]
If \(a_*=0\) this product is zero. Otherwise it changes sign between \(n=1\), where \(K=-3/4\), and sufficiently large \(n\). Both cases are impossible. Hence \(g_*+2\sigma a_*c_*=0\). The polynomial is now at most linear and has to vanish identically at every \(n\) used. Its constant term at \(n=1\) forces \(a_*=0\), then \(g_*=0\). The linear coefficient gives
\[
                      (B-K)c_*+(B+K)f_*=0 .
\]
Two different \(K\) and \(B>0\) give \(c_*=f_*=0\). Together with \([s^{r+1}]F=0\) we have proved \(F=O(s^{r+4})\). Starting at \(r=4\) gives flatness of \(F\), hence agreement of the original graph jet with (PA1). The proof allows different pairs of orders at every angular frequency and size \(b\).

In fact formal compatibility alone stops here. On the exactly parabolic wall the separated equation gives analytic examples of **every** allowed order for each fixed \(n\). Solve
\[
 D_z g_\lambda=\lambda g_\lambda,\qquad
                    g_\lambda(0)=0,\quad g_\lambda'(0)=1 .
\]
For \(m\ge0\) take the coefficient of \(\lambda^{2m}\) in \(g_\lambda(s)g_{-\lambda}(y)\). This is symmetric, solves (PA3), and is zero on both coordinate axes. The coefficient of \(\lambda^i\) in \(g_\lambda(z)\) starts with \(z^{2i+1}/(2i+1)!\), by the differential equation. Hence the chosen product coefficient starts with \(\Im(s+i y)^{4m+2}/(4m+2)!\). The same jets work formally on any flat perturbation. These are local solutions only. They have no asserted relation to the actual outgoing field. In particular a smooth deviation flat at the seam is not ruled out by the recurrence, and a match cannot be inferred from the surviving jets.

## 4. Direct expression in the extended (PC1) coordinates

For direct comparison take the dimensionless physical complex coordinate in (PA2) and extend the (PC1) straightening by writing the wall to order nine as
\[
    Z_0(\tau)+(1+i)a_4\tau^4+(1-i)c_6\tau^6+i f_7\tau^7
                        +(1+i)e_8\tau^8+i g_9\tau^9+O(\tau^{10})
\]
with a real parameter \(\tau\) on the wall and real coefficients. The terms through order eight are the values on the real axis of a holomorphic polynomial commuting with the mirror. The fifth-order term is set to zero as in (PC1) since \(\mu=0\). The terms at orders six, seven and eight match successively by their nonzero imaginary coefficients, reparametrizing by the real part. At order nine only the wall discrepancy is needed.

To change to (PA2) put \(\ell=(1-i)/2\), and denote the perturbation of \(Z_0(\tau)\) by \(D_*\). Then
\[
      W=\tau+\frac{D_*}{1+\ell\tau}
                   -\frac{\ell D_*^2}{2(1+\ell\tau)^3}
                   +O(\tau^{10}) .
\]
Taking \(s=\Re W\), \(F(s)=\Im W\) gives
\[
  a_*=a_4,\quad c_*=-a_4/2-c_6,\quad
  f_*=-4a_4^2+a_4/2+c_6+f_7,\quad
  g_*=a_4^2+2a_4c_6+g_9.
\]
Thus at \(j+8\), with \(X=(j+3)(j+5)\), the exact condition in these coordinates is
\[
    g_9 X(X-8)
       -X\{3 f_7(B+K)+(a_4+6c_6)K\}
                        +2a_4(B^2-K^2-2K)=0 .                    \tag{PA4a}
\]
This identity also follows by direct inversion of monomials in the conformal chart as in (PC8). A separate finite symbolic check is supplied in `cost21-j8.py`. The analytical proof of (PA4) and (PA4a) is independent of that check.

