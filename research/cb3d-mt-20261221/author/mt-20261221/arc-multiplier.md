# Uniform seam estimates for narrow annuli

Throughout, $L=24$, $m\ge L$, $p\ge m$ is an integer and the norm exponent is $p+\beta$, $\beta=1/2,1/4$. Constants here may depend on the finite orders. Fix the smooth reference central inverse in **airy-collar**, in the chart (AR4). Put $\langle n\rangle_*=\max(1,|n|)$. Let the pressure symbol refer to the positive conormal row $\partial_A$ in the coordinates of (AR5) on the negative Euler datum, as in (AR18). The inputs and outputs are dephased as in (B1).

## 1. The narrow profiles

Fix a smooth real compactly supported profile $\varphi$ on the real line. In this chapter it is allowed to meet zero with leading power $s^{m-1}$ or else to vanish in a neighborhood of zero. Use a fixed transverse cutoff $\gamma$ smooth and one around zero. Write
$$
 d_n=\epsilon/\langle n\rangle_*,\qquad
 H_{\epsilon,f}(A,U,\theta)=
     \frac{U}{P(U)}
       \sum_n d_n^{m-1}\varphi(U/d_n)\gamma(A/d_n)
                                      f_n e^{in\theta},            \tag{B6}
$$
where $f\in C^{p+1-m,\beta}$ is real. The actual $H$ will include the sum of two such inputs per degree. We take $0<\epsilon<1$ sufficiently small that all supports lie well inside the fixed collar.

Here are precise norm conventions for any integer $k\ge1$. Write $\mathcal B^k$ for the norm consisting of $C^{k,\beta}$ and
$$
       \sup_{d_*>0}d_*^{\,j-\beta}
               \|\partial^{k+j} Z\|_{0,\beta;\mathcal D}^*,
                  \quad 1\le j,\qquad
       \|g\|_{0,\beta;\mathcal D}^*=\|g\|_\infty+d_*^\beta[g]_\beta.
                                                                    \tag{B7}
$$
Take only the finitely many orders up to a specified maximum; the balls and distances are as in (AR15). When comparing different $k$ the maximum **total** order is kept the same unless specified. All estimates between these spaces are on a fixed tube, with ordinary estimates away from the seam.

At each fixed $\epsilon$ the map in (B6) is bounded into $\mathcal B^p$, with zero jets below $m-1$. More importantly,
$$
             \|H_{\epsilon,f}\|_{\mathcal B^{p-2}}
                   \le C_{p,m}\epsilon^{\,1-\beta}\|f\|_{C^{p+1-m,\beta}}
                               \qquad(p=m).                       \tag{B8}
$$
Here is a proof. Localize the input to a dyadic band $R\ge1$ by smooth Fourier cutoffs, including a bounded low band. Its sup norm is at most $C R^{-(p+1-m+\beta)}\|f\|$. In that band a derivative of order $j$ in space of the output has bound
$$
          C_j \epsilon^{m-1-j} R^{j-p-\beta}\|f\|,
$$
and is supported where $d_*\le C\epsilon/R$. This follows by the same two frequency integrations by parts as (AR14), since each derivative of the amplitude with respect to frequency costs $R^{-1}$ on its support; the factor $U/P(U)$ is smooth. Summing through $j=p$ gives the ordinary derivative bounds; the Hölder difference at the top order follows by using the next derivative for bands below $\epsilon$ divided by the distance and direct bounds above that frequency (including the low band). For $j>p$ sum to $C\epsilon/d_*$ to obtain the bound $C\epsilon^{m-1-p-\beta}d_*^{p+\beta-j}$, with the scaled Hölder bound by one more derivative. For $j=p-2$ and $p=m$, the ordinary Hölder bound costs at most $C\epsilon^{1-\beta}$, summing the band estimates after interpolation with one more derivative. For $p-2<j\le p$ the ordinary derivative bounds times $d_*^{j-p+2-\beta}$ are at most $C\epsilon^{1-\beta}$ by the support, with the corresponding scaled seminorms by the next bound. The same argument works above $p$. The jets follow by convergence of the lower derivatives. This proves (B8), also for each prescribed finite maximum order.

## 2. The retained low rectangular system

For low rows use the boundary values $\partial_U^j\partial_A$ of the pulled-back, conjugated, dephased field, with
$$
            R_j:\ 0\le j\le L-2,\qquad
            I_j:\ 0\le j\le L.                                   \tag{B9}
$$
Here $R,I$ mark real and imaginary parts. Use the projection $\mathcal C_L$ constructed as in (AR18)–(AR19) for these rows, as follows. For each parity $a=0,1$ set $q_a=\lfloor(L-a)/2\rfloor$. Omit row $\tau^{q_a}\mathcal F$ and column $2q_a+1$ in (AR2). This minor is invertible since the omitted column had only that one nonzero entry. Keep the remaining columns $p'$ (the letter $p$ continues to denote regularity). Thus the transformed real rows (AR8) have $l\le q_a-1$, the imaginary rows $l\le q_a$. Use the same normalized truncation and dual profiles off zero for this rectangular-in-order system, which is square in the number of unknown coefficients. Write $\mathbf D_n$ for the matrix before inversion. Its inverse satisfies (AR11) with
$$
                         d_L=L/2+1=13 .
$$
Use this inverse after the $|n|^{-j}$ normalizations and the constant changes of basis, and an identity at low frequencies as before. Then (AR19) holds with the rectangular product on (B9), $\mathcal C_L$ in place of $\mathcal C$ and $d_L$ in place of $d_N$. In particular $\mathcal C_L$ is one-to-one and has a distributional inverse preserving smooth functions. Let $H_{\rm low}$ denote the (AR13) inputs for this matrix. These have zero jets through $p$ on the seam for $C^{p,\beta}$ coefficients.

We record an additional consequence of the weight count of (AP4). For the real rows here $p'+a'$ is at most $L-1$, and for the imaginary rows the same is true: the first insertion odd in the shift uses the inverse of $L_0$ and no $\xi$, losing at least two ordinary degrees. Thus every positive odd power belongs to the selected list in its parity. All polynomial terms give zero against data vanishing to order $L$. Every unselected nonlocal term has $p'\le-q_{a'}-2$. For a term $h^k(i\xi)^{a'}d^{p'}$ of a row of weight $w$ one has $3k+p'\ge w$ in the notation of **airy-collar**. Multiplication by the inverse costs at most $C h^{(p''-w)/3}$ into selected column $p''$, and $p''\ge-\lfloor L/2\rfloor-1\ge p'$. Thus every unselected contribution after this multiplication has a bounded coefficient. All selected moments through the defining truncation are exactly multiplied by $\mathbf D_n$ before inversion. This calculation applies to the **moments** of arbitrary profiles, not just the dual profiles. Higher terms than the defining truncation, selected or not, already contain a factor of higher order than the inverse loss.

## 3. Uniformity in the two frequency scales

Let $\mathscr L H$ denote the first material variation $R_C K'_0[H]T$ at the fixed central inverse and comparison, in dephased chart coordinates. The leading normal rows of this variation are those of its Euler part, since $H$ in (B6) or (AR13) is constant in $A$ near the bottom at each fixed input frequency and the local material term is $H V_A$. More precisely, for (B9) this correction has zero indicated jets: it is real and starts at degree $m$ for (B6). In reading additional physical Taylor rows below, the material term is explicitly removed, regardless of degree. We give estimates for the Euler part, denoted by $\mathscr E H$. All are estimates for a **fixed** central smooth domain, and include its complete outgoing inverse.

We need (AR7) with uniform error when the transverse profile itself has arbitrarily small width. Use physical frequency $\xi$ dual to $U$, $\lambda=(\xi^2+n^2)^{1/2}$, and a smooth cutoff to $\lambda\ge1$, equal to one for $\lambda\ge2$. In (AR7) the same derivation with small parameter $\lambda^{-1}$, variable $y=\lambda A$, angular number $n+\epsilon_1$ ($\epsilon_1=\pm1$), and factor $e^{i\xi U}$ gives, after division by $\lambda^2$,
$$
 \partial_y^2-1+2i\lambda^{-1}(\xi/\lambda)\partial_U
 +\lambda^{-2}\partial_U^2
 -[(n/\lambda+\epsilon_1/\lambda)^2 v(y/\lambda,U)
                   -(n/\lambda)^2]
 +\lambda^{-2}w(y/\lambda,U).                                     \tag{B10}
$$
The recursion now uses $e^{-y}$ and its polynomial multiples. At each order coefficients are smooth on the unit circle of joint directions with bounded derivatives. Thus for the $j$th transverse normal row, on the positive profile (meaning that the Euler boundary datum carries a minus), we have a homogeneous expansion with real-coordinate leading symbols
$$
   R_j:\ (i\xi)^j\lambda,\qquad
   I_j:\ (i\xi)^j \frac{n}{i\lambda},                             \tag{B11}
$$
of orders $j+1,j$ respectively. Subsequent terms decrease by integer orders. Indeed the constant perturbation $2\epsilon_1 n/\lambda^2$ changes the decaying impedance at first order by half this amount. Terms independent of the shift do not enter the second row. For $n>0$ these homogeneous terms at $(\xi,n)$ agree exactly, after division by $n^j$ and the original datum normalization, with (AR7) expanded at $h=1/n$ and $\xi_{\rm old}=\xi/n$. This follows either by the dilation of the normal variable or by uniqueness in the recursion at each joint direction. For $n<0$ use conjugation of the real operator.

Here is a uniform remainder justification. For any required fixed $k$ use sufficiently many orders of (B10), for example $J'>4(k+L+10)$. Use the same collar cutoff as in (AR12). Each mode is integrated against the Fourier transform of its original boundary profile $G_n(U)=d_n^m g(U/d_n)f_n$, $g(t)=t\varphi(t)$. Away from the cutoff transitions, the interior residual and its derivatives through $k+2$ are bounded before integration by $C(1+\lambda)^{k+3-J'}$, by the Taylor remainder calculation of (AR12). For $\lambda<2$ the omitted low-frequency boundary trace has smooth norm controlled by $C_k\sum_{|n|\le 2}\|G_n\|_1$; it may be corrected by a smooth compactly supported trace lifting using the same spatial cutoff. The transition where $A$ is separated from zero has exponential decay in $\lambda$. For the transition with $U$ separated from the supports of all $G_n$, integrate the inverse Fourier kernel first and integrate by parts in $\xi$ to any desired order. Each derivative after removing $e^{i\xi U}$ lowers the joint order by one, with uniform bounds for the polynomial factors in $\lambda A$ times $e^{-\lambda A}$. This gives arbitrary decay in $1+|n|$ in terms of $\|G_n\|_1$, with no cost for derivatives of the rescaled profile. Equivalently insert a frequency cutoff, integrate by parts, and pass to the limit off the diagonal. We have
$$
           \|G_n\|_1\le C d_n^{m+1}|f_n|.
$$
Summing and using the fixed inverse on the residual gives $O(\epsilon^{m+1})\|f\|$ in $C^k$ for the Euler error on the working collar, also for each finite set of separated observations. Here $k$ can be chosen larger than $2p+3L+10$. The approximation is local and vanishes near those observations. This argument proves the expansion for all required output norms, including after the low preconditioner; it does not rely on truncating angular modes of the actual exterior.

For $n\ne0$ away from the bounded cutoff frequencies, integration of any one homogeneous symbol $a_\nu$ of order $\nu$ against the profile gives
$$
 d_n^{m-\nu} f_n\, (2\pi)^{-1}
         \int_{\mathbb R} a_\nu(v,n d_n)\widehat g(v)\,dv.         \tag{B12}
$$
For fixed sign of $n$ the integral depends on $\epsilon$ only. For $\nu\ge0$ it is bounded, for $\nu=-1$ the bound is $C(1+|\log\epsilon|)$, and for $\nu<-1$ it is $C\epsilon^{\nu+1}$ by radial comparison near zero. These bounds, with the cutoff at $|v|\asymp d_n$, apply to the finitely many small frequencies as well; at $n=0$ the imaginary principal symbol is zero. Consequently each coefficient bound with its indicated power of $|n|$ is an operator bound on the corresponding Hölder spaces, by the dyadic multiplier argument. An omitted smooth low-frequency portion for fixed $n$ costs $O(\epsilon^{m+1})$. We use operator norm throughout, not convergence for individual Fourier polynomials only.

For (B9) one must also apply $\mathcal C_L$. For large $n>0$ express the finite symbol expansion in (AR7) normalization using $t=nU$. The datum is
$$
     n^{-1}\,n^{1-m}\epsilon^m g(t/\epsilon) f_n.
$$
Through the defining truncation for $\mathbf D_n$ the argument following (B9) gives bounded coefficients multiplying every nonlocal moment, in addition to $n^{1-m} f_n$. This also holds for the added higher terms in (B10). The coefficients obey the dyadic derivative bounds of order zero since they are bounded rational functions of $1/n$. The moments are bounded by $C\epsilon^{m-(L-1)}$ by $p'+a'\le L-1$ and the integrable rapid decay of $\widehat g$, using $(1+\xi_{\rm old}^2)^{1/2}$ in the moment. Local terms vanish since $g$ vanishes through order $m-1$. Together with the bounded-frequency estimates and the smooth error already proved, this gives
$$
      \|\mathcal C_L\mathcal J\mathscr L H_{\epsilon,f}\|_{C^{p,\beta}}
                  \le o(1)\,\|f\|_{C^{p+1-m,\beta}} .             \tag{B13}
$$
The lifting of the raw (B9) data also tends to zero in the seam norms used in the next section, including the extra derivative for the imaginary component as indicated there.

## 4. The top pair and the old equations

For $R_j$ through $m-1$ use the row norm $C^{p-j,\beta}$, and for $I_j$ through $m+1$ use $C^{p+1-j,\beta}$. By (B11)–(B12) the real rows through $m-2$ tend to zero in these norms. The imaginary principal term contains $n d_n$ as a factor in the integrand of (B12), apart from the denominator $(v^2+(nd_n)^2)^{1/2}$. For $j\ge1$ the integral of the remaining factor is bounded, and for $j=0$ at worst logarithmic; for $n=0$ the term is absent. Thus all imaginary rows through $m$ tend to zero as well. These conclusions include the higher symbol terms by (B12). In particular the lift of (B9) may be taken small in ordinary $C^{p+1,\beta}$ for its real component and $C^{p+2,\beta}$ for its imaginary component, using the recurrence and Taylor lifting detailed below. The real data in that recurrence enter the imaginary part only through a tangential derivative with a gain of two transverse powers.

For the two last rows define
$$
        C_\varphi=(2\pi)^{-1}\int_{\mathbb R}
                               (iv)^{m-1}|v|\widehat g(v)\,dv .
$$
Their limits, in operator norm in the respective spaces, are
$$
       R_{m-1}= C_\varphi f+o(1),\qquad
       I_{m+1}= C_\varphi \partial_\theta f+o(1).                 \tag{B14}
$$
For the second equality use $(iv)^{m+1}/(i|v|)=i(iv)^{m-1}|v|$ and $d_n^{-1}n d_n=n$. Convergence of the principal constants holds by dominated convergence, uniformly in the two sign classes for $n\ne0$. The largest subleading imaginary symbol has degree $m$, so **its crude bound from homogeneity alone need not tend to zero** in the last row. All homogeneous imaginary symbols vanish at $n=0$, term by term. Indeed at angular fraction zero, the factors $(n/\lambda\pm1/\lambda)^2$ coincide in (B10). Thus by smoothness on the unit circle the term of degree $m$ is bounded by $C |n|\lambda^{m-1}$ and contributes $O(\epsilon)$ times an order zero multiplier in the last row. This includes any slow $U$ derivatives or metric factors in the recursion. All lower terms already have a positive power of $\epsilon$ (possibly with a logarithm). This proves (B14). The coefficients $R_j,I_j$ here denote derivatives, not divided Taylor coefficients.

The trace of the Euler field at $A=0$ is real, with transverse degree-$m$ term $-[s^{m-1}]\varphi(s)\,U^m f(\theta)$ and no lower terms. The ordinary recurrence of (AR5) for the Euler field now proves that all its real coefficients through degree $m-1$ and imaginary coefficients through degree $m+1$ tend to zero in $C^{p+1-k,\beta}$ and $C^{p+2-k,\beta}$ respectively for degree $k$. In fact each increase by two transverse orders uses at most two angular derivatives in the same component, and at most one from the opposite component. The same recurrence gives the two leading terms (B4) with errors tending to zero in these norms. Choose the harmonic homogeneous $T$ of degree $m+1$ with $T_A$ the harmonic of degree $m$ determined by the two limiting real data. Such $T$ exists uniquely by integrating homogeneous harmonics (differentiation in $A$ is an isomorphism between the two positive adjacent degrees). The degree $m+2$ imaginary increment solves
$$
                  \Delta_{A,U} Z=-2\partial_\theta T_A,\qquad
                  Z(0,U)=0.
$$
The field $-A\partial_\theta T$ has these properties, and its mixed derivative $\partial_A\partial_U^{m+1}$ at zero is $\partial_\theta\partial_U^{m-1}\partial_A T_A$ by harmonicity of $T$. This is exactly (B14). The conformal coordinate change then gives the stated physical factors in (B5). Only lower, vanishing errors enter from the nonlinear terms of the fixed coordinate change.

Choose one $\varphi$ equal to $s^{m-1}$ near zero times a cutoff, and a second supported in $1<s<2$ with $C_\varphi\ne0$. For the latter use the off-diagonal kernel of $|D|$ on the line, $-1/(\pi t^2)$ at $t\ne0$, and its $(m-1)$st derivative. This kernel follows by differentiating the Poisson kernel $a/(\pi(a^2+t^2))$ in $a$ at zero with negative sign. A nonnegative nonzero profile there suffices. Thus arbitrary real data in the two-dimensional space for $T$ can be prescribed by a fixed nonsingular real matrix acting on the two functions. Absorb the nonsingular matrix in (B5) and the physical scalings into this same choice. Write the two coordinates as $f_1,f_2$, where $f_2$ has mean zero. After application of $\mathcal I$ the limiting new pair is exactly
$$
                 (f_1,f_2)\ \in\
  C^{p+1-m,\beta}\times C^{p+1-m,\beta}_{\rm mean\ 0}.             \tag{B15}
$$
All old pairs of degrees $L\le j<m$ tend to zero under this linear addition in their respective $C^{p+1-j,\beta}$ norms.

For completeness the same mappings, without any smallness claim, hold for each **fixed earlier** profile of index $i$ at each stage $L\le i\le m$ with input $C^{p+1-i,\beta}$. For these use (B12) at that fixed positive width with $i$ in place of $m$ for the datum scaling. The symbols for the real and imaginary normal rows have order at most $j+1-i$ and $j-i$ on the input. The real bottom trace at degree $k$ has order at most $k-i$. Thus the same recurrence gives the same bounds for all jets read through the indicated orders. For the (AR13) low profiles use $i=1$ and fixed width with profiles supported off zero; this just expresses their datum scaling $1/|n|$. These proofs apply with any fixed larger regularity order and to first variations, and use smooth approximations in weaker norms to identify the bounded maps on ordinary Hölder spaces. The Euler coordinates here are used for the singular linear term only; full field and surface composition are checked separately.
