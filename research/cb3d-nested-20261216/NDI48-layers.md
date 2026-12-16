# NDI48-6. Harmonic expansion up to half the first marked distance

Use NDI48-5 in the one-sheet two-oval setting. Let $E_j$ be the folded terminal vertices within graph distance at most $j$ of an ordinary mark, represented by the corresponding angular set, $E_0=M$. These sets are measurable by N361 §1 and symmetric under conjugation. Write $O_B$ for the smaller disk-chart oval interior containing zero and $P_E=P1_E$ for probability Poisson extension. If $l\ge1$ and $2l<m$, then on all of $O_B$,
\[
                     P_{E_l}(p)>2P_{E_{l-1}}(p).                    \tag{1}
\]
Consequently, if $a=\lfloor(m-1)/2\rfloor\ge1$,
\[
            P_M(p)<2^{-a},\qquad |M|<2\pi\,2^{-a}.
\]
The bound depends on the physical mark set. It does not give an absolute upper bound on $m$ independent of the experiment.

## Proof

For almost every projected terminal path in $E_l$ there is a unique shortest path to a mark. Two different choices either connect distinct marks in at most $2l<m$ steps or produce a cycle of length $\le2l$, impossible by NDI48-5. All tests here and below are simultaneous over finite walks as in N361. In particular every vertex at exact distance $1,\ldots,l$ has exactly one edge to the preceding layer. There are no edges joining vertices of the same layer of distance $j<l$: these and two paths back to distinct marks would give length at most $2j+1<m$, or else a cycle of length at most $2j+1$. Joint loops are excluded and the folded graph is reduced. Thus every joint edge incident with $E_{l-1}$ goes between two consecutive layers and can be charged to its unique deeper endpoint. Each such endpoint in $E_l\setminus M$ pays at most one incidence. One can make these tests by graph distances without enumerating a list of zero-price edges.

Let $u=P_{E_{l-1}}$ and $U=\max(u(X),u(Y))$. On a genuine ordinary exit the dying mark is in $E_{l-1}$ and the terminal value is one. On joint exits the terminal value is exactly the indicator of incidence with $E_{l-1}$. Use the shifted pole potential $\min(s_p(X),s_{\bar p}(Y))$ and the compact-source exhaustion of NBS46-2. The ordinary endpoints are charged to $M$; the joint ones are charged to the indicated deeper incidence in either color. The terminal integral is at most
\[
          \int_{E_l}\big(P_\xi(p)+P_\xi(\bar p)\big)\,d\theta_\xi
                               =4\pi P_{E_l}(p)
\]
by the finite-list occupation bound (shifted prices at most the displayed Poisson kernels). The two real ovals give the lower bound
\[
  2\sum_{i=A,B}\int_{\partial O_i}
                 (u|\partial_n s_p|+s_p|\partial_n u|)\,d\ell
       \ \ge\ 8\pi u(p).
\]
This is the shifted version of N361 §2, first for ordinary allowed $p$ away from simultaneous poles as in NBS46-2. The wall integrals and right side are continuous at the remaining interior $p$, giving the same comparison everywhere. Since $|E_{l-1}|>0$, that set cannot have full measure by the non-strict comparison itself. Thus $u$ is nonconstant. Its outward normal derivative on a whole oval has integral zero and cannot vanish identically. As $s_p$ is strictly positive on it, the displayed lower bound is strict for every interior $p$. This proves (1) and the stated iteration.

Even the non-strict comparison before using NDI48-5 gives a separate argument excluding $m=\infty$: by NDI48-1, NDI48-4, no finite cycle then occurs. All finite layers would double from a set of strictly positive length in a fixed circle. This alternative also makes clear where the argument stops: at the first allowed two-mark meeting the same endpoint can be charged by different preceding vertices.
