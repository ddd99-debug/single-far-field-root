# The joint angular inverse modulo finitely many scalar directions

## JI1. Fixed principal rows

Use [flow-joint-symbol.md](flow-joint-symbol.md), JS. For each finite list through grade $M\ge 60$ include all positive symmetric reentrant free degrees $m\in\mathcal S$ and all even positive chamber degrees. For the reentrant problem write $\gamma=\alpha=3\pi/2$, and for the chamber $\gamma=\beta=\pi/2$. The product in every row is calculated at the same fixed target and the same formal graph, retaining the ordinary, first-log and higher-log coefficients read by each control. Use the triangular Green rows of JS1 with the indicated pole choices. The outputs are complex functions of $\theta$ in the even real category. Every velocity label is a **real** function.

Denote a moment label by $(d,j)$ when it reads $s^d\log^j s$ in that product. Use each label once, common to the two appropriate slots of the principal map. In constructing the radial profiles one imposes zero values on the other entries in the finite power-log tables, as in RH4. In the nonlinear estimates use the weights
$$
             w_m=\max(14,m).
$$
The low labels through grade 14 have control weight 14, and each later label has control weight its own grade $m$. A label of weight $w$ used at scale $\ell$ has profile factor $\ell^{-w-1-d}$. Thus an output of weight $w_m$, after multiplication by $\ell^{w_m}$, has response at a selected moment of weight $w$ scaled by $\ell^{w_m-w}$. Here $s$ is the graph coordinate, and $\ell$ is the shrinking annulus scale.

Define the principal angular map $T$ by keeping **all** the responses of the low labels on the low rows through 14, and for each later grade only the responses to its own labels. We prove that no response to a later label on an earlier row has been dropped, in the formal products at the target. All contributions from low to higher weights, or between distinct increasing weights, gain at least one power of $\ell$ when present. The first positive degree above 14 in $\mathcal S$ is $46/3$. Noninteger negative branches have only integer shifts, so at the target there is no mixing between formal integer and noninteger rows. The claims here are about the formal negative branches. The regular parts of actual tests are dealt with in JI5.

**Claim.** The range of this principal map on the low rows has finite codimension in the smooth even outputs, independent of the size of the later list. More precisely there are finitely many continuous real linear functionals $\mathcal D$ there such that the map has a continuous right inverse on $\ker\mathcal D$, with finite loss of derivatives. The functionals can be taken independent and depend only on the fixed formal data, not on a completion of the interior layer. The later principal blocks have right inverses without scalar conditions, with a fixed finite loss independent of the terminal grade. The same holds throughout for the noninteger blocks. Constants may depend on the chosen finite list.

We use the following elementary angular fact. For any one of the finitely many real exponents $\lambda$ occurring in the low blocks, the operator
$$
                          \omega f'+\lambda\omega'f
$$
on smooth even functions admits such a right inverse modulo finitely many scalar conditions. To verify it work on $0<\theta<\pi$. At an endpoint with signed distance $x$ write $\omega=x b_0(x)$ with $b_0$ nonzero even. After the multiplier $f=|b_0|^{-\lambda}z$, the equation is $x z'+\lambda z=F$ with $F$ a smooth even multiple of the forcing. Use an even Taylor polynomial through any fixed order greater than $2+|\lambda|$. Divide each entry of degree $j$ by $j+\lambda$ when nonzero, setting a zero divisor coefficient to zero in the solution and requiring the corresponding entry of $F$ to vanish. For the remainder use $\int_0^1 t^{\lambda-1}F_{\rm rem}(t x)\,dt$. It converges and is smooth, with all needed estimates by Taylor subtraction. Continue the two chosen local solutions into the interval and impose agreement at one interior point, a scalar condition. This is sufficient even if free constants were fixed at zero. The operations give finite-loss estimates in every order and admit real linear extensions to arbitrary data by projecting out the scalar defects. Periodic even extension gives the result. For remainders of high derivative order the integrable weight is $t^{\lambda-1+j}$ after $j$ differentiations, so the orders lost need only be fixed independently of the requested smooth norm.

By (JS.3)–(JS.4) the map $(u,v)\mapsto G u+D_l v$ or $G u+E_l v$ has the same properties in the stated cases. First solve its bracket with $G$, then divide the remaining parallel component by $|G|^2$ in the real scalar product. At any step below, removing finitely many scalar defects means composing the corresponding functionals with the earlier solved expressions, all extended continuously and linearly. The total number of steps in the low blocks is fixed. Such extensions exist for every finite list of independent scalar functionals by choosing smooth representatives of a basis of their image.

## JI2. The five coupled rows through six

Begin with the two differences between the shared reentrant and chamber rows at $m=2,6$, in the JS1 normalization. All ordinary labels we shall use here have $d\le0$, so they cancel in both differences by JS3. Use the four positive log labels
$$
                         (2,1),\ (4,1),\ (10,2),\ (13,2) .
$$
With $X,Z_0$ the two control pairs in (JS.7), (JS.10), and $R_m=R_m^\alpha-R_m^\beta$, the difference equations with given right sides $f_2,f_6$ are precisely
$$
              d_{22}X+R_2^{\mathsf t}Z_0=f_2,\qquad
              D_{62}^{\mathsf t}X+R_6^{\mathsf t}Z_0=f_6 .        \tag{JI.1}
$$
Here all operators have real coefficients and act on each component. Since $d_{22}\ne0$ eliminate $X$. On $Z_0$ the remaining operator has order twelve with leading coefficient
$$
                            a_6-d_{62}a_2/d_{22}.
$$
This is a nonzero constant at sufficiently small $b>0$ by (JS.6), (JS.8). Indeed the product $d_{62} a_2$ has a nonzero limit and $a_6d_{22}=O(b^4)$. The order of the transposes does not change these top coefficients as all top orders are even. No scalar division by a first-log differential multiplier is used.

A scalar ordinary differential operator of order twelve on the circle with nonzero constant leading coefficient has a continuous smooth right inverse modulo finitely many scalar conditions. Use its fundamental matrix to solve the forced initial value problem and require the endpoint difference to lie in the image of identity minus the monodromy matrix. Choose a fixed linear inverse on this image into a complement of the kernel. This gives estimates at every fixed order with a fixed number of extra derivatives by the equation. The operations apply to the two components separately. Since the operator commutes with reflection, for even inputs average the periodic solution with its reflection. Evenness of the coefficients as an operator follows from the invariant graph jets and the Laurent and polynomial choices of JS. Recover $X$, then use JI1 to realize $X$ and $Z_0$ by the four real moments. This solves both differences modulo finitely many scalar conditions.

Subtract now the **entire** responses of these controls from all five rows. The two remaining shared pairs are equal. Use the ordinary labels in the order displayed below.
$$
 \begin{array}{c|c}
             \text{row} & (d,j)\\ \hline
                   2&(-2,0),\ (0,0)\\
                   4&(-4,0),\ (-1,0)\\
                   6&(-6,0),\ (-3,0).
 \end{array}
$$
The first pair has response $G u+D_{-2}v$. The next two have responses $G u+E_{-m}v$ at their own grade $m$. They have no earlier response by the absence of shift one. All responses on later rows are subtracted before solving those rows, using the full product. The ordinary labels do not change the solved differences. Thus JI1 gives the asserted finite-defect solution for the five rows.

## JI3. The remaining integral rows

For a grade $m=0\bmod4$, $m\ge8$, only the chamber row occurs. Use the three labels
$$
                        (-m,0),\ (3-m,0),\ (7-m,1).
$$
Their responses are $G u+E_{-m}v+(a_m/\beta)E_{4-m}w$ by JS2. Indeed the top log starts at shift four, with relative one zero and relative three the same regular calculation starting from degree $4-m$. There is no competing independent sine of that log power at relative two by alternating exchange parity. This includes $m=8$ with remaining degree $-4$. There is no lower response since at $m-2$ the possible shifts are one and five respectively for the second and third slots, with the latter having no log. For still earlier rows the log cannot have started and the first two labels have no contribution. The two transverse exponents in (JS.3) for $l=-m,4-m$ differ by $2/3$. By an invertible real change of the two inputs these give
$$
                            \omega X'+\omega'Y .                  \tag{JI.2}
$$
This map is onto all smooth even outputs. Choose $Y=A+B\cos\theta$ to make $\omega'Y$ equal the given output at the two zeros. The remaining difference divided by $\omega$ is smooth odd periodic, hence has an even periodic primitive. Choose $u$ for the parallel part. This inverse has fixed finite loss independently of $m$.

For shared $m=10,14$, use
$$
            (-m,0),\ (4-m,1),\ (3-m,0),\ (7-m,1) .
$$
The first two give independent parallel columns, with row factors $1,a_m/\gamma$. The other two give $E_{-m}v+(a_m/\gamma)E_{4-m}w$ on the two openings. Split the transverse pair by the same invertible two-by-two scalar matrix, solve the two resulting individual transports modulo finitely many conditions by JI1 and solve the parallel components. The new shift-four log label has no earlier response since its earliest permitted log at an earlier row would be at shift at most two. The same argument as before covers the other labels. This completes the finite low system, taking grades $8,10,12,14$ in order.

For every shared $m\ge18$ use the same two parallel columns. For the transverse columns take
$$
                 (4j+3-m,j),\qquad j=0,1,2,3.                   \tag{JI.3}
$$
The response at that row is
$$
                  c_{mj}\gamma^{-j} E_{-m+4j},\qquad
        c_{mj}=\frac1{j!}\prod_{i=0}^{j-1}a_{m-4i}\ne0 .
$$
For $j=0$ the product is one. To check it, the highest log $j$ starts at relative order $4j$, by successive application of (JS.5) to its preceding leading pole. Substitution of log polynomials in the radial equation, as in JS4, divides the new leading multiplier by $j$. At the powers used here every remaining leading pole has order at least six. The preceding multipliers use only orders at least ten. The next relative one is absent and the next relative three has (JS.2), since there is no further resonance in these shifts in the imposed parity. At an earlier shared or single row with index at most $m-2$ the selected log power $j$ would have to occur by relative order $4j+1$ at the latest. At $m-2$ this is the absent shift one of that log, and at smaller even degrees it is too early. For these checks all powers in (JI.3) are negative. Thus on the chamber side even in the presence of a degree-zero angular correction, the needed transitions use only strictly negative degrees. Alternating parity excludes a relative-two logarithmic resonance. No new response on lower grades is present.

After nonzero scalar normalizations, the matrix for the two pairs of arguments of (JI.2) is the evaluation at $j=0,1,2,3$ of
$$
                    \alpha^{-j},\quad j\alpha^{-j},\quad
                    \beta^{-j},\quad j\beta^{-j}.
$$
Indeed the exponent $(4-m+4j)/6$ is affine with nonzero slope in $j$. This matrix is invertible, since a polynomial of degree at most three vanishing with its first derivative at both $\alpha^{-1},\beta^{-1}$ is zero. We thus solve two equations of type (JI.2), and then both parallel components. The inverse has fixed finite loss. All labels in this section are distinct across the full system. For each log order the leading parallel indices have even $d$ and the shift-three indices have odd $d$. None of the high-grade entries in (JI.3) with $j\ge2$ has positive index $d$.

## JI4. Noninteger rows and the finite deficit space

For each $m\in\mathcal S\setminus\mathbb N$ use the three labels
$$
                          (-m,0),\ (2-m,0),\ (6-m,1).
$$
They are nonintegral, so there is no coincidence with the other labels. The computation (RH.3)–(RH.6) in these units gives the diagonal response
$$
                   G u+D_{-m}v+(a_m/\alpha)D_{4-m}w,
$$
where (JS.5) gives the nonzero multiplier also at these noninteger poles. In particular no radial resonance at signed degree $-2$ is invoked for them. The two transverse transports reduce to (JI.2) as above. Formal off-diagonal contributions can only occur between degrees differing by a multiple of four. At a smaller degree the only possible shift is two in the log slot, which has no log. Thus the low block on these rows is triangular and solvable, and the later rows have the stated diagonal inverse.

All constructions of the finite angular defects in JI1–JI3 may use fixed linear extensions of the inverses after each finite projection. They involve just finitely many smooth functions, set by the formal data of the target, and finite-order operators and integrals. Discard linear dependences among the total resulting functionals to obtain a continuous surjection
$$
              \mathcal D:\text{low row data}\longrightarrow
                                                    \mathbb R^h
$$
for a finite $h$, possibly zero. This is a sufficient defect list. It need not be minimal for arbitrary additional moment choices. On its kernel we have a smooth right inverse for all the low rows, involving only the low labels. In particular if $h$ further velocity columns have low-row outputs $B_1,\ldots,B_h$ such that
$$
                         [\mathcal D B_j]_{j=1}^h
                                     \ \text{is invertible},        \tag{JI.4}
$$
use the matrix to solve for the additional columns first, subtract the **entire** low-row data of those columns, then use this right inverse. Later rows in the principal map have zero such columns, as justified in the scaling estimates. The total fixed differential and integral losses of this prescription are independent of $M$. If the columns $B_j$ vary with uniform finite low margins and angular bounds $C_k Z^{k+d}$, $Z\ge1$, then inputs with bounds $L C'_k Z^{k+d'}$ give outputs with bounds $L C''_{M,k} Z^{k+d''}$ for another fixed excess $d''$. Indeed the scalar coefficients use fixed finite norms, and their products with $B_j$ cost only that fixed additional power. All other operations have fixed coefficients with a finite loss. In ordinary low norms the inverse is bounded by a fixed finite differentiated input norm when the indicated column bounds through that order are fixed.

## JI5. Absence of the selected powers from regular corrections

Here we check the local terms that might otherwise change this principal matrix. The regular correction to a singular test solves the homogeneous equation near the rim, or has residual vanishing to a sufficiently high prescribed finite order there. Its coefficients can be large. The following cancellations use their power-log positions alone. They concern the target regular factor. At nearby actual states the errors are estimated separately.

* Its product with the regular target normal starts at positive power. The only positive ordinary label is $4/3$. No regular branch in either sector can have this power after the product, since the free degrees start at $2/3$ and $2$ and shifts are integers. In the reentrant sector the noninteger positive log labels $16/3,8/3,4/3$ cannot occur. This is RH4, since the regular log starts at least four orders after its own branch and $16/3-2/3$ is not an integer. In the chamber the powers are integral.
* The positive integral first-log labels are 2 and 4. Neither sector has regular logarithms there. The reentrant regular branches with integer degrees start at 2, with the first possible log at 10 because $\Delta^{\rm sc}_2=0$. In the chamber a free second sine has a compatible next resonant correction by (JS.5), and a free fourth sine can first produce a log at eight. More explicitly each regular branch in the chamber may be constructed separately with the alternating parity of LM2. A new resonance of that branch can occur only at multiples of four relative to its start. Summing such branches accounts for all regular coefficients without supposing any symmetry of their respective amplitudes.
* The positive squared-log labels are 10 and 13. The reentrant integral regular branches have first possible second log at 14. A regular chamber branch has first possible second log at 12 from a free fourth sine, and no such log at 13 since relative one is absent. The target normal divided by $s$ has neither a log nor a relative-one term. Thus the corresponding products have zero readings. The noninteger reentrant branches and their products with the ordinary target have only noninteger powers, regardless of log order.
* The spectral retuning derivative involves products of two ordinary chamber normals at the target, starting at degree two without logarithms. Include all these ordinary powers in the zero moment table through the chosen high order. None is selected.

These conclusions include powers of logarithms written in any fixed normalization with lower log entries included in the moment list. They hold without any restriction on the incoming data of the transposed solves. This finishes the principal calculations. The finite columns in (JI.4) and the control of all remainder terms require separate arguments on real rooms.
