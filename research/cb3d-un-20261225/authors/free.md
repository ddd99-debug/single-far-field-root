# Translation correlation on the full wall

**INCOMPLETE — OPEN.** Independent attempt for ref/problem.md. No shape assumptions were used to derive the one-body identities below. Their failure already on strictly nested pairs prevents this strategy from settling the full problem.

## The proposed obstruction

Let $\Gamma_D=\partial D$, $\nu_D$ point into the fluid, and $q_D=\partial_{\nu_D}U_D$. Write $\Phi=e^{ik|x|}/(4\pi |x|)$ and $W_D=\Phi*(q_D\,dS_{\Gamma_D})$. Green representation (or extension of the total by zero and application of $\Delta+k^2$) gives
\[
 W_D=p\text{ in }D,\qquad W_D=-v_D=p-U_D\text{ in }G_D,\qquad
 F_D(\theta)=-\int_{\Gamma_D}q_D(x)e^{-ik\theta\cdot x}\,dS_x .
\]
In particular the potential is continuous. Put $c=k/(8\pi^2)$. For every shift with $\overline A+t\subset B$, not requiring a match, the full cross correlation has a rigid spectrum:
\[
 J_{BA}(t)=\int_{\Gamma_B}q_B(y)\overline{W_A(y-t)}\,dS_y
 =-e^{ikd\cdot t}\overline{F_A(d)}
 -ic\int_{S^2} e^{ik\theta\cdot t} F_B(\theta)\overline{F_A(\theta)}\,d\theta .
 \tag{1}
\]
Indeed use $\overline\Phi(r)=\Phi(r)-ic\int_{S^2}e^{ik\theta\cdot r}\,d\theta$ at $r=x+t-y$, integrate first in $y$, and use $W_B(x+t)=p(x+t)$ on $\Gamma_A$. Thus on an open ball of shifts about zero in strict nesting, equality $F_A=F_B$ forces the correlation to be a sum of one prescribed directional atom and the negative imaginary multiple of a nonnegative spherical density. No shifted incident experiment is used.

One might seek a contradiction between (1) and a nonzero derivative jump of the self correlation $J_{BB}$. There are two distinct issues.

## Every coefficient from exterior derivatives is automatic

For a match in strict nesting, $W_A=W_B$ on $G_B$ by Rellich and continuation. Thus (1) gives for $m=|\alpha|$ and $F=F_B$
\[
 (-1)^m\int_{\Gamma_B}q_B\,\partial^\alpha\overline{W_B}^{\,\mathrm{ext}}\,dS
 =-(ikd)^\alpha\overline{F(d)}
 -ic\int_{S^2}(ik\theta)^\alpha |F(\theta)|^2\,d\theta .
 \tag{2}
\]
The differentiation here acts on the smooth $W_A$ in a whole collar before the exterior jets are identified.

In fact (2) holds for every single smooth obstacle. Put $h=\partial^\alpha\overline{W_B}$ outside $B$. Green's identity equates $\int_{\Gamma_B}q_B h$ to $\int_{S_R} (h\partial_r U_B-U_B\partial_r h)$ on a large sphere. The $p$ part of $U_B=p-W_B$ gives
\[
 \int_{S_R}(h\partial_r p-p\partial_r h)
 =\int_{\Gamma_B}\overline{q_B(x)}(-\partial_x)^\alpha p(x)\,dS_x
 =-(-ikd)^\alpha\overline{F(d)} .
\]
This follows by differentiating the sphere representation of $p(x)$ with the incoming fundamental solution in the interior source variable. For the $-W_B$ part, the two leading amplitudes of $W_B,h$ on the sphere are $-F$ and $-(-ik\theta)^\alpha\bar F$ with factors $e^{\pm ikR}/(4\pi R)$ respectively. Their radial derivatives have leading multipliers $ik,-ik$. All errors are uniformly $O(R^{-2})$ by the compact layer representation. The limit of that part is $-ic\int(-ik\theta)^\alpha|F|^2$. This proves (2) at all orders, without convergence of a Taylor series for the exterior field being assumed.

## Exact loss at the physical self correlation

For a unit vector $e$, the right derivative of $J_{BB}(se)$ at zero is the first directional exterior expression from (2) **minus**
\[
 \int_{\{\nu_B\cdot e>0\}}(\nu_B\cdot e)|q_B|^2\,dS .
\]
The left derivative has the same formula with $<0$. Indeed $y-se$ enters the material for $s>0$ and $\nu_B\cdot e>0$, replacing the exterior gradient $ikd\,p-\nu_B q_B$ by the interior $ikd\,p$. At tangencies the directional derivatives agree. The continuous piecewise smooth layer has bounded weak gradient in a collar, giving domination. The jump is $-\int|\nu_B\cdot e||q_B|^2<0$ because there is an open transverse patch and boundary Cauchy uniqueness forbids vanishing pressure there.

For a putative strict match the right term of (1) is smooth. Yet for sufficiently small shifts
\[
 J_{BA}(t)-J_{BB}(t)=
 -\int_{\{y\in\Gamma_B:\ y-t\in B\}}q_B(y)\overline{U_A(y-t)}\,dS_y .
\]
The translated points all avoid $\bar A$, and the complementary exterior terms coincide. The two derivatives of this correction give exactly the missing terms with opposite signs to the loss above. Thus replacing the cross correlation by the physical self correlation is invalid even infinitesimally. Knowing every exterior coefficient in (2) does not authorize that replacement.

## Countertests and scope

* With incident $p+\int a(\theta)e^{ik\theta\cdot x}\,d\theta$, (1) acquires $-\int a(\theta)e^{ik\theta\cdot t}\overline{F_A(\theta)}\,d\theta$ and all fields and far fields refer to that incident. The same correction propagates through the sphere calculation. This accounts for the mixed incidence in ref/R998.md. Removing the smooth incident term gives no obstruction via (2).
* For a separated common reflector unchanged in both obstacles, the strict shift neighborhood around zero is absent. The one-body identities persist for disconnected obstacles. For general crossings the step $W_B(x+t)=p(x+t)$ on all of $\Gamma_A$ fails and no equality in a hidden common chamber was used.
* The unresolved issue already for strict nesting is excluding a **physical** continuation through the wall with a second compact source boundary. Neither the entire scalar expression in (1) nor the compulsory cusp of $J_{BB}$ gives that exclusion. No general uniqueness conclusion or legal counterexample follows.

