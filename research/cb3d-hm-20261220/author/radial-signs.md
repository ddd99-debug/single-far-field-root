# Compulsory radial sign changes of continuous-source angular coefficients

HM author result. This is an independent test on the actual sources in window.md. It is uniform over unbounded density norms, for each fixed prescribed jet order. It also gives a general test at arbitrary angularly varying rims from just the zero and first rows. We work with the real and imaginary kernels of the genuine three-dimensional outgoing potential.

## 1. Consequence for the one-window construction

Use the two radii $0<a<b$ and the compact planar support of window.md. Fix a closed annulus $[c_-,c_+]\Subset(a,b)$ containing the source support in radius. The solid, the hidden domain and the prescribed character used below are those of that note. In particular the hidden field $v$ has zero angular coefficients for an infinite rotation character, and the exterior zero sheet has the **parabolic collar** $x=(r^2-b^2)/(2b)$ about $r=b$. Only these facts, the actual plane and the exact jet matching at the two circles are used below. The statement is conditional on those geometric and data facts, independent of any density construction theorem.

Fix the exact jet order $s\ge2$. Set
$$
          m_s=\#\{j\ge0:2+4j\le s\},\qquad
          L_s=2s+1-m_s .                                          \tag{V1}
$$
Write the angular cosine projection of the complex planar density as the complex radial measure
$$
            d\mu_n(c)=
             c\int_0^{2\pi}\sigma(c,\psi)\cos(n\psi)\,d\psi\,dc.
$$
This convention uses angular coefficients of the observation kernel with normalized measure $d\phi/(2\pi)$, so convolution gives exactly the cosine projection of (W1) of window.md. The same results hold for finite complex measure data on the annulus, with the corresponding pushforward. All normalizations may be multiplied consistently by the nonzero real layer constant.

For **every sufficiently large positive $n$** in the missing character, at least one of $\Re\mu_n,\Im\mu_n$ must have **at least $L_s$ radial sign changes** in the fixed annulus. The threshold for $n$ can depend on $s$, the support annulus, the fixed radii and $k$. It is independent of the density and of the permitted approximation error away from the two circles. The same conclusion holds after any common phase rotation of the two components. If membership of only one complex angular character is given, real evenness of the angular shape and $J$-evenness of the hidden field give the same cosine vanishing. More generally it suffices simply that the inner cosine rows vanish for these $n$.

A signed measure with at most $h$ sign changes means there are at most $h$ ordered cuts in the radial interval such that, after choice of initial sign, it is alternately nonnegative and nonpositive on the intervening open intervals. Atoms on the cuts may be arbitrary. Equivalently it suffices that multiplying by a polynomial $\prod_j(c-y_j)$ with those simple real roots gives a measure of one sign. In this convention endpoints outside the cuts are included in testing the sign on their own intervals. For a smooth density the assertion requires ordinary alternating signs. For example at $s=2$ the lower bound is four radial changes, and as $s$ increases the number must grow. Taking the norm of a fixed angular coefficient arbitrarily large cannot replace these changes.

More precisely, put $f+ig=i^{-n}\mu_n$. If the in-phase measure $f$ alone has at most $L_s-1$ changes, then for some $C>1$
$$
                 \|g\|_{\rm TV}\ \ge\ C^{-n}(2n)!/n! .             \tag{V2}
$$
Thus for each fixed smooth density the in-phase projection itself must satisfy the stated sign bound for all sufficiently high orders in the missing character. Unlike the paired alternative, the starting order for this last in-phase conclusion can depend on that density. No inference of exact matching from these necessary conditions is made.

## 2. The relevant angular rows

Consider more generally the following $p+q$ rows at a positive angular order $n$. There are $p$ inner zero plane-trace derivatives, of orders $0,\ldots,p-1$ at $r=a$. For the outer rows we allow either $q\ge1$ initial zero plane-trace derivatives at $r=b$ or the zero of the trace along an outer real graph through degree $s$ with angularly constant Taylor coefficients there and dimensionless slope of absolute value one. In this graph case take
$$
                            q=s+1-m_s .                            \tag{V3}
$$
Only $q$ combinations of the graph rows will be used. For window.md take $p=s+1$ since the hidden angular character is absent on the interior side and all jets are exact. The exterior jets give zero graph trace at $b$ by the genuine exterior zero boundary condition and the parabolic collar. The proof below will give at least $p+q-1=L_s$ sign changes in the stated paired sense. For a pair with arbitrary nonconstant angular bending, assuming just (S2) of rings.md, take $p=q=2$ instead. Then it gives at least three changes for every sufficiently high angular order, regardless of angular dependence of the walls.

For the general rows set $L=p+q-1\ge1$. We work throughout on the fixed support interval and use $z=\log c$ for clarity. The mode of the pure plane on $x=0$ is $i^n J_n(kr)$, independent of $x$. After rotation by $i^{-n}$ and division of all kernel and plane columns by $d_n^*=4^{-n}\binom{2n}n$, all plane entries are real. The angular column of the cosine part of the outgoing kernel is real, and we use the same real row operations on the sine part. The following is the needed form after those operations:
$$
 \begin{array}{ll}
 F_i^-(z)=e^{-nz}(A_i(z)+O(1/n)), &0\le i<p,\\
 F_j^+(z)=e^{ nz}(B_j(z)+O(1/n)), &0\le j<q .
 \end{array}                                                       \tag{V4}
$$
Here $F$ denotes the cosine kernel entries. In the dimensionless radial derivative convention the functions $A_i$ and $B_j$ are respectively the $i$th and $j$th derivatives in $S$ at zero of
$$
         (c^2-a^2(1+S)^2)^{-1/2},\qquad
         (b^2(1+S)^2-c^2)^{-1/2}.
$$
The errors after extraction hold for as many fixed derivatives in $z$ as needed. The sine entries $G$ in these rows have $C^L$ norms bounded by $C^n/(2n)!$, with all fixed exponentials and polynomial factors absorbed. Let
$$
                    P_n=(k/2)^n/(n!d_n^*).
$$
The plane entries $H$ satisfy
$$
 H_i^-=O(P_n),\qquad H_j^+=O(P_n b^{2n} n^j),\qquad
 |H_{q-1}^+|\ge c_* P_n b^{2n} n^{q-1} .                           \tag{V5}
$$
For initial plane derivatives simply multiply the input functions before differentiation by $r^{-n}$ at $a$ and $r^n$ at $b$. Equations (V4)–(V5) then follow from (S4) of rings.md, the pure Bessel series and the sine estimate in ring-projection.md §1. We prove the graph version next.

## 3. Exact row count from the outer parabolic collar

Use $S=(r-b)/b,\ X=x/b$. For a modal plane or kernel entry $W_n$ include the common division by $d_n^*$, and put $D_n=r^n W_n$. The outer angular graph jets are those of $X=G(S)$ through degree $s$, with $G(0)=0$ and $G'(0)=1$ after the available reflection. Since only these jets matter, the angular projection of the graph rows is exactly the same as evaluating each mode separately there. The scaled equation for $D_n$ in $Z=nS,Y=nX$ is
$$
           \partial_Y^2D_n=-\partial_Z^2 D_n+
                 \frac{2-1/n}{1+Z/n}\partial_Z D_n
                          -(kb)^2 D_n/n^2 .
$$
It follows directly from the cylindrical equation including its radial first derivative. The initial normal derivative in $Y$ vanishes by reflection. Thus the first $s+1$ coefficients after graph substitution at $Z=\tau,\ Y=n G(\tau/n)$ are a real matrix $\mathcal T_n$ acting on the $s+1$ scaled plane data
$$
                 n^{-j}\partial_S^j D_n(0,0),\qquad 0\le j\le s .
$$
This is a finite triangular Taylor computation. Its coefficients converge with error $O(1/n)$ to the matrix $\mathcal T$ given by the even-in-$Y$ equation
$$
          D_{YY}+D_{ZZ}-2D_Z=0,\qquad Y=Z=\tau .                    \tag{V6}
$$
In particular the first $q$ columns are determined by the plane polynomials $Z^j/j!$, $0\le j<q$.

To verify that those columns have rank $q$, put $D=e^Z V$. Then $(\partial_Y^2+\partial_Z^2-1)V=0$. A basis of even jets through total degree $s$ is given by $I_l(r)\cos(l\theta)$ for $0\le l\le s$, where $(Z,Y)=r(\cos\theta,\sin\theta)$ and $I_l$ is the modified Bessel function regular at zero. This follows by the angular integral of $\exp(r\cos\theta)$, or by its power series with leading term $(r/2)^l/l!$ and the distinct leading plane degrees. Each trace on $Y=Z$ has leading coefficient proportional to $\cos(l\pi/4)$ and vanishes identically there exactly for $l=2,6,10,\ldots$. Thus the zero trace through order $s$ has the plane-data kernel spanned, in $D$ coordinates, by
$$
          e^Z I_l(Z),\qquad l\in\mathcal R=\{2,6,10,\ldots\}\cap[0,s].
$$
Its dimension is $m_s$. In ordinary power coefficients these columns have entries
$$
        [Z^j]e^Z I_l(Z)=\frac{2^{-j}}{j!}\binom{2j}{j-l} .          \tag{V7}
$$
Indeed average the $j$th power of $1+\cos\theta$ against $\cos(l\theta)$. The last $m_s$ entries $j=q,\ldots,s$ give an invertible square matrix. In fact, after extracting row and column factors, its entries become
$$
                          \prod_{h=j+1}^s(h^2-l^2),
$$
by multiplication by $(s-l)!(s+l)!$ in each column and the corresponding row cancellations. This formula gives zero also when $l>j$. The degrees in $l^2$ are $0,\ldots,m_s-1$ in reverse order, hence invertibility by distinct nodes. This proves the required rank of the first $q$ columns of $\mathcal T$.

Choose $q$ independent output rows of those columns. For all large $n$ apply their bounded exact inverse on the first $q$ columns of $\mathcal T_n$ and multiply row $j$ by $n^j$. In the transformed cosine entries the unused terms with initial order $i\ge q$ have an extra factor $n^{j-i}=O(1/n)$. Formula (S4) now gives (V4) including derivative bounds. The same finite operations preserve the claimed sine bound. The actual scaled plane input, divided by $P_n b^{2n}$, tends through every fixed order to the plane data $e^{2Z}$, by its Bessel series. This immediately gives the upper estimates in (V5).

For its required lower estimate we must check the last recovered coefficient at index $q-1$ is nonzero. Equivalently no combination of the columns (V7) fits $e^{2Z}$ in the $m_s+1$ entries $q-1,\ldots,s$. The expansion of $e^{2Z}$ in those entries is the sum of (V7) for $-s\le l\le s$, using $I_{-l}=I_l$. By the same row change as above, the determinant comparison with the resonant columns is nonzero exactly if
$$
       \sum_{l=-s}^s \binom{2s}{s-l}
                          \prod_{h\in\mathcal R}(h^2-l^2)\ne0 .     \tag{V8}
$$
Indeed the additional column is that sum of additional polynomial-evaluation vectors weighted by $1/((s-l)!(s+l)!)$ up to an overall factor, and the determinant of each term has the Vandermonde factor for its extra node $l^2$.

For a short direct sign check put $m=m_s$ and $x=\sin^2(2\theta)$ near zero. The functional taking the coefficient of $x^m$ in $f(\theta)/\cos(2\theta)$ on even analytic germs is proportional by a nonzero real factor to applying $\prod_{h\in\mathcal R}(\partial_\theta^2+h^2)$ to $f$ at zero. Both use derivatives through $2m$ with nonzero highest coefficient, and both kill the $m$ functions $\cos((4j+2)\theta)$, $0\le j<m$, whose jets are independent. For the first functional use the odd Chebyshev polynomial in $\cos(2\theta)$ divided by $\cos(2\theta)$, a polynomial in $x$ of degree $j$. Apply this to $f(\theta)=\cos^{2s}(\theta/2)$, whose Fourier expansion gives (V8) up to the nonzero factor $4^{-s}$. With $v=\tan^2(\theta/2)$ one has
$$
 x=16v(1-v)^2/(1+v)^4,\qquad
        \frac{dx}{x}=\frac{1-6v+v^2}{1-v^2}\frac{dv}{v}.
$$
The ordinary coefficient substitution, or the residue at zero of $f\,dx/(\cos(2\theta)x^{m+1})$, gives
$$
   [x^m]\frac{f(\theta)}{\cos(2\theta)}
       =16^{-m}[v^m]\frac{(1+v)^{4m+1-s}}{(1-v)^{2m+1}}>0 ,
$$
since $s\le4m+1$. This proves (V8) and finishes (V5).

## 4. Uniform real moment control after eliminating the plane

Delete the last outer row after subtracting from every other row its plane ratio times that last row. In other words replace $F_j$ by
$$
       \widetilde F_j=F_j-\frac{H_j}{H_{q-1}^+}F_{q-1}^+
$$
for the $L=p+q-1$ retained rows, and likewise for $G$. The eliminated plane is exact. The remaining real rows still have form (V4) with the same leading functions. For earlier outer rows the ratio is $O(1/n)$, and on the inner rows after extracting $e^{-nz}$ the added term has the exponentially small factor $(c/b)^{2n}$ up to polynomial losses. The transformed imaginary kernels have $C^L$ norms at most $C^n/(2n)!$.

Order the inner rows first and outer rows next, each in increasing index. On the compact log-radius interval, every initial Wronskian of the $\widetilde F_j$ is nonzero for large $n$, with absolute value between $C^{-n}$ and $C^n$. Here and below $C>1$ may increase for a fixed row count. First the leading amplitude systems of the respective groups have all initial Wronskians nonvanishing. They are nonsingular triangular changes of powers of $(c^2-a^2)^{-1}$ or $(b^2-c^2)^{-1}$ multiplied by their order $-1/2$ factors. Those nodes have nonzero derivatives on the interval. This proves the assertion within one group after removing the common exponential.

For a mixed initial system of $p$ inner and $j$ outer rows, remove their exponential factors in the Wronskian and replace the derivative rows by powers of $\partial_z+n$, an invertible triangular row change with diagonal one. They now act on the amplitudes by $\partial_z$ for the first block and $\partial_z+2n$ for the second. Its highest power is $(2n)^{pj}$ times the product of the two amplitude Wronskians, up to a factor tending to one. Indeed expand by the $j$ rows assigned to the outer block. For derivative orders $k_1<\cdots<k_j$, the highest power is at most $\sum k_i-j(j-1)/2$, because the selected outer amplitudes must have distinct derivative orders for a nonzero minor. This maximum occurs only at $p,\ldots,p+j-1$. There the coefficient from the binomial determinant $\binom{p+i}{h}$ for $0\le i,h<j$ is one by successive differences. Errors in the amplitudes are $O(1/n)$ in all the fixed derivatives by (V4). This proves the stated bounds.

Consequently for each initial subsystem $f_1,\ldots,f_l$ of the retained real rows and all ordered distinct log-radius points $z_1,\ldots,z_l$ one has
$$
 C^{-n}\prod_{i<j}|z_i-z_j|\le
          |\det(f_i(z_j))_{1\le i,j\le l}|
                   \le C^n\prod_{i<j}|z_i-z_j| .                  \tag{V9}
$$
For the lower bound divide the columns by $f_1(z_j)$, subtract adjacent columns and integrate the derivatives of $f_i/f_1$ on successive intervals. The shorter system of those derivatives has the same type of Wronskian bounds, by the identity
$$
 W((f_2/f_1)',\ldots,(f_l/f_1)')=W(f_1,\ldots,f_l)/f_1^l
$$
and its shorter versions. Induct on the length, starting from one. The determinant of the shorter system has constant sign on ordered points by its nonvanishing and connectedness. The integral of the shorter Vandermonde over the product of successive intervals is the original Vandermonde divided by $(l-1)!$, as follows by applying the column subtraction identity to monomials. This proves the lower bound including arbitrarily close distinct points. For the upper bound use divided differences of columns and the $C^{l-1}$ estimates $\le C^n$ on the entries. This upper-bound argument applies to any selection of functions with the same derivative bounds.

It follows for every real signed measure $\mu$ with at most $L-1$ sign changes that
$$
 \sup_{\|\varphi\|_{C^{L-1}}\le1}
     \left|\int\varphi\,d\mu\right|
     \le C^n\max_{j\le L}\left|\int\widetilde F_j\,d\mu\right|.     \tag{V10}
$$
We use the log-radius coordinate and the pushed-forward measure, without changing signs. If there are $h\le L-1$ cuts $y_1,\ldots,y_h$, form the determinant of the first $h+1$ rows at $y_1,\ldots,y_h,z$ divided by the Vandermonde of the first $h$ points. By (V9) it has absolute value bounded below by $C^{-n}\prod_j|z-y_j|$ and alternates sign at those cuts. Its coefficients in the real rows are bounded by $C^n$ by the upper bound on minors. Orient its sign to agree with $\mu$ off the cuts. Integration therefore bounds the integral of that product against $|\mu|$ by $C^n$ times the rightmost maximum in (V10). Interpolate $\varphi$ at the cuts by the first $h$ rows. The interpolation coefficients have absolute value at most $C^n$ by Cramer's rule and the upper bound with the test function included. The residual is bounded by $C^n\prod_j|z-y_j|$ by its zeros and its $C^h$ bound, including at the cuts. This proves (V10), using just the first signed test for $h=0$.

## 5. The complex equation and the cost of keeping one projection simple

With $f+i g=i^{-n}\mu_n$, the projected equations after eliminating the plane are
$$
    \int\widetilde F_j\,df=\int\widetilde G_j\,dg,\qquad
    \int\widetilde F_j\,dg=-\int\widetilde G_j\,df .
$$
The same equations hold for any common complex phase rotation of this pair because the system is homogeneous. Denote the norm on the left of (V10) by $\|\cdot\|_*$. If both measures had at most $L-1$ changes, then
$$
       \|f\|_*\le \frac{C^n}{(2n)!}\|g\|_* ,\qquad
       \|g\|_*\le \frac{C^n}{(2n)!}\|f\|_* .
$$
For large $n$ both measures would vanish. That contradicts the nonzero last plane row in (V5). This proves the paired sign-count assertion. With only the in-phase sign restriction, the first inequality and the last real equation before elimination imply
$$
    |H_{q-1}^+|\le C^n\|f\|_*+
                         C^n\|g\|_* /(2n)!
                         \le C_1^n\|g\|_* /(2n)! .
$$
Using (V5) and $\|g\|_*\le\|g\|_{\rm TV}$ proves (V2).

This is a restriction on radial oscillations of each actual angular tail, independent of the cost on the omitted window. In particular an arbitrarily growing sequence of densities confined to a fixed finite number of changes in both radial quadratures cannot meet arbitrarily many of the exact jets of window.md. A finite collection of $L$ or fewer discrete radii always has at most $L-1$ changes per real measure, so cannot meet these rows even using different radii for different sufficiently high orders in the fixed annulus. More general smooth densities with no such restriction are compatible with the statement. The estimate is not a proof of failure of the one-window approximation.
