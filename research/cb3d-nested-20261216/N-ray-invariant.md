# N325. Two finite positions cannot persist on a straight approach with clearance

Use N323 in degree two. Let $a=a_*+r v$, $r\downarrow0$, with $|v|=1$ and $\operatorname{dist}(a,L)\ge c r$, $c>0$. There is **no** such final ray on which both opposite positions remain in a fixed compact subset of $D$. This includes every straight approach perpendicular to a supporting line from the outside. No terminal limits of the positions or of the full physical field are required. Clearance is in the physical plane.

## 1. Data on the ray

Suppose otherwise. Choose a remote anchor $T_0$ and normalize the two weighted profiles $Z_i$ using the common cosine $Z^0$ as in N323. On every given finite compact family of tests in $D$, use fixed paths and both turns as needed. Connect the compact set of roots to the anchor by finitely many tubes. The derivative of the weighted cosine has bounded sup and converges as in N323 §1: in the bound for the primitive use either true zero at each instant, allowing both half-sum signs. The derivative is single-valued on the fixed compact path system for late $a$ by the same index test. Thus $F(a)=Z^0(a,T_0)$ is bounded and $M_i=Z_i-F$ has a locally uniform limit $\Gamma_i(t)$ with error $O(r)$, by integrating the bounded derivative $\partial_a M_i$ in N323. The formulas apply to both signs $s_i$. The profiles have (1) of N323 with an immaterial constant in the remainder and the same naturality away from $a_*$. In the latter proof use the trace $Z^0-F$, whose mixed derivative is unchanged. For transport from the limit to an ordinary anchor $a'$ use the bounded $F$ as given forcing in the mixed equation for the subtracted trace. Its integral is absolutely convergent on the ray, and at $a'$ one adds an ordinary constant. The same Goursat estimate at infinity uses only bounded forcing. N323 §2 consequently applies here as well.

Write $x=a-a_*$,
\[
 j(t)=h^2(t-a_*)-\frac1{4(t-a_*)},\quad
 N(a)=\int_{a_*}^{a}F(u)\,du,\qquad
 K_i(t)=s_i\partial_a(\sqrt{t-a}\,H(a,t))|_{a_*}
        +\int_{T_0}^t V(a_*,z)\,(Z^0-F)_*(z)\,dz .
\]
The last limit is the cosine primitive normalized to vanish at the anchor. Then
\[
 M_i(a,t)=\Gamma_i(t)+x K_i(t)+(j(t)-j(T_0))N(a)+O(r^2),
 \qquad K_i'(t)=j'(t)\Gamma_i(t).                                   \tag{1}
\]
Integrate the equation for $\partial_a M_i$, retaining its additive input. The integrals in $K_i$ have no periods on fixed paths used in continuing an equality. Indeed the cosine contribution to $\partial_a M_i$ is single-valued on every fixed closed path for late $a$, and the term proportional to $F$ uses the rational primitive with no periods. Pass to the limit. The other term is evaluated on its square-root turn.

## 2. A scaled identity on the whole positive ray

Take any sequence $r_n\downarrow0$. Put $a=a_*+v r_n w$. Every compact portion of a small sector about $(0,\infty)$ is in the chart for $n$ large, by clearance. The two symmetric coefficients of the opposite disk coordinates have bounded holomorphic subsequential limits. On the positive ray the limiting roots belong in physical coordinates to the original compact set. On a neighborhood of any fixed compact subinterval the roots therefore stay in a slightly larger compact subset for large $n$. This follows by continuity of the limiting multiset, shrinking the sector locally. The function $F$ remains uniformly bounded there: start on the ray and integrate the mixed equation over paths of bounded scaled length with the same compact roots and the derivative estimate of §1. The $M_i$ limits and (1) persist there, with $O(r_n^2)$ errors and $N$ defined by continuation of its primitive. Extract
\[
               N(a)/(v r_n)\longrightarrow n(w),\qquad
               |n(w)|\le Cw\quad(w>0)
\]
on a connected open neighborhood of the whole positive ray. The bound is needed only on the ray. In particular the limiting $F$ is $n'(w)$.

On an ordinary subdisk write the limiting opposite physical positions $b=b(w),c=c(w)$, initially allowing repetitions. The true marks can be fixed locally by a further subsequence at a point of separation and continuation, since both actual entries vanish on the reduced branches with the common sign. For identical limiting positions use one disk with both marks for the exact pair: off the discrete branch values the ordered lifts have constant signs along continuation there. If they interchange, an assignment of opposite signs makes both determinations zero on one germ, impossible by NRS-8 and NAG-04. Equal signs give a symmetric assertion on the two roots. These choices suffice locally along the ray. We have
\[
             \Gamma_1(b)=\Gamma_2(c)=\Gamma=-n'(w).
\]
If one limiting position is constant, so is the common value and hence the other position, since neither profile is constant. If the limiting positions coincide as nonconstant functions, distinct marks are impossible by (1) of N323. For identical marks divide the difference of the two equations by the difference of the genuine positions. Convergence with buffers gives $\Gamma_1'(b)=0$ identically, impossible. Thus a nonconstant limiting multiset gives two distinct nonconstant germs and a local analytic graph $c=\phi(b)$ of profile coincidence with both profile derivatives nonzero generically. Put
\[
       J=j(b)-j(c),\qquad K=K_1(b)-K_2(c),\qquad E=K-J\Gamma .
\]
On this graph $dK=\Gamma\,dJ$, $dE=-J\,d\Gamma$. The scalar $J$ is nonconstant by N323 §2. The vector $E$ cannot be identically collinear with $d\Gamma$: differentiating such a relation and using that $\Gamma$ is not confined to an affine line forces $E=0$ and then $J=0$.

At any regular subarc the true positions satisfy $c_n-\phi(b_n)=O(r_n)$ by (1) and a nonvanishing component derivative. Therefore the first variation transverse to the common profile gives
\[
                 \det(d\Gamma,\ wK+J n)=0.                          \tag{2}
\]
Take the determinant with $\Gamma_1'(b_n)$ as in N323 and divide by $v r_n$. No estimate $b_n-b=O(r_n)$ is needed.

## 3. Integral of motion

Along the limiting germs put $U=n+w\Gamma$. Since $dn=-\Gamma\,dw$, $dU=w\,d\Gamma$. Thus
\[
   d\det(U,E)=\det(d\Gamma,wE+JU)
             =\det(d\Gamma,wK+Jn)=0.                                \tag{3}
\]
This scalar is constant under continuation, up to a sign for reordering. The limiting multiset has a two-sheet normalization locally on the positive ray. On nonconstant branches the half-sum sign for each germ is uniquely prescribed by the equality to $-n'$ and (1) of N323. Hence it continues through every ordinary overlap and across the isolated exceptional points on the normalization. Along the ray the weighted cosine and its normalized limiting primitive are single-valued and the chosen square-root signs travel with their arguments. Equivalently the square of (3)'s constant is independent of labeling. The positions stay in a fixed compact set, so $\Gamma,E$ stay bounded even as $w\downarrow0$, by the finite path and turn bounds of §1. Since $n=O(w)$, the constant must be zero.

The two collinearities (2) and $\det(U,E)=0$ give $wE+JU=0$ by generic independence of $E,d\Gamma$. Differentiate this equality. Since $dE=-J\,d\Gamma$ and $dU=w\,d\Gamma$, it gives $E\,dw+U\,dJ=0$, so $J/w$ is constant and nonzero on the germ. Its square continues along the entire positive ray. This is impossible as $w\to\infty$, since $j$ is bounded on the same compact set. Thus the multiset on every such scaled subsequence is constant.

## 4. The constant limit

On a constant subsequential multiset the limiting anchor value $n'$ is constant (the finite set of possible values is independent of $w$), say $F_0$, and $n=wF_0$ by the small-$w$ bound. At the start $w=1$ choose the two limiting disks and turns as in N323. Use the shifted profiles
\[
       \widetilde\Gamma_i=\Gamma_i+F_0,\qquad
       \widetilde L_i=K_i+(j-j(T_0))F_0 .
\]
They have $\widetilde\Gamma_i(b_{i,0})=0$, $\widetilde L_i'=V(a_*,t)\widetilde\Gamma_i$. At the starts (1) is exactly (4) of N323 with these choices, $F_*=F_0$, and error $o(r_n)$. For (3) of N323 one only needs constancy of the normal limit on a neighborhood of the start. This follows from the constant limiting multiset just proved and holomorphic uniqueness, also for the larger component of the subsequence of scaled complements there. The experiment in N323 §§3–4 applies with these initial expansions. The same-deck prohibition is unchanged by adding a common constant. This contradicts existence of the ray.

No conclusion about all nontangential cluster values or the global behavior of a ray on which the smaller height repeatedly drops to zero is implicit. The estimates are conditional on the one-sheet finite collar geometry.
