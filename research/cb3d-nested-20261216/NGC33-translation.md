# NGC33-4. The axial translation window for inverse construction is of width at most a constant times the square root of cost divided by n to the power three halves

Fix **any** legal inner axial body $A$ and the prescribed unit plane $p=e^{ikd\cdot x}$ along its axis. Allow any smooth legal axial outer body $B$ and any of its positions $B_t=B+td$ which enclose $A$ with clearance at least $b>0$ and are contained in a fixed housing. There is no geometric regularity bound on $B$ and the shell can have arbitrary spectral multiplicities. Use $K_n$ of N231 with the same center for all positions.

There are constants $c,C>0$ and $n_0$ depending on $A,k,b$, the mass, center and housing, **not on $B$**, such that
\[
 \operatorname{diam}\{\, t:\ B_t\text{ as above},\
                  K_n(A,B_t)\le L\,\}
      \ \le\ C\sqrt L\, n^{-3/2}
        \qquad (n\ge n_0,\ 0<L\le c n).                             \tag{1}
\]
The assertion is vacuous for an empty or singleton set. It does not suppose a matched shape path, does not require any intermediate translates to be realizations, and does not use an isolated simple eigenvalue. The same constants work along any sequence of inner obstacles as in NGC33-2 for which the limiting pure scattered far field is nonzero, after discarding finitely many indices. We give the proof first with $A$ fixed.

## 1. Uniform physical and shell approximations

Let $U=U_A$. Use $\alpha=\sqrt{L/n}$. At each affordable position the physical solution has an ambient $H^1$ lift of its outer trace with norm at most $C\alpha$, supported away from the inner obstacle. Indeed NGC33-2 with $d=1$ there (derivative order) gives a $C^1$ extension of the trace with norm $C(\alpha+1/n)\le C'\alpha$ by the positive base cost of NGC33-3. Multiply by a fixed cutoff equal to one on a compact region containing **all** eligible outer walls and zero within a smaller neighborhood of $\bar A$ and at infinity. The constants are uniform: the collar estimates apply on any fixed compact subset of $G_A$ with a slightly larger free neighborhood, so use a finite covering of the housing outside a distance $b/2$ from $\bar A$. Use the quotient by the actual zero-trace subspace on each wall, just as in NGC33-2.

On $\Omega_t=B_t\setminus\bar A$ write $D_t=H_{\Omega_t}-k^2$ in the axial sector. The function
\[
                 v_t=(1+n|D_t|)^{-1}U|_{\Omega_t}
\]
has zero Dirichlet traces, and by the full multiplier estimate (2) of NGC33-3
\[
      \|v_t-U\|_2\le C\alpha,\qquad \|D_t v_t\|_2\le C\alpha/n.       \tag{2}
\]
The spectral multiplier places $v_t$ in the operator domain. In fact
\[
                  \|v_t-U\|_{H^1(\Omega_t)}\le C\alpha .             \tag{3}
\]
To see this, add the small outer trace lift to $v_t-U$ to obtain $w\in H^1_0(\Omega_t)$ with $\|w\|_2\le C\alpha$. Test its Helmholtz form against $w$. The contribution from $v_t-U$ is bounded by $C\alpha\|w\|_2/n$, by (2) and the true equation of $U$. The lift contributes at most $C\alpha\|w\|_{H^1}$. Adding $k^2\|w\|_2^2$ and absorbing proves (3). In particular no lower bound on a nearby spectral gap has been used.

## 2. Large relative translations are already separated by the complete outgoing field

Let $B_1,B_2=B_1+h d$ be two affordable positions. In the exterior of $B_2$ consider
\[
         Z(x)=U(x)-e^{ikh}U(x-hd).
\]
Both incident parts are exactly equal. Hence $Z$ is outgoing and its far amplitude in the convention $s=e^{ikr}a(\omega)/r+O(r^{-2})$ is
\[
             a(\omega)[1-e^{ikh(1-\omega\cdot d)}].
\]
The $H^1$ norm of $Z$ in the exterior intersected with any fixed enlarged housing is bounded uniformly, by the fixed solution away from $A$ and the bounded translation range. Indeed a point outside $B_2$ and its preimage outside $B_1$ are at distance at least $b$ from $A$. Its trace on $\partial B_2$ has an ambient $H^1$ lift of norm $C\alpha$ by subtracting the translated lifts from §1. Green's formula and the imaginary flux at infinity thus give
\[
    k\int_{S^2}|a(\omega)|^2
             |1-e^{ikh(1-\omega\cdot d)}|^2\,d\omega\le C\alpha .      \tag{4}
\]
For detail, the inner surface flux pairing with the trace is the volume Helmholtz form of $Z$ against that lift, supported in a fixed enlarged housing. Cauchy-Schwarz there gives the stated constant independently of the wall area. The true far amplitude is not identically zero, by Rellich uniqueness and the nonzero plane on the wall of $A$. Thus for every fixed $h_0>0$ the left side has a positive lower bound on the bounded allowed range with $|h|\ge h_0$. Taking the constant $c$ in (1) sufficiently small ensures $|h|<h_0$. We will choose $h_0$ independently of the rough outer shapes.

## 3. The first-order coefficient is a fixed, strictly positive physical force

Choose a smooth axisymmetric cutoff $\chi$ equal to zero near $\bar A$, equal to one beyond distance $b/2$ from $\bar A$, with $0\le\chi\le1$. Set $X=\chi d$. Its derivatives are compactly supported a positive distance inside **every** admissible shell. For small $|h|$, $T_h=I+hX$ is a diffeomorphism, fixes $A$ and carries $B_1$ onto $B_2$ since it is translation near the outer wall and throughout its exterior. The directional derivative of the pulled-back shell form at $h=0$ on $U$ is
\[
 \mathcal T=\int_{G_A} \nabla\chi\cdot
          \Big((|\nabla U|^2-k^2|U|^2)d
                  -2\Re(\overline{\partial_d U}\nabla U)\Big)\,dx .
\]
This is just change of variables in the Dirichlet and mass forms using the first derivatives of $\det DT_h$ and $DT_h^{-1}$; it contains no derivative of an unknown shape. Since the vector in parentheses is divergence-free by the Helmholtz equation, the integral is its flux at infinity. Put $Y=\nabla U-ikd U=(\nabla-ikd)s$ using the pure incident plane. The vector equals
\[
           |Y|^2d-2\Re(\overline{d\cdot Y}Y)
                          -2k\,\Im(\bar U\nabla U).
\]
The last current has zero net flux by the Dirichlet condition and the equation. The first two terms use only the true outgoing wave, with $Y=ik(\omega-d)e^{ikr}a(\omega)/r+O(r^{-2})$. Thus
\[
              \mathcal T=2k^2\int_{S^2}
                     (1-\omega\cdot d)|a(\omega)|^2\,d\omega>0.       \tag{5}
\]
This positivity has been obtained for a single actual body in advance of any comparison with another wall. In particular a change of sign of the normal speed along the translating outer meridian does not make this coefficient indeterminate.

## 4. Two separate approximate eigenfunctions, without a path of matches

Let $u_1=v_{t_1}$ and $u_2=v_{t_2}\circ T_h$ on $\Omega_1$. Write $a_0$ for the real-coefficient sesquilinear Helmholtz form on the first shell and $a_h$ for the pulled-back form of the second shell. Both functions lie in the common zero-trace space. By (2), the uniform $L^2$ bound on $U$, and the uniformly bounded Jacobian,
\[
             |(a_h-a_0)(u_1,u_2)|\le C\alpha/n .                     \tag{6}
\]
Here test the first equation on the second function and the pulled-back second on the first, using Hermitian symmetry. They need not belong to one eigenspace or have any fitted relative scalar. The normalization is the true incident plane in both comparisons.

The coefficients of the form difference are supported on a fixed compact set containing $\operatorname{supp}\nabla\chi$. On that set (3) gives $\|u_1-U\|_{H^1}\le C\alpha$ and $\|u_2-U\|_{H^1}\le C(\alpha+|h|)$ using also smoothness of the fixed $U$ on a larger free set. The change of variables has an $O(h^2)$ form remainder with fixed coefficient bounds. It follows that
\[
     \big|(a_h-a_0)(u_1,u_2)-h\mathcal T\big|
                                \le C|h|(\alpha+|h|).
\]
Choose $h_0$ and then $c$ small using the strict constant in (5) and (4). The last estimate and (6) give $|h|\le C\alpha/n$, which is (1).

For the sequential extension choose the transition of $\chi$ in a gap from the limiting compact $K$, so that it remains strictly inside all late shells. The needed local compact estimates and convergence follow from NGC33-2. The far amplitudes converge by the free representation on a fixed remote sphere and exterior interior estimates there. If their limit is nonzero, the lower bounds in (4)–(5) are uniform. This justifies the claimed extension.

## Scope

The complete fixed incident plane is used for (4) through cancellation under a translation of the true solution, and for the squared outgoing expression in (5). For a nonzero smooth incoming tail, translation by $h d$ with the same phase also changes that tail; it cannot be deleted from the flux calculation. R998 therefore supplies no conflict. A point-sized placement set at each order is still compatible with a true pure match at one exact placement. Estimate (1) excludes a robust interval of inverse designs, not an isolated one.
