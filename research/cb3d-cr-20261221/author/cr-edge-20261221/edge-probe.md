# A genuine buried-arm obstruction after every exterior logarithm has been removed

## G1. Main assertion

Use the hypotheses, notation and physical constructions of S and B. The model frequency is one, the incidence is precisely $e^{iz}$ in the original Cartesian coordinates and the complete outgoing field is recomputed for every exterior. Write $W=\sqrt{\rho/b}\,Z$ as in E, with negative first-phase root $H_-$ from (B4) using a fixed $\xi_0$. All continuations here are continuations of this true exterior total. We do not replace it by arbitrary local solutions.

**Theorem G.** One can realize the examples of Theorem S, with their whole-circle absence of all logarithms, analytic open exposed face, two leading pressure directions, complete chamber doublet and invertible pressure projection, so that a scalar second-phase residual on the negative arm is strictly nonzero. More precisely, given any positive integer $J_0$, one can choose a meridian $\theta_0$, distinct fixed numbers $r_j>0$ for $1\le j\le J_0$, and a fixed $\xi_0\ne0$ such that for all sufficiently small $\delta>0$ the following finite real data can be prescribed independently in a fixed neighborhood of zero:
$$
 \begin{aligned}
 \delta^{-9}\Im(\bar\xi_0 W(P_j))&=b_j,\\
 \delta^{-9}\Re\{\bar\xi_0(W^{\rm round}(P_j)-W(P_j))\}&=d_j,\\
       P_j&=(u=-\delta r_j,\ a=H_-(-\delta r_j,\theta_0),
                                        \ \theta=\theta_0).
 \end{aligned}                                                   \tag{G1}
$$
The branch of $W$ in (G1) is reached from the true exterior by the turn of Theorem B. The round branch is reached by increasing the real meridian angle from this negative-arm angle by $2\pi$ on the argument covering. These evaluations are well-defined by the extension proved below. The physical buried wall can be chosen to agree with $H_-$ on a whole collar containing the sites, so $\Re(\bar\xi_0 W)$ is zero along that entire collar. No $J$ symmetry of the buried surface is needed. The exterior can be chosen either $J$-symmetric or non-$J$.

The theorem has the following consequences.

* Setting one $b_j\ne0$ excludes **every** smooth matching completion of that same exterior, independently of the chamber spectrum of a proposed replacement. This is a test on an analytic continuation of the actual two-phase pressure data, with all the edge logarithm tests already passed.
* One can at the same time set as many other $b_j$ as desired to zero. At a site with $b_j=0$ both phases vanish exactly and one can still have $d_j\ne0$. Thus the local second-phase test and a full turn's single-valuedness are different even at actual common zeros. This is a pointwise distinction. The theorem does not assert an example with (B5) identically zero and nontrivial monodromy.
* Even $b_j=d_j=0$ at an arbitrary prescribed **finite number of selected sites** would not prove the necessary identity on the interval. In particular we do not infer an exact mirror example from these controls.

The proof uses two independent angular velocities whose real traces on the selected meridian vanish. It is their second angular derivatives in the actual three-dimensional equation that produce the signal.

## G2. Wider sectors and two turns

Work on the argument covering near $u=0$ and strengthen the holomorphic sectors used in S and B to half-width $\pi+\epsilon$, with a fixed small $\epsilon>0$, rather than only $\pi/2+\epsilon$. The change is explicit. Replace the smoothing scalar of (S2) by $E_x=\exp(-x^{-1/3})$, the function in (S5) by
$$
 \zeta_*(s)=\exp(-s^{1/3}\exp(-s^{-1/3})),
$$
and the rapidly decreasing factor in (S10) by
$$
                       \chi_*(s)=\exp(-s^{1/3}-s^{-1/3}).
$$
The full pulse profile there is still $(a_0+a_2s^2)\chi_*(s)$ with the two exact real moments of (P.1). Use the branches given by the real positive ray. All these factors are holomorphic on sectors of half-width strictly below $3\pi/2$ and have the same sector estimates with cube roots. In particular $\Re(s^{\pm1/3})$ is bounded below by a positive constant times $|s|^{\pm1/3}$ on any fixed smaller closed sector. In (S2) the square roots for $\rho_*$ and $U_*$ near the seam are the ones obtained by expanding about the nonzero real-axis leading terms, after factoring $u$ in the latter expression. Thus $U_*=u+\text{flat}$ on this wider covering sector with the same scaled estimates, now with exponential factor $\exp(-c|u|^{-1/3})$. For the open positive face at real points nothing changes concerning the signs or regularization at the axis.

Use $B\ge4$ in the frequency scales of (S5). The damping is now $\exp(-c(1+|l|)^{B/3}(|u|/\tau)^{1/3})$, which still absorbs the growth from the flat factor $(\rho/\rho_*)^{|l|}$ and the extra Cauchy disks after compensation by the Fourier coefficient bound on the fixed angular strip of B2. In the proof of (S7) the small-argument error has $\exp(-c(\eta_l/u)^{1/3})$ in absolute-value notation for positive $u$, again absorbing any fixed inverse powers of the ratio. All bounds (S7)–(S9) follow with the same polynomial powers. The pulse estimates use only exact real moments, rapid decay at both ends and the scaled derivative bounds, which persist. The sector norms and their derivative versions are taken on the argument covering, reserving a small margin exactly as in S and B. Thus the stronger sector is available in the same construction.

Now $g$ from (A7) is available in a sector about $\pi/4$ of half-width larger than $\pi$, and the same holds for $g^{-1}$ about $-\pi/4$. In addition to the first turn clockwise from the initial sector about zero, the whole input sector about $-\pi/2$ of half-width a little greater than $\pi/4$ fits in the domain of $g$. This permits a second clockwise turn by (A9)–(A14). Similarly the reflected inverse map permits two counterclockwise turns. Each step works on an individual convex sector. Use small fixed angular losses throughout. Consequently the independent complex characteristic variables admit the argument range
$$
             -5\pi/4-\epsilon_2 <\arg z_i<5\pi/4+\epsilon_2 ,
                    \qquad i=1,2,                             \tag{G2}
$$
at sufficiently small positive radii, with some $\epsilon_2>0$. The orders, bounds and parameter dependence of B3 hold also through this finite number of turns. As there, reconstruction (A6) uses radial segments within each sheet.

For $u<0$ and $a/u$ small, the physical-side arguments of $z_1=e^{i\pi/4}(u-ia)$ and $z_2=e^{-i\pi/4}(u+ia)$ are near $-3\pi/4,3\pi/4$ respectively. Denote by $W^\downarrow$ the evaluation with the second argument decreased by $2\pi$, and by $W^\uparrow$ that with the first increased by $2\pi$. The round evaluation changes both. We have the exact identity
$$
              W^{\rm round}=W^\downarrow+W^\uparrow-W .       \tag{G3}
$$
Indeed the characteristic solution (A6) is linear and additive in its two independent axis data, which vanish at zero. Comparing branches uses the same analytic coefficients and the same projected radial segments in each complex plane. Equivalently subtract the four integral equations, whose alternating sum has zero data and hence vanishes by uniqueness. The two separate branches have zero value along the clockwise and counterclockwise continuations, respectively, of the positive graph to negative $u$. Continue the Dirichlet identity along $u$ through angles $-\pi$ and $+\pi$, respectively. The characteristic arguments differ by $O(|u|)$ from their linear values and lie inside (G2) for this entire motion.

For orientation, if the round difference vanishes on an **open real region** of this overlap, then the edge does have an analytic continuation through zero. Indeed on the overlap the two arguments near $-3\pi/4,3\pi/4$ admit independent increases and decreases as above. By analytic uniqueness on the real slice the difference vanishes on a complex product near any open real patch, and hence on the connected product of the corresponding overlapping sectors at small radii. This uses the angular variable as well if the original patch has only a small interval of angles. Letting the second variable tend to zero shows that the characteristic data agree with the branch one turn above in their overlap. They now define a bounded single-valued function on a punctured disk, removable at zero. Formula (A6) gives the analytic solution. Conversely such an analytic continuation gives single-valuedness. Under the strictly positive fixed-phase leading projection, this also forces joint analyticity of the graph germ. Apply the analytic implicit function theorem to the projection of $u^{-2}W(u,uz,\theta)$ using its quadratic start and the simple root at $z=0$. In particular the local common negative zero condition follows in that case. This stronger open-region argument is distinct from a statement about a discrepancy measured only on a wall.

## G3. A small true exterior probe

For the initial reference take the analytic positive surface from S2 with all open tests of O. Write $H_0$ for the analytic seam graph and $c$ for the true starting leading coefficient. The common fixed-phase requirement is possible by (O.4). In fact $b^2c$ is arbitrarily close relative to a single nonzero complex constant as the small center is chosen in O, and this strict condition persists in the later small perturbations. Choose $\theta_0=\pi/2$ with
$$
      \omega(\theta_0)=\Im(\overline{c(\theta_0)}c'(\theta_0))
        \ne0,\qquad \xi_0=c(\theta_0),\qquad
               \inf_\theta\Re(\bar\xi_0c(\theta))>0.
$$
This choice works by the simple-zero test of O and its small non-$J$ version. No claims about vanishing of $T_{10}$ at the reference are needed. Since the wall satisfies (E7), the actual expansion is polynomial through order nine by (T3). The proof of B3 through that finite order yields
$$
           W_0(u,H_0(u,\theta),\theta)=O(|u|^{19/2}),
                             \qquad u<0,                     \tag{G4}
$$
on the branch through the adjacent face. Indeed every term through order nine cancels by the formal trace and the graph has its analytic expansion through zero. The subscript zero denotes the initial exterior.

For $0\le j<J_0$ let
$$
 \chi_j(s)=s^{2j}\chi_*(s),\quad g_j(s)=-2s\chi_j(s),\qquad
 A_1(X)=z/\rho_*,\quad A_2(X)=(z/\rho_*)^2 .
$$
Here $z$ in $A_i$ is the Cartesian coordinate and $g_j$ in this chapter is a scalar radial profile, independent of the pressure notation of the Robin problem. These angular factors tend to $D_1(\theta)=\cos\theta$ and $D_2(\theta)=\cos^2\theta$ with flat differences at the seam. **Both vanish exactly on the reference meridian $\theta_0$**. In particular an amplitude on that meridian has no direct normal or tangential graph displacement. Near the axis the factors have no singularity. Use the reference vector of S2 with scalar displacement
$$
         P_\delta(X)=\delta^6\sum_{i=1}^2\sum_{j=0}^{J_0-1}
                   \lambda_{ij} A_i(X)\chi_j(U_*/\delta).     \tag{G5}
$$
It is a real physical motion for real amplitudes and smooth through the seam with zero jets there. This initial probe does not require any moment constraints. It is separate from the pulses used in logarithm calibration. It is small in $C^2$, in all fixed angular orders with two radial derivatives, in the fixed sector norm and in the analytic cap norms, by the estimates of S with the new damping. In particular the strict pressure and spectral correction margins persist. At $\theta_0$ the new wall still has exactly the analytic graph $H_0$, including on the two continued complex branches at negative argument by analytic identity.

## G4. Uniform sector estimates at the probe scale

Set $u=\delta s$, $a=\delta v$ and denote the exterior solution of (G5) by $W_\delta$. We will prove the following limit on compact annular subsets of sufficiently small fixed scaled sectors of the product in (G2), with derivatives in the scaled variables and in $\theta$. Put
$$
 Y_\delta(s,v,\theta)=\delta^{-7}
               (W_\delta-W_0)(\delta s,\delta v,\theta).
$$
Then for bounded real amplitudes, including one amplitude derivative,
$$
 Y_\delta\ \longrightarrow\
       \sum_{i,j}\lambda_{ij}\,c(\theta)D_i(\theta)
                         \mathcal U_j(s,v),                    \tag{G6}
$$
where $\mathcal U_j$ is the finite transverse-energy harmonic function on the positive quadrant with traces $g_j$ on both rays, continued to the indicated sectors. In particular this is a locally uniform limit for the **actual recomputed solution**, before any projection at the meridian.

### Uniform bound and complexification

Introduce independent parameters $\varepsilon_{ij}$ by replacing $\delta^6\lambda_{ij}$ in (G5) by $\delta\varepsilon_{ij}$. Use a small fixed complex polydisk in $\varepsilon$, and at the end set $\varepsilon=\delta^5\lambda$. On meridian shells of radius $r$ the displacement is bounded by $C_N|\varepsilon|\delta M_N(r/\delta)$ with its scaled derivatives, and the changes of first derivatives by $C_N|\varepsilon| M_N(r/\delta)$, where $M_N(s)=\min(s^N,s^{-N})$. This holds on smaller complex sectors and angular strips, by the same explicit estimates as in S4. Near the seam one may use exactly the polar chart of B3. Its angle and its scaled derivatives change by $O_N(|\varepsilon| M_N(r/\delta))$. Indeed the radial inversion is near identity, its displacement divided by $r$ has this bound after changing $N$, and substituting in the analytic profile preserves rapid decay on smaller sectors. Equivalently solve the scaled implicit equation on disks of radii a small fixed fraction of the argument using the derivative bound and the smallness of $|\varepsilon|$. On the fixed outside joining annulus all changes are rapidly small to every finite order. Thus the weak pullback and the angular translations in B3 have fixed parameter neighborhoods of invertibility, independent of $\delta$.

On each small shell the baseline field has energy $O(r^2)$, also on the fixed smaller angular translation disk by B3. The right side of its pulled-back difference equation is bounded on that shell by $C_N|\varepsilon|r^2 M_N(r/\delta)$ in divergence-form data. The sum of these bounds is $O(|\varepsilon|\delta^2)$. The exterior difference after pullback therefore has $H^1$ norm $O(|\varepsilon|\delta^2)$, also with every fixed number of angular derivatives on the smaller collar by the translation estimates. The difference outside the collar has rapidly small **forcing**, with its field still controlled by the full inverse. The incidence at the enclosing sphere has not varied.

In the tube $r<C\delta$ the **full** field at these parameters thus has angular-translation energy $O_C(\delta^2)$. Transverse gradient energy is unchanged by the scaling and the scaled $L^2$ bound for the pullback follows from the zero traces by angular-section Poincaré. In the scaled equation the lower operator is $\delta^2 L(\delta(s+v)/\sqrt2)$. The perturbed graph divided by $\delta$ has uniform sector bounds of order two in the scaled argument, by rapid flatness at the vertex. These facts verify exactly the scaled version of B3, including its slightly wider sector variant of G2. Therefore on sufficiently small fixed scaled sectors the actual analytic family of fields has bound $C\delta^2$ on the complex amplitude polydisk. For complex parameters this refers to the analytic continuations constructed from the pulled-back equation. At real parameters they agree with the physical experiment. The angular position and radius bounds on these sectors have positive margins independent of $\delta$.

Cauchy's estimates in $\varepsilon$ now show that $Y_\delta$ on compact subsets is the sum of $\lambda_{ij}$ times the scaled Eulerian first coefficients $\delta^{-2}\dot W_{ij}$ at zero, with an $O(\delta^5)$ remainder, also after one amplitude derivative and any prescribed finite derivatives on smaller compact subsets. Here the dot refers to the new $\varepsilon_{ij}$, and the evaluation is at fixed physical points in the indicated scaled charts. Thus it remains to identify each first-coefficient limit.

### The real scaled limit

Each $\dot W_{ij}$ is an outgoing homogeneous variation solving (E1) in the open unperturbed collar. Its real boundary variation is $-V\cdot\nabla W_0$ for the reference vector with positive scalar $\delta A_i\chi_j(U_*/\delta)$ and the reflected motion. This follows by differentiating the exact Dirichlet data in moving coordinates and then passing to the Eulerian derivative. On compact scaled annuli the divided trace tends to
$$
             -2 c(\theta) s D_i(\theta)\chi_j(s)
$$
on the positive face and similarly on its reflection. This uses $(W_0)_a=2cu+O(u^3)$, the flatness of the tangential displacement and (S2)–(S3). The limit is a trace in the meridian $(s,v)$ plane, in coordinates that approach the identity on fixed scaled annuli.

The material derivative has total energy $O(\delta^2)$ by the preceding argument and Cauchy in $\varepsilon$. The corresponding Eulerian correction has the same bound since on a shell the term $V\cdot\nabla W_0$ has scaled size at most $C_N\delta r M_N(r/\delta)$ with first scaled derivatives. This is valid also after any fixed angular derivatives in the fixed baseline collar, and angular Sobolev embedding gives a uniform bound on the transverse gradient energy norm at each $\theta$. The divided, rescaled Eulerian coefficient thus has a uniform transverse gradient bound over expanding annuli in the meridian. It has smooth subsequential limits on every fixed compact annular range in the closed limiting quadrant. For this last assertion one can use the material derivative, move mixed and tangential terms to the right in the scaled elliptic estimates of (E11), and then subtract the explicit Eulerian correction. The scaled $L^2$ bound uses the zero-trace material term and the bounded correction. On any fixed annular range the source and all fixed scaled derivatives in these estimates are bounded by the displayed shell estimates and the regular baseline estimates. There is no dependence here on the range being contained in the smaller complex sectors.

The limits are harmonic in the meridian variables since the lower terms carry a factor $\delta^2$. Each has finite transverse Dirichlet energy on the full quadrant by exhaustion, with the stated traces. Uniqueness follows in logarithmic radius by the strip Poincaré argument of P4. Existence of the real profile $\mathcal U_j$ also follows by subtracting a finite-energy lift of the rapidly decaying equal traces and solving the zero-trace equation on that strip. This identifies the whole limit family with the expression in (G6) on the real quadrant.

Finally use the uniform holomorphic bounds on the independent sectors for the scaled coefficients. Normal compactness and uniqueness on the totally real wedge give the same limit on the whole connected product, including all derivatives on smaller compact subsets. The profile $\mathcal U_j$ itself has the indicated extension by taking any real angle at which $cD_i\ne0$ in this limit. The identity in $\theta$ then gives (G6) on the whole strip. All conclusions include one derivative in the bounded real amplitudes by the Taylor remainder estimate above.

## G5. Reading a second phase two orders below the leading response

Fix $\theta=\theta_0$ and use the independent scaled variables
$$
              p=v+is,\qquad q=v-is .
$$
They correspond to $z_1=\delta e^{-i\pi/4}p$ and $z_2=\delta e^{i\pi/4}q$. In particular the two variables may independently range along any sufficiently small right semicircle from $-ir$ to $ir$ with a fixed open angular margin, and along compact annular neighborhoods of that semicircle. We now establish
$$
  \delta^{-9}W_\delta\big(-\delta r,H_0(-\delta r,\theta_0),\theta_0\big)
        \longrightarrow
   -\frac r{b^2}\sum_{i,j}\lambda_{ij}
             (cD_i)''(\theta_0)\,M_j(r),
 \quad
        M_j(r)=\Im\int_0^{ir} g_j(z)\,dz .                     \tag{G7}
$$
Here and below the limits include one derivative in the bounded real amplitudes. The integral starts by the limiting radial path. This is well-defined by the decay of the analytic profile at zero on the indicated covering sector.

Write $Y_\delta(p,q)$ for the same scaled difference of fields in these variables at the selected angle. By (G6), $Y_\delta=o(1)$ there with all fixed meridian derivatives, since $D_i(\theta_0)=0$. This observation alone gives no estimate after division by $\delta^2$. The traces provide the needed extra precision. On the physical wall at this angle $Y_\delta$ is zero since both geometries have the same graph. For the face $s=H_0(\delta v,\theta_0)/\delta$ this identity continues to complex $v$ along the right semicircle. Indeed $H_0$ is analytic at the vertex, and both characteristic arguments stay inside the covered product by a uniform margin as the error in $s$ is $O(\delta^2)$ on compact annular ranges. The identity theorem from real $v>0$ applies. Comparing with $s=0$ by the just established derivative convergence gives
$$
                Y_\delta(p,p)=o(\delta^2)
$$
uniformly along that semicircle. In the same way $Y_\delta(s=r,v=0)=o(\delta^2)$ for fixed positive $r$ by the other face. This uses the vanishing quadratic wall coefficient, so the scaled face displacement from its limiting ray is $O(\delta^2)$.

Take the symmetric sum $G_\delta(p,q)=Y_\delta(p,q)+Y_\delta(q,p)$, corresponding to reflection in $s$, not the material reflection $M$. Since $4\partial_p\partial_q=\partial_v^2+\partial_s^2$, apply the scaled equation to each term **before** setting $\theta=\theta_0$. In (G6) the undifferentiated limit vanishes there, and the angular second derivative limit need not. We obtain
$$
 \frac{4}{\delta^2}\partial_p\partial_q G_\delta(p,q)
 \ \longrightarrow\
 -\frac1{b^2}\sum_{i,j}\lambda_{ij}(cD_i)''(\theta_0)
                             \big(g_j(p)+g_j(q)\big).          \tag{G8}
$$
Indeed for the limiting harmonic profile,
$\mathcal U_j(p,q)+\mathcal U_j(q,p)=g_j(p)+g_j(q)$.
To check this, the left side is symmetric, has zero mixed derivative and has diagonal values $2g_j(p)$ by its trace at $s=0$. Integrating on product rectangles gives the identity. The Fourier and angle coupling in (G8) comes from the genuine radial coefficient of $\partial_\theta^2$ in (E1), which tends to $b^{-2}$. No axisymmetric approximation to the pressure was made.

For any symmetric holomorphic $G$ on this product and $p=ir,q=-ir$ we have
$$
  2G(p,q)=G(p,p)+G(q,q)
           -\int_q^p\int_q^p \partial_1\partial_2G(\alpha,\beta)
                                                \,d\alpha\,d\beta.
$$
Use the right semicircle for both paths. With (G8) and the small diagonal traces this yields
$$
 \frac{G_\delta(ir,-ir)}{\delta^2}\ \longrightarrow\
 -\frac r{b^2}\sum_{i,j}\lambda_{ij}(cD_i)''(\theta_0)M_j(r).
$$
In fact the double integral of $g_j(\alpha)+g_j(\beta)$ is
$2(2ir)\int_{-ir}^{ir}g_j=-8rM_j(r)$,
by conjugation and the vanishing small arc contribution at zero. The positive-$s$ term is $o(\delta^2)$, leaving the asserted limit for $Y_\delta(s=-r,v=0)/\delta^2$. Moving $v$ to $H_0(-\delta r,\theta_0)/\delta=O(\delta^2)$ has $o(1)$ effect after the division since the derivative of $Y_\delta$ tends to zero. Restoring the factor $\delta^7$ in the physical change and using (G4) proves (G7).

## G6. Actual site control and the turn discrepancy

Denote the right side of (G7) by $L_\lambda(r)$. Formula (B3) has uniform constants on the small real-amplitude family (G5) since the sector norm of the perturbation is $O(\delta^4)$ and the energy inverses and angular translations are uniform. In particular in neighborhoods of the test points the leading derivative in $a$ for all four branches of G2 at the selected angle is
$$
                  -2\delta r\,\xi_0+o(\delta).
$$
This holds with one amplitude derivative by the same complex-amplitude bounds and Cauchy estimates, or by (G6) at the scale in question. The interval between the two graphs is contained in these neighborhoods. Indeed (G7), strict positivity of $\Re(\bar\xi_0 c)$ and the implicit root of B4 show that
$$
 H_-(-\delta r,\theta_0)-H_0(-\delta r,\theta_0)
     =\delta^8\,\frac{\Re(\bar\xi_0 L_\lambda(r))}
                          {2r|\xi_0|^2}+o(\delta^8).           \tag{G9}
$$
For the derivative version one may integrate the derivative of $W$ along the segment between the two values of $a$ and use differentiated implicit inversion. Equivalently in the equation for the divided displacement $(H_--H_0)/\delta^8$ the derivative with respect to that unknown converges uniformly on bounded sets to $-2r|\xi_0|^2$ with the same parameter bounds. This gives (G9) also in $C^1$ in $\lambda$.

At $P=(u=-\delta r,a=H_-,\theta=\theta_0)$ the imaginary projection of the leading displacement term is zero. Moreover both $W^\downarrow$ and $W^\uparrow$ vanish at $a=H_0$ on this meridian by the unchanged positive graph and G2. Hence (G3), (G7) and (G9) give
$$
 \begin{aligned}
 \delta^{-9}\Im(\bar\xi_0 W(P))&\longrightarrow
                                  \Im(\bar\xi_0 L_\lambda(r)),\\
 \delta^{-9}\Re\big(\bar\xi_0(W^{\rm round}(P)-W(P))\big)
                      &\longrightarrow -2\Re(\bar\xi_0 L_\lambda(r)).
 \end{aligned}                                                   \tag{G10}
$$
In detail the two separate branches contribute one negative real projection each from the shift (G9), while the real projection of the physical-side value at the first-phase root is exactly zero. These identities explain how an actual common zero can coexist at one site with a nonzero round difference.

The matrix of the limiting map in (G10) is invertible at a suitable finite list of radii. First, $D_1'(\theta_0)=-1$, $D_1(\theta_0)=D_1''(\theta_0)=0$, while $D_2(\theta_0)=D_2'(\theta_0)=0$, $D_2''(\theta_0)=2$. Thus the two complex vectors $(cD_i)''(\theta_0)$ are real-linearly independent since $\omega(\theta_0)\ne0$. In particular the imaginary coefficient on the first is $-2\omega(\theta_0)$ after multiplication by $\bar\xi_0$, and the real coefficient on the second is $2|\xi_0|^2$. Second, the real functions $M_j(r)$ are independent on every sufficiently small open interval. Indeed
$$
        M_j'(r)=2r(-1)^j r^{2j}\Im\chi_*(ir).
$$
The last factor is not identically zero on any interval. Its explicit expression is
$$
 \exp\big(-\tfrac{\sqrt3}2(r^{1/3}+r^{-1/3})\big)
               \sin\big((r^{-1/3}-r^{1/3})/2\big).
$$
Differentiating a putative linear relation gives a polynomial identically zero, proving the claim. Therefore the vectors of evaluations span the whole real space, and we can choose distinct $r_j$ inside the scaled radius bound of G4 giving an invertible evaluation matrix. This proves real rank $2J_0$ in (G10).

The actual map converges in $C^1$ on bounded amplitude sets to this invertible linear map. Fix a closed ball about zero and choose a small neighborhood of target values whose inverse linear images lie well inside it. For small $\delta$ subtract the residual multiplied by the inverse limiting matrix from the amplitude variable. Its derivative is uniformly small and its image stays in the ball. The contraction theorem gives a true solution of the finite equations with invertible derivative for each such target. This uses actual values of the continued field. No finite-rank statement has been substituted for the infinite logarithm equations, which are imposed next.

## G7. Keeping the sites through all logarithm corrections

At this point fix a small positive $\delta$ and a finite solution of G6. First regard the finite amplitude correction to those fixed probes as a preliminary correction chart for arbitrary sufficiently small extra reference displacements $X$. The base graph norm uses $C_u^2 A_d^s$ for a sufficiently large fixed finite $s$ in the collar, the additional sector supremum in B2 with the widened argument range in G2, and $C^1$ off the collar. The inputs have zero jets through order two. For the finite real equations (G1) the map is locally real analytic by B3–B4 and G2. In particular the interval for the roots can be kept fixed by (B6), the holomorphic continuation is uniform on smaller compact subsets, and the finite-dimensional derivative remains invertible in a small neighborhood. The ordinary implicit function theorem gives a correction list $R_*(X)$, zero at $X=0$, with the finite readings exactly preserved. Its components are scalars, so it works at every higher index by restriction to smaller input spaces. Its physical displacement is a linear combination of the fixed smooth, jet-flat controls (G5) with these amplitudes. Constants for this chart may depend on the already fixed $\delta$.

Use this chart in place of the empty older chart at the very first step $m=6$ of S5 and B2. The new logarithm pulse at its own shrinking scale $\eta$ is $O(\eta)$ in the base two-radial-derivative norm with any fixed angular orders. Its sector supremum with weight $|u|^{-2}$ is also $O(\eta)$ by S4. Thus the preliminary corrections tend to zero in every required finite norm with the two amplitude derivatives, exactly the varying-baseline hypothesis of S4. At each later step include this chart in the old list. The new extensions are small in the base norm of $R_*$ by (S8)–(S9), and its fixed corrections have no direct jets. Therefore the finite block, two function blocks, strip estimates and higher-index induction of B2 apply without alteration. Every subsequent physical step preserves (G1) along with the earlier logarithm equations. Choose the summable allowances small enough also to retain the preliminary chart and the complex neighborhoods of the sites. The limit preserves the finite equations by B3–B4 and the infinite logarithm equations by convergence at each fixed order as in S5. This argument allows arbitrary dependence of later scales on the finite initial problem.

The final field is smooth in the sense of the actual all-order expansions on the covered sectors, so the first-phase branch $H_-$ joins the positive wall smoothly by B4. We can install it as the genuine negative graph on a collar containing all $P_j$. Use a fixed small negative collar within the uniform interval of (B6), with a smooth cutoff in its outer part to the previously supplied smooth negative graph. The adjustment is small in $C^1$ by (B7), since the old graph is $O(u^2)$ with bounded $C^2$ norm, and a cutoff on an interval of length $l$ costs $O(l^{-1})$ on an $O(l^{3/2})$ difference. The bound is uniform for the chosen starting neighborhood. Choose the collar first within the geometric and spectral smallness margins and away from the fixed buried control patches. The scale $\delta$ of (G5) can be taken sufficiently small to put all sites inside its unchanged inner half. The subsequent steps stay in that neighborhood. In the even version the installed negative graph is $J$-even since the real phase is fixed and the continued field is $J$-even before the final buried corrections.

Finally use the restoration of the complete doublet and the invertible physical pressure matrix in S6, with the fixed buried patches away from the installed collar. Those arguments use the small total $C^1$ cost and the unchanged negative test neighborhoods. All positive-side strict tests, the nonconstant sixth jet and absence of rotational patches persist. The buried restoration changes nothing in (G1). This proves Theorem G.

At any site with $b_j\ne0$ the analytic identity test B4 therefore rules out equality for every alternative smooth completion with that same exterior. This exclusion uses neither a far-cap witness nor a restriction on the spectral count of the maximal half of the envelope. Conversely one may prescribe all $b_j=0$ at the selected finite list. The two continuations used in the proof then give actual local zeros there, without asserting vanishing elsewhere. The flat residual on the whole negative interval and the global continuation into a genuine complete chamber remain distinct issues.
