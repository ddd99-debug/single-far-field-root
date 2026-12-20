# Two forbidden edge coefficients can vanish together for the prescribed unit plane

HM author theorem. The central graph need not be close to a long resonating guide in this construction. The genuine plane is fixed. Material off the central graph participates in the mixed problem on its actual Dirichlet boundary. The result is a countertest to using regularity of a finite number of corner terms as a criterion for evenness of the physical solution.

## 1. Statement

Use the finite connected geometry and mixed problem of focus-edge.md. For **each** prescribed frequency and real direction, the geometry can be chosen so that on the entire distinguished circular outer rim of radius one in the construction coordinates the solution of that actual mixed problem satisfies, in the coordinates of guide-primal.md,
$$
      A(\ell)=D(\ell)=0,\qquad
                   \Im(\overline{C(\ell)}\,E(\ell))\ne0
                                \quad\text{for every }\ell .       \tag{F18}
$$
Here $A,C,D,E$ are the coefficients at $2/3,2,10/3,14/3$ in the transverse expansion of $\sqrt{\varrho}\,U$. A convention for a resonance at $14/3$ is given below and its log term vanishes when $A=0$. Thus **both** $2/3$ and $10/3$ obstructions are absent, with their full azimuthal dependence and both phases. The solution has continuous derivatives through order four at the edge from the mixed side, yet the visible-plane ray is not $C^5$ at any of its points of attachment. No negative result is claimed when the $14/3$ term also disappears. The positive chamber, open aperture and single prescribed plane belong to the same body throughout. The result excludes matching for this construction and every legal completion preserving its mixed problem and visibility. It does not provide the complete zero wall.

## 2. Reference and local estimates

Take a smooth radial central opening exactly parabolic near the outer rim with one inner zero circle and the required sign pattern. One example is the disk part of guide-smooth.md with every angular change removed and $t h=0$, retaining fixed finite $L>5$ and small $\delta>0$. In the rim formulas set the entire angular flat correction to zero. Use the external completion and the real tree attachment as in focus-edge.md. There is no need for a threshold or a special frequency. The reference for the iteration, **before** addition of the distant material, is the rotationally invariant mixed total for the smooth entire even Herglotz datum (J1) constructed in hm95-focus.md. By (J2) its $A,D$ are zero and its constants $C_*,E_*$ are real-linearly independent. The change of transverse scale from that paper multiplies the latter two by real positive constants because the resonant lower coefficient is zero. By (J8)–(J10), in every real azimuthal harmonic the two complex coefficients $(A,D)$ have a surjective derivative on real graph heights supported in any open annular subcollar. This gives four real rows for each of the finitely many low harmonics used below. Nothing in that rank assertion by itself solves the full problem.

Use the comparison of focus-edge.md §§2–3, with §5 of focus.md for this new reference field. Divide the actual pure-plane mixed total by the fixed gain while solving the homogeneous coefficient equations. The reference remains radial under the localized change (F17). Hence the same two local smallness conditions give initial smallness of both coefficients in an angular strip of fixed width, as small as prescribed after choosing the width. We use smooth graph displacements flat at the edge, small in a large fixed differentiability norm. All finite norms in the proof can be enlarged simultaneously. For definiteness take order 400 for graph data, and use only finitely many orders below it in the intermediate coefficient estimates.

Extend the strip argument of (C3) to weight $\beta=29/6$. In (C2) write the zeroth-order transverse operator as $V_0+tV_1+t^2V_2+\cdots$; these are real angular differential operators in $\ell$ of order at most two, with $V_0=k^2+1/4+\partial_\ell^2$. The term from $A$ is obtained by (J4)–(J5) at $p=\lambda=2/3$ with these operators acting on $A$ instead of scalars, and with the straight coordinates of (C2). More explicitly add to $t^\lambda A\phi_0$ the solution terms at relative orders $2,3,4$, with respective angular equations
$$
 \begin{split}
 L_{\lambda+2} a_2&=-V_0 A\phi_0,\qquad
 L_{\lambda+3} a_3=-V_1 A\phi_0,\\
 L_{\lambda+4} a_4&=-V_2 A\phi_0-V_0 a_2-2(\lambda+4)c\phi_3,
 \qquad L_p=\partial_\theta^2+p^2 .
 \end{split}
$$
Use the mixed endpoints. Choose $c(\ell)$ to make the last right side orthogonal to $\phi_3$, require $a_4\perp\phi_3$ and add $c\phi_3\log t$ to $a_4$ in the expansion. The term from $C$ is $t^2 C\phi_1-t^4(V_0 C)\phi_1/12$. The remaining free terms are $t^{10/3}D\phi_2+t^{14/3}E\phi_3$. To justify the weight increase, use (C3) first, subtract the particular terms just stated and apply the strip inverse at $29/6$ as in guide-primal.md. The remaining load from its old remainder has weight at least $7/2+2$, and all omitted potential products have weight at least five. The compact cutoff and the flat coefficient errors satisfy the same estimates as there. The new free coefficient is $E$. This proves the expansion with a $t^\beta H^2$ strip remainder. Difference estimates, holomorphy and an arbitrary fixed number up to 60 of azimuthal derivatives follow by the same proof, increasing the initial tangential energy differentiations to 100.

In particular the physical normal derivative on the graph, apart from terms linear locally in $A,D$ and their angular derivatives, is
$$
  q_{\rm reg}=c_1 C t(1+\gamma_1 t+\gamma_2 t^2)
        -\tfrac{c_1}{12}(V_0 C)t^3+c_3 E t^{11/3}+e,\qquad
        \|e\|_{L^2(dt/t,\ t\asymp r)}\le C' r^{23/6} .            \tag{F19}
$$
The constants $c_j=\phi_j'(\alpha)$ are real nonzero and $\gamma_i$ are the coefficients of the same smooth real metric factor as in (C4). The estimate holds also with 40 angular derivatives. The discarded local part of the pressure is bounded by
$$
                  C' t^{-1/3}(\|A\|_{C^4}+\|D\|_{C^4})
$$
by the explicit expansion, also with differentiated bounds at correspondingly increased regularity. As in (C4), cut off that part outside the collar. The lettering $e$ denotes only a remainder.

For the dual tests of orders $\nu=\lambda_0,\lambda_2$ use the singular mixed fields with normalization $t^{-\nu}\phi_j$ in the conjugated coordinates, character $e^{-in\ell}$, and without any added lower negative free coefficient. Green's identity gives (C6) for each output with $\lambda$ replaced by $\nu$. The negative $10/3$ test requires the non-energy lower corrections described in hm95-radial.md and the high-order companion calculation. No free negative $2/3$ term is included. In the Green flux a free $2/3$ power of the primal cannot produce a constant with the $-10/3$ branch, since their difference $8/3$ is not integral. The exact pairing, including the normalization, can also be checked by the reciprocal test identity of that companion. The use of test fields for these rows does not change the physical illumination.

## 3. High orders. Choice of four real profiles

Scale the output of order $\nu$ in Fourier row $n$ by
$$
                  w_\nu(n)=(1+|n|)^{-(\nu-\lambda_0)} .            \tag{F20}
$$
These factors never vanish and commute with all angular shifts. Take the two real components of each scaled output in the basis $(C_*,E_*)$. Denote the resulting four-component map by $\mathfrak B$.

The dual high-order estimate used here is as follows. With carrier removed, for $M=|m|$ large, $|n-m|\le M/2$, $j=|n|-M$ and $s=Mt\in[1,2]$, the scaled test pressure divided by $M^{\lambda_0+1}$ has the form
$$
     g_\nu(s)+M^{-1}g_{\nu,1}(s,j)
              +M^{-2}g_{\nu,2}(s,j)
                  +O\big(M^{-3}(1+|j|)^3\big).                    \tag{F21}
$$
The functions are real, polynomial in $j$ of degree at most the order, with $g_\nu$ a nonzero constant times $K_\nu(s)/s$. The estimates persist with the fixed angular derivatives needed for Fourier summation after carrier removal, under the small local pulls of (F17). This is the two-order extension of (H7). In particular the coefficient of $j^r$ at order $M^{-r}$ for $r=0,1,2$ is
$$
   \frac1{r!}\partial_z^r\left[z^{\lambda_0+1}g_\nu(zs)\right]_{z=1}.
$$
Indeed the weight $(1+|n|)^{-(\nu-\lambda_0)}$ differs from $|n|^{-(\nu-\lambda_0)}$ by real inverse-power corrections, and each such correction costs one order before expansion in $j/M$. This gives the same leading shift operator in the two rows. The real lower profile functions may differ.

Let $d_{\nu,l}=c_l/(2\sqrt2\,\nu)$ for $l=1,3$ with indices as in (F19). For a real profile $a$ compactly supported in $1<s<2$ define
$$
 \begin{split}
 L_{\nu,r}(a)&=d_{\nu,1}\int a(s)s
       \frac1{r!}\partial_z^r[z^{\lambda_0+1}g_\nu(zs)]_{z=1}\,ds ,
                  \qquad 0\le r\le2,\\
 B_\nu(a)&=d_{\nu,3}\int a(s)s^{11/3}g_\nu(s)\,ds .
 \end{split}                                                      \tag{F22}
$$
We need the following real moment facts. The four $L_{\nu,0},L_{\nu,1}$ are independent. The two $B_\nu$ are independent modulo all six $L_{\nu,r}$. Finally $a$ annihilating these six satisfies $\int a(s)s^3 g_\nu(s)\,ds=0$ for both orders. The last assertion follows by the modified Bessel ODE: the six moment functions span $K_\nu,\mathcal D K_\nu,\mathcal D^2 K_\nu$ for the two orders, with $\mathcal D=s\partial_s$, and $\mathcal D^2 K_\nu=(s^2+\nu^2)K_\nu$.

For independence we can compare at any $s>0$ by analyticity. The first two powers of $K_{10/3}$ are $s^{-10/3},s^{-4/3}$ with nonzero coefficients. They cannot be contributed by $K_{2/3}$ or its first derivative under $\mathcal D$. Thus a combination of $K_{10/3},\mathcal D K_{10/3}$ in the first four must have its two coefficients zero. The two remaining functions are independent by the ODE. To verify the initial powers, the nonzero leading coefficient is given by the positive decaying Bessel solution, and the recurrence for $s^{-\nu}\sum a_j s^{2j}$ is $4j(j-\nu)a_j=a_{j-1}$. For both nonintegral orders the two independent series at $\pm\nu$ converge by the recurrence, and the growing positive-power series alone cannot decay at infinity. This also gives the nonzero next coefficient when needed.

For the last two functionals compare at infinity. The functions $K_\nu(s)$ divided by $\sqrt{\pi/(2s)}e^{-s}$ have asymptotic expansions in integer inverse powers starting with $1+(4\nu^2-1)/(8s)$. The expansions and differentiated forms follow, for example, from $\int_0^\infty e^{-s\cosh t}\cosh(\nu t)\,dt$: put $\cosh t=1+y^2/2$, expand the even analytic factor $\cosh(\nu t)/\sqrt{1+y^2/4}$ at zero and use Gaussian integrals. Its tail and differentiated tails are exponentially small relative to the leading term by a fixed cutoff. This integral is the normalized decaying solution by the ODE from integration by parts. Consequently the six strong moment functions after the common factor have expansions in integer powers with highest possible power at most two. A nonzero combination of the last two, which are multiples of $s^{8/3}K_\nu$, instead starts at power $8/3$ or $5/3$, since the second coefficients differ. This proves all the moment assertions.

Choose the two strong columns $M^{1/3}a(Mt)$ by setting the vector $(L_{\nu,0}(a))_\nu$ to the two successive unit vectors. For the other two columns set
$$
        M^3\left[b(Mt)+M^{-1}b_1(Mt)+M^{-2}b_2(Mt)\right].          \tag{F23}
$$
Choose $b$ annihilating the six strong moments, with $(B_\nu(b))_\nu$ the desired real unit vector. The moment facts ensure existence on compactly supported smooth real functions since any missing finite row would give an identity of the displayed analytic functions. Here is the explicit rule for $b_1,b_2$.

Multiply (F21) by
$$
       d_{\nu,1}s(1+\gamma_1 s/M+\gamma_2 s^2/M^2)
                                    (1-s/(\sqrt2 M))
$$
and integrate against a profile $a$. Call the coefficients through order two
$$
       L_{\nu,0}(a),\quad L_{\nu,1}(a)j+P_\nu(a),\quad
            L_{\nu,2}(a)j^2+Q_\nu(a)j+R_\nu(a).
$$
All coefficients are real fixed linear functionals by (F21). Impose
$$
 \begin{split}
     L_{\nu,0}(b_1)&=-P_\nu(b),\qquad
     L_{\nu,1}(b_1)=-Q_\nu(b),\\
     L_{\nu,0}(b_2)&=-R_\nu(b)-P_\nu(b_1).
 \end{split}                                                      \tag{F24}
$$
The four independent first moments give these choices. The remaining pressure term involving $V_0 C$ in (F19) at relative order two is removed by $\int b s^3g_\nu=0$. This last cancellation is necessary for nonconstant current coefficients; it would not suffice to compute the radial derivative alone.

With the endpoint gradient factors, the $C$ term in (F23) would grow as $M^{8/3}$. Equations (F22)–(F24) remove all powers through its relative order two, including every output shift at those orders. The $E$ term gives the prescribed unit-vector column at order one. For the strong inputs the $C$ term gives the prescribed unit-vector column. On integration in $t$, after removing the characters, the remaining errors for both types are bounded by
$$
                C' M^{-1/6}(1+|j|)^3                             \tag{F25}
$$
in $C^6$ of azimuth. The strong term costs $O(M^{8/3-3}(1+|j|)^3)$ after cancellations, the weak term loses at most one relative inverse power, and (F19) gives $M^{11/3-23/6}=M^{-1/6}$ by Cauchy–Schwarz. The same arithmetic as in (C13) applies separately to the conjugate problem. Thus there are four independent limiting real columns at the reference. At nearby current parameters they represent multiplication by the slowly changing matrix with columns $C,E$ in the fixed basis in both output rows, plus the indicated errors. The phrase “slowly changing” here means only a uniformly small $C^6$ perturbation of their constant values.

## 4. Uniform inverse and closure of the infinite system

Use the strong and weak profiles of §3 for the high columns, character $e^{im\ell}$ at each signed input frequency. Use the exact four independent profiles from §2 for the low columns, inverting also the finite weights of (F20) on those rows. Denote this synthesis by $\mathscr S$. The same columns on sine and cosine preserve reality, and restricting to $J$-even inputs is permitted.

Here are details of summability off the main diagonal. Only local test estimates in the active collar are needed. After removing the carrier, a rough bound on the normal trace of either dual field on $t>c/(1+M)$ in the collar, through 24 angular derivatives in $L^2(dt\,d\ell)$, is
$$
                      C(1+|n|+M)^{12}.                            \tag{F26}
$$
For one verification use a fixed cutoff of the negative powers $-\nu$ and their corrections at relative orders two and three from (W2), with the frequency $n$ in the potential. Those corrections are angular functions with coefficients $O((1+|n|)^2)$, by the fixed inverses at these nonresonant orders. For $\nu=10/3$ the residual after weighting by $t$ lies in volume $L^2$ with norm $O((1+|n|)^4)$ since the first remaining order in the strip equation is $4-\nu>0$. The flat graph errors satisfy the same bound by their high vanishing order. Use the smaller singularity alone for $\nu=2/3$. The energy correction is controlled by that weighted residual using angular Poincaré and (F16). To differentiate after removing the carrier, apply (F17) in a larger chart also containing the singular cutoff, and cancel the scalar phase of the density. The same cutoff then has unchanged character. The error operators have bounded derivatives under this change, so differentiation through 24 orders costs a constant in this polynomial bound. More explicitly the shifted inhomogeneous term of the correction and the changed inverse have the same bounds on a small parameter disk, so Cauchy estimates give them on the smaller chart. Real shifts alone and repeated differentiation give the same estimate with 24 extra coefficient derivatives. On annuli $t\asymp r\ge c'/(1+M)$ the local scaled single-face gradient trace estimate of (C11) costs at most $C r^{-2}$ on these energy and weighted residual norms. The explicit singular pressure and its corresponding derivatives are bounded there by $C(1+|n|)^2 r^{-1-\nu}$. Summing the annuli gives (F26), including compact low supports with a fixed smaller $c$. This argument does not attach a finite-energy claim to the singular test itself.

For the regular part of (F19), (F26) and 24 integrations in $\ell$ give an entry bound
$$
             C(1+|n|+M)^{15}(1+|n-m|)^{-24}.
$$
When $|n-m|>M/2$ this suffices by row and column summation. When $|n-m|\le M/2$ use (F25) and six integrations to get a bound $C M^{-1/6}(1+|n-m|)^{-3}$ for the errors. In the leading multiplication terms omit the far-off-diagonal entries at the cost of the summable tail from six derivatives. Thus, for all sufficiently high columns, the regular matrix is close to the identity on $\ell^2$ uniformly on small complex shifts. The omitted low columns are continuous at the reference as full $\ell^2$ columns by the far-off-diagonal estimate. For their ordinary finite entries use the fixed singular cutoffs and the local solution and load comparison (F16). The output scaling is by row and has already been used in (F21). The leading degree $M^{8/3}$ must be canceled before passing to this operator estimate.

On the block through $N$, the terms of the primal pressure involving $A,D$ cost at most
$$
       C(1+N)^{18}\big(\|A\|_{C^4}+\|D\|_{C^4}\big)
$$
in operator norm, with conjugate partners included at complex shifts. This follows from (F26), the column bound $O((1+N)^3)$, the integrable pressure estimate after (F19), and summing the block. The $C^4$ norms on a strip of width $\sigma-b$ are at most $C b^{-9}|\mathfrak B|_\sigma$ for $0<b<1$ by (F20) and the Fourier proof of (C16). In particular the inverse weight costs at most $8/3$ derivatives even on the infinite sequence. We have proved the version of (C10) for $\mathfrak B,\mathscr S$ with error
$$
                      \tfrac14+C(1+N)^{18}b^{-9}|\mathfrak B|_\sigma .
$$
All bounds apply to the two real components of each order under (F17). The complexification, shift conjugacy and preservation of real even heights are exactly those of guide-control.md §4 and focus-edge.md §3. The $C^{400}$ control bound corresponding to (C14) now has exponent 405 by summing the scaled columns of (F23). At any other fixed order $p$ exponent $p+5$ suffices.

Choose the initial shift width and all comparison constants from the fixed radial data, then the large initial block, then the accuracy of the two local inputs as in focus-edge.md. Use the exact same correction as in guide-iteration.md §3 with $\mathfrak B,\mathscr S$ and $b=\ell_j$. If $r_j=|\mathfrak B_j|_{\sigma_j}\le e^{-N_j\ell_j}$, the displayed block error is below $1/2$. The shifted $C^{400}$ norm of the increment is bounded by $C(1+N_j)^{405}r_j$. The coefficient map has uniformly bounded second derivative in this local norm by the homogeneous collar estimates and (F16). Its row scaling is bounded on shifted $L^2$. Thus
$$
              r_{j+1}\le C(1+N_j)^{810} e^{-2N_j\ell_j}.
$$
This preserves the induction and gives summable changes in every smooth order by the proof of (C18). No choices of new balls, tubes, directions, incidents or gains occur as $j$ grows. At the limit, both scaled coefficient rows are identically zero, and so are the original rows since (F20) never vanishes. The other two coefficients stay close to the independent constant pair through the whole edge by the comparison and the summable displacements. All assertions survive undoing the scalar division. This proves (F18).

## 5. Exact physical check

After the two zeros, the expansion of the conjugated total through $\beta=29/6$ is
$$
       C(\ell)t^2\phi_1(\theta)
       -\frac{V_0 C(\ell)}{12}t^4\phi_1(\theta)
       +E(\ell)t^{14/3}\phi_3(\theta)+Y_{\rm rem}.                 \tag{F27}
$$
The first two terms are smooth polynomials in the transverse coordinates with smooth angular coefficients. The remainder has transverse derivatives of order $j\le4$ bounded by $O(t^{\beta-j})$ in each smaller collar with the requisite tangential derivatives. To see this, differentiate the strip equation on unit translates in $\log t$. Its right side after removal of (F27) has the weighted estimates for the explicit load terms with all fixed needed derivatives. The potential on the remainder uses two azimuthal derivatives already controlled in the strip norm. Tangential strip differences and recovery of the second angular derivative from the equation give the higher strip estimates, also at the flat mixed endpoints on separate patches. In the flat perturbation errors retain the small second-order coefficients on the left, using the same uniform local elliptic estimate on translated strips. Equivalently one can increase the number of the initial scaled annulus estimates, then apply the strip inverse to differentiated equations in $\log t$ and recover the transverse angle derivatives. The fixed smooth limit has all the required derivatives. Sobolev on unit strips gives the stated pointwise bounds. Thus all derivatives through order four extend continuously to the rim. On the visible ray $\phi_3(0)\ne0$ and $E(\ell)\ne0$. The $14/3$ power cannot be a Taylor coefficient of a $C^5$ trace. The positive smooth coordinate and conjugating factors preserve this obstruction. This proves the asserted failure for the actual own total by the same uniqueness argument as in focus-edge.md §4.

There is an additional geometric check. On the reference interior ray $\theta=\pi/4$ of the reflected parabolic face, $\phi_1=0$ but $\phi_3\ne0$. Flat changes of either physical graph do not change any of these displayed orders. Thus the trace on that reflected zero face would already have a nonzero leading term of order $14/3$ in this experiment. The condition of an entire second zero face is stronger than any fixed number of regularity checks at the rim. The other crossings created by the real connections would also have to be tested for a positive matching assertion. None is used to infer equality here.
