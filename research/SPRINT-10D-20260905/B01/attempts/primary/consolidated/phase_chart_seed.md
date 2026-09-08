# Explicit seed and coordinate convention

All local constructions below are auxiliary to the unchanged terminal problem. Work first at wavenumber one and put
\[
 P=\frac{-15+\sqrt{160\pi^2-375}}4,\quad
 a=-\pi+\sqrt{\pi^2+P},\quad b=a+2\pi,\quad \rho=a/b.
\]
Then $P=ab>0$, $0<a<1$, $b>6$, and
\[
 2P^2+15P+75-20\pi^2=0.
\]
For example $3<\pi<22/7$ makes $P<25/4<2\pi+1$, proving $a<1$ directly from its definition. Define $j_\ell=\operatorname{Re}h_\ell$ and $y_\ell=\operatorname{Im}h_\ell$ on the positive real axis and extend them holomorphically. The functions $j_\ell$ are the regular radial solutions: cancellation of the negative powers in the explicit formula gives their convergent regular series starting with $r^\ell/(2\ell+1)!!$. Define
\[
 f_\ell(r)=j_\ell(r)y_\ell(a)-y_\ell(r)j_\ell(a),\qquad
 Y=P_3(\mu),\quad U_0=\gamma[f_0+i v f_3Y],
\]
where $v$ is any fixed real number and $|\gamma|=1$. Both $f_0$ and $f_3$ vanish at $a,b$. Here is a direct check of the only resonance needed. The finite formula gives
\[
 j_3(s)=\frac{A(s)\sin s-B(s)\cos s}{s},\quad
 y_3(s)=\frac{-A(s)\cos s-B(s)\sin s}{s},
\]
where $A(s)=(15-6s^2)/s^3$ and $B(s)=(15-s^2)/s^2$. Since the endpoint trigonometric factors agree,
\[
 A(a)B(b)-A(b)B(a)=\frac{3(b-a)}{a^3b^3}
 [75-5(a^2+b^2)+25ab+2a^2b^2]=0.
\]
The last equality follows from $a^2+b^2=4\pi^2+2P$ and the quadratic identity for $P$. This proves the degree-three resonance. Degree zero follows from $b-a=2\pi$.

The positive flux identity proved above is exactly $j_\ell y_\ell'-j_\ell' y_\ell=r^{-2}$. Hence $f_\ell'(a)=-a^{-2}$. At a resonant degree $h_\ell(b)=p_\ell h_\ell(a)$ with real nonzero $p_\ell$, and the same Wronskian gives $f_\ell'(b)=-1/(b^2p_\ell)$. In degree zero $p_0=\rho$. In degree three $h_3(s)=-e^{is}(B(s)+iA(s))/s$. The two endpoint real vectors $(B,A)$ are proportional with opposite sign since $a<1$ and $b>6$, so $p_3<0$. With $\kappa=-\rho/p_3>0$, in the rotated coordinates $\widehat U=\bar\gamma U$ one obtains
\[
 g_a=c_a(1+i vY),\qquad g_b=c_b(1-i\kappa vY),\quad
 c_a=-a^{-2},\quad c_b=-(ab)^{-1}.
\]
These normal derivatives are nowhere zero on the real spheres. The real part of the rotated seed is the radial function $f_0$, with two simple roots as required below.

Each radial term has the exact decomposition
\[
 f_\ell(r)=-i h_\ell(a)j_\ell(r)+i j_\ell(a)h_\ell(r).
\]
Thus $U_0$ is a finite entire regular incident field plus a finite outgoing field. Both centered balls are admissible and have this common exterior total field under that auxiliary incidence. No identification of this finite incident sum with the coefficient-one plane wave is made. The fixed phase rotation is only a coordinate convention for taking real and imaginary components: it does not replace the physical field or alter its prescribed incoming coefficient.
