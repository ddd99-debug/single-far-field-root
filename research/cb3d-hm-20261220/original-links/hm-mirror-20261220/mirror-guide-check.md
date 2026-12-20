# HM95. Author cross-check of the finite stepped chamber

**Scope.** I checked [guide-pole.md](../hm-20261220/guide-pole.md) and [guide-plane.md](../hm-20261220/guide-plane.md) through the step with an actual finite straight sleeve, including the full angular space. The passage to a smooth legal housing lies outside this calculation. I found no obstruction to the real crossing or the strict plane gap on the step. In using (L7) I require $\gamma\ne0$. The two exponentials of the threshold channel coalesce at zero and would then miss a linear solution in a finite sleeve. Every point used to solve (L9) and its local complex neighborhood satisfy this restriction. The threshold evaluations in (L3)–(L6) are regular operator values or limits.

This check includes an independent derivation of (L5) on energy data, an open-end flux test of the signs in (L8), and a proof of simplicity for the actual truncated pencil at a tuned step. Simplicity is stronger than uniqueness of the local pole branch.

## 1. Channels and the negative end

Use the notation of the two source files. The signed radial normalization $\phi_j=J_0(\rho_j r)/(\sqrt{\pi}J_1(\rho_j))$ in [mirror-hm95.md](mirror-hm95.md) gives $|T_{21}|>0.0018$ on the radial space. The weight is for area measure on the unit disk. Switching a radial basis sign changes $T_{21}$ and $h_{12}$ together. The full open-end operator commutes with rotations, so its radial inverse is this same inverse. In particular $s=2bT_{21}\ne0$ in the full calculation.

There is no accidental additional threshold. At $\rho_2\in(5,6)$ the Bessel recurrence gives $J_1\ne0$ by uniqueness of the radial ODE and, relative to $J_1$, the factors $2/x$, $8/x^2-1$, $48/x^3-8/x$ and $384/x^4-72/x^2+1$ at orders two through five. The last factor is increasing on this interval and is negative even at $6$. All these factors are nonzero there. Orders at least six have squared eigenvalue at least $36$ by the angular energy alone. The set $O$ of strictly open modes at the threshold is finite. I use $A=O\setminus\{1\}$ for its nonradial part and $C$ for all modes strictly closed at the threshold. Write $X$ for the full trace space with weights $\rho_j$ and $X'$ for its dual. The trace calculation in mirror-hm95.md applies mode by mode to the full basis, without a rotation constraint. On either face of a cut the data in $X$ lift to $H^1$ with zero side using separated decaying extensions and a fixed cutoff. This permits testing the flux equality in $X'$.

At the negative end, for given aperture trace $f$ extend it by zero on the plane. With $\Phi_k(X)=e^{ik|X|}/(4\pi|X|)$ the outgoing field in $x<0$ is
$$
             2\partial_x\int_D\Phi_k(x,u-v)f(v)\,dv .
$$
The sign follows directly from differentiation of the Fourier multiplier $e^{xm}/(2m)$ for $x<0$, $m=\sqrt{|\xi|^2-k^2-i0}$. Thus the outward derivative is $Mf$. As a further check of analytic continuation, the difference $M(k)-M(k_0)$ is the integral operator with kernel
$$
       2\partial_x^2(\Phi_k-\Phi_{k_0})(0,u-v).
$$
The leading $1/R$ terms cancel, the constant term differentiates to zero and the second derivatives of the remaining $O(R)$ terms are bounded by $C/|u-v|$ for $x$ near zero, uniformly on compact frequency sets. This integrable majorant permits the limit from $x<0$ and gives a holomorphic $L^2(D)$ difference by the Schur estimate. The outgoing truncated Dirichlet inverse at a real $k_0>0$ is unique by odd reflection and radiation, with analytic inverse nearby as in oblique.md. This identifies the analytic aperture map even across the real frequency.

The form of $M+B$ at threshold is coercive on the closed component, and adding real energy on the finite complement gives a coercive form. Strict negativity of $\Im(f,Mf)$ for $f\ne0$ follows from the open Fourier disk because the zero extension has an entire transform. Hence $T(\gamma)$ exists analytically near zero. In the radial real basis $M$ and $B$ are transpose symmetric, so $T$ is transpose symmetric. With $w$ incident in the sleeve and $a$ moving away from the aperture, the derivative equation gives
$$
 M(a+w)=B(w-a),\qquad a=Rw,\qquad R=-I+2T(\gamma)B .
$$
When $w$ is supported in $O$ at threshold, $a+w=2T B w\ne0$ for $w\ne0$. Taking the imaginary part at the aperture gives the exact weighted strict contraction on $O$ in guide-plane.md. Its norm is strictly less than one by compactness of the unit sphere of this finite-dimensional space. In the radial sector this gives $|r|<1$. The same sign applied to $(M+B)T\phi_2=\phi_2$ gives $\Re d=2\Im T_{22}>0$.

## 2. Direct energy derivation of cap conversion

Use $\sigma=x-H$ and $f_t=\ell+t h$. For small real $t$, solve on $0<\sigma<f_t$ with Dirichlet side. In the **Dirichlet top** problem the bottom condition is $(-\partial_\sigma+B)U=F$. At $(\gamma,t)=(0,0)$ its homogeneous separated modes are multiples of $e^{b_j\sigma}$, including the constant in mode two, and none survives the top. Its form satisfies a Gårding inequality by $\Re B\ge0$ there. Smooth vertical pullback by $\sigma\mapsto\sigma+t\chi(\sigma)h(u)$ with $\chi=1$ near the top and zero near the bottom gives an analytic inverse in both parameters by the norm series. Denote the bottom trace map by $N_t:X'\to X$.

For the actual field $V$ with (L1) as top condition let the bottom condition be
$$
                  (-\partial_\sigma+B)V=2B p,\qquad p\in X .
$$
Here $p$ denotes an incident amplitude on this cut only. For fixed real $t$ and small complex $\gamma$ the cap operator is Fredholm of index zero. For the real drift $b_f=\nabla f_t$ supported away from the rim, the real part of the boundary pairing with $\zeta=V|_{f_t}$ is $\tfrac12\int\operatorname{div} b_f\,|\zeta|^2$. This is a compact trace cost, by the $H^{1/2}$ trace bound and compactness into $L^2$. The high bottom coefficients have positive real part and the remaining finite set costs only a compact form. These bounds and a positive volume shift give coercivity.

For every such solution set
$$
                  U(\sigma,u)=\int_{f_t(u)}^\sigma V(v,u)\,dv.
$$
It belongs to $H^1$ by integrating at fixed $\sigma$ with the endpoint correction $-\partial_j f_t\,\zeta$ in a tangential derivative. Its top trace vanishes. Near the side the top is flat, so $U$ has zero side trace. The residual $Z=(\Delta+k^2)U$ is independent of $\sigma$ since $U_\sigma=V$. To justify the trace calculation without assuming extra boundary regularity, integrate from a fixed lower interior section locally, or regard $Z$ as a distribution in $u$. On the graph $f_t-\delta$ the identity is
$$
 (\Delta_u+k^2)U(f_t-\delta,u)=
 Z+\operatorname{div}_u\big(b_f V(f_t-\delta,u)\big)
     - (V_\sigma-b_f\cdot\nabla_u V)|_{f_t-\delta}.
$$
Indeed the identity follows for a primitive from a fixed interior level by ordinary differentiation, and adding a distribution independent of $\sigma$ changes the two sides equally. On compact subdisks the traces converge in $L^2$ as $\delta\downarrow0$. Conormals converge in distributions by Green testing against a fixed extension of each smooth compactly supported test, constant in the vertical coordinate near the graph. The top condition (L1) now gives $Z=0$ on every such subdisk. This argument accounts for the residual term before concluding that the primitive is Helmholtz.

In the straight collar one has $V_j=U'_j$ and $V'_j=b_j^2 U_j$ mode by mode, with primes in $\sigma$. At the bottom,
$$
 -V'_j+b_j V_j=-b_j(-U'_j+b_j U_j)=2b_j p_j .
$$
At $\gamma\ne0$ sufficiently small every $b_j\ne0$, so the Dirichlet top problem for $U$ has bottom load $-2p$. This equality is in $X'$ by the mode equations and density. Homogeneous $p=0$ gives $U=0$ and $V=0$, proving invertibility of the actual cap operator. For arbitrary $p$,
$$
  U|_0=-2N_t p,\qquad V|_0=2p+B U|_0,\qquad
  Pp=V|_0-p=p-2BN_t p.
$$
Thus (L5) follows directly for energy solutions. This also supplies analytic solution operators for $V$ locally at every tuned point off threshold, by invertibility. The argument does not need an inverse for the oblique cap at the threshold itself.

For uniform estimates use $P(\gamma,0)=e^{-2B\ell}$ by the flat calculation. The difference of the two Dirichlet cap solutions with the same load has coefficients $c_j e^{b_j\sigma}$ in a fixed lower collar. On an interval $[d,2d]$ there, its volume bound gives
$$
 \sum_{j\in C}|c_j|^2 e^{2d\Re b_j}\le C_d\|F\|_{X'}^2 .
$$
Uniformly for small complex parameters, $\Re b_j\ge c\rho_j$ on $C$. Hence the tail of $B(N_t-N_0)$ tends to zero in norm $X'\to X$, including all angular multiplicities, and finite output projections give analyticity. For the variation of $N_t$ on input $p$ the unperturbed primitive with load $p$ has derivative $-e^{-B\ell}p$ at the top, as follows from the scalar ODE, also by the limit at $b_2=0$. The first shape derivative has top value $h e^{-B\ell}p$ and homogeneous bottom condition. Thus $N'_0=e^{-B\ell}h e^{-B\ell}$ and $P'_0=-2B e^{-B\ell}h e^{-B\ell}$. This calculation can first be made for finite inputs by differentiating the pullback and subtracting the displacement derivative, then extended by boundedness. In particular the momentum factor is on the **output** and the second row of the change is $O(\gamma t)$.

## 3. Closed tail and low block

Write the sleeve field as $e^{-Bx}a+e^{-B(H-x)}c$. Its two cut values have modal coefficient matrix with diagonal entries one and off-diagonal entries $e^{-b_j H}$. For all closed modes that matrix has uniformly bounded inverse for large $H$. Recover the finite remaining coefficients directly by the scalar ODE since $b_j\ne0$ at the parameters used. This avoids any claim that the cut values suffice at a standing-wave phase. Conversely $a,c\in X$ give a finite-energy field since the high exponential has squared integral bounded by $C/\rho_j$ and differentiated cost bounded by $C\rho_j$. At the cap cut the incoming vector is $p=E_H a$ and $c=Pp$. At the aperture $w=E_H c$ and $a=Rw$. Equality of the weak derivatives there and at the cap cut follows by these two reflection equations. Gluing the local forms on the two interfaces tests the whole stepped domain since the traces at the cuts belong to $X$. All genuine boundary edges are retained, with no boundary term on the artificial cuts.

For fixed bounded complex scaling parameters of (L9), $E_H$ is bounded on $X$ and $\|E_H|_C\|=O(e^{-cH})$. The block columns from $C$ of $R E_H P E_H$ are therefore exponentially small in operator norm and all other columns bounded. Eliminate $C$ by the inverse series. The total feedback error on the finite rows is $O(e^{-cH})$. Intermediate components in $C$ just before $R$ are also exponentially small by the left factor $E_H$ in $E_H P E_H$. This does not project $M$ or replace $R$ by a finite aperture model.

Put $F=I-R E_H P E_H$ after this elimination. On $O$ the leading block is $I-R_{OO}(0)\operatorname{diag}(e^{-2b_j L})_{j\in O}$. Each diagonal modulus is $1+O(\epsilon^2)$ because $\Im\sqrt{\rho_2^2-\rho_j^2+\gamma^2}=O(\epsilon^3)$ on the complex scaling sets and $L=O(\epsilon^{-1})$. The contraction in §1 gives a uniformly bounded inverse despite arbitrary open phases, even after the $O(\epsilon)$ perturbation. The aperture is rotational, so the two radial labels have zero aperture entries to and from $A$ at all small $\gamma$. At $t=0$ the flat cap preserves every channel. Consequently all entries of $F$ between $A$ and the pair $(1,2)$ are $O(\epsilon)$, and eliminating $A$ makes only an $O(\epsilon^2)$ change to the pair.

For the pair, multiplication of the two propagation factors with (L6) gives diagonal entries $\zeta^2(1-2t b h_{11})$ and $\eta^2$, and off-diagonal entries $-2t b h_{12}\zeta\eta$ and zero in row order, all to $O(\epsilon^2)$. In particular the reverse conversion costs an extra $\gamma$. With $q=h_{12}$ the ensuing reduced entries are
$$
 \begin{aligned}
 F_{11}&=1-r\zeta^2+O(\epsilon),&
 F_{12}&=2r t b q\zeta\eta-\gamma w_0\eta^2+O(\epsilon^2),\\
 F_{21}&=-s\zeta^2+O(\epsilon),&
 F_{22}&=1+\eta^2-\gamma d\eta^2+2s t b q\zeta\eta+O(\epsilon^2).
 \end{aligned}
$$
The scalar $F_{22}-F_{21}F_{12}/F_{11}$ agrees with (L8), including the signs and both occurrences of $1-r\zeta^2$. The approximations are analytic with the stated errors on every fixed larger complex scaling set, so derivatives in the scaled variables follow by Cauchy's formula.

**Second sign test.** In fact $\Re m(\zeta)>0$ on the whole unit circle. Set $\omega=\zeta^2$ and take real small $\gamma>0$. Test the radial aperture alone with $w=\phi_2+\omega a_1\phi_1,\ a=Rw$. Then
$$
 a_1=\frac{R_{12}}{1-\omega R_{11}},\qquad
 a_2=-1+\gamma m(\zeta)+O(\gamma^2).
$$
The open flux of channel 1 cancels exactly. For $g_0=a+w$,
$$
 -\Im(g_0,Mg_0)=\gamma(1-|a_2|^2),\qquad
 \frac{g_0}{\gamma}\ \longrightarrow
 2T\left(\frac{b\omega w_0}{1-r\omega}\phi_1-i\phi_2\right)\ne0 .
$$
Divide the flux identity by $\gamma^2$ and use strict negativity of the threshold aperture imaginary part on the nonzero limit vector. The right side $(1-|a_2|^2)/\gamma$ tends to $2\Re m(\zeta)$, proving the claim. This test uses an auxiliary aperture vector only to check the passive loss coefficient.

## 4. The crossing for the physical step pencil

The function $g(\zeta)$ in (L9) vanishes at zero and has derivative $2i b s q\ne0$ there. Its real part cannot vanish on an arc of the unit circle, since real analyticity would give zero around the circle and harmonic uniqueness would force a constant. Select a phase with $\Re g\ne0$. The phase equations give explicitly
$$
 \epsilon_j=\frac{\sqrt{\rho_2^2-\rho_1^2}}{\sqrt{(4j+2\theta/\pi)^2-1}},
 \qquad H=\frac{\pi}{2\epsilon_j}-\ell>0
$$
for large $j$. Keep each selected $H$ finite and fixed during the parameter variation. Then $\eta=i e^{i\pi\epsilon u_*/2}$ and $\zeta=\zeta_*+O(\epsilon^2)$, since $\beta(\gamma)-\beta(\epsilon)=O(\epsilon^3)$. Hence (L9) has the sign $-i\pi u_*+m+g v_*$. Its limiting real Jacobian in real and imaginary coordinates has determinant $\pi\Re g\ne0$. The limiting real root has $v_*=-\Re m/\Re g\ne0$. The small perturbation has a unique nearby real zero by contraction with the inverse limiting derivative. The exact scalar has nonzero derivative in complex $u_*$ and the corresponding implicit curve has $du_*/dv_*\to g/(i\pi)$. At the real zero
$$
               \frac{dk}{dt}=\frac{\epsilon\gamma}{k}
                                    \frac{du_*}{dv_*}.
$$
The positive prefactor may be small, but the imaginary part of this derivative is nonzero for every sufficiently large finite $j$. There is just one local branch and the actual kernel is a line, since all eliminated blocks are invertible.

One can also verify simplicity of the actual Fredholm pencil without identifying multiplicities from a mere bijection of kernels. Fix a tuned real $t,H$ and truncate the half-space with its outgoing odd spherical map. The step has Lipschitz edges, compact volume and $L^2$ trace embeddings on the bounded truncation. The oblique trace term obeys the real-part bound in §2. The high spherical coefficients of the negative DtN have positive real part by oblique.md §2, and the remaining finite terms are compact. This gives an analytic Fredholm pencil of index zero near the positive tuned $k_*$ by the shifted energy estimate. Its kernel is one-dimensional.

If this root were multiple, the kernel generator $V_0$ would admit a first jet $V_0+\tau V_1$ solving the homogeneous problem at $k_*+\tau$ modulo $\tau^2$. Indeed eliminating a closed complementary block of the pencil leaves one scalar, and a multiple zero lets its generator lift to that order. On the negative end the analytic Dirichlet inverse gives the aperture derivative $M(k_*+\tau)$ on such jets. On the cap the oblique Robin inverse from §2 is analytic near $k_*$ and gives $P(k_*+\tau)$, where the notation uses the local analytic inverse $\gamma=\sqrt{k^2-\rho_2^2}$. In the sleeve the separated equations hold coefficientwise modulo $\tau^2$. The closed amplitudes are recovered by the endpoint matrices above with uniformly bounded analytic inverses near this fixed point. The open coefficients are recovered by interior ODE data, with the two exponentials independent. Hence the same amplitudes solve (L7) modulo $\tau^2$. Elimination leaves $D_*(k_*+\tau,t)a_2(\tau)=0$ modulo $\tau^2$ with $a_2(0)\ne0$. This contradicts $\partial_k D_*(k_*,t)\ne0$. Thus the local pole of the stepped pencil is simple even in the analytic Fredholm sense.

## 5. Primitive, plane projection and units

Normalize the upward vector by $a_2=1$ at the tuned real root. The inverse open block gives $a_O=O(\epsilon)$ and the closed block first gives $a_C=O(1)$ in $X$. Thus $w=E_H P E_H a$ has $w_C=O(e^{-cH})$, $w_O=O(\epsilon)$ and $w_2=-1+O(\epsilon)$. In the identity $a=Rw$ the threshold column to $C$ has $X$ norm $O(\gamma)$ by (L4), so in fact $a_C=O(\epsilon)$ and $\|a+w\|_X=O(\epsilon)$.

The outgoing primitive $W$ on the negative side is twice the single layer on the **whole plane** with density $\operatorname{Ext}_0(a+w)$. Differentiation gives the aperture field of §1, and the signs correspond to derivative jump $-2\operatorname{Ext}_0(a+w)$ on even reflection. Its trace on $D$ has $L^2$ norm $O(\epsilon)$ by the integrable absolute kernel bound $1/(2\pi|u-v|)$. Continue by vertical integration. The top-zero primitive $U$ from §2 continues back to the aperture and is Helmholtz with zero side. There is no arbitrary constant mode of integration in the sleeve, since each $b_j^2\ne0$ and $U'_j=V_j$, $V'_j=b_j^2U_j$. Therefore $U|_0=B^{-1}(w-a)$. On the open disk the two primitives differ by a function of $u$ alone and
$$
      G=-W|_{f}=B^{-1}(w-a)-W(0,\cdot),\qquad
      \gamma G=-2i\phi_2+O_{L^2(D)}(\epsilon).
$$
Here $f=H+\ell+t h$. In particular the line of all primitive traces converges in orthogonal projection norm to $\mathbb C\phi_2$. Averaging $e^{i\rho_2 d'\cdot u}$ over rotations gives $J_0(\rho_2 r)$, whose squared norm is $\pi J_1(\rho_2)^2$ by the disk integral. Since $\|e^{ik d'\cdot u}\|_2=\sqrt\pi$ and changing $k$ to $\rho_2$ costs at most $\sqrt\pi |k-\rho_2|$ uniformly in $d'$, the normalized gap in (L10) follows. The preceding estimates even give error $O(\epsilon)$ on the selected steps. This full line includes every scalar multiple of every homogeneous pole vector at each of these points.

For a prescribed physical frequency $\kappa>0$ dilate lengths by $\alpha=k_*/\kappa$ for the selected real step. Then the plane with coefficient one becomes exactly $e^{i\kappa d'\cdot u_{\rm phys}}$. The scaled roof has the same slope at corresponding points, and both first-order terms of (L1) scale equally. A primitive transported by composition has derivative $V_{\rm phys}=V/\alpha$ in corresponding coordinates. The unit $L^2$ transverse basis scales by $\alpha^{-1}$, both the plane norm and the distance scale by $\alpha$, and division by $\sqrt{|\alpha D|}$ preserves (L10). Holding this dilation fixed near the selected pair multiplies the entire frequency curve by $\alpha^{-1}$ and preserves transversality. The gap rules out the pure plane in this auxiliary test. It makes no assertion of a second zero face or of exact matching.
