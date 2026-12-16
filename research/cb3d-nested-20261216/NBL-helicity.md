# NBL. Positive-helicity tests for an actual axial strict shell

Status: local proofs and obstructions. The full decision remains open.

## NBL-1. Two different two-dimensional kernels, with a common one-dimensional line

Let $k>0$, $d=e_z$, $p=e^{ikz}$ in coaxial coordinates with the origin chosen so the incident phase is unchanged. In a proposed physical match, uniqueness of the exterior problem for $A$ makes its total axial. Rellich gives equality of the totals throughout the connected exterior of $B$. Thus the infinitesimal generator of axial rotations annihilates the outer total and is tangent to the wall of $B$ wherever the pressure is nonzero. Such points are dense by boundary Cauchy uniqueness, so the smooth field is tangent everywhere. Its flow preserves the full wall and bounded material. This is the axial symmetry step of R2467, also used in N-OR. Put
\[
 a=(1,-i,0),\quad D=\partial_x-i\partial_y,\quad V=\partial_z-ik,\qquad
 F_b u=(\operatorname{curl}+k)\operatorname{curl}(bu)
       =\nabla\partial_bu+k^2bu+k\nabla u\times b .
\]
Here $b=a,d$ and the last formula is for a Helmholtz solution. Each $F_b$ has curl eigenvalue $k$ and is solenoidal. For $b=d$ the cylindrical entries are
\[
 (u_{\rho z},-ku_\rho,u_{zz}+k^2u).
\]
For $b=a$ the three Cartesian combinations $F_x+iF_y,F_z,F_x-iF_y$ are
\[
                        -V^2u,\quad DVu,\quad D^2u .
\]
These follow by expanding the cross product and using $\Delta_\perp u=-u_{zz}-k^2u$.

On every connected axial open set the axial scalar kernels are
\[
 \ker F_d=\operatorname{span}(p,\bar p),\qquad
 \ker F_a=\operatorname{span}\big(p,p(\rho^2+2iz/k)\big).
\]
Indeed the first follows from $u_\rho=0$. For the second, $D^2u=e^{-2i\varphi}(u_{\rho\rho}-u_\rho/\rho)$ forces $u=f(z)+\rho^2g(z)$ locally at positive radius. Then $DVu=0$ gives $g=Cp$, $V^2u=0$ gives $f=(A+Bz)p$, and Helmholtz gives $2ikB+4C=0$. The polynomials are regular through the axis and local agreement extends by analyticity. This also excludes logarithmic or hidden torus modes.

Let $\phi$ be any axial Dirichlet mode in the strict shell, with material-outward pressure $q_D$ on each wall, and outgoing scalar layer $S_Dq_D$ for the kernel $e^{ikR}/(4\pi R)$. Its zero extension is $S_Bq_B-S_Aq_A$ by the distributional Helmholtz equation and outgoing uniqueness. Set $H=S_Bq_B$ on $B$. Then $F_b\phi$ has a smooth componentwise outgoing Helmholtz continuation throughout the exterior of $A$ if and only if $H$ belongs to the corresponding displayed kernel on $B$. Indeed $F_b H$ in the interior and that continuation plus $F_bS_A q_A$ in the exterior of $A$ agree in the shell. The patched entire outgoing field vanishes. Conversely $F_bH=0$ provides the continuation $-F_b S_Aq_A$.

If either test holds, the kernel formula extends $H$ by an explicit entire wave $P$. Then $P-S_Aq_A$ equals $\phi$ in the shell, has zero traces on both walls and is the total for the same $P$ in either exterior, with identical scattered field there by Dirichlet uniqueness. A nonzero $\phi$ requires $P\ne0$. Thus the first polarization by itself permits both polar directions, the second permits a forward first angular jet, and their joint outgoing test permits exactly the line of the prescribed wave, which one can normalize by its coefficient. The proof does not require an outgoing scalar continuation of arbitrary shell modes.

More generally demand outgoing continuation of all $D^a V^{n-a}\phi$, $0\le a\le n$, for $n\ge1$. The joint admissible entire inputs are exactly the span through derivative order $n-1$ at $t=1$ of
\[
                         e^{ikzt}J_0(k\rho\sqrt{1-t^2}).
\]
In fact the same patching works for each derivative. With $s=\rho^2$, $D^aV^{n-a}(pW)=2^a(x-iy)^a p\,\partial_s^a\partial_z^{n-a}W$, so $W$ is polynomial of total degree below $n$ in $(s,z)$. Its equation is
$4(sW_{ss}+W_s)+W_{zz}+2ikW_z=0$, determining every coefficient from the polynomial $W(0,z)$ by successive powers of $s$. The indicated derivatives give such solutions by the Bessel power series, with independent axis polynomials $(ikz)^j$. This is a filtration of possible incident waves. It supplies no new matched derivative from a matched zeroth term.

## NBL-2. The exact two end powers

Use $\nu=c e_\rho+s e_z$, $\tau=s e_\rho-c e_z$, so $\tau\times e_\varphi=\nu$. Now $s$ denotes the axial component of the normal. For any actual or shell field with pressure $q$, $H_q=\Im(\bar q\partial_\tau q)$. The two powers of the curl fields, using the normal of the material, are
\[
 \begin{split}
 {\cal P}_d &=\tfrac1{2i}\int(\overline{F_d}\times F_d)\cdot\nu\,dS
                 = k\int cs H_q\,dS,\\
 {\cal P}_a &=\tfrac1{2i}\int(\overline{F_a}\times F_a)\cdot\nu\,dS
                 =-k\int cs H_q\,dS-k^2\int s |q|^2\,dS .
 \end{split}
\]
The cross entry vanishes by azimuth. Indeed the tangential traces are
\[
 \big((s q)',-kcq\big),\qquad
 e^{-i\varphi}\big((c q)'+ikq,\ -icq/\rho+ksq\big).
\]
Primes are along $\tau$. The extra term in the second power is $-(c^2|q|^2)'/(2\rho)$, integrating to zero against $2\pi\rho\,d\ell$ since the meridian is closed or $c=0$ at smooth poles. The curl identity makes each power independent of the bank for every shell mode.

For a genuine pure total with scattered term $e^{ikr}f(\omega)/r+O(r^{-2})$, put $t=d\cdot\omega$. These powers are strictly positive and equal
\[
 {\cal P}_d=k^4\int(1-t^2)|f|^2,\qquad
 {\cal P}_a=k^4\int(1-t)^2|f|^2
\]
with sphere measure. Indeed both polarizations annihilate $p$. The outgoing symbol is $k^2(b-\omega(\omega\cdot b)+i\omega\times b)$, satisfying $\omega\times F=-iF$, with squared norm twice the corresponding weight including $k^4$. Nontransparency follows from Rellich and the nonzero incident trace. Thus the two powers together give precisely the $H_q$ moment of NGA-3 and the longitudinal force of NHO-2, including signs. Their nontrivial inequality $0<\int cs H_q<-k\int s|q|^2$ is a necessary one-wall statement. Its equality of values on the two banks is automatic.

## NBL-3. One infinitesimal rotation and polynomial translations force scalar feedback

Suppose an actual axisymmetric problem with incident $p+Hh$, smooth zonal $h$, $Hh(x)=\int e^{ikx\cdot\omega}h(\omega)\,dS(\omega)$, scattered coefficient $f$ as above, $f\not\equiv0$. The amplitude $f$ is analytic by the compact boundary representation. No continuation of the solution across the wall is assumed.

For a vector field let $P=\nabla/(ik)$, and write
\[
 \mathscr L_j X=(e_j\times x)\cdot\nabla X-e_j\times X,\quad
 T=A_0(P)+\sum_{j=1}^3 A_j(P)\mathscr L_j
\]
with arbitrary complex polynomials $A_j$ in three variables. Covariant rotations are obtained by differentiating $R^{-1}X(Rx)$, so both kinds of generator preserve the curl equation. Fix **one** $b=d$ or $a$. Test the field $T F_b U$ by the curl power of NBL-2 on the complete actual wall. Then all such powers are nonnegative if and only if
\[
                     h=\lambda f,\quad
               1+2\Re(C\lambda)\ge0,\qquad C=2\pi/(ik).
\]
They all agree with the pure outgoing prediction formed from the measured $f$ if and only if $h=\lambda f$ with **real** $\lambda$.

To see this, label the inward amplitude by incoming propagation direction, the antipode of the observing point. The two amplitudes left after the pole is killed are
\[
       M_b(f+C h),\qquad -M_b C h,\qquad
 M_b=k^2(b-\omega(\omega\cdot b)+i\omega\times b).
\]
The coefficients for $Hh$ follow by integration in the cosine relative to the observing ray and integration by parts at its endpoints. The angular average is smooth there by averaging Taylor polynomials in the normal plane. Applying the physical generators gives the angular operators obtained by replacing $P$ by $\omega$ and $\mathscr L_j$ by $(e_j\times\omega)\cdot\nabla_\omega-e_j\times$. This follows also by differentiating rotations of the two asymptotic amplitudes. Denote the resulting operator by $\widehat T$. At each observing ray the opposite circular lines of the outward and inward branches are Hermitian orthogonal. Thus twice the power equals
\[
          \int|\widehat T(M_b(f+C h))|^2
                   -\int|\widehat T(M_b C h)|^2 .
\]
Each $\widehat{\mathscr L}_j$ preserves the helicity line $\omega\times X=-i X$ by rotation covariance.

Multiplying the coefficients of any one $T$ on the left by an additional polynomial $Q(P)$ tests the same integrand against $|Q(\omega)|^2$. At any point $\omega_0$ the normalized weights from $Q=((1+\omega\cdot\omega_0)/2)^N$ concentrate there, by elementary one-dimensional integration. Hence the integrand is nonnegative pointwise for every choice of operator. Away from the poles $M_b$ spans the helicity line. Factoring it out turns the zeroth and rotation values on a scalar $g$ into $g$ and $L_jg+\alpha_jg$ with fixed smooth $\alpha_j$ and $L_j=(e_j\times\omega)\cdot\nabla_\omega$. Thus the two linear functionals giving arbitrary combinations of the value and first derivatives of $f+C h$ and $C h$ obey a pointwise norm domination for every combination. The kernel of the former lies in that of the latter, so their rows are proportional or both zero. Subtracting shows
\[
                        f\,dh-h\,df=0
\]
off the poles. This gives $h=\lambda f$ on each nonzero latitude interval. The analytic zonal $f$ has only isolated finite-order zeros in the open latitude interval. Smoothness across each zero equates the constants by differentiation at its first nonzero order. Continuity gives the conclusion on the whole sphere. Substitution gives the displayed factor in every quadratic form, proving both claims because $M_b f$ is nonzero somewhere.

In particular any genuine R998 forward-belt case admits a **single finite polynomial test with a negative wall power**, on either chosen polarization and on both banks, despite having a genuine outgoing scattered field. Its $h$ is nonzero on the belt and zero on an open set, while $f\not\equiv0$. No knowledge of an infinite list of frequency data is used. The implication is within the smooth-admixture class and does not presume that every shell mode continues to such an experiment.

## NBL-4. Exact blind direction including the conjugate fields

The real $\lambda$ in NBL-3 survives **all** higher Euclidean derivatives and simultaneous quadratic curl powers of the annihilated descendants and their time reversals. This is an algebraic obstruction to such measurements, not an existence assertion for a mixed double wall at real gain. Indeed, putting $\gamma=C\lambda\in i\mathbb R$, the ordered outgoing/incoming amplitudes of each descendant are obtained from those predicted by its scattered pattern alone by the same constant matrix
\[
       M=\begin{pmatrix}1+\gamma&\gamma\\-\gamma&1-\gamma\end{pmatrix},
       \qquad M^*\operatorname{diag}(1,-1)M=\operatorname{diag}(1,-1).
\]
The second column comes from conjugation, which swaps the two labelled branches and conjugates antipodally. Every physical translation derivative and covariant rotation acts by the same angular operator on both labelled branches. The matrix therefore survives arbitrary compositions, linear combinations, and Hermitian cross powers with all of these fields. This proves the claim with both $F_a$ and $F_d$ at once.

For scalar Green fluxes the same blindness even persists for arbitrary scalar Euclidean derivatives that do not annihilate the atom when its exact interference is retained. The difference between the predicted field $p+U^s$ and the actual $p+U^s+H(\lambda f)$ is an entire solution. Its cross Green forms with all derivatives of $p$ vanish by integrating inside the wall. The rest is exactly the two-channel calculation above, using scalar flux at infinity with opposite signs and cancellation of the oscillating cross terms. One must keep the mixed terms between $p$ and $U^s$ in both predictions. There is no conclusion that the predicted field has zero wall trace in the mixed case.

## NBL-5. A real symmetric finite pencil and a bound on the number of undetected gains

Keep both complete walls, no nonresonance assumptions. Normalize far amplitudes by the leading term $e^{ikr}f/r$. The following reduction quantifies what survives the entire NBL-3 calibration without assuming that a mixed incident continuation exists for arbitrary shell modes.

Let $E$ be the complete axial shell eigenspace. Define
\[
  f_\phi(\omega)=-\frac{1}{4\pi}\int_{\Gamma_B}e^{-ik\omega\cdot x}q_{B,\phi}(x)dS,
  \qquad M=f(E),\quad E_s=\ker f,\quad r=\dim M,\quad \beta=k/(4\pi).
\]
Use $H$ for the Herglotz integral. Here $A_0\phi$ denotes the **interior** cosine layer on $B$ with density $q_{B,\phi}$ and kernel $\cos(kR)/(4\pi R)$. In $B$,
\[
                 S_B^+q_{B,\phi}=A_0\phi-i\beta H f_\phi .
\]
This follows by averaging a plane over the sphere. Thus a genuine match for $p+H(\lambda f)$ with its actual common $f$ is equivalent to
\[
                 A_0\phi-z H f_\phi=p,\qquad z=\lambda+i\beta .       \tag{5}
\]
Indeed in a match the zero extension of the total through $B$ equals its entire input minus the outgoing layer by the usual jump calculation. Conversely (5) yields $S_B^+q_{B,\phi}=p+\lambda Hf_\phi$ in $B$. The shell representation in NBL-1 gives the inner total for this input, with the correct trace at $B$ and common far amplitude $f_\phi$.

For $\phi\in E_s$ the outgoing layer vanishes outside $B$ by Rellich, so $A_0\phi$ has zero trace on $B$. Its interior value is injective on $E_s$ by the jump and boundary uniqueness. Let $\mathcal T=A_0 E_s$. The real motion here uses complex conjugation on fields and $v(\omega)\mapsto\overline{v(-\omega)}$ on angular functions. The map $f$ intertwines these real structures. Select real lifts $\phi_j\in E$ of an orthonormal real-structure-fixed basis $f_j$ of $M$ for $1\le j\le r$, and put $q_j=q_{B,\phi_j}$. For functions on $\bar B$ write
\[
          \ell_j(g)=-\frac1{4\pi}\int_{\Gamma_B} q_j g\,dS,
          \quad b=(\ell_j(p))_{j=1}^r,\quad K_{jl}=\ell_j(A_0\phi_l).
\]
Thus $\ell_j(H f_l)=\delta_{jl}$ by the definition of $f_j$ and Fourier conjugation, $\ell_j(\mathcal T)=0$, and $K$ is a **real symmetric** matrix by symmetry of the integrable cosine kernel. The space $\mathcal T+HM$ is direct. In the quotient of the finite-dimensional span of $\mathcal T,HM,A_0E,p,\bar p$ by $\mathcal T+HM$, define
\[
              b_1=[p],\qquad Jx=\left[\sum_l x_l A_0\phi_l\right].
\]
We have $b_1\ne0$. Indeed $p-Hv$ with $v\in M$ cannot vanish on all of $\Gamma_B$: $v$ is the Fourier transform of a compact axial measure, so NAG-04 as applied in N72 excludes this one-atom transparency. No such exclusion is used for arbitrary smooth Herglotz densities.

For $\Im z\ne0$ the exact equations are consequently
\[
              x(z)=(K-z I)^{-1} b,\qquad Jx(z)=b_1.                \tag{6}
\]
Necessity is evaluation by $\ell$ and projection to the quotient. Conversely if (6) holds, the residual of (5) for $\sum x_l\phi_l$ belongs to $\mathcal T+HM$ and has all $\ell_j$ zero. It is in $\mathcal T$, so a unique silent lift in $E_s$ cancels it. This proves sufficiency and uniqueness of the normalized matched shell state at each such parameter. In particular $r=0$ or $b=0$ gives no solution.

Let $\mathcal K=\operatorname{span}\{\Pi_\mu b:\Pi_\mu b\ne0\}$ over the distinct active eigenvalues $\mu$ of $K$, $\Pi_\mu$ their spectral projections, and let $s=\dim\mathcal K$. Count off-real solutions to (6) with multiplicity given by the minimum vanishing order of the components of $Jx(z)-b_1$. Their total number $N$ satisfies
\[
       N\le s,\qquad N\le 1+\dim(\mathcal K\cap\ker J).              \tag{7}
\]
For the first bound multiply by $\prod_{\mu\ {\rm active}}(\mu-z)$ to get a vector polynomial of degree exactly $s$ since $b_1\ne0$. For the second, take the vectors $x^{(\ell)}(z_j)/\ell!$ at all roots up to their multiplicities, starting at $\ell=0$. They are independent. A dependence in the basis $\Pi_\mu b$ would yield a linear combination of fractions $(\mu-z_j)^{-\ell-1}$ zero at the $s$ distinct active values of $\mu$. Its numerator has degree at most $N-1<s$, so the rational function vanishes identically, contradicting uniqueness of partial fractions. The $J$-images are $b_1$ for the zeroth vectors and zero for all others, proving (7).

Every blind **real** gain is counted on the horizontal line $\Im z=\beta$, including $\lambda=0$ at $z=i\beta$. If $\mathcal K\cap\ker J=0$ there can be at most one and it must be simple. This does not force its location away from $i\beta$. The bounds apply to actual geometries without assuming simple shell eigenvalues, no silent modes, or positivity of a shell extension.

## NBL-6. Finite wall-power screening and the remaining pure input

For fixed walls let $\mathcal W$ consist of all actual matched solutions for arbitrary inputs $\alpha p+Hh$ with $\alpha\in\mathbb C$ and $h$ smooth zonal. This is a vector space injecting into $E$. If the restriction vanishes, continuation makes the total zero, so its entire input is outgoing and zero. Fourier uniqueness separates the atom and smooth density. Each calibrated difference in NBL-3 is a Hermitian form on $\mathcal W$, built from a complete wall flux and the scattered pattern of the same solution. The real linear span of these forms has dimension at most $(\dim_\mathbb C\mathcal W)^2$. A finite subcollection spanning it therefore imposes every calibrated equality. The selection assertion gives no uniform order bound independent of geometry.

On solutions with $\alpha=1$, $f\ne0$, the simultaneous zero set of all these calibrated differences is precisely a finite list of at most $s$ solutions by NBL-3 and (7). The exclusion $f=0$ matters, since transparent entire solutions, if present for a general smooth correction, contribute zero powers. Within the normalized list, a single mixed pairing distinguishes $\lambda=0$. Fix one polarization $b$ and take the outgoing vector
\[
                          Y=-F_b S_A^+q_A
\]
in the exterior of $A$. On the shell it is regular and at infinity has amplitude $M_b f$. With the cross power sesquilinear, conjugate-linear first, one has on **either** wall
\[
             {\cal P}(Y,F_b U)=(1+C\lambda)\,{\cal P}(Y,Y),
                     \qquad {\cal P}(Y,Y)>0.
\]
This follows at infinity using the labelled amplitudes of NBL-3 and the zero incoming part of $Y$, and on the inner wall by taking its exterior limit. Its imaginary part is zero precisely for $\lambda=0$ on the real-gain list. The use of an additional outgoing field made from the true pressure breaks the two-channel invariance of NBL-4. At a pure match the two vector arguments are identical everywhere by NBL-1, so no strict sign follows. Nothing here proves $J(K-i\beta I)^{-1}b\ne b_1$ for all legal geometries.

## NBL-7. Failure of a sign argument from the pencil alone

Already abstractly in a single active real coordinate with one residual real coordinate, $K=0$, $J=1$, $b=-i\beta$, $b_1=1$ gives $x(i\beta)=1$ and a simple root at the prescribed pure value. This is only an algebraic countertest of real symmetry, upper half-plane location, nonzero residual and the two counting estimates. It is not a geometric realization. A proof needs an additional relation of the actual residual $J,b_1$ to the measured pressure or a different obstruction.

## NBL-8. Complete off-diagonal information on the finite blind list

Suppose the list in NBL-6 has $n>0$ members. Write their distinct real gains $\lambda_j$ and corresponding normalized fields and patterns $U_j,f_j$ (new indices). The $f_j$ are independent by the fraction argument in NBL-5 using the distinct $z_j=\lambda_j+i\beta$. Fix one polarization $b$ and permit arbitrary finite products of the physical generators in NBL-3 and linear combinations. On $\operatorname{span}(U_j)$, the real span of the calibrated Hermitian power differences is **exactly the space of Hermitian matrices with zero diagonal in this basis**.

In fact at a labelled angular point write $g_j=M_b f_j$. In the two-channel formula, entry $i,j$ of the calibrated difference for $2\mathcal P$ has integrand
\[
        C(\lambda_j-\lambda_i)
        \,\overline{\widehat T g_i}\cdot\widehat T g_j .
\]
This uses the reality of the gains. The diagonal vanishes. At any point off the poles choose the analytic nonzero frame $M_b$ for the circular line. Finite products of covariant rotations in this frame span all finite jets of the scalar coefficient evaluated at that point: two rotation fields span the tangent space, the connection terms have lower order, and their ordered products span every highest homogeneous derivative by the symmetric powers of the two tangent directions. Induction cancels the lower terms. Since the analytic functions $f_j$ are independent, evaluation of their jets up to **some finite order** is injective on their span at the chosen point. Otherwise the descending kernels would stabilize to a nonzero combination with every derivative zero there. Thus $\widehat T g_j$ can have arbitrary prescribed scalar values in this frame at that point simultaneously for all $j$, by linear extension of a functional on the finite jet space.

Use the polynomial localization in NBL-3 after this $\widehat T$. The normalized localized matrices converge entrywise to
\[
               [\, C(\lambda_j-\lambda_i)\bar v_i v_j\,]_{ij}
\]
for arbitrary $v\in\mathbb C^n$, with the common nonzero frame length absorbed. The span of the matrices from finite physical tests is finite dimensional and closed, so it contains all these limits. Vectors supported on two distinct indices with arbitrary relative phase produce both Hermitian coordinates for that pair. This proves the assertion. In particular for $n\ge2$ even the uncalibrated powers cannot all be nonnegative jointly on the span of two distinct gains. At a point of joint nonzero $f_i,f_j$ one can cancel the outgoing amplitude by a combination of their fields while keeping the incoming amplitude nonzero, since the two gain columns are independent. Polynomial localization then gives a strictly negative power. A **single** surviving line poses no such conflict.

## NBL-9. The real rank of the residual and the standing exceptional case

In the quotient of NBL-5 the two vectors $b_1,\bar b_1$ are dependent exactly if an entire standing wave
\[
                  p-c\bar p-Hv,\qquad |c|=1,\quad v\in M
\]
vanishes on both walls. Indeed $[p-c\bar p]=0$ requires $|c|=1$ by conjugating and using $[p]\ne0$. Its definition supplies the displayed combination equal to an element of $\mathcal T$ in $B$. Every such element is a silent shell mode in the shell, by the single layer formula and the vanishing exterior of the inner layer, whose far amplitude is the same zero. Conversely any such entire wave vanishing on both walls restricts to a silent shell mode, since its restriction to $B$ extended by zero equals the layer of its outer conormal by the distributional equation and uniqueness. Thus it lies in $\mathcal T$ on $B$. This proves the equivalence. A nonzero standing combination with its two atomic coefficients cannot vanish identically, by Fourier uniqueness. In particular if $E_s=0$ the two residuals are independent. In that case (6) requires at least two real residual directions in the image of $J$ since $J$ is real.

Even with two independent residuals, no silent modes in the algebraic model, simple distinct eigenvalues and full residual rank, one can take $K=\operatorname{diag}(0,1)$, $J=I_2$, $b_1=(1,i)^t$ and $b=(K-i\beta I)b_1$. This has the unique root $i\beta$ in (6). As in NBL-6 this is an algebraic countertest, with no claim of compatible boundary layers.
