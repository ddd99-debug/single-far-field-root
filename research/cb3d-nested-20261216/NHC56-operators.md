# NHC56-6. The two-sign edge survives independent translations and analytic differential operators

Use NHC56-4 and 5. For a limiting input $\xi$ write $x=\psi^*(\xi)$ and
\[
             f_\xi(v)=\sum_{n\ge m}\mathbf b_n^*(\xi)v^n,
       \qquad f^\#_\xi(w)=\sum_{n\ge m}
                   \frac{(2n)!}{(-k^2)^n}
                       \mathbf b_n^*(\xi)w^{-n-1}.
\]
Only the **entire positive part** is used in these formulas. The second series begins as a germ at infinity. The notation $\#$ here signifies factorial normalization, with no conjugation. Adding a polynomial in $v$ changes the second function by a Laurent polynomial in $1/w$.

Here is the extension of the independence result. Given pairwise distinct physical limiting inputs $x_j$, one cannot have
\[
                 \sum_j P_j(\partial_v) f_{\xi_j}(v)
                         =\text{a polynomial vector},             \tag{1}
\]
where the $P_j(z)$ are $2\times2$ matrices of holomorphic germs at $0$, each having determinant not identically zero. In fact it is enough that the determinant condition hold at a position exposed strictly among the other positions by a real linear functional $\ell$, with $\ell(x_j)>\min_L\ell$. In particular arbitrary finite constant translations of the arguments are allowed, independently of one another. Even a finite nontrivial linear combination of different translations at one position is allowed for scalar coefficients times the identity. For an equality of the two *full* high Laurent germs modulo bounded pole order at infinity, the same obstruction applies to their positive parts, since the negative parts remain negative under finite translations.

## 1. Continuation of the factorially normalized series

Write $B(w)=B_{\xi,m}(w)$ for the two-entry transform of NHC56-4, and $K_x=x-L$. By NHC56-2 and (2) of NHC56-5 the normalized coefficient of $f_\xi$ is exactly
\[
            d_{n-m}+\sum_{h\ge1}
              \frac{(-k^2/4)^h n!}{h!(n+h)!}d_{n+2h-m},
                       \qquad d_j=T_{\xi,m}[u^j].                 \tag{2}
\]
The normalization cancels both factorial factors since
$[(2n-1)!!]^2=(2n)!^2/[4^n(n!)^2]$. Put $\gamma=-k^2/4$ and define the entire kernel
\[
                K(s,u)=\sum_{h\ge1}
                   \frac{\gamma^h (1-s)^{h-1}u^{2h}}{h!(h-1)!}.
\]
Summing (2) with the identity
$n!/(n+h)!=\int_0^1 s^n(1-s)^{h-1}ds/(h-1)!$ gives at infinity
\[
       w^m f^\#_\xi(w)=B(w)+
             \int_0^1 s^m
                  T_{\xi,m}\!\left[\frac{K(s,u)}{w-su}\right]ds . \tag{3}
\]
Uniform convergence on a fixed neighborhood of $K_x$ justifies the integrations in the analytic functional. The right hand side is holomorphic off the star-shaped compact set $[0,1] K_x=\{su:0\le s\le1,\ u\in K_x\}$. The possible point $0$ is retained in this set.

If $\ell$ is a real linear functional and $w_0\in K_x$ has
\[
                         \ell(w_0)=\max_{K_x}\ell>0 ,
\]
then the pair $f^\#_\xi$ does not extend through $w_0$ from $\ell(w)>\ell(w_0)$. To see this, the part $s\le1-\eta$ in (3) is holomorphic near $w_0$ for every fixed $\eta>0$. For $s$ close to one replace $K(s,u)$ by $K(s,w/s)$ in the numerator, up to another term holomorphic near $w_0$, since the difference divides by $w-su$ with a removable singularity. We obtain locally on the outside
\[
 w^m f^\#_\xi(w)=B(w)+E(w)+
                  \int_{1-\eta}^1 s^{m-1}K(s,w/s)B(w/s)\,ds ,
                                                                    \tag{4}
\]
where $E$ is holomorphic across the point. Taking $\eta$ small and writing $z=w/s$ converts the last term to
\[
                \int_w^{w/(1-\eta)} K_1(w,z) B(z)\,dz
\]
with $K_1$ holomorphic on a neighborhood of this short segment and the corresponding pairs. All arguments lie away from zero. The far endpoint may be replaced by the fixed $w_1=w_0/(1-\eta)$, with only a holomorphic term from an integral strictly on the exterior. For $w$ on the exterior the paths can be replaced by straight segments there by Cauchy's theorem.

If $f^\#_\xi$ continued, this would be a regular Volterra integral equation for $B$ through $w_0$. In detail, choose a thin convex neighborhood of the segment from $w_0$ to $w_1$, crossing the support line by a sufficiently small amount to preserve holomorphy of the separated $s\le1-\eta$ terms and the far-end adjustment. On this neighborhood the proposed continued inhomogeneous term is holomorphic, using the given outside values along the rest of the segment. Iterate the integral with fixed endpoint $w_1$ along straight subsegments. On compact subsets, including their segments to $w_1$, its $n$th iterate has bound $C(C'|w-w_1|)^n/n!$. This proves holomorphic solvability and uniqueness, also identifying the solution with the given $B$ in the exterior. Thus the pair $B$ would continue as well, impossible by (5) of NHC56-4 and Section 1 of NHC56-5. This argument preserves the edge without assuming a nonzero pointwise residue.

## 2. Operators of analytic derivative type

Let $f(v)=\sum a_n v^n$ have normalized coefficients $\widehat a_n=(2n)! a_n/(-k^2)^n$ of at most geometric growth. If $P(z)=\sum p_h z^h$ is a matrix germ, the normalized coefficient of $P(\partial_v)f$ is
\[
         p_0\widehat a_n+
           \sum_{h\ge1}p_h
           \frac{\gamma^h}{(n+1/2)(n+3/2)\cdots(n+h-1/2)}
                                      \widehat a_{n+h}.            \tag{5}
\]
This follows by differentiating the monomials. The coefficients $p_h$ have at most geometric growth. The factorial denominators in (5) give absolute summability in $h$ even with an extra fixed geometric factor, uniformly after division by a sufficiently large geometric weight in $n$. Thus the entire functions, the operator series and finite compositions converge normally. Composition corresponds to multiplication of the analytic matrix series. This can also be seen by collecting total derivative order, with the intermediate denominators in (5) telescoping.

Suppose $f^\#$ is holomorphic outside a star-shaped compact set containing zero. Formula (5) implies that $(P(\partial_v)f)^\#$ is holomorphic on the same exterior. For $h\ge1$ the reciprocal product in (5) is
\[
              \frac1{(h-1)!}\int_0^1
                        s^{n-1/2}(1-s)^{h-1}\,ds .
\]
With $R_h(z)=z^h(f^\#(z)-\sum_{i<h}\widehat a_i z^{-i-1})$ the $h$th contribution to the continued function is consequently
\[
       \frac{p_h\gamma^h}{(h-1)!}
              \int_0^1 s^{-3/2}(1-s)^{h-1}R_h(w/s)\,ds .
\]
On compact exterior $w$ and $s$ near zero the tail series gives $|R_h(w/s)|\le C C_0^h s$. For the remaining $s$ the same bound with larger constants follows directly from the displayed definition of $R_h$, since the radial segments stay in the exterior on compact sets. The integrals sum normally. In particular no new exposed point can be introduced by these operators.

## 3. Isolating one position and the affine version

Assume (1) and take the distinguished index $j_0$. Write $\det P_{j_0}=z^q R(z)$ with $R(0)\ne0$. Apply the common operator $\operatorname{adj}(P_{j_0})(\partial_v)/R(\partial_v)$, meaning multiplication by the analytic reciprocal series in the operator algebra of Section 2. The distinguished term becomes $\partial_v^q f_{\xi_{j_0}}$, while all other terms retain that operator form and the polynomial stays polynomial. Take the normalized transforms. At a point $w_0=x_{j_0}-t_0$ where $t_0$ minimizes $\ell$ on $L$, all the other star-shaped supports are strictly separated by their upper $\ell$ bounds and $w_0\ne0$. Therefore $(\partial_v^q f_{\xi_{j_0}})^\#$ extends there from the outer half-plane. This implies continuation of $f^\#_{\xi_{j_0}}$ itself. Indeed inverting (5) for the single monomial $z^q$ simply multiplies the sequence by a polynomial in $n$, shifts back by $q$ indices, and restores finitely many initial coefficients. These are differentiations by $-w\partial_w-1$, multiplication by powers of $w$ or $w^{-1}$, and Laurent polynomials off zero. This contradicts Section 1.

The proof applies also to terms $P_j(\partial_v) f_{\xi_j}(\alpha_j v)$ with nonzero fixed scalars $\alpha_j$ whenever one transformed compact $\alpha_j(x_j-L)$ has a strictly positive support value strictly larger than that of every other one in some direction, and its matrix has nonzero determinant as a germ. Indeed the normalized transform is then $\alpha_j^{-1} f^\#_{\xi_j}(w/\alpha_j)$. In particular a full identity with just two such invertibly weighted terms requires equality of the convex hulls of the two transformed compacta, since each contains zero. Boundedness and nondegeneracy of $L$ imply $|\alpha_1|=|\alpha_2|$ by diameter. With equal scales this forces the same physical limiting input by translation. This also permits arbitrary separate constant shifts, since they are given by the operator $e^{\delta\partial_v}$ after rescaling.

The assertion is about exact physical limiting high germs. It does not turn a point equality along a single graph or exponentially close positions at a moving unbounded scale into an operator identity at a fixed pair of inputs.
