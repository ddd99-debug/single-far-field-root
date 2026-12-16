# NBS46-2. An ordinary cost for invariant angular sets, and a two-wall obstruction to inaccessible directions

Use the physical one-sheet, two complete signed ovals inside the continuation domain as in N279. The disk regions are $0\in O_B\Subset O_A\Subset\mathbb D$, poles included. Write $s_p(z)=\log|(1-\bar p z)/(z-p)|$ and $P_\xi(p)=(1-|p|^2)/|\xi-p|^2$. Length on the circle is unnormalized unless divided by $2\pi$. Use the unique ordinary list $M,Y$ of NBS46-1. Exchange and simultaneous complex conjugation preserve the actual reduced set and its terminal data. In the chosen coordinates this follows by exchanging the signed meridian arguments and by the reflection $a\mapsto-\bar a$, as in N329. In particular $Y(\bar\xi)=\overline{Y(\xi)}$ a.e. on $M$.

Let $E$ be a conjugation-symmetric invariant unmarked set as in NBS46-1, $u=P1_E$, $H$ the true joint probability there. On the real wall arcs the simultaneous arguments are $x=z,\ y=\bar z$. For the outward normal of either $O_i$ use $\partial_n$. With $T_E=P(1_M u(Y))$, we have for every $p$ away from the two oval boundaries
\[
 T_E(p)\ \ge\ \frac1{2\pi}\sum_{i=A,B}
    \int_{\partial O_i}\!
        \left[(u(z)-H(z,\bar z))|\partial_n s_p(z)|
                     +s_p(z)|\partial_n u(z)|\right]\,d\ell(z).
                                                                    \tag{1}
\]
The notation $H(z,\bar z)$ is for the lifted physical germ. No information about the size, visibility, or eventual ordering of the joint system is needed.

If $I$ is the full inaccessible set of directions as in NBS46-1, it is symmetric up to null sets. For any bounded nonnegative $f$ supported on $I$, with $u=P f$, the analogue of (1) holds with $H=0$, with $u(\bar z)$ in place of $u(z)$ and $T_f=P(1_M u(Y))$. In particular, for all $p\in O_B$,
\[
                T_f(p)\ge 2 u(\bar p),\qquad
         \int_M P_\xi(p)P_\eta(Y(\xi))\,\frac{d\theta_\xi}{2\pi}
                         \ \ge\ 2P_\eta(\bar p)
                 \quad\text{for a.e. }\eta\in I .                    \tag{2}
\]
Consequently $|I|<2\pi/3$ if $|I|>0$, and a fortiori the ideal boundary projection is nonempty on a set of length greater than $4\pi/3$. Here a nonempty ideal projection refers to nonzero terminal intensity, not a claim of positive active-price atoms. In defining the full inaccessible set one can take the common zero set of the circle densities of a positive compact-source exhaustion in both coordinates; projected null events then agree with the componentwise terminal null events by NBS46-1.

## 1. The subharmonic test with the full joint probability removed

On $S$ put
\[
                    U=\max(u(x),u(y))-H .
\]
It is bounded, nonnegative and subharmonic. On actual terminal paths its limit is zero at every joint end up to null sets, even for unpriced motion; this follows from the martingale limits of $u$ and of the joint probability. At an ordinary $x$ departure it is $u(Y(\xi))$, with the analogous value at an ordinary $y$ departure. For a nonsymmetric datum on the inaccessible set instead use $U=\max(u(\bar x),u(y))$. This has the same first ordinary value and at a $y$ departure has value $u(\overline{Y(\xi)})$. In this case no subtraction is needed because all the corresponding ideal data are inaccessible. The reflected disk function $u(\bar x)$ is harmonic.

Take
\[
                 m_p=\min(s_p(x),s_{\bar p}(y)).
\]
First use a nonzero $p$ with no simultaneous pole on $S$ and not on a real wall. This is dense among the permitted parameters: the projected analytic set is closed locally in the punctured product and cannot contain an open piece of the maximally totally real diagonal. Indeed a holomorphic function vanishing on such an open piece vanishes in its complex neighborhood by its local power series. The minimum is bounded for such a $p$ by absence of simultaneous poles and satisfies $m_p\le C_p m$, with $m$ from NLT43-1. Near a small projected Green height this uses ordinary disk kernel comparability for fixed poles, and elsewhere boundedness suffices. It tends to zero at death. It is therefore the minimal potential of its positive source $\nu_p=-\Delta m_p$ by bounded convergence on exhaustion.

Use increasing finite compact restrictions $\nu_j\le\nu_p$ with minimal potentials $v_j\uparrow m_p$. Then
\[
           \int U\,d\nu_j+\int v_j\,d\Delta U
                  =\int U_{\rm end}\,d\mathbb P_{\nu_j}
                  \ \le\ 2\int_M P_\xi(p)\,u(Y(\xi))\,d\theta_\xi . \tag{3}
\]
To verify the equality, apply the Riesz formula for the bounded subharmonic $U$ on relatively compact regular domains, integrate over $\nu_j$, and exhaust. Green symmetry and monotone convergence give the second term, and Brownian convergence gives the terminal term. With the convention $-\Delta G_{\mathbb D}(\cdot,p)=\delta_p$ for the inverse Laplacian (so $G_{\mathbb D}=s_p/(2\pi)$) no additional factor occurs.

For the inequality on ordinary $x$ departures, their price relative to $s_0(x)$ is at most $\lim s_p(x)/s_0(x)=P_\xi(p)$. The compact-source list accounting applies to $v_j$ after division by $C_p$, and the occupied ordinary list has at most one position over the projected input, by NLT43-4 and NBS46-1. The finite-list zero-price exclusion or the positive-price result there excludes any unaccounted ordinary mass. These facts hold for the compact restriction of the shifted tie source too: its potential is bounded by $C_p m$, and on every component charged by it the ordinary null sets are the same by positivity of hitting probabilities and of the compact-source potentials, as in NLT43-6. Equivalently one can apply the last-window occupation comparison directly with the bound $v_j/s_0(x)\le s_p(x)/s_0(x)$ at ordinary departures. The $y$ contribution has weight $P_\xi(\bar p)$ and is equal by conjugation. This proves (3). Nonnegative monotone convergence yields the same inequality for $\nu_p,m_p$ without assuming $\nu_p$ finite.

## 2. The two actual ovals

Along the physical oval the two Green values agree. The local holomorphic Schwarz germ sends its tangent derivative to the conjugate derivative and the normal to minus the conjugate normal. Consequently $\nu_p$ on the oval has density $2|\partial_n s_p|$, as in N279. Likewise the jump measure of $\Delta U$ there has density $2|\partial_n u|$ for a symmetric datum or $2|\partial_n(u(\bar z))|$ in the other case. Subtraction of $H$ makes no change to this jump. These assertions apply on the ordinary analytic wall charts; isolated points do not affect the lower bounds. The real ovals are disjoint, and additional contributions in (3) are nonnegative. Division by $4\pi$ gives (1). The same argument gives its stated reflected version. Pass to all indicated poles by the continuity of the wall integrals off the ovals and of the right side of (3).

For $H=0$ put $v(z)=u(\bar z)$. Green's identity on a wall containing $p$ gives
\[
 \int_{\partial O_i}\big(s_p\,\partial_n v-v\,\partial_n s_p\big)d\ell
                           =2\pi v(p).
\]
The integrand in the reflected bound majorizes the displayed integrand, since $s_p,v$ are nonnegative. Both walls contain $p\in O_B$, proving the first part of (2). The kernel version follows by testing all bounded nonnegative $f$ supported on $I$, first for a countable dense set of $p$ and then by disk continuity, using the integrability from Fubini as in NBS46-1.

At $p=0$ take $f=1_I$. Then
\[
           2|I|\le\int_M u(Y(\xi))\,d\theta_\xi
                      < |M|\le 2\pi-|I|
\]
if $|I|>0$, using the positive ordinary mass supplied by N291, the unique ordinary list, and $u<1$ in the disk for a proper positive set. This proves the length estimate.

## 3. Where the obstruction stops

The analogous replacement of $u-H$ by $u$ is invalid on a closed set carrying genuine joint traffic. A small ordinary kernel on such a set forces a small normal gradient on both true ovals via (1), but positivity of $H$ can remove the main Green lower bound. For an inaccessible set, (2) is a pointwise lower bound from every interior pole, not a contradiction for a small set if ordinary marks approach the circle. It uses no maximum principle on a finite-level active part and makes no change of incident wave.
