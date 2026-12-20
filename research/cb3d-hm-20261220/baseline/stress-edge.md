# Independent arithmetic and scope stress test of the second edge equation

This is an informal attempt to disprove the calculations in `edge.md` and `edge-identity.py`. The tester wrote other spectrum notes, including the different special-case circular calculation, but did not write or alter either manuscript tested here. There has been no submission to independent verification by the tester. Nothing in this note reports a verdict on the full CB problem.

## Versions tested

| File | SHA-256 |
|---|---|
| `superseded/edge.md` | `460b0351ec06504544d36198c26e117112512171172f003849decf39992ba889` |
| `superseded/edge-identity.py` | `1dc85c1903451a7e9f86ef6d70f388be335d539ed115b74f8e80595e147fe931` |
| `edge.md` | `c909592b5aca92128cd360c5f7c371f52eb211112996de6d33c840659597ad43` |
| `edge-identity.py` | `b340e05421486fd467f38eba49e5f1f94a6ce2cd9dcabbb69cc131e1a37c9be9` |

Both scripts were executed with SymPy 1.14.0 and assertions enabled. The first script passed its identity assertions despite a physical-coordinate error upstream of the torus algebra. After this was reported the author supplied the revised versions above. The revised formulas agreed with an independent calculation. No outstanding contradiction was found at the indicated scope.

## 1. Countercheck that failed in the original torus template

Set $a=1$, $q_0=\lambda+t$, $t=\cos s$, $X=q_0+tx$, $\rho=\sqrt{X^2+y^2}$. The **actual** minor radius $s'$ at the evaluation point satisfies
\[
     (s')^2=(\rho-\lambda)^2+(1+x)^2(1-t^2),\qquad
     \cos\theta=(\rho-\lambda)/s'.
\]
The specified positive graph has $s'-1=(\lambda+\cos\theta)g(\phi)$ with $\sin\phi=y/\rho$ and $\cos\phi=X/\rho$. Hence the leading factor is
\[
 y\frac{\lambda+\cos\theta}{\rho}
    =y\left[1-\frac{(\rho-\lambda)(s'-1)}{\rho s'}\right]
    =y-\frac{t}{q_0}y^2+O(y^3).
\]
The superseded manuscript dropped the square bracket, thereby replacing the template by the implicit graph using $\lambda+s'\cos\theta$ as prefactor. This matters before order three. Since $s'=1+x+t y^2/(2q_0)+O(y^3)$ on the graph, its actual quadratic coefficient in $x$ is $-3t/(2q_0)$. For example at $\lambda=2,t=1$ the correct coefficient is $-1/2$ and the original was $-1/6$, independent of $M,\zeta$. No grant of freedom beyond the prescribed jets would repair the original computation of these jets.

I recomputed the coefficients in the truncated ring through degree five. For a square root $B^2=A$ with prescribed nonzero $B_0$, use $B_n=(A_n-\sum_{i=1}^{n-1}B_i B_{n-i})/(2B_0)$. Apply this directly to $\rho$ and $s'$ above. Starting with $x=y$, at degree $n=2,\ldots,5$ subtract $y^n$ times the order-$n$ coefficient of $s'-1-(\lambda+\cos\theta)g(\phi)$, whose derivative in $x$ at zero is one. The residual then vanishes through degree five. This gives $P,Q,S,T_5$ of the revised §4 exactly. Separately substitute $x=r(\cos\beta-\sin\beta)/\sqrt2$, $y=r(\cos\beta+\sin\beta)/\sqrt2$ into the same residual, solving the coefficient at order $n$ for $\beta_{n-1}$ using slope $-\sqrt2$. The resulting positive-ray coefficients include
\[
 \begin{split}
 B&=3\sqrt2\,t/(8q_0),\qquad c_1=(4M-t^2)/(16q_0^2),\\
 -512q_0^3D/\sqrt2&=16Mt+40q_0(t^2-1)-57t^3+40t+64\zeta,\\
 128q_0^4 E&=8M^2+18Mt^2-16M+10q_0^2(t^2-1)
              -9q_0(t^3-t)-4t^4+t^2+8t\zeta.
 \end{split}
\]
The other ray uses angular negation with $\zeta\mapsto-\zeta$. In $B'b'$ the chain rule uses $dt/ds=-\sin s$ and $dq_0/ds=dt/ds$. With $u=1-t^2$, $D_0=M+\lambda(\lambda-t)$, I obtain
\[
 H=-D_0/q_0^2,\quad 4K=-(M+2t^2)/q_0^2,\quad
 16q_0^4J=2M^2+3Mt^2-4M-7\lambda^2u+\lambda t u .
\]
An independent sign check gives
\[
 4q_0^2D_0^2W
 =-M^2(2M-t^2)-M(2M-1)\lambda(\lambda-t)
        -2M\lambda^2u-2\lambda^3 q_0u<0\quad(M>1,\ \lambda>1).
\]
Thus the negative sign in the corrected template survives. The spectral equation has periodic boundary conditions on this circle, because the half-turn maps it to the other circle. Using separated endpoint conditions on this circle would alter the test.

## 2. Equation (24)

I checked the signs and normalizations of the recurrence against a calculation in rectangular coordinates. Put $u=(x-y)/\sqrt2$, $v=(x+y)/\sqrt2$ so $u=r\cos t$, $v=r\sin t$. For degree $p=m+j$ write $P_j=\sum_i a_i u^{p-i}v^i$ here denoting the full homogeneous polynomial. Write $S_i$ for the coefficient of $u^{p-2-i}v^i$ in
\[
       -\kappa^2 P_{j-2}
       -\sum_{h=0}^{j-2}(h+1)(-(u+v)/\sqrt2)^h T P_{j-2-h},
       \qquad T=\partial_s^2+1/4,
\]
omitting missing terms. Then
\[
       a_{i+2}=\frac{S_i-(p-i)(p-i-1)a_i}{(i+2)(i+1)} .
\]
Fix $a_0$ by eliminating the first trace and start $a_1=0$ for odd $j$. If the second trace residual is $L$, the needed replacement for $a_1$ is $-p(-1)^{(p-1)/2}L$ by the homogeneous polynomial $\Im(u+iv)^p$. At $j=2$, $a_1$ is free, and the second trace cancels for $c_1=-c_0$. At $j=4$, using the second trace residual after fixing $a_0$, multiplication by $(-1)^{m/2}4(m+1)(m+3)/m$ gives the left side of (24).

This rectangular computation was tested with exact arithmetic for $m=2,4,6,8,12,16$. For each $m$ the input $b,B,c,d,D,e,E,A$ and the free $a_1$ at degree $m+2$ were independent quadratic polynomials in the edge displacement, evaluated with their derivatives at zero. The coefficients in ascending order came from Python Random with seed $103+m$ and integer draws in $[-4,5]$, followed by one draw $\kappa$ in $[1,5]$. These are stress cases only. The all-$m$ check is the original script's symbolic calculation. In that calculation I checked the following possible sources of missing terms.

- The $X$ multiplication sends the cosine/sine pair to the stated neighboring pairs. The unshifted degree source starts at $j=2$, so the only operators needed through degree four are $V_0,-2XT,3X^2T$. A formal sine at frequency zero contributes zero. For $m=2$ the lowest shifted frequency first reaches zero at the last step, so it creates no negative-frequency ambiguity in a later multiplication.
- The second derivatives with respect to edge arclength can enter through $P_0,P_1,P_2$. The latter depends on $A''$ in its particular solution. Thus $V_0P_2$ **can include $A^{(4)}$**, a term the script does not represent in its derivative variables. Its only source is the pure sine at frequency $m$ in $P_2$, namely $-(T+\kappa^2)A\sin(mt)/(4(m+1))$. The degree-four particular solution from this term is again a multiple of $\sin(mt)$ and vanishes at both endpoint rays. There is no angular shift of the degree-four particular solution in the order-four traces. This proves the omission is harmless for the residual. In a direct implementation it is equally possible to retain the fourth derivative and see its zero trace. The script's symbol bound would need reconsideration if reused for later orders.
- Every shifted trace through order four includes the lower polynomials' angular derivatives. In particular the free sine coefficient at order two enters the order-three corrections and order-four traces. The final subtraction cancels it. The derivatives of $d,D,e,E$ cannot enter by order four, since the equation differentiates only through $P_2$ in the source.
- Dividing by $H$ and taking $A=|H|^{(m+1)/2}v$ is justified only on the nonzero-$H$ cases being used. Writing $\ell=H'/H$, the gauge leaves $-(m+1)(m+3)\ell^2/4$ in the scalar potential, which verifies the sign and factor in (25).

The wall strong uniqueness argument uses the genuine smooth own wall and zero trace, so reflecting after the harmonic lift is legal. The entire Cartesian jet agreement follows by approaching from the actual common unbounded component. Taking the first transverse coefficient that is not identically zero along the circle permits zeros at individual points. If all transverse coefficients vanish identically, all tangential derivatives of those coefficients vanish too, contradicting finite order. No requirement of a regular nonzero leading coefficient at a chosen pole enters.

For a direct check I reran the first block in memory, without editing the file, with additional free symbols $A_3,A_4$ inserted in the derivative chain as $N\mapsto A_3\mapsto A_4$. The assertion passed. The partial derivative of the shift-zero sine coefficient of $R_4$ with respect to $A_4$ was $1/[(4m+4)(8m+16)]$, and both endpoint residual derivatives were zero.

## 3. One-circle template and splitting

The radial substitution was checked in the same truncated ring as §1 but with
\[
 \mathcal R^2=(1+x)^2+y^2,\quad v=y/\mathcal R,\quad
 \mathcal R-1-v/(1+v^2)-(jv^3+lv^4)(1+x)/\mathcal R=0.
\]
This gave the stated rectangular graph and $B=3\sqrt2/8,\ c_1=(3-4j)/16$. The two further positive-ray coefficients are $D=-\sqrt2(16j+64l-1)/512$ and $E=(24j^2-42j+8l+7)/128$. The negative ray uses negation with $l$ replaced by $-l$. This confirms the cancellation of $l$ at this order. In particular $H=j-1,\ 4K=j-3,\ 16J=6j^2-9j+1$. In (25), $(j')^2=\epsilon^2-j^2$ gives exactly (27). The script prints this radial block, so its numerical or symbolic output needs comparison with the manuscript. The script alone does not check the Sturm–Liouville argument.

Here the half-turn sends $t$ in the local angle to $\pi/2-t$ and $s$ to $-s$. Therefore the parity factor from the leading sine is $-(-1)^{m/2}$, and periodicity imposes the same parity at both $0,\pi$. The gauge factor is even. The two endpoint conditions thus follow for each real phase. The reflection $s\mapsto\pi-s$ changes the sign of $\epsilon$ and leaves the separated boundary conditions invariant, giving the vanishing first-order term.

Independently expand the potential in (25). The two factors are
\[
 \frac{4K}H=3+2j+2j^2+O(j^3),\qquad
 W=-\tfrac14+2j+\tfrac34j^2-\epsilon^2/4+O(\epsilon^3).
\]
Let $B_*,C_*$ denote the manuscript's constants and use squared-norm normalization for all inner products below. Write $c_s=\cos s$. The second-order solvability condition is
\[
 3x_2=q/4-C_*\frac{\langle c_s^2v_0,v_0\rangle}{\|v_0\|^2}
           -B_*\frac{\langle c_s v_1,v_0\rangle}{\|v_0\|^2}.
\]
The two ratios in order are

| Mode | First ratio | Second ratio |
|---|---:|---:|
| $n=0$ Neumann | $1/2$ | $B_*/2$ |
| $n=1$ Neumann | $3/4$ | $-5B_*/12$ |
| $n=1$ Dirichlet | $1/4$ | $B_*/12$ |
| $n\ge2$ either family | $1/2$ | $-B_*/[2(4n^2-1)]$ |

The squared norm of the constant mode is twice the squared norm of each nonconstant sine or cosine. In the Neumann $n=1$ case the constant piece of $v_1$ is $-B_*/2$. Including its full contribution gives the exceptional $-5B_*/12$ above. These values reproduce (28). At fixed $x$ and $n\ge1$, $12x-q>0$ and $(x+q)/(12x-q)>1/12$, so the stated derivative is positive. The $n=1$ Neumann correction is strictly positive, and the $n=1$ Dirichlet value is below $-x-q/8$ because $B_*^2>3C_*$ for $q\ge15,\ x>0$. Smaller competing $q$ at $n\ge2$ then gives a strictly larger value. The $n=0$ value is below all these candidates by the negative term $-B_*^2/2$ with larger $q$. No exceptional multiplicity survives this comparison of second-order coefficients.

The conclusion uses positive weight and strictly negative $W$ on the indicated parameter interval, the discrete separated spectrum and real analyticity of each simple branch. Uniform comparison bounds the mode indices on each bounded scale interval. Two independent real phases cannot both have the same least order and proportional leading function without providing a nontrivial combination of higher finite order. This forces coincidence of two distinct branches, giving the countable exceptional set and the bounded-scale punctured interval assertion. The assertion is restricted to the indicated jets, incidence symmetry and full exposed edge. It proves no matching for the excluded parameters, and supplies no existence at the remaining ones.

## Outcome

The initial torus graph error is a substantive failed check. The corrected graph and both final spectral calculations with the hashes above passed this informal stress test. The derivative-chain caveat in the checked script is harmless for the endpoint residual by the direct argument and the extended-chain rerun. No conclusion on arbitrary exposed crossings, unprescribed wall jets, hidden fluid identities or the full CB question was inferred.

### Final script update

After the stress report the author also extended the derivative chain to order four in the on-disk `edge-identity.py`, SHA-256 `0964e0067a98deaa4e21ae79e8a550c79728d1688761cb31d3af857cca876553`. I reran this version with the same SymPy environment and assertions enabled. The symbolic recurrence and corrected torus assertions passed, and the printed radial coefficients agreed with §3. The shortened derivative chain mentioned above pertains to the earlier script versions only.
