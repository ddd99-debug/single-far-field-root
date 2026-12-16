# NHQ46-06. Multiplicity at a pressure-peak atom and the opposite-sign pressure line

Use NHQ46-03 and the hypotheses of NHQ46-04 through the nonzero limit of its §2, **without** its extra geometric condition (1). Thus $W_*$ is a nonzero regular column and every finite angular dilation $\ell$ gives $W_*(w,\ell w)=0$. Use the actual entire right side
\[
               H(x,y)=(e^{h(x+y)}+S_h(x,y))_{h=\pm k/2}
\]
of NNT42 (1), keeping the two entries, and set $x_*=\lim x_t(1)$ after subselection. At any such atom of the full active multigraph the following hold.

* Every finite dilation has multiplicity at most two, counting the whole multigraph.
* A double dilation requires **opposite signs** at its two nearby members on each sufficiently small ordinary parameter disk where $\partial_v W_*(w,\ell w)$ does not vanish, with coherent determinations on the common product. If $H_*=H(x_*,x_*)\ne0$, then the entire column $W_*$ and the entire normalized anchor $f$ take values in the line $\mathbb C H_*$. Near a regular point of this limiting wall the angular separation of the two members has size comparable to
\[
                          t\,|a_t|^{1/2}/U.                          \tag{1}
\]
* Consequently if NHQ46-05 (1) holds and both entries of $H_*$ are nonzero, every finite dilation is simple. No nonvanishing of $H_*$ on the entire unknown core is being assumed.

Indeed $\partial_v W_*(w,\ell w)$ cannot be identically zero. Away from the diagonal the weighted column solves the analytic mixed equation in NHQ46-04. The line $v=\ell w$ is noncharacteristic. If that derivative vanished, the weighted column and its normal derivative would vanish on the line, giving zero identically by the analytic Cauchy recurrence. Explicitly in coordinates $w,r=v-\ell w$ the coefficient of the pure second $r$ derivative is $-\ell$, so the entire Taylor recursion is forced to vanish. A zero of the weighted column on an open disk implies the same for the unweighted one, impossible by §2.

Choose a small parameter disk about a point where one component of this derivative is nonzero. On the corresponding product neighborhood the two analytic columns
\[
        W_t(w,v)\ \mp\ \frac{\sqrt{a_t}}{U}H(x_t(w),x_t(v))
\]
both converge to $W_*$ in all local derivatives. In the selected component each sign has at most one zero in a fixed sufficiently small $v$ disk about $\ell w$ for every $w$ in the smaller parameter disk, by the simple zero and Rouché, or directly by the uniform derivative test after rotation. The physical signed relation holds with one of these two signs at each actual labeled root. At generic $w$ all projected values are distinct because the correspondence is reduced on the normalization. Hence at most two labels approach the slope. If two do, each sign supplies one of them. The simple zeros in the chosen component give holomorphic determinations $v_+(w),v_-(w)$ there, tending locally uniformly to $\ell w$. Both entries obey the corresponding signed relations by the identity theorem.

Subtracting gives, locally uniformly,
\[
    (v_+-v_-)\big(\partial_v W_*(w,\ell w)+o(1)\big)
              =\frac{\sqrt{a_t}}{U}\big(2H_*+o(1)\big).
\]
For $H_*\ne0$ this proves (1) by the exponential chart and gives the claimed direction of the limiting normal derivative. A linear functional annihilating $H_*$ therefore gives a column with zero value and normal derivative on this piece, so it annihilates $W_*$ everywhere by the same analytic Cauchy recurrence. Section 2 of NHQ46-04, applied after that fixed linear functional, proves it also annihilates $f$. This contradicts the single surviving entry of NHQ46-05 if both entries of $H_*$ are nonzero.

A simple dilation, or a double one with exactly the polarization just described, is not ruled out in general. In particular no assumption that two nearby physical roots must use the same sign has entered the argument.
