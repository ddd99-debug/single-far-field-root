# NUC44-7. On a switched sector every infinite ordinary fiber can accumulate only at the incident vertex

Assume the switched-sector alternative and notation of NUC44-4. Fix an ordinary low disk on the limiting sector with regular reference $b(w)$, with $P=\det(U,G')\ne0$, choosing $G'$ nonzero there. Use
\[
       j(t_i)=j(b)+w(A_i+C_i\Lambda),\qquad \Lambda'=\lambda.
                                                                    \tag{1}
\]
Shrink the disk at first if necessary to take a common primitive. The constants of the distinct inverse germs are **locally finite in $\mathbb C^2$**. At an ordinary base point any infinite sequence of distinct inverse germs, after excluding finite repetitions, has positions tending to $a_*$, and in particular none can accumulate at infinity or anywhere else on $L$. This concerns the actual limiting inverse roots in NUC44-4, not all formal solutions of one scalar profile equation.

## 1. A bounded infinite sequence would produce a virtual constant position

Suppose $(A_i,C_i)$ tend to a finite limit along distinct inverse germs. They produce holomorphic $j_i=j(t_i)$ on the reference disk by (1), even if an individual $t_i$ requires a power parameter. No two distinct inverse germs give identical $j_i$: otherwise N323 §2 applies to the coinciding profiles with constant $j$ difference. Distinct marks with the very same argument cannot agree on a nonconstant germ, by the nonzero half-sum at infinity. Here and below the rational inverse continuation in NUC44-4 §2 supplies all the germs on regular subdisks.

If the limiting $j_i$ were nonconstant, restrict to a smaller disk where its values avoid the two critical values of $j$. The two inverse types are holomorphic there for large $i$. Choose one type on a subsequence. Their local uniform limit is nonconstant and cannot lie wholly in $L$: each limit value is in $\overline D$ and $\partial D$ has empty interior. Thus near some fixed ordinary base their values stay in an ordinary compact test. This contradicts local finiteness of the limiting reduced family, since the $j_i$ are distinct germs. Thus $j_i\to j_*$ constant.

There is also a constant limiting **primitive** $K_*$. In fact the expression
\[
 K_i(t_i)=K_b(b)+(j_i-j(b))G
                     +C_iD_0-\frac{j_i-j(b)}w\,U
\]
is holomorphic on the base disk, by the same comparison defining (1) and (4) of NUC44-4. Its derivative is $G j_i'$, so its limit is constant. Neither $j_*$ nor $K_*$ has been evaluated at an actual boundary chart.

## 2. The virtual position makes every other comparison global

Write $J_i=j_i-j_*$, $E_i=K_i-K_*-J_iG$, where $K_i$ includes its argument. Taking limits of pair differences gives, with adjusted constants $c_i$,
\[
 E_i=c_i D_0-(J_i/w)U,\qquad d(J_i/w)=c_i\lambda\,dw .
\]
These identities include the reference $b$. Set $r_i=J_i/w$. For any other ordinary inverse germ $c$ the scalar $\gamma=c_c r_b-c_b r_c$ is constant. The crucial observation is that in the $b$ coordinate
\[
 d\left(\frac{J_c}{J_b}\right)
    =\gamma\,
       \frac{\det(G_{bb},G_b)}{\det(G_b,E_b)^2}\,db .                \tag{2}
\]
Indeed $G=\Gamma_b(b)$, $\det(G_b,E_b)=r_b\det(U,G_b)$ and, differentiating $D_0=G_b/\det(U,G_b)$ with $U_b=w G_b$, the scalar in $dD_0$ multiplying $U$ is $\det(G_{bb},G_b)/\det(U,G_b)^2\,db$. Divide the equations for $r_i$ to get (2). The denominator is not identically zero since $r_b$ is not identically zero. The right side is single valued meromorphic on the full ordinary two-turn test surface of $b$, because $E_b=K_b-K_*-(j(b)-j_*)\Gamma_b(b)$ uses only known ordinary test functions there. Single-valuedness of $K_b$ is the period calculation in NUC44-3. This also covers $\gamma=0$.

Integrate (2) on the universal cover after deleting its poles and the zeros of $J_b$, and write $j(c)=j_*+J_b R$ with $R$ this primitive with its initial value. It is nonconstant as a function $j(c)$, since $c$ is a nonconstant inverse germ. The ordinary comparison $\Gamma_b(b)=\Gamma_c(c)$ continues using the rational inverse of $j$ as in NUC44-1. More precisely delete the discrete zero derivative and critical-preimage sets on that cover. At a first meeting of the inverse argument with $L\setminus\{a_*\}$ its nonzero derivative would violate naturality, and $a_*$ itself is a pole of $j$. Distinct inverse returns over a chart of the universal cover have identical $j(c)$ and thus coincide by the rational deck obstruction. At the deleted critical points on the cover, use bounded removal of $\phi(c)$ as in NUC44-1.

There can be no nonzero period $\delta$ in (2). Otherwise repetitions on a fixed regular disk of $b$ give determinations with
\[
                  j(c_l)=B(b)+l\delta J_b(b),\qquad l\ge1 .
\]
Choose a point there where $J_b,J_b'$ are nonzero and $\Gamma_b$ is locally injective. The overlap argument of NUC44-4 §3 applies with $J_b$ in place of $w$. In any five consecutive large indices there are two with the same inverse type and the same half-sum sign in a common sector of large $j$ values. Match the first value at the center by the second at a point displaced by $O(1/l)$, using local inversion of $J_b$. The two points are different since $J_b$ does not vanish at the center. Their equal argument and mark imply equal $\Gamma_b$ values, impossible.

Thus $j(c)$ descends, and any two local returns over the two-turn $b$ surface coincide by N323 §2. Bounded removal of $\phi(c)$ at the original deletions and the plane comparison at infinity are now precisely the last part of NUC44-1: no finite $b$ admits a pole of the argument, and a pole over infinity forces $c=b$ identically. This contradicts the choice of a different inverse germ. In particular the virtual constant position cannot coexist with two different true limiting inverse germs. This proves local finiteness of the coefficient set.

## 3. Escape cannot use the far end

Now take any sequence of distinct inverse germs at an ordinary base point, and normalize $(A_i,C_i)$ by its Euclidean size $R_i\to\infty$. Pass to a unit limiting direction $(A,C)$. Then on the reference disk
\[
                     j_i/R_i\longrightarrow L_0(w)=w(A+C\Lambda).
\]
The limit is nonconstant. To justify this, $\lambda$ is not identically zero since $D_0'=0$ would confine $G$ to an affine line. A constant nonzero $L_0$ would require $\lambda=c/w^2$ with $c\ne0$. This identity of meromorphic functions would hold on the whole sector. But then $D_0'=\lambda U$ and $|U(w)|\lesssim w$ on the positive ray imply $|D_0(w)|\lesssim 1+|\log w|$ there for $w\downarrow0$. Any possible poles of $D_0$ on the ray are removable since its derivative is regular. This contradicts $\det(U,D_0)=1$.

The limit has no zero inside the reference disk. Otherwise, by a small subdisk and Rouché, $j_i$ attains a fixed regular finite value $d$ near that zero for all sufficiently large $i$. Both rational preimages are fixed finite points distinct from $a_*$. Any reached preimage must be in $D$, by NUC44-4 §2 including its critical removals. Hence the germs enter a compact test box over those nearby low points. Local finiteness of the limiting family forbids this: on a small low disk about the zero there are finitely many local analytic branches near the two fixed ordinary positions, and each $j_i$ agreeing with such a branch there is one of finitely many analytic germs by identity. One can also use a smaller disk with proper local projections at each of the allowed positions. The $j_i$ are distinct holomorphic functions.

Consequently near the chosen ordinary base the arguments are uniformly of one of the two types, near $a_*$ or near infinity, on a fixed smaller disk. Infinitely many of the latter would give $t_i/R_i\to L_0/h^2$ there. On a still smaller disk $\Re L_0$ has a strict sign since $L_0$ is nonconstant. One of the two entries then grows like $\exp(cR_i)$ by the actual two-plane estimate NUC44-1 (1), contradicting bounded $G$. This proves the claimed convergence to $a_*$. In fact the normalized local inverse arguments satisfy
\[
               R_i(t_i-a_*)\longrightarrow -1/(4L_0(w)).
\]

This result leaves the possibility of infinitely many roots concentrated solely at the incident point of the excluded continuum. It is not a count bound there. It uses the full pure-wave comparison even though the remaining concentration is a local phenomenon.
