# NPR47-04. A finite-order reduction for the pressure velocity at the end of a marked prefix

Use N376 for the profile geometry only. Take an actual directed prefix $a=a_0,\ldots,a_b=u,c$ with genuine initial ordinary mark $A$. We use physical low arguments and write $G$ for the intrinsic anchor at $c$. Assume the earlier depths are all $\le r$, where $r\le S=s_c$. Use the regular state, chart and countable germ conventions of N347. The argument is local to the genuine terminal motions. In particular the current points before the limit are ordinary; no partial derivatives of a profile through $L$ are assumed.

Let $Z(u,t)$ be the ordinary full profile with $Z(u,c)=0$, normalized so that its coefficient on $G(t)$ is one. Multiply the ordinary profile $W(a,d)$ at the initial mark by the needed constant of N376, including this same normalization, so that
\[
   Z_t(u,c)\,dc-W_d(a,A)\,dA=\sum_{i=0}^b C_i\,da_i                 \tag{1}
\]
on the actual germ. This is the differentiated elimination along the prefix, with regular analytic $C_i$, because the unknown low input differentials cancel with their incidence factors. Set $P=Z_t(u,c)$, $p=W_d(a,A)$, $p_j=W_{d^j}$ and $P_j=Z_{t^j}$ at the current arguments. The ordinary $p$ and $p_2$ are independent and $P$ is a nonzero column as germs. Use a fixed coordinate with $p^1\ne0$. The state includes the requisite independent memories. For $j\ge1$, $P_j$ has the form
\[
         P_j=G^{(j)}(c)+\sum_{l<j} b_{jl}G^{(l)}(c)+E_j,            \tag{2}
\]
where the $b_{jl}$ are scalars, and all coefficients are regular analytic at the buffered states. This follows by differentiating the memory formula in the $t$ variable with $u$ held fixed. In particular $P=G'+E$ for a regular column $E$ after including the undifferentiated input. The $p_j$ are regular on the compact mark chart.

At a fixed ordinary base solve $W^1(a,d(t))=Z^1(u,t)$ at $d(c)=A$. Let $R_j$ be the $j$th derivative at $c$ of $Z^2(u,t)-W^2(a,d(t))$. Let $m$ be the first strictly positive order for which $R_m$ is not identically zero as a germ. It exists by NRY47-1 §§2–3 or N347, using the moving ordinary profiles, true opposite exponential terms, interior nonextension and the signed incidence factors. The two tests $c,A$ have distinct terminal physical neighborhoods. This is a holomorphic germ-order assertion, not a test at the terminal point.

## 1. First reductions

If $m=1$, project (1) by the row $(-p^2/p^1,1)$ to obtain $R_1\,dc=\sum b_i da_i$ with regular coefficients. If $m\ge2$ write $P=\lambda p$, where $\lambda=d_t(c)\ne0$ as a germ. Thus
\[
                      p(dA-\lambda dc)=-\sum C_i da_i.              \tag{3}
\]
If $m\ge3$, also $P_2=\lambda^2p_2+\mu p$ with $\mu=d_{tt}(c)$. But differentiation of $P=\lambda p$ along the actual germ gives $P_2\,dc=p\,d\lambda+\lambda p_2\,dA$, because the mixed derivatives vanish at the zeros. Hence
\[
                      dA=\lambda dc,\qquad d\lambda=\mu dc.         \tag{4}
\]
Here and below one can work on an ordinary disk where $c$ is a coordinate and continue identities of differentials.

For $m\ge2$, differentiating $R_{m-1}=0$ on the actual germ gives the identity
\[
                      R_m\,dc=\sum b_i da_i .                        \tag{5}
\]
Indeed $R_j$, $j\ge1$, uses only $P_1,\ldots,P_j$, $p_1,\ldots,p_j$ by scalar implicit differentiation, not the free additive constants in the profiles. With $a,u$ fixed and $dA=\lambda dc$, the differential is exactly $R_{j+1}dc$. The discrepancy in $dA$ is covered by (3). At fixed $c,A$ the $da,du$ derivatives in the test jets use
\[
    (P_j)_u=\partial_t^{j-1}(V(t-u)Z),\qquad
    (p_j)_a=\partial_d^{j-1}(V(d-a)W),
      \qquad V(v)=\tfrac14(k^2+v^{-2}).                              \tag{6}
\]
Thus the $b_i$ are regular expressions in the state and the jets through order $m-1$, with denominators powers of $p^1$. No assertion of free variations of a physical obstacle is involved.

## 2. The first possible order after two

Suppose $m\ge3$. Use a dot for the actual derivative in the parameter $c$, and write $d(c,t)$ for the test inverse, on a product neighborhood. Define
\[
 J(t)=V(t-u)\dot u-V(d(c,t)-a)\dot a\,d_t(c,t).
\]
Then $m\ge4$. More precisely $J$ has order exactly $m-4$ in $t-c$ at a generic ordinary base. To verify it let $R(c,t)$ denote the scalar residual and
\[
          K(t)= Z_u(u,t)\dot u - W_a(a,d(c,t))\dot a .
\]
At $t=c$, $K=0$ by (4) and the zero equations. With the base fixed, the mixed equations give
\[
       K_t=J(t)Z(u,t)+O((t-c)^m),\qquad
       \det(W_d,K)= W_d^1\,\partial_c R(c,t)
\]
where the last derivative is at fixed $t$. The left determinant equals the determinant with the derivative of the vector residual because its additional term is parallel to $W_d$. The last scalar derivative has order exactly $m-1$, with coefficient $-R_m/(m-1)!$. Up to an error of order $m+1$ in the determinant one may replace $W_d$ by $Z_t/d_t$: their difference is $O((t-c)^{m-1})$ and $K=O((t-c)^2)$. For $z=t-c$ and $J=j_l z^l+\cdots$, integration gives
\[
        K=\frac{j_l P}{l+2}z^{l+2}
          +\frac{j_l P_2/2+j_{l+1}P}{l+3}z^{l+3}+\cdots
\]
up to the added $O(z^{m+1})$. Thus the determinant with $Z_t$ has leading coefficient
\[
        j_l\det(P,P_2)\left(\frac{1}{2(l+3)}-\frac1{l+2}\right)
\]
at order $l+3$, and $\det(P,P_2)\ne0$. If the order were too high (including an identically zero $J$), the required term of order $m-1$ would be absent. This proves the assertion.

## 3. Very high contact already determines the central differential

For $m\ge7$ and **regular $\lambda$** (an analytic state evaluation on terminal buffers), one has $dc=\sum b_i\,da_i$ with bounded analytic coefficients, or the actual moving coincidence excluded by NRY47-1. To see it put $x=c-u$, $y=A-a$ and $U=V'/V$. The arguments are nonconstant as germs in the nontrivial case. In fact if $y$ is constant the initial ordinary argument is affine in its low position, supplying a through ODE for the initial anchor contrary to NRS-4, as in NBR43-2. If $x$ is constant then $dc=du$ already. We may therefore pivot at regular values of $V(x),V(y)$ and all nonzero rational functions of these arguments.

The first two vanishing jets of $J$ give
\[
     V(x)\dot u=\lambda V(y)\dot a,\qquad
     U(x)=\lambda U(y)+\dot\lambda/\lambda .                         \tag{7}
\]
The third gives the derivative of this last equation with respect to the test argument, namely
\[
      U'(x)=\lambda^2 U'(y)+\dot\lambda U(y)
                       +\ddot\lambda/\lambda-(\dot\lambda/\lambda)^2 .
\]
Here $d_{ttt}(c)=\ddot\lambda$: differentiating $P_2=\lambda^2p_2+\dot\lambda p$ along the actual path and using (6) gives the possible correction $\lambda(\lambda V(y)\dot a-V(x)\dot u)$, zero by (7). Subtracting the true derivative of (7) gives $U'(x)\dot u=\lambda U'(y)\dot a$. Consequently $Q(x)=Q(y)$ for the nonconstant rational function $Q=U'/V$. Differentiate. If $Q'(x)-\lambda Q'(y)$ is a nonzero germ, division gives the asserted control of $dc$. Otherwise $\dot a=\lambda\dot u$ and $V(x)=\lambda^2 V(y)$. The logarithmic derivative of this identity and (7) give $(1+\dot u)\dot\lambda=0$. If $\dot u=-1$, the differential is again controlled. If $\lambda$ is constant, $U(x)=\lambda U(y)$ implies $V'(x)=\lambda^3 V'(y)$, so $y=\zeta\lambda x$ with $\zeta^3=1$. The identity for $V$, with $k>0$, forces $\lambda^2=1$ and $\zeta=1$. Thus $a=\lambda u+b$ and $A=\lambda c+b$ for one constant $b$. The two full profiles after this common affine change solve the same mixed equation and have identical Cauchy data on the noncharacteristic zero germ by $P=\lambda p$. They coincide on a product neighborhood, which was already ruled out. This completes the reduction.
