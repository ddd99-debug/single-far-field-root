# Later rows using only the buried side

## HD1. Half-space rows and the next chamber poles

At each later degree solve the successive half-space rows first by the single ordinary moment $V_m$. At the target leading gradient zero this has diagonal $m$ and no earlier response, by (HA.3). Even when the current higher data are retained, the replacement of $y_1^A,y_2^A$ suffices for this statement. All the new chamber controls below are log moments of **positive** index. They have zero principal response in every half-space row, by HB1 and the zero ordinary moments. In particular no extra singular exterior test is imposed.

We give the angular inversion on the chamber side. Write $L_m$ for the scalar in (LM.2), and put $\mathcal L_{\gamma_t}X=\omega X'-\gamma_t\omega'X$ with $\gamma_t=(t-4)/6$. In each chamber row the first log of the test starts at relative four with multiplier $L_m$, with zero relative five. Through relative seven, its relative-two and three corrections are $L_m$ times the ones for a pole of order $m-4$. Relative two is LM2, and relative three follows from the odd angular inverse, since a later log coefficient is not yet needed there. For $m=8$, the relative-three computation uses the pole of order four as justified in BL2. Through these relative orders the regular field has no log under the replacement of HA3. Consequently the parallel component is arbitrary using $D_{m-4}$ with nonzero leading coefficient, and in the transverse projection the controls $D_{m-6},D_{m-7}$ give nonzero multiples of
$$
             L_m\,\mathcal L_{\gamma_{m-4}}(D_i/c_1) .           \tag{HD.1}
$$
The notation in (HD.1) means the corresponding index $i=m-6$ or $m-7$ separately. This uses (L.3) with the chamber sign and division by $G$, exactly as in (HC.2).

For $m=8$ use $D_2,D_1$ for the transverse part (one suffices) and $D_4$ for the parallel part. The transverse exponent is zero with two scalar tests as in BL2. For $m=10$ use $D_3$ and $D_6$, leaving $D_4$ as previously chosen. The exponent is $1/3$ with one scalar test. The controls affect no earlier row, using the vanishing at relative five for $D_3$. There are no new scalar tests after this stage. In these statements row four and rows two and six have already been solved by HC.

## HD2. The double log for every higher even pole

For $m\ge12$ the leading repeated log is at relative eight with multiplier
$$
                           J_m=L_m L_{m-4}/2                    \tag{HD.2}
$$
on a pole of order $m-8$. Its relative-one correction is zero and its relative-two correction is $J_m$ times that of the pole of order $m-8$. Indeed the single log from relative four obeys the same equations up to its own obstruction four degrees later. Part of the forcing at that obstruction is the relative-two correction of this single log, exactly the calculation in LM2. Radial differentiation of the squared log gives the factor two in (HD.2). There is no other earlier squared log. The relative-two correction after that leading squared log has the opposite parity from its free sine, so is fixed as in LM2. These degrees are still negative through relative ten. For the earlier row ten the possible squared log at relative eight has zero coefficient by $L_6=0$, and at row eight there is no double log at a negative degree. In all these calculations relative orders at most ten of the *product* use no regular-field logs under HA3. This follows by replacing the free coefficients through degree twelve, which is available.

For $m=12$ use $E_2$ and $D_5$ for the transverse part, $D_8$ for the parallel part. The earlier ten row is unchanged by $E_2$ as just shown. At the current row $E_2$ gives a nonzero multiple of $\mathcal L_{\gamma_4}(E_2/c_1)$ by the relative-two product associated with $J_{12}$. With $D_5$ giving exponent $\gamma_8$, this yields (LM.8) and a full solution.

For $m\ge14$ use the labels
$$
              E_{m-10},\quad D_{m-7},\quad D_{m-4}
$$
and add the following increment to the label already used in the preceding row:
$$
       D_{m-6}=-\frac{(m-10)J_{m-2}}{(m-6)L_{m-2}}E_{m-10}.       \tag{HD.3}
$$
In the preceding chamber row this cancels the leading squared log with the leading first log. $D_{m-7}$ does not enter that row by the zero relative-five term. No earlier row is changed. The top transverse response has a nonzero multiple of $\mathcal L_{\gamma_{m-8}}(E_{m-10}/c_1)$ from (HD.2), plus a known multiple of $\mathcal L_{\gamma_{m-4}}(E_{m-10}/c_1)$ from (HD.3), and an independent nonzero multiple of $\mathcal L_{\gamma_{m-4}}(D_{m-7}/c_1)$. Distinct exponents give (LM.8) again, and the remaining parallel component uses $D_{m-4}$. These conclusions transfer to the weighted labels since the reciprocal weight has no relative one and its higher terms here affect only the parallel component. All earlier cancellations also hold before replacement of the regular fields: on the chamber side only the common leading derivative and the absence of relative one are used in the preceding row, while a product with a regular log there would cost at least relative ten for a squared log. On the half-space side the positive log labels remain invisible even if $y_1^A$ is nonzero.

## HD3. Fixed finite constraints

Combining HC and HD, we have a continuous map $\mathcal D$ of finite rank from the simultaneous rows through ten onto $\mathbb R^r$ for some fixed $r\ge0$, whose kernel admits the indicated principal solver to every finite grade $n\ge40$. At degree ten the HA3 replacement through 32 includes every regular term needed for this map, so $\mathcal D$ is **fixed**. We use the triangular Green coordinates throughout. Subsequent rows subtract all previously chosen responses, including the positive powers through 17 in the singular products, without assuming that the higher regular jets are known in advance. This involves only finite differentiations at each grade. All output and label estimates on the strip and polynomial dependence on fixed large finite background bounds are as in BL3, since the new differential systems use only fixed coefficients in their denominators and finite matching matrices.

For any additional real parameters $v_1,\ldots,v_r$ use their **exact** derivative columns on the simultaneous rows. The only rank requirement is invertibility of their image under $\mathcal D$. Solve these scalar directions first, subtract their full responses, and then use the annular solver. HF below supplies this rank on the actual chambers, and HE justifies the annular estimates needed here.
