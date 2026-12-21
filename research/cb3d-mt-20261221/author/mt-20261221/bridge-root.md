# The free root in an angular norm

## 1. The inner solution operator

In $|u|\le1.12 b\tau$ let $h=h_{\rm in}$ be the displacement from $h_0$ solving
$$
      (T+B+J^0B+J)(u,h_0(u)+h,\theta)=0.                          \tag{BR7}
$$
At zero use the root selected by division as in (RG14). Put $m=k+5$. Use the norm
$$
  \|h\|_{\mathcal D}=\sum_n N_n^q\!
      \max_{0\le j\le m}\sup_u
        e^{|n|s(u,0)} N_n^{-j}|\partial_u^j h_n(u)|.             \tag{BR8}
$$
Use its closed subspace with derivatives through $m$, including the value, zero at $u=0$. The small root is a smooth function into this space of $B$ and the coefficients (BR3). It has all transverse derivatives below $M$ zero at $u=0$ and arbitrarily high unweighted smooth bounds on small input balls, depending on the fixed order.

Write $Z=B+J^0 B+J$ and
$$
    S(u,h)=T(u,h_0+h)/h,\qquad
        h=-Z(u,h_0+h,\theta)/S(u,h).
$$
The divided function $S$ is analytic and $S(u,0)=\sqrt b\,u+O(u^2)$. Fix $c_0$ smaller if needed, so $|S|\ge c|u|$ on the smaller complex balls at distance scale $u^2$. Let $A_{l,n}(u)$ be the coefficient of $h^l$ on the right before convolution. For $u\ne0$, $0\le j\le m$,
$$
 e^{s(u,0)|n|}|\partial_u^j A_{l,n}(u)|
 \le C^{l+1} a_n\,
    (N_n+|u|^{-1})^j |u|^{-2l}
                    \min(1,(N_n |u|)^{m+4}),\qquad
        \sum_n N_n^q a_n\le C(\|B\|+\|c\|_{\mathcal C}).         \tag{BR9}
$$
For $J_n$ use (BR2), dividing by $|u|$. For $N_n|u|\ge1$ the $N_n^{-1}$ prefactor pays this division and the angular weight is paid with slack, even on complex $h$ disks of radius $c_0 u^2$. For $N_n|u|\le1$, use Taylor's formula with the first $M$ derivatives zero, and the fixed-order estimates on a complex transverse ball of radius comparable to $1/N_n$ for the individual solution. This gains the indicated power even after division. For $Z-J$, all derivatives through $M$ vanish at the circle by the moment choice. In the $c_0u^2$ complex neighborhoods its fixed derivatives also have the powers from Taylor at zero: integrate along the parabolic path at fixed $(a-h_0(u))/u^2$ using the uniform complex bounds of the preceding chapter. The Taylor coefficients at the vertex are the differentiated integrals by dominated convergence, valid also on these paths. Thus the ordinary powers $|u|^{M+1-j}$ for the fixed lower derivatives are available there by applying the one-variable Taylor formula to each differentiated function along that path. Away from the vertex use the angular margins there. Now apply Cauchy estimation in $h$ with radius a fixed multiple of $u^2$, treating $u$ derivatives at **fixed** $h$ first. For $S^{-1}$ these derivatives cost $C_j |u|^{-1-j}$ by analytic differentiation and the lower bound.

For $f$ in the indicated subspace with summands $N_n^q f_n^\#$ in (BR8), each input derivative satisfies
$$
 e^{s(u,0)|n|}|f_n^{(j)}(u)|
 \le f_n^\# N_n^j\min(1,(N_n|u|)^{m-j}),\quad j\le m ,
$$
by Taylor integration along the radius of increasing weight toward zero. Apply this to $\partial_u^j(A_l f^1\cdots f^l)$ by the product rule. Give the output factor $N_{\rm out}^{q-j}$ to a largest frequency $N_*$ among all $l+1$ inputs, including that of $A_l$, at cost $(l+1)^q$. Pair each $|u|^{-2}$ with one of the $f$ factors except that, if a largest frequency is a function $f$, pair its factor with $A_l$ instead. For every paired $f$ and $i\le m$ use
$$
  |u|^{-2}N^i\min(1,(N|u|)^{m-i})
       \le N^2 N_*^i
                \max(1,(N_*|u|)^{-\max(0,i+2-m)}).
$$
This follows by splitting at $N_*|u|=1$ and $N|u|=1$. The analogous estimate for $A_l$, when paired, has no inverse factor by (BR9). When unpaired it supplies at least $\min(1,(N_*|u|)^4)$ after differentiation. When a function is unpaired it supplies $\min(1,(N_*|u|)^{m-i})$ and so pays any deficit from a paired function of high derivative. The product uses at most $N_*^j$ besides the paired $N^2$ factors. This proves the summable bound by convolution, with constants at most exponential in $l+1$. All derivatives of the products through order $m$ are zero at the origin, by the extra powers in (BR9) for each fixed frequency tuple and dominated convergence. The power series is smooth in the Banach space and is a contraction on a small ball. This is the unique small divided root since $h/u^2$ is small by (BR8). Unweighted higher smooth bounds and vanishing through $M-1$ follow from the physical division proof and (BR6), (BR2) with the fixed strict unweighted margin. The map is also smooth into every fixed unweighted smooth norm. Its $B$ derivative at zero is compact into (BR8), by the angular margins and the next fixed derivative bound.

## 2. Joining inner and outer displacement equations

Write $A_0=a-h_0(u)$ for the fixed bottom-normal **coordinate**, without normalizing it to arclength. We will use
$$
      d_*=(u^2+A_0^2)^{1/2},\qquad
      s(u,A_0)=(\tau-.92d_*/b)_+ .
$$
In particular $s(u,0)=0$ for $|u|\ge1.09b\tau$. Let $\zeta=1$ for $|u|\le1.095 b\tau$ and zero for $|u|\ge1.11 b\tau$, a smooth cutoff. Use a trial displacement
$$
          h=\zeta h_{\rm in}+(1-\zeta)h_{\rm out}.
$$
The independent outer variable is in a fixed $C^{q+m+12,1/2}$ space supported on the closed displaced strip of (RG11), including its ends. Only the part away from zero matters. To define its output, take the actual simple zero of $\sqrt\rho F$ near the old wall on $|u|\ge1.09 b\tau$, subtract $h_0$, and extend the displacement by cutting off to zero between $1.09$ and $1.095$ in these units. Use coefficient one wherever $1-\zeta\ne0$. The taper and support arguments for (RG19) work also here because $J$ is cut off where $\chi=1$, and the simple roots lie in the real domain. At a solution $B=B'$ the roots agree in the transition by (BR4). Compactness into the outer space follows from smooth real-side estimates on this fixed portion. Independent unweighted trial changes $h_{\rm out}$ need not have any analytic estimates. They are used only where the weight is zero. Extend the graph shift in the $a$ direction by multiplying by a fixed smooth cutoff of $A_0$ equal to one near zero, supported within the available analytic chart. This is the pullback for the true $W$ equation. No pullback of the real domain is made.
