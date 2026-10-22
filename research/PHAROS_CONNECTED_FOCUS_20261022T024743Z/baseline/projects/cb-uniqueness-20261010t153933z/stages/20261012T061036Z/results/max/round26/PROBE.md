# Original-pair phase transfer through the complete outer zero wall

Worker max, round26, stage05. AUTHOR / UNVERIFIED. Zero fact submissions are authorized or made. This is a bounded feasibility probe, not a uniqueness theorem. Sections 1–5 were saved first; the complete probe includes the subsequent critical-set and consumer audit. No new physical field, obstacle, incidence, or equal-data path is introduced.

## 1. Fixed object and the two arrows

Fix the original prescribed $k>0$, $d\in S^2$, and $p(x)=e^{ikd\cdot x}$ with coefficient one. Let the hypothetical original strictly nested pair satisfy $\overline{D_-}\Subset D_+$. Each material, complete smooth one-sided embedded boundary $\Gamma_\pm$, and own exterior $G_\pm=\mathbb R^3\setminus\overline{D_\pm}$ has the connectedness required in PROBLEM.md. The actual sound-soft fields $U_\pm=p+s_\pm$, with outgoing $s_\pm$, have equal complete complex FF4 far fields. Put $U=U_-$, $\Omega=D_+\setminus\overline{D_-}$, $q=\partial_{\nu_-}U$, $r=\partial_{\nu_+}U$, with material-outward normals. By fact `ccec61f8b1a236b2`, $U=U_+$ in $G_+$, and $U=0$ on BOTH complete original walls. $U$ is smooth to the inner wall and analytic in the actual connected $G_-$, including across the outer wall.

For EVERY connected component $C$ of $\{x\in\Omega:U(x)\ne0\}$, fact `e1a550f65eb9c368`, final independent component-period clause and proof Part II, gives

\[
 P(C):\quad \exists\text{ a closed piecewise smooth }\gamma\subset C,
 \qquad\int_\gamma\operatorname{Im}\frac{dU}{U}=2\pi m,\quad m\in\mathbb Z\setminus\{0\}.
 \tag{1}
\]

Its scope includes rough boundaries, every interior zero, both physical walls, components touching neither wall, and the possibility of no regular interior zero sheets. It does not require the local simple-divisor assumptions in Part I of that fact. There is at least one $C$, since the nonempty shell contains an open ball and $U$ cannot vanish on an open subset of $G_-$.

Set $v=U/p$. On the nonzero set define

\[
 \eta=\operatorname{Im}\frac{dv}{v}
     =\operatorname{Im}\frac{dU}{U}-k\,d\cdot dx.
 \tag{2}
\]

The last term is the differential of the globally real function $kd\cdot x$. Consequently every closed-loop period in (1) is unchanged by normalization. Thus the first arrow is paid:

> Original fixed pair $\Longrightarrow P(C)$ for every complete nonzero shell component $C$.

The proposed second arrow would need independently proved information about this SAME actual $U,q,r$ and geometry that forces all periods to vanish on at least one such $C$. Far-field phase triviality alone does not yet give that information. Sections 3–6 identify an exact sufficient transfer condition and its unpaid hypotheses.

## 2. What the actual unit-plane asymptotic does pay

The actual outgoing estimate is $U(x)=p(x)+O(|x|^{-1})$, uniformly in direction. Since $|p|=1$, choose $R_0$ enclosing $D_+$ and large enough that

\[
 |v(x)-1|<\tfrac12\qquad(|x|>R_0).
 \tag{3}
\]

On $F=\{|x|>R_0\}$, the usual logarithm on the disk (B(1,1/2)) defines the single smooth function 

\[
 \vartheta_\infty(x)=\operatorname{Im}\log v(x),\qquad
 \eta=d\vartheta_\infty.
 \tag{4}
\]

This can be checked by the convergent series for $\log(1+z)$ with $|z|<1/2$, followed by local differentiation. Hence every loop in this far exterior has zero period. No assertion of nonvanishing on the WHOLE $G_+$ or $G_-$ follows from (3).

Each $C$ in (1) is itself a bounded component of the GLOBAL nonzero set in $G_-$. Indeed a path from $C$ leaving $\Omega$, while staying in $G_-$, must cross $\Gamma_+$, where $U=0$. Crossing $\Gamma_-$ would leave $G_-$. A path of nonzero points cannot do either. A nonzero connected component in an open subset of Euclidean space is path connected, as is seen by the open-and-closed set of points reachable by polygonal paths. This proves the assertion without regularity of $\partial C$.

It follows in particular that no homotopy staying in $\{U\ne0\}\cap G_-$ can carry a loop in $C$ to $F$: following even one marked point of such a homotopy would give the prohibited path. This is the obstruction already explicitly recognized in C081 Part C §8. Connectedness of the complete outer wall does not provide an opening in its zero trace.

## 3. The lawful local crossing, with its actual wall phase

Let $y\in\Gamma_+$ satisfy $r(y)\ne0$, and use a signed smooth Fermi chart

\[
 X(y,t)=y+t\nu_+(y),\qquad t<0\text{ in the shell},\quad t>0\text{ in }G_+.
\]

Both signs lie in the same ACTUAL $G_-$ for a small enough chart. Write $u(y,t)=U(X(y,t))$. Because $u(y,0)=0$, the fundamental theorem of calculus gives the exact factorization

\[
 U(X(y,t))=t A(y,t),\qquad
 A(y,t)=\int_0^1(\partial_t u)(y,st)\,ds,
 \qquad A(y,0)=r(y).
 \tag{5}
\]

Shrink around a compact regular patch to make $A\ne0$. Put $B=A/p(X)$. Off $t=0$, $v=tB$, and $dt/t$ is real. Therefore

\[
 \eta=\operatorname{Im}\frac{dB}{B}
 \tag{6}
\]

extends smoothly and as a closed one-form across this patch. The circle phases themselves have the two limits

\[
 \lim_{t\downarrow0}\frac{v}{|v|}=\frac{r/p}{|r/p|},\qquad
 \lim_{t\uparrow0}\frac{v}{|v|}=-\frac{r/p}{|r/p|}.
 \tag{7}
\]

Thus a real zero factor removes the sign jump in the differential; it does NOT replace the normal-derivative phase by the incident phase. The tangential trace is exactly

\[
 \eta|_{T\Gamma_+}
 =\operatorname{Im}\frac{d_{\Gamma_+}r}{r}
       -k\,d\cdot d_{\Gamma_+}x
 =\operatorname{Im}\frac{d_{\Gamma_+}(r/p)}{r/p}.
 \tag{8}
\]

For completeness the normal trace also retains the plane. In the signed coordinates write $\Delta=\partial_t^2+H_t\partial_t+\Delta_{\Gamma_t}$. At the zero wall the PDE gives $U_{tt}(y,0)=-H_0(y)r(y)$, where $H_0$ is real. Hence

\[
 U=t r-\tfrac12H_0t^2r+O(t^3),\quad
 A_t/A=-H_0/2\text{ at }t=0,\quad
 \eta(\nu_+)=-k\,d\cdot\nu_+\text{ there}.
 \tag{9}
\]

Only the unnormalized phase differential has zero normal trace there. No Neumann condition on the normalized phase has been imposed.

If $\ell$ is a closed piecewise smooth curve on $\{r\ne0\}\subset\Gamma_+$, compactness gives a uniform small $\epsilon>0$ for which $B$ is nonzero over $\ell\times[-\epsilon,\epsilon]$. Applying Stokes to (6), or simply the nonzero homotopy of $B$ on this cylinder, gives for its normal push-offs $\ell_\pm$

\[
 \int_{\ell_-}\eta
 =\int_\ell\operatorname{Im}\frac{dr}{r}
 =\int_{\ell_+}\eta.
 \tag{10}
\]

The exact plane term integrates to zero. The common integer winding in (10) is not proved to be zero.

The inner wall is also complete and is not suppressed. For its ONE-SIDED actual fluid coordinate $X_-(y,t)=y+t\nu_-(y)$, $t\ge0$, the same calculation gives $U=t A_-$, $A_-(y,0)=q(y)$, and tangential phase $\operatorname{Im}(d_{\Gamma_-}q/q)-k\,d\cdot d_{\Gamma_-}x$ wherever $q\ne0$. This is a one-sided boundary limit only. There is no physical continuation through $D_-$; using the zero extension into the material would give no nonzero phase and would retain a surface source, not a homogeneous field.

These wall phases come from the full original source. With $\Phi_k(z)=e^{ik|z|}/(4\pi|z|)$, fact `a47c11bc04d476f2`, clause 1, gives

\[
 U(x)=p(x)-\int_{\Gamma_-}\Phi_k(x-y)q(y)\,dS_y
       \quad(x\in G_-),\qquad
 \int_{\Gamma_+}\Phi_k(x-y)r(y)\,dS_y=p(x)
       \quad(x\in D_+).
 \tag{11}
\]

The positive wall separation permits differentiating the first formula at $x\in\Gamma_+$, so

\[
 r(x)=ik(d\cdot\nu_+(x))p(x)
       -\int_{\Gamma_-}\partial_{\nu_+(x)}\Phi_k(x-y)q(y)\,dS_y.
 \tag{12}
\]

All of $q$, the unit-plane derivative, and the actual normal are retained. Tangential differentiation of (12) also differentiates that normal. No independent choice of $r$, no constant phase for it, and no sign of the complex integral have been supplied. Fact `ccec61f8b1a236b2`, §5 of its proof and its stated phase clause, in fact excludes constant complex phase of $q$ or $r$ on an open nonzero wall patch. That exclusion of a constant phase is different from a nonzero closed-loop winding; a varying but single-valued phase has zero periods.

## 4. All interior zeros and the safe domain for a continued phase differential

In the actual $G_-$, let $Z_G=\{U=0\}$. Define $S\subset Z_G$ to consist of those points with a neighborhood on which $Z_G$ is a smooth embedded hypersurface and the normal derivative of $U$ is nonzero. This is a DEFINITION of the regular simple zero-sheet set, not a claim that every zero is of this kind. On the shell its regular sheet portion is the $R$ of fact `184062570f94c998`; it can be empty. To check the analytic adjective in that fact's definition, at a simple sheet point choose a constant complex multiplier for which the real part has nonzero normal derivative. The analytic implicit function theorem makes its zero set a unique local analytic graph; the given smooth common zero sheet is this same graph. Define

\[
 K=Z_G\setminus S,\qquad X=G_-\setminus K.
 \tag{13}
\]

The set $X$ is open: near a point of $S$, (5) with a nonvanishing unit proves that every zero in a smaller chart is again in $S$. At each sheet use a local real defining function $t$ and $U=tA$, $A\ne0$. Formula (6) gives an extension of $\eta$. On overlaps the two extensions agree on the dense set $U\ne0$, and hence everywhere by continuity. They define one smooth closed real one-form $\widetilde\eta$ on $X$.

Equivalently the squared circle phase $(v/|v|)^2$ extends across a sheet as $(B/|B|)^2$. This squared phase is independent of the choice of signed defining function. On $X$, $2\widetilde\eta$ is its phase differential. Loops in $X$ that cross sheets may therefore have periods in $\pi\mathbb Z$; one must not assert $2\pi\mathbb Z$ for all such new loops. Loops lying in any original $C$ retain their original $2\pi\mathbb Z$ periods.

No physical sheet or source has been removed in this construction. Only the differential is continued through known removable sheet points. Every other zero stays in $K$. In particular $K$ contains all outer-wall critical points $r=0$, all interior rank-two zeros, all sheet intersections or nonregular strata, and any such zeros between the original outer wall and $F$. Some of these may admit further phase extension after a more detailed factorization; none is silently declared removable. The inner material is still excluded, and $q=0$ points remain unresolved for any proposed use of its one-sided boundary phase.

The compact-interior measure/stratification scope of `184062570f94c998` is not promoted to a wall theorem. Likewise the absence of additional critical-set mass in the amplitude measure of `a47c11bc04d476f2` is not a statement that these sets can be crossed by a single-valued phase. The phase form divides the current by $|U|^2$, which is a separate singular operation.

## 5. Exact conditional transfer and its consumer

Here is a sufficient EXTRA hypothesis on this same pair. There is at least one complete component $C$ in (1) with the following property:

**(T)** For every closed piecewise smooth $\gamma\subset C$, there is a finite oriented piecewise smooth two-chain $\mathcal A$ with compact image in $X$, and finitely many closed curves $\gamma_j^\infty\subset F$, such that

\[
 \partial\mathcal A=\gamma-\sum_j\gamma_j^\infty.
 \tag{14}
\]

The boundary is the signed singular-chain boundary; cancellation of internal faces is included. By Stokes on each piece, closedness of $\widetilde\eta$, and (4),

\[
 \int_\gamma\eta
 =\sum_j\int_{\gamma_j^\infty}\eta=0.
 \tag{15}
\]

This contradicts (1). Thus an independent proof of $T$ on one actual component would complete a finite original-pair contradiction. The witness-specific version is enough if a particular loop with the nonzero period in (1) has a chain (14). Nothing requires a smooth boundary of $C$, a global real phase on $C$, or an equal-data deformation in this argument.

One concrete wall-mediated version of $T$ would require BOTH of the following new geometric statements:

1. Every loop in one $C$ is homologous within $C$, by specified finite smooth chains, to a finite sum of inward push-offs of closed curves in the regular part $\{r\ne0\}$ of the original complete outer wall, with those inward push-offs contained in $C$.
2. Each corresponding outward push-off is homologous, through nonzero actual exterior points (or through the safely continued domain $X$), to curves in $F$.

The cylinders in (10) then join these two families of chains and prove (14). Connectedness of a wall patch or existence of a path from a patch to infinity does not give either homology assertion. In particular, a path transports one point; the whole one-cycle still needs its two-chain.

The precise two arrows are therefore

\[
 \text{original pair}\xRightarrow{\text{accepted e1a}}P(C)
 \quad\text{for every }C,
 \qquad
 \text{actual unit plane + EXTRA (T)}\Longrightarrow\neg P(C)
 \quad\text{for one }C.
 \tag{16}
\]

The transfer proof is complete CONDITIONAL reasoning inside this author probe. Its extra hypothesis is not established for the original pair. It is not a new accepted fact and is not the independent second arrow demanded by the assignment.

## 6. Critical wall points and interior nodal defects

These checks use only implications at points of the SAME actual field. They do not construct a free Helmholtz field, a new geometry, or a physical counterpair, and they do not assert the existence of any of the particular local types below.

### 6.1 A transverse critical point of the actual outer normal derivative

Suppose, conditionally, that $y_0\in\Gamma_+$ has $r(y_0)=0$ and that the real differential

\[
 D_{\Gamma_+}(\Re r,\Im r)(y_0):T_{y_0}\Gamma_+\longrightarrow\mathbb R^2
 \tag{17}
\]

is invertible. This is an extra local hypothesis, not supplied by CB. Formula (5) still defines the smooth $A$, but its value at $(y_0,0)$ is zero. The derivative of $(\Re A,\Im A)$ in the two tangential variables is invertible there. The implicit function theorem therefore supplies a unique small curve $y=y(t)$ of zeros of $A$, with $y(0)=y_0$. Moreover, the PDE identity $A_t(y,0)=-H_0(y)r(y)/2$ gives $A_t(y_0,0)=0$, so differentiating $A(y(t),t)=0$ yields $y'(0)=0$.

Thus the actual nodal set near this point consists of the outer wall $t=0$ and the curve $A(y(t),t)=0$. For sufficiently small $t\ne0$, the tangential real differential of $U=tA$ is invertible, since it is $t$ times the invertible differential of $A$. These are rank-two zeros in the actual fluid on BOTH sides of the original outer wall. They are not regular zero-sheet points, so they remain in $K$.

Choose an oriented tangential coordinate circle $\ell_\delta$ of small radius $\delta$ around $y_0$ on the wall. Write in these coordinates

\[
 r(y_0+z)=M z+O(|z|^2),\qquad \det_{\mathbb R}M\ne0.
 \tag{18}
\]

On $|z|=\delta$, $|Mz|\ge c\delta$, whereas the remainder is at most $C\delta^2$. For small $\delta$, the straight interpolation from $r$ to $Mz$ never meets zero on this circle. Its winding is therefore the winding of the invertible real linear map $M$, namely $\operatorname{sign}\det M$. This last value follows by continuously deforming an orientation-preserving real invertible matrix to the identity, or an orientation-reversing one to a reflection, without crossing determinant zero. Equations (10) and (18) then give

\[
 \int_{(\ell_\delta)_-}\eta
 =\int_{\ell_\delta}\operatorname{Im}(dr/r)
 =\int_{(\ell_\delta)_+}\eta
 =2\pi\,\operatorname{sign}\det M.
 \tag{19}
\]

The small normal push-offs are taken after fixing $\delta$, within the compact nonvanishing cylinder over the circle. This order does not assume a uniform cylinder through its center. Formula (19) shows exactly how a critical point can carry a period THROUGH the zero wall instead of annihilating it. If such a point occurs on the actual pair, every small inward push-off lies in some actual shell component. No assumption about which component, or about all components, is made.

It would be wrong to infer the same local structure at every critical point. Multiple factors, curves of zeros of $r$, nontransverse points, and higher degeneracies stay unresolved. In particular the accepted simple-real-divisor chart of e1a550f65eb9c368, under its extra nonzero transverse phase-gradient hypothesis, has a complex root displaced off the real fluid collar. That accepted local statement is not a universal vortex classification. Neither it nor (19) supplies (T).

### 6.2 Interior rank-two zeros and the measure-versus-period distinction

Suppose an actual interior point $x_0\in G_-$ has $U(x_0)=0$ and real rank two for $D(\Re U,\Im U)(x_0)$. Choose a two-dimensional affine slice through $x_0$ on which that differential is invertible. Taylor's formula on the slice gives exactly the estimate in (18), with $U$ in place of $r$. Consequently a small circle in the slice is nonzero and has phase period $+2\pi$ or $-2\pi$. Normalization by $p$ leaves it unchanged. This is a conditional calculation for the actual field, not an inserted local model as a new solution.

On that circle of radius $\delta$, smoothness gives $|\nabla U|\le C$ and $|U|\asymp\delta$. Thus $J=\Im(\overline U\nabla U)=O(\delta)$, whereas $|\Im(dU/U)|=O(\delta^{-1})$ in the tangential unit direction. The circle has length $O(\delta)$, so the nonzero period remains of order one. Vanishing volume or surface measure of the center/defect does not force the period to vanish. The same issue appears after dividing out a regular wall factor at (17).

This is why the accepted absence of additional amplitude-measure mass on critical sets does not remove them from a phase-transport problem. No critical point is assigned a measure atom here; the obstruction is a winding of a singular differential. We do not claim a rank-two point must exist: periods may also involve handles and other nonregular configurations.

### 6.3 What a punctured spanning-surface calculation would actually leave

Suppose a proposed spanning surface in $G_-$ can, under additional regularity and transversality assumptions on that surface and $K$, be punctured to give a compact two-chain $\mathcal A_\epsilon\subset X$ with boundary

\[
 \partial\mathcal A_\epsilon
 =\gamma-\sum_j\gamma_j^\infty-\sum_a\delta_{a,\epsilon}.
 \tag{20}
\]

Here the $\delta_{a,\epsilon}$ have the indicated boundary orientations and surround every removed intersection with the defects. Stokes gives the exact remainder

\[
 \int_\gamma\eta=\sum_a\int_{\delta_{a,\epsilon}}\widetilde\eta.
 \tag{21}
\]

No general estimate makes the right side tend to zero. Equations (19) and the interior rank-two calculation identify possible nonzero, scale-independent terms when those actual local hypotheses hold. Equation (20) is not asserted to exist for arbitrary singular $K$; where a finite puncture description is unavailable, the missing extension/chain is retained as such.

Regular internal zero sheets require no puncture for this calculation: (6) supplies the continued differential on both sides. Their common phase is the phase of their actual normal derivative. This includes a sheet whose two sides belong to the same global component. No side is deleted, and no source cancellation is confused with phase cancellation. If $R$ is empty, the argument still retains all of $K$ and all ambient cycles. It does not then infer that $U$ is nonzero in the shell.

If a proposed deformation instead reaches the inner wall, it has left the open chain domain $G_-$. Before a boundary Stokes limit could be used, all inner boundary terms would have to be justified; on regular pieces their phase trace is the actual $q/p$ from Section 3. Crossing the inner material or dropping this trace is not an allowed replacement for (14).

## 7. What BOTH complete connected walls add, and what they do not

Completeness pays real parts of this analysis. It makes the original shell bounded with zero trace on its entire boundary, which is needed for (1). It makes each shell component a globally bounded nonzero component, as in Section 2. It supplies the complete source equations (11) and retains both actual densities. Compactness gives uniform collars over closed regular wall curves. None of these statements turns a wall phase into the constant value 1 or produces a two-chain avoiding $K$.

Connectedness is a statement about the wall itself, not about the phase map on its punctured regular part or the first homology of $C$ or $X$. The admissible class explicitly permits handles. Even if a particular wall were simply connected, removal of critical points can create wall cycles; and even if its entire normal derivative were nonzero with zero periods on that wall, one would still need to show that those wall cycles generate the periods of a selected complete component. Components touching neither physical wall are retained in (1), but are not covered by the wall-mediated premise in Section 5.

There is a small, exact completeness check worth distinguishing from a vanishing theorem. If, additionally, all zeros of $r$ on the compact outer wall were isolated and transverse, they would be finite. Remove pairwise disjoint small disks about all of them. The one-form $\operatorname{Im}(dr/r)$ is closed on the resulting compact surface. Stokes, with consistently oriented disk boundaries, gives

\[
 \sum_{r(y_a)=0}\operatorname{ind}_{y_a}(r)=0.
 \tag{22}
\]

The orientation is that induced by $\nu_+$. Compactness and isolation justify finiteness: an infinite set of zeros would have an accumulation zero, contradicting its isolated character. Formula (22) is neutrality of the total index, not zero index at each point and not zero of a selected loop period. Cancellation between positive and negative indices is left untouched. The identical conditional calculation applies to $q$ on the complete inner wall if its zeros satisfy the same extra hypothesis. Without those hypotheses the finite-index formula is not substituted for the actual zero set.

The two separate neutrality identities, where applicable, give no cancellation of the individual terms in (21) for a chosen shell component. The full relation between $q$ and $r$ is already constrained by the original field and (11)–(12); no independent sign, range, or homological restriction on that relation was established in this probe.

Finally, even access to the unbounded nonzero component on the exterior side of one regular wall patch would give only pointwise access. A loop in a connected nonzero region need not be homologous to a far-field loop. Assuming that the exterior-side component contains $F$ is weaker than the second premise of the wall-mediated condition, and assuming only connected $G_+$ is weaker still because its zeros remain present.

## 8. Historical audit and attempted proof status

This is not a new phase-budget route. Actual source readings are recorded in SOURCE_READING_LEDGER.md.

- B01 C1_spectral_v1 already proves $\lambda_1<k^2$ and $\lambda_3\le k^2$ on its actual rough disagreement components, using two independent real fields and the positive first eigenfunction. Its proof was read in full here.
- C006 N_bridge_tests_v2 statement (A) and proof (P1)–(P3) already give uniform phase-energy pushforward, the whole phase form, and global roots according to the actual period subgroup $2\pi\nu\mathbb Z$. The indices are $2\nu-1$ negative and $2\nu+1$ nonpositive for the rooted family; the maximum three applies only to the unrooted family $\rho F(U/\rho)$. The statement, the complete phase block, and verification index were read. The later cup proofs were not used.
- C081 Part C's full relevant foundations and arbitrary-domain proof, including §§1–8 and the final Part C statement, were read. Its §8 already records that far-field phase triviality does not transport an interior loop across its zero separator. The present probe's additional diagnostic is the explicit regular-wall continuation (8)–(10), its actual source (12), and the remaining global condition (14), with all critical defects still present.
- N_REVIEW's rooted-phase correction replaces the overbroad shorthand in the previous max25 report. N25 remains unverified. No scope unique to N25 is needed here, so this consumer does not justify putting N25 through review.
- The accepted phase necessity used as a mathematical premise is e1a550f65eb9c368. The old source files and reviewer text establish historical scope and advice, not substitute fact-graph correctness.

The first direct attempt—move the loop through nonzero points to the far field—fails at the complete outer zero wall and boundedness of the global component. The second—divide out regular real zero sheets and use Stokes—has the valid local calculation (6), but stops at the missing global chain (14), the critical wall/internal/exterior sets in $K$, and possible ambient cycles. Trying instead to use complete-wall index neutrality yields only (22), not the individual vanishing needed in (21).

The logic stress test is deliberately limited to implications at actual points of this pair. No construction of a new physical obstacle/field was attempted. In particular, the calculation at an actual transverse zero demonstrates an obstruction IF such a zero occurs; it is not a counterexample proving that a CB matching pair exists. The general transfer assertion is unproved, not disproved by a fabricated physical example.

## 9. Feasibility decision and exact remaining input

**Negative feasibility result for this bounded probe:** the actual unit-plane asymptotic and completeness/connectedness of both original walls, as used and checked above, do not complete an independent second arrow. They pay the far logarithm and local regular-wall matching of phase differentials. The missing step is a global source/geometric statement forcing (T), or an equally adequate vanishing of every defect/ambient contribution for one complete original component.

This conclusion reports an unpaid proof obligation. It is not a theorem that the full CB hypotheses can never imply (T), not an example against uniqueness, and not a resolution of general N.

No better independent estimate with both a genuinely new supplied input and a finite contradiction chain was identified within this probe. Accordingly no second estimate is proposed for open-ended work, and no old positive-source, cosine-kernel, Green, or rooted-phase identity is rebranded as that estimate. Continued work on this specific transfer route is not recommended without a newly demonstrated actual input that controls the relative cycles and defects.

The short consumer file states the same two arrows. There is no new accepted fact, no pending verifier call, no helper, no mathematical computation, and no automatic next round. General N, X, CB, and SC remain separately OPEN. The authorized next allocation decision belongs to main, with the actual X-kernel/physical-consumer task retaining priority.
