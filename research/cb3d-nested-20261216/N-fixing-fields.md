# N268. Separating a moving class while retaining its correlated lower memory terms

Use the regular two-entry equations, distinct opposite germs, actual nonconstant projections and analytic identity calculus of NSC22-01, N256 and N258. This is a local unmarked result. On the full Lie space $\mathcal L$ partition vertices by proportionality of their coordinate velocity rows. Let $n$ be the number of vertices, $d$ the number of classes and $e$ the number of edges. Assume:

* No edge is within a class. Between any two classes with edges, all their edges contain a single fixed vertex of one of the classes. Choose that class to pay for the pair and that vertex as its center. A single edge permits either choice.
* For a paying class $I$ and opposite class $J$, and each **other** class $H$ with an edge to $I$, there is a field $Y\in\mathcal L$ fixing $I,H$ and moving $J$. This follows from independence of the three distinct rows on the Lie space. If there is no other neighbor class this condition is void.
* At each chosen center there is a nonzero memory defect on some member of $\mathcal L$. This holds in the balanced connected case with a free variation of N266, by a bracket with a moving control. No rank assumption on the cycle matrix is needed.

Then
\[
                           e\le n+d-1 .                                \tag{1}
\]
In particular one nonsingleton class is allowed, without requiring translations. We do not split the lower kernel coefficients at two proportional coordinates.

## 1. Supported variations and differentiation

Use $R_i(Z)$ for the defect of the Lie variation $Z$ at vertex $i$ as a function of two independent evaluation variables, using the individual kernels $K_{ih}$ of NSC22-02 §1. Work over the germ field. Choose a common scalar row $\ell$ nonzero on a nonzero leading coefficient at every center, possible from a countable dense set. Take $\mathscr S_I$ to be the tuples of defects at $I$ from variations having **zero** defects elsewhere and zero initial coordinate and current-input variations everywhere.


At any center $i$ in $I$ the image of $\mathscr S_I$ in the single scalar leg $\ell R_i$ has finite codimension in the space of all finite scalar kernel sequences, with no simultaneous freedom claim at centers in the same class. Indeed repeat N258 §1 for classes. The stabilized highest spaces split by class by spectral projections using a generic separating Lie field and one genuine control $D$ moving every coordinate. They need not be individually stationary inside a class; advancement to the next degree by the diagonal matrix of $Dx_i$ suffices. Raise the chosen leading coefficient at $i$ by brackets with $D$ to put its degree high above all fixed separating-field orders. Then bracket on the left by a field fixing a class at excess degree outside $I$ and moving every other class. The selected degree increases by one. Summed positive excesses over that **individual** degree outside $I$ decrease as in N258, until the degrees outside $I$ do not exceed it. Larger degrees within $I$ do not matter. Further brackets with $D$ give this at every higher selected degree.

Every maximum degree $h$ outside $I$ in the stable range is now an admissible simultaneous symbol there, even if some degree $l$ within $I$ is higher. Indeed use $l-h$ brackets with a field fixing $I$ and moving every other class, with $l$ the maximum. The other degree-$h$ coefficients are visible at order $l$, multiplied by the corresponding velocity powers. To return to $h$, invert advancement by $D$ and the classwise nonzero velocity ratios, which are constant **within** each other class as entries of the ratio diagonal. The class splitting therefore permits subtraction at order $h$ with zero degree-$h$ part in $I$. Descend to bounded order, preserving the chosen scalar leading term at $i$. Triangular elimination now gives arbitrary scalar sequences there modulo bounded low orders. On a linear section remove all remaining bounded errors outside $I$ and all current variables at a fixed finite-codimension cost. This proves the assertion.


Here is a further property of this space. For any fixed finite set of Lie fields $Y$ fixing $I$, there is a fixed $b$ such that
\[
       \mathscr S_I^+=\mathscr S_I+\{\text{all tuples of order }\le b
                                           \text{ at } I\}
       \quad\hbox{satisfies}\quad Y\mathscr S_I^+\subset\mathscr S_I^+ . \tag{2}
\]
Derivatives are at independent evaluation arguments. For a variation $Z$ representing an element of $\mathscr S_I$, use (1) of N258. On $I$, $Y R_i(Z)$ differs from $R_i([Y,Z])$ by bounded-order terms since $Y$ has fixed finite kernel order. Outside $I$, $R_j([Y,Z])$ has bounded order as $R_j(Z)=0$. The current variations of $[Y,Z]$ and its defects outside $I$ thus lie in a fixed finite-dimensional range. In that range choose a finite basis of data realized by such variations and fix their representatives in $\mathcal L$. Subtraction of those representatives leaves a variation defining an element of $\mathscr S_I$. The cost at $I$ has bounded order independent of $Z$. Take the maximum over this finite list of $Y$. The added low space is preserved by differentiating in any such $Y$, since the source positions in $I$ do not move. This proves (2). In particular it is immaterial how many derivatives are later taken in these fields. Merely using a bound on the defect order at each successive differentiation would not suffice.

## 2. Independence of the prescribed terms

Use the genuine control $D$ of §1 as time flow. At initial time prescribe the defects $B_i$ of the variations. Keep just the common scalar projection $\ell$ of all edge variations through time order $N$. As in NSC22-02 §2, the prescribed part in each row is the time derivative of
\[
               \sum_{i\in e}\sigma_{ie}\ell B_i(x_i(r),x_j(r)),
                         \qquad j\text{ the other end of }e,            \tag{3}
\]
with the initial defects held fixed. This uses the incidence coefficients of the original equations, not a direction-dependent change of basis.


Allow the independent spaces $\mathscr S_I^+$ at all classes. Suppose a row relation over the germ field holds on their sum. Select an edge with nonzero coefficient at maximum time order $h$. Write $I,J$ for its two classes with $I$ paying. Retain only variations in $\mathscr S_I^+$. The selected term at the center $i$ uses evaluation at $(x_i,x_j)$ with nonzero coefficient of $\partial_t^h$ since $Dx_j\ne0$. All other derivatives there have lower order in $t$.

For each nuisance class $H$ adjacent to $I$ other than $J$, choose a field $Y$ as in the second hypothesis, fixed in advance and included in (2). The derivative of a functional annihilating $\mathscr S_I^+$, holding the defect functions fixed, still annihilates $\mathscr S_I^+$ by (2) and the product rule. It differentiates scalar coefficients and moving evaluations, keeping all first evaluation arguments fixed. Evaluations facing $H$ have both arguments fixed. Divide by one nonzero coefficient of an evaluation derivative facing $H$ and differentiate by $Y$. This removes that term and creates no new evaluation derivative facing $H$. Repeat until those terms are gone. Previously removed classes remain absent.

At every step the selected highest pure opposite derivative facing $J$ increases in order by one and has nonzero coefficient, since $Yx_j\ne0$. No other term at that argument reaches that order. By the star assumption all terms remaining are now evaluations of just **one** scalar kernel sequence $\ell B_i$. Its allowed range has finite codimension by §1. Choose also a field fixing $I$ and moving $J$, included in (2), which exists by nonproportionality. Differentiate the remaining functional repeatedly in it. This yields infinitely many functionals on the single sequence annihilating the same finite-codimensional space.


These functionals are independent. Indeed use NSC22-01 §3 with the independent source variable $s$ in $K_i(X,t;s)$. Evaluation on all scalar sequences tests all Taylor coefficients in $s$ at $x_i$. The pure opposite derivative of order $l$ has a nonzero pole of order $l+1$ at $s=x_j$; $X$ derivatives alone cannot raise this order since the logarithmic surface is $s=t$. All other opposite arguments at the center are distinct, and the largest such pure derivative at our selected argument occurs just once in any nontrivial finite combination, in its last functional. This contradiction proves full row rank for the enlarged space. The low additions have fixed finite dimension, independent of $N$. Consequently the true prescribed terms have rank at least $e(N+1)-O(1)$.

## 3. The retained variables

For the same variations, the remaining scalar current terms through order $N$ are determined by the scalar current jets $\ell\delta F_i$ and one coordinate variation jet per class by the memory equation (3) of NSC22-02. To justify the latter reduction, a class identity $Zx_i=\lambda_{ij} Zx_j$ holds on **all** Lie fields, with $\lambda_{ij}=Dx_i/Dx_j$. It holds through all Taylor orders for variations transported by the $D$ flow. Indeed the derivatives of a transported variation applied to $x_i$ are obtained by repeatedly differentiating the base coefficients by $D$ and replacing the testing Lie field by its bracket with $D$ with the transport sign. Equivalently pull back the one-form $dx_i-\lambda_{ij}dx_j$ by the $D$ flow; every iterated Lie derivative annihilates the Lie space by the bracket formula. This proves the jet identity without postulating an actual multiparameter family.


Among these $(n+d)(N+1)$ variables the homogeneous system contains all simultaneous reparametrizations by time jets $\varphi$ with $\varphi(0)=0$. They satisfy the same class identities, have zero integrated defect in the memory variation equations, and contribute $N$ independent kernel vectors since the time velocity is nonzero. Thus
\[
              e(N+1)-O(1)\le(n+d)(N+1)-N.
\]
Taking the limit gives (1).

## Scope

No assertion that the actual terminal graphs have these class incidences or these separating fields has been made. In particular a pair of translated copies of an edge with both ends shifted can have exactly the same opposite evaluation after normalization, and a two-dimensional span of three distinct rows does not in general permit the nuisance elimination. A finite sparse count is not itself an integrated charge estimate, as illustrated by NGP40-forest. This analysis does not replace the comparison of the pure incident field with possible mixed illuminations.
