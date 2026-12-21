# Analytic signed changes for the true pressure equations

## ST1. Result and issue with radial scale

Use the notation of E, the outer chapters F through N and U, and the constant-strip estimates of AS2–AS3. We keep the complete isolated doublet and the actual same-plane exterior of U. The new problem here is to permit **only a single jointly real analytic signed graph through the edge**, in a neighborhood of the full circle. The two signed arms cannot be independently patched or assigned different flat functions there. This is the regularity forced in a hypothetical match by B, M and N of the edge chapters under their hypotheses.

**Theorem SN.** At every sufficiently high fixed even grade $m$ the actual finite-grade solutions (U.12) of U9, with their strict low pivot conditions, can be approximated by solutions of the **same entire angular equations** $\mathcal F_m=0$ with a real analytic signed wall near the circle and a real analytic connected open positive arm. The fixed first six coefficients, the spectral and framing assertions and the strict real costs in U9 can be retained. The approximation can be as close as prescribed in any fixed finite smooth norms of the graph and frame, with convergence of the true pressures in any requested order $s$ for which U9 uses this grade. One may keep the nonrotation witness on the open positive arm. In particular one can take a sequence with $m\to\infty$ and errors as in (U.2), with analytic signed graphs on each member. This assertion concerns exact angular equations at **finite** radial grade on each member.

The proof gives a local linear response construction which is also applicable apart from this sequence. At a fixed grade the loss in angular frequency of the real graph norms is polynomial. On a small signed complex disk in a fixed chart the loss can be kept below the exponential supplied by a fixed angular strip. In contrast, using analytic versions of profiles of width $|n|^{-D}$ at angular frequency $n$ and continuing those particular profiles to a fixed complex disk could cost vastly more. We match their **responses**, not the profiles. This distinction is needed even with no requirement on the radius as the grade increases.

This chapter supplies the signed chart and the principal table estimate. SK constructs decaying singular tests. SR shows how to replace angular modes of the table by actual analytic shapes. The last chapter SN implements the nonlinear corrections. The statements are local on the real physical geometry, with all ports, retunings and normalization factors of a fixed real member allowed in the constants.

## ST2. The chart

Use F1 scaled coordinates $X,R_c,u,a$, so in particular $\xi=\sqrt2 X=u-a$. The full graph is parameterized near the edge over a fixed rotational reference by
$$
       R_c=R_0(\xi)(1+P(\xi,\theta)),\qquad
       a=A(\xi,\theta),\qquad u=\xi+A(\xi,\theta).
                                                                  \tag{ST.1}
$$
The reference has the fixed first six jets. The scalar $P$ has zero jets through six. We take $\xi$ signed, so $A=O(\xi^3)$ and $1+A_\xi$ stays away from zero in the collar. The first variation of the physical signed graph $h$ at fixed $u$ is
$$
               \dot h(\xi+A,\theta)=
                  \frac{R_0(\xi)}{\sqrt2(1+A_\xi)}
                                       \dot P(\xi,\theta).         \tag{ST.2}
$$
Only real graph representations are needed for the identity. The chart of the moved wall is analytic as a function of the scalar displacement even on a smooth background. On the whole positive reference use the vector $(0,Y)$, $Y=(y,z)/b$ in scaled units, for this scalar. Near and beyond any axial pole we use the regularized angular factors of SR. This vector need not be everywhere normal or transverse on the global surface. Real deformations are small ambient deformations of the reference and the chart is transverse where (ST.2) is used. On the negative side use (ST.1) and join the motions by a non-angular cutoff before the end of a fixed collar, away from the seam and the retuning region.

In the two quadrants take real coordinates $(S,T)\ge0$ and the additive chart of V1, with the two ray parameters given by the positive size of $\xi$. In the exterior for example
$$
      (p,q)=(u,a)=(S+A(S)+A(T),\ T+A(T)+A(S)).
$$
The angle is unchanged and the common angle argument is suppressed. In the chamber
$$
      (p,q)=(-u,a)=(S-A(-S)-A(T),\ T+A(T)+A(-S)).
$$
On the arm $T=0$ this gives the buried wall and on $S=0$ the reflected exposed arm. The charts have identity first jet. Their pullbacks, including angular shifts with a cutoff as in AS2, use fixed coordinates. They are uniformly invertible near the edge. The conjugated differential expression in these charts has constant leading part
$$
                 \partial_S^2+\partial_T^2+\partial_\theta^2
                                                                  \tag{ST.3}
$$
at zero. In fact $R_c=1$ there and F1 gives the lower scalar term and the variable angular coefficient. Use throughout the real two-phase pair and the full F1 operator, with the signs in K3.

At a fixed grade use the spaces $A_\kappa^j$ of AS2 in the core, and real norms elsewhere. Use fixed collars with buffers, with the constant translation near the edge cut off inside the region with these angular norms. We assume sufficiently many fixed derivative bounds as stipulated in the proof, independent of the running Newton index. All constants below can be chosen uniform for $0<\kappa\le\kappa_*$ if the same bounds, the low physical inverse neighborhoods and the scalar pivot margins hold. The E estimates in this chart apply by composing the finite expansions with the smooth additive substitution. One can also pull back the equation directly, with the same leading transverse operator on every shifted chart. At each order the new terms from the substitution involve only previous orders. The inverse formal substitution recovers the original free coefficients, whose finite expressions use (ST.1) and derivatives at zero. We use the original normalization of K1. This also proves the AS2 extraction and finite-norm analytic estimates for the new chart. Neither angular translation nor differentiation in the shape parameters requires taking a smooth compactly supported function at a complex value of $\xi$.

## ST3. Compact auxiliary table on the fixed parameter

In K2 take the independent finite signed moments, log moments and direct jets through the required orders, expressed as a vector $\mathcal V$ of angular functions. Equivalently these are the $P,U$ moment labels of K2 and the signed jet labels of that chapter, with the fixed vanishing prescriptions for the additional log powers. The basis velocity will be treated exactly and can be omitted here. We first change the prescription to that of a finite list of **scalar** profiles in $\xi$. Denote the new labels by $B(\theta)\mathcal V(\theta)$.

To define $B$, prescribe the ordinary signed jets of $\dot P$ through $m+3$ by (ST.2) and Taylor inversion at zero. This is a triangular transformation with nonzero diagonal and keeps the jets through six zero. For either arm let $x=|\xi|$ and $s=|u|=x+O(x^3)$. Then
$$
        \dot h\,ds=\frac{R_0(\xi)}{\sqrt2}\dot P\,dx .
$$
Expand $s^{-j}(\log s)^k R_0(\xi)/\sqrt2$ in powers and log powers of $x$ through order zero. The constant term convention for the integral with lower cutoff $s=\epsilon$ includes the change from $x=\epsilon$ to the exact inverse endpoint. This change is determined by the jets already prescribed: use $x(\epsilon)=\epsilon+O(\epsilon^3)$ in the elementary antiderivatives of the Laurent and log terms. The remaining integral of higher powers at this short interval has no constant. Thus the desired table of physical moments is a triangular linear combination of the corresponding scalar moments in $x$, plus known finite linear functions of the jets, up to the discarded positive powers. The diagonal is $R_0(0)/\sqrt2\ne0$ for every $(j,k)$. There are no higher log powers since $\log s=\log x+\log(s/x)$. Use all moment indices $0,\ldots,m$ and all the finitely many log powers of K2. Solve this triangular system for the scalar labels. This defines $B$ by finite jet operations on the current background, hence with closed-strip estimates through every specified fixed number of derivatives from finitely many graph derivatives. For the two arm values the fixed invertible change between signed moments and $P,U$ labels does not affect this reasoning.

For a single scalar label let $\psi_\delta(\xi)$ be the compact profile of K2 at scale $\delta$, formed in $\xi$ by the very same real dual construction. There are finitely many such templates at the given grade. They are supported in $|\xi|\le 2\delta$, smooth, polynomial of fixed degree near zero (on $|\xi|<c\delta$), and
$$
  |\psi_\delta|\le C\delta^{-1}(1+|\log\delta|)^C,\qquad
  |\partial_\xi^j\psi_\delta|
                  \le C_j\delta^{-1-j}(1+|\log\delta|)^C.         \tag{ST.4}
$$
The polynomial at zero is either zero or a single signed monomial with fixed coefficient. All constants in this use of K2 are fixed by the finite table. Each label can have its own scale. Indeed the finite part and prescribed moment operations are linear and independent of the support scale.

Let $\mathcal A$ denote the principal expression of K3 before the substitutions (L.1). In the new labels use the principal response of the scalar table, denoted $\mathcal A_\xi$. This can be computed directly by the forward moment and jet transformation, so
$$
                          \mathcal A_\xi B=\mathcal A.             \tag{ST.5}
$$
For one scalar label with amplitude $e^{in\theta}$ let $\mathcal E_{n,\delta}$ be the true linear response minus $\mathcal A_\xi$ on that input. The true response includes the retuning. For every prescribed integer $a\ge0$,
$$
 \left|\widehat{\mathcal E_{n,\delta}}(k)\right| e^{\kappa |k|}
     \le C_a\,e^{\kappa |n|}\,
          \delta^{1/3}(1+|k|)^{b_*}(1+|k-n|)^{-a},                   \tag{ST.6}
$$
where $b_*$ is fixed independently of $a$. Here $k,n$ are signed angular integers, unrelated to the physical wave number. In modal estimates we use the complex-linear continuation of the real derivative. For noneven input one may keep the differentiated bordered systems with independent matrix defect variables. Equivalently, at an even background project the input to its even part for retuning: the derivative of each entry of the even block on the odd part is zero by parity, since both modes are even. The three real controls solve the full block derivative to first order. Therefore the homogeneous differentiated equations used below do hold linearly for a single frequency. The final movements are real even throughout.

Here is the proof of (ST.6). For $a=0$ use (AS.1) and its proof directly with the scalar profiles. No angular derivative loss on the input is needed in this compact constant-parameter version. The physical arm term is a product of the undifferentiated velocity, current pressure and the conormal of the test. The error from discarding positive powers in the moment conversion is bounded by
$C\int_0^{2\delta}x(1+|\log x|)^C|\psi_\delta(\pm x)|\,dx$,
which is $O(\delta^{1/3})$. The finite cylinder terms are included as in K3, and lower errors are paired after transferring their fixed differential operators to the test. Thus all angular derivatives in the weak bound fall on the test or on background coefficients. The bulk term uses the $L^2$ bound of G2, AS3 from the boundary data of size $C\sqrt\delta(1+|\log\delta|)^C$ in $L^2$. This holds after the angular translation with the factor $e^{\kappa|n|}$. The physical derivative of the retuning parameters costs $C\delta^2(1+|\log\delta|)^C$ by the two individual pressure factors $O(x)$ in the Hadamard formula.

To get the separation factor take a translation $\lambda$ on the core with the same cutoff as AS2. Multiply each translated shape variation by $e^{-in\lambda}$. Its prescribed scalar trace there is now $e^{in\theta}\psi_\delta(\xi)$ independent of $\lambda$. In all differentiated equations this factor also multiplies the retuning derivative. The latter is computed by the real integral of the scalar trace times a smooth density $O(x^2)$, with the same bound after any fixed number of angular derivatives. Integration by parts on the real circle gives the preceding retuning bound with any fixed factor $(1+|n|)^{-a}$ needed for differentiating the phase. The phase-adjusted derivatives therefore have the same weak bounds after any $a$ derivatives with respect to the real part of $\lambda$, with an extra factor at most $\max(1,|e^{-in\lambda}|)$ on the shifted lines.

To verify this for the bulk term, use the shifted adjoint test for an arbitrary fixed $L^2$ forcing. Differentiation of the inverse identity gives bounded energy norms of the adjoint derivatives. The local $H^2$ induction in G2 and Y14 applies on successively nested slightly larger collars. The differentiated coefficients on the earlier $H^2$ solutions give $L^2$ right sides, the cutoff commutators use only first derivatives of the solution and the conormal traces stay bounded. In the explicit tests and discarded terms the additional derivatives act only on background factors. They add no derivatives on the character of the test and no radial scale loss. The same induction applies to lower response errors after transferring their fixed angular operators to the test. These arguments use sufficiently many fixed background derivatives for each $a$.

On a real translation the $k$th coefficient of the phase-adjusted error is $e^{i(k-n)\lambda}\widehat{\mathcal E_{n,\delta}}(k)$. The identity continues to the closed rectangle. Differentiation gives the separation powers. Choose $\Im\lambda=-\kappa\,\mathrm{sgn}(k)$. Converting back to $e^{\kappa|k|}|\widehat{\mathcal E_{n,\delta}}(k)|$ now costs at most $\max(1,|e^{in\lambda}|)\le e^{\kappa|n|}$. This proves (ST.6).

The same reasoning for the full response of a compact profile $e^{in\theta}H(\xi)$ gives
$$
  |\widehat{D\mathcal F_m[H e^{in\theta}]}(k)| e^{\kappa |k|}
    \le C_a e^{\kappa |n|}(1+|k-n|)^{-a}
                  (1+|n|)^{b_1}\|H\|_{C^{b_1}},                 \tag{ST.7}
$$
with fixed $b_1$ independent of $a$. Here the profile has zero jets through six and is supported entirely inside the translated core. Use the finite-order material extraction of AS2 instead of the weak pairing. The shape term with the phase removed is fixed. Every translation derivative on the forms hits the background coefficients or the end term just treated. For detail, the equations for the vector of translation derivatives through $a$ have the original operator on the diagonal, with differentiated coefficients on earlier components. On the inner collar the diagonal transverse part (ST.3) is unchanged and its translation derivatives vanish. The same strip recurrence of E applies component by component using the differentiated coefficients on the previous expansions and remainders at the same finite transverse and angular orders. Equivalently, the extraction with profile fixed is analytic in the translated chart inputs and outer form data in the finite norms of K4. Derivatives in those inputs have bounds by the inverse and Cauchy estimates, without increasing the order of the norm **on the profile**. The chain rule then needs additional derivatives only of the background. This proves (ST.7).
