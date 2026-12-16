# NQR49-1. Two-sided pole division by one physical scalar boundary coefficient

Use $c=k/(8\pi^2)$, $S_D=I+ic F_D$ in the FF4 convention. Pairings are conjugate-linear in the first argument. Put $d=e_z$, $\delta=\delta_d$ and $p=e^{ikz}$. Let
\[
 a_D=F_D\delta,\qquad h_D=-a_D(d).
\]
Then $\Im h_D=-c\|a_D\|^2/2<0$ by the optical identity and exterior uniqueness. Write $U_D(g),q_D(g)$ for the physical Dirichlet total and material-outward conormal of the incident Herglotz distribution $g$. In particular the conormal $q_D=q_D(\delta)$ is the one specified by the problem. The distribution version follows from the smooth angular kernel and compressed incident values in any compact set. The exterior Green representation gives
\[
 \int_{\partial D}\bar p\,q_D(g)\,dS=-(F_Dg)(d).
\]

For **testing purposes only** introduce a second boundary problem on the exact same wall. The trace is required to equal $\alpha p$, with one complex scalar common to the full wall, and the conormal has to satisfy
\[
 \int_{\partial D}\bar p\,\partial_\nu U\,dS=\tau\alpha,\qquad \tau\in\mathbb R.
\]
This is a self-adjoint boundary subspace. In particular the boundary form is zero there, and testing first against zero traces with arbitrary conormal orthogonal to $p$, then against trace $p$, gives precisely the same subspace as annihilator. No change to the original obstacle condition is being inferred. At real $k$ the new problem is uniquely soluble and its total is exactly
\[
 U_D^\tau(g)=U_D(g)+\alpha_D(g) (p-U_D(\delta)),\qquad
 \alpha_D(g)=-\frac{(F_Dg)(d)}{h_D+\tau}.
 \tag{1}
\]
Indeed $p-U_D(\delta)$ is outgoing with the required trace $p$, and $\int\bar p\partial_\nu p=0$ by the divergence theorem. This proves (1) and uniqueness using $\Im h_D<0$.

The full scattering operator of (1) satisfies
\[
 S_D^\tau=L_D^\tau S_D,\qquad
 L_D^\tau=I+\frac{ic}{h_D+\tau}a_Da_D^*.
 \tag{2}
\]
In fact $F_D S_D^*=F_D^*$, so evaluation of $F_DS_D^*$ at $d$ equals $a_D^*$. This proves (2) from (1). The multiplier $L_D^\tau$ is unitary, with eigenvalue $(\bar h_D+\tau)/(h_D+\tau)$ on $\mathbb C a_D$ and one on the complement.

If $a_A=a_B=a$, then for **every** real $\tau$
\[
       (S_A^\tau)^* S_B^\tau=S_A^* S_B.
 \tag{3}
\]
This is an identity of full operators. Conversely equality (3) for two distinct real $\tau$ implies $a_A=a_B$. Indeed first $L_A^\tau=L_B^\tau$ at each value. Comparing the two equations gives $h_A=h_B$ and $a_Aa_A^*=a_Ba_B^*$. The nonzero value $a_D(d)=-h_D$ fixes the remaining phase. The argument applies at real shell resonances without any expansion of an inverse shell Dirichlet-to-Neumann map.

At $\tau=0$, (1) makes the **separate** problems transparent to $\delta$, with $U_D^0(\delta)=p$. These are exact real-wall problems. In particular
\[
 S_D^0\delta=\delta=(S_D^0)^*\delta .
\]
On the coaxial angular sector put $t=\theta_z$, $P=1-t$ (multiplication). The scalar smoothing kernels then obey
\[
 S_D^0=I+P L_D P,\qquad L_D+L_D^*+L_D^*P^2L_D
                       = L_D+L_D^*+L_DP^2L_D^*=0.             \tag{4}
\]
Here $L_D$ has no superscript and denotes a different operator from $L_D^\tau$. Use the axial measure $2\pi\,dt$ and the unit atom for evaluation at $1$. The kernel of $S_D^0-I$ vanishes at both the $t=1$ and $s=1$ edges. The ordinary divided differences give smooth kernels up to the endpoints. They are analytic there by angular analyticity and rotation averaging, which leave only even powers of the transverse radius. Unitarity, followed by cancellation of $P$ on the two outer sides, gives (4).

For a physical match the two quotients give the exact relative quotient
\[
 S_A^* S_B-I=P\,\big(L_B+L_A^*+L_A^*P^2 L_B\big)\,P .
 \tag{5}
\]
Individual translations of the axial bodies need not be made. This division retains all the self terms in (4). In particular positivity of the negative real part in (4), or unitarity for an entire real family (3), cannot be invoked as a strict inequality at a pole of a single member. Every actual Dirichlet body has the family (1) and the exact two-sided zero at its zero parameter. The relative kernel for $F_B-F_A$ itself is different. Reciprocity puts its output zero at $t=-1$, not at $t=1$. Formula (5) uses the unitary relative operator.
