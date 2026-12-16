# NRM40-2. Crossed exterior continuations and the entire diagonal increment

**Additional geometric hypothesis.** In the setting of N264 pull the second field back and divide by the comparison constant, writing the two unweighted fields locally as $U_i=H_i+W_i$. The centers are entire. Let $U$ be their common germ at $(x_0,t_0)$, with $x_0\ne t_0$. Suppose there are disjoint compact stems, one from $x_0$ to a large positive real $p$ in $D_1$ and one from $t_0$ to a large negative real $q$ in $D_2$, with disjoint outgoing positive and negative rays from $p,q$ avoiding the earlier stems apart from their attachments. One can replace these remote rays by an outside isotopy. In this note existence of the stems for every comparison component is **not assumed**.

On the crossed continuation starting in these two directions, let $X$ be a large positive circuit of $x$ around the entire compact core and the fixed $t$, and let $T$ be the analogous circuit of $t$ around the core and $x$. Write $Z$ for simultaneous positive rotation about the core, in the remote configuration. Operators on germs act on the left. The diagonal meridian $C=Z^{-1}XT$ (conjugate to a small positive meridian) satisfies
\[
       J=(C-I)U,\qquad J+XJ=J+TJ=4(H_2-H_1).                       \tag{1}
\]
In particular in the nontrivial alternative of N264 this mixed determination necessarily has a nonzero logarithmic diagonal increment, with an explicit entire part determined by the original pure plane and its true continuous angular correction. This does not force a logarithm on either of the original unmixed products.

## The two exterior actions

Use the weighted equation of N129 on disjoint tubes of the stems, with the true $U_1(x,t_0)$ horizontal trace and the true $U_2(x_0,t)$ vertical trace, starting with compatible square roots. At any compact stage the double Volterra series gives unique continuation on the tubes. Fix a disk of radius $R$ containing the earlier stems, their endpoints, and both omitted sets in its interior. Extend to the base $x=a,\ t=-b$ with $a>b>R$ by the rays. This mixed continuation persists along every path in
\[
                 |x|,|t|>R,\qquad x\ne t .
\]
Indeed move the end pieces of the two stems by simultaneous cutoff translations supported outside the closed disk as in NRS-8. The horizontal and vertical data separately continue on the resulting arcs, with the original anchors fixed, since these arcs stay in their respective domains. Local uniqueness on overlapping tubes gives continuation. No claim of a single-valued branch on this configuration is made.

For the first action increase $a$ to any sufficiently large value, circle and return with $t=-b$ fixed. The horizontal mark moves around $D_1$ with true opposite $t_0$, hence changes $U_1$ into $2H_1-U_1$ as a full germ. Along the fixed opposite stem to $-b$ the same identity holds by analytic continuation. For precision, the family of germs for $x$ moving on this remote circle and $t$ moving from $t_0$ along its stem is obtained by keeping disjoint the original end path for $x$ and each initial subpath for $t$. If the $x$ path develops self-intersections on return, one may transport it by an isotopy fixing the entire $t$ stem. Thus continuation on the parameter rectangle compares the result after the loop at $t_0$ with that after the loop at $-b$. This yields $XU=2H_1-U$. For $T$ extend $t$ on the negative ray past $-a$, circle farther out and return. The analogous argument gives $TU=2H_2-U$.

## The remote braid

The inclusion of the remote configuration into the configuration of two distinct nonzero complex numbers is a homotopy equivalence. Indeed multiply both coordinates by a common positive continuous factor depending on $\min(|x|,|t|)$ to put them outside the disk, and interpolate between that factor and one. In coordinates $(x,w=t/x)$ the latter space is $\mathbb C^\times\times(\mathbb C\setminus\{0,1\})$. Simultaneous rotation is central. The $X$ circuit has $x$ winding one and $w$ one negative small circle about zero. The $T$ circuit has $x$ winding zero and $w$ one positive large circle about zero and one, approached and left along the negative axis. Removing the central factor from their product leaves a conjugate of a positive circle about one, as is seen by cutting the large circle into the two small positive circuits. The two possible orders differ here by conjugation.

At a remote diagonal, after any chosen stem of this meridian, the logarithmic expansion in NRM40-1 §2 applies. In fact one can simultaneously move two close endpoints by a common translation on a disk of radius independent of their separation, while the incoming stems remain disjoint and the earlier anchors stay fixed. This gives the same fixed-size $z$ disk for the Cauchy data used there. Hence $(C-I)^2U=0$ after continuation back.

Write $D=H_2-H_1$. The actions above give $XTU=U+2D$. All circuits fix entire functions. Centrality shows
\[
           0=(C-I)^2U=(Z^{-1}-I)^2U.
\]
Thus $K=(Z-I)U$ satisfies $ZK=K$ and $XK=TK=-K$. As $J=2D-K$, this proves (1). By N264 the prescribed unit plane and the nonvanishing smooth angular part of the center imply $D\ne0$ for a nontrivial affine comparison. In particular an argument requiring this crossed branch to be regular must prove additional compatibility.

## Countertest with actual physical traces on the two arms

The remote actions alone cannot yield a contradiction. Start with any two genuine exterior solutions with their own centers, for instance the solution for a true axial body and its nontrivially shifted copy in N264 coordinates. Use $p>0$ and $q<0$ already remote. On the two rays prescribe the weighted data
\[
 \sqrt{x-q}\,U_1(x,q),\qquad
 \sqrt{p-t}\,U_2(p,t)+c,\qquad
 c=\sqrt{p-q}\,[U_1(p,q)-U_2(p,q)] .
\]
The constant matches the corner. The mixed solution exists off the remote diagonal by the same disjoint-stem construction. Its $X,T$ actions have exactly the two prescribed centers.

In detail, subtract $\sqrt{x-t}\,U_1$ from the weighted solution. The horizontal trace of the difference is zero. For $x>p,\ t<q$ its Riemann formula consists only of the regular kernel against the derivative of the vertical data difference on $[t,q]$, with oriented integration from $q$ to $t$. In N129 the kernel argument for a source $(p,s)$ is
\[
              (x-p)(s-t)/((x-t)(p-s)).
\]
It is nonnegative and as $x$ goes to positive infinity it tends uniformly to $(s-t)/(p-s)$ on this fixed compact interval. On a sufficiently large full $x$ circuit it therefore stays in a common simply connected neighborhood of the nonnegative finite interval avoiding $-1$, with the regular germ at zero. The remaining factor in the series of N129 is entire and single-valued. Thus this weighted difference has no change around the large $x$ circuit. Dividing by $\sqrt{x-t}$ reverses its sign. This proves the asserted $X$ action. For $T$ subtract the second weighted solution. The formula has only the horizontal derivative integral and the corner term $cR$. The argument for $(s,q)$ is $(x-s)(q-t)/((x-t)(s-q))$, tending to $(x-s)/(s-q)$ on $[p,x]$. This proves the same conclusion for the $T$ action and justifies (1) in this model.

The corner correction is not claimed to be a second real scattering experiment. The model has no common physical-wall germ hypothesis. It shows exactly why using only the two large circuits, the radial equation and a local logarithmic bound is insufficient. In the original problem both input traces arise from the same germ in two bounded comparison components, a further constraint not exhausted by (1). In particular a mixed incident example is not ruled out here by any sign argument.
