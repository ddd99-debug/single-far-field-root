# N390. Local isolation in the inverse marked state

Use NBS46-5 with a genuine mark at $a$ and an adjacent joint projection $c$ in the actual one-sheet interior problem. No minimum length, absence of low ties or finite charge is required. Use a regular type of its inverse equations (1), along with a specific choice of determinations, independent evaluation systems and analytic velocity formula. As in NBS46-5 take tests on an ordinary common final disk path at $c$. With probability one, **each actual inverse marked path is isolated among these paths by a neighborhood of its own terminal state** in this regular type. The state includes the regular memories with fixed normalizations. One may retain further slots as tests, but the conclusion of uniqueness then concerns just this inverse edge and its attached mark. In particular at a two-step shortest path, over the middle slot one can isolate both steps at once. The assertion is about actual limits in a separable normed space. There is no compactness assertion giving finite degree in a whole angular cap.

## 1. Uniform dependence backwards

Suppose a sequence of other terminal states of the indicated type approaches the state of one marked inverse edge. Use a sufficiently small regular ball about it. By the common persistence result NBS46-5 §3, on one final interval of positive duration all these actual inverse systems exist, in a common bounded buffered neighborhood, with exactly the same driver $D=(c,G(c))$ and with the same regular differential equations. Shrink that interval and the starting state neighborhoods to work in a convex ball. Include fixed arguments as state variables of velocity zero when needed. The proposed states may have been chosen using the whole path.

Here is a direct stability justification in the notation of NBS46-5 §2. On the common interval with that clock let $Z,\widetilde Z$ be a pair of the lifts and $L$ the maximum norm of their difference on an arbitrary compact subinterval $J$. If $L>0$, the enlarged system consisting of the two solutions and $W=(\widetilde Z-Z)/L$ has last coefficients
\[
           \int_0^1 DV_j(Z+s(\widetilde Z-Z))\,ds\, W .
\]
They and their first three derivatives are bounded independently of $L$ in the buffers with $\|W\|<2$. The extra derivative of $V$ is available by analyticity on slightly larger neighborhoods. For applying the simultaneous pathwise estimates there is no need to use a future-dependent $L$ in an Itô equation. Use a fixed rational upper bound in $(L,2L)$ as denominator, take all countably many such tests and use arbitrary compact restrictions on which the bound holds. Each ordered pair is available on common ordinary charts by the countable restart procedure there. Thus (4) of NBS46-5, with its uniform constants and time threshold, gives
\[
 \|(\widetilde Z-Z)_t-(\widetilde Z-Z)_s\|
                   \le 2 L C |t-s|^\alpha\qquad(s,t\in J)
\]
on all sufficiently short such intervals. If $L=0$ there is nothing to prove. Taking compact intervals increasing to a common short final interval and passing to the continuous limits gives
\[
          \sup\|\widetilde Z-Z\|\le 2\|\widetilde Z_*-Z_*\|
\]
there, by taking $2C|J|^\alpha<1/2$. In particular convergence holds at one fixed late ordinary time.

## 2. A fixed ordinary fiber

At that time the low argument $a$ of the limiting actual lift is interior to $D$. The nearby lifts have $a$ converging to it at the same value of $c$. On the reduced true set the fiber is discrete locally, without a component constant in $c$. Moreover one may avoid the countable critical and crossing values of $c$ on this common time interval. Thus the actual edge germs agree eventually. They agree also on the final interval by continuation. For the mark, its argument converges to the ordinary, separated value on the limiting lift at the fixed time. A nonzero pressure pivot gives local uniqueness there, or use ordinary uniqueness on the common projected tail. This contradicts the choice of distinct inverse marked paths. A different history giving the identical lifted edge and mark does not count as a new edge.

## 3. Use with disk exit laws

The isolating tests can be chosen from a countable basis in each of countably many regular types, using the specified normalizations of the independent primitives. The existence of a germ in such a ball and the existence of two distinct ones are shortening-invariant measurable tests by N361 and NBS46-5. When there is exactly one, its terminal disk angle is measurable by the same argument, using a countable basis of arcs for the output. Thus in a neighborhood of an observed inverse state the other angular endpoint is a function of the input angle on a measurable set of full density there, for a.e. such path, by the disk tail argument and differentiation of length. In applying this conclusion to fresh trials require that they keep that type and the terminal state ball. For two end marks on a path of length two take the intersection of the two corresponding sets over the middle angle. It has density one at a.e. observed middle angle by imposing all these countable tests simultaneously.

The proof needs that a limit state to be isolated is itself realized on this common path. It gives no isolation in the opposite projection when that projection lacks the proper mark, and no claim of analytic continuation of a disk angle map. For the inverse system the entrance of the true wave, ordinary exclusions and nonextension is exactly as in NBS46-5. Equations with freely assigned formal drivers and a dense set of allowed initial states would not yield §2.
