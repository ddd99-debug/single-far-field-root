# Proposition 508. Uniform passage to infinity through a removable edge with the original radial growth

## statement

At a boundary line as in Proposition 506 translate its unique contact to zero. Use the holomorphic chart
\[
 b=\bar w/2,\quad w(u)=w+u e-u^2 b/2,\qquad
 X=s w(u)+a b,\quad e=n\times v .
\]
For one of the radial lifts consider the two signed source corrections \(A_\pm\) in Proposition 256, omitting the incident terms. Suppose they extend holomorphically from the clear side through \(X=S w\) for arbitrarily large positive real \(S\) on that lift. Then for some \(S_0,\rho>0\) they continue to
\[
             |s|>S_0,\quad |a|<\rho,\quad |u|<\rho
\]
on the radial double cover, with the estimates
\[
                      |A_\pm|\le C |s|^{-1/2} e^{C\sqrt{|s|}}.       \tag{508.1}
\]
The continuation agrees with the original germs in a clear subchart. In particular under the escape hypothesis this conclusion holds on both lifts at every parameter of the open full-measure set in Proposition 507. Throughout this enlarged chart, including lines that enter the real material, every fixed line parameter carries arbitrarily high points on selected common hypersurfaces of the **continued** fields, allowing both lifts.

## proof

We give the continuation estimate directly for the Helmholtz equation. Write \(V=s^{1/2} A_\pm\) on the radial cover. The coordinate metric is \(2\,ds\,da+s^2du^2\), since \(w'(u)^2=1,\ b\cdot w(u)=1,\ w(u)^2=b^2=0\). Thus \(2\partial_s\partial_a+s^{-1}\partial_a+s^{-2}\partial_u^2\) is the Laplacian, and
\[
             \partial_a\partial_s V
                   =-\tfrac12(k^2+s^{-2}\partial_u^2)V .           \tag{508.2}
\]
This calculation uses the translated source corrections themselves. Multiplying them by an incident exponential would change the equation.

For every sufficiently small real \(h>0\), the original clear region contains
\[
       a=h,\qquad |u|<c\sqrt h,\qquad |s|\ge S_* ,
\]
where \(c>0,S_*\) are independent of \(h\). Indeed \(|h-w\cdot Y|\ge c_0(h+|Y|^2)\) by Proposition 506, the perturbation by \(u\) costs at most \(C c\sqrt h\,|Y|\), and \((hb-Y)^2/(2s)\) costs at most \(C(h^2+|Y|^2)/|s|\). This holds with a small open margin also for \(|a-h|<c_1 h\). The branches exist there by deformation. The layer estimate gives \(|V(s,h,u)|\le C_h e^{C\sqrt{|s|}}\) throughout this chart.

Fix \(S\ge S_*\) large enough as specified below, at which the stipulated extension holds. The second datum \(V(S,a,u)\) is holomorphic on a neighborhood of \(a=u=0\). Choose \(h\) sufficiently small **after** fixing \(S\) so this datum is bounded for \(|a-h|\le 2h,\ |u|\le c\sqrt h\), decreasing \(c\) in advance if needed. The two data agree at the corner by clear-side identity. For radial paths from \(S\) to \(s\) take first a turn on the circle of radius \(S\), then a radial segment outward, allowing angles in an interval containing two turns with a small overlap. For these paths let
\[
           L=\int |ds|,\qquad J=\int |ds|/|s|^2 .
\]
They satisfy \(L\le C_0|s|,\ J\le C_0/S\) for one absolute constant. Use the universal cover in this bounded range of argument for the construction.

Set \(D=V(s,h,u)+V(S,a,u)-V(S,h,u)\) and
\[
         {\cal I} f=-\tfrac12\int_h^a\int_S^s
                  (k^2+t^{-2}\partial_u^2)f(t,\alpha,u)\,dt\,d\alpha .
\]
Use straight offset segments. The series \(\sum_{m\ge0}{\cal I}^{m}D\) converges normally for \(|a-h|<2h,\ |u|<c\sqrt h/2\) and the indicated high radial region. Indeed in \(m=j+l\) steps take \(j\) undifferentiated and \(l\) angular terms. Cauchy's estimate on the \(u\) disk gives \((2l)!\delta^{-2l}\), where \(\delta=c\sqrt h/2\), times \(C_{h,S} e^{C\sqrt{|s|}}\) for the last datum anywhere along the path. The ordered radial integrals summed over these choices cost \(L^j J^l/(j!l!)\), by permuting the two types of variables in their product simplices. The offset integral costs \(|a-h|^{j+l}/(j+l)!\). Hence after removing the common datum bound, the sum at \(j,l\) is bounded by
\[
        \frac{(k^2 |a-h|L/2)^j}{(j!)^2}
        \frac{(2l)!}{(l!)^2}
            \left(\frac{|a-h|J}{2\delta^2}\right)^l .
\]
Choose \(S\) large enough that \(4h C_0/(S\delta^2)<1/2\), independent of \(h\). The angular sum is bounded geometrically and the first sum is at most \(\exp(C\sqrt{|s|})\), by comparison with the square of an exponential series. This proves (508.1).

The path primitives on the cover are holomorphic, initially allowing a small neighborhood of \(S\) as well. The sum solves the integrated equation and agrees locally at the corner with the original solution. Uniqueness there follows by successively computing mixed Taylor coefficients in \(s-S,a-h\) from (508.2) and the two prescribed axes. Thus there is agreement for the entire clear subchart near \(a=h\) by continuation. On overlaps after two turns the expressions agree there and hence on the whole smaller polydisk by analytic identity. This descends the construction to the double cover. A product with equal sufficiently small radii \(\rho\) is contained in the two parameter disks.

In the application of Proposition 507 every sufficiently high \(S w\) is an ordinary single contact by the quadratic clearance. Proposition 505 gives the stipulated extensions. Shrink the parameter chart so \(d\cdot w(u)\) never vanishes. Restore the two incident terms. On the continued family the proof of the dichotomy of Proposition 257 applies without change, since (508.1) gives its bound and the marked analytic divisor selection is preserved. At \(a=h,u=0\) infinitely many selected radial points were present by Proposition 506 and its proof. Use the dichotomy on the connected enlarged disks including that point before shrinking. This proves the last assertion.

The continuation through a transversely intersecting line need not have a literal integral with a continuous root on the original source wall. No replacement by an unevaluated opposite determination, and no deletion of a jump on the far side of a cut, is used here.
