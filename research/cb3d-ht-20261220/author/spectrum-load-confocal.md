# Orthogonal circular crossings without a reflection assumption

**Author theorem for the original three-dimensional CB question.** Can the complete complex far field of one preassigned unit plane at a fixed positive frequency coincide for two different legal smooth sound-soft obstacles? We give a local classification at certain exposed circles. Neither the unrestricted CB question nor the unrestricted half-turn question is decided here.

## 1. Hypotheses and classification

Take the original conditions on both materials, their entire walls and their own exteriors. Suppose their FF4 data for the given plane agree. Suppose an exposed intersection circle is transverse and orthogonal, both walls rotate about its axis in a tube of the whole circle, the direction of incidence is not parallel to that axis, and a path of complete circles through **one** own fluid connects the local common exterior to infinity. Precisely, use the passage in §1 of [the symmetric case](spectrum-load-rigidity.md). No global or local reflection is required. Nothing is asserted about equality of fields in bounded components of common fluid.

In this note lengths are in units of the circle radius, $\kappa>0$ is the original wavenumber times that radius, $x$ is axial distance from the plane of the circle, and $\rho$ is distance to its axis. The circle is $\rho=1,x=0$. Write $c+i s$ for a unit meridian tangent to one wall in the complex coordinate $\rho+i x$. Put $z=u+i v$.

**Theorem.** Suppose $cs\ne0$. For some real $\lambda$, the two meridian arcs are exactly the two coordinate axes of the following local conformal map:
\[
 \rho+i x=F(z),\quad F(0)=1,\quad F'(0)=c+i s,\qquad
                    F''=\lambda F+i cs .                             \tag{LC1}
\]
They are confocal conics in a neighborhood of the crossing. For $\lambda=0$ they are parabolas. For $cs=0$ choose the first tangent to be radial. In that case one sheet is locally the plane $x=0$, and the other sheet is locally invariant under $x\mapsto-x$. We claim no further restriction on the second profile from this argument.

The global one-circle result of [the symmetric proof](spectrum-load-rigidity.md) uses a special orientation and opposite local graphs. There may be separate global arguments when a whole exterior envelope is rotational. The classification here concerns the germs even when symmetry is confined to one crossing and the other edges need not be circles.

**Incident-wave input.** Section 2 of that proof applies without the interchange assumption. For each $n\ge0$ use the cosine projection about the actual circle axis, measuring azimuth from the transverse projection of the incident direction. With $\tau$ the axial direction cosine and $\beta=(1-\tau^2)^{1/2}>0$, the incident contribution is a fixed nonzero multiple of $i^n e^{i\kappa\tau x}J_n(\kappa\beta\rho)$. If one real phase of the projected total vanishes locally, that identity propagates on the complete-circle passage. At the end fix $\rho$ with nonzero Bessel factor and let $x\to+\infty$. The outgoing correction decays. This rules out $\tau\ne0$ and forces the corresponding rotated incident coefficient to be real if $\tau=0$. Then the rotated scattered coefficient is real and outgoing, hence zero by spherical expansion. The incident coefficient alone cannot vanish on both transverse arcs, since one has nonzero radial derivative. Thus there are two real independent meridian germs at each $n$. This is the physical information that need not hold for a mixed-wave or local calibration. The smooth-to-analytic step uses the frozen proof R1989 under the same hypotheses explained in that §2. There is a whole locally rotating exposed crossing, and at $n=0$ the distinct orders give the nondegenerate two rows of R1989 (C).

Conjugate by $\sqrt\rho$ before passing to $z$. Set $k_*=\kappa^2$, $\gamma=1/4-n^2$. For any locally invertible analytic $F$ with $F(0)=1$, $F'(0)=c+i s$, each conjugated real solution satisfies
\[
 \Delta_{u,v} W+P W=0,\qquad
 P=J(k_*+\gamma/\rho^2),\quad J=|F'|^2,\quad \rho=\Re F .          \tag{LC2}
\]
Its leading term is harmonic, vanishes on both tangent lines and hence has even degree $m\ge2$. Two independent real solutions give two different such $m$, canceling proportional leading terms by a linear combination if needed. This holds separately at every $n$.

## 2. Selecting the conformal coordinate by the first two resonances

Initially $F$ is arbitrary except for the stated first jet. The walls are $u=h(v)$, $v=g(u)$ with $h,g$ of order at least two. Use the complex coefficient of $z^2$ in $F$ to make $h_2=g_2=0$, where subscripts on graph functions denote Taylor coefficients. Indeed a term $F'(0)a z^j$ changes these coefficients in the inverse coordinates by $-\Re(i^j a)$ and $-\Im a$ respectively. The two changes are independent for $j$ even. Write $F''(0)=\lambda+i b$ at this point.

Normalize the leading harmonic as
\[
 H_m(u,v)=-\frac{\Im (u+i v)^m}{\epsilon m},\qquad \epsilon=(-1)^{m/2}.
\]
Its $u$ derivative on $u=0$ is $v^{m-1}$, and its $v$ derivative on $v=0$ is $-\epsilon u^{m-1}$. For an even homogeneous harmonic of degree $j$ the trace coefficient on $u=0$ equals $(-1)^{j/2}$ times the coefficient on $v=0$. At degree $m+2$ the only forced interior term is the constant part of $P$ times $H_m$. A particular solution proportional to $(u^2+v^2)H_m$ vanishes on both axes. Thus the trace difference gives $h_3-g_3=0$. A change of the cubic coefficient shifts the two coefficients equally, so choose $F$ to give $h_3=g_3=0$.

At degree $m+4$ we claim
\[
                h_5+g_5+\frac{P_{uv}(0)}{12(m+1)(m+3)}=0 .         \tag{LC3}
\]
Here is the full comparison. The degree $m+1$ term is zero since it is odd harmonic and has zero axis traces. Through degree $m+2$ the terms are odd in each variable, including the homogeneous freedom at $m+2$. At $m+4$ the constant potential times the $m+2$ term and the pure quadratic terms of the potential times $H_m$ are still odd in each variable. The Laplacian on homogeneous polynomials has an inverse up to harmonic freedom preserving this parity, by double integration in $u$ with successive correction of the $v$ derivatives. These sources therefore contribute zero to the trace difference. The degree $m+3$ terms are too late to contribute after shifting a graph of order four. The remaining mixed source is $-P_{uv}(0)uv H_m$. In polar coordinates $(r,\theta)$ a particular solution is
\[
 \frac{P_{uv}(0)r^{m+4}}{4\epsilon m}
      \left(\frac{\cos((m-2)\theta)}{12(m+1)}
                          -\frac{\cos((m+2)\theta)}{4(m+3)}\right).
\]
At $u=0$ the two cosines equal $-\epsilon$ and at $v=0$ both are one. Subtracting $\epsilon$ times the latter trace gives (LC3), including the two graph terms.

For two distinct orders (LC3) forces $P_{uv}(0)=0$. Direct differentiation gives
\[
 P_{uv}(0)=-2\Im(F'''(0)\overline{F'(0)})(k_*+\gamma)
                                      +6\gamma(b-cs).
\]
In detail $J_{uv}=-2\Im(F'''\overline{F'})$, $\rho_u=c,\rho_v=-s,\rho_{uv}=-b$ and $J_u\rho_v+J_v\rho_u=-2b$ at zero. Using two azimuths gives $b=cs$ and $F'''(0)/F'(0)$ real. Replace $F$ by (LC1). This preserves the jets through order two and changes the cubic coefficient only by a real multiple of $F'(0)$, which has no effect on $h_3,g_3$. Thus in the new coordinate $h,g=O(t^4)$.

The new potential separates exactly. Indeed
\[
       F'^2=\lambda F^2+2i cs F+(c^2-s^2-\lambda).
\]
Write $F'=a+i b'$ and $D=\lambda x+cs$. Then $ab'=\rho D$, $\rho_{uv}=-D$, $J_u\rho_v+J_v\rho_u=-2DJ$, and $J_{uv}=0$. Hence $(J/\rho^2)_{uv}=0$ too. Use
\[
 P=A(u)+B(v),\qquad A_0=B_0=(k_*+\gamma)/2 .                       \tag{LC4}
\]
Here $A_j,B_j$ are local potential coefficients; they have no wall meaning.

## 3. The two independent graph equations

Let $\mathcal T_A,\mathcal T_B$ be the respective single-variable operators of [the symmetric proof](spectrum-load-rigidity.md), §3. Their kernels, normalization and integral construction there apply verbatim to every analytic one-variable potential. We use formal Taylor series only. Thus
$W=\mathcal T_{A,u}\mathcal T_{B,v} H$ with $H$ harmonic. Put
\[
 a(t)=H(0,t),\quad \tilde a(t)=H(t,0),\qquad
 b(t)=H_u(0,t),\quad \tilde b(t)=H_v(t,0).
\]
The letters $a,b$ now denote these traces. There is no parity projection. With $\epsilon_j=(-1)^{\lfloor j/2\rfloor}$, the two-dimensional real harmonic freedom in degree $j$ gives
\[
\begin{array}{lll}
 j\ {\rm even}: & a_j=\epsilon_j\tilde a_j,&
                         \tilde b_{j-1}=-\epsilon_j b_{j-1},\\
 j\ {\rm odd}:  & b_{j-1}=j\epsilon_j\tilde a_j,&
                         \tilde b_{j-1}=j\epsilon_j a_j .
\end{array}                                                       \tag{LC5}
\]
These identities follow from the real and imaginary parts of $z^j$. The leading derivatives are $b_{m-1}=1$, $\tilde b_{m-1}=-\epsilon$. In even degrees $j>m$ the derivative coefficient $b_{j-1}$ is free at its own row. Later contributions from it must be counted.

Choose an even $p\ge4$ with $h,g=O(t^p)$. The estimates around (LR10) use only the vanishing order of the graph and the PDE. In particular $a,\tilde a=O(t^{m+p-1})$, and through degree $m+p+4$ the two equations are
\[
 a+\mathcal T_B^{-1} h\mathcal T_B b=0,\qquad
 \tilde a+\mathcal T_A^{-1} g\mathcal T_A\tilde b=0 .               \tag{LC6}
\]
Here juxtaposition of a graph and an operator means multiplication by that graph. The quadratic normal Taylor term costs at least $m+3p-3$ because the second derivative at the axis is a tangential second-order operator applied to the trace. Higher terms start at degree at least $m+3(p-1)$. At even $j$ use the coefficient of the first equation minus $\epsilon_j$ times the second. At odd $j$ solve the two traces and apply (LC5).

We record explicitly the shifts needed in this calculation. Set
\[
 d=m+1,\qquad
 Y=\frac1d-\frac1{d+p},\quad X=\frac1d-\frac1{d+p+2},\qquad
 Z=\frac{p}{d(d+2)(d+p)(d+p+2)} .
\]
Use $C_j^V(l,q)=[t^{l+q+j}]\mathcal T_V^{-1}(t^q\mathcal T_V t^l)$ as in (LR9). With $l=m-1$,
\[
\begin{split}
 C_3^V(l,p)&=-V_1Y/4,\qquad C_2^V(l,p+1)=-V_0Y/2,\\
 C_3^V(l,p+2)&=-V_1 X/4,\qquad C_2^V(l,p+3)=-V_0 X/2,\\
 C_5^V(l,p)&=-\frac{pV_3}{8(p+2)}X+\frac{p-2}{8}(V_3+V_0V_1)Z,\\
 C_4^V(l,p+1)&=-\frac{(p+1)V_2}{6(p+2)}X+
                     \frac{p-2}{8}(\tfrac23 V_2+V_0^2)Z .           \tag{LC7}
\end{split}
\]
The last line is additional to (LR6)–(LR9). The degree-three kernel term is $-V_2\xi^3/6+V_0^2\xi^2\eta/4$. Its integrals against the odd and even monomials give
\[
\begin{split}
 T_4(l)&=-\frac{V_2}{24}\left(\frac3d+\frac1{d+2}\right)
            +\frac{V_0^2}{16}\left(\frac1d-\frac1{d+2}\right),\\
 T_4(l+p+1)&=-\frac{V_2}{24}\left(\frac1{d+p}+\frac3{d+p+2}\right)
            +\frac{V_0^2}{16}\left(\frac1{d+p}-\frac1{d+p+2}\right).
\end{split}
\]
Subtract the latter from the former and further subtract
$T_2(l+p+3)C_2^V(l,p+1)$ to obtain the last line. The amplitude of the zero shift is one and the first shift vanishes for all inputs.

### 3.1. The first two rows

Write $\delta=(-1)^{p/2}$. At degree $m+p$ one gets
\[
                         h_{p+1}+\delta g_{p+1}=0.                 \tag{LC8}
\]
At degree $m+p+2$ one gets
\[
 0=h_{p+3}-\delta g_{p+3}
       -\frac Y4\left[B_1h_p-\delta A_1g_p+2(A_0+B_0)h_{p+1}\right].
                                                                    \tag{LC9}
\]
To see all feedback terms, $b_{m+1}$ multiplies (LC8) and thus contributes zero. The first odd feedback comes from $j=m+p-1$. By (LC5) it has
\[
 a_j=-h_p,\quad \tilde a_j=\epsilon g_p,\qquad
 b_{j-1}=-j\delta g_p,\quad \tilde b_{j-1}=j\epsilon\delta h_p .
\]
Its first possible contribution is at degree $m+2p-2$. There the two contributions to the trace difference cancel, since $\epsilon_{m+2p-2}=-\epsilon$. This matters at $p=4$ in (LC9).

Two distinct $m$ force the constant and bracket of (LC9) to vanish separately for every selected $n$. At zero the two potential derivatives are
\[
 A_1=2c[(\lambda+s^2)(k_*+\gamma)-\gamma],\qquad
 B_1=2s[(\lambda-c^2)(k_*+\gamma)+\gamma].
\]
Since $k_*>0$, the two independent affine functions $k_*+\gamma,\gamma$ give
\[
 s h_p+\delta c g_p=0,\qquad
 h_p=Kc,\quad \delta g_p=-Ks,\quad
 h_{p+1}=-Kcs(2\lambda+s^2-c^2)                                  \tag{LC10}
\]
for a real coefficient $K$.

### 3.2. The third row and its low-degree effects

At degree $m+p+4$ the free $b_{m+3}$ multiplies (LC8) and $b_{m+1}$ contributes (LC9) with $m+2$ in place of $m$. Both contributions vanish because the two terms of (LC9) vanish separately. For $p\ge8$ odd feedback starts later. At $p=6$ its first contribution cancels by the same degree-$m+2p-2$ cancellation. At $p=4$ the full extra contribution is
\[
         2(g_4h_6+h_4g_6)-2 X(A_0+B_0)h_4g_4.                      \tag{LC11}
\]
In detail the $j=m+3$ odd derivative coefficients above contribute
\[
 -(m+3)\left[g_4(h_6+h_4 C_2^B(m+2,4))
                  +h_4(g_6+g_4 C_2^A(m+2,4))\right].
\]
For $j=m+5$ the traces are
\[
 a_j=-h_6-h_4 C_2^B(m-1,4)-b_{m+1}h_4,\quad
 \tilde a_j=\epsilon[g_6+g_4 C_2^A(m-1,4)-b_{m+1}g_4].
\]
Their derivative contributions after (LC5) cancel the $b_{m+1}$ terms against each other, leaving
\[
 (m+5)\left[g_4(h_6+h_4 C_2^B(m-1,4))
                  +h_4(g_6+g_4 C_2^A(m-1,4))\right].
\]
The sum gives (LC11). No other odd derivative can enter before the target row.

With this accounting, (LC7) gives the third row in the form
\[
 0=C-X D_n+\frac{p-2}{8} Z I_n,                                    \tag{LC12}
\]
where
\[
\begin{split}
 C&=h_{p+5}+\delta g_{p+5}+\mathbf 1_{p=4}\,2(g_4h_6+h_4g_6),\\
 D_n&=(B_0 h_{p+3}+\delta A_0g_{p+3})/2+
           (B_1 h_{p+2}+\delta A_1g_{p+2})/4\\
    &\quad+\frac p{8(p+2)}(B_3 h_p+\delta A_3g_p)
          +\frac{p+1}{6(p+2)}(B_2-A_2)h_{p+1}
          +\mathbf 1_{p=4}\,2(A_0+B_0)h_4g_4 ,\\
 I_n&=h_p(B_3+B_0 B_1)+\delta g_p(A_3+A_0 A_1)
                      + h_{p+1}[\tfrac23(B_2-A_2)+B_0^2-A_0^2].
\end{split}
\]
Crucially $C$ does not involve $n$, and none of these three coefficients depends on $m$.

## 4. A sign independent of the coordinate family

The substitution (LC10) into $I_n$ eliminates the free parameter $\lambda$:
\[
                    I_n=Kcs(\gamma^2+2\gamma-k_*^2).               \tag{LC13}
\]
To check this cancellation, the needed intermediate identities are
\[
\begin{split}
 cB_1-sA_1 &=2cs(\gamma-k_*),\\
 B_2-A_2 &=\gamma(4\lambda+6s^2-3)-2k_*\lambda,\\
 cB_3-sA_3 &=2cs\gamma+\tfrac23 cs(2\lambda+2s^2-1)(B_2-A_2).
\end{split}
\]
For example all three follow by the following degree-three substitution. For $e=1,i$ respectively put $a=c+i s$, $b=\lambda+i cs$. The coefficients of $\rho$ on $z=et$ are $1,r_1,r_2,r_3$, where $r_1=\Re(ea)$, $r_2=\Re(e^2 b)/2$, $r_3=\Re(e^3\lambda a)/6$. Multiply
\[
 |a+e b t+e^2\lambda a t^2/2+e^3\lambda b t^3/6|^2
 \left[k_*+\gamma\{1-2r_1t+(3r_1^2-2r_2)t^2
             +(-4r_1^3+6r_1r_2-2r_3)t^3\}\right]
\]
and retain the three positive degrees, which are $A_j$ and $B_j$ respectively. Use $c^2+s^2=1$ and $2A_0=2B_0=k_*+\gamma$.

Now $y=d(d+p+2)>0$ takes distinct values for distinct even $m$. Multiply (LC12) by $y(y+2p)$ to get
\[
       C y(y+2p)-(p+2)D_n(y+2p)+\frac{p(p-2)}8 I_n=0 .             \tag{LC14}
\]
At each azimuth this polynomial has the two distinct positive roots forced by the true plane. If $Kcs\ne0$, its values at $y=-2p$ for $n=1$ and sufficiently large $n$ are nonzero and have opposite signs by (LC13). Thus it must be quadratic at both indices. Its leading coefficient $C$ is fixed, which makes its sign at a negative argument the same at both indices. This contradiction proves $Kcs=0$.

For $cs\ne0$, start at $p=4$ and apply the argument for each even $p$. Equations (LC8) and (LC10) then give $h_p=g_p=h_{p+1}=g_{p+1}=0$. Induction and analyticity prove (LC1).

To describe the coordinate lines, if $\lambda=0$ then $F$ is quadratic and completing the square gives the common focus $i(c^2-s^2)/(2cs)$ on the axis. For $\lambda\ne0$, $F+i cs/\lambda$ is a linear combination of $e^{\sqrt\lambda z}$ and $e^{-\sqrt\lambda z}$, using an imaginary square root when $\lambda<0$. When both coefficients are nonzero it is a constant times a translated $\cosh$ in that variable. The real and imaginary coordinate lines are confocal conics by $\cosh(a+i b)=\cosh a\cos b+i\sinh a\sin b$. When one coefficient is zero the coordinates are the polar degeneration, a circle and a line through its center. Degenerate conics are included in the coordinate description.

## 5. The axial and radial tangents

Choose $c=1,s=0$. Then $F$ is real on the real axis, $P(u,v)$ even in $v$ and $B$ even. The transform $\mathcal T_B$ preserves parity, as follows either from its kernel or by induction on the input monomial using the intertwining relation and the two initial data. We prove $g=0$ and $h$ even. This is the only case in which the sign argument alone loses information.

Suppose by induction that $g=O(t^p)$ and the odd part $h_o=O(t^{p+1})$ for an even $p\ge4$. This holds at four, since $h,g=O(t^4)$. The even part $h_e$ may have started at degree four regardless of $p$. We claim that (LC8) remains exact, and (LC9) has only the extra summand
\[
                         (4-p)\delta\,g_p h_4 .                     \tag{LC15}
\]
The extra summand is independent of $m$.

In detail, write $W=\phi+\psi$ with $\phi$ odd and $\psi$ even in $v$. Both satisfy (LC2). Since $W(t,g(t))=0$, $\psi(t,0)=O(t^{m+p-1})$, and $\partial_v\psi(t,0)=0$. Thus $\psi$ starts at that same order or higher by the equation. Up to and including degree $m+p+2$ the axis-$v=0$ trace equation is
\[
               \psi(t,0)+g(t)\partial_v\phi(t,0)=0 .
\]
Indeed the omitted quadratic term starts at $m+3p-3$, as do the cubic and later terms or higher. At $u=h(v)$ take only the even part in $v$. Through the same degree this gives
\[
         \psi(0,t)+h_e(t)\partial_u\psi(0,t)
                              +h_o(t)\partial_u\phi(0,t)=0 .
\]
For the omitted terms, two powers of $h_e$ on $\psi$ cost at least $m+p+5$. The first even output with two graph factors on $\phi$ must contain $h_e h_o$, of degree at least $p+5$, before the derivative of order at least $m-2$ in the Taylor grading. The higher terms start later. These estimates give the stated equations with the potentials and angular weight retained.

Transform back on both axes by $\mathcal T_A^{-1},\mathcal T_B^{-1}$ as in (LC6). The terms involving $g$ and $h_o$ with the leading coefficient and the free even degrees give (LC8) and (LC9) without the $B_1h_p$ term, since $B_1=0$. The even $h_e$ multiplying a derivative of $\psi$ can only contribute through $h_4$ and the leading odd-degree harmonic coefficient $b_{m+p-2}=-(m+p-1)\delta g_p$. In the other trace, the only additional odd-degree coefficient entering through $g_p$ is $\tilde b_{m+2}=(m+3)\epsilon h_4$ from $a_{m+3}=-h_4$. These two terms at degree $m+p+2$ contribute
\[
 -(m+p-1)\delta h_4g_p+(m+3)\delta h_4g_p,
\]
which proves (LC15). For this calculation, the low-order trace $a_{m+3}=-h_4$ is from the full wall equation, including its odd part. Higher even coefficients of $h$ cannot enter the two rows.

Two distinct $m$ again force the bracket in (LC9) to vanish. At $c=1,s=0$, $A_1=2[\lambda(k_*+\gamma)-\gamma]$ and $B_1=0$. The bracket with two distinct $n$ therefore gives $g_p=h_{p+1}=0$. Equation (LC8) gives $g_{p+1}=0$. Induction and analyticity finish the stated classification because complex conjugation of $z$ is reflection $x\mapsto-x$ in the physical meridian.

If in addition a path of complete circles simultaneously allows both signs of $x$ in the common analytic continuation from the planar patch to the end, this last case is impossible. More precisely, require the zero germ at the plane to extend as one Helmholtz solution on a reflected-pair neighborhood, with both resulting meridian continuations along a common path to the actual projected exterior totals at the end. Local Dirichlet reflection makes the solution odd in $x$ near the plane. Continuing the odd identity along that path would require the sum of the two projected incident terms, proportional to $J_n(\kappa\beta\rho)\cos(\kappa\tau x)$, to decay at fixed suitable $\rho$ as $x\to+\infty$. This is impossible. This additional path is not assumed in (LC1).

## 6. Limits of the test

The proof constrains two locally rotating **full** wall sheets from the true field, including independent changes to their curvatures and higher jets. The analytic coordinate axes in (LC1) permit many local modes by separation. This is consistent with the proof, which gives a necessary geometry. Realization of such modes by the prescribed pure plane on arbitrary globally joined faces does not follow. Neither passage of complete circles nor rotation of the walls in a whole tube is a general CB hypothesis. The argument leaves general nonrotating, nonorthogonal and inaccessible crossings open.

## 7. Arithmetic crosschecks

The [exact arithmetic script](spectrum-load-confocal.py) integrates the homogeneous PDE polynomial rows directly in $u$, then solves the two raw graph trace equations. It uses independent harmonic freedoms in every degree and no transmutation operator or interchange projection. It checks 8 samples for (LC3), 96 for (LC12)–(LC14), and 48 for (LC15) with rational data. These are reproducibility checks of the algebra. The proof covers arbitrary degrees. An initial axial test incorrectly introduced a degree-five odd coefficient of $B$ beyond the leading coordinate expansion and gave a counterterm at $p=8$. This illustrates the need for the **entire** even potential in §5. The script now imposes that parity in the axial samples, as (LC1) requires. No independent full-chain adjudication is claimed.
