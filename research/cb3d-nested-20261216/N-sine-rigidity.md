# N402. A single growing plane and one actual sine term determine the displacement completely

Use physical arguments $a=\rho+iz$, $t=-\rho+iz$, $v=t-a$. For a sign put $h=\pm k/2$ and $\kappa=2h$. Write
\[
            P_a(v)=\sqrt v\,e^{h(v+2a)},\qquad
            D_a(v)=\sqrt v\,f_a(v),\qquad f_a(v)=S_{-h}(a,a+v).
\]
Here $S_{-h}$ is the **entire sine term only** of the opposite entry of the actual axial wave, on the original unit-plane normalization of NNT42 and NAG-04. The square root factors record local determinations. No decaying plane is included in $D_a$.

Suppose on an open disk a nonconstant holomorphic $u(v)$ and constants $\theta,\beta\ne0$ satisfy
\[
              P_a(v)=\theta P_c(u),\qquad D_a(v)=\beta D_c(u).
                                                                  \tag{1}
\]
Then $u=v$ and $a=c$. This applies for any limiting low arguments, even inside the omitted set, as identities of the indicated entire factors. The reversed plane relation is not required. It also applies with $a=c$ to rule out a nonidentity branch of the plane against the same sine profile.

## 1. The entire profiles, including exceptional arguments

For $a$ in a fixed compact set,
\[
                 \log^+ |f_a(v)|\le C(1+\sqrt{|v|}).
\]
Indeed the compact layer representation of the outgoing scatter, or its conjugate for the other entry, gives a finite rotationally invariant source. Its squared complex range is affine in $v$ for fixed $a$, with bounded coefficients on this compactum. Use the sine quotient power series. For testing nonvanishing use its angular representation in NAG-04. The angular density $H(\omega_z)$ is smooth and nonzero on an open interval. It is a nonzero constant times the source Fourier transform on the sphere (with the appropriate sign and conjugation). If identically zero the scattered far coefficient vanishes, contradicting Rellich and the nonzero Dirichlet trace of the plane. For actual nested matching one can use the inner body throughout.

In particular $f_a$ is nonzero as an entire function for **every** complex $a$. In fact if $f_a=C_0 f_c$ identically for a constant $C_0$, we have $a=c$, $C_0=1$. Take the angular representation with exponent $+ik\omega\cdot x$ by changing $\omega$ to $-\omega$ when necessary. At the points in question $\rho=-v/2$, $z=(2a+v)/(2i)$. The $j$-th Taylor derivative at zero is, up to a nonzero common normalization times $(k/2)^j$,
\[
          \int_{-1}^1 H(s)e^{kas} P_j^0(s)\,ds,\qquad
 P_j^0(s)=\int_0^{2\pi}
       (s-i\sqrt{1-s^2}\cos\varphi)^j\,\frac{d\varphi}{2\pi}.
\]
These are polynomials of exact degrees $j$. The even powers of the cosine give positive contributions to the highest coefficient and the odd ones average to zero. Thus the whole sequence tests all polynomials. Uniform polynomial density proves $H(s)(e^{kas}-C_0 e^{kcs})=0$. The nonvanishing interval gives the conclusions, including nonvanishing of $f_a$ by taking $C_0=0$.

## 2. A nonidentity plane branch

Squaring the first identity in (1) and then taking the ratio of the identities gives
\[
     u e^{\kappa u}=\lambda v e^{\kappa v},
     \qquad e^{-hv} f_a(v)=C_1 e^{-hu} f_c(u),                       \tag{2}
\]
for fixed nonzero constants. Different determinations of a square root can be absorbed in $C_1$. If $w=u-v$ is constant, the first equation forces $w=0$. Otherwise
\[
                    v=\frac{w}{\lambda e^{-\kappa w}-1},\quad
                    u=v+w .
\]
The second equation of (2) thus holds as a holomorphic identity on the entire $w$ plane off the discrete denominator zeros, by the open mapping and identity theorems. Prescribe $u$ large on the real ray $\kappa u<0$, and take $v$ by the inverse of $v e^{\kappa v}$ at zero with target $u e^{\kappa u}/\lambda$. Then $v\to0$, $w\ne0$, and the displayed parametrization applies. Hence $|f_c(u)|\le C e^{hu}$ on this ray.

This decay is impossible for a nonzero entire function with the growth of §1. Take $g(z)=f_c(-\operatorname{sgn}(h) z^2)$. It has log upper bound $C(1+|z|)$ and $\log|g(x)|\le C-|h|x^2$ on the real line. At a fixed point in the upper half-plane where $g$ is nonzero, use the subharmonic estimate on the upper half-disk of large radius $R$. The semicircle mass is $O(1/R)$ by scaling and the harmonic function vanishing on the flat side near its center. The real interval $[R/4,R/2]$ has mass at least $c/R$ by the same scaling and the strictly positive inward derivative of its harmonic measure at the center of the flat side. These derivative statements also follow by odd reflection and the first nonzero homogeneous harmonic term, which must have degree one by positivity. The resulting log upper bound is $O(1)-c'R$, impossible. Harmonic majorants justify the upper inequality also at zeros. Thus only $u=v$ remains, and §1 gives $a=c$.

Pure illumination enters twice. The isolated exponential in (1) is the actual incident term. The opposite residual extracted by a change of turn is the sine transform of the compact source, with its square-root growth and angular interval. A general smooth incident belt contributes to that change of turn and need not have this growth. This lemma requires a genuine simultaneous comparison of the two indicated terms; equality of the leading growing terms alone has many nonidentity branches.
