# NGF51-06. No conditional line mass and simultaneous tests of the actual pressure

Use NGF51-05. Fix a regular type of two-step inverse histories with a common normalized $G$. Use an actual positive compact-source terminal law, restricted to this type and the two-step loss, or a positive countable mixture of such laws normalized to mass one. Let $y$ be the angular endpoint at $c$. Let $\nu_y$ be the conditional probability distribution of the terminal row $R$ normalized to Euclidean norm one on $\mathbb C^3$. The row is nonzero by the mark pivot. Use the regular conditional law on the standard Borel spaces of angles and normalized rows. For almost every such $y$,
\[
        \lim_{\delta\downarrow0}
        \sup_{\|\theta\|=1}\nu_y\{R: |R\theta|\le\delta\}=0.          \tag{1}
\]
On the **same actual projected motion** at $c$, for any $\epsilon>0$ we can take a finite list of actual realizations, with a common final interval and a constant $\delta>0$, such that for every sufficiently late point of that interval and every unit vector $\theta$ at most an $\epsilon$ fraction of the current rows satisfy $|R_i\theta|<\delta$. Here the current rows need not be normalized. The sample can be taken with arbitrarily many distinct inverse edges; constants may depend on the finite list.

## 1. Conditional law and support

If some annihilator at $\delta=0$ had positive conditional mass on a set of $y$ of positive law, choose one measurably there. For details fix a positive rational threshold $b$. The function $\theta\mapsto\nu_y\{R:R\theta=0\}$ on the unit sphere is upper semicontinuous by reverse Fatou. Its maximum on each fixed compact cell is measurable: replace the indicator by $\max(0,1-l|R\theta|)$ for increasing integers $l$, take the supremum over a dense sequence in the cell, and decrease to the limit by compactness. Use a fixed finite-branching hierarchy of nested closed cells covering the sphere, with diameters tending to zero. Choose in order a child still having maximum at least $b$. The selected direction at $y$ is a common shortening-invariant terminal test. Requiring annihilation of this vector would give a nonempty family forbidden by NGF51-05 §3 and terminal null comparison. Thus no line carries positive conditional mass. Compactness gives the uniform limit in (1) by taking a convergent subsequence of directions in any contrary sequence.

For each of the countably many basis balls in row space, existence of an actual terminal germ in that ball over the given projected path is shortening-invariant by N361 and N390. Its truth value is angle-only up to a projected null set. If the ball has positive $\nu_y$ mass this value must be true at almost every such $y$, by the actual terminal law used in the disintegration and projection null comparison. Thus the actual rows on a typical common projected path are dense in the support of $\nu_y$. Every ball with such a retained member has infinitely many distinct incoming edges by finite-list exclusion at zero price. This is not an identification of the conditional law given an angle with a law on the countable set of inverse germs of one fixed path.

## 2. Choosing a simultaneous list

Choose $\delta_0$ making the supremum at $5\delta_0$ in (1) smaller than $\epsilon/4$. Partition the compact unit row sphere into finitely many Borel cells of diameter below $\delta_0$. Approximate their masses by fractions with a common arbitrarily large denominator, with total error below $\epsilon/4$ and allocation only to positive mass cells. Realize each allocation by distinct representatives within $\delta_0$ of a support point in the closure of that cell using §1. The empirical normalized terminal rows give mass less than $\epsilon/2$ to $|R\theta|\le2\delta_0$ uniformly in $\theta$. On the common final interval continuity of the finite list preserves this estimate at $\delta_0$. Restore row norms by the positive minimum on the list after a late start. All choices here are existence statements; they are not predictable trials starting from the boundary.

## 3. Physical comparison

Put $d_c=S|\partial_w c|$ in the last log-angle coordinate. For member $i$ let $z_i$ be the preceding angle at $u_i$, $r_i=\Im z_i$, and put
\[
 D_i=r_i\Big(|[p_i,C_i]\partial_{z_i}a_i|
             +|[p_i,D_i^{\rm col}]\partial_{z_i}u_i|\Big),
\]
where $D_i^{\rm col}$ denotes the column $D$ of NGF51-01. This is the earlier scale for the true scalar pressure equation. The earlier maps are locally invertible by N371 and N394. Use a fixed small closed output relative disk $B$ centered at $i=\sqrt{-1}$ in the normalized variable $v$ of NSP49-01. With coefficients taken at the current center, the frozen multiplier is
\[
             [p_i,G'(c(v))+E_i]=R_i(G'(c(v)),1).
\]
Write
\[
               \mathcal D_c=d_c\sup_{v\in B}(1+|G'(c(v))|).
\]
Then for the finite sample at every sufficiently late ordinary output time,
\[
                        D_i\ge c_\epsilon\mathcal D_c                 \tag{2}
\]
for all except at most an $\epsilon$ fraction. Take a point of $B$ realizing the supremum. Use its **single** three-component direction in the simultaneous estimate and NCC48-05 (3) with the finite maximum of the sample constants. Shrink $B$ first to fit inside the common admissible relative disk. On a slightly larger fixed disk the normalized primitives of NSP49-01 consequently satisfy
\[
               \operatorname{osc} H_i \ge
                             c'_\epsilon\,\mathcal D_c/D_i           \tag{3}
\]
for these same members. Indeed their derivative at the chosen point is the frozen multiplier times $\partial_v c(v)/D_i$, and $|\partial_v c(v)|\asymp d_c$ there by Koebe. Apply Cauchy's bound on the enlarged disk. In particular simultaneous oscillation below $\eta$ forces $D_i/\mathcal D_c\ge c'_\epsilon/\eta$ for all except the indicated fraction.

This is an estimate at all late times for the **common** true derivative on a single determination of both entries. Separately chosen phases for each preceding history would not give the same estimate. Large prior scales relative to $\mathcal D_c$ remain possible with the current bounds.
