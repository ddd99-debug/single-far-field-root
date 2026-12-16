# NQR49-3. Real expansion before and after division by the two angular factors

Assume a hypothetical exact match of the prescribed plane. A compactly supported axial deformation expands the inner wall with smooth material normal velocity $v\ge 0$ positive on some open patch. Denote the deformed body by $A_t$ for $t>0$ small. No equality for $A_t$ is used. Retain the ordinary three-dimensional shell, the true pole $\delta$, the $E,E_0,u_*,a,h$ of NQR49-2, and the scalar wall problems of NQR49-1. Take the orientation of the relative comparison used in NRL-1:
\[
 R_t^\tau=(S_B^\tau)^* S_{A_t}^\tau,\quad
 L_t^\tau=\frac{R_t^\tau-(R_t^\tau)^*}{2i}
                +\gamma(R_t^\tau-I)^*(R_t^\tau-I).                \tag{1}
\]
Here $\gamma>0$ is fixed as in NRL-1, large for the original Dirichlet pair only. Use $R_t,L_t$ with no superscript for the Dirichlet comparison. These letters for (1) are local to this note.

For all sufficiently small $t>0$ and all sufficiently small real $\tau$ the axial negative index is
\[
      n_-(L_t^\tau)=
      \begin{cases}
         m,&\tau\ne0,\\
         m-1,&\tau=0.
      \end{cases}                                                   \tag{2}
\]
At $\tau=0$ dividing (1) by both corner factors gives exactly the same $m-1$. At $t=0$ all the unweighted comparisons (1) are identical by (3) of NQR49-1. The result controls the singular limit, including arbitrarily small nonzero $\tau$ relative to the displacement.

## Comparison on the completed space

Recall from NRL-1 and R2176, Proposition 444, the space
\[
 \mathcal V=\{u\in H^1(\Omega):(\Delta+k^2)u=0,\ u|_{\Gamma_A}=0\}
\]
in the axial sector. $Tg=U_A(g)|_\Omega$ on axial $L^2$ angular data has dense range there and the unmodified quadratic comparison $b_t(Tg)=\langle g,L_tg\rangle$ extends as a $C^2$ family of bounded forms on $\mathcal V$. At zero $b_0$ is nonnegative with kernel $E$, coercive on any closed complement of $E$, and
\[
 b'_0(u)=-D_v(u),\qquad
 D_v(u)=c\int_{\Gamma_A}v|\partial_{\nu_A}u|^2\,dS ,\quad u\in E. \tag{3}
\]
The latter form is positive definite there by Cauchy uniqueness. All angular evaluation and continuity uses below can be made directly in this same norm. For $D=A_t,B$ the operators $g\mapsto F_Dg$ extend $C^2$ in $t$ from $Tg$ into every fixed angular $C^j$. Indeed the trace of the original conormal on $A$ is bounded by the shell $H^1$ norm by Green's formula. The exterior field for $B$ is obtained by subtracting the outgoing solution with boundary value $Tg|_B$ from the total for $A$. For $A_t$ use the collar-supported pullback and outgoing resolvent in NRL-1. Equivalently the incident wave itself on compact sets is controlled by $Tg$ by representing it in $A$ as a layer of the inner conormal, and on the adjoining shell as this layer plus $Tg$. This last description is enough in the inner deformation collar. Far patterns follow by the usual outgoing trace representation. Thus $H_t=R_t-I=ic S_B^*(F_{A_t}-F_B)$ also acts boundedly to smooth functions, and its sesquilinear angular pairing extends on $\mathcal V$ by polarization of
\[
     \langle g,H_tg\rangle
        =-\tfrac12\|H_tg\|^2+i\big(b_t(Tg)-\gamma\|H_tg\|^2\big).
\]
On $E$ the operator $H_0$ vanishes by the exterior trace description. Its extended pairing annihilates $E$ in both slots. The input $\delta$ represents $u_*$ in this completion, for instance by smooth angular approximation.

With all scattering operators denoting Dirichlet data in the next formula, put
\[
 M_D=I+\frac{\delta\,\delta^* F_D}{h_D+\tau}.
\]
This acts on distributions and descends by $T$ to $I+u_*\,\delta^*F_D/(h_D+\tau)$ on $\mathcal V$. Exact algebra gives
\[
                  R_t^\tau-I=M_B^* H_t M_{A_t}.                   \tag{4}
\]
Indeed the modified far field from (1) of NQR49-1 is $F_DM_D$. Subtracting the two such expressions gives
\[
 F_{A_t}M_{A_t}-F_B M_B=
    \left(I+\frac{a_B\delta^*}{h_B+\tau}\right)(F_{A_t}-F_B)M_{A_t}.
\]
Use $(S_B^\tau)^*(I+a_B\delta^*/(h_B+\tau))=M_B^*S_B^*$, which follows from (2) of NQR49-1 and $S_B^*a_B=F_B^*\delta$. This proves (4) on smooth inputs by smooth-kernel evaluation and hence on distributions. The factors $M_D$ are not claimed bounded on angular $L^2$. For (4) as a form both act in $\mathcal V$, and for the squared norm in (1) $M_B^*$ acts on the smooth output by adding $F_B^*\delta$ times an evaluation divided by $\bar h_B+\tau$.

## Removal of the singular scalar

Use the continuous functional $\lambda(u)=-(F_Bg)(d)/h$ on $u=Tg$. On $E$ it equals $\ell(u)/h$ by the physical outer pressure representation and zero boundary trace. Thus
\[
 \mathcal V=\mathbb C u_*\oplus W,\qquad W=\ker\lambda,\qquad
 E=\mathbb C u_*\oplus E_0 .
\]
For $\tau\ne0$ evaluate (1) on the formal input $\tau^{-1}x u_*+w$, $w\in W$, in this completion. This gives a bounded Hermitian form $\mathcal B_{t,\tau}(x,w)$, which extends $C^2$ across $\tau=0$. In fact the left and right $M$ factors in (4) send that input, respectively, to
\[
 \frac{x}{h+\tau}u_*+w,\qquad
 \frac{x}{h_{A_t}+\tau}u_*+M_{A_t}w.
\]
For the squared norm use the right formula followed by $H_t$ and $M_B^*$ as above. The optical nonzero denominators persist uniformly. Thus on the original completed variable $y u_*+w$, (1) at all $\tau$ is $\mathcal B_{t,\tau}(\tau y,w)$, including at zero by continuity.

At $t=0$ this scaled form equals $b_0(w)$, and annihilates $\mathbb C\oplus E_0$ with coercivity on a fixed complementary space. On its kernel the first derivative in $t$ is exactly
\[
       -D_v\left(\frac{x}{h+\tau}u_*+w\right),
                             \quad w\in E_0 .                     \tag{5}
\]
Indeed at $t=0$, on $E$ both $\delta^*F_D$ equal $-\ell$, so the left and right transformed inputs agree there. Derivatives of a factor acting on the right give no extra term because the pairing of $H_0$ vanishes against $E$ in the first slot. The squared norm derivative vanishes there. This proves (5) from (3).

For small $t>0$ uniformly in $\tau$ the finite block in (5) is strictly negative after the $O(t^2)$ correction, and the fixed complementary block is strictly positive. The cross term is $O(t)$. The same facts hold on $W$ with just $E_0$ in place of $\mathbb C\oplus E_0$. This proves (2) for the completion by restriction and projection. Angular density gives the identical index on $L^2$. At $\tau=0$ both individual modified operators are transparent to $\delta$ by construction for every $t$. Hence $L_t^0=P J_t P$ for a smooth Hermitian kernel, $P=1-\theta_z$. Multiplication by $P$ has dense range in angular $L^2$, so the divided comparison $J_t$ has precisely the same index as $L_t^0$.

The invertible $W$ block of $\mathcal B_{t,\tau}$ has a scalar Schur complement $-d(t,\tau)$, where
\[
 d(t,\tau)=
 \frac{t}{|h+\tau|^2}\min_{\phi\in E_0}D_v(u_*+\phi)+O(t^2)>0.     \tag{6}
\]
To see the expansion, first eliminate the uniformly positive block. This changes the finite block by $O(t^2)$. The $E_0$ block there has inverse norm $O(1/t)$, so its elimination gives (6) by the inverse perturbation formula on the fixed finite-dimensional space. This minimum keeps every shell mode.

In the real bounded shell the lost direction is accounted for without an index paradox. On the space of $H^1$ functions with zero $B$ trace and $A$ trace $\alpha p$, take the form $\int_\Omega(|\nabla u|^2-k^2|u|^2)+\tau|\alpha|^2$. Its restriction to $\alpha=0$ has Dirichlet negative index $n$ and kernel $E$. A lift at $\alpha=1$ pairs with $u_*$ by $-\bar h\ne0$ using the shell normal. It pairs trivially with $E_0$. Eliminating the invertible blocks of the original bounded-shell form leaves a Hermitian block of size two on this lift and $u_*$ after choosing a complement to $E_0$. Its lower diagonal entry is zero and the off-diagonal entry is nonzero, so the bounded-shell negative index becomes $n+1$ and nullity becomes $m-1$. Neither the removed kernel nor the added negative direction contradicts strict real ordering.
