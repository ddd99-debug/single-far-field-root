# N361. Two real ovals force infinite marked reach or a finite incidence excess

Assume the original true two-oval hypotheses of NBS46-2, $L\Subset K^\circ$, one disk, the reduced charged normalization $S$, the ordinary mark theorem and $|M|>0$ from N291. Allow infinite total charge and low ties. Use two copies of the disk terminal **path** space (colors $x,y$), up to shortening a final segment in disk time. A joint edge is an actual lift through $S$ ending on the circle in both slots. A mark is a similar lift ending on the circle only in that color. Use conformal time change with times measured from death. Retain lifts up to agreement on some final segment. Connect by finite walks of joint edges in either direction. Use $\beta=2\pi\mathbb P_0$ in each disk.

**Necessary condition.** On a positive measure set of paths reaching a mark, one of the following occurs.

1. Infinitely many distinct marked vertices can be reached.
2. Some reached nonempty finite diagram has $e+r\ge 2n$, with $e$ joint edges, $r$ marked vertices and $n$ vertices.

More precisely, if (2) fails almost everywhere, one cannot select a nonempty finite set of vertices on almost every component reaching a mark by measurable tests invariant under shortening and rerooting. This applies even at infinite branching and with zero individual prices at both ends.

## 1. Simultaneous paths

Use NGP40-01 §2, NLT43-1 §§1–2 and NBS46-1. List all lifts by rational positive remaining times, countable ordinary charts and continuation, testing success to death. Delete duplicates of the same final germ. Repeat at each reached projected path. Agreement on some final interval in the same clock is testable on rationals, clock changes are measurable integrals on ordinary charts, and critical and intersection values are polar. Every finite walk can be realized on some sufficiently short common segment since there are only finitely many successive time changes. Thus the set of lifts and walks is intrinsic under shortening, though its enumeration need not be.

Null tests invariant by shortening transfer from the disk to all component laws and conversely. Use all finite compact restrictions exhausting $\nu=-\Delta m$, $m=\min(-\log |x|,-\log |y|)$, covering each charged component. Indeed a disk null test has probability zero from all interior starts by harmonicity and one completes projections as in NBS46-1. Conversely for an $S$ null test use its zero probability at every ordinary start on its component and lift from countably many interior restarts. These restarts can use rational elapsed times in the available segment with all inverse charts, without conditioning on the future. Equivalently use the positive compact-source potentials and occupation in NGP40-01. In particular inputs having some neighbor satisfying a disk null test form a null set, and one can iterate throughout finite reach.

Distinct vertices of the same color reached from a common input have distinct terminal angles almost surely. Test two finite walks from countable elapsed-time restarts using ordinary local fiber products. The difference of the resulting disk coordinates is bounded holomorphic. Unless identical, it cannot tend to zero at common termination by the planar polar point test, including a finite time change. An infinite Brownian clock would contradict boundedness. One may restart off isolated zeros. Identical coordinates give identical terminal paths after time change. The same comparison gives ordinary uniqueness together with NLT43-4, and reduced germs have no duplicated presentations. Thus color and angle strictly order any finite selection.

A measurable indicator invariant under shortening is a function of the exit angle almost surely by the harmonic tail argument. Write $E$ for finite reach of a mark, including zero steps, and for its angular representative. The two representatives agree by exchange and are conjugation symmetric. Then $|E|\ge |M|>0$ in unnormalized length. Both ends of a joint path belong to $E$ or neither does, for all compact-source laws. Ordinary paths all belong.

## 2. Lower budget and upper comparison

Let $Q_E$ be the terminal mass of these edges and marks from $\nu$, counting each lifted path once. From $u=P1_E$, $U=\max(u(x),u(y))$ we get
\[
 Q_E=\int U\,d\nu+\int m\,d\Delta U\ \ge\ 4|E|.
\]
Indeed $U$ has this terminal indicator. Use the Riesz identity first for compact restrictions $\nu_j$ and their minimal potentials $v_j$, then monotone convergence as in NBS46-2. Each real oval gives at least
\[
 2\int_{\partial O_i}(u|\partial_n s|+s|\partial_n u|)\,d\ell
 \ \ge\ 2\int_{\partial O_i}(s\partial_n u-u\partial_n s)\,d\ell
 =4\pi u(0)=2|E|,\qquad s=-\log|z|.
\]
This uses both genuine jumps and is strict for $0<|E|<2\pi$ by NBS46-4.

For either color let $f$ be any bounded nonnegative measurable incidence test invariant by shortening, zero outside $E$, whose sum over the entire list is at most $0\le C\le2$ at almost every disk path. Its integral over terminal incidences dying in this color is at most $\int C\,d\beta$. Restrict first to $f\ge 1/l$ giving at most $2l$ terms. Apply the final-window occupation argument of NGP40-01 §2 using $v_j\le m\le s$ in this projection. At each remaining time count only germs already present. The disk sum has terms $(v_j/s)f$ and is bounded by $C$ even before passage to the limit. The lifted side with denominator the window length tends to the restricted terminal integral since lifetime in this projection is positive. Let $l,j$ increase. This includes incidences that cannot individually be selected by invariant labels.

## 3. Allocation on countable rooted components without an invariant enumeration

Suppose (2) fails almost surely on $E$ and the indicated selection exists. Choose one root by color and angle from the selected finite set. If (1) fails almost surely such a selection is just the set of marks. The root indicator is a disk tail test. Its total measure $R$ in the two copies is positive, since otherwise its finite saturation would be null by §1.

Give every marked vertex its unit mark. Reserve one extra unit at the root. For each joint edge allocate a single unit to one of its endpoints with remaining capacities
\[
                         2-1_{\rm mark}-1_{\rm root}.
\]
Ignoring measurability this is feasible. For any finite edge set on $n$ endpoints the sum of capacities is at least its size by $e+r\le 2n-1$. Match to the available slots by finite Hall, then use compactness of the orientation product to impose all constraints simultaneously. Each capacity constraint is closed since tested on finite subsets.

To obtain measurable **fractions**, start with any actual segment of an edge and a designated incidence. Reach the selected root by the first successful walk in an enumeration from this input. This supplies a root path in its own plane clock on some positive terminal interval. For integer $j$ use exactly the final $2^{-j}$ units of this root path when available. From this restricted path alone run the deterministic countable listing of the whole component, including marks, and choose an orientation by successive first feasible choices in the list. Feasibility with any finite prefix fixed is a countable test of finite feasibility by the same compactness. One can use a fixed color order for the two choices. The component is fully recovered at every available window, since each finite walk is present on some shorter interval. Read the fraction $a_j$ at the input incidence. Use any bounded fallback in $[0,1]$ at unavailable windows, and zero outside the good components. These tests are measurable on presented paths.

For any two presentations of a given incidence the sequences agree eventually. Indeed the two root paths then agree on a terminal interval, giving exactly the same listing from each shorter window. The same applies to the two presentations at the opposite incidences and to any fixed finite set of incidences at a vertex. Thus the opposite fractions sum to one eventually and the capacity bound on each finite subset holds eventually. No common starting index for the countable list is required.

Take a single subsequence along which Cesàro averages converge almost surely on the mixture of all normalized nonzero compact-source restrictions of terminal joint paths, using both incidences as inputs. For clarity take a weakly convergent subsequence in $L^2$ and from its weakly null differences select terms whose inner products with all earlier selected terms have absolute value at most $2^{-j}$ at step $j$. The squared norm of the averages of these differences is $O(1/N)$. Convergence follows almost surely along squares by summability and then along all indices by boundedness. Use the **liminf** of these averages as the fraction everywhere. It is invariant under shortening by eventual equality. At almost every terminal joint path in $E$ the two fractions sum to one, by convergence in both slots. On disk paths the liminf suffices for every finite capacity inequality by superadditivity of liminf for finite sums. Exhaust finite subsets to obtain the full capacity inequalities. This does not assume that pullback to the disk preserves an infinite collection of individually null prices.

Assign the mark test one at its only incidence. The comparison of §2 on both colors now gives
\[
                        Q_E\le 4|E|-R,
\]
a contradiction. In particular, no infinite collection of invisible branches in a rooted sparse system can supply the missing mass.

## 4. Limits of this obstruction

A tree automatically obeys the strict bound, but an infinite set of marked vertices need not have a measurable distinguished member. The construction needs a common root, or further structure replacing it. It also does not establish the hypotheses of the true-germ rank theorem N256. Neither general continuation nor purity is deduced from the two-oval budget. Dependence on the given experiment is through the actual correspondence and the hypotheses making its ordinary positions unique. Mixed examples are not excluded by an unproved application of those hypotheses.
