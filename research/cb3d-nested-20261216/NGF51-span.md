# NGF51-05. Full affine pressure rank over every retained family at a two-step loss

Use NGF51-01,04. At a common terminal disk motion over $c$ take any of the countably specified shortening-invariant families of two-step loss histories with a common determination for $G$, including restrictions to any fixed state neighborhoods or other shortening-invariant tests fixed in advance. Count repetitions of the same incoming edge only once when using finite-list exclusion. For each history define its regular row on $\mathbb C^3$ by
\[
              R_i(\xi,b)=[p_i,\xi+b E_i],
               \qquad \xi\in\mathbb C^2,\quad b\in\mathbb C,
          \qquad P_i=G'(c)+E_i.
\]
Almost surely if such a family is nonempty its terminal rows span **all of** $(\mathbb C^3)^*$. The same is true of the ordinary rows over the field of holomorphic germs along the common path. The conclusion is almost sure separately for any countably prescribed collections of tests. It is not simultaneous for arbitrary subsets chosen after reading all individual states.

## 1. Vertical tests with the ordinary mark as parameter

By NGF51-04 we have $[C,D]\ne0$. Thus (1) in NGF51-01 expresses $da,du$ as regular combinations of $dA,dc,dG$. This time the free vertical vector $X$ has $dA=1$, $dc=dG=0$ and
\[
                   C Xa+D Xu=p .
\]
Both $Xa$ and $Xu$ are nonzero as regular germs by (2) of NGF51-01. Any regular identity holding as a germ, with any of the common regular drivers of NGF51-01 §1 held fixed, must still have zero derivative in this new $X$ direction. Otherwise its differential solves for $dA$ in the common drivers and gives the forbidden analytic inverse system by that same proof. This conclusion is for the countable tests actually used. In particular
\[
                        Xp=p_2,\qquad X E=0                         \tag{1}
\]
on the zero equations by their mixed partials. Here $X$ moves $a,u$ and the memories by their given equations and maintains $Z=0$. To compute $XE$ one may adjoin a fixed auxiliary first derivative at $c$; differentiation in $u$ of $Z_c$ gives $V(u-c)Z=0$ identically at the zero.

If the row rank on a selected nonempty family were less than three, choose a nonzero common annihilator $(\xi,b)$ over the ordinary germs. To justify this choice, restrict to a fixed maximal rank, choose the pivot columns of that rank, set one free coordinate to one and the others to zero. The resulting annihilator is unique given the pivot choice, regardless of which independent rows are used. Existence and equality comparisons are measurable by the same countable finite-diagram tests as in NGF51-01 §3. The entries are regular, finite-clock common drivers represented by a fixed finite set of rows on a tail. A terminal rank defect also gives the ordinary rank defect by simultaneous nonzero-germ pivot tests on every three-member diagram.

For every tested member, apply (1) to the identity $[p,\xi+b E]=0$ with the annihilator held fixed. This yields
\[
                 [p_2,\xi+b E]=0,\qquad \xi+b E=0                  \tag{2}
\]
by independence of $p,p_2$. In particular $b\ne0$ and $E$ is a common column on the family. We next rule this out. The argument does not assume the unknown actual $G'$ has a finite terminal limit.

## 2. A common $E$ determines the next regular derivative

On the selected family $P=G'+E$ is the same on every member as a germ. Differentiate along $c$ on ordinary intervals: $P_{2i}=(Z_i)_{cc}$ is the same on every member, since $(Z_i)_{cu}=V Z_i=0$. For any two such members the actual one-leg formula of NCC48-01 (2) gives
\[
        0=P_{2i}-P_{2j}=
        \big(J_c(u_i)-J_c(u_j)\big)G'(c)+E_{2ij},\qquad
        J_c(t)=k^2t/4+1/(4(c-t)),                                   \tag{3}
\]
with a regular column $E_{2ij}$. This first jet difference calculation needs no multiple-contact assumption. The test is nonempty only with infinitely many distinct incoming edges by N371 and NGP40-01; distinct penultimate projected germs have distinct physical limits almost surely. The rational $J_c$ has degree at most two in $t$, so a pair in (3) with nonzero coefficient exists, with regular terminal pivot. Equation (3) now realizes $G'$ as a common regular driver. No input derivative of order two is needed as a driver.

The common column $B=P_2-G''$ is also a regular common driver. Indeed in one member, differentiating the independent test in $c$ twice leaves coefficient one on $G''$ and a regular scalar on $G'$, with all other terms regular. The value after subtracting $G''$ is therefore regular using (3), and agrees across the family. In each member apply the vertical test to $P_2-G''=B$, holding $B,G'$ fixed. The derivative of the left side is
\[
                   V(u-c)P\,Xu .                                   \tag{4}
\]
For this calculation one may use any fixed dummy second derivative of the common input, because its coefficient is one. The actual mixed equation at the zero gives $\partial_u Z_{cc}=V Z_c+(\partial_c V)Z=V P$. The memory variation in $u$ is the proper one with $Z(u,c)=0$; no $G''$ is differentiated in this direction. This proves (4). Since $P\ne0$ and $Xu\ne0$, $V(u-c)$ would vanish identically. Thus $u-c=\pm i/k$ is constant, which makes the forward graph $u\mapsto c$ univalent in the physical coordinates. On fixed sufficiently late relative angular disks it is then univalent too: the angular graph exists there by NPR47-08 §1, agrees with the affine identity throughout by analytic continuation, and both physical charts are univalent there. This contradicts the ordinary univalence obstruction of NPR47-08. The rank defect is excluded.

## 3. Meaning for simultaneous pressure comparisons

Choose one of the guaranteed triples on a common final interval. By its nonzero determinant and continuity of its regular entries, at every sufficiently late time
\[
            \max_{i=1,2,3}|[p_i,P_i]|
                          \ge c_0(1+|G'(c)|)                        \tag{5}
\]
with a path- and triple-dependent constant $c_0>0$. This lower bound applies at **every** common output time, including when the direction of the true derivative varies. The selected member realizing the maximum may depend on that time.

More generally any prescribed common nonzero terminal vector $(\xi_*,b_*)$ obtained by a shortening-invariant measurable rule on this output path, for example a fixed measurable selection from the projective cluster set of $(G',1)$, is annihilated by **no** terminal member a.s. To see this, impose annihilation of that vector as the family restriction at the beginning. The rank conclusion contradicts nonemptiness. No differentiability of the selected terminal vector is assumed: only after restricting the family does one construct the common regular annihilator of §1 from the rank defect. This observation does not allow different directions chosen separately using each inverse history.

This is a real constraint on two-entry transfer and not a proof of positive pricing. In (5) the terms must still be compared with the physical derivative scales of the earlier univalent charts. The result concerns two-step first loss only.
