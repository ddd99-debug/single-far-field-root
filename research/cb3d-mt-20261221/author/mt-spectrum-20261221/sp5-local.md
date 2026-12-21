# Why a spherical arc alone admits local analytic solutions

Use the notation and the proven formulas of **sp5-circle.md**. This is a test on analytic Helmholtz germs. It neither specifies an incoming wave nor gives an exterior scattering counterexample. The two spherical sheets are subsets of the zero set; there can be other local zeros.

## 1. Local and periodic existence criteria

Fix \(K,b,c_0>0\) giving \(\alpha/\pi=p/q\) in lowest terms. For a chosen parity let the resonant degrees be the positive integers \(k\) with \(\cos(k\alpha)=0\) in the even case, \(\sin(k\alpha)=0\) in the odd case. The even case requires \(q\) even. For the odd case the resonant degrees are multiples of \(q\). When available the sequence is a single arithmetic progression of step \(q\).

For either available parity, a nonzero local analytic Helmholtz germ with that parity vanishing on both spherical sheets exists on a short arc for **every** \(q\ge5\). In the mirror-even case this means every even \(q\ge6\). For a solution on a complete periodic circular tube there is an exact additional criterion: at least one resonant degree \(k\) and one integer \(j\) must satisfy
\[
                        P_k(L,1/4-j^2;\alpha)=0.                 \tag{G1}
\]
The necessity for a periodic solution follows from §6 of **sp5-circle.md**. We prove sufficiency and the local assertion with one construction.

In the local case choose a resonant \(k\) and any complex root \(D\) of \(P_k(L,D;\alpha)\), available since (Sph7) gives positive degree when \(q\ge5\). In the periodic case use the \(D=1/4-j^2\) in (G1). For this fixed \(D\) the resonant roots in \(k\) are finite. Indeed (Sph8) with \(\gamma=-D/k^2\) gives
\[
     P_k(L,D;\alpha)=-L J_q(0;\alpha)/k+O(k^{-2}),\qquad
     J_q(0;\alpha)=(-1)^{p+1}q\cot\alpha/(2\sin\alpha)\ne0 .      \tag{G2}
\]
Take \(N\) the **largest** resonant root for this \(D\). There is a constant \(\delta>0\) with \(|P_k|\ge\delta/k\) at all later resonant degrees, by (G2) and the finitely many remaining nonzero values. Choose \(\kappa\) with \(1/4+\kappa^2=D\). The factor \(e^{\kappa y}\) is analytic on the unwrapped arc; choose \(\kappa=ij\) in the periodic case.

## 2. A convergent resonance construction

For each \(k\ge N\) let \(G_k(w,z)=w^k\sum_{i,j\ge0}c^{(k)}_{ij}w^i z^j\), with \(c^{(k)}_{00}=1\), all other pure coefficients zero, and the mixed coefficients given by (Sph4) with \(n=k\). For a fixed \(B>1\) sufficiently large, uniformly in \(k\),
\[
      \sum_{i+j=r}|c^{(k)}_{ij}|\le B^r/(k+r)\qquad(r\ge1).       \tag{G3}
\]
In fact this sum vanishes at \(r=1\). For \(r\ge2\) the denominator \((k+i)j\) is at least \(k+r-1\) when \(i,j\ge1\). The sum of the absolute potential coefficients of total degree \(h-2\) is bounded by \(v_h=C_{L,D}(h+1)^3\) for \(h\ge2\). By induction the numerator sum is bounded by \(\sum_{h=2}^r v_h B^{r-h}\), using the weaker bound \(B^s\) also at \(s=0\). Choose \(B\) with \(2\sum_{h\ge2}v_h B^{-h}\le1\). This proves (G3), hence convergence on a common small bidisk.

Write \(\mathcal S G_k=(G_k(w,z)+G_k(z,w))/2\) or \((G_k(w,z)-G_k(z,w))/(2i)\) according to parity. Let \(\beta_{k,r}\) be the coefficient of radial power \(k+r\) on the diameter of angle \(\alpha\) in \(\mathcal S G_k\). Thus \(\beta_{k,0}\) is \(\cos(k\alpha)\) or \(\sin(k\alpha)\); every nonzero such value has magnitude bounded below by a fixed positive constant by rationality of the angle. Also \(|\beta_{k,r}|\le B^r/(k+r)\) for \(r\ge1\). Seek the meridian germ \(\sum_{k\ge N} a_k\mathcal S G_k\); its trace equations are
\[
                   \sum_{k=N}^l a_k\beta_{k,l-k}=0
                                      \qquad(l\ge N).            \tag{G4}
\]
At the first resonance set \(a_N=1\). At every block beginning at \(r=N+tq,\ t\ge0\), the equation of degree \(r\) is already satisfied by the preceding block (and trivially for \(r=N\)). Solve the following \(q-1\) nonresonant equations by substitution in terms of \(a_r\):
\[
  a_{r+h}=u_h a_r+v_h',\qquad |u_h|\le C/r,\quad
  |v_h'|\le C\Theta_r/r,\qquad
  \Theta_r=\sum_{k=N}^{r-1}|a_k| B^{r-k},\qquad 1\le h<q .
\]
Indeed the earlier-block source at step \(h\) is bounded by \(B^h\Theta_r/(r+h)\). The contributions of the current block that precede its diagonal term have coefficients at most \(B^q/r\). Divide by the fixed positive lower bound of the diagonal and induct over the bounded number \(q-1\) of steps.

At the next resonance the pure coefficient \(a_{r+q}\) has multiplier zero. The resulting equation is
\[
       M_r a_r+E_r=0,\quad |E_r|\le C\Theta_r/r,\quad
       M_r=\beta_{r,q}+\sum_{h=1}^{q-1}u_h\beta_{r+h,q-h}.
\]
Here \(M_r\) is exactly the trace response from the single incoming pure coefficient at degree \(r\) with the intervening nonresonant equations solved. By (Sph4)–(Sph6) it is \(P_r\) times the removed factor of magnitude \(\sin\alpha\). For the first block both terms are zero. Thereafter \(|M_r|\ge\delta\sin\alpha/r\), so the equation uniquely determines \(a_r\) with \(|a_r|\le C\Theta_r\). All \(a_{r+h}\), \(0\le h<q\), enjoy the same bound for these later blocks. Consequently
\[
     \Theta_{r+q}=B^q\Theta_r+\sum_{h=0}^{q-1}|a_{r+h}|B^{q-h}
                     \le C'\Theta_r\qquad(r>N).
\]
The first block is fixed and finite. These estimates prove at most exponential growth for all \(a_k\).

By (G3) the series converges normally on a sufficiently small bidisk, with derivatives converging on smaller ones. It solves (Sph3) with scalar \(D\) and both zero traces by (G4) and parity. The leading coefficient is nonzero. Multiply by \(e^{\kappa y}/\sqrt\rho\) and set \(z=\bar w\) for the actual meridian variables. This is an analytic Helmholtz solution on the specified arc or full tube. If a real field is desired take a nonzero real phase projection, for example the real part after normalizing the angular factor at an interior azimuth. Thus even for a prescribed \(K>0\) one cannot derive absolute **local** exclusion from the two spherical sheets for every rational tilt.

## 3. An explicit periodic test at the first even denominator beyond four

For \(\alpha=\pi/6\), \(q=6\), \(n\equiv3\bmod 6\) in the even sector, one has
\[
 P_n(L,D;\pi/6)
     =\frac{3\sqrt3\,nL}{(n+1)(n+2)(n+4)(n+5)}
         \left[D+\frac43 L-2(n+3)^2+4\right].                   \tag{G5}
\]
Here is a direct check. The only possible monomials are \(L,LD,L^2\) by the counting of §3 of **sp5-circle.md**. Write \(B_n=(n+1)(n+2)(n+4)(n+5)\). The \(LD\) coefficient is \(3\sqrt3\,n/B_n\) by (Sph7). The single \(L\) step gives, upon division by \(\sqrt3\),
\[
        \frac1{n+1}+\frac2{n+2}-\frac4{n+4}-\frac5{n+5}
                        =-3n[2(n+3)^2-4]/B_n.
\]
For \(L^2\) one contribution is the \(LD\) calculation with the constant radial \(D\) step replaced by the constant \(L\) step. The remaining terms use two steps from \(2L(w+z)\). In shifted degree three this forces the pure correction \(h_{30}=L n/[2(n+1)(n+2)]\) by (Sph5). The two-step mixed terms and this pure correction give the additional \(L^2\) coefficient, divided by \(\sqrt3\),
\[
   \frac2{(n+2)(n+4)}-\frac1{2(n+1)(n+2)}
       -\frac{n}{2(n+1)(n+2)}
                       \left(\frac2{n+5}+\frac1{n+4}\right)=\frac n{B_n}.
\]
Steps of opposite angular sign that give zero difference of powers have zero trace multiplier. This proves (G5).

Take \(b=\sqrt{813}/(4K)\), \(c_0=\sqrt3\,b\), \(L=813/16\), \(D=1/4\). Then \(n=3\) is a root and no later resonant degree is. The construction of §2 produces an exact real analytic mirror-even solution, independent of \(y\), vanishing on both spherical sheets around **the complete circle**. It is entirely compatible with the finite angular spectrum theorem. In particular it cannot coincide with the total or fixed real projection of the prescribed transversely propagating plane-wave scattering experiment on any open exterior patch. This example is a local Helmholtz test, without an outgoing exterior or physical incident field.
