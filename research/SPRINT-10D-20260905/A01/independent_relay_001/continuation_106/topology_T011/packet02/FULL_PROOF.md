# Complete proof and carrying source corpus

# Exact dependency and physical scope for this mathematical object

The mathematical object is exactly the three statements in STATEMENT.md. Part A is the exposed-tail radial-web test; Part B is the distinct complete torus countertest; Part C is the coincident-rim radial-web test. The proofs are complete field arguments, not statements about the original full CB/SC quantifiers. H and C105 G1 are not carrying dependencies of this object.

Part A defines its own finite materials, common energy space, actual plane load, full outgoing sphere operator, limiting energy space and physical fields. Its proof derives the all-degree sphere multiplier estimate, the compact perturbation, limit injectivity, uniform inverse by contradiction, strong convergence, retained screen trace and ray contradiction. It does not assume an inverse uniform in width or identify the closed union with an unproved larger screen space. Standard Sobolev trace/zero-extension on smooth domains and smooth interior patches, Rellich compact embedding on a ball, Lax-Milgram, the Fredholm alternative for a compact perturbation, and interior analyticity for the constant-coefficient Helmholtz equation are used at their stated ordinary energy-space scope.

Chandler-Wilde, Hewett, Moiola and Besson, Boundary element methods for acoustic scattering by fractal screens, DOI 10.1007/s00211-021-01182-y, arXiv:1909.05547, Definition2.2 and Lemma2.5, provide method provenance. The complete relevant abstract statement and a direct specialized proof occur in Part A. The original definitions, full statement and proof were read. No planar-screen scattering theorem is imported. Full public PDF/extraction remains LOCAL_ONLY and is not part of this packet or service input. No external source is required to supply an omitted step of the specialized argument.

Part B uses precisely these four blocks from the frozen internal C095 torus_operator.tex: ph:ring-kernel, ph:kernel-estimate, ph:source-area and ph:disk-inverse, with their definitions and complete proofs. The source is copied byte-exact into this packet and bound by SHA256. It has fixed positive tube radius, fixed frequency and the exact invariant density sector. Part B chooses k=1, source radius1, representation parameter eta=1, common ring major radius R, and delta in [1,3] for the new separated target. It proves the off-wall target estimate separately, retaining source area and both parameter derivatives. The complete disk inverse is used on C(Gamma1); no shell nonresonance or freely chosen load is assumed.

Other sections of that complete source are supplied for source context only. The central analytic inverse, its finite certificates, control loops, torus illumination quadrature, small-radius beam coefficient, multi-component terminal conclusion, and compact degree are not dependencies. The current proof needs no historical service or reviewer verdict. C096, C033, C101/C103 exclusions and C104/C105 evidence are not carrying theorems here. C096's enclosing-sphere facts are reconstructed directly in Part A. The earlier confocal diagnostic is not included as a new theorem.

The DLMF integral identity cited as an alternate formula in the internal source is not an additional unseen theorem premise: that source independently derives the two-dimensional outgoing fundamental solution, its logarithmic normalization and its sign. The exact wave-number/radius conditions used here are positive and fixed.

All actual source coefficients are fixed by exp(i y_3). Only the scattered fields are outgoing. The Gaussian proof acts on the full three-dimensional energy space; exact symmetry identifies the physical sector. The torus comparison retains every meridian mode and its finite-R coupling, after exact physical rotational invariance has been proved. It does not silently supply an all-m central inverse. For nested comparisons only the smaller body's field is evaluated at the larger wall, where it is in its own fluid. Each complete exterior and each complete zero wall are kept.

No numerical experiment, interval certificate, finite-mode root or computational residual is a proof input. All calculations are explicit algebra, energy estimates and exact full operators. No formal proof-assistant claim is made.

Part C reuses only Part A Lemmas1--5 after verifying its new decreasing materials, exact limits, connected fluids, zero interior sheet traces, complete fluid tests and common outer collar. It supplies its own complete cap-spectrum proof: the compact positive Dirichlet resolvent on the smooth spherical cap, a complete real L2 eigenbasis with all multiplicities, the actual shell-sector H1_0 trace characterization, projected weak radial equations and high-eigenvalue energy elimination, actual cone-fluid continuation, and radial Gronwall decay. Standard bounded Lipschitz trace characterization, compact embedding and the compact self-adjoint spectral theorem apply on the fixed cap/sector. No numerical cap eigenvalue or assumed nonresonance is used. C101 is not a carrying dependency: its finite-inner-graph, small-t auxiliary scope is different. The staged root note003 and its exact scope addendum are author provenance; the proof stands on the argument included here. No worldwide novelty is asserted.


# Frozen internal torus source

Only the four specified blocks are used; remaining source text is contextual.

```tex
\section{The actual torus operator and its complete local response}
\label{ph:torus-appendix}

This appendix proves the operator and illumination assertions used in
Section~\ref{ph:section}.  We retain an arbitrary fixed $k>0$ here;
the application there has $k=1$.  The cross-section radius is denoted
by $h$, to distinguish it from the central inner radius.  Constants
may depend on the fixed positive tube radii, angles, finite component
count, separation ratios, $k$, and the chosen target compact.  They
are independent of the large common distance parameter $R$ and of
the bounded real phase offsets.

\subsection{Restriction of the three-dimensional operator}

Write $\Gamma=\{(u,v):u^2+v^2=h^2\}$ and parameterize a torus by
\[
 y(s,\varphi)=((R\sin\beta+u)\cos\varphi,
                (R\sin\beta+u)\sin\varphi,-R\cos\beta+v).
\]
Its outward unit normal is $(n_u\cos\varphi,n_u\sin\varphi,n_v)$,
and its surface element is $(R\sin\beta+u)\dd s\dd\varphi$.
Use
\[
 \begin{aligned}
 \Phi_3(x,y)&=\frac{\exp(\ii k|x-y|)}{4\pi|x-y|},\\
 D\sigma(x)&=\int_{\partial C}\partial_{\nu_y}\Phi_3(x,y)
                                \sigma(y)\dd S_y,\\
 S\sigma(x)&=\int_{\partial C}\Phi_3(x,y)\sigma(y)\dd S_y.
 \end{aligned}
\]
Fix $\eta>0$.  With the exterior double-layer trace $\tfrac12\Id+K$,
the equation for the outgoing potential $(D-\ii\eta S)\sigma$ is
\begin{equation}\label{ph:cfie}
 \mathcal A_R\sigma
   =\left(\tfrac12\Id+K_R-\ii\eta S_R\right)\sigma=-f.
\end{equation}
For rotation-invariant data the subspace of rotation-invariant
densities is invariant.  Its norm is the maximum of the $C(\Gamma_j)$
norms over the finite collection.  The following calculation is the
restriction of this exact three-dimensional equation to that
subspace.  A solution of its full trace equation yields an actual
outgoing solution, which exterior Dirichlet uniqueness identifies
with the physical scattering solution.

\begin{lemma}[Exact averaged kernel]\label{ph:ring-kernel}
For one torus put
\[
 A=R\sin\beta,\quad \rho=A+u,\quad\rho'=A+u',\quad
 \delta=|(u,v)-(u',v')|,\quad \mathfrak b=(\rho\rho')^{1/2}.
\]
The single-layer kernel with respect to $\dd s'$ is exactly
\begin{align}
 K_R^S(s,s')&=\frac{\rho'}{2\pi\mathfrak b}
                         J_{\mathfrak b}(\delta),\label{ph:ring-S}\\
 J_{\mathfrak b}(\delta)
  &=\int_0^{2\mathfrak b}
   \frac{\exp(\ii k\sqrt{\delta^2+t^2})}{\sqrt{\delta^2+t^2}}
   \frac{\dd t}{\sqrt{1-t^2/(4\mathfrak b^2)}}.\label{ph:Jb}
\end{align}
For $\delta>0$ its infinite-line comparison is
\begin{equation}\label{ph:J-infinity}
 J_\infty(\delta)=\int_0^\infty
    \frac{\exp(\ii k\sqrt{\delta^2+t^2})}{\sqrt{\delta^2+t^2}}
                      \dd t
   =\frac{\pi\ii}{2}H_0^{(1)}(k\delta),
 \qquad \Phi_2(\delta)=\frac{J_\infty(\delta)}{2\pi}.
\end{equation}
The improper integral has the outgoing oscillatory interpretation.
Both $J$ functions have logarithmic singularity $-\log\delta$.
\end{lemma}

\begin{proof}
At observation azimuth zero, direct Euclidean subtraction gives
$|x-y|^2=\delta^2+4\rho\rho'\sin^2(\varphi/2)$.
The exact area factor is $\rho'\dd s'\dd\varphi$.
Take twice the integral over $0\le\varphi\le\pi$ and substitute
$t=2\mathfrak b\sin(\varphi/2)$ to obtain
\eqref{ph:ring-S}--\eqref{ph:Jb}, including their constants.

Integrating the three-dimensional outgoing fundamental solution
along an infinite straight direction, initially with an outgoing
regulator, gives a two-dimensional fundamental solution.
Its logarithmic coefficient follows by integrating
$(\delta^2+t^2)^{-1/2}$ on a short fixed interval and is
$-(2\pi)^{-1}$.  The outgoing radial Helmholtz equation therefore
identifies it with $\ii H_0^{(1)}(k\delta)/4$.
Equivalently, $t=\delta\sinh s$ transforms the integral into
$\int_0^\infty\exp(\ii k\delta\cosh s)\dd s$; the positive-real-
argument integral formulas for $J_0$ and $Y_0$ give
$(\pi\ii/2)H_0^{(1)}(k\delta)$.  These are DLMF formulas 10.9.9
\cite{DLMF};
the radial equation and logarithmic normalization above independently
fix the same constant and outgoing sign.
\end{proof}

\begin{lemma}[Uniform finite part and first derivatives]
\label{ph:kernel-estimate}
Fix $D<\infty$.  For all sufficiently large $\mathfrak b$, set
$E_{\mathfrak b}=J_{\mathfrak b}-J_\infty$.  Uniformly for
$0\le\delta\le D$,
\begin{equation}\label{ph:kernel-first-bounds}
 |E_{\mathfrak b}(\delta)|+
 |\partial_\delta E_{\mathfrak b}(\delta)|+
 |\partial_{\mathfrak b}J_{\mathfrak b}(\delta)|
       \le C\mathfrak b^{-1/2}.
\end{equation}
At $\delta=0$ the first difference is the difference of logarithmic
finite parts, and the derivatives are their continuous limiting
values.  In particular,
\begin{align}
 \operatorname{FP}J_{\mathfrak b}
 &=\log(8\mathfrak b)+
   \int_0^{\pi/2}\frac{\exp(2\ii k\mathfrak b\sin\theta)-1}
                               {\sin\theta}\dd\theta,
          \label{ph:finite-part}\\
 \partial_{\mathfrak b}\operatorname{FP}J_{\mathfrak b}
 &=\frac1{\mathfrak b}
       +2\ii k\int_0^{\pi/2}
              \exp(2\ii k\mathfrak b\sin\theta)\dd\theta.
          \label{ph:finite-part-derivative}
\end{align}
No claim of unlimited differentiability at the diagonal is needed.
\end{lemma}

\begin{proof}
Put $L_b=\sqrt{\mathfrak b}$, so that $L_b>2D+2$ after increasing
$\mathfrak b$, and write
$F_\delta(t)=\exp(\ii k\sqrt{\delta^2+t^2})/\sqrt{\delta^2+t^2}$.
For $0\le t\le L_b$, the weight in \eqref{ph:Jb} differs from one
by at most $Ct^2/\mathfrak b^2$.  Absolute integration gives
\[
 \int_0^{L_b}|F_\delta(t)|
      \left|(1-t^2/(4\mathfrak b^2))^{-1/2}-1\right|\dd t
       \le C L_b^2/\mathfrak b^2.
\]
For the derivative use, with $r=(\delta^2+t^2)^{1/2}$,
\[
 |\partial_\delta F_\delta(t)|
       \le C\delta(r^{-2}+r^{-3}).
\]
Multiplication by $t^2/\mathfrak b^2$ removes the nonintegrable
diagonal bound.  The integral is bounded by
$C_D(L_b+\log(2+L_b))/\mathfrak b^2$, uniformly down to
$\delta=0$; for fixed $\mathfrak b$ the logarithmic contribution
$\delta\log(1+L_b/\delta)/\mathfrak b^2$ tends to zero.

On the infinite tail $t\ge L_b$, the phase derivative
$kt/(\delta^2+t^2)^{1/2}$ is separated from zero.  Integrating once
by parts gives a bound $C/L_b$, since the amplitude is $O(t^{-1})$
and its differentiated quotient has integrable derivative of size
$O(t^{-2})$.  Its $\delta$ derivative is absolutely bounded by
$C_D/L_b$.  On $L_b\le t\le\mathfrak b$ the extra weight and its
variation are uniformly bounded, so the same integration by parts
has the same bound.

The opposite arc must also be kept.  On
$\mathfrak b\le t\le2\mathfrak b$, put
$t=2\mathfrak b\sin\theta$, $\pi/6\le\theta\le\pi/2$.
The amplitude $2\mathfrak b/(\delta^2+4\mathfrak b^2
\sin^2\theta)^{1/2}$ and its variation are bounded.  Away from
$\pi/2$, the phase derivative is bounded below by
$c\mathfrak b(\pi/2-\theta)$, and the second derivative is
$O(\mathfrak b)$.  The terminal interval of length
$\mathfrak b^{-1/2}$ has absolute integral $O(\mathfrak b^{-1/2})$.
On its complement integration by parts bounds the endpoint term
and the integral of the second derivative divided by the square of
the first by $C\mathfrak b^{-1/2}$.  The amplitude derivative term
obeys the same bound.  The $\delta$ derivative on this part is
absolutely integrable, with the stronger bound $C_D/\mathfrak b$.
These estimates prove the bounds for $E_{\mathfrak b}$ and its
first $\delta$ derivative, including the continuous diagonal limits.

To differentiate with respect to $\mathfrak b$, use the fixed
$\theta$ interval instead of a moving singular endpoint.  Direct
differentiation yields
\begin{equation}\label{ph:Jb-derivative}
 \partial_{\mathfrak b}J_{\mathfrak b}
 =\int_0^{\pi/2}\exp(\ii kr)
       \left\{\frac{2\delta^2}{r^3}
           +2\ii k\left(1-\frac{\delta^2}{r^2}\right)\right\}
                      \dd\theta,
 \qquad r^2=\delta^2+4\mathfrak b^2\sin^2\theta.
\end{equation}
The first term has absolute integral at most $C/\mathfrak b$,
by $\sin\theta\ge2\theta/\pi$ and integration of the resulting
rational majorant on $[0,\infty)$.  On
$\theta\le L_b/\mathfrak b$ the second term is $O(L_b/\mathfrak b)$
after integration.  On the remainder its amplitude is bounded with
bounded variation, and the phase derivative is at least
$c\mathfrak b\cos\theta$.  The preceding endpoint split and
integration by parts prove $O(\mathfrak b^{-1/2})$.

For precision at the diagonal, the first term in
\eqref{ph:Jb-derivative} cannot be set to zero pointwise before
integration.  With $\theta=\delta q/(2\mathfrak b)$ its mass near
zero tends to
\[
 \frac1{\mathfrak b}\int_0^\infty(1+q^2)^{-3/2}\dd q
       =\frac1{\mathfrak b};
\]
the mass outside a fixed small neighborhood tends to zero.  This
is the concentration term in \eqref{ph:finite-part-derivative}.

For completeness, let $\epsilon=\delta/(2\mathfrak b)$ in the
$\theta$ integral.  The nonoscillatory integrand is
$(\epsilon^2+\sin^2\theta)^{-1/2}$.  Subtract
$(\epsilon^2+\theta^2)^{-1/2}$; its limiting difference integrates
to $\log(4/\pi)$, as is seen from
$\int(\csc\theta-\theta^{-1})\dd\theta
=\log\tan(\theta/2)-\log\theta$.
The comparison integral has finite part $\log(2\pi\mathfrak b)$
when $\log\delta$ is added.  The oscillatory-minus-one term has an
integrable limit.  This proves \eqref{ph:finite-part}; differentiating
its nonsingular integral gives \eqref{ph:finite-part-derivative},
in agreement with the concentration calculation.  Terms such as
$\mathfrak b^{-2}\delta^2\log\delta$ need not be smooth to higher
orders and have not been discarded.
\end{proof}

\begin{lemma}[The source-area correction]\label{ph:source-area}
On the same fixed circle the averaged double-layer kernel is
\begin{equation}\label{ph:KD-correction}
 K_R^D=\partial_{n'}K_R^S-\frac{n'_u}{\rho'}K_R^S.
\end{equation}
For both layer operators, as maps $C(\Gamma)\to C(\Gamma)$,
\begin{equation}\label{ph:same-block}
 \|S_R-S_2\|+\|K_R-K_2\|\le C R^{-1/2},
\end{equation}
where $S_2,K_2$ are the two-dimensional operators with kernel
$\Phi_2=\ii H_0^{(1)}/4$ and its source-normal derivative.
\end{lemma}

\begin{proof}
Differentiating $K_R^S=\int\rho'\Phi_3\dd\varphi$ in the source
normal also differentiates $\rho'$.  The physical double layer
differentiates $\Phi_3$ alone; subtracting that area derivative gives
\eqref{ph:KD-correction}.  Write
\[
 K_R^S=\frac{\rho'}{\mathfrak b}\Phi_2(\delta)
              +\frac{\rho'}{2\pi\mathfrak b}E_{\mathfrak b}(\delta).
\]
Here $\rho'/\mathfrak b=1+O(R^{-1})$, and
\[
 \partial_{n'}(\rho'/\mathfrak b)
      =\frac{\rho'}{\mathfrak b}\frac{n'_u}{2\rho'},\quad
 \partial_{n'}\mathfrak b=\frac{\mathfrak b n'_u}{2\rho'},\quad
 \partial_{n'}\delta=\frac{\delta}{2h}.
\]
The last identity is the circle contact identity
$(s'-s)\cdot n'=\delta^2/(2h)$.
Thus the leading two-dimensional normal derivative is bounded on
the diagonal, and Lemma~\ref{ph:kernel-estimate} bounds every
remaining derivative.  Both kernel differences have the majorant
\[
 C\{R^{-1/2}+R^{-1}(1+|\log\delta|)\}.
\]
The logarithm is uniformly integrable on the fixed circle.  Its
integral on a diagonal strip of width $\varepsilon$ is at most
$C\varepsilon(1+|\log\varepsilon|)$.  Absolute integration gives
\eqref{ph:same-block}, and the same strip argument gives continuity
of the outputs.  The common exterior jump remains
$\tfrac12\Id$; no jump is lost in the averaged comparison.
\end{proof}

\subsection{The fixed disk inverse and all cross interactions}

\begin{proposition}[Fixed positive disk inverse]\label{ph:disk-inverse}
For each fixed $k,h,\eta>0$,
$\mathcal A_2=\tfrac12\Id+K_2-\ii\eta S_2$ is an automorphism of
$C(\Gamma)$.  There is no interior Dirichlet nonresonance assumption.
\end{proposition}

\begin{proof}
Remove a short logarithmic diagonal strip from the single-layer
kernel.  Its absolute integral tends uniformly to zero, while the
remaining continuous kernel is a uniform limit of finite-rank
kernels.  The double-layer singularity is weaker and has the same
property.  Thus both operators are compact, and $\mathcal A_2$ is
Fredholm of index zero.

If $\mathcal A_2\sigma=0$, its outgoing combined potential has zero
Dirichlet trace outside the disk and is zero there by the imaginary
Green flux and the complete outgoing Hankel expansion.  The jump
relations give the interior trace $w=-\sigma$ and
$\partial_n w=\ii\eta w$.  Green's identity in the disk yields
$0=\eta\int_\Gamma|w|^2\dd s$, hence both Cauchy traces vanish
and the regular Bessel expansion gives $w=0$, $\sigma=0$.

One may make the null-density regularity in this argument explicit
on the circle.  Separation into $\exp(\ii n\theta)$ gives the exact
exterior combined-field trace multiplier
\begin{equation}\label{ph:disk-multiplier}
 \tau_n=\frac{\ii\pi h}{2}H_n^{(1)}(kh)
                         [kJ_n'(kh)-\ii\eta J_n(kh)],
                    \qquad n\in\mathbb Z.
\end{equation}
It follows by solving the radial single-layer equation, matching
its derivative jump with the Wronskian, and differentiating the
source radius for the double layer; the exterior trace already
includes $\tfrac12\Id$.  The Wronskian excludes a real positive
zero of $H_n^{(1)}$.  The bracket cannot vanish because $J_n,J_n'$
are real and simultaneous vanishing would contradict uniqueness of
their nonzero radial ODE solution.  Hence each Fourier coefficient
of a continuous null density is zero, which proves injectivity
without a regularity assumption on that density.  Fredholm index
zero gives surjectivity and bounded inverse.  Its norm is permitted
to depend on the fixed positive $h$.
\end{proof}

\begin{proposition}[Every finite interaction and the physical inverse]
\label{ph:cross-interaction}
Fix finitely many $(\beta_j,h_j,\kappa_j)$ with
$0<\beta_j<\pi$, $h_j,\kappa_j>0$, whose reference meridian centers
$(\kappa_j\sin\beta_j,-\kappa_j\cos\beta_j)$ are distinct.
Let $R_j=\kappa_jR+O(1)$ with uniformly bounded real offsets.
On $Y=\prod_j C(\Gamma_j)$ put
$\mathcal A_0=\operatorname{diag}(\mathcal A_{2,j})$.
For all sufficiently large finite $R$,
\begin{align}
 \|\mathcal A_R-\mathcal A_0\|_{Y\to Y}&\le CR^{-1/2},
       \label{ph:full-block-bound}\\
 \|\mathcal A_R^{-1}\|&\le2\|\mathcal A_0^{-1}\|,
 &\|\mathcal A_R^{-1}-\mathcal A_0^{-1}\|&\le CR^{-1/2}.
       \label{ph:full-inverse-bound}
\end{align}
These are estimates in the invariant axisymmetric sector of the
actual three-dimensional operator.
\end{proposition}

\begin{proof}
The same-torus blocks are covered by \eqref{ph:same-block}.
For distinct tori, at source azimuth $\varphi$ and target azimuth
zero,
\[
 r(\varphi)^2=\rho_i^2+\rho_j^2
              -2\rho_i\rho_j\cos\varphi+(z_i-z_j)^2.
\]
Distinct reference centers imply $r\ge cR$ uniformly in both
meridian variables.  There are exactly two azimuthal stationary
points, at $0,\pi$, and
\[
 r''(0)=\frac{\rho_i\rho_j}{r(0)},\qquad
 r''(\pi)=-\frac{\rho_i\rho_j}{r(\pi)},
\]
each of magnitude comparable to $R$.  With source area included,
the single-layer amplitude and its required azimuthal derivatives
are bounded.  Source-normal differentiation multiplies this
amplitude by $(\ii k-1/r)(y-x)\cdot n'/r$, so the same bounds
hold for the double layer.  Split neighborhoods of length
$R^{-1/2}$ around both stationary points; their absolute integrals
are $O(R^{-1/2})$.  On the complement integrate by parts using
$r'$: its reciprocal has endpoint size $O(R^{-1/2})$, and the
variation term is bounded by the integral of
$C/(R\operatorname{dist}(\varphi,\{0,\pi\})^2)$.
The amplitude derivative term is no larger.  Every cross kernel
is therefore $O(R^{-1/2})$, uniformly in both meridian variables.

Summing finitely many block bounds proves
\eqref{ph:full-block-bound}.  Fixing this finite count first,
choose $R$ with
$\|\mathcal A_0^{-1}\|\|\mathcal A_R-\mathcal A_0\|<1/2$.
The complete inverse is
\[
 \mathcal A_R^{-1}
  =\sum_{m=0}^{\infty}
       [-\mathcal A_0^{-1}(\mathcal A_R-\mathcal A_0)]^m
                                          \mathcal A_0^{-1}.
\]
This proves \eqref{ph:full-inverse-bound} and includes all repeated
scattering between the tori.  Every resulting potential solves the
genuine three-dimensional exterior Dirichlet problem for its
axisymmetric data.  No uniform inverse in other azimuthal sectors
is asserted or required.
\end{proof}

\subsection{The original plane load and the complete disk coefficient}

For this appendix define
$B_\beta^{(k)}(x)=J_0(k\sin\beta\sqrt{x_1^2+x_2^2})
\exp(\ii k\cos\beta\,x_3)$ and $p_k(x)=\exp(\ii kx_3)$.

\begin{proposition}[Coefficient of the actual plane response]
\label{ph:plane-coefficient}
Let $\sigma_j^0$ be the unique disk density satisfying
$\mathcal A_{2,j}\sigma_j^0=-\exp(\ii kv)$.
For the torus collection of Proposition~\ref{ph:cross-interaction},
\begin{equation}\label{ph:actual-density}
 \sigma_{R,j}=\exp(-\ii kR_j\cos\beta_j)\sigma_j^0+O_Y(R^{-1/2}).
\end{equation}
On each fixed complex compact $K$,
\begin{equation}\label{ph:actual-plane-response}
 \mathcal S_C[p_k](x)=\sum_j
       \exp\!\big(\ii kR_j(1-\cos\beta_j)\big)
       C_{\beta_j,h_j} B_{\beta_j}^{(k)}(x)+O_K(R^{-1/2}),
\end{equation}
where, with $v_{\mathrm{loc}}=(\sin\beta,-\cos\beta)$,
\begin{equation}\label{ph:coefficient-density}
 C_{\beta,h}=\frac{\sin\beta}{2}
     \int_\Gamma(\ii k v_{\mathrm{loc}}\cdot n-\ii\eta)
             \sigma^0(s)\exp(\ii k v_{\mathrm{loc}}\cdot s)\dd s.
\end{equation}
If $q_h$ is the total normal derivative for the actual sound-soft
disk with incident field $\exp(\ii kv)$, the same coefficient is
\begin{equation}\label{ph:coefficient-normal}
 C_{\beta,h}=-\frac{\sin\beta}{2}
       \int_\Gamma q_h(s)\exp(-\ii k\omega_{\mathrm{loc}}\cdot s)
                                   \dd s,
 \qquad \omega_{\mathrm{loc}}=(-\sin\beta,\cos\beta).
\end{equation}
\end{proposition}

\begin{proof}
The actual plane trace is exactly
$p_k|_{\Gamma_j}=\exp(-\ii kR_j\cos\beta_j)\exp(\ii kv)$.
Apply \eqref{ph:full-inverse-bound} to this bounded full load to get
\eqref{ph:actual-density}.  For a source point on one torus write
\[
 e_\varphi=(\cos\varphi,\sin\varphi,0),\quad
 v_\varphi=\sin\beta\,e_\varphi-\cos\beta\,e_3,\quad
 \omega_\varphi=-v_\varphi,\quad
 y=R_jv_\varphi+ue_\varphi+ve_3.
\]
For $x$ on the fixed complex compact, choose the square-root branch
near $R_j$.  Bilinear expansion of $(x-y)\cdot(x-y)$ gives
\[
 |x-y|=R_j+\sin\beta\,u-\cos\beta\,v
                  +\omega_\varphi\cdot x+O_K(R_j^{-1}).
\]
Thus the target factor is
$\exp(\ii k\omega_\varphi\cdot x)$ with the displayed plus sign.
The source-normal derivative has leading multiplier
$\ii k v_\varphi\cdot n$.  Combining the kernel factor
$(4\pi R_j)^{-1}$, the source area $R_j\sin\beta\dd s\dd\varphi$,
and the incoming factor in \eqref{ph:actual-density} gives
\eqref{ph:coefficient-density}.  The exact azimuthal average is
$B_\beta^{(k)}$, since the sign of the transverse direction does
not change the $J_0$ average.  All target modes are included.
The density error is $O(R^{-1/2})$; separated potential evaluation
has bounded norm from $Y$ to the holomorphic sup norm on $K$,
because its kernel is $O(R^{-1})$ and its area is $O(R)$.
This proves \eqref{ph:actual-plane-response}.

For the two-dimensional disk, exterior Green representation gives
the exact scattered field $s_h=-S_2q_h$: the incident entire-field
representation contributes zero at exterior targets, and the total
Dirichlet value is zero.  Matching its outgoing directional
coefficient with that of the combined potential yields
\eqref{ph:coefficient-normal}.  In particular $\eta$ is a
representation parameter, not a physical control.
\end{proof}

\begin{proposition}[All disk Fourier modes and nonvanishing]
\label{ph:disk-coefficient}
For real $k,h>0$, the coefficient in
\eqref{ph:coefficient-normal} has the convergent full expansion
\begin{equation}\label{ph:disk-Fourier}
 C_{\beta,h}=2\ii\sin\beta
      \sum_{n\in\mathbb Z}\frac{J_n(kh)}{H_n^{(1)}(kh)}
                              \exp(\ii n\beta).
\end{equation}
For $\beta$ in any fixed compact subinterval of $(0,\pi)$ it is
nonzero for every sufficiently small positive $h$.  Such an $h$
can therefore be fixed once for any prescribed finite angle list.
\end{proposition}

\begin{proof}
Use polar angle $\theta$ on the disk with the $u$ axis as reference;
the incident direction has angle $\theta_d=\pi/2$.
Its regular Fourier coefficient is
$\ii^n\exp(-\ii n\theta_d)J_n(kr)$.  Imposing the whole zero
boundary adds
$-\ii^n\exp(-\ii n\theta_d)J_n(kh)H_n^{(1)}(kr)/H_n^{(1)}(kh)$
in every mode.  The Wronskian
$J_nH_n^{(1)\prime}-J_n'H_n^{(1)}=2\ii/(\pi z)$ gives its total
normal derivative coefficient
\[
 (q_h)_n=-\frac{2\ii}{\pi h}
                  \frac{\ii^n\exp(-\ii n\theta_d)}{H_n^{(1)}(kh)}.
\]
In \eqref{ph:coefficient-normal} the observation angle is
$\theta_\omega=\pi/2+\beta$.  Fourier integration contributes
$2\pi h(-\ii)^nJ_n(kh)\exp(\ii n\theta_\omega)$.
Multiplying these factors, including the minus sign and
$\sin\beta/2$, proves \eqref{ph:disk-Fourier}.

Here is a uniform estimate for its entire nonzero-mode tail.  Set
$z=kh$.  The regular series gives
\[
 |J_n(z)|\le\frac{(z/2)^n}{n!}\exp(z^2/4),\qquad n\ge1,
\]
and $J_n(z)>0$ for $0<z\le1$ by the decreasing alternating series.
For integer $n\ge1$ the complete second-kind series is
\begin{align*}
 Y_n(z)={}&-\frac{(z/2)^{-n}}{\pi}
       \sum_{m=0}^{n-1}\frac{(n-m-1)!}{m!}(z^2/4)^m
       +\frac2\pi\log(z/2)J_n(z)\\
 &-\frac{(z/2)^n}{\pi}\sum_{m=0}^{\infty}
   \{\psi(m+1)+\psi(n+m+1)\}
                  \frac{(-z^2/4)^m}{m!(n+m)!},
\end{align*}
where $\psi(q+1)=\sum_{j=1}^qj^{-1}-\gamma$ at nonnegative
integers.  The first finite sum is negative, with leading magnitude
$(n-1)!(2/z)^n/\pi$, and the logarithmic term is nonpositive.
The last series has absolute value at most
$C(n+1)(z/2)^n\exp(z^2/4)/n!$, since
$|\psi(m+1)+\psi(n+m+1)|\le C(n+m+1)$.
Relative to the displayed leading magnitude this is bounded by
\[
 C(n+1)\frac{(z/2)^{2n}}{n!(n-1)!}\le C'z^2
\]
uniformly in all $n\ge1$.  Choose a fixed $z_0>0$ small enough;
then for $0<z<z_0$,
\begin{equation}\label{ph:disk-tail}
 |Y_n(z)|\ge\frac{(n-1)!(2/z)^n}{2\pi},\qquad
 \left|\frac{J_n(z)}{H_n^{(1)}(z)}\right|
   \le\frac{2\pi\exp(1/4)(z/2)^{2n}}{n!(n-1)!}.
\end{equation}
The negative orders have the same quotient as their corresponding
positive orders.  Summing \eqref{ph:disk-tail} therefore proves
$\sum_{n\ne0}|J_n/H_n^{(1)}|=O(z^2)$ and the asserted convergence.
The exact zero-order series gives
\[
 \frac{J_0(z)}{H_0^{(1)}(z)}
 =\left[1+\frac{2\ii}{\pi}\{\log(z/2)+\gamma\}+o(1)\right]^{-1}.
\]
Its reciprocal-log magnitude dominates the $O(z^2)$ tail uniformly
in $\beta$.  The sum in \eqref{ph:disk-Fourier} is thus nonzero;
$\sin\beta$ stays positive on the stipulated compact interval.

These series are DLMF 10.2.2 and 10.8.1--2, with positive real
argument and integer order; the Wronskian is DLMF 10.5.2
\cite{DLMF}.
The integer $Y_n$ formula follows by inserting the regular series
into $(\cos(\pi\nu)J_\nu-J_{-\nu})/\sin(\pi\nu)$ and taking
the integer limit.  The reciprocal-Gamma zeros give its finite
negative sum and the differentiated reciprocals give the displayed
$\psi$ terms.  Thus the uniform infinite-tail estimate uses the
full series, not fixed-order asymptotics summed without control.
The limit $h\downarrow0$ has only established nonvanishing for a
legal fixed positive radius; it is not a physical endpoint.
\end{proof}

\subsection{Real periodic phase controls and the Green correction}

\begin{lemma}[Continuous real radii]\label{ph:real-controls}
Fix $\beta,h$ with $C_{\beta,h}\ne0$ and write
$m=|C_{\beta,h}|$.  Every bounded continuous coefficient
$z:\Lambda\to\C$ can be represented by a fixed finite number of
phases of $\exp(\ii kR_j(1-\cos\beta))C_{\beta,h}$ with
continuous positive real radii $R_j$.  Periodicity is preserved,
including where $z$ vanishes.
\end{lemma}

\begin{proof}
Choose an integer $n_*>0$ with
$\sup_\lambda\max(|\Re z|,|\Im z|)<2n_*m$ and put
\[
 \alpha_z=\arccos(\Re z/(2n_*m)),\qquad
 \gamma_z=\arccos(\Im z/(2n_*m)).
\]
These are continuous real functions with strict argument margins.
The exact identity
\[
 z=n_*m\{\exp(\ii\alpha_z)+\exp(-\ii\alpha_z)
       +\exp(\ii(\pi/2+\gamma_z))
       +\exp(\ii(\pi/2-\gamma_z))\}
\]
uses four phases, each repeated $n_*$ times.
Choose distinct reference radial multiples $\kappa_jR$ and round
each to a radius $R_j^{\mathrm{base}}$ for which
$kR_j^{\mathrm{base}}(1-\cos\beta)\in2\pi\mathbb Z$.
The rounding error is bounded independently of $R$.
Fix one argument of the fixed nonzero $C_{\beta,h}$ and set
\[
 R_j(\lambda)=R_j^{\mathrm{base}}
  +\frac{\theta_j(\lambda)-\arg C_{\beta,h}}
                      {k(1-\cos\beta)},
\]
where $\theta_j$ is the corresponding one of the four displayed
phases.  These real offsets are uniformly bounded.  Increasing $R$
preserves positivity, separation and all operator estimates.
No argument of the varying $z$ is chosen, so continuity and
periodicity hold also through its zeros.  For multiple angle groups,
choose all reference meridian centers distinct before increasing $R$.
\end{proof}

\begin{proposition}[Regular axisymmetric Green correction]
\label{ph:green-correction}
Let $P_0$ denote averaging about the symmetry axis.  For the fixed
finite families above, on every fixed local complex compact
$K\times K$ the regular correction satisfies
\[
 \|P_0(G_C-\Phi_3)P_0\|_{K\times K}\le C_K/R.
\]
All fixed derivatives in either local variable have the same order
on smaller compacts.  This statement concerns the regular
correction, not the singular free kernel at a coincident source.
\end{proposition}

\begin{proof}
For a complex local source $y$, the rotation-averaged free kernel
$P_0\Phi_3(\cdot,y)$ is a valid axisymmetric load near the distant
tori and has sup norm $C_K/R$ there, holomorphically in $y$.
The actual inverse \eqref{ph:full-inverse-bound} produces a density
of that order.  The separated local potential evaluation used in
Proposition~\ref{ph:plane-coefficient} has bounded norm on $K$.
This proves the estimate holomorphically in both variables.  The
correction is source-free near the central compact, so it has no
local diagonal singularity.  Apply Cauchy's formula on larger fixed
compacts to obtain the derivative assertions.  Only the invariant
axisymmetric sector has been used.
\end{proof}

```

# Part A: aligned Gaussian-web finite-width exclusion

The mathematical scope is the specified Gaussian family. The original full CB/SC problem is not asserted solved.

## Definitions and physical convention

Work in normalized coordinates y=k O^T x, Oe3=d, with p(y)=exp(i y3). Only this similarity is used. For beta>0 set

    R_beta,delta(omega)=beta+H exp(-((omega3-c)/delta)^2),
    D_beta,delta={r omega: 0<=r<R_beta,delta(omega)},
    K_beta,delta=closure(D_beta,delta).

The two prescribed values are beta_1=b and beta_2=b+h. Fix H,h,b>0 and 0<c<1 throughout. Choose once and for all L>b+h+H+1. Write Sigma=boundary B_L, gamma for its interior H1 trace, and scriptH=H1(B_L;C). Norms and volume inner products are Hermitian; sesquilinear forms below are linear in their first argument. Use the complete spherical harmonic basis Y_lm on S2, with every l>=0 and -l<=m<=l. No angular projection is used.

The actual total field is U_beta,delta=p+s_beta,delta in G_beta,delta=R3 minus K_beta,delta. It solves (Delta+1)U=0, has zero trace on the WHOLE material boundary, and only s is outgoing. The far-field convention is s(r omega)=exp(i r)f(omega)/(4pi r)+O(r^(-2)).

# Lemma 1: complete finite topology and decreasing compact limit

## statement

Each D_beta,delta for positive finite parameters is the interior of a smoothly embedded closed ball. Its whole exterior is connected. For common delta, closure(D_b,delta) lies in D_b+h,delta and the complete boundaries are disjoint. As delta decreases to zero, K_beta,delta decreases to

    K_beta,* = closed B_beta union S_beta,
    S_beta={r omega: beta<=r<=beta+H, omega3=c}.

Every complement G_beta,*=R3 minus K_beta,* is connected. K_b,* is contained in K_b+h,*, so the common unbounded fluid exterior of the two limits is exactly G_b+h,*.

## proof

R_beta,delta is a strictly positive real-analytic function on S2. The map omega -> R_beta,delta(omega)omega is a smooth embedded sphere and specifies the ENTIRE wall. To see the ball topology without inferring it from an isolated component, let chi be a smooth nondecreasing cutoff on [0,1], equal to zero near [0,1/3] and one near [2/3,1]. On closed B_beta use the radial map

    F(r omega)=r[1+chi(r/beta)(R_beta,delta(omega)/beta-1)]omega.

It is the identity near the origin. Its radial derivative is

    1+(R_beta,delta/beta-1)[chi+(r/beta)chi'] >=1,

and it maps the outer sphere to the displayed wall. It therefore has a smooth inverse, including at the origin and boundary, and maps closed B_beta onto K_beta,delta. In particular the material, whole boundary and material fundamental group meet SC, hence CB. For any point in the exterior, increasing r along its ray remains in the exterior; then points can be joined on a sphere of radius greater than beta+H. This proves exterior connectedness and shows that no fluid cavity is discarded.

The difference between the two radial functions is exactly h>0. For EACH FIXED positive delta, compactness makes the strictly nested closed surfaces positively separated. No uniform Euclidean separation as delta tends to zero is asserted; the steep web can destroy it. They share no point, let alone an exposed patch. Every transition from the central part to the long annular bulge is already part of the analytic radial graph; there is no separate ring or omitted attachment wall.

For mu not equal to c, the Gaussian decreases to zero as delta decreases to zero; for mu=c it equals one. Intersecting the decreasing closed star-shaped sets gives precisely K_beta,*. Radial escape still proves connectedness of its complement: along mu=c an exterior point is already beyond beta+H; along other directions it is beyond beta. The nesting for the two beta values follows ray by ray. The conical surface has three-dimensional measure zero; this observation will be used only after proving that its trace condition survives, never to delete its wall. QED.

# Lemma 2: fixed zero-extension spaces retain the screen

## statement

Define closed subspaces of scriptH by

    V_beta,delta={v in H1(B_L): v=0 almost everywhere in D_beta,delta},
    V_beta,*=closure_(H1(B_L))(union_(0<delta<1) V_beta,delta).

The spaces V_beta,delta increase as delta decreases. For ANY sequence delta_n ->0, they converge to V_beta,* in the following precise sense: every element of V_beta,* has strongly converging approximants in V_beta,delta_n, and every weak limit of elements from these spaces belongs to V_beta,*.

Elements of V_beta,* are zero almost everywhere in B_beta and have zero H1 trace on every relatively compact smooth patch of the open screen beta<r<beta+H, mu=c. Smooth test functions compactly supported off K_beta,* belong to V_beta,delta for all sufficiently small delta. Every H1 function supported in a sufficiently small common outer collar of Sigma belongs to every V_beta,delta and to V_beta,*.

## proof

Each V_beta,delta is closed: H1 convergence implies L2 convergence on D_beta,delta and preserves the zero condition. For the finite smooth material it is EXACTLY the zero-extension realization of H1(B_L minus K_beta,delta) with zero material-wall trace and unrestricted outer trace. Indeed zero trace permits extension by zero across the smooth wall in H1; conversely an ambient H1 function zero on one side has the same zero trace from the fluid side. This is a statement about Sobolev membership, not a Helmholtz extension through solid. Variational tests below also vanish inside the solid, and the physical wall is not erased.

Monotonicity follows from Lemma 1. Every v in the union is eventually in V_beta,delta_n; density of that union in V_beta,* gives strong approximants by a diagonal choice. All V_beta,delta_n are subsets of the fixed closed linear space V_beta,*, which is weakly closed. This proves the weak-limit assertion. No unproved regularity of the limiting screen edge enters these two properties.

All finite spaces vanish in B_beta, so the closure does too. Let P be a compact smooth interior conical patch. It lies in the interior of D_beta,delta for every positive delta, because its r values are strictly below beta+H at mu=c. Each v in V_beta,delta is zero in a neighborhood of P and has zero trace on P. The interior trace H1(B_L) -> H^(1/2)(P), obtained by restricting to either of its smooth collars, is bounded. Thus every element of the closure V_beta,* has zero trace there. This proves retention of the actual screen condition even though the screen has zero volume.

For the compact-test assertion, a compact C disjoint from K_beta,* is eventually disjoint from K_beta,delta. Otherwise choose delta_n down to zero and x_n in C intersect K_beta,delta_n; a subsequential limit x belongs to every fixed K_beta,delta and hence to K_beta,*, contradiction. The common outer collar is disjoint from all materials by the choice of L. There is no need to identify V_beta,* with a separately postulated screen Sobolev space or to prove an edge-density theorem. QED.

# Lemma 3: the full outgoing sphere operator and the exact plane load

## statement

Let h_l=j_l+i y_l be the spherical outgoing Hankel function and let T be the outgoing sphere Dirichlet-to-Neumann map, with the normal pointing toward increasing r. In coefficients on the unit angular sphere,

    T Y_lm=t_l Y_lm,  t_l=h_l'(L)/h_l(L).

Let T0 be the exterior decaying Laplace map, T0 Y_lm=-(l+1)Y_lm/L. Then T:H^(1/2)(Sigma)->H^(-1/2)(Sigma) is bounded, T-T0 is compact, and

    Im <Tg,g> = sum_(l,m) |g_lm|^2/|h_l(L)|^2 >=0,

with equality only if g=0. Here g_lm are coefficients of g(L omega), and the L2 surface pairing includes the area factor L^2.

The exact total-field boundary condition on Sigma is

    partial_r U=T gamma U + b_p,    b_p=partial_r p-T gamma p.

The outgoing far-field map from the scattered Dirichlet trace g is bounded into L2(S2) and has coefficients

    f_lm=4pi(-i)^(l+1)g_lm/h_l(L).

## proof and exact dependency scope

Separation of variables on the sphere gives the radial ODE

    a''+2a'/r+[1-l(l+1)/r^2]a=0.

The outgoing condition selects h_l. The real spherical Bessel Wronskian is j_l y_l'-j_l' y_l=1/r^2. It follows from the radial ODE (the Wronskian times r^2 is constant), with the constant fixed by j_0=sin(r)/r, y_0=-cos(r)/r and the standard degree recurrence. It rules out real positive zeros of h_l and gives Im(h_l'/h_l)=1/(L^2|h_l(L)|^2). Expanding the Hermitian pairing proves the displayed nonnegative sum, with every azimuthal mode retained.

Here is explicit full high-degree control, rather than an assumed asymptotic operator estimate. For real z>0 put P_l(z)=z^2|h_l(z)|^2. The recurrence h_(l+1)=(2l+1)h_l/z-h_(l-1), starting with h_0=-i exp(i z)/z and h_1=-exp(i z)(1+i/z)/z, shows that z h_l is exp(i z) times a polynomial in 1/z, of degree l, whose phase-adjusted coefficients alternate real and imaginary. Its squared modulus is consequently a polynomial in z^(-2) with constant term one. Write it as sum_(m=0)^l A_lm z^(-2m). To determine its coefficients without assuming positivity, put q=z h_l and a_l=l(l+1). The radial equation is q''+(1-a_l/z^2)q=0. Differentiating q conjugate(q) three times and substituting that ODE gives

    P_l'''+4(1-a_l/z^2)P_l'+4a_l P_l/z^3=0.

Equating the coefficient of z^(-2m-3) gives

    A_l,m+1=[(2m+1)(l-m)(l+m+1)/(2(m+1))] A_lm.

Since A_l0=1, this proves the exact positive formula

    A_lm=[(l+m)!/(l-m)!] [(2m)!/(4^m(m!)^2)], 0<=m<=l.

Set w_m=A_lm z^(-2m). For 1<=m<=l their adjacent ratio satisfies

    w_(m-1)/w_m = z^2 2m/[(2m-1)(l+m)(l-m+1)]
                 <= 2z^2/[(l+1)(l-m+1)].

With alpha=2z^2/(l+1), iteration yields w_(l-q)/w_l<=alpha^q/q! for 0<=q<=l. Since P_l>=w_l,

    0<= [sum_m(l-m)w_m]/P_l <= alpha exp(alpha).

Taking a real logarithmic derivative and using the Wronskian now gives the exact controls

    Re(h_l'/h_l)+(l+1)/z = [sum_m(l-m)w_m]/(z P_l),
    Im(h_l'/h_l)=1/P_l <= z^(2l)/[(2l-1)!!]^2.

The first right-hand side is O_z((l+1)^(-1)). The second has successive ratio z^2/(2l+1)^2 and hence decays faster than a geometric sequence once l is large; it too is O_z((l+1)^(-1)). Thus at fixed z=L,

    |t_l+(l+1)/L| <= C_L/(l+1).

The finitely many small degrees are included by increasing C_L. This proves boundedness of T in the stated trace spaces. The weighted operator norm of the tail of T-T0 is bounded by a constant times sup_(l>N)|t_l+(l+1)/L|/(l+1), which is O_L((N+1)^(-2)). Its finite-rank harmonic truncations converge in operator norm, proving compactness of the full operator; no physical mode is discarded.

The resulting spherical-operator conclusions agree with the fully staged C096 proof, Component 2, P3, whose scope is a fixed enclosing sphere at positive real frequency. Here the full high-mode estimate has been derived from the exact recurrence; no C096 nested shared-wall conclusion or spectral nonresonance is imported. The fixed-order far-radius expansion h_l(r)=(-i)^(l+1)exp(i r)/r+O(r^(-2)) follows from the same finite polynomial recurrence and gives the far-field coefficients. Boundedness of the whole far-field map also follows immediately from the flux sum and boundedness of T:

    ||f||^2_(L2(S2))=16pi^2 Im<Tg,g> <= C ||g||^2_(H^(1/2)(Sigma)).

For nonsmooth traces the formula follows by density from finite harmonic sums; all maps are bounded, so the limit is the full outgoing solution and its full far field. The outgoing continuation is smooth away from Sigma and has the usual uniform O(1/r) scattered-field decay, for example by its Green representation on a slightly larger sphere. Apply T only to U-p, not to U, to obtain the inhomogeneous b_p formula. QED.

# Lemma 4: coercive reference, invertibility, and physical identification

## statement

On scriptH define

    a(u,v)=integral_(B_L)(grad u dot grad conjugate(v)-u conjugate(v))
           -<T gamma u,gamma v>,
    ell_p(v)=<b_p,gamma v>.

The form a is a continuous coercive form plus a compact form on the FIXED ambient space scriptH. Its restriction to each V_beta,delta and to V_beta,* is invertible onto the corresponding antidual. The solution u_beta,delta of a(u,v)=ell_p(v) is the zero extension of the actual fixed-p total field inside B_L. The solution u_beta,* defines a field U_beta,* in the connected G_beta,* with the same p plus an outgoing scattered field, retaining zero ball trace and zero trace on every smooth interior screen patch.

## proof

Take the Hermitian coercive reference

    a0(u,v)=integral_(B_L)(grad u dot grad conjugate(v)+u conjugate(v))
            -<T0 gamma u,gamma v>.

Since -T0 is nonnegative, a0(u,u)>=||u||^2_H1. Continuity uses the smooth-sphere trace theorem. The difference is

    a1(u,v)=-2 integral_(B_L) u conjugate(v)
             -<(T-T0)gamma u,gamma v>.

The volume term is compact by the compact embedding H1(B_L)->L2(B_L). The boundary term is compact by Lemma 3 and boundedness of the trace. More precisely, if u_n converges weakly to zero in scriptH and v_n is bounded there, then a1(u_n,v_n)->0. Restricting a0 to any closed V gives an isomorphism by coercivity; restricting a1 gives a compact map V->V*. Therefore a restricted to V has Fredholm index zero. It suffices to prove its kernel zero, including for V=V_beta,*.

Suppose u is in the homogeneous kernel on V_beta,*. Taking v=u and imaginary parts gives Im<T gamma u,gamma u>=0, so gamma u=0 by Lemma 3. All compactly supported tests in B_L minus K_beta,* lie in V_beta,* by Lemma 2, so (Delta+1)u=0 there. Every H1 test supported in the common outer collar is also in this space. Green's identity in that collar therefore yields the conormal condition partial_r u=T gamma u=0 on Sigma, in the weak trace sense. One can justify this first using collar test functions and then the smooth-sphere Dirichlet regularity of u; it gives both zero Cauchy traces. Extend u by zero across Sigma. The matching value and conormal traces make this a weak Helmholtz solution across Sigma, with no surface source. It is identically zero on the outer side. Constant-coefficient unique continuation, by local analyticity, forces u=0 throughout the connected G_beta,* inside B_L. The element u is also zero almost everywhere in B_beta by Lemma 2. The remaining screen has volume zero; hence u=0 in the whole ambient H1(B_L). This proves injectivity on V_beta,*.

For finite delta the same argument uses the connected G_beta,delta and zero values in D_beta,delta, and proves injectivity on V_beta,delta. Fredholm index zero now gives existence and bounded inverses on all these spaces. This is a full operator argument; no interior nonresonance or simple-eigenvalue assumption was made.

For an inhomogeneous solution, continue outside Sigma by the outgoing solution s with trace gamma u-gamma p, and put U=p+s there. In the common outer collar the variational equation gives partial_r u=T gamma u+b_p. This equals the exterior derivative of p+s. Values and conormals match on the whole sphere, so weak gluing produces a source-free field across it. Inside B_L minus K, compact tests give Helmholtz. The finite case has the whole zero material trace by the exact zero-extension identification in Lemma 2. It is consequently the actual fixed-p sound-soft field by the same exterior uniqueness argument. In the limiting case the ball and screen traces are those proved in Lemma 2, and the source at infinity is still precisely p. No claim that zero extension solves Helmholtz inside material is involved. QED.

# Lemma 5: full operator stability and strong actual-field convergence

## statement

For each fixed beta,H,c there are C<infinity and delta0>0 such that the inverse of a on V_beta,delta has norm at most C for every 0<delta<delta0. For the actual fixed load ell_p,

    u_beta,delta -> u_beta,* strongly in H1(B_L),
    f_beta,delta -> f_beta,* strongly in L2(S2).

The first convergence is for the exact zero extensions and the second for the complete complex far fields.

## proof

Suppose the inverse bound fails. Since every finite restriction is invertible by Lemma 4, there exist delta_n->0 and v_n in V_beta,delta_n with ||v_n||_H1=1 and

    sup_(w in V_beta,delta_n, ||w||_H1=1)|a(v_n,w)| ->0.       (5.1)

Take a subsequence weakly converging to v in scriptH. By Lemma 2, v belongs to V_beta,*. Given w in V_beta,*, choose w_n in V_beta,delta_n converging strongly to w. Boundedness of a, weak convergence of v_n, and (5.1) yield a(v,w)=0. Lemma 4 implies v=0. By compactness of a1, a1(v_n,v_n)->0. By (5.1), a(v_n,v_n)->0. Hence a0(v_n,v_n)->0, contradicting a0(v_n,v_n)>=1. This proves the uniform inverse bound for all sufficiently small delta, by the sequential characterization of failure.

Let u_*=u_beta,*. For every small delta choose z_delta in V_beta,delta with ||z_delta-u_*||_H1->0; Lemma 2 supplies this also for the continuous delta limit. Since V_beta,delta is a subset of V_beta,*, the equations have the SAME fixed load and imply

    a(u_beta,delta-z_delta,w)=a(u_*-z_delta,w),  w in V_beta,delta.

The just-proved inverse bound and continuity constant M of a give

    ||u_beta,delta-z_delta||_H1 <= C M ||u_*-z_delta||_H1.

The triangle inequality proves strong H1 convergence. Taking traces gives strong H^(1/2)(Sigma) convergence. Subtract the same incident trace gamma p and apply the full bounded far-field map of Lemma 3 to obtain the second conclusion.

This proof is a direct specialization of the compact-perturbation method in Chandler-Wilde, Hewett, Moiola and Besson, *Boundary element methods for acoustic scattering by fractal screens*, paper_id=DOI:10.1007/s00211-021-01182-y, arXiv id=1909.05547, theorem_id=Lemma 2.5. Its complete relevant mathematical statement is: if closed subspaces W_n and W of a Hilbert space have both strong approximation of each w in W by elements of W_n and closure under weak limits from W_n, and a continuous sesquilinear form is coercive plus compact on the ambient space and invertible on W, then it is eventually uniformly invertible on W_n and solutions for any fixed bounded load converge strongly to the solution on W. The paper calls those two space conditions Mosco convergence (Definition 2.2). Its Sections 2.2--2.3, including the full proof of Lemma 2.5, were read in the locally downloaded published PDF. That abstract lemma has no planar-screen assumption; the planar geometry belongs to later applications. Here all its hypotheses, especially limiting injectivity and the correct common ambient spaces, have been independently proved above. We do not use a theorem label as evidence of them. QED.

# Lemma 6: the limiting full far fields are different

## statement

For beta_1=b, beta_2=b+h, the fields constructed in Lemmas 4--5 satisfy

    q:=||f_b,*-f_b+h,*||_(L2(S2)) >0.

## proof

Assume instead that these far fields agree. All-mode Rellich uniqueness outside a sphere gives equality of the scattered fields there; equivalently every outgoing spherical harmonic coefficient of their difference is zero. Interior analyticity propagates equality of total fields throughout the connected common fluid exterior G_b+h,* (Lemma 1). This inference concerns only locations where both fields exist.

The interval

    J=(max(b+H,b+h), b+h+H)

has length min(H,h)>0. The portion {r omega: r in J, omega3=c} belongs to the INTERIOR of the larger conical screen and lies strictly beyond the ENTIRE smaller compact K_b,*, whose maximum radius is b+H. Hence U_b,* is an actual analytic fluid field in a neighborhood of every relatively compact patch of this portion. U_b+h,* has zero screen trace there by Lemma 2. On either fluid side its value equals U_b,* by the preceding common-exterior equality. Equality of H1 traces thus forces the analytic trace U_b,* to vanish on the patch. Since a smooth function zero almost everywhere on a patch is zero everywhere, U_b,*(r omega_c)=0 for every r in J and each fixed omega_c with omega_c,3=c.

For a fixed such omega_c the function r -> U_b,*(r omega_c) is real analytic on the entire connected interval (b+H,infinity), which lies in its actual fluid. The one-dimensional analytic identity principle extends its zero values from J to that whole interval. But Lemma 4 gives the unchanged coefficient-one plane and outgoing remainder, so

    U_b,*(r omega_c)=exp(i r c)+O(1/r),  r->infinity.

Its absolute value is at least 1/2 for all sufficiently large r, contradiction. Thus q>0.

This is the source-specific step not supplied by abstract convergence or the local trace-cost diagnostic. It uses the exposed straight-cone tail outside the whole smaller support. It uses neither the old shared-smooth-wall theorem (the limits are screens) nor oblique-axis/high-azimuthal uniqueness, and it never evaluates U2 in the smaller shell or U1 inside its own material. QED.

# Theorem A106-W: fixed aligned Gaussian-web family excludes exact same data at small positive width

## statement

Fix the original k>0, d in S2 and p_d(x)=exp(i k d dot x), coefficient one. Choose O in SO(3) with Oe3=d and let b,H,h>0 and c in (0,1) be fixed finite constants. For delta>0 set

    R_1,delta(omega)=b+H exp(-((omega3-c)/delta)^2),
    R_2,delta(omega)=b+h+H exp(-((omega3-c)/delta)^2),
    D_j,delta^phys=k^(-1)O{r omega:0<=r<R_j,delta(omega)}.

Let f_j,delta^phys be their actual full complex far fields for p_d in the convention s(r theta)=exp(i k r)f(theta)/(4pi r)+O(r^(-2)). There exist delta_*>0 and epsilon_*>0, depending on the fixed data, such that

    ||f_1,delta^phys-f_2,delta^phys||_(L2(S2)) >= epsilon_*

for every 0<delta<delta_*. Every such pair consists of distinct strictly nested smooth ball-like SC, hence CB, materials with connected entire boundaries and connected entire exteriors, and with no shared walls.

## proof

Lemma 1 supplies all topology, fluid and no-shared-wall assertions for each finite positive delta. By Lemma 5, the normalized complete far fields converge to those in Lemma 6. Set q=||f_b,*-f_b+h,*||>0. Choose delta_*>0 so that for all 0<delta<delta_*,

    ||f_b,delta-f_b,*||+||f_b+h,delta-f_b+h,*||<q/2.

The triangle inequality gives ||f_b,delta-f_b+h,delta||>=q/2. Return to x=Oy/k. The physical scattered field is s(k O^T x), so its far field is k^(-1)f(O^T theta); rotation preserves the L2(S2) norm. Take epsilon_*=q/(2k)>0. The physical incident field is exactly exp(i k d dot x), with unchanged unit coefficient. No zero-width object is offered as a physical obstacle and no limiting root is inferred. The limit only gives a strict open mismatch that persists for all sufficiently small positive widths. QED.

## First open arrow, limitations and reproduction

For the precise family the first unproved extension is a source-specific complete response mechanism at finite widths outside this sufficiently thin regime, including a bound adequate for a joint physical matching root. This theorem supplies no such mechanism. It is not a proof of general CB/SC uniqueness, not P1/P2, and not a numerical certificate. The constants q,delta_* are existential, with no explicit computable lower bound or rate, and no uniformity under h->0, H->infinity, or simultaneous parameter retuning. An altered design with the same outer screen rim does not have the exposed tail J and is not excluded by this argument.

Reproduction consists of checking Lemmas 1--6 in order and the final scaling. The only source theorem consulted for the convergence method is fully stated above; its exact source PDF and extraction remain under authors/A/downloads. The outgoing-sphere background is derived in Lemma3 and used in Lemma4; no C096 theorem or historical acceptance is a premise. No new floating computation, interval sweep, optimization, model helper, Lean run, or verification service was performed.


# Part B: full actual-response test for a native connected torus pair

The mathematical scope is the specified torus pair. The confocal calibration is not part of this statement or proof.

## 1. Actual finite geometry, topology, fluid, and source

Keep the original k>0,d and p_d(x)=exp(ik d·x), coefficient one. Normalize only x=Oy/k, Oe3=d. Write the normalized point as (rho cos phi,rho sin phi,z), and p=exp(iz).

For R>2 and h in {1,2}, the WHOLE material is

    D_R,h={(rho-R)²+z²<h²}.

Its global wall parametrization is

    X_R,h(theta,phi)=((R+h cos theta)cos phi,
                      (R+h cos theta)sin phi,h sin theta),
    theta,phi modulo 2pi.

The map from S1 times the open disk {u²+v²<h²} to ((R+u)cos phi,(R+u)sin phi,v) is a diffeomorphism, since R>h. Thus the material is connected and its entire boundary is a connected analytic torus. Its fundamental group is Z, so this construction is CB and is not SC. In the meridian half-plane rho>=0, the removed disk centered at (R,0) has positive distance from the axis. Every point outside that disk can be joined to the axis and then to infinity by a path avoiding the disk; rotating these paths proves the whole three-dimensional exterior is connected. The central hole remains physical fluid.

closure(D_R,1) is a compact subset of D_R,2. Their boundaries have no common point. E=G_R,2 is the connected common unbounded exterior. The toroidal shell between tube radii1 and2 is actual fluid for D_R,1 and solid for D_R,2. Only the smaller material's field is evaluated there and on the larger wall. There are no connectors, detached components, artificial ports, omitted caps, or hidden fluid cavities. Both inner-hole and outer-facing wall portions are imposed.

The unit normal and the exact source area on the h wall are

    n=(cos theta cos phi,cos theta sin phi,sin theta),
    dS=h(R+h cos theta)d theta d phi=(R+u)ds d phi.

The actual incident trace is exp(iv), exactly, at all R. No R-dependent phase or amplitude adjustment is made.

Uniqueness of exterior sound-soft scattering follows from imaginary Green flux, the entire outgoing spherical-harmonic expansion, and continuation on the connected exterior. Since both this geometry and the original p are invariant under axial rotations, the unique actual solution is invariant. Consequently all nonaxisymmetric azimuthal m coefficients vanish exactly; this does not average away a residual. All meridian Fourier modes remain and, at finite R, are coupled.

## 2. Exact complete operator and precisely imported C095 estimate

Fix the combined-field representation parameter eta_cf=1. It is not a physical impedance or real shape control. With Phi3(x,y)=exp(i|x-y|)/(4pi|x-y|), define the ordinary physical single and source-normal double layers using the COMPLETE area dS. Their exterior trace equation is

    A_R sigma_R = -exp(iv),
    A_R=1/2 I+K_R-i S_R.                             (2.1)

Here the invariant density space is Y=C(Gamma1), Gamma1={(u,v):u²+v²=1}, with all continuous meridian densities. No Fourier truncation occurs. The resulting combined potential solves the actual three-dimensional whole-wall Dirichlet problem; uniqueness identifies it with the physical scattered field.

The exact used internal source is

    inputs/c106/C095_v003/manuscript/appendices/torus_operator.tex
    SHA256 86aefcd4b15e4bae957fe0d438740f36c02562945307febfdb8135f6a7ec5565.

Its complete bytes are reproduced as evidence/C095_TORUS_OPERATOR_EXACT.tex. The full source module was read, not merely its historical conclusion. The following exact imported statements, with their proof mechanisms, are the only carrying C095 assertions.

**Ring kernel and uniform first derivatives** (ph:ring-kernel, ph:kernel-estimate). For fixed k>0 and fixed D<infinity, put

    J_B(delta)=integral_0^(2B) exp(ik sqrt(delta²+t²))
           /[sqrt(delta²+t²) sqrt(1-t²/(4B²))] dt,
    J_infinity(delta)=(pi i/2)H_0^(1)(k delta).

For all sufficiently large B, uniformly for 0<=delta<=D, J_B-J_infinity and its first delta derivative, and partial_B J_B, have magnitude <=C B^-1/2. At delta=0 the first difference is between logarithmic finite parts and the stated first-derivative limits are retained. No unlimited diagonal regularity is asserted.

The source proof changes the azimuthal integral to t=2B sin(phi/2), retaining both the near arc and the opposite stationary point. It splits at sqrt(B). On the local segment the weight difference is O(t²/B²). On the intermediate oscillatory segment, integration by parts uses a nonzero phase derivative. Near the opposite stationary point, a B^-1/2 interval is bounded absolutely; its complement is integrated by parts. The partial_B derivative is taken on a fixed theta interval and its diagonal concentration term 1/B is retained. The full estimates and all finite-part details are in the reproduced source; their assumptions hold with k=1 and D=3 below.

**Source-area identity and same-wall estimate** (ph:source-area). Write rho=R+u, rho'=R+u', B=sqrt(rho rho'), delta=|(u,v)-(u',v')|. The azimuthally integrated kernels relative to ds' satisfy

    K_R^S=(rho'/(2pi B))J_B(delta),
    K_R^D=partial_n' K_R^S-(n'_u/rho')K_R^S.          (2.2)

For fixed positive source/target meridian radius h on the same circle,

    ||S_R-S_disk||_(C->C)+||K_R-K_disk||_(C->C)
            <=C_A R^-1/2.                           (2.3)

The disk kernels are Phi2=(i/4)H_0^(1)(delta) and its source-normal derivative. Differentiating rho' in the integrated single layer produces an extra term; the subtraction in (2.2) removes precisely that area derivative. For the same circle, the contact identity partial_n' delta=delta/(2h) handles the diagonal. The error has majorant C[R^-1/2+R^-1(1+|log delta|)], integrable on the fixed circle. The exterior jump remains 1/2 I.

**Positive disk inverse** (ph:disk-inverse). For every fixed k,h,eta_cf>0, A_disk=1/2 I+K_disk-i eta_cf S_disk is a bounded automorphism of C(Gamma_h), including at every interior Dirichlet resonance. The integral operators are compact by removing their uniformly integrable diagonal strips. For a null density, the exact nth Fourier multiplier is

    tau_n=(i pi h/2)H_n^(1)(kh)
                  [kJ_n'(kh)-i eta_cf J_n(kh)], n in Z.

The Wronskian excludes a positive-real zero of H_n, and real J_n,J_n' cannot vanish together. Thus every Fourier coefficient of a null density is zero, and index-zero Fredholm theory yields the bounded inverse. This proves the complete inverse without a finite cutoff or a nonresonance assumption.

These imported statements are applied only to one torus of fixed positive tube radius1. No central inverse, certificate, degree calculation, small-h beam coefficient, scalar resonator, or freely chosen density is used. No uniform estimate for arbitrary nonaxisymmetric loads is imported; exact physical symmetry already identifies the required source sector.

## 3. Actual density under the original unit-plane load

Let A0 be the complete unit-disk operator at k=eta_cf=1, and M=||A0^-1||<infinity. Let C_A,R0 be finite constants in

    ||A_R-A0|| <= C_A R^-1/2, R>=R0.

Increase R0 to exceed4 and ensure M C_A R^-1/2<=1/2. The complete Neumann series, on Y itself, yields

    ||A_R^-1||<=2M,
    ||A_R^-1-A0^-1||<=2M² C_A R^-1/2.               (3.1)

Define ACTUAL densities

    sigma_R=-A_R^-1 exp(iv),
    sigma0=-A0^-1 exp(iv).

Since ||exp(iv)||_C=1 on the real source circle,

    ||sigma_R||<=2M,
    ||sigma_R-sigma0||<=2M² C_A R^-1/2.              (3.2)

These include all meridian degrees and all repeated self-interaction around the ring. Curvature at finite R mixes meridian degrees; (3.2) controls that entire interaction rather than treating A_R as diagonal.

## 4. New separated-target estimate at the actual larger wall

The target meridian is Gamma2={(u,v):u²+v²=4}. Its three-dimensional points are X_R,2. The source remains Gamma1. Therefore

    1<=delta<=3, rho in [R-2,R+2], rho' in [R-1,R+1],
    B=sqrt(rho rho') comparable to R.

Let B_R:Y->C(Gamma2) evaluate the complete physical combined potential at these targets, using (2.2) and the same physical source normal. Let B0 be the corresponding complete disk combined potential from Gamma1 to Gamma2. Then

    ||B_R-B0||<=C_B R^-1/2, R>=R0,                  (4.1)

for a finite constant C_B. This is NOT the same-circle contact formula applied off the circle; here is the correct derivation.

Write E_B=J_B-J_infinity. Since rho'/B=1+O(R^-1),

    K_R^S=(rho'/B)Phi2(delta)+(rho'/(2pi B))E_B(delta).

On the separated compact delta in[1,3], Phi2 and its first derivative are bounded. The imported first-derivative estimate gives a uniform O(R^-1/2) single-layer kernel error. In the physical double layer use

    partial_n' delta=((u'-u,v'-v)·n')/delta, |partial_n' delta|<=1,
    partial_n' B=B n'_u/(2rho')=O(1),
    partial_n'(rho'/B)=(rho'/B)n'_u/(2rho')=O(R^-1).

Thus every differentiated error term is O(R^-1/2): partial_delta E_B and partial_B E_B use the complete first-derivative estimate; the prefactor derivatives are smaller. The subtraction -(n'_u/rho')K_R^S is O(R^-1) here and is retained. The leading term is exactly partial_n'Phi2, with the source normal of the radius1 disk. Integration over the entire fixed source circle of length2pi proves (4.1). There is no target jump because the two meridian circles are positively separated.

The true total trace on the WHOLE outer torus, pulled back in theta, is

    V_R(theta)=exp(i 2 sin theta)+(B_R sigma_R)(theta).

The disk total trace there is

    V0(theta)=exp(i 2 sin theta)+(B0 sigma0)(theta).

Combining (3.2),(4.1) gives the COMPLETE uniform estimate

    ||V_R-V0||_C(S1)<=K R^-1/2,
    K=2M C_B+2||B0|| M² C_A <infinity.              (4.2)

All geometry has been fixed before any Fourier functional is taken. The source area and normal enter (2.2), and no angular tail is discarded in (4.2). This is source-specific to the actual coefficient-one plane, not merely a formal Cauchy relation.

## 5. Exact full disk field and a strict physical coefficient

In meridian polar coordinates (u,v)=(r cos theta,r sin theta), the exact incident expansion is

    exp(i r sin theta)=sum_(n in Z) J_n(r)exp(i n theta).

The outgoing sound-soft disk response imposes its complete zero wall at r=1 and gives

    U_disk(r,theta)=sum_(n in Z)
        [J_n(r)-J_n(1)H_n^(1)(r)/H_n^(1)(1)]exp(i n theta), r>=1.  (5.1)

This is the full Fourier solution; no angular truncation is used. It also follows by taking Fourier coefficients of the actual disk solution and solving each radial ODE. Smoothness of the actual field at r=2 makes its Fourier expansion convergent there in all finite smooth norms. The Hankel denominators are nonzero by J_nY_n'-J_n'Y_n=2/(pi r), including all interior resonances.

Consider degree n=3, which is actually excited by the original plane. Set

    phi(r)=Y_3(1)J_3(r)-J_3(1)Y_3(r), zeta(r)=-phi(r).

Then zeta(1)=0 and zeta'(1)=2/pi, and on [1,2]

    (r zeta')'=(9/r-r)zeta.                          (5.2)

The coefficient 9/r-r is positive on [1,2]. Just to the right of1, zeta is positive. While it is positive, (5.2) implies r zeta'>=2/pi, so it cannot have a first later zero. Hence throughout this interval

    zeta'(r)>=2/(pi r),
    zeta(2)>=2 log2/pi.                              (5.3)

The actual disk Fourier coefficient is exactly

    a3=J_3(2)-J_3(1)H_3^(1)(2)/H_3^(1)(1)
       =i phi(2)/H_3^(1)(1).

Consequently

    |a3|>=delta0:=2 log2/(pi |H_3^(1)(1)|)>0.        (5.4)

No floating Bessel evaluation is needed. The denominator is a finite nonzero exact special-function value, so delta0 is a rigorously positive fixed constant. This lower bound is for an actual full-field boundary coefficient. It is neither a freely forced mode nor a small-residual criterion.

At finite R the actual torus meridian Fourier coefficients are not diagonal scattering modes. We use only the bounded test functional

    L3(F)=(1/(2pi))integral_0^(2pi) F(theta)exp(-3i theta)d theta,
    |L3(F)|<=||F||_C.

This parameter-space functional is a test of the complete trace, not an assertion that the physical area is d theta. The correct area was already retained in the exact operator. By (4.2)-(5.4),

    |L3(V_R)|>=delta0-K R^-1/2.                     (5.5)

## 6. A genuinely finite no-root range and the same-plane conclusion

Choose finite constants R0,C_A,C_B supplied above. For example choose any finite integer R_* greater than

    max(4,R0,(2M C_A)²,(2K/delta0)²).

For every fixed finite R>=R_*, both exact finite materials are legal and

    |L3(V_R)|>=delta0/2>0.                           (6.1)

No infinite-radius obstacle is used as an endpoint. Tube radii are exactly1 and2, never tend to zero, and no thin connector or screen convergence is invoked. The threshold is existential in proved full-operator constants; it is not a claimed numerical certificate or near-root computation.

Suppose the full complex far fields of the two actual original-plane problems were equal. Their scattered-field difference is outgoing with zero full far field, hence zero on E=G_R,2 by the complete spherical expansion and continuation. Their incident is exactly the same p, so total fields agree there as well. Taking the true exterior trace at the ENTIRE outer torus gives U_R,1=0 there, because U_R,2 has its sound-soft zero trace. The smaller field is regular up to that outer torus from both local sides, since it is inside G_R,1. Thus V_R=0, contradicting (6.1). No value of U_R,2 was assigned inside its material.

Restoring x=Oy/k changes neither this contradiction nor topology. The incident remains exp(ik d·x), amplitude one. The normalized radii become1/k,2/k and R/k, all positive and finite. Equality of original full far fields is equivalent to equality after this fixed real scaling/rotation.

## 7. Countertests, dependencies, and first unsupported extension

The construction is entirely different from the lead/A Gaussian conical-screen family. It uses native connected genus-one materials and an actual large-major-radius operator estimate. It gives only a scoped diagnostic exclusion, not a positive P1 control bridge, an SC result, or general CB uniqueness.

The C095 module is reused at its precise proved whole-operator scope. Its actual count is one torus; there is no central obstacle left disconnected. The positive disk radius does not need the small-h beam coefficient result. Its central illumination quadrature, two real controls, inverse, degree and arithmetic certificate are not carrying dependencies. The whole module was read; only the four stated blocks are used. The separated-target proof in Section4 is supplied here because the source's same-circle contact identity cannot simply be reused on Gamma2.

The proof does not give an R-independent positive FAR-FIELD NORM separation. It gives nonzero exact far-field difference by contradiction from a nonzero whole-wall test. Inferring a quantitative far-field lower bound from (6.1) would require a quantitative continuation estimate and is unsupported. The growing-ring target moves with R, so (4.2) also does not give a bound on a fixed central observation compact.

The first unsupported extension is to arbitrary tube radii/gaps and moderate R uniformly, or to noncircular/full connected-device control families: the present positive mismatch margin and inverse/evaluation constants would have to be established for the actual complete changed geometry. One cannot hold the disk coefficient fixed after changing the cross-section, incident or wall map. In particular, (6.1) proves neither that every connected device fails nor that any surviving device has an attainable return control.

A useful countertest is to replace the actual plane by a prescribed regular single disk mode J0(r), and choose two distinct zeros of J0. That auxiliary field has two zero circles with zero outgoing part. It shows why a generic shell eigenvalue obstruction is insufficient. Here the actual plane fixes a nonzero degree3 incoming channel and yields (5.4); neither the source nor the complete boundary data can be replaced by that auxiliary example.

The exact whole-device cancellation S_D[w]=-w remains valid whenever w is outgoing and source-free on the whole true exterior of D. Indeed -w is outgoing, solves Helmholtz on the complete exterior and has the required trace -w, so exterior uniqueness proves this identity. It is not special to spheroids. It explains why the present test starts from U_D[p] itself instead of counting a canceled central w as an independent control. It does not exclude legitimate partial-boundary feedback mechanisms.

## 8. Reproducibility and main scoped statement

Read the exact source blocks named in Section2, reconstruct (2.2) with physical source area, prove (4.1) on delta in[1,3], and apply (3.2) to the actual trace exp(iv). Independently verify the Wronskian sign in (5.2) and the positive radial differential inequality. No numerical scattering, scan, optimization, continuation, interval sweep, installation, external theorem, verification service, or Lean build is needed for these deductions. No public theorem from the literature search is a premise; generic search results were off-topic and are logged.

### statement

For every fixed original k>0,d and coefficient-one p_d=exp(ik d·x), there is a finite R_*>2 such that for all fixed finite R>=R_*, the whole sound-soft solid tori obtained from {(rho-R)²+z²<1} and {(rho-R)²+z²<4} by x=Oy/k, Oe3=d, have distinct full complex far-field patterns. Both whole materials, both entire boundaries, and both own exteriors are connected; they are CB and not SC. They are strictly nested with disjoint boundaries. Their actual source-dependent response satisfies the complete uniform meridian comparison (4.2), and its test coefficient satisfies (6.1). The result retains every physical wall, actual source, area, normal, angular degree and resonance.

### proof

Sections1-6 provide the topology, exact unit-plane operator, complete inverse and target error estimates, strict disk coefficient and finite-R contradiction. Section7 records all unsupported extensions. No general CB/SC statement or exact same-data construction is claimed.


# Part C: coincident-rim complete response test

Complete proof for the finite family in assertion C. Parts A Lemmas1--5 are reused only after checking their hypotheses below.

## Exact finite geometry

Normalize only y=k O^T x, Oe3=d, and retain p=exp(i y3), coefficient one. Fix b,h>0, H>h, 0<c<1 and 0<delta<1. Set e_delta(omega)=exp(-((omega3-c)/delta)^2), and

    R1,delta=b+H e_delta,
    R2,delta=b+h+(H-h+delta)e_delta.

Let Dj,delta be their complete radial interiors. Each positive smooth radius gives a ball-like material and one connected whole boundary and exterior by the explicit radial diffeomorphism in Part A Lemma1. Moreover

    R2,delta-R1,delta=h(1-e_delta)+delta e_delta>0.

Thus for every finite positive delta they are distinct, strictly nested and have disjoint walls, with a positive gap depending on delta. At omega3=c that radial gap is delta, so no uniform separation is claimed. Every wall is analytic and included. There are no extra incident controls, artificial ports or removed wall sources.

For delta decreasing, both e_delta and (H-h+delta)e_delta decrease pointwise. The compact materials decrease to

    K1=closed B_b union {r omega:b<=r<=R, omega3=c},
    K2=closed B_(b+h) union {r omega:b+h<=r<=R, omega3=c},
    R=b+H>b+h.

K1 is contained in K2 and their exterior common fluid is G2. Each complete exterior is connected by radial escape. The outer rims coincide, so the exposed-tail argument of Part A Lemma6 does not apply.

## Fixed-space convergence is still valid, with the new hypotheses checked

Choose L>R+2, and use H1(B_L). Let Vj,delta consist of the ambient H1 functions zero almost everywhere in Dj,delta, and let Vj,* be the H1 closure of their increasing union over 0<delta<1. For the second family monotonicity was just proved including its changing height; it is not an assumption that the old height remains fixed.

All finite materials lie inside B_(R+1). Every compact set avoiding Kj avoids Dj,delta eventually by nested compactness. Each smooth compact patch of the interior of the limiting sheet lies inside every finite Dj,delta. Therefore its trace is zero on Vj,* by bounded smooth interior trace, from both sides. Functions supported in a common outer collar are in every space, and compact smooth fluid test functions eventually belong. Strong recovery and weak closedness are exactly the closed-union arguments, with no identification of an unproved larger screen space.

On the same ambient space use the fixed complete form

    a(u,v)=integral_B_L(grad u.grad conjugate(v)-u conjugate(v))
             -<T gamma u,gamma v>,
    ell_p(v)=<(partial_r-T)p,gamma v>.

T is the full outgoing sphere DtN of Part A Lemma3, with every l,m, exact positive flux and compact difference from the decaying Laplace map. The H1 coercive reference, compact remainder and index-zero Fredholm argument are unchanged. Limit injectivity uses the just-checked compact fluid tests, outer collar, connected G_j and the fact that the remaining sheet has volume zero AFTER its trace condition has been retained. Thus it applies to these exact new limit spaces too. The contradiction proof establishes uniform inverse norms for sufficiently small delta. Using the same load and strong recovery gives strong actual-total-field convergence in H1(B_L) after zero extension, and strong full far-field convergence. No constant is imported from a varying smooth-boundary chart, and no uniform inverse is assumed.

Let Uj,* be the limiting fields in their own complete fluids, continued through the outer sphere by p plus the actual outgoing solution. They have zero ball and interior screen traces and the same p at infinity. These objects are limits only; no screen is offered as a permissible positive-width material.

## Consequence of hypothetical equal complete limit data

Suppose their full far fields agree. Outgoing uniqueness outside a sphere and interior analytic continuation identify U1,* and U2,* in the connected common exterior G2. Put b2=b+h. On the sphere r=b2 away from omega3=c, every point lies in G1 and U1,* is smooth across that sphere. The larger field has zero trace from its exterior, because its ambient H1 representative is zero in B_b2. Their common-exterior equality therefore gives U1,*(b2 omega)=0 for all omega3 not equal to c. In the ambient trace sense this is zero on the entire sphere: the omitted circle has surface measure zero. No value of U2,* inside its solid has been assigned.

Choose the open spherical cap Omega={omega in S2:omega3>c}. Consider the actual-fluid sector

    W={r omega:b<r<b2, omega in Omega}.

It is a bounded Lipschitz domain, with transverse spherical/conical edges. U1,* restricted to W lies in H1(W). Its trace vanishes on r=b by the old ball, on r=b2 by the preceding comparison, and on omega3=c by the retained screen trace, since b2<R. These faces cover its boundary up to edges of surface measure zero. The Lipschitz trace characterization therefore gives U1,*|W in H1_0(W). No edge source or extra boundary condition is removed by this statement.

## Complete cap spectrum and elimination of high angular orders

Use the Dirichlet Laplace-Beltrami form integral_Omega grad_S phi.grad_S conjugate(psi) on H1_0(Omega), with its actual sphere metric and area. The form plus the L2 inner product is coercive. The compact embedding H1_0(Omega) into L2(Omega) gives a compact positive self-adjoint resolvent. The spectral theorem yields a complete real L2-orthonormal eigenbasis phi_n, with multiplicities retained and eigenvalues lambda_n>=0 tending to infinity. This is the complete two-dimensional angular cap space, not a selection of axisymmetric or finitely many physical modes. Interior elliptic regularity gives smooth eigenfunctions in the cap. Only finitely many lambda_n are at most b2^2.

Define for almost every r in (b,b2)

    a_n(r)=integral_Omega U1,*(r omega) phi_n(omega) dOmega.

Because b>0, radial product coordinates preserve the relevant H1 norms. Fubini and the zero radial traces give a_n in H1_0((b,b2)). The actual distributional equation on W extends continuously to every H1_0(W) test by density of smooth compact tests. Thus psi(r)phi_n(omega), for smooth compact radial psi, is an admissible test; it has zero angular boundary trace. Using the complete angular weak eigenvalue equation gives

    (r^2 a_n')'+(r^2-lambda_n)a_n=0

weakly, hence classically in the interval. Testing by conjugate(a_n) and its zero endpoint values gives

    integral_b^b2 [r^2 |a_n'|^2+(lambda_n-r^2)|a_n|^2]dr=0.

If lambda_n>b2^2, both terms are nonnegative and the second is strictly positive unless a_n=0. Thus every such coefficient is identically zero. This removes ALL high angular orders as a consequence of two complete physical zero walls and the cone wall, not by truncating a scattering solve. Multiplicities and possible low resonances remain.

Let I={n:lambda_n<=b2^2}; it is finite, possibly empty. Completeness yields U1,*=sum_(n in I) a_n(r)phi_n(omega) in L2(W). If I is empty the field is already zero on an open fluid set, which contradicts its plane at infinity by unique continuation. Otherwise continue each of these finitely many radial ODE solutions from an interior radius to all r>b. This is ordinary ODE continuation away from r=0; it neither uses a field value in solid nor chooses a new incident coefficient.

The resulting finite sum V is a weak Helmholtz solution on the connected open cone C={r omega:r>b,omega in Omega}. It is smooth and analytic there by interior regularity for the constant-coefficient Helmholtz equation. This entire cone is G1 fluid, because its angular directions avoid the screen. U1,* is another actual Helmholtz solution there and equals V on W. Analytic unique continuation therefore gives U1,*=V throughout C, past the finite outer rim as well. We do not extend through the cone boundary or through either material.

## The finite surviving sum cannot carry the original plane

For n in I put q_n=r a_n. Its radial equation is

    q_n''+(1-lambda_n/r^2)q_n=0.

For any fixed r0>b the nonnegative energy E_n=|q_n'|^2+|q_n|^2 satisfies

    E_n'=2 lambda_n/r^2 Re(q_n conjugate(q_n')),
    |E_n'|<=lambda_n/r^2 E_n.

Gronwall on [r0,r] gives E_n(r)<=E_n(r0) exp(lambda_n/r0). Hence every a_n=O(1/r), without selecting incoming or outgoing radial phase and without assuming that the TOTAL field is outgoing. On any fixed ray omega in Omega the finite sum V(r omega) is O(1/r).

But the actual exterior continuation has U1,*(r omega)=exp(i r omega3)+O(1/r), with coefficient one. The first term has absolute value one. This contradicts U1,*=V. Therefore the two complete limiting far fields are different.

Their L2 distance is some q>0. The proved full-response convergence gives, for sufficiently small positive delta, normalized finite-width distance at least q/2. Restoring the original data gives physical distance at least q/(2k). All excluded physical pairs have finite positive dimensions, smooth whole walls and the positive per-delta gap already proved.

## Exact ancestry and limits

The staged C101 STATEMENT and entire 34497-byte PROOF were read. C101 is a local exclusion near the particular two-sphere auxiliary seed, with inner graph constrained to one fixed finite harmonic space, unrestricted nearby outer graph, small t and bounded source coordinates. Its proof uses complete analytic outer elimination, finite jets and the first unavoidable plane phase tail. None of those hypotheses covers these Gaussian geometries or the fixed original-plane endpoint. Conversely no C101 theorem is used here. The present finite angular support is FORCED on an actual cone-fluid sector by the complete second zero wall and full cap spectrum; it is not imposed on a wall or assumed as a finite outgoing multipole expansion. The similarity of a finite-versus-plane contradiction is method ancestry only, not inherited scope or novelty evidence.

This is a candidate-specific physical exclusion, not CB/SC uniqueness, P1, P2 or H1. It leaves other finite widths, nonconical limiting shapes and arbitrary parameter retuning unresolved. It gives no numerical threshold or uniform control as h tends to zero, H-h tends to zero, or parameters vary. Its mathematical argument is the direct complete cap-spectrum and actual-fluid proof above; no historical assertion supplies the conclusion.


# Joint conclusion

# Three complete fixed-plane tests for specified connected materials

Fix k>0 and d in S^2, and the original incident p_d(x)=exp(ik d dot x) with coefficient one. Choose O in SO(3) with Oe3=d and use only x=Oy/k for normalization. For each material, its total field is p_d plus its own outgoing scattered field, with zero Dirichlet trace on its entire material boundary. The far-field convention is s(r theta)=exp(ikr)f(theta)/(4pi r)+O(r^(-2)). All far fields below are the complete complex functions on S^2.

## A. Aligned radial web family

Fix finite b,H,h>0 and c in (0,1). For every delta>0 define in y coordinates

    R_1,delta(omega)=b+H exp(-((omega_3-c)/delta)^2),
    R_2,delta(omega)=b+h+H exp(-((omega_3-c)/delta)^2),
    D_j,delta={r omega:0<=r<R_j,delta(omega)}.

Let f_j,delta^phys be the actual far field of k^(-1)O D_j,delta for the fixed p_d. There exist delta_*>0 and epsilon_*>0, depending on these fixed data, such that

    ||f_1,delta^phys-f_2,delta^phys||_L2(S^2) >= epsilon_*
    for every 0<delta<delta_*.

At every finite positive delta the two materials are distinct smooth ball-like SC materials and also CB materials: each whole material, whole boundary and whole exterior is connected. Their closures are strictly nested and their boundaries disjoint. All bulge and transition walls belong to the physical problem. No detached component or omitted cap is present. Positive Euclidean separation is asserted for each fixed delta, not uniformly in the limit delta->0.

The proof uses, for each beta in {b,b+h}, strong H^1 convergence of the actual total fields extended by zero into their own materials on one fixed enclosing ball. The limiting energy space is the H^1 closure of the increasing finite-material spaces. It retains the interior traces on the conical sheet attached to the beta-ball and the complete outgoing outer-sphere DtN with the original plane forcing. The limit objects are not admissible endpoint obstacles. The positive finite-width far-field gap follows from the nonzero difference of their complete limiting responses.

## B. Native solid torus comparison

In y coordinates, rho=sqrt(y_1^2+y_2^2), fix the complete solid tori

    D_R,1={(rho-R)^2+y_3^2<1},
    D_R,2={(rho-R)^2+y_3^2<4},  R>2.

There exists a finite R_*>2 such that for every finite R>=R_* the actual far fields of k^(-1)O D_R,1 and k^(-1)O D_R,2 for the same p_d are different. These are strictly nested disjoint-boundary CB materials; each is a solid torus with fundamental group Z and is not SC. The central hole is part of each connected physical exterior.

More precisely, let U_R,1 be the actual normalized total field for exp(i y_3), and let

    V_R(theta)=U_R,1((R+2cos theta),0,2sin theta).

This is its trace on the whole outer torus, pulled back to a meridian; exact rotational invariance makes it independent of azimuth. Let V_disk(theta) be the complete two-dimensional sound-soft unit-disk total field for exp(iv), evaluated at (u,v)=(2cos theta,2sin theta). There are finite K and R0 such that

    ||V_R-V_disk||_C(S^1) <= K R^(-1/2), R>=R0.

Writing L3(F)=(2pi)^(-1) integral_0^(2pi) F(theta)exp(-3i theta)dtheta and using the cylindrical Hankel function H_3^(1), one has

    |L3(V_disk)| >= delta0=2log(2)/(pi |H_3^(1)(1)|)>0,
    |L3(V_R)| >= delta0/2 for R>=R_*

after increasing R_* if necessary. The complete physical source area, normal and combined-field response are retained in this comparison; no finite-mode scattering approximation is made.

## C. Coincident outer-rim radial web family

Fix finite b,h>0, H>h and c in (0,1). For 0<delta<1 put e_delta(omega)=exp(-((omega_3-c)/delta)^2) and define the COMPLETE radial materials by

    R_1,delta=b+H e_delta,
    R_2,delta=b+h+(H-h+delta)e_delta,
    D_j,delta={r omega:0<=r<R_j,delta(omega)}.

For the same original coefficient-one plane and the physical materials k^(-1)O D_j,delta, there exist delta_*>0 and epsilon_*>0, depending on these fixed data, such that

    ||f_1,delta^phys-f_2,delta^phys||_L2(S^2)>=epsilon_*
    for every 0<delta<min(1,delta_*).

Each finite member is analytic and ball-like, hence SC and CB, with connected whole material, whole boundary and whole exterior. The two materials are strictly nested, distinct and have a positive Euclidean wall separation for each fixed delta. All transition and bulge walls remain sound-soft. The gap need not remain positive in the limit.

The actual zero-extended fields converge strongly in H1 on a fixed enclosing ball and their complete far fields converge. Their energy-limit supports are the b and b+h balls with conical sheets ending at the SAME radius b+H. The proof retains all screen traces and derives the mismatch using the complete Dirichlet angular spectrum on a cone cap and the physical plane at infinity; no exposed screen tail beyond the smaller support is assumed. The screen limits are not proposed admissible endpoint materials.

## Scope

These are strict exclusions for the three named fixed-plane families. All physical dimensions in the conclusions are finite and positive. The thresholds are existential in proved constants; no numerical threshold, simultaneous-parameter uniformity, moderate-width or moderate-R conclusion is claimed. Part B does not assert an R-uniform positive far-field norm gap. None of these parts constructs a same-data pair, proves general CB/SC uniqueness, supplies a topology-compatible return inverse, or enlarges C105's auxiliary local branch. No old degree or acceptance is a premise.


## Proof of the joint statement

Part A Lemmas1--6 and its scaling prove assertion A. Part B Sections1--6 prove assertion B. Part C explicitly checks the Part A energy framework on its changed finite geometry and proves the full cap-spectrum mismatch and finite-width gap, establishing assertion C. All stated topology and physical source obligations are proved in those parts. The three limited exclusions imply no claim about unrestricted CB/SC uniqueness or existence and no protected extension of C105.
