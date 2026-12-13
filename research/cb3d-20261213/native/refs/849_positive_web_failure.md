# Complete conormal matching forces the continued pressure on the entire inner plate

## Statement

Let \(D\) be a fixed original real-analytic outer solid with boundary \(\Gamma\) and true total \(U_D\) for \(e^{ikd\cdot x}\). At a sufficiently small fixed inward distance let \(\Sigma\) be the connected parallel real-analytic wall, let \(S\) be its collar to \(\Gamma\), and set \(f=U_D^{\mathrm{cont}}|_\Sigma,\ q=\partial_{\nu_D}U_D|_\Gamma\). Take this collar inside the analytic Cauchy continuation and with lowest Dirichlet energy above \(k^2\). Let \(T\) take Dirichlet data on \(\Sigma\), zero on \(\Gamma\), to the conormal on \(\Gamma\) for the collar Helmholtz equation. Then \(T f=q\).

For every distribution \(g\) on \(\Sigma\),
\[
                            Tg=q\quad\Longleftrightarrow\quad g=f .    \tag{1}
\]
In particular a fixed plate with a positive-area hard web cannot give exact equality by distributed ports, irrespective of their count, density, routing, impedances or upstream complex phase control, if its realized input trace is a function vanishing almost everywhere on that web. This excludes all finite genuine samples in [the dense hard-port construction](./2026-12-02-dense-hard-ports-full-conormal-approximation.md) already at the fixed analytic collar where their fluid trace is taken, provided the smoothing retains part of the web there. A real displacement of the web does not remove the local obstruction wherever the displaced hard material remains reachable through the corresponding nonvanishing continuation region, as detailed below.

Write \(Q_\beta=\Re(e^{i\beta}q)\), and let \(m=\min_{\beta}\|Q_\beta\|_{L^2(\Gamma)}>0\). Suppose \(g\in L^2(\Sigma)\) is supported in a set \(A\subset\Sigma\) of positive area and \(\|Tg-q\|_{L^2(\Gamma)}\le m/2\). Then
\[
    \inf_{\beta\in\mathbb R}
        \|\Re(e^{i\beta}g)\|_{L^2(A)}
                             \ \ge\ \frac{c(D,k,d,S)}{\sqrt{|A|}} .    \tag{2}
\]
For any finite complex measures \(\mu_n\) on \(\Sigma\) of uniformly bounded total variation, \(T\mu_n\to q\) in \(L^2(\Gamma)\) implies \(\mu_n\rightharpoonup^* f\,dS_\Sigma\). This determines the required spatial distribution, including its two phases, even when the actuators become dense. The strongly approximating smooth original pairs and their limiting weak density do not yield a finite exact pair.

## Proof

The fixed two-boundary collar Dirichlet problem is uniquely solvable at this energy. In the interior it solves the homogeneous equation with input distribution \(g\) on \(\Sigma\) and zero data on \(\Gamma\), for example by transposition or the Dirichlet Poisson kernel. It is smooth up to \(\Gamma\), and has its prescribed distributional boundary trace on \(\Sigma\). For detail this is first the ordinary smooth Dirichlet solution and then its extension to distributional boundary data by the local Poisson operator on smooth charts; its boundary limit against smooth tests is the identity. The two boundaries are separated, so the map \(T\) has a smooth real kernel on \(\Gamma\times\Sigma\). If \(Tg=q\), subtract the genuine analytic continuation of the outer field. The difference has zero Cauchy data on \(\Gamma\); local extension by zero and interior unique continuation make it zero throughout the connected collar. Its lower trace is \(g-f=0\), proving (1).

The function \(f\) is real analytic. It is nonzero: if it vanished, the nonzero original continued field would be a Dirichlet eigenfunction on a collar whose first eigenvalue exceeds \(k^2\). Equivalently use \(f=-h\,\partial_{\nu_D}U_D+O(h^2)\) at sufficiently small inward distance \(h\). The zero set of a nontrivial real-analytic function on this connected analytic two-surface has surface measure zero; apply this to a nonzero real component of \(f\). Consequently \(g=f\) cannot hold for any measurable trace zero on a positive-area portion. In a finite smoothed realization one may leave open unperforated subpatches of the fixed plate unchanged during local rounding, since all mouths are finitely many disjoint small disks and the wall controls lie in the deep room. This gives the strict mismatch directly. The argument applies for a general analytic outer reference with enough space for the geometric construction and does not use sphere uniqueness.

There is a related local test for a displaced web. Pick an outer regular patch with \(|q|\ge c_0>0\), and a compact subpatch therein. The analytic continuation obeys \(|U_D^{\mathrm{cont}}(y-t\nu_D(y))|\ge c_0t/2\) for all \(0<t<h_0\) on it, by the Taylor estimate after shrinking \(h_0\). If a proposed strict inner solid meets one of those inward normal intervals, use its *first* material hit on the interval. Up to this point the interval stays in the inner fluid and the analytic continuation of the true outer solution exists on its neighborhood. Under equal columns the inner field equals that continuation, first outside and then along the open interval by overlapping free balls. Its continuous zero trace at the first hit contradicts the positive lower bound. Thus every such inward normal interval must stay entirely fluid. This conclusion requires only a single hard material hit on the specified regular patch and does not assume that the displaced plate is analytic.

For (2), each \(Q_\beta\) is nonzero: a zero real combination of the outer conormals on the wall gives zero Cauchy data of that physical quadrature, contradicting the standing-wave part at infinity. Compactness of the phase circle gives \(m>0\). The real kernel \(T\) commutes with taking quadratures. Hence
\[
   \Big|\int_\Sigma \Re(e^{i\beta}g)\, T^*Q_\beta \,dS\Big|
      =\big|\langle\Re(e^{i\beta}Tg),Q_\beta\rangle\big|
      \ge \|Q_\beta\|_2^2-(m/2)\|Q_\beta\|_2
      \ge m^2/2 .
\]
The real smooth functions \(T^*Q_\beta\) have uniformly bounded supremum norm. Cauchy–Schwarz over the support \(A\) now proves (2). For the measure assertion, any weak-star limit has the same image under the smooth kernel by testing against smooth functions on \(\Gamma\). Thus its image is \(q\), and (1) identifies it with \(f\,dS\). Weak-star compactness on bounded subsets of the measures on the compact metric surface gives the conclusion for the entire sequence.
