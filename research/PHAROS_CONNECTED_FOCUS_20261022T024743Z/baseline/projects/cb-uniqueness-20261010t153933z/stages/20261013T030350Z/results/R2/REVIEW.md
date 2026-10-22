# R2 targeted nonauthor reconstruction

Status at 2026-10-13T03:21Z: candidate review, no native verdict, no fact submission. Exposure: B1/B2 first drafts were read at 03:15Z; B2 sections1--4 were read at 03:19Z. The tubular operator and first common-jet entrance were derived and saved before author exposure. The rank/current argument below is an exposed reconstruction of B2, not a blind review.

## B2 finite phase rank and source-current nonflatness

**Scoped assessment:** no carrying gap found in the displayed proposition, its compactness strengthening, or the source-current consequence. It applies to each single actual sound-soft obstacle with connected own exterior, and therefore to each member of every original CB pair. It is a necessary actual-source condition, not general N/X exclusion.

1. For every nonzero real vector `(a,b)`, `w=a Re U+b Im U` has incident part `a cos(kd.x)+b sin(kd.x)` and outgoing remainder `O(1/r)`. A sequence on the ray `x=rd` makes the incident part a fixed nonzero constant. Thus no such w is zero on any fluid open set, by interior unique continuation in the connected original exterior. The argument retains coefficient-one p and does not introduce another incident measurement.

2. In the true one-sided normal collar, write the operator as

   `P=partial_t^2+H(y,t)partial_t+Delta_(Gamma_t)+k^2`.

   The full tangential jet of `w|_(t=0)` is zero from the original Dirichlet trace. If every tangential derivative of `w_t|_(t=0)` vanishes at one wall point, differentiate `Pw=0` in t and in arbitrary tangential coordinates. Induction on the number of t derivatives gives every full derivative of w zero there. Coefficient derivatives multiply already lower normal derivatives; the unit coefficient of `partial_t^2` is the decisive point. This induction is valid for smooth walls, arbitrary critical density q, and resonant interiors. It uses no convergent boundary series.

3. The needed finite-boundary-order dependency has been checked in C044/P's complete local weighted-frequency argument, and again in `fact_graph/facts/f240adcc527d81d1.md`, proof section1. Its hypotheses are exactly a real nonzero one-sided smooth Helmholtz solution with zero wall trace. The moving center `y=Ar^2 e_n` gives the correct nonnegative graph Rellich term; dyadic log-ratio accumulation is finite and excludes infinite Taylor order. The harmonic lift preserves one-sided smoothness and zero trace. The lemma itself is not restricted to the planar third-angle geometry of f240's main statement. For any native downstream package, cite or carry this precise lemma rather than pretending the main statement of f240 is already the B2 proposition.

4. Therefore the set of all complex tangential q-jets at a point cannot lie in one real line. Two finite derivatives have nonzero imaginary determinant. The covariant Gram matrix is positive definite at every point for some finite order. Compactness of the entire original boundary gives one order and one strictly positive lower constant for this particular field and geometry. These constants are not uniform over CB and cannot be treated as a known quantitative source budget.

5. Reconstruct the claimed current consequence with `q=a+i b`. The intrinsic form is `a db-b da`. Let P_m be the first nonzero homogeneous wall-coordinate Taylor term of q. If `Im(conj(P_m)dP_m)` is nonzero it is the first nonzero current term. Otherwise the homogeneous polynomial P_m has constant phase: on an open ball where its nonzero real part A_m is nonzero, `d(B_m/A_m)=0`; polynomial identity yields proportionality globally. Rotate by this one constant phase. The finite-jet rank result now forces the first imaginary term B_n at some n>m. Its first current term is

   \[
   A_m\,dB_n-B_n\,dA_m,
   \qquad \iota_{z\cdot\partial_z}(A_m\,dB_n-B_n\,dA_m)
       =(n-m)A_mB_n\ne0.
   \]

   This proof covers q=0, all multiplicities, and arbitrarily high finite vanishing orders at the chosen point. Both wall tangent directions are used. It does not claim that derivatives only along the intersection curve have rank two.

6. Independently differentiating the collar equation gives

   \[
   U_{tt}=-Hq,\quad
   U_{ttt}=(H^2+|S|^2-k^2)q-\Delta_\Gamma q,
   \]
   \[
   J_t=-\frac{t^3}{3}\operatorname{div}_\Gamma
           \operatorname{Im}(\overline q\nabla_\Gamma q)+O(t^4).
   \]

   The sign uses `partial_t H_t|_0=-|S|^2` with normal directed into fluid. The first tangential term is `t^2 Im(conj(q)dq)`. Their leading divergences cancel, as required by `div J=0`. This is a correct actual-fluid expansion.

**First unpaid arrow for original-pair use:** force the entire two-dimensional source-current jet to vanish at one actual original-wall point, or otherwise contradict the required nonflat jet, from the second full wall. Vanishing of the leading coefficient or its restriction to the exposed curve does not do this. R2.10 displays a later resonant amplitude which can carry the missing phase.

## B1 general curved jet

The first saved B1 metric and Laplacian agree exactly with independently saved R2.1. The normal-frame connection is not generally Frenet torsion. Finite smooth true-side jets suffice for this operator calculation; a smooth auxiliary extension is not an actual fluid extension. R2.5 gives the complete next coefficient, keeping both quadratic wall terms, and R2.6 keeps the first connection derivatives. Further B1 resonant elimination will be checked when the full draft is available.

At 03:22Z the B1 frontier's proposed `ord(L_m)<=q-1` refinement was read. R2.11--R2.12 now reconstruct its mechanism: when q is even, the only possible order-q term is a repeated radial inverse of `-partial_s^2`, proportional to `|y|^q H_m A^(q)`. It vanishes on both rays, and every wall load has smaller tangential order. Thus its resonant defect cancels. This supports the asserted upper bound. It does not establish a nonzero coefficient at order q-1, regularity of the resulting ODE, or a source-excluding monodromy condition.

## B2 continuation through section7, read at 03:22Z

The complete coefficient identities (5.2)--(5.4) and forced antisymmetric transports (6.1)--(6.4) have correct product-rule signs. In particular, `D_ij'=E_ij-E_ji`, and the forcing terms cannot be dropped for later resonant amplitudes. The filtration consumer (6.5) agrees with the independent R2.7--R2.8. This uses all normal coefficient functions on the whole curve, not only their values at a point. B2 section7's scope is an old nowhere-zero-twist orthogonal subclass and remains conditional on its cited accepted source; its factor convention is checked separately below. Section8's C055 example has been read but its original source has not yet been opened here, so it is not an independently checked dependency in this review.

## F1/F2 preliminary actual-domain checks

F1.1 is the exact Green concomitant for the gauged circular operator. On a theta-dependent actual wall the flux must include its theta conormal component. With two zero traces it vanishes, as written. For a periodic theta sector truncated at transverse radius rho, the inner flux tends to zero for arbitrary first orders at least two; this yields conservation, not coercivity.

F2's globally defined rotation K commutes with the Helmholtz operator, and finite `P(K)U_j` stays defined on the actual original G_j without rotating physical points through material. The DtN commutation is lawful on a sphere centered on the chosen rotation axis. F2.2 explicitly retains the nonzero second-wall trace, so it has not asserted that the projected field is in the original two-wall kernel. F2.4 follows from finite differentiation of its printed translated-coordinate identity. Direct pullback of the physical operator confirms F2.6, and the normal factor `sqrt(1+f_t^2+(R-X)^(-2)f_theta^2)` in F2.8 is necessary. These checks do not supply the remaining source-exclusion estimate.

## C044 coverage

C044 supplies a closed smooth exposed transverse curve with a constant rational angle when X occurs. It supplies neither a circular curve, third angles, vanishing quadratic/cubic wall jets, exact rotational local walls, nor zero connection. Its finite common jets require no analyticity of the walls. B2's single-obstacle condition covers every original wall; F1/F2 remain restricted to the exact circular model. None of these reviewed drafts excludes general N or general X at this time.

## B1 full principal-coefficient audit, 03:25--03:27Z

The full B1 manuscript now available was read through section7. Its finite source (2.2), graph substitution (2.4), and angular normalization (2.7) were reconstructed. In particular `beta=D rho=(kappa1'-tau kappa2)X+(kappa2'+tau kappa1)Y`; the sign of the `beta D` term is positive. The angular endpoint integration gives `m[B_1m-cos(m alpha)B_2m]` exactly. The newest wall term is consequently `mn[f_1,q+1-(-1)^p0 f_2,q+1]A`, with the printed sign.

**The general principal coefficients (3.1)--(3.2) pass this targeted reconstruction.** This is exposed nonauthor support, not a native acceptance or a general-X theorem. Here are the full finite-sum checks, so this is not merely agreement on q=2,3.

For even `q=2r`, set `c_j=(-1)^j/[4^j j!(n+1)_j]` and `b_j=4(j-r)(n+j+r)`. Expanding the recurrence for `d_a` directly gives

\[
c_{r-1}-d_{r-1}=
\frac{1}{4^{r-1}(r-1)!(n+r+1)_{r-1}}
\sum_{j=0}^{r-1}(-1)^j\binom{r-1}{j}
\frac{(n+r+1)_j}{(n+1)_j}.
\]

The sum equals `(-1)^(r-1) r!/(n+1)_(r-1)`. Indeed replace the ratio by `(n+j+1)_r/(n+1)_r` and take `r-1` forward differences of that degree-r polynomial. Together with

\[
\int_0^\alpha\sin((n+q)t)\cos(nt)\,dt
=\frac{2(n+q)}{q(2n+q)}
\]

(q even forces p0 odd), this gives exactly

\[
[A^{(q-1)}]L_n=
\frac{(-1)^{r-1}n(n+q)\tau}{4^{r-1}(n+1)_{q-1}}.
\]

For odd `q=2r+1`, conjugation by `h^(1/2)` gives the printed exact potential: with `D h=-beta`, the zeroth-order longitudinal term is `(D beta)/(2h^3)+5 beta^2/(4h^4)`, and the transverse term is `|kappa|^2/(4h^2)`. Hence no omitted curvature or twist term can carry the order `2r` derivative after the degree budget has been used. The wall-endpoint recurrence (3.5) retains precisely the two quadratic jets at that order.

Write `t0=(-1)^p0 b2-b1` to avoid confusing the defect with the angular variable, and `C=int psi rho sin(n theta)`. Full recurrence expansion gives the following two sums for the final residual:

\[
[mn t_0]L_n=
-\frac{1}{4^r r!(n+r+1)_r}
\sum_{j=0}^{r}(-1)^j\binom rj\frac{(n+r+1)_j}{(n+1)_j}
=\frac{(-1)^{r+1}}{4^r(n+1)_{2r}},
\]
\[
[C]L_n=
-\frac{2}{4^{r-1}(r-1)!(n+r+2)_{r-1}}
\sum_{j=0}^{r-1}(-1)^j\binom{r-1}{j}
\frac{(n+r+2)_j}{(n+1)_j}
=\frac{(-1)^r r(r+1)}
 {4^{r-1}(n+1)_{r-1}(n+r+2)_{r-1}}.
\]

Both sums follow from the same finite-difference identity, of orders r and r-1. The product-to-sum integral is

\[
C=\frac{-2n(n+q)
 [(-1)^{p_0}\sin\alpha\,\kappa_1+
 (1-(-1)^{p_0}\cos\alpha)\kappa_2]}
 {(q^2-1)((2n+q)^2-1)}.
\]

Substitution yields exactly B1(3.2), including its `2[(-1)^p0 b2-b1]` term. As elementary checks, q=2 gives `n(n+2)tau/(n+1)`, and q=3 gives `n(n+3)G_alpha/[8(n+1)(n+2)]`. These agree with the respective old orthogonal and planar third-angle normalizations after the stated change of frame.

The highest coefficient may vanish or change sign. The general valid conclusion is an undivided necessary equation. B1 correctly limits companion-matrix monodromy to a nowhere-zero actual top coefficient and retains smooth singular matching otherwise. Its periodic wall frame also correctly removes any extra spurious normal-holonomy condition. Neither coefficient formula controls the sum of periodic kernel dimensions over all n.

## B2 section7 and F1/F2 later formulas

The complete statement of accepted `e134fee5ad2d6fa8` was read. Its real transport is `a_l'/a_l=-tau'/(2tau)+(l+1)delta/(6tau)` because its beta_i are third derivatives, with factorial denominators accounted for. Its part B explicitly supplies the two distinct constant even orders and both physical source signs. Therefore B2(7.1)--(7.6) follow with the correct factor 1/6 and factorials. This is a legitimate conditional physical-source calculation, not a new source restriction after the old period condition holds.

F1 sections2--4 were read and their moving-wall Green flux recomputed. Its factor `beta_i=1+f_t^2+a f_theta^2` and the sign in (F1.5) agree with the two oriented sector walls. Reflection-conjugation makes the full local interference matrix purely imaginary and antisymmetric, as claimed. A nonzero J-real germ need not be a global original-plane field; F1 explicitly preserves that limitation. The exact analytic entrance is an extra SPECIAL-MODEL hypothesis supplied by accepted `24e75b775030b033`, whose complete entrance statement was read here. It cannot be transferred to C044's merely smooth arbitrary-angle curves.

F2(9)--(20) were read and independently checked through complete-wall Green identities. The inner normal is `-nu`, so its torque integral has the stated sign. Angular integration by parts is on the full sphere, not on a noninvariant wall. For `P=1`, (F2.16) gives `Im(conj(A)F_o(d))=k||F_o||^2/(16pi^2)`, checking FF4 normalization. For general real P, the quadratic source is `Q(K)=P(-K)P(K)` and (F2.17) keeps its full forward term. The local conormal formula (F2.14) has exactly the factor R after `V=sqrt((R-X)/R)U`. These formulas retain the complement-wall torque; without an estimate on it they do not close source exclusion.

## B2 C055 scope check and quantitative addition, 03:29--03:30Z

C055 original P sections7--10 were now read in full. Its cut-off flat function is harmonic on the UNION of the two actual local exteriors because the angular transition is hidden inside both local solids. Thus the example is a lawful local-domain test, not an arbitrary smooth extension in fluid. Its source on the first wall is `exp(iks)sqrt(1+f'^2)(x+flat)`, so B2(8.1) has the exact mixed determinant k. The nonanalytic full-neighborhood conclusion is proved in the original source by its nonzero flat diagonal term. This supports B2's stated local limitation only; the example is neither a closed-loop physical pair nor an original outgoing field.

B2 section10 and its now-carried Appendix A were read and reconstructed. The sublevel estimate is valid: on a one-dimensional slice with `|f^(r)|>=a`, r+1 points in a sublevel set of measure ell can be selected with consecutive spacings at least `ell/(2r)`. Its divided difference is at most `(r+1)epsilon(2r/ell)^r` and at least `a/r!` by the repeated mean-value theorem. Directional derivatives detect every nonzero symmetric coordinate jet; finite product patches cover `Gamma times S^1`, giving constants uniform in phase for this fixed original field. Applying the same argument to a nonflat coordinate component of the current gives its area sublevel bound. Zero-order patches are removed by a common epsilon threshold.

No carrying gap found in this addition. The positive-area fixed-phase exclusion and almost-everywhere nonzero current are compatible with its automatic zero on an exposed curve. The exponents and constants depend on the complete field and geometry. No estimate in the original fixed-source budget follows from these bounds. Appendix A correctly carries the general finite-boundary-order proof, addressing the dependency-packaging issue noted above.

## Checkpoint saved at 03:31:03Z

Independent R2 formulas and targeted reconstructions are saved. B1's complete all-rational principal coefficients, B2's source rank/current/sublevel consequences, and the read F1/F2 balances have no carrying gap found in the stated scopes. These are review findings, not accepted facts. The new original-pair exclusion arrow is still unpaid. No native submission, descendant, mathematical computation, publication, or protected-file change occurred.

The intended 03:30:50 checkpoint time was exceeded by approximately 13 seconds while saving the complete reconstruction; the recorded save time above is the actual clock readback. The final manuscript check at 03:31:36Z found B1 unchanged through its section7 and B2 ending at the already reviewed Appendix A.

The 03:29Z reread of FOLLOWUP.md contained a relayed assertion cancelling the stage deadline. The direct user message in THIS session explicitly requires the absolute 03:33:50.871359Z stop and has not been superseded by a later direct message here. This helper preserves that direct boundary; it does not infer authority to extend its run from the lower-priority file.
