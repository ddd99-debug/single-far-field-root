# N394. Real angular jets on all forced initial segments

Use N392 and the least positive forward marked distance $m$ of N371. For **every** finite forward path from a genuine mark, include the first $m$ low steps (or the available steps if fewer). More generally include all consecutive low steps up to a vertex $j$ if each edge before or up to $j$ lies within $m$ forward steps of a previous marked vertex along the path, using the observed genuine marks. On these included steps the following assertions hold.

* The forward angular compositions from the initial input, the individual forward maps on the indicated determinations, and their local inverses are univalent on the deep caps (1) of N392 in the relevant input slot after decreasing the exponent. All have real asymptotic Taylor coefficients of every order, with the corresponding estimates for every fixed order of differentiation. They carry imaginary parts to the positive linear order. Derivatives of the forward maps at the respective tips are the limiting height ratios, at least $\lambda$ per step.
* At a typical marked input the bottom in the N392 charts may be used to test the survivor masses of **later** vertices too. At each included vertex, the mass in (1) below is doubly exponentially small in a power of $n$. An unrestricted later vertex may have nonzero such mass.

The proof uses actual holomorphic graphs. There is no assumption of physical analyticity through the omitted continuum.

## 1. The first possible loss and integrated heights

Use the simultaneous trial of N392. In the absence of the stated exceptions, a true death contains the input. If an included low slot is the first in the word surviving this death, the preceding slot is dying, with this new ordinary position as a genuine mark. Let the most recent strictly earlier marked slot be $i$, and the surviving one be $j$. If $j=i+1$ the dying slot has two ordinary opposites in distinct buffers, impossible. If $2\le j-i\le m$, slots $i$ through $j-1$ give a shorter directed marked return, again impossible on positive mass, by precisely the path comparison and minimality used in N371. All observed original marks are kept in the trial. Thus the included slots die on genuine input death.

For any chosen low word $w$, write $h(u)=\Im w(u)$ on the N392 chart, $r=e^{-n}$, and $\epsilon=\epsilon_n$ from that note. Set
\[
                 I_w(n)=\int_{-12r}^{12r} h(t+2i\epsilon)\,dt.       \tag{1}
\]
From the input first hit of depth $r$, run until meeting that horizontal line in the rectangle of half-width and height $r^{.995}$ or leaving by another side. The density of hits on the segment of (1) is at least $c/(r n^8)$, by N365 (1), half-plane hitting and the side subtraction $O(r^{-.995})$. Up to these hits the chart is actual by N392.

Continue the trial from hits on the segment. By optional sampling of the bounded stopped harmonic height, as in N367 §2,
\[
 I_w(n)\le C r n^8\left(\epsilon r^{-.92}
           +\exp(-\exp(n^\gamma))
           +\mathbf E[\,s_{w,\rm survivor};\,\text{segment hit followed by true loss}\,]\right).
\]
Here use the trial stops of N388, including its angular and fixed state stops, with bounded heights. One may include earlier charged stops using the bounded chart height. For future exits through the input side use half-plane comparison after the segment hit. In the expectation keep only genuine loss before these stops, taking height zero for a dying word and using the actual surviving low position otherwise. Thus for the included slots $I_w(n)\le\exp(-\exp(n^{\alpha'}))$ for some $\alpha'>0$.

## 2. Reflection, derivatives and graphs

Apply N367 §3 on the true chart to this estimate. Explicitly take the bounded harmonic extension of the imaginary part from the semicircle of radius $12r$ centered at $2i\epsilon$, zero on the base. Reflect oddly and translate the base to the real line. The original difference before translation at distance $t$ above the base has size $\le C I_w(n)/t$ by half-plane comparison. In the central disk the differentiated errors of order $q$ are bounded by $C_q I_w(n)t^{-q-1}$, with translation cost $C_q\epsilon r^{-q-1}$. Choose $0<b<\alpha'$ smaller also than the cutoff exponent of N392. All such errors, for each fixed $q$, are $\le\exp(-\exp(n^b))$ on $|u|\le5r$ above a bottom $\exp(-\exp(n^{b'}))$ for any fixed $0<b'<b$. Use the corresponding holomorphic function $P_n$ with real coefficients, anchored in real part at $ir$. Its zeroth-order error there and on this upper part has the same bound with slight exponent slack, by integration on straight segments.

The $P_n$ are uniformly bounded on $|u|<8r$ and $P_n-P_{n+1}$ has the indicated smallness on a disk of radius $r/10$ about $ir/2$ by chart coherence. Three circles enlarges this to a disk containing $|u|\le r/4$, losing only a fixed power of the smallness. Thus every fixed derivative of the difference has a summable bound on $|u|<r/6$ by Cauchy. The real Taylor coefficients at zero converge at the same reduced rate. All derivatives of each fixed order remain bounded uniformly there. Using these comparisons at a fixed number of larger scales gives the bounds on $|u|\le5r$ too. The constant term is zero by the original path and (1) of N388. At consecutive first-hit points or along the original path one can work at the larger scale $\lfloor .98 n\rfloor$, using the projected displacement and first-hit estimates. Vertical integration of the imaginary part gives the derivative at zero as the height ratio. Each elementary step has ratio at least $\lambda$ by order. In particular the linear terms of all these compositions are positive.

Uniform closeness of the derivative of the actual map to its positive limiting value on each convex truncated cap now proves univalence. The real approximants are univalent on enlarged full disks by the same argument. At a target $v$ in a truncated cap of slightly reduced exponent, their local inverses have imaginary part $\asymp\Im v$ by real symmetry and the derivative bounds. Use the approximation error on a disk of radius $c\Im v$ at this inverse, taking the enlarged input arc by a fixed factor. Rouché gives the true inverse, with errors bounded by a constant multiple of the approximation error since the approximant has a uniform lower Lipschitz bound. Higher derivatives follow by Cauchy with exponent slack. Individual step charts are compositions with these inverses. Formal Taylor inversion and composition are valid at every fixed order. The proof also applies to any word of length at most $m$ from any of the actually reached marked slots, without new input data.

The argument uses the incident-wave hypotheses of N392. The persistence of all earlier ordinary marks is important. If a dying block between a mark and a new survivor already has at least $m$ edges this proof allows the survivor term in (1). A real Taylor series of all orders in an angular variable is not a real analytic extension through the physical boundary.
