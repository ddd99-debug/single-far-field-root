# All seam orders for the same actual exterior and actual chamber modes

## N1. The conclusion and the need for two scales

**Theorem N.** There are finite smooth legal one-seam mirror pairs in the model problem with $JA=A$, no hidden common fluid, both individual exteriors connected, positive asymmetric volume, and all the following properties on the **same pair**.

* The chamber is connected, with $\lambda_1<1=\lambda_2=\lambda_3=\lambda_4<\lambda_5$. The even part under $J$ at one is two-dimensional.
* The exterior problem uses precisely the unit pure incident wave $e^{iz}$. Its two real pressure components have nonparallel leading directions on the circle, and its full corner expansion is log-free.
* There is a fixed real basis of that even chamber eigenspace whose two conormals agree with the two true exterior pressures **to every order along the entire circle**. In physical coordinates with $s$ distance to the seam on $\Sigma$ and $g=(\Re q,\Im q)$ in the direction from $Q$ into $E$, the difference
$$
                  \partial_{\nu_Q}(v_1^*,v_2^*)|_\Sigma-g
$$
is smooth up to the seam and vanishes there with all derivatives. In particular all equations $\mathcal F_n=0$ of K1 hold, with the same physical fields used in them.

This is a smooth seam result. It does **not** assert that the full conormal difference vanishes in the open face, or give $\Phi=0$. In particular the proof uses smooth cutoffs on both arms, and does not infer analyticity at the edge or on the entire positive arm. No assertion of far-field equality is part of the theorem.

We prove an extension step for each fixed even $m\ge14$. Start with the finite solution through $m-2$, using Theorem M first. From now on $b,\eta>0$ and the base in F5 are fixed. The angles and data in the earlier scalar tests lie strictly within their invertibility neighborhoods. At each further grade the new tests in L3 can be chosen at the current smooth data. We may choose new finite neighborhoods and constants at each fixed step. The aim is an exact solution through $m$ by a change arbitrarily small in $C^{m-7}$ of the graph and in any prescribed finite angular norms of the already needed low coefficients $c_E,c_Q,d,e_E,e_Q$ and the degree-eight field data. We require only changes of the existing low jets to be small. Higher new jet controls need not be small in higher norms.

There is a scale issue here. A high-grade pulse with moment $m-5$ has size of order $\epsilon^{m-6}$ at radius $\epsilon$, small enough for the low norms. Its high derivatives can be large powers of $\epsilon^{-1}$. Merely obtaining a small residual of order $\epsilon^{1/3}$ after such a pulse is insufficient to invoke the final paragraph of M3 on that graph. We first work with the background and the amplitudes of this pulse as **separate** variables. On a range of angular bandwidths the derivative at fixed background and pulse variables has a uniform limiting description. This produces a superpolynomially small residual at a bandwidth that is a positive power of $\epsilon^{-1}$. Only then do we use the finite physical iteration on the full altered graph.

## N2. The high pulse as a family of actual solutions

Write $B_0$ for the initial background, meaning the graph perturbation relative to F together with the chosen frame matrix. We use $\mathfrak b$ for a nearby background with these same kinds of variables. Evaluation of a background always includes the actual physical retuning by F5. Use a list $V$ of independent controls at grade $m$ only, as follows.

* For $m=0\bmod4$ take $D,Y,X$ in (L.9) and independent two jet labels at $m-1,m+1$. In this definition do not impose (L.7) or solve for compensating jets yet.
* For $m=2\bmod4$ take $D,V_{\rm a},Y,X$ in (L.12), with $V_{\rm a}$ denoting the entry called $V$ there, and independent jet labels at $m+1,m+3$.

Let $\mathcal V(V)$ denote the resulting moment and jet list with zero basis velocity. Put $P_\epsilon(V)=\mathcal P_\epsilon\mathcal V(V)$ using K2 at grade $m$. Use the following two maps into the complete finite list of rows:
$$
 \begin{split}
      \mathcal G_\epsilon(\mathfrak b,V)
             &=\mathcal F_m(\mathfrak b+P_\epsilon(V)),\\
      \mathcal G_0(\mathfrak b,V)
             &=\mathcal F_m(\mathfrak b)+\mathcal B_m(\mathfrak b)V,\qquad
       \mathcal B_m(\mathfrak b)V
                 =\mathcal A_m(\mathfrak b;\mathcal V(V)).
 \end{split}                                                       \tag{N.1}
$$
Here addition of a graph leaves the basis matrix fixed and uses the newly retuned geometry for all fields. The K3 expression in the second line uses the actual background data **before** (L.1).

We record two features of $\mathcal B_m$.

1. Its only rows that can change are those at grade $m$ and, if $m=0\bmod4$, those at grade $m-2$. To see this before (L.1), at $m-4$ there is at most a relative-first term and, in (L.9), a common leading displacement on the two sides of an antisymmetric chamber harmonic. Both give zero. Lower grades have no moment. In (L.12) at $m-2$ the common leading displacement cancels, the relative-first term vanishes, and the relative third product has equal signs on the two sides for this chamber order. Indeed the degree-five regular field is independent of $d$, just as in J4. That product cancels for $U_{m-5}$. There are no lower jet changes. In particular the exterior test at $m$ if present has unchanged inputs through $m-4$. For (L.9) the individual $y_{m-2}$ changes are retained without imposing that they agree.
2. This restricted expression depends on the background through field data of degrees at most seven and the fixed graph jets through six. Indeed only the first five relative orders of face products can be used in K3. The highest possible lower response in the inner pairing comes from $y_{m-2}$, and the only affected direct inner jet can be of order $m-1$, handled in L1. In the affected trace equations the last free coefficient enters with constant factor (K.2) and the new direct jets by (K.3). Thus differentiating $\mathcal B_m$ requires only the **individual** low responses through degree six, including the actual basis variation, since degree seven has no new free amplitude. The other inputs just listed are fixed. This dependence is by finite differential polynomials with fixed coefficients.

At $B_0$ the lower rows vanish exactly. Use L4 or L5 to choose smooth controls $V_0$ so
$$
                            \mathcal G_0(B_0,V_0)=0 .              \tag{N.2}
$$
No smallness of the size of the new row is needed. In the divisible-by-four case impose (L.7) and use the compensating direct jets, since the earlier exterior equation must be preserved. In the other case use a nonzero response from (L.14), permissible now that $b>0$ is fixed. The exact scalar equations use the full angular data, without Fourier truncation in (N.2).

## N3. Uniform estimates in the background and pulse variables

Choose any fixed finite angular output norm $C^j$, including at least two derivatives. Take a high enough finite $C^K$ background norm and angular $C^K$ pulse norm. On a fixed real ball about $(B_0,V_0)$ in those norms one has
$$
       \|\mathcal G_\epsilon-\mathcal G_0\|_{C^j}
                                      \le C\epsilon^{1/3}.         \tag{N.3}
$$
On a slightly smaller ball the first and second derivatives of the difference have bounds $C\epsilon^{1/6}$ in the induced operator norms. We prove these assertions, also justifying their use for additional fixed low-order field outputs.

The movements have size $O(\epsilon^{m-6}(1+|\log\epsilon|)^C)$ and first derivative size $O(\epsilon^{m-7}(1+|\log\epsilon|)^C)$ by K2. These estimates persist under fixed angular derivatives if controlled in the input norms. Use a complex parameter $z$ multiplying the graph motion, with
$$
             |z|\le c\epsilon^{7-m}(1+|\log\epsilon|)^{-C}
                                                                    \tag{N.4}
$$
for small $c$, increasing the fixed log exponent sufficiently. The pullback in the local sector can use the exact quadrant graph substitution for $r<c_1\epsilon$, cut off transversely inside $r<C_1\epsilon$ with graph displacement realized on the full support on each face. For example use the two separate graph displacements of the flattened coordinates, each multiplied by a cutoff of the other coordinate divided by $\epsilon$, equal to one on the required inner interval. The changes in the metric are small in the form norm on (N.4), and the scaled derivatives in the coordinates divided by $\epsilon$ are uniformly bounded to any prescribed finite orders within the chosen input bounds. Real parameters there represent the actual varied graph.

On this disk the central material field changes have energy norm $O(\epsilon^2)$ on a fixed collar, with the same bound after the fixed angular differentiations needed for extraction. To see the initial energy estimate use the actual F5 inverses. The changed local form is supported in $r<C_1'\epsilon$; each original field or original test-normalized mode has energy norm $O(\epsilon^2)$ there by its degree-two start. Applying the physical inverse to the changed form on these fields first gives an $O(\epsilon^2)$ change with the end parameters fixed. In the bordered equations this bounds the change of their finite matrix too. The uniformly invertible end correction therefore changes by $O(\epsilon^2)$ by the implicit map, and the energy estimate persists after that correction. More explicitly use the contraction in the end variables at the background, since the central form norm on (N.4) is small and the inverse and its derivatives are bounded in that norm. This argument allows constants depending on the fixed $b,\eta$ and the frame normalization. Angular difference quotients as in P2 now yield the same energy order on nested collars: angular derivatives of the coefficients stay bounded, and the differentiated forcing from the annulus on the original fields costs $O(\epsilon^2)$ as well. The moving material fields vanish on the flattened walls. Including the original fields, the total material energy on the inner tube is $O(\epsilon^2)$.

Scale this tube by $1/\epsilon$. The rescaled graphs are uniformly bounded in all the prescribed finite norms on (N.4), including at zero where the high jet changes are supported. The estimate of (P.7) applies to the total pulled-back field on the smaller tube by the supplied angular energies, rescaled wall charts and zero-trace Poincaré inequality. As in K4 only upper bounds of the scaled angular coefficients are needed. Therefore every individual free coefficient of degree $l\le m$ on (N.4) is bounded in the chosen angular norms by
$$
                         C\epsilon^{2-l}(1+|\log\epsilon|)^C .
$$
Here and below choose auxiliary angular norms as high as required by the trace polynomials in addition to the displayed output norm. Cauchy's formula in $z$ gives a bound for the part of order at least two at $z=1$ of
$$
                 C\epsilon^{2m-12-l}(1+|\log\epsilon|)^C
                         \le C\epsilon^{m-12}(1+|\log\epsilon|)^C .
$$
For $m\ge14$ this tends to zero with a strictly higher power than needed. At first order use (K.7), valid here by the restricted moment and jet indices. This proves the individual limiting affine formulas for the free coefficients with errors $O(\epsilon^{1/3})$. The jet labels are exactly the implemented ones by K2. When passing to $\mathcal F_m$ there is no product of two nonzero limiting changes. Indeed by N2 only $y_{m-2}$ and $y_m$ could have changed, and in the case $m=2\bmod4$ the former does not change. The one affected exterior row in each case uses just its last exterior amplitude changed, and the two high jets enter by (K.3) with unchanged leading coefficient. This proves (N.3). The same argument gives $O(\epsilon^{1/3})$ changes of the individual low coefficients through degree eight with any required fixed angular derivatives, since the corresponding principal changes vanish.

To pass to derivatives in both variables, on a fixed complex input ball in the chosen finite norms both maps have norm at most $C\epsilon^{-Q}$ in the angular output norm for some fixed finite $Q$. In fact the profiles at $z=1$ stay small in $C^2$, the F5 inverses are analytic there, and their requisite high norms grow by at most fixed powers of $\epsilon^{-1}$, so K4 applies. One can also use (N.4) and the inner scaling argument with complex nearby backgrounds. We give the interpolation detail to avoid differentiating a real finite-part limit. For a real unit direction in the two input spaces restrict the difference to a line on the smaller ball and Taylor expand through fixed order $L$ on that line, with complex Cauchy bound $C_L\epsilon^{-Q}$ for the remainder constant. Evaluate at $L+1$ fixed distinct multiples of $\epsilon^{1/12}$ and interpolate the polynomial. Take $L$ so large that $(L+1)/12-Q\ge1/3$. By (N.3) each coefficient of the polynomial in the rescaled line variable is $O(\epsilon^{1/3})$. Thus the first and second directional derivatives in the original variable cost at most $C\epsilon^{1/6}$. Polarization gives the full second derivative bound. This also gives uniform quadratic Taylor estimates for $\mathcal G_\epsilon$ on a fixed smaller ball. All derivative statements refer to the real variables for the physical problems.

For finite angular bandwidth $M$ in the two inputs the true output has the strip of F6 with bound $C\epsilon^{-Q'}$ for some fixed $Q'$. The graph is the sum of the background and the high pulse with the same bandwidth bound, and is uniformly small in the requisite low norm relative to the F5 reference. Its higher fixed norms are polynomial in $\epsilon^{-1}$, so the last assertion of K4 applies. The corresponding background-only data have common strip bounds independent of $\epsilon$ in the fixed finite norms used in the next solve. This follows from boundedness of the background in its high working norm.

## N4. The intermediate angular iteration

We now construct trigonometric backgrounds and pulse amplitudes with residual smaller than every fixed power at the required transition. Use the W3 scales $N,M,N'$ as in M3. Choose the starting index $N_0$ large and put
$$
                \epsilon=N_0^{-A},\qquad
                N_{\rm stop}=\epsilon^{-\sigma},
                                                                    \tag{N.5}
$$
with fixed $\sigma>0$ small and fixed $A$ large chosen in that order below. The intermediate iteration uses indices $N<N_{\rm stop}$ and the actual functional $\mathcal G_\epsilon$. The fixed high working norms of N3 are chosen large enough for all the finite formulas, strip bounds and the low pivot neighborhoods. Start by trigonometric truncation of the graph perturbation in $B_0$ and the controls $V_0$ at bandwidth $\lfloor\sqrt{N_0}\rfloor$. The whole graph perturbation is taken relative to the rotational F reference, so this preserves the six fixed graph jets. The graph and controls are smooth, hence the truncation errors in each fixed norm are less than any prescribed power of $N_0^{-1}$ for large $N_0$. By (N.2)–(N.3) the initial true error in supremum norm satisfies
$$
                   E_0\le C\epsilon^{1/3}+O_p(N_0^{-p})
                         \quad\text{for every fixed }p .          \tag{N.6}
$$

Here is the principal correction at a current background $\mathfrak b$ and pulse list $V$. Write $E_*$ for the sum of supremum norms of the actual residuals $\mathcal G_\epsilon$. Use Fourier truncation at $N$ of these residuals and of the current **background** finite data. The current pulse amplitudes themselves have bandwidth no larger than the previous $M$. Seek an increment to the background using all controls through grade $m-2$ and the corresponding basis increment, and an independent pulse-list increment $\Delta V$. Differentiate the second line of (N.1):
$$
        D\mathcal F_m(\mathfrak b)\Delta\mathfrak b
         +[D\mathcal B_m(\mathfrak b)\Delta\mathfrak b]V
         +\mathcal B_m(\mathfrak b)\Delta V .                      \tag{N.7}
$$
Use K3 in the first two terms for the background directions. In particular compute the **individual** responses through degree six to obtain the second term by the low-data dependence in N2. For these background directions use profiles at scale $\delta=N^{-D_0}$ with all K2 moment and log conditions imposed through $m$, putting any extra moment labels equal to zero. This allows K3 also at the new grade. The realization at scale $\epsilon$ is used only for the last term and the preexisting $V$ in (N.1). As in L1 use (L.1) in the coefficients of (N.7).

The following order gives a principal correction for minus the truncated residual.

1. Through grade ten solve for the background direction by the preceding finite solves. The second and third terms of (N.7) have no components here by N2, since $m\ge14$. All controls added later at grades $12,\ldots,m-2$ leave the individual variations through degree six unchanged: their minimal moment index is at least seven, their jets are higher and their basis increment is zero. Thus the low responses for the second term have been determined at this point.
2. Compute that second term for all remaining rows and subtract it from the target. Solve through grade $m-2$ by the earlier controls. The new pulse increment is to be chosen in the subspace preserving these lower responses, by L4 or L5.
3. Compute the remaining background contribution to the new grade using the full K3 prescriptions. Solve for $\Delta V$ by L4 or L5 for the remaining target. For $m=0\bmod4$ impose (L.7) and choose the two compensating jets **in this same increment**, even when the current list $V$ no longer satisfies the previous compatibility identities. This last term of (N.7) has the principal effect just proved in L4 or L5.

For the product in the middle term of (N.7) the current $V$ is bounded in the fixed high angular norm. When using (L.1) one substitutes the matched coefficients **after differentiation** of the actual expression, so no derivative of an independent discrepancy is discarded by that substitution. Thus the only replacement error is bounded by finite derivatives of $c_E-c_Q,d_Q$ for the background times the direction size and fixed coefficient bounds. The corresponding low rows of $\mathcal G_0$ are exactly those of the background. By (N.3) these low discrepancies have real supremum bounds $E_*+C\epsilon^{1/3}$, so their truncated derivatives cost at most a fixed power of $N$ times this quantity.

The corresponding solved angular amplitudes and pulse increments have norms bounded by $C N^{L_1}E_*$ on a strip of width $a_1/N$ by L6, since the extra differentiated low expression is a finite fixed calculation with the same input bounds. All this uses only bounded background data and the pulse amplitudes, so the exponent is independent of $A,\sigma,D_0$. Truncate the **solved** amplitudes at $M$. Update the background and the pulse list, and evaluate the true functional (N.1) on these new variables with the exact F5 retuning. This last operation uses the summed physical graph, not separate retunings for the two variations. The cost in the two working norms is at most $C N^L E_*$ for fixed $L$ after fixing $D_0$. This cost is independent of the negative powers of $\epsilon$ associated with high derivatives of the physical pulse because its unknown here is precisely the amplitude list.

There are fixed positive constants such that the next residual satisfies
$$
   E_{\rm new}\le C\left[
         e^{-c(\log N)^2}+N^{-4}E_*+N^{2L}E_*^2
                                      +\epsilon^{1/6}N^{L'}E_*\right].
                                                                    \tag{N.8}
$$
For verification, the weak errors on the background in (N.7) are bounded as in K3, including finite adjoint derivatives on testing the second term. Choose $D_0$ before $L,L'$ sufficiently large that their sum through $N'$ costs at most $C N^{-4}E_*$. Effects of (L.1) just estimated enter the last two terms of (N.8). Substitution of the derivative of $\mathcal G_0$ for the true derivative of $\mathcal G_\epsilon$ costs at most $C\epsilon^{1/6}N^L E_*$ in $C^2$ by N3. The quadratic Taylor bound in these same variables also follows from N3. The tail errors are as in M3 by L6, including the initial truncations of the right sides for the principal solve. The current and newly evaluated true residuals have strip tails with prefactors bounded by $C\epsilon^{-Q'}$ by N3. These factors are at most $C N^{A Q'}$ and for each fixed $A$ are absorbed in $e^{-c(\log N)^2}$ for all sufficiently large $N_0$. The exponents $L,L'$ in the other terms are independent of $A$ and $\sigma$. This proves (N.8).

Choose $\sigma$ so small that $\sigma(L'+4)<1/6$. Then throughout the iterations at $N<N_{\rm stop}$ the last term inside the brackets of (N.8) is at most $N^{-4}E_*$. As in W3 choose the induction threshold $E_*\le N^{-P}$ with a fixed $P>2L+6$. Choose $A$ so large that $A\sigma>1$ and $A/3>P$. Then (N.6) puts the initial point under the threshold for large $N_0$, and (N.8) preserves it. The background and control updates in the two working norms are summably small and stay in the fixed N3 ball. Their total tends to zero as $N_0\to\infty$.

Stop at the first resulting index $N_*\ge N_{\rm stop}$. For every fixed $p$ the residual there is at most $N_*^{-p}$ for large enough $N_0$. Indeed the number of iteration steps tends to infinity: for any fixed number of steps the current $N$ has logarithm $(1+o(1))\log N_0$, whereas the stopping index needs logarithm at least $A\sigma\log N_0$. For a fixed $p\ge P$, one step of (N.8) under $E_*\le N^{-p}$ gives $E_{\rm new}\le(N')^{-p-1}$ for sufficiently large $N_0$ depending on $p$. Apply this finitely many times and then retain any desired strict power to the stopping index. This argument uses a family with $N_0$ increasing for the **single fixed grade**, and no uniform bound in grade is assumed.

## N5. Final correction at a fixed grade and passage to all grades

Now use the full physical graph at the stopping index, leaving the representation by separate variables. Its angular bandwidth is at most the preceding $M$, hence $N_*/\max(2,M)$ is at least a fixed positive multiple of $(\log N_*)^2$. All required finite graph norms are bounded by powers of $N_*$: the pulse radius satisfies $\epsilon^{-1}\le N_*^{1/\sigma}$, and all radial profile derivatives have polynomial costs by K2. For this statement it suffices to prescribe in advance every finite norm needed in the last paragraph of M3. Include its radial order among the norms of the background in N3 and the corresponding angular order in the control norm. In doing so there is no requirement that the powers in these polynomial bounds be independent of $\sigma$. The list of derivatives in the finite formulas is independent of the radial support scales. Only the exponent used to choose the smaller support in the final iteration depends on the resulting bound. Thus the choices of finite input orders precede $L,L',\sigma$ in N4.

The graph stays in the small $C^2$ neighborhood. In fact its difference from $B_0$ in the graph norm $C^{m-7}$ and the frame norm tends to zero. For the background this follows from N4 and the initial truncation, and for the pulse the costs in $C^{m-7}$ are $O(\epsilon(1+|\log\epsilon|)^C)$ by K2. Low field data through degree eight remain arbitrarily close in any prescribed finite angular norms by N3, taking the input norm sufficiently high at the start. The seventh and ninth graph coefficients are unchanged by the high pulse itself and the background changes have arbitrarily small cost in their required finite norms. Thus all low-data pivot conditions of J, M1 and L3 hold with uniform strict room. The new pivot conditions of L3 can be enforced by this same closeness of $c$, since they were selected at the smooth input $B_0$. The actual residual through grade $m$ on this graph is precisely the one estimated in N4, smaller than every fixed inverse power of $N_*$. The last paragraph of M3 therefore applies. It gives an exact smooth solution through grade $m$ with the additional change as small as desired in each required finite graph norm. The same holds for the low field data by the polynomial derivative estimates of K4, choosing the correction smaller than the requisite fixed inverse powers of $N_*$. This proves the extension step.

Start with M and repeat that step for even $m=14,16,\ldots$. At each step choose the changes summably small in $C^{m-7}$ and in frame norm, and summably small in the fixed low angular norms needed for J and M1. Retain the finitely many existing L3 tests in their open invertibility neighborhoods at each step, for example by geometric allocations of the remaining tolerance at the time each is first selected. The extension step allows any such finite list of tolerances. The graph changes involving new direct jets are always on the single signed variable of the $A$-wall and the first six jets are fixed. The resulting graph converges in $C^\infty$, with a small total low-norm displacement. The frame matrices remain invertible and converge, and the actual end parameters converge by continuity in F5. The physical connectivity, strict volume and smoothness properties of W persist by the same low-norm bounds on the prescribed supports. The full spectrum at one and its two even directions are preserved by the actual retuning. The background wave and the normalization $T_b$ used to compare the actual solutions have been fixed throughout.

For each fixed grade the physical field coefficients converge on this smooth sequence by F5 and E and each equation is zero from some stage onward. Hence all equations hold in the same limit. Applying K1 at each degree gives (K.1) to all orders. The full E estimates with differentiated remainders, and their separate-quadrant version in F1, now give ordinary smooth jets of the actual fields and equality of the two conormal jets as stated in N1. The leading real directions remain nonparallel by W and the small total change in $c$. No simultaneous limit in the scale $b$ or the tube radius is used. This proves Theorem N.

## N6. Remaining physical issue

The estimates solve each finite truncation and give an actual smooth limit with all Taylor coefficients matched. They give no uniform growth bound in the radial truncation order for the remainders that would force a smooth function flat at the seam to vanish on an open face patch. In particular the graph constructions use compactly supported profiles, and assigning high jets by progressively thinner motions may have large high-derivative costs. The literal equality
$$
                        \partial_{\nu_Q}(v_1^*,v_2^*)=g
                           \quad\text{on the open face }\Sigma
$$
does not follow. The construction neither proves a zero of the Robin loss nor removes the need to test the whole open face. A separate obstruction on any part of that face is compatible with every conclusion of this theorem.
