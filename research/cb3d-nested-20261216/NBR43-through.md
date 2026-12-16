# NBR43-2. A single mark prices every edge leaving its through component

Assume the setting of NBR43-1, with all dying slots below in $L\cap K^\circ$. Let $x_0,\ldots,x_m=x$ be a finite simple path of joint edges. Suppose $x_i=f_i(x)$ are actual through-analytic local diffeomorphisms, $f_m(x)=x$, and $x_0$ has an actual ordinary mark $d$. Let $(x,y)$ be any further joint edge, **not** assumed through-analytic. Then the reverse price at $y$ is positive almost surely. The case $m=0$ is NBR43-1. One can in particular use an arbitrary mark anywhere in the through component, with no mark at either end of the last edge. The hypotheses on finite limits and admissible charts are those of N285 and NBR43-1. Positivity on the internal through steps is already available in NBC41-01.

## 1. Transmitted mark

Use the through path and fixed signs of N262. Rescale the inputs $A_i$ successively by constant nonzero factors so that the starting ordinary equation has leading term $A_0$, every internal edge has leading part $A_i-A_{i+1}$, and the final joint equation has leading part $A_m+\sigma B$ for $B=F(y)$. The ordinary and final joint fields in this scaling will be denoted by $W$ and $Z$. Write $x_{-1}=d$, $x_{m+1}=y$. The ordinary pressure is $p=W_t(x_0,d)$, with $p_2=W_{tt}(x_0,d)$ and $\det(p,p_2)\ne0$ as a germ. Let $C_{i,\pm}$ be the coefficients of $dx_i$ in the incident differential after division by the corresponding incidence sign and leaving $dA_i$ explicit. The formula is $J_i(x_{i\pm1}) A_i$ plus frozen evaluation derivatives, as in N262. Solving successively for $dA_i$ gives
\[
 \begin{split}
 dA_i&=-p\,dd-Q_i\,dx,\\
 Q_0&=f_0'C_{0,-},\qquad Q_{i+1}=Q_i-f_i'C_{i,+}+f_{i+1}' C_{i+1,-},\\
 C\,dx-p\,dd&=-\sigma\,dB-E\,dy,\qquad
 C=\sum_{i=0}^m f_i'(C_{i,+}-C_{i,-}).
 \end{split}                                                       \tag{1}
\]
Differentiate as in NBR43-1 (3). The ordinary and final mixed derivatives at their respective zeros vanish, so
\[
 \begin{split}
     dp&=p_2\,dd,\qquad dC=R\,dx-I p\,dd,\\
 I(x,d,y)&=\sum_{i=0}^m f_i'(x)
                 [J_i(x_{i+1})-J_i(x_{i-1})].
 \end{split}                                                       \tag{2}
\]
In fact, the coefficient of $dd$ in a frozen internal coefficient differential comes only from $J_i\,dA_i$ since all internal coordinates depend on $x$ alone. At the ends the additional explicit variations of the opposite argument, including its incremental memory, give zero by the actual mixed equation. These formulas only differentiate along the genuine germs.

The inverse system driven by $G=(y,B)$ is now obtained as in §1 of NBR43-1, except possibly when $C=I=0$ as germs. For collinear $C\ne0$ or $C=0$, $I\ne0$, the differentiated identity gives $dd=h\,dx$, and $C-hp$ is exactly $Z_x$ as a germ on the joint zero since $x_m=x$. The nonzero partial argument applies as before. All the internal coordinates, inputs and memories are included in the same enlarged state. The through data $f_i$ may be adjoined by the countable analytic-element convention of N262.

## 2. The zero-coefficient case

Assume $C=I=0$. If $V(x-y)$ vanishes identically, $y-x$ is constant and the step is already through, handled by NBC41-01. Otherwise $I_y=V(x-y)$ is a nonzero pivot, and
\[
                       I_d=-f_0'V(f_0-d)
\]
is also nonzero as a germ. Indeed an identically vanishing $V(f_0-d)$ makes the ordinary mark affine, forbidden by genuine nonextension. If $I_x$ is not zero as a germ, use $p\,dd=\sigma\,dB+E\,dy$ and $I_x dx+I_d dd+I_y dy=0$ to finish the inverse system.

Suppose therefore $I_x=0$ on the actual germ. By the terminal pivot test $I=0$ determines $y=Y(x,d)$ analytically through the limiting arguments. Moreover $Y_x=0$ on the germ. In fact $Y_x$ must vanish as a two-variable analytic germ. We recall the reason. If the true $d$ satisfies any nonzero analytic equation in $(x,d)$ through its limiting arguments, the local reduced plane curve has finitely many analytic branches after a finite ramified cover of a punctured $x$ disk. The vertical components can be discarded as $x$ is nonconstant. On that punctured disk the true ordinary equation, in the variable $f_0(x)$ with the continued opposite argument $d$, is an affine linear analytic memory ODE. Its solutions continue along any compact path there using the finite cover and the buffered ordinary chart. Hence the genuine horizontal input at $x_0$ continues along all those paths, and the full profile follows by the Goursat continuation as in NBR43-1 §3. This would isolate a point of $L$ since $f_0$ is a local diffeomorphism and $x_{0,*}\in K^\circ$. This is impossible.

Thus $Y=Y(d)$ and differentiating $I=0$ gives the actual two-variable identity
\[
                  V(x-Y(d))\,Y'(d)=f_0'(x)V(f_0(x)-d).              \tag{3}
\]
Set $g=Y^{-1}$, so with independent $x,t$ this reads $V(x-t)=f_0'(x)g'(t)V(f_0(x)-g(t))$. As in N262, differentiate the log once in each variable and divide by the identity to deduce $Q(x-t)=Q(f_0(x)-g(t))$ where $Q=(V'/V)'/V$ is nonconstant rational for $k>0$. The sum of the two partial derivatives gives $f_0'=g'$ since the rational derivative is not identically zero there. Therefore they are a common nonzero constant $\alpha$. The sole pole and the value at infinity of $V$ give
\[
                        f_0(s)=g(s)=\alpha s+b,\qquad \alpha=\pm1.
\]

Now $Z(x,y)$ and $W(f_0(x),g(y))$ solve the same mixed equation. Both vanish on the true joint germ, and their first partials there are equal. Indeed along that germ $Z_x=-p\,dd/dx$ by (1) and $C=0$, while $f_0'W_{x_0}=-p\,dd/dx$ by the ordinary root. Both Cauchy data agree on the noncharacteristic germ, so they coincide as a full product germ. Fix an ordinary $x$ on a sufficiently late tail. The second field is analytic across $y_*$ in the opposite argument because $g(y_*)=d_*\in D$ is an ordinary point, taking the full small disk separated from $f_0(x)$ and with $x$ fixed. This continues the true opposite trace at the fixed $x$. To see that it is the desired determination, one can keep that $x$ fixed while following $y$ along its remaining tail in the small disk. The initial product germ agrees there by continuation. The change back from this ordinary anchor to a remote anchor follows by a compact path in $D$ avoiding $y_*$ and the mixed equation as in N285. This contradicts genuine nonextension at $y_*$. The case is excluded.

## 3. Conclusion

The system (4) of NBR43-1 is available in all remaining cases. Its §2–4 comparison now applies with the enlarged finite path states. The incumbent $x$ is still in the material interior at death, and the continuation of the lifted inverse through an ordinary value of $y$ cannot meet $L$, by the same local degree argument applied to its $A_m$ trace. All other internal coordinates are analytic functions of $x$ on their fixed disks. They likewise cannot encounter $L$ on ordinary continuation, by applying that argument to the corresponding $A_i$. The tail tests can include the existence of a finite path of the specified types, in the countable enumeration of inverse charts. Consequently the final joint steps from through components carrying marks have positive reverse price, regardless of throughness on those final steps.

This does not propagate the property across a second consecutive non-through step merely because the preceding step now has positive price. In particular, a known through comparison of the last edge was used only in the explicit $V(x-y)\equiv0$ case. The same local comparisons would hold for other fields with the necessary genuine independence and maximal continuation, without excluding the known mixed incidences.
