# A real buried-wall iteration eliminating every nonintegral reentrant exponent

## RH1. The result and its limits

Use RP1–RP2 of [flow-pole.md](flow-pole.md), with the same one-room circular geometry, $D=A\cap MA$, $Y$ the actual outgoing total of $D$, $N$ the normal pointing from the solid into the fluid, $u,v$ the transverse coordinates there, $\sigma=b\theta$ arclength and $u=B(v,\sigma)$ the wall of $A$. Keep the full exposed envelope $O$ fixed, including $B$ at $v>0$. We change only the buried graph at $v<0$, hence retain the same prescribed unit plane and the same true exterior pressure of $O$. The angular opening and the first indicial exponent of the exterior of $D$ are
$$
                            \alpha=3\pi/2,\qquad \nu=2/3 .
$$
Assume the indicated part of the five-jet from the problem,
$$
    B=B_3 v^3+B_4 v^4+B_5 v^5+O(v^6),\qquad
             B_3=1/(4b^2),\qquad B_5=1/(120b^2).                 \tag{RH.1}
$$
The specified $B_4=-\sqrt2/(192 b^3)$ is permitted. Only the two displayed numerical coefficients enter the first resonant defect.

Use the expansion of $\widetilde Y=\sqrt{\rho/b}\,Y$ in the wedge chart of RP2. Its free positive frequencies are $(2j+1)\nu$, $j\ge0$, by mirror evenness. At a resonance fix the forced polynomial in $\log r$ by setting the degree-zero logarithmic coefficient in the resonant sine equal to zero. Thus each such frequency has one unambiguous free angular coefficient. Write $a_\mu$ for the coefficient multiplying $r^\mu\sin(\mu\phi)$ at the **noninteger** frequencies
$$
           \mathcal M=\{(2j+1)\nu:j\ge0\}\setminus\mathbb N.
$$
In particular $a_\nu=a$ in RP2, $a_{10/3}=3C/10$. Keep the notation $G$ for the normalized quadratic coefficient, so the degree-two term is $G r^2\sin(2\phi)/2$. Put $\omega=[G,G']$ with the notation of RP1. Require
$$
     \min |G|>0,\qquad \omega\text{ has a nonempty set of zeros,
                          all simple}.                             \tag{RH.2}
$$
This is an open condition. It uses the **actual** field of the intersection, with no choice of a fitted phase or an incident superposition.

**Theorem.** There is a fixed finite threshold $m_0$ with the following properties.

* If $a_\mu=0$ for all $\mu\in\mathcal M$ through $m_0$, the buried graph can be changed by a smooth increment, flat at the rim and supported in any prescribed fixed rim collar, so that the new physical intersection field has $a_\mu=0$ for **all** $\mu\in\mathcal M$. The changes are sums of actual real smooth increments supported at positive distances from the rim, with summable costs in each ordinary $C^k$ norm. In any prescribed order allowed by the margins in RH7 their total size may be made arbitrarily small. The resulting physical materials retain legality, asymmetry and the fixed envelope.
* The initial equalities through $m_0$ can be replaced by sufficiently small norms $\|a_\mu\|_2$ through that same finite threshold under fixed geometric and sufficiently many finite regularity bounds with strict margins. For any prescribed finite motion order one can also increase $m_0$ before specifying these bounds. Small actual full pressure loss under the corresponding bounds gives these small norms, as shown in RH8.
* Conversely a true mirror match always requires all these equalities. They remove every nonintegral power, including its logarithmic terms, from the real edge expansion. This still leaves the integer logarithms and the actual open-face test. No smallness threshold for a specific finite anchor is verified here. In particular the theorem is **not** a construction of equal far fields.

The new point relative to RP is a diagonal control in scaled coefficients $s^\mu a_\mu$. Its third radial moment is a logarithmic coefficient six degrees above a singular adjoint branch. Its transport uses a different angular constant from the ordinary second moment. This avoids outgoing matrix hypotheses even for the first coefficient under (RH.1). The support cost of the three controls is bounded by a **fixed power** of $1/s$ independent of the number and order of the restored coefficients. The fixed power is needed for the infinite iteration in RH7. We give details, since a submersion argument for each finite list with unquantified constants would not suffice.

## RH2. Formal defect in the actual reentrant sector

We recall the finite expansion argument from RP2 and RP8. In the smooth wedge chart
$$
       u=X+B(V,\sigma),\quad v=V+B(X,\sigma),\quad
                    (X,V)=r(\sin\phi,-\cos\phi)
$$
the conjugated equation multiplied by $r^2$ has flat part $(r\partial_r)^2+\partial_\phi^2$ and the remaining terms have an $r^2$ factor with smooth scaled coefficients as in (RP.7). Thus shifts of exponents by the forced equations are positive integers at least two. With symmetric zero side data the frequencies of the angular Dirichlet problem are precisely $(2j+1)\nu$. Inverting on the angular complement and on the resonant polynomials as in RP8 gives finite expansions through any fixed nonexceptional weight. This applies also to singular starting terms of negative degree prescribed below, by constructing a finite formal sum with its side values zero in the flattened variables and then correcting by a finite energy solution. At each degree use the indicated convention on the free term. The exponents of any two free modes differ by an integer only if the difference is a multiple of four. This includes signed frequencies when using a negative branch first. Hence the first possible resonance after a signed frequency $p$ is $p+4$.

Use unflattened polar coordinates $\widehat r,\widehat\phi$ in $(u,v)$ in the same orientation and write
$$
          K=1/(4b^2)+\partial_\sigma^2,\qquad
          \mathcal L=1+K,\qquad
          t=(u+v)/\sqrt2=\widehat r(\sin\widehat\phi-\cos\widehat\phi)/\sqrt2.
$$
The equation is
$$
    \Delta_{u,v}\widetilde Y+
         \left(\mathcal L-\frac{2t}{b}K+\frac{3t^2}{b^2}K+\cdots\right)
                                      \widetilde Y=0.
$$
The dots are the Taylor terms of $1+(1+t/b)^{-2}K$. The first boundary angle is
$$
          \widehat\phi=-B_3\widehat r^2+B_4\widehat r^3
                                    -B_5\widehat r^4+O(\widehat r^5).
$$
Consider $p=2$ or $p=-\mu$, $\mu\in\mathcal M$, with starting term $\widehat r^p\sin(p\widehat\phi) f(\sigma)$. In particular $p\alpha$ is an odd multiple of $\pi$. At shift two the angular expression is
$$
   -\frac{\sin(p\widehat\phi)}{4(p+1)}\mathcal L f+
                              p B_3\cos((p+2)\widehat\phi)f .
$$
Indeed the Laplacian gives the negative constant potential times the leading term and the two displaced side traces are canceled. There is no shift one, and the shift three cannot affect the trace or the equation at shift four.

At shift four take a symmetric particular solution and compute the common side trace, including the trace of the lower orders. Terms with $\sin(p\widehat\phi)$ angular factor from the constant potential and the radial part of $t^2$ have particular solutions of zero trace by radial inversion. The two other contributions to the particular trace are
$$
   -\frac{p B_3}{4(p+3)}\mathcal L f,\qquad
          \left(\frac{1}{48(p+1)}-\frac{1}{16(p+3)}\right)
                                                  \frac3{b^2}K f.
$$
For the second term use $t^2/\widehat r^2=(1-\sin(2\widehat\phi))/2$ and the two cosines of frequencies $p-2,p+2$ in the product with $\sin(p\widehat\phi)$. Their denominators in the radial inversion are $12(p+1)$ and $4(p+3)$. The first term comes from the cosine of frequency $p+2$ at shift two. The two side displacements add
$$
                     -p B_5 f+\frac{p B_3}{4(p+1)}\mathcal L f .
$$
The total trace is therefore $\Delta_p f$, with
$$
      \Delta_p=p\left(-B_5+\frac{1}{8b^2(p+1)(p+3)}\right).        \tag{RH.3}
$$
Here the angular operator cancels because $B_3=1/(4b^2)$. None of the denominators vanishes. In particular $\Delta_2=0$, and $\Delta_{-\mu}\ne0$ at every noninteger frequency considered, since $(p+1)(p+3)=15$ only at $2,-6$.

To remove this trace use the logarithmic harmonic obtained by differentiating $\widehat r^\lambda\cos(\lambda(\widehat\phi-\alpha/2))$ at $\lambda=p+4$. Divide by the derivative of $\cos(\lambda\alpha/2)$ there to obtain unit trace at the two limiting sides after division by $\widehat r^\lambda$. Its log coefficient is $-2\sin((p+4)\widehat\phi)/\alpha$. Multiplying by $-\Delta_p f$ gives the required correction. The term at shift six proportional to $\log\widehat r$ is determined by the shift-two calculation applied to this new branch of degree $p+4$. Indeed there is no second resonance before shift eight, and the coefficient of one logarithm obeys the same equation at its top degree. There is no log at shift five. The normal derivative at shift two of the cosine trace correction is zero on the limiting rays. Evaluation at the moved ray and projection onto the normal give no relative order-two corrections for the leading sine, as in RP2. Also $\widehat r/r=1+O(r^4)$ on the wall. It follows for the normal derivative, normalized by the coefficient $p r^{p-1}$, that the three terms of relative degrees $0,2,6$ with logarithmic orders $0,0,1$ are
$$
          f,\qquad -\frac{\mathcal L f}{4(p+1)},\qquad
          -\beta_p\,\frac{\mathcal L f}{4(p+5)},\qquad
                     \beta_p=\frac{2(p+4)\Delta_p}{\alpha p}.      \tag{RH.4}
$$
The log term at relative degree four is $\beta_p f$. For $p=-\mu$ it is nonzero as a multiplier. These log coefficients are unaffected by adding free terms of degree $p+4$ and then solving for their particular terms. Such terms have no logarithms at their first two shifts. The identities also hold when moving back into the smooth wedge chart. Equivalently the calculation just performed uses the physical conormal along the graph parametrized by $r=-v$, which is what enters the control.

## RH3. Localized adjoint tests for a finite list

Fix any finite $m$ larger than $50$, writing $\mathcal M_m=\mathcal M\cap(0,m]$. Constants and numbers of angular derivatives may depend on this list. The distinction below is that powers of $1/s$ in the operation of the controls are independent of $m$.

At one step take the current geometry to have an **unchanged tube** $0<r<R$ relative to a fixed smooth reference for this list, with
$$
                       R=s^{2/3}/4,\qquad s\downarrow0 .
$$
The variations for this step are supported at $s<r<2s$. On the entire current chart assume the fixed low bounds specified below, including a bounded outgoing inverse, sufficiently many fixed angular derivatives in the chart and strict (RH.2). The unchanged tube permits arbitrarily high finite order expansions there using the reference bounds at the needed orders. Constants for such estimates may depend on that reference. This assumption on the tube will be satisfied at every step, including on one sequence of shrunk supports.

For $\mu\in\mathcal M_m$ and smooth complex $\psi$ form a singular outgoing test $W_{\mu,\psi}$ with leading conjugated term
$$
                          r^{-\mu}\sin(\mu\phi)\psi .
$$
The higher singular tests need not be locally integrable at the seam. We use them only on the open exterior, in boundary integrals away from the rim, and in Green's identity with a deleted edge tube. For any real smooth change $h$ inside the annulus the tests can be normalized to give
$$
         \mu\alpha\int_\Gamma\psi\, da_\mu[h]\,d\sigma
              =-2\int h(r,\sigma)\,q(r,\sigma)\,
                              q_{\mu,\psi}(r,\sigma)\,dr\,d\sigma ,
           \qquad q_{\mu,\psi}=\partial_N\widetilde W_{\mu,\psi}. \tag{RH.5}
$$
Here $q=\partial_N\widetilde Y$ as before. The shape derivative of the incident-plus-outgoing field is outgoing with zero incident and has boundary value minus the normal speed times $\partial_N Y$, as follows from the supported diffeomorphism and the Eulerian derivative in F5. The graph change and the conjugations cancel the area factors as in (RP.19).

To prove the normalization, start with the formal negative branch of RH2, leading angular factor $-\sin(p\phi)\psi$, $p=-\mu$. Include every forced term through a fixed large **positive** nonexceptional weight above $60$ and below $62$. Set all free coefficients after the leading term equal to zero for now. Cut off smoothly in $R/2<r<3R/4$ and solve away its residual by an outgoing finite energy correction with zero wall values. All terms in the formal construction have zero side values in the flattened chart. The uncut residual is an ordinary square integrable function through the rim by the chosen order. The cutoff transition creates a forcing of $L^2$ norm at most $C_m R^{-\mu-1}\|\psi\|_{C^{d_m}}$ with some finite $d_m$, since the volume there is $O(R^2)$ and every later term gains a positive power over the leading degree, absorbing all log factors. In the dual energy norm this costs only $C_m R^{-\mu}\|\psi\|_{C^{d_m}}$ by angular Poincaré in $\phi$ at radius comparable to $R$ for tests zero on the sides. Thus the outgoing correction has local energy at most that latter bound on a fixed large ball. The correction can be chosen mirror even by symmetry and uniqueness.

Apply Green's identity outside $r=\epsilon$ to the Eulerian derivative and this outgoing test. The outer pairing vanishes. The remaining radial Wronskian has a finite expansion through degree zero with possible logarithms, with remainder tending to zero for each fixed $s$. It equals the fixed boundary integral for every sufficiently small $\epsilon$. Therefore any negative-degree terms and all nonconstant log terms at degree zero cancel in that integrated expansion. Its constant term from $da_\mu$ is $\mu\alpha\int\psi\, da_\mu$, since the two leading exponents are $\mu,-\mu$ and $2\mu\int_0^\alpha\sin^2(\mu\phi)\,d\phi=\mu\alpha$. The sign is that of (F5), with $N$ pointing into the fluid. All other contributions at degree zero come from $da_{\mu'}$ with $\mu'<\mu$ and $\mu-\mu'$ a positive integer, hence a multiple of four. Indeed the coefficient shifts in the equation, the chart and the Wronskian are integers and all regular modes of the adjoint correction have strictly positive exponent. No integer coefficient of the derivative field can enter this constant term because $\mu$ is noninteger. The remaining contributions are finite angular differential pairings determined by the fixed reference jets. Integrate by parts on the circle to place derivatives on $\psi$ and use already normalized lower tests to subtract them. Increasing $\mu$ through the list gives (RH.5). This only adds branches starting at relative degrees $4,8,\ldots$ and their continuations, with fixed smooth angular differential coefficients. None alters the log term at shift four or six or the ordinary first two shifts in (RH.4). The bounds on the correction still cost $C_m R^{-\mu}$ with finitely more derivatives of $\psi$.

We specify the resulting estimates on the working annulus. In
$$
                        \frac{r^{\mu+1}}{\mu} q_{\mu,\psi}
$$
the formal terms are integer shifts of the leading branch, starting at $0,2,3,4,\ldots$, with coefficients linear differential expressions in $\psi$. The shifts $0,2$ and the shifts $4,6$ of logarithmic order one are precisely
$$
     \psi,\quad -\mathcal L\psi/(4(p+1)),\quad
                  \beta_p\psi,\quad -\beta_p\mathcal L\psi/(4(p+5)).
                                                                    \tag{RH.6}
$$
There is no earlier logarithm. The sign change between the leading $\sin(\mu\phi)$ and $\sin(p\phi)$ cancels in the normalization by $\mu$. Keep the integer shifts through $10$ in this formal part. All further terms of the formal sum, including the finite normal and coordinate Taylor remainders, contribute $O_m(s^{10+1/2}\|\psi\|_{C^{d_m}})$ after the normalization. The coefficient functions here and below can be bounded by increasing $d_m$ a fixed finite amount for this list.

The energy correction contributes regular powers of the form
$$
        r^{\mu+\lambda}\sum_j c_{\mu,\lambda,j}(\sigma)
                                          (\log(r/R))^j ,
       \qquad
       \|c_{\mu,\lambda,j}\|_\infty
                   \le C_m R^{-\mu-\lambda}\|\psi\|_{C^{d_m}},     \tag{RH.7}
$$
where $\lambda$ ranges over positive free frequencies and their forced shifts through a fixed nonexceptional weight $P$ between $40$ and $42$. The unnormalized field degree here is $\lambda$. The normal derivative lowers it by one and the display includes the normalizing power. The error after (RH.7) is at most
$$
                        C_m (s/R)^{\mu+P}\|\psi\|_{C^{d_m}} .
$$
To verify these estimates, angular differentiation of the pulled inverse by the cutoff angular flow in RP2 gives the same energy estimate $C_m R^{-\mu}\|\psi\|_{C^{d_m}}$ through the fixed number of angular derivatives for expansion to weight $P$. The $R$ cutoff has zero angular derivative. The differentiated source estimates therefore lose no power of $R$. In the inner tube put $r=R t$. The cylinder proof of RP2 starts on the fixed subinterval $0<t<1/3$ with uniform coefficients since the chart is the fixed smooth one there. The cylinder energy in the transverse variables has no scale factor, and longitudinal terms in (RP.7) have the additional $R^2$ factor. The uncut residual has larger positive weight than required after multiplication by $r^2$ and is controlled by the same bound. The finite expansion to $P$ in $t$ now gives (RH.7) with its stated error by the strip estimates and the normal formula. Every fixed derivative of the chart used **outside** the unchanged tube for these correction estimates is among a fixed number of angular derivatives of the first-order variational coefficients, independent of $m$. Dependence on $m$ in the derivatives of the formal singular source uses only the smooth reference inside the unchanged tube. In particular a single finite low bound on the evolving geometry suffices here for all $m$.

The regular modes in (RH.7) have no logs before shift four from their own starting frequencies. At exponent $\lambda=16/3$ there is no such regular log. Indeed a shift of four or more there would require a positive free exponent at most $4/3$ differing from $16/3$ by an integer. The only such small frequency is $2/3$, whose difference is not an integer. The same absence holds at $8/3$ and $4/3$. These observations will be used only with the leading integral part of $q$ and its integer shifts.

## RH4. Scaled moments and the diagonal angular inverse

Let
$$
        \mathbf a_s=(s^\mu a_\mu)_{\mu\in\mathcal M_m},
                          \qquad e=\|\mathbf a_s\|_2
$$
using the sum of component norms. We will work when $e\le s^L$ with a sufficiently large $L$ independent of $m$. Fix $L\ge50$ for now. On $s<r<2s$ the true conormal has an expansion
$$
             q/r=G-r^2\mathcal L G/12+
                      \sum_{j=3}^{10} r^j P_j(\log r,\sigma)
                                      +O(s^{10+1/2}).             \tag{RH.8}
$$
The coefficients are bounded by fixed low estimates independent of $s$. There is no logarithm through shift six since $\Delta_2=0$ and the next possible resonance from an integral free frequency is at degree ten. To check (RH.8), take the regular expansion of $Y$ through a nonexceptional weight above $13$ and below $14$. This only uses finitely many fixed bounds in the entire smooth chart by RP2. The terms generated by each nonintegral free coefficient $\lambda<14$ have coefficients bounded by a fixed finite number of angular derivatives of $a_\lambda$. But $\|a_\lambda\|_2\le s^{L-\lambda}$. By interpolation with sufficiently high fixed bounds at these finitely many angular orders we obtain a bound $C s^{(L-\lambda)/2}$ through the required orders. Even after multiplication by $r^{\lambda-2}$ and fixed log powers this is absorbed in the remainder of (RH.8). The shift-two coefficient is (RP.3) for the quadratic term. Thus the claim holds on the annulus with no assumption of a general smooth continuation of $Y$ across the buried wall.

Substitute (RH.6)–(RH.8) into the differential (RH.5). In the variable $r=s z$, $1<z<2$, the scaled differential paired with $\psi$ is
$$
     s^\mu\!\int_\Gamma\psi\,da_\mu[h]
        =-\frac2\alpha s\int z^{-\mu} h(sz,\sigma)\,
                   \frac{q}{r}\frac{r^{\mu+1}q_{\mu,\psi}}{\mu}
                                                    \,dz\,d\sigma. \tag{RH.9}
$$
In the product including $z^{-\mu}$ keep all powers from the displayed finite sums, in the form $z^d(\log(sz))^l$. In (RH.7) replace $\log(r/R)$ by $\log(sz)-\log R$ in doing so. Use the union of this finite list over **all** rows $\mu\in\mathcal M_m$, filling in every smaller log order down to zero at a retained exponent. For each $\lambda\in\mathcal M_m$ include the distinguished pairs of power and log order given by
$$
                  (-\lambda,0),\quad (2-\lambda,0),
                                      \quad (6-\lambda,1).         \tag{RH.10}
$$
These are distinct as pairs. In particular the overlap of $6-\lambda$ with $2-(\lambda-4)$ is separated by log order. For $i=0,2,6$ let $H_{\lambda i,s}(z)$ be a real smooth interior profile on $(1,2)$ whose integral against the indicated pair in (RH.10) is one and against all the other pairs in the union is zero. The list of fixed powers and powers of $\log z$ is linearly independent by the elementary exponential polynomial identity. Invert its Gram matrix against a fixed interior bump and then the triangular change $\log z\mapsto\log z+\log s$. Thus the profiles can be chosen as finite sums of fixed smooth compactly supported functions with coefficients polynomial in $\log s$, depending on $m$. For every fixed $k$ their $C^k$ norms are $O_{m,k}((1+|\log s|)^{C_m})$.

For real triples $h_\lambda=(h_{\lambda 0},h_{\lambda 2},h_{\lambda 6})$ on the circle write $\mathbf h=(h_\lambda)_\lambda$ and use the real graph increment
$$
          (\mathcal H_s\mathbf h)(r,\sigma)=
             -\frac\alpha2\sum_{\lambda,i}
                   s^{-1-i}H_{\lambda i,s}(r/s)\,h_{\lambda i}(\sigma).
                                                                    \tag{RH.11}
$$
In particular, without increasing the exponent with $m$,
$$
       \|\partial_r^k\partial_\sigma^j\mathcal H_s\mathbf h\|_\infty
                          \le C_{m,k}s^{-8-k}\|\mathbf h\|_{C^j} . \tag{RH.12}
$$
The extra inverse power absorbs fixed logarithms. Angular norms hereafter are taken on the whole circle.

Let $T_s\mathbf h=d\mathbf a_s[\mathcal H_s\mathbf h]$. There is a diagonal operator $T$ with row
$$
 \begin{split}
     T_\mu h_\mu&=G h_{\mu0}+D_{p}h_{\mu2}
                                 +\beta_p D_{p+4}h_{\mu6},
                        \qquad p=-\mu,\\
     D_p f&=-\tfrac1{12}(\mathcal L G)f
                                    -\frac{\mathcal L(G f)}{4(p+1)}
 \end{split}                                                       \tag{RH.13}
$$
such that for every smooth test list $\boldsymbol\psi$,
$$
     |\langle\boldsymbol\psi,(T_s-T)\mathbf h\rangle|
                \le C_m s\,\|\boldsymbol\psi\|_{C^{d_m}}
                                         \|\mathbf h\|_\infty .    \tag{RH.14}
$$
The pairing is bilinear. We check every source of terms in this estimate.

* In the formal part of the adjoint derivative all shifts from $-\mu$ are integers. A retained selected power $i-\lambda$ there therefore requires $\mu-\lambda$ a multiple of four. Its scaling from (RH.9)–(RH.11) is $s^{\mu-\lambda}$. When $\mu>\lambda$ this gains at least four powers, with coefficients bounded for the list. When $\mu<\lambda$ the only possible nonnegative shift is $i=6$, $\lambda-\mu=4$, giving shift two. It has no log and is killed by the selected log profile. On the diagonal at $i=6$ the coefficient of log order one consists of the shift-six log in (RH.6) times $G$ and the shift-four log times $-\mathcal L G/12$. The absence of any additional log at those orders in (RH.8) is essential. Together with the ordinary shifts zero and two, and angular transpose of $\mathcal L$, this gives exactly (RH.13).
* The regular correction (RH.7) times a term of (RH.8) has exponent $\lambda'+j$ after multiplication by $z^{-\mu}$, with $\lambda'$ a positive regular exponent and $j$ a nonnegative integer shift from (RH.8). The only positive ordinary power in (RH.10) is $4/3$. It cannot occur, since the regular frequencies begin at $2/3,2,10/3,\ldots$ with forced shifts integer and at least two, and no shift by $2/3$ is possible. The positive log powers in (RH.10) are $16/3,8/3,4/3$. None can have a log here. The first possible regular log starts at $2/3+4$ and its difference from $16/3$ is $2/3$, which no integer shift realizes. From a larger regular starting frequency the first log would have degree at least six. There is also no log from the ordinary field in (RH.8) at these shifts. All regular contributions therefore vanish in the selected pairings. This cancellation holds irrespective of the possibly large regular coefficients of the dual solution.
* On the annulus each normalized sum in (RH.7) is bounded by $C_m\|\psi\|_{C^{d_m}}$ by $s/R=4s^{1/3}$, with error at most $C_m s^{13}\|\psi\|_{C^{d_m}}$. The product with the other remainders thus costs at most $C_m s^{10+1/2}\|\psi\|_{C^{d_m}}$ before the control factors in (RH.9). Those factors cost at most $C_m s^{-7}\|\mathbf h\|_\infty$ by (RH.12) and the measure factor $s$. This proves (RH.14).

We next solve every row in (RH.13) simultaneously by a real smooth linear choice $\mathbf h=R_0\mathbf F$ for any prescribed smooth complex list $\mathbf F$. One has
$$
             [G,D_p f]=-\frac{1}{2(p+1)}
                      \left(\omega f'+\frac{p+4}{6}\omega'f\right).
                                                                    \tag{RH.15}
$$
The constants $(p+4)/6$ and $(p+8)/6$ differ. Since $\beta_p\ne0$, a constant invertible real change of $h_{\mu2},h_{\mu6}$ reduces the bracket equation with target $f=[G,F_\mu]$ to
$$
                              \omega U'+\omega' V=f .
$$
Here is a smooth linear solution on the circle. Take a fixed cutoff $\chi$ equal to one near every zero of $\omega$ and supported where $|\omega'|$ is bounded below, using smaller neighborhoods if necessary under the open margins. Put $U'=(1-\chi) f/\omega$ first. Subtract a fixed smooth bump of integral one supported where $|\omega'|$ is bounded below, times the integral of this first proposal, to give $U'$ mean zero. Integrate from a fixed origin. The difference $f-\omega U'$ is supported where $|\omega'|$ is bounded below and division there gives $V$. This uses exactly the nonempty simple-zero hypothesis. Undo the constant matrix, and choose $h_{\mu0}$ by dividing the remaining parallel scalar product by $|G|^2$. These formulas give (RP.14)–(RP.15) in the angular orders with a fixed finite loss, directly by differentiation, the fixed denominator margins, and the interpolation for compositions in RP4. In particular $\|T\mathbf h\|_2\le C_m\|\mathbf h\|_{C^2}$. There is no assumption about constant-rank finite truncations of a general pressure map.

## RH5. Angular estimates with changing transverse resolution

We record the estimates on the full derivative used to turn the radial moments into true finite moves. For this fixed list, all powers denoted by $d_m$ may be increased by a fixed finite amount depending on the list. In contrast the fixed radial order $j_0$ in the angular norms $X_k$ of RP2 and the power $D_*$ below are independent of the list. The reference is smooth. Prior changes $w$ are zero throughout $r<R$ on the rays and the same angular chart is used there. Suppose
$$
                  X_j(w)\le A_j Z^j,\qquad Z\ge1 .
$$
We will use only $Z\ge N^{2/3}$, where $N$ is now the angular cutoff frequency, with $s=N^{-B_0}$ for a large fixed exponent $B_0$ that can depend on the list. The fixed low chart bounds throughout this proof are through a sufficiently high $k_*$, independent of the list. They include the fixed radial and angular orders for RP2 at $G$, (RH.7) through $P$, (RH.8) and the subsequent estimates using **absolute** low bounds. Bounds of order depending on $m$ for the formal singular jets in RH3 concern the fixed reference. Take $j_0$ large enough for the growing angular estimates of $G$ from (RP.4), and $k_*\ge j_0$.

For fixed $k$ we have
$$
 \begin{split}
       \|\mathbf a_s\|_{C^k}&\le C_{m,k}s^{-1}Z^{k+d_m},\\
       \|T_s\mathbf h\|_{C^k}&\le C_{m,k}s^{-D_*} L' Z^{k+d_m}
             \quad\text{if }\|\mathbf h\|_{C^j}\le L'A'_j Z^j .
 \end{split}                                                       \tag{RH.16}
$$
Here the norm of $\mathbf a_s$ refers to its angular functions, including the weights $s^\mu$. For triples with angular frequencies $\le N$ and the small amplitudes specified below the second derivative on the segment satisfies
$$
    \left\|d^2\mathbf a_s[\mathcal H_s\mathbf h,\mathcal H_s\mathbf h]
                                                   \right\|_2
                          \le C_m s^{-D_*}\|\mathbf h\|_\infty^2 . \tag{RH.17}
$$
One can take $D_*=2j_0+30$ after choosing $B_0$ sufficiently large depending on the list. The constants may depend on the reference, the fixed chart margins and the finitely many bounds used at the indicated orders.

Here is the verification. The angular energy proof of RP2, before extracting coefficients, applies to the current pulled exterior fields. It uses the first derivatives of the domain change and their angular derivatives. Thus through angular order $j$ it costs at most $C_{m,j}Z^{j+d}$ for the field, with fixed extra $d$, and the same times $s^{-8-j_0}L'$ up to fixed extra angular orders for one variation, by (RH.12). For a second derivative at a fixed finite number of angular orders one can use the same pullback directly. The domain coefficient derivatives through angular order $j$ involve at most that order plus a fixed number of extra angular derivatives of $w$ and the directions. At a point of the segment, $\mathcal H_s\mathbf h$ with frequencies $\le N$ satisfies
$$
              X_j(\mathcal H_s\mathbf h)
                 \le C_{m,j}s^{-8-j_0}N^{j+1}\|\mathbf h\|_\infty .
$$
Thus if $\|\mathbf h\|_\infty\le s^\Lambda$ with $\Lambda>j_0+10$ and the fixed low orders small, one may use $Z=N$ throughout the segment for the high angular estimates so long as $Z=N^{2/3}$ was allowed at its start. The extra factor per direction is at most $s^{-8-j_0} N^{d}$ for a fixed $d$ in the angular estimate apart from the factor $N^j$ for total angular order $j$. This follows also by the product interpolation in RP2 with up to two direction factors. These estimates use the ordinary energy inverse and its first two derivatives. No negative singular test is needed for (RH.16)–(RH.17).

On the inner tube $r<s/2$ all these fields and their variations solve the same homogeneous equation with the original reference coefficients and zero Dirichlet sides. Extract the expansion in variables $r/s,\phi,\sigma$ as in RH3, now up to a weight above $m$. The finite number of extra angular orders can depend on $m$. The number of transverse orders needed **in this tube** can likewise depend on $m$, since the physical geometry is exactly the fixed reference there. Uniform starting strip estimates follow from the angular energy bounds just proved, using a slightly enlarged inner tube. For the conversion of the extracted coefficients to $s^\mu a_\mu$, observe that all logarithmic polynomials at a degree transform by $\log r=\log(r/s)+\log s$. The constant coefficients thus transform with at most a fixed polynomial in $\log s$ for the list. The other normalization factors are the fixed powers $s^\mu$ already included in $\mathbf a_s$. The same is true at both shape derivatives since the reference coordinates coincide on that tube throughout the motion. Absorb the logarithms by one inverse power of $s$. This proves (RH.16). For (RH.17) the cost before absorbing the angular powers is at most $C_m s^{-1-2(8+j_0)}N^{d_m}\|\mathbf h\|_\infty^2$ from the two directions and the fixed extraction orders. Take $B_0>d_m$ to absorb the last angular power. This proves (RH.17) with the claimed common $D_*$. The use of the unchanged inner tube in this argument is essential. Bounding the current unscaled transverse derivatives through order $m$ on the full moving chart would not give this common power.

We only need a strong version of (RH.14) on frequency-limited triples. For such a triple use (RH.16) at $Z=N$ with $L'=C N\|\mathbf h\|_\infty$ by the elementary Fourier bound, and the same type of estimate for (RH.13). At any fixed large $K$ the $H^K$ norm of the difference is at most $C_{m,K}s^{-D_*}N^{K+d_m+1}\|\mathbf h\|_\infty$. Its $H^{-d_m-1}$ bound is $C_m s\|\mathbf h\|_\infty$ by (RH.14) with $d_m$ large enough. Choose $K$ so the high norm interpolation exponent $(d_m+1)/(K+d_m+1)$ is less than $1/(2(D_*+2))$, then choose $B_0>K+d_m+1$. Interpolation yields
$$
                  \|(T_s-T)\mathbf h\|_2
                       \le C_m s^{1/2}\|\mathbf h\|_\infty .       \tag{RH.18}
$$
All growth assumptions here are through fixed finite orders for each list. In particular the choice of $K$ for this step only increases the required **angular** bounds of type $X_j(w)\le A_j Z^j$ and the finite reference bounds. It places no additional fixed low-order requirements on the evolving geometry.

## RH6. Solving the weighted equations on the same physical geometry

We detail the iteration, adapting the angular selection of RP6–RP7 to the weighted output. Increase $B_0$ further if required for the fixed low estimates below. Use
$$
      N_{j+1}=N_j^{3/2},\qquad s_j=N_j^{-B_0},\qquad
               R_j=s_j^{2/3}/4,\qquad j\ge0.
$$
At stage $j$ all previous increments are supported at $r\ge s_{j-1}=4R_j$ if $j>0$. Thus the unchanged tube in RH3 and RH5 is available. Initially the reference is the actual starting geometry for this list. The scales can be made small enough to fit any prescribed fixed collar.

Fix a power $\Lambda>2k_*+j_0+30$. Set $p_*=D_*+6$. Take $L$ so large that
$$
          L>\max(50,\Lambda+3,2p_*+4).                            \tag{RH.19}
$$
These choices are independent of $m$. At stage $j$ with current graph $w$, write $s=s_j$, $N=N_j$ and let $e=\|\mathbf a_s(w)\|_2$. Over real angular polynomial triples with frequencies $\le N$ and $\|\mathbf h\|_\infty\le s^\Lambda$, select a minimizer of
$$
           \|\mathbf a_s(w+\mathcal H_s\mathbf h)\|_2
                                             +\|\mathbf h\|_\infty^2.
                                                                    \tag{RH.20}
$$
This is a compact finite-dimensional selection using the actual new physical fields. It employs the full list of angular functions. Every trial is geometrically safe for $N_0$ sufficiently large. Indeed (RH.12) bounds the trial ordinary $C^k$ cost by
$$
                C_{m,k}s^{-8-k}N^{k+1}\|\mathbf h\|_\infty
                         \le C_{m,k}s^{-9-2k}\|\mathbf h\|_\infty. \tag{RH.21}
$$
Thus through $k_*$ the sum of the bounds is small by the choice of $\Lambda$ and large $N_0$. This preserves all required low-order and test margins, including (RH.2), by the finite-order continuity of the regular coefficients from RP2. Also the angular bound
$$
                         X_k(w)\le A_k N^{2k/3}                    \tag{RH.22}
$$
holds for every fixed $k$. Indeed the previous increments cost at most $C_{m,k}s_i^{-8-j_0}N_i^{k+1}s_i^\Lambda$ in this norm. Factor out $N_{j-1}^k=N^{2k/3}$ and sum the remaining fixed positive power of $s_i$. This gives (RH.22) without any gain estimates. Bounds on the fixed reference in higher orders are allowed to depend on the order. For a fixed finite verification only finitely many such bounds are used.

We prove that whenever $e\le s^L$, the value at the same minimizer of (RH.20) satisfies, for every fixed $P'>0$,
$$
                 \|\mathbf a_s(w+\mathcal H_s\mathbf h)\|_2
                         +\|\mathbf h\|_\infty^2
                           \le C_{m,P'}(s^{-p_*}e^2+s^{P'}).       \tag{RH.23}
$$
The threshold on $N$ for this estimate can depend on $P'$. The choice rule for the physical increments does not.

Use the argument for (RP.24)–(RP.27) with the following precise substitutions. Start with residual $\mathbf F=-\mathbf a_s(w)$ having bounds $\|\mathbf F\|_{C^k}\le C_{m,k} N^{2k/3+P_1}$ for a finite excess $P_1$ independent of $k$, by (RH.16), (RH.22). For a residual with such bounds at angular exponent $\beta<1$ instead of $2/3$, $2/3\le\beta$, choose the trial
$$
                   \mathbf h_{\mathbf F}
                                =\Pi_{\le N^{\beta'}}R_0\mathbf F ,
                                \qquad \beta<\beta'<1 .
$$
The inverse in RH4 preserves bounds of exponent $\beta$ up to a fixed increase in the excess by (RP.15) and the corresponding bounds on $G$. Its discarded Fourier tail therefore costs less than any fixed inverse power of $N$ in every fixed low norm by the estimate in RP6. For any fixed $P''$ one gets
$$
     \|\mathbf h_{\mathbf F}\|_\infty
                    \le C_m N^{q_*}\|\mathbf F\|_2+C_{m,P''}s^{P''},
     \qquad
     \|\mathbf F-T\mathbf h_{\mathbf F}\|_2\le C_{m,P''}s^{P''}.    \tag{RH.24}
$$
The first inequality follows from (RP.24) in the fixed input orders of the low inverse bound (RP.14), the second from the $C^2$ bound in RH4. The fixed $q_*$ need only cover the low differential orders. One may increase $B_0$ after these orders are fixed, so $N^{q_*}\le s^{-1/8}$. No exponent of $s$ in (RH.19) has to increase. By (RH.18),
$$
         \|\mathbf F-T_s\mathbf h_{\mathbf F}\|_2
                 \le s^{1/4}\|\mathbf F\|_2+C'_{m,P''}s^{P''}
$$
for large $N$. The resulting residual has bounds at exponent $\beta'$ with fixed finite excess by (RH.16) and the polynomial frequency bound on the trial. The power $s^{-D_*}=N^{B_0 D_*}$ adds only a fixed angular excess, irrespective of the derivative order.

For fixed $P''$ perform more than $4(P''+1)$ such linear corrections with strictly increasing exponents starting at $2/3$ and ending below one. As in RP6 these are on the **same** geometry, scale and differential, implementing no intermediate graph changes. The sum $\mathbf h^*$ has frequencies at most $N$ and
$$
 \begin{split}
          \|\mathbf a_s+T_s\mathbf h^*\|_2&\le C_{m,P''}s^{P''},\\
          \|\mathbf h^*\|_\infty&\le C_{m,P''}s^{-1/8}(e+s^{P''}).
 \end{split}
$$
Take $P''$ large compared with $P',L,D_*$. The trial thus satisfies the amplitude constraint by (RH.19). Taylor's formula and (RH.17) bound its nonlinear remainder by $C_m s^{-D_*}\|\mathbf h^*\|_\infty^2$. This proves (RH.23) for the trial and hence the actual minimizer. For each fixed $P'$ the preceding proof uses only a finite sequence of Fourier tail estimates, hence only finite orders of (RH.22), (RH.16) and the reference data.

Assume first that $e_0=\|\mathbf a_{s_0}\|_2\le s_0^L$. Fix a single $P'>2L+4$ for the initial induction. After the true move the new weights only decrease, since all $\mu$ are positive and $s_{j+1}<s_j$. Thus at each step started with $e_j\le s_j^L$,
$$
        e_{j+1}+\|\mathbf h_j\|_\infty^2
           \le C_{m,P'}(s_j^{2L-p_*}+s_j^{P'})
                                 \le s_j^{3L/2}=s_{j+1}^L
$$
for sufficiently small $s_0$ by (RH.19). This verifies the continued applicability through the whole run with only finitely many prescribed bounds. For later estimates (RH.23) holds for every fixed $P'$ on the same run at all sufficiently late indices. Consequently if $e_j=O(s_j^q)$ for some $q\ge L$, take $P'>2q$ and obtain
$$
             e_{j+1}=O\left(s_{j+1}^{(2q-p_*)/(3/2)}\right),
               \qquad \|\mathbf h_j\|_\infty=O(s_j^{q-p_*/2}) .
$$
The exponents increase without bound. This proves rapid decay of the selected amplitudes, and by (RH.21) every fixed ordinary motion cost is summable. Importantly $e_j$ decays faster than $s_j^m$, so **each unweighted** $a_\mu$ in the list tends to zero. The limit chart is smooth with flat increment at the rim. Each unweighted coefficient depends continuously there by the finite expansion argument at its own fixed order, so each is exactly zero. The conclusion does not use convergence of the weighted outputs alone.

For later use the initial induction also gives for each integer $k$ with positive displayed exponent
$$
     \sum_j \|\mathcal H_{s_j}\mathbf h_j\|_{C^k}
                      \le C_{m,L,k} s_0^{L-p_*/2-9-2k} .          \tag{RH.25}
$$
This follows from (RH.23) at the one initial $P'$ and (RH.21). The constants can depend on the fixed reference and the list. The exact restoration through $m$ has no restriction on orders in its absolute summability claim.

## RH7. Passing to the entire noninteger list

Choose once a base value $L_0$ satisfying (RH.19), large enough that (RH.25) through $k_*$ has positive exponent at $L_0$. Choose $m_0\in\mathcal M$ so large that $m_0>2L_0+50$. This is a finite threshold and the fixed number $k_*$ and exponents in (RH.19) are independent of it. If a motion budget is prescribed through an additional finite order $k_{\rm init}$, first take $L_0$ large enough for the same positive exponent through that order as well. For a given threshold this budget assertion applies to any such order with $L_0-p_*/2-9-2k_{\rm init}>0$.

If the starting finite list through $m_0$ is only small, use RH6 first at $m=m_0$, $L=L_0$. Choose $s_0$ sufficiently small for the required estimates and any initial budget through the indicated finite orders, then require
$$
                    \sum_{\mu\le m_0,\ \mu\in\mathcal M}
                               \|a_\mu\|_2\le s_0^{L_0}.
$$
This implies the weighted smallness. The constants determining this finite threshold can be chosen under the fixed low bounds, strict test margins and the finite **reference** bounds used for the initial induction in RH6. The subsequent rapid decay for that run uses the higher bounds on the smooth reference only after the induction has closed. If the starting finite list is already zero, this first step is omitted.

Proceed through $\mathcal M$ in increasing order past $m_0$. At the start of the list ending at $m$ take as reference the actual smooth limit from the preceding list. Every lower noninteger coefficient is **exactly zero**, so for this reference
$$
                           e_0=s_0^m\|a_m\|_2 .
$$
Now take $L=m/2$. For every sufficiently small $s_0$ the initial bound $e_0\le s_0^L$ holds automatically, even if the new coefficient is large. Choose the support exponent $B_0$ and all finite-order constants for this particular list at this reference as above. At each list take $s_0$ sufficiently small to meet all of its estimates and additionally to fit in the given collar and to spend at most $\epsilon 2^{-n}$ through order
$$
                    k_n=\left\lfloor
                          (L-p_*/2-10)/2\right\rfloor ,
$$
where $n=1,2,\ldots$ counts lists past $m_0$. This is possible by (RH.25). These orders include the initial low orders after increasing $m_0$ as stated and tend to infinity. Take $\epsilon$ small enough for the geometry and test margins with the initial correction included. There is no uniformity claim across the references. The choice is made at each one, using its own smooth geometry. The strict low tests persist by continuity from the original chart under the total low-order budget. At the end of each list RH6 gives the simultaneous vanishing through its terminal frequency, including every previously restored coefficient.

Every fixed $C^k$ cost sums over all these lists. There are finitely many earlier lists with $k_n<k$, each with summable $C^k$ cost by RH6, and all later lists satisfy the displayed summable budgets. Thus the sequence of successive exact list limits converges smoothly. This is a nested construction with an infinite limit at each list, justified by absolute ordinary derivative costs. It need not be interpreted as a finite number of sampled angular adjustments at a list. The final graph is smooth, supported in the chosen collar and flat at the seam. As in RP7, the chart margins preserve both physical boundaries, their joins, their connected exterior and interior conditions, and positive asymmetry. The envelope and the prescribed incidence have remained fixed. Coefficient continuity at each fixed degree proves that every $a_\mu$ with $\mu\in\mathcal M$ vanishes there. Since all forced shifts in (RP.7) are integers, integer terms cannot generate noninteger ones. By the recurrence this removes all noninteger powers and all logarithmic terms at those powers.

## RH8. Reading the finite entrance condition from physical pressure

At a true match the complex physical total of the intersection is the actual single-material total on the fluid side at the rim, by K1 and F3. It is smooth there up to the ordinary single wall. The interior-ray expansion must therefore have zero noninteger coefficients. This gives the necessity asserted in RH1 without any nondegeneracy assumption.

In the opposite direction keep the pressure experiment of G1 and (K2), for instance with fixed $i\,\mathrm{Id}$ on the actual exposed face. For each fixed list and fixed $\epsilon>0$, under sufficiently many finite reference bounds and nondegenerate chart margins one has
$$
        \sum_{\mu\in\mathcal M_m}\|a_\mu\|_2
                            \le C_{m,\epsilon}\tau^{1-\epsilon},
                           \qquad \tau=\sqrt\Phi\le1 .            \tag{RH.26}
$$
To see this, $\|\gamma_\Sigma Y\|_2\le K\tau$ by (K2) as used in RP8. Restrict the expansion to $\phi=\pi/2$, exactly the exposed face in the chart. For $\mu\in\mathcal M$ one has $\sin(\mu\pi/2)\ne0$. The degree-$\mu$ coefficient of log order zero on this ray is $a_\mu\sin(\mu\pi/2)$ plus terms determined by lower noninteger free coefficients by finite angular differential operations. There is no contribution from integer terms. On $t<r<2t$ use (RP.31)'s finite-power extraction with weight $P>m$ large and nonexceptional. Isolating the entire polynomial in $\log r$ at each degree $\mu\le m$ costs
$$
           C_P (1+|\log t|)^{C_P}t^{-m}
                                     (\tau t^{-1/2}+t^P)
$$
in $L^2_\sigma$. This includes the triangular change between $\log(r/t)$ and $\log r$. Taking $t=\tau^\zeta$ with sufficiently small $\zeta>0$ and then choosing $P$ sufficiently large gives $O(\tau^{1-\epsilon'})$ for any prescribed $\epsilon'>0$. The same holds through any prescribed fixed angular derivatives with a slightly larger loss of exponent, by interpolation with sufficiently high fixed bounds on the expansion coefficients. Starting at $\nu$, subtract the known lower contributions successively. For this **finite** triangular system choose enough angular orders at the start and a sufficiently small $\epsilon'$ to obtain (RH.26). This extends the two-degree reading of RP8.

Thus the finite entrance condition can follow from a small true pressure loss with the indicated quantitative margins. No sequence of changing geometries is asserted to retain those margins. Even on the resulting smooth graph the integer series may still contain logarithms and agreement on the entire physical open face is a separate requirement. In particular the argument proves neither a decrease of the full objective at every support scale nor a solution of the original uniqueness question. Status remains OPEN.
