# Searches for nonreal poles of the auxiliary graph

Exploratory floating point only. These tests looked for the upper-half-plane obstruction suggested by (F1). They address the homogeneous graph pencil. No second wall, plane primitive or physical far-field equality is inferred.

## Reproduction

The runs used Python 3.12.14, NumPy 2.3.5 and SciPy 1.17.1. The scripts import the accompanying author file oblique_probe.py from the same directory, its parent or the original sibling directory hm-20261220. Place it next to these scripts if reproducing separately. Use one BLAS and OpenMP thread. With NumPy and SciPy installed, run the following from the scripts' directory.

~~~
python upper_scan.py
python upper_box.py
python upper_depth.py
python upper_opt.py
python upper_nonradial.py
python upper_recheck.py
~~~

The output files are upper-scan.jsonl, upper-box.jsonl, upper-depth.jsonl, upper-opt.jsonl, upper-nonradial.jsonl and upper-recheck.jsonl, respectively. The scripts write these files anew. Tiny eigenvalue differences can alter the order and selection of numerical trials. The searches use the unit disk and the $J$-even cosine sector.

## Discretization

Use the three meridional patches of oblique_probe.py, polynomial degree $P$ in each patch coordinate, the first map $x=-t+(1-t)f$, $0\le r,t\le1$, and odd spherical radiation at the lower hemisphere of radius $R=1.8$. A deep positive graph can extend above this artificial lower hemisphere, since the outgoing end is at negative $x$ only. The matrix is
$$
           K-k^2M-R^2 F^\top\Lambda(k) F .
$$
Here $K$ includes the drift in its weak form, $F$ denotes the discrete spherical trace projections and $M$ the mass. With $m$ the cosine order, keep odd-reflection orders $l=m+1,m+3,\ldots<m+4P+7$.

For the initial eigenvalue search only, replace orders $l>L$ by their static logarithmic derivatives $-(l+1)/R$. For lower orders factor the spherical Hankel polynomial as in oblique.md, and let $\eta_{lj}$ be its roots divided by $R$. Then
$$
              \Lambda_l(k)=ik-\frac{l+1}{R}
                     +\frac{k}{R}\sum_{j=1}^l\frac1{k-\eta_{lj}} .
$$
The linearized variables are the trial vector $u$, $v=ku$ and $(F_l v)/(k-\eta_{lj})$. The script uses the dense matrix of this linearization, checking the computed polynomial roots for spurious upper signs. This does not control the residue conditioning, the artificial static tail or the finite basis error. The Newton rechecks evaluate **all retained** Hankel derivatives, with no static replacement for those orders. The scalar correction is $1/\operatorname{tr}(A^{-1}A')$ for the matrix $A(k)$, using centered finite differences. The optimization script instead uses dominant row and column vectors of the inverse as a near-simple-root approximation. Its step-size test is heuristic. Small corrections are no certificate.

For nonradial profiles in upper_nonradial.py use $1,\sqrt2\cos\theta,\ldots,\sqrt2\cos(M_\theta\theta)$ and $40$ angular nodes. On the first patch the three Cartesian gradient contributions in cylindrical coordinates are
$$
 -\frac{\partial_t}{1+f},\qquad
 \partial_r+\frac{(1-t) f_r}{1+f}\partial_t,\qquad
 \frac1r\left(\partial_\theta+\frac{(1-t) f_\theta}{1+f}\partial_t\right)
$$
with volume weight $r(1+f)$. The drift pairs each trial trace with $f_r\partial_r+f_\theta r^{-2}\partial_\theta$ acting on the test, in weight $r$. In the radial limit the largest absolute matrix differences against assembly as separate blocks for $K,M,F$ were $3.6\cdot10^{-15},2.8\cdot10^{-17},0$ in the script's comparison.

## Tests and failures

Write $a=1-r^2$. Profiles use $f(1)=0,\ f_r(1)=1$. Sign-change and slope filters on sampled points are only numerical screening.

* upper-scan contains 81 radial runs with $f=-a/2+h a^p$, $p=2,3,5$, $m=0,1,2$, $P=6$, $L=13$. Of computed eigenvalues with $0.01<\Re k<11$ and $\Im k>-0.35$, 32 were retained and none had positive imaginary part. The closest to the real axis was $10.7390246-0.0030126i$ at $h=0.56,p=5,m=1$. This fails immediately as evidence of a near-real pole. At the same finite degree with $L=16$ the nearest computed eigenvalue moved by more than $1.2$, and the matrix using all retained Hankel orders at the original point had smallest singular value about $0.056$. See upper-recheck.
* upper-box uses $f=-a/2+h(1-r^{2p})^2+c a^2r^2+d a^2 r^4$, with random seed 74073 and $m=0,1,2,3$. Of 200 proposals 193 passed the sampled filter. With $P=7,L=16$ and $0.05<\Re k<9.5$, the largest computed imaginary part was about $-0.12349$. The prescribed $-0.1$ threshold for a direct higher-degree eigenvalue recheck was never reached.
* upper-depth uses the same profiles with $p=5,m=1$, fixed $c,d$ and increasing heights, probing near a trial transverse cutoff $3.83$. Of 40 Newton traces only 16 ended with corrections below $10^{-8}$. Ill-conditioning warnings arose close to singular matrices. At $h=20$ the last trial imaginary parts at $P=7,10,13,16$ drifted from about $-0.014$ to $-0.061$ and the highest-degree correction was about $0.0014$. No stable limit is reported.
* upper-opt used the 18 selected upper-box seeds with $\Re k<6$, a degree-eight solve and six real controls $a^2 T_j(1-2r^2)$ for $0\le j<6$. Seventeen starting Newton runs returned traces. The omitted one failed to initialize. The largest optimized imaginary part was about $-0.13135$. Of the 51 attempted rechecks at $P=10,12,14$, 39 returned a value and all those imaginary parts were negative. Missing values mark failures.
* upper-nonradial adds $a^2\sum_{n=1}^3 c_n r^n\cos(n\theta)$ to the upper-box profiles. With seed 288315, 60 of 72 proposals passed the sampled filter. At $P=5,M_\theta=3,L=14$ in $0.1<\Re k<7.2$ the largest imaginary part was about $-0.10801$. For this trial upper-recheck with the retained Hankel terms gave last imaginary parts about $-0.10802,-0.13121,-0.13122,-0.14760$ at $(P,M_\theta)=(5,3),(6,3),(6,4),(7,4)$. The last correction at the highest degree was about $1.1\cdot10^{-8}$. The drift with polynomial degree is a reason to withhold any precise pole location.

The tested families did not yield positive evidence for an upper pole. No universal sign conclusion follows. The rigorous sector bound is in oblique-sector.md and an obstruction to inferring the full sign from finite compressions is in oblique-compression.md.
