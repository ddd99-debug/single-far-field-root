# R014 R005 — reconstruction of the actual-RHS dual cost

**CHECKPOINT.** C003's stated cost lemma checks for the SAME actual
2/6 operator and original coefficient-one plane. With normalized angular
measure, every full real L² solution of the two-field Newton equation
has even inner-control norm greater than 2272. The physical bound is
2272/k. This excludes the specified controlled local Newton correction,
not arbitrary-size solutions or nonlinear counterpairs.

The conclusion below is a participating nonauthor reconstruction of
C003, not two-fresh terminal acceptance. No mathematical repair was
needed. Supplemental derivations and machine record checks in this
packet are R participating work and do not become independently accepted
new results. No C004 coercivity claim is assumed or proved here.

FIRST_REPORT_005 was frozen at 2026-10-20T17:10:50.8628314Z, SHA-256
`518c60abe64776ff795033bf020f8ae26d008b3fde74659b4462bf219cc9f831`,
before reproduction or a repair contribution. The original hard end
remains 2026-10-20T21:03:52Z. RH_MODE=RETHLAS_ONLY; backend UNKNOWN.

## 1. Exact object and evidence boundary

The carrying input is `input/inbox/C_003/PERSONAL_CONSTRUCTION_003.md`,
SHA-256
`3d436ba910c1114545bb7ac20cc9999f77252df887ae67449bb33b73fcffc5a4`.
The remaining carrying inputs are:

| File in input/inbox/C_003 | SHA-256 |
|---|---|
| interval_certificate_003.cjs | 197f48dbfd0a7a5268769da8f7581f5210bd721863878c3f8e76651361fe68e8 |
| dual_exact_003.json | 7ac9bde7cc2b3dbc7d36865e1024590d73daf86002867d3589b2d7f7dfefbafc |
| interval_certificate_003.json | ed73877a0a1b8bd67c389b38bc4c5b27dec36bb1fcfc5d9e481cad0d028cb8de |

The complete mathematical body and complete certificate source were
read. The vector has 92 specified integers, ending at index 91, divided
by 10^10 in the orthonormal cosine basis. It is an exact definition.
The finite least-squares calculations, sampled winding and discovery
code are not mathematical premises of the cost bound.

The author execution/failure record, result, state delta, read ledger
and frozen manifest were also read in full. A first display of the large
certificate was truncated; all certificate records were subsequently
parsed and checked. No unseen digits are described as manually read.
Input and output hashes establish versions, not the mathematical
validity of the tail estimates proved below.

This proof does not use R004's symbol index, R004's new endpoint
algorithm, a coercivity estimate, finite-fiber uniqueness, a historical
3D inverse, or an unreceived C004/MAIN004/P004 result.

## 2. Physical normalization, actual normals and outgoing constants

Fix the original k>0 and d. For a rotation O with Oe1=d, set
y=k O^T x. The original illumination becomes exactly e^(iy1), with
no amplitude or translation phase change. The dimensionless radii
2 and 6 correspond to physical radii 2/k and 6/k.

For a dimensionless disk of radius R, with H_n=J_n+iY_n,

\[
 U_R(r,\theta)=\sum_{n\in\mathbb Z}i^n
   \left[J_n(r)-J_n(R)\frac{H_n(r)}{H_n(R)}\right]e^{in\theta}.
 \tag{2.1}
\]

The incident coefficients i^n are the full expansion of e^(ir cos theta).
The second term is outgoing and cancels the entire boundary trace.
Using \(J_nY'_n-J'_nY_n=2/(\pi R)\),

\[
 q_{R,n}=i^n\left[J'_n(R)-J_n(R)\frac{H'_n(R)}{H_n(R)}\right]
        =-\frac{2i\,i^n}{\pi R H_n(R)}.                     \tag{2.2}
\]

The sign is negative because \(J'_nH_n-J_nH'_n=-2i/(\pi R)\).
No positive real H_n denominator vanishes: simultaneous real J_n,Y_n
zeros contradict their Wronskian. These q's are actual disk normals,
not free complex densities.

Set

\[
 e_n=\frac{H_n(6)}{H_n(2)},\quad
 T_n=i^n[J_n(6)-e_nJ_n(2)],\quad
 (Ev)_n=e_nv_n,\quad m_n=3^{|n|}e_n.                       \tag{2.3}
\]

For smooth real normal speeds h,g at these circles, the Eulerian
variations have boundary values -hq2 and -gq6. The outer trace-to-far-field
map has multiplier

\[
 (\mathcal Bv)_n=-\frac{4i(-i)^n}{H_n(6)}v_n.              \tag{2.4}
\]

This follows from the Hankel asymptotic
\(\sqrt{2/(\pi r)}e^{i(r-n\pi/2-\pi/4)}\) and the original factor
\(e^{i\pi/4}e^{ir}/\sqrt{8\pi r}\). Thus \(\mathcal B\) is injective,
\(F_2-F_6=\mathcal BT\), and the full Newton equation is exactly

\[
 E(hq_2)-gq_6=T.                                         \tag{2.5}
\]

Every integer mode is retained. This is the TWO actual-field far-field
equation. For \(b=\partial_rU_2|_{r=6}\), one has
\(q_6=b-\Lambda T\), not q6=b. Hence the earlier off-root conversion
term \(\mathcal B(g\Lambda T)\) has not been discarded. The later
nonconstant-graph tangential term is also not erased by a circle
calculation.

No annular Dirichlet inverse occurs; possible annular resonances are
retained rather than removed by a determinant division. The represented
singularities are inside the original materials, and each actual
Eulerian response is homogeneous and outgoing in its own exterior.
There is no additional physical incident field.

The physical normal is k times (2.2), while a physical normal displacement
is h/k or g/k. Consequently the dimensionless products hq2 and gq6
are the same physical boundary variations. The norm in this report is
always L²(dtheta/(2pi)), not unnormalized arclength measure. Therefore
\(\|h_{\rm physical}\|_2=\|h\|_2/k\).

## 3. Full-function imaginary part and all real Fourier modes

Let \(P_n=3^{-|n|}\). Taking the imaginary part of the full function
after multiplying (2.5) by \(\overline{q_6}\) gives the necessary equation

\[
 \mathcal L h=f,\qquad
 \mathcal L=P^{-1}\Im[M_{\overline{q_6}}E M_{q_2}],\qquad
 f=P^{-1}\Im(\overline{q_6}T).                             \tag{3.1}
\]

It is necessary even at zeros of q6, because g is real and
\(\overline{q_6}gq_6\) is real. No division is used in the cost proof.
Conversely, a solution of (3.1) would not by itself reconstruct a real
smooth g at q6 zeros: the complex equality in (2.5) and full smooth
divisibility remain extra obligations.

To verify the subtle Fourier step, put

\[
 B_{nj}=\sum_{\ell\in\mathbb Z}
    \overline{q_{6,n-\ell}}\,e_\ell q_{2,\ell-j}.
\]

The actual coefficients satisfy \(q_{R,-n}=q_{R,n}\),
\(T_{-n}=T_n\), \(e_{-n}=e_n\). These identities follow from
H_-n=(-1)^n H_n and i^-n=(-1)^n i^n. They imply
\(B_{-n,-j}=B_{nj}\), not that B_nj is real.

For real h, \(h_{-j}=\overline{h_j}\). Therefore

\[
 \begin{aligned}
 [\Im(Bh)]_n
 &=\frac12i^{-1}\left[\sum_jB_{nj}h_j
                    -\overline{\sum_jB_{-n,j}h_j}\right]\\
 &=\sum_j\frac{B_{nj}-\overline{B_{-n,-j}}}{2i}h_j
 =\sum_j\Im(B_{nj})h_j .
 \end{aligned}                                           \tag{3.2}
\]

Consequently

\[
 L_{nj}=3^{|n|}\Im\sum_\ell
     \overline{q_{6,n-\ell}}e_\ell q_{2,\ell-j},\qquad
 (\mathcal Lh)_n=\sum_jL_{nj}h_j.                          \tag{3.3}
\]

The matrix entries are real and \(L_{-n,-j}=L_{nj}\).
Equation (3.2) is why the displayed imaginary part is legitimate;
taking the imaginary part of each coefficient of Bh without the
negative-index conjugation would be wrong.

A concrete sine check makes the distinction visible. If h=sin(jtheta),
then h_j=-i/2 and h_-j=i/2, so

\[
 (\mathcal Lh)_n=-\frac i2(L_{nj}-L_{n,-j}).               \tag{3.4}
\]

Its positive Fourier coefficients are generally imaginary, exactly as
a real odd output requires. A calculation keeping only real positive
Fourier coefficients would miss this whole sector.

Reflection commutes with \(\mathcal L\), and f is even. Thus for
h=h_even+h_odd, a full real solution gives

\[
 \mathcal L h_{\rm even}=f,\qquad
 \mathcal L h_{\rm odd}=0,\qquad
 \|h\|_2^2=\|h_{\rm even}\|_2^2+\|h_{\rm odd}\|_2^2.        \tag{3.5}
\]

The even test is therefore a necessary test for unrestricted real
controls. No symmetry assumption has been imposed on a hypothetical
solution.

## 4. Bounded desmoothing and weighted Schur estimates

For \(W_s(v)=\sum_n s^{|n|}|v_n|\), suppose
\(\sup_n|m_n|\le M\). Section 8 verifies M=12 for these exact sources.
Since \(|n|-|\ell|\le|n-\ell|\), (3.3) gives

\[
 |L_{nj}|\le M\sum_\ell
       3^{|n-\ell|}|q_{6,n-\ell}|\,|q_{2,\ell-j}|.        \tag{4.1}
\]

Summing over j first and then over ell bounds every row sum by
M W3(q6) W1(q2); summing over n first bounds every column sum by the
same quantity. Schur's inequality proves a bounded operator on the
full two-sided \(\ell^2\), preserving the real-function subspace.
The identity, first established on trigonometric polynomials, extends
by density. P^-1 alone has not been asserted bounded.

More generally,
\(s^{|n-j|}\le s^{|n-\ell|}s^{|\ell-j|}\). Hence both weighted sums obey

\[
 \sup_n\sum_j s^{|n-j|}|L_{nj}|,\quad
 \sup_j\sum_n s^{|n-j|}|L_{nj}|
       \le M W_{3s}(q_6)W_s(q_2).                        \tag{4.2}
\]

These estimates pay the desmoothing and output-tail costs. They make
the additional exponential weight 3 explicit; they are not an inverse
estimate or a nonlinear statement at unchanged analytic width.

For general L² controls, (2.5) is a well-defined extended necessary
linear equation: multiplication by the smooth actual q's and the
outgoing transfer are bounded. The analytic weighted structure above
justifies (3.1) for that equation. No differentiability of obstacle
geometry in an L² shape chart is claimed. Smooth physical controls
form a subset of the extended equation's controls.

## 5. Exact dual definition, normalization and adjoint signs

The orthonormal real even basis for normalized angular measure is

\[
 1,\sqrt2\cos\theta,\sqrt2\cos2\theta,\ldots .
\]

Let m0,...,m91 be exactly the integers in `dual_exact_003.json`, and
define w_n=m_n/10^10 as COSINE coefficients. Its two-sided Fourier
coefficients are

\[
 \widehat w_0=w_0,\qquad
 \widehat w_{\pm n}=w_n/\sqrt2\quad(1\le n\le91).          \tag{5.1}
\]

Thus
\(\|w\|_2^2=\sum_{n=0}^{91}w_n^2\), whereas
\(\|\widehat w\|_{\ell^1}=|w_0|+\sqrt2\sum_{n=1}^{91}|w_n|\).
The exported exact squared norm is

\[
 \frac{99999999997924678049}{10^{20}}
     =0.99999999997924678049<1.                           \tag{5.2}
\]

The basis conversion matters. In orthonormal cosine coordinates,
the matrix entries for n,j>0 are L_nj+L_n,-j; the first row is
sqrt2 L_0j, the first column sqrt2 L_n0, and the corner L_00.
The RHS coordinates are f0,sqrt2 f1,... . These are precisely the
normalizations stated in C003.

The matrix in (3.3) is real, so its complex Hilbert adjoint is its
transpose. It preserves the real-function subspace and reflection.
For this real even w, define

\[
 v^0_\ell=\sum_{n=-91}^{91}
   \widehat w_n\,3^{|n|-|\ell|}
                  \overline{q_{6,n-\ell}},\quad
 v_\ell=m_\ell v^0_\ell,\quad
 t_\ell=3^{|\ell|}T_\ell.                                 \tag{5.3}
\]

Substituting (3.3), with real \(\widehat w_n\), gives

\[
 (\mathcal L^*w)_j
     =\sum_nL_{nj}\widehat w_n
     =\Im\sum_\ell v_\ell q_{2,\ell-j},                   \tag{5.4}
\]
\[
 \langle w,f\rangle
     =\sum_n\widehat w_n f_n
     =\Im\sum_\ell v^0_\ell t_\ell.                       \tag{5.5}
\]

There is no conjugate on m_l or q2 in (5.4). Such a conjugate would
be a wrong adjoint of the real matrix derived after projection.
Equivalently, the imaginary part in (3.3) is already a real scalar;
its transpose is what is adjointed. The minus sign that can arise
when adjointing a complex imaginary-part expression directly has
already been accounted for in (3.2).

All sequences in (5.3) and the output (5.4) are even. Pairing the
positive and negative ell terms gives exactly the code:

\[
 v^0_\ell=\widehat w_0\,3^{-\ell}\overline{q_{6,\ell}}
 +\sum_{n=1}^{91}\widehat w_n\,3^{n-\ell}
   [\overline{q_{6,n-\ell}}+\overline{q_{6,n+\ell}}]
 \quad(\ell\ge0),
\]
\[
 \langle w,f\rangle_{\le160}
   =\Im(v^0_0t_0)+2\sum_{\ell=1}^{160}\Im(v^0_\ell t_\ell),
\]
\[
 d_j:=\Im\left[v_0q_{2,j}
       +\sum_{\ell=1}^{160}v_\ell
                (q_{2,\ell-j}+q_{2,\ell+j})\right].
 \tag{5.6}
\]

The computed squared norm is \(d_0^2+2\sum_{j=1}^{160}d_j^2\).
This is the full Fourier normalization, equivalent to the
orthonormal cosine norm. The interval sqrt2 in (5.1) encloses the
algebraic Fourier coefficients even though the cosine coefficients
are exact rationals.

## 6. Both adjoint omissions are paid on the infinite space

The certificate cuts the inner ell sum at L=160 and adjoint output
at J=160. These are two different omissions.

### 6.1 Omitted inner sum

For |ell|>160 and |n|<=91,
\(|n-\ell|\ge70\) and
\(3^{|n|-|\ell|}\le3^{|n-\ell|}\). Therefore

\[
 \sum_{|\ell|>160}|v^0_\ell|
 \le\|\widehat w\|_{\ell^1}
       \sum_{|r|\ge70}3^{|r|}|q_{6,r}|
 =:V_{\rm tail}.                                        \tag{6.1}
\]

This is the script's qTail(6,3,160-91+1), not a tail starting at 69
or at 71. qTail already includes both signs. Its certified upper
bound is below 2.398e-31.

The omitted adjoint sequence is
\(R_j=\Im\sum_{|\ell|>160}m_\ell v^0_\ell q_{2,\ell-j}\).
Young's convolution bound, followed by \(\|q_2\|_2\le W_1(q_2)\), yields

\[
 \|R\|_{\ell^2}\le12V_{\rm tail}W_1(q_2)
                <1.201\times10^{-29}.                   \tag{6.2}
\]

This bounds the ENTIRE omitted sequence. There is no missing factor
sqrt321 from separately bounding 321 output coefficients.
For the pairing omission, section 9 proves
\(\sup_\ell|t_\ell|<10^9\), giving

\[
 |\langle w,f\rangle-\langle w,f\rangle_{\le160}|
       \le10^9 V_{\rm tail}.                            \tag{6.3}
\]

### 6.2 Infinite output tail

Apply (4.2) with s=2. In the block of \(\mathcal L^*\) from
|n|<=91 to |j|>160, the displacement satisfies |n-j|>69.
Every entry is bounded by 2^-69 times its 2-weighted entry.
Both restricted row and column sums are at most
12 W6(q6) W2(q2) 2^-69. Schur therefore gives

\[
 \|1_{\{|j|>160\}}\mathcal L^*w\|_2
 \le12W_6(q_6)W_2(q_2)2^{-69}\|w\|_2
 <1.900\times10^{-10}.                                  \tag{6.4}
\]

Using 2^-69 instead of the possible sharper 2^-70 is conservative.
No square-root loss or additional factor two is missing: this is the
full two-sided matrix norm, with Parseval already normalized.

Finally,

\[
 \|\mathcal L^*w\|_2
 \le\left(d_0^2+2\sum_{j=1}^{160}d_j^2\right)^{1/2}
       +12V_{\rm tail}W_1(q_2)
       +12W_6(q_6)W_2(q_2)2^{-69}\|w\|_2.                \tag{6.5}
\]

The last term bounds the output tail of the TRUE operator, not of a
truncated approximation. The triangle inequality used in (6.5) is
loose but valid, even though the low and high sectors are orthogonal.

## 7. Constants and the full integer Bessel series

The explicit integer identities are, with x=z/2 and harmonic numbers
H_j (distinct here from the Hankel notation),

\[
 J_n(z)=\sum_{j\ge0}\frac{(-1)^jx^{n+2j}}{j!(n+j)!},
\]
\[
 \pi Y_n(z)=2\log x\,J_n(z)
 -\sum_{j=0}^{n-1}\frac{(n-j-1)!}{j!}x^{2j-n}
 -\sum_{j\ge0}
   \frac{(-1)^j[H_j+H_{n+j}-2\gamma]x^{n+2j}}{j!(n+j)!}.
 \tag{7.1}
\]

The finite sum is empty at n=0. These are the same supplied full
series as in the preceding source audit. They follow from the defining
series for J_nu and the integer limit of
\((\cos(\pi\nu)J_\nu-J_{-\nu})/\sin(\pi\nu)\):
reciprocal-gamma zeros give the negative finite sum, and the order
derivative gives \(\psi(j+1)=H_j-\gamma\) and the logarithm.
Factorial convergence justifies the termwise limit on compact positive
z intervals. No asymptotic replacement is used for retained modes.

### 7.1 Pi and logarithms

The 160-term alternating expansions for arctan(1/5) and arctan(1/239)
have next-term absolute errors as used by the code. Widening on both
sides, rather than only the alternating side, is conservative.
Machin's angle identity yields pi=16 atan(1/5)-4 atan(1/239), with
the angle range fixing the branch.

For q=2 or 3,

\[
 \log\frac{q+1}{q-1}
   =2\sum_{j=0}^{159}\frac{q^{-(2j+1)}}{2j+1}+R,\quad
 0<R\le
 \frac{2q^2}{321(q^2-1)q^{321}}.                         \tag{7.2}
\]

This is the script's positive geometric remainder; q=3 gives log2
and q=2 gives log3.

### 7.2 Euler–Maclaurin gamma enclosure

For f(x)=1/x, Euler–Maclaurin on [N,M] gives

\[
 H_M-H_N=\log(M/N)+\frac{M^{-1}-N^{-1}}2
 +\sum_{j=1}^6\frac{B_{2j}}{2j}
                       (N^{-2j}-M^{-2j})+R_{N,M}.
\]

The periodic-Bernoulli remainder satisfies

\[
 |R_{N,M}|
 \le\frac{\sup_{[0,1]}|B_{12}(t)|}{12!}
            \int_N^M|f^{(12)}(x)|\,dx
 \le\frac{|B_{12}|}{12N^{12}}.                           \tag{7.3}
\]

Indeed f^(12)=12! x^-13. Repeated integration by parts of the
periodic Bernoulli polynomial gives its absolutely convergent Fourier
series, with coefficients of one common sign at t=0. Hence the
triangle inequality gives sup|B_12(t)|<=|B_12|. This establishes the
constant in (7.3), not just an unspecified Euler–Maclaurin remainder.

Taking M to infinity yields

\[
 \gamma=H_N-\log N-\frac1{2N}
          +\sum_{j=1}^6\frac{B_{2j}}{2jN^{2j}}+R_N,\quad
 |R_N|\le\frac{691}{32760N^{12}}.                         \tag{7.4}
\]

The signs of all six Bernoulli values in the code are correct:
1/6,-1/30,1/42,-1/30,5/66,-691/2730.
Here N=1024 and logN=10 log2 exactly. Including B12 and still using
the B12-sized remainder is conservative, not an off-by-one error.
Finite harmonic-number interval additions and the log2 enclosure are
propagated before the final widening. The displayed gamma interval
has width about 3.174e-38, which is much larger than its lattice
rounding allowance and valid by (7.4).

### 7.3 Retained J_n, Y0, Y1 and their omitted series

The code sums j=0,...,100. The first omitted J term has j=101;
all following absolute ratios are at most
\(\eta=x^2/[102(n+102)]<1\). The code's
tnext/(1-eta) encloses the full J tail.

For Y0,Y1 only, the factor
\(|H_j+H_{n+j}-2\gamma|\le n+2j+2\).
At omitted j=101+t it is bounded by
\(2(n+101)+2+2t\). Thus the code's harmonic-series tail is bounded by

\[
 |t_{\rm next}|
 \left[\frac{2(n+101)+2}{1-\eta}
                       +\frac{2\eta}{(1-\eta)^2}\right].
 \tag{7.5}
\]

The replacement of n by 2n in this coefficient is an overestimate
for n=0,1. Y1's negative finite sum is 1/x=2/z; Y0's is zero.
The log*J product uses the already enclosed full J, so its J tail
has not been forgotten.

## 8. Normalized recurrence and global Hankel bounds

For n>=1 set

\[
 \widetilde H_n(z)=\frac{\pi x^n}{(n-1)!}H_n(z),\qquad
 S_n(u)=\sum_{j=0}^{n-1}
  \frac{(n-j-1)!}{(n-1)!}\frac{u^j}{j!},\quad u=x^2.
 \tag{8.1}
\]

The finite imaginary part of \(\widetilde H_n\) is -S_n.
For adjacent terms with 0<=j<=n-2 the ratio is
\(u/[(j+1)(n-j-1)]\le9/(n-1)\), because the denominator is at least
n-1. At n>=20 this is at most 9/19. Therefore

\[
 1\le S_n(u)\le(1-9/19)^{-1}=19/10.                       \tag{8.2}
\]

For \(D_n=9^n/[n!(n-1)!]\), the remaining regular terms in (7.1)
are controlled without discarding any order. Use
\(n!/(n+j)!\le(n+1)^{-j}\) and
\(\lambda=9/(n+1)\le3/7\). Their absolute sum and first j-moment
are at most e^lambda and lambda e^lambda. Since e^lambda<2,
0<gamma<1 and log3<2, the regular imaginary contribution is bounded by

\[
 D_n(n+6+2\lambda)e^\lambda
       <2(n+8)D_n.                                      \tag{8.3}
\]

The real contribution is at most \(\pi D_ne^\lambda<8D_n\),
also below 2(n+8)D_n. The ratio of the latter bound at n+1 and n is
\(9(n+9)/[(n+8)n(n+1)]<1\). Its n=20 value is exactly bounded by
the certificate below 2.301e-15, hence below 10^-12.

Consequently at both z=2 and z=6, for every n>=20,

\[
 |\widetilde H_n(2)|>1-10^{-12},\qquad
 |\widetilde H_n(6)|<19/10+2\cdot10^{-12},
\]
\[
 |m_n|<2,\qquad
 |q_{z,n}|\le\frac4z\,\frac{(z/2)^n}{(n-1)!}.             \tag{8.4}
\]

For n<20 the interval computation gives
max|m_n|²<117.978<144. Therefore \(\sup_n|m_n|<12\)
over ALL positive and negative modes. This is the M used in every
Schur and omitted-sum estimate.

The exact recurrence \(H_{n+1}=(2n/z)H_n-H_{n-1}\) becomes

\[
 \widetilde H_{n+1}
   =\widetilde H_n-\frac{z^2}{4n(n-1)}\widetilde H_{n-1}
   \quad(n\ge2).                                        \tag{8.5}
\]

The code uses it for the imaginary part, with Y2=(2/z)Y1-Y0
initialized from the enclosed Y0,Y1. Its indexing at output order n
is therefore z²/[4(n-1)(n-2)], as implemented. The real part is
computed separately from the convergent J_n series. At n=0 the
stored hs[0] is the unscaled H0; at n>=1 it is \(\widetilde H_n\).
The code treats q0 separately, so this convention does not contaminate
the monopole constants.

Writing factors[n]=x^n/(n-1)! gives, for n>=1,

\[
 q_{z,n}=-\frac{2i\,i^n}{z}
                \frac{x^n}{(n-1)!\,\widetilde H_n(z)},\qquad
 m_n=\widetilde H_n(6)/\widetilde H_n(2).                 \tag{8.6}
\]

These reproduce (2.2) and (2.3); there is no missing pi. At n=0 the
code instead divides -2i/(pi z) by H0. The recurrence is exact:
interval propagation, even if it enlarges an enclosure, cannot replace
it by an unjustified high-order approximation.

The source arrays through order 320 cover all accessed indices:
v^0 uses q6 through 91+160=251, the finite adjoint uses q2 through
160+160=320, and the finite RHS uses q6 through 80+160=240.
All indices beyond those finite accesses are covered analytically,
not read from nonexistent array entries or set to zero.

For a source tail beginning at n0>=20, with x_s=zs/2<n0,
the successive majorant ratio is at most x_s/n0. Thus

\[
 \sum_{|n|\ge n_0}s^{|n|}|q_{z,n}|
 \le\frac8z\,\frac{x_s^{n_0}}{(n_0-1)!}
                       \frac1{1-x_s/n_0}.              \tag{8.7}
\]

The factor 8/z includes both signs. All instances of qTail use
integer s=1,2,3,6 and valid first indices 70 or 81. Finite sums
through 80 use the larger norm |Re q|+|Im q|, then add (8.7).
The verified upper bounds are

\[
 W_1(q_2)<4.174,\quad W_2(q_2)<20.201,\quad
 W_3(q_6)<15833,\quad W_6(q_6)<462628332.                  \tag{8.8}
\]

## 9. The actual RHS and BOTH of its tails

The retained code sequence is precisely

\[
 t_n=3^{|n|}T_n
    =i^n[3^{|n|}J_n(6)-m_nJ_n(2)].                      \tag{9.1}
\]

This retains the actual incident coefficients and the actual inner
disk scattering response. It is not a freely selected analytic target.

From the defining series,
\(|J_n(z)|\le(z/2)^n e^{z^2/[4(n+1)]}/n!\). With M=12 and e<3,

\[
 |t_n|\le 3^9\frac{9^{|n|}}{|n|!}
                     +\frac{36}{|n|!}.                 \tag{9.2}
\]

For the whole two-sided sequence, double the nonnegative sums:

\[
 W_1(t)<2\cdot3^{18}+216=774841194<10^9,
\]
\[
 W_2(t)<2\cdot3^{27}+648.                               \tag{9.3}
\]

This proves the sup|t_l| bound used in (6.3), rather than inferring it
from finitely many samples.

For even data the exact f coefficients satisfy

\[
 f_n=\Im\sum_{\ell\in\mathbb Z}
     3^{|n|-|\ell|}\overline{q_{6,n-\ell}}t_\ell.          \tag{9.4}
\]

For 0<=n<=80 the code pairs the ±ell terms through 160:
the ell=0 term is \(3^n\overline{q_{6,n}}t_0\), and the ell>0 term is
\(3^{n-\ell}[\overline{q_{6,n-\ell}}+
\overline{q_{6,n+\ell}}]t_\ell\). This matches (9.4) exactly.

The first omitted inner index is 161. From (9.2), the complete
two-sided omitted t mass is at most

\[
 2\left[
 \frac{3^9 9^{161}}{161!}\frac1{1-9/162}
  +\frac{36}{161!}\frac1{1-1/162}\right].                 \tag{9.5}
\]

The use of 162 in the ratios is correct for a tail of x^n/n!.
The conjugated-multiplication matrix
\(3^{|n|-|\ell|}\overline{q_{6,n-\ell}}\) has row/column sums
bounded by W3(q6). Therefore the entire omitted-inner-sum error
in f has L² norm at most W3(q6) times (9.5). The certificate's
small fixed-point upper bound remains positive even when its lower
endpoint is zero; it has not declared that tail identically zero.

Separately, the weighted convolution inequality gives

\[
 W_2(f)\le W_6(q_6)W_2(t).
\]

For |n|>80, using the conservative exponent 80,

\[
 \|1_{\{|n|>80\}}f\|_2
 \le2^{-80}W_6(q_6)(2\cdot3^{27}+648).                   \tag{9.6}
\]

This is about 0.0058363, not zero. The finite squared norm is
f0²+2 sum_{n=1}^{80} f_n². Adding its upper square root, the
inner-sum error and (9.6) gives the reported bound
\(\|f\|_2<771.736<800\). Both omissions are distinct and paid.

## 10. Signed fixed-point arithmetic and implementation audit

The scale is S=10^80. An interval [l,u] means [l/S,u/S].
The carrying program uses BigInt integer operations for all endpoints.
Its remaining Number operations are small integer indexing, array
lengths, exponents modulo four, and binary bit-length bookkeeping;
their values are exactly representable and never approximate a
mathematical real bound.

* `floorDiv(a,b)` first makes b positive. JavaScript BigInt division
  truncates toward zero; when a<0 and the remainder is nonzero the
  code subtracts one. Thus it is the true floor for both signs.
  `ceilDiv(a,b)=-floorDiv(-a,b)` is the true ceiling.
* Rational construction encloses a/b by floor(aS/b),ceil(aS/b).
  Addition and subtraction use exact lattice endpoints.
* Multiplication takes min/max of all four integer products, then
  divides outward by S. Division excludes intervals containing zero
  and takes all four endpoint quotients xS/y with signed floor/ceiling.
  Negative denominators are handled by floorDiv's sign normalization.
* Squaring treats positive, negative, and zero-straddling intervals
  separately. The zero-straddling lower endpoint is zero.
  Complex division uses the sum of these squared real/imaginary
  intervals, not a potentially signed product mistaken for a square.
* `isqrt` starts with a power of two above the square root and applies
  the descending integer Newton iteration. It stops at the floor
  square root. Consequently sqrtI uses floor(sqrt(lS)) and
  floor(sqrt(uS))+1, which encloses both endpoints even when the upper
  square root is an integer. Every sqrtI input here is nonnegative.
* Point intervals formed from absUpper or cab represent already
  computed upper bounds. Their displayed lower endpoints are not
  lower bounds for an exact source norm or tail. The JSON explicitly
  states this distinction; (6.5) and (9.6) use their upper endpoints.

All initial rational inputs have valid ordered endpoints, and the
listed operations preserve enclosure. Divisions in the executed
source did not encounter a zero-containing denominator. Finite
rounding errors are accumulated in the intervals at every operation,
not covered by an unexplained final tolerance.

The full 80 decimal digits are exported by `dec`, with sign handled
before padding. The current code's formatting agrees with the integer
predicates. The author's earlier display-formatting and binary64
discovery defects are preserved as failure history and do not enter
this certificate.

No floating-point Hankel function, library special function,
floating-angle winding, QR condition number, or guessed eigenvector
is used as a carrying assumption. Trust is limited to the stated
exact integer arithmetic semantics and the supplied executable,
plus the analytic tail proof reconstructed above. This is not a
formal machine-checked proof or a native verifier receipt.

## 11. Exact numerical predicates and independent reproduction

After the first-report freeze, R copied the original certificate
source and exact vector byte-for-byte to `results/R014_R/reproduction_005/`.
No ROOT/DEST adaptation or mathematical edit was necessary:
the script reads and writes beside itself. It ran with the already
available Node executable and exit code zero.

The complete output is byte-identical to the supplied certificate:
SHA-256
`ed73877a0a1b8bd67c389b38bc4c5b27dec36bb1fcfc5d9e481cad0d028cb8de`.
REPRODUCTION_BINDING_005 and REPRODUCTION_RUN_005 record the exact
source/vector hashes, runtime path and return. The raw stdout is saved.
The run wrote only in the new 005 output area.

The mathematical uses of the exported intervals are:

| Quantity | Checked bound, with complete tails where applicable |
|---|---|
| Exact dual squared norm | 0.99999999997924678049 < 1 |
| Full pairing | < −71; enclosed near −71.8186828951446421 |
| Finite adjoint squared norm | enclosed near 0.000924598766050109 |
| Omitted-inner-sum adjoint norm | < 1.201e−29 |
| Infinite adjoint output norm | < 1.900e−10 |
| Total adjoint norm upper bound | < 0.030407216 < 1/32 |
| Full actual RHS norm upper bound | < 771.736 < 800 |
| Actual Re T0 | > 0.23 |

The reported interval for “totalAdjNorm” encloses the positive upper-
bound expression (6.5), not the unknown exact norm from both sides.
The same caution applies to fNormUpperEnclosure. The upper endpoints
are sufficient for the claimed inequalities.

The artifact check additionally parses all 161 adjoint intervals,
recomputes the exact interval range of d0²+2 sum d_j² from their
decimal endpoints, checks that the reported finite norm enclosure
contains that range, checks the exact vector norm, and evaluates the
strict rational inequalities against 1, -71, 1/32 and 800.
These finite record checks support the reconstruction; they are not
a replacement for sections 6–10's all-mode proof.

The test vector is demonstrably not an exact adjoint kernel vector.
For example, its truncated zero-output coefficient has upper endpoint
less than −2.47e−10, while the whole omitted-inner-sum norm is
less than 1.201e−29. The full zero coefficient therefore remains
negative. No claimed exact kernel is hidden behind the small norm.

## 12. All-L² consequence and the exact geometric limit

Let a real L² pair h,g satisfy the full equation (2.5). Sections 3–4
give \(\mathcal Lh=f\) on the complete real L² space. Since w is even,
\(\mathcal L^*w\) is even, and

\[
 \begin{aligned}
 71
 &<|\langle w,f\rangle|
   =|\langle\mathcal L^*w,h_{\rm even}\rangle|\\
 &\le\|\mathcal L^*w\|_2\|h_{\rm even}\|_2
   <\frac{\|h_{\rm even}\|_2}{32}.
 \end{aligned}
\]

Thus

\[
 \boxed{\ \|h_{\rm even}\|_2>2272,\qquad \|h\|_2>2272.\ }  \tag{12.1}
\]

The strict final inequality is legitimate: the nonzero pairing already
forces h_even to be nonzero. No finite-dimensional restriction on h or g
has been used. The normal-zero constraints cannot weaken this necessary
cost bound because it was derived without dividing by q6.

For any real h with \(\|h\|_2\le1\), the same dual estimate and
\(\|w\|_2<1\) imply

\[
 \|f-\mathcal Lh\|_2>71-\frac1{32}.                       \tag{12.2}
\]

This is an all-mode lower bound in the DESMOOTHED PHASE norm. It is
not an unweighted trace or far-field residual bound. In particular
one cannot remove P^-1 from it without a separate estimate.

For smooth radial displacements with
\(\|h\|_\infty,\|g\|_\infty\le1\), the endpoint radii lie in
[1,3] and [5,7], so they remain positive and have radial separation
at least 2. Positive smooth radial functions define embedded Jordan
curves. This sup-norm neighborhood alone does not supply a uniform
curvature/reach bound or an analytic-width estimate, but the necessary
linear correction is already excluded by (12.1), even if the bound
on g is dropped entirely.

In original coordinates the bound is 2272/k and the excluded inner
sup-displacement radius is 1/k. The original base pair is not a root:
Re T0>0.23 and injectivity of \(\mathcal B\) imply different complete
far fields.

There is no conclusion that every displacement larger than 2272 is
geometrically illegal. A large positive excursion, an enlarged outer
material, a different path or a nonlinear method is not ruled out.
A damped Newton direction would leave a linear residual; whether
a different nonlinear continuation succeeds is unpaid. Failure to
solve the full Newton equation in this neighborhood is not a proof
of absence of nonlinear roots there, without additional remainder
control.

## 13. Keep/drop decisions, relation to R004, and first open arrow

| Claim or inference | Decision |
|---|---|
| Same actual original-plane q2,q6,T and physical units | KEEP |
| Full-function imaginary projection and cosine/sine separation | KEEP, by (3.2)–(3.5) |
| Bounded full desmoothed operator and adjoint | KEEP, by weighted Schur |
| Exact rational dual definition | KEEP; discovery is not a premise |
| Pairing <-71 and adjoint norm <1/32 | KEEP, with both infinite omissions paid |
| Actual RHS norm <800 | KEEP, with both its tails paid |
| Every real L² solution has even inner norm >2272 | KEEP |
| Controlled full Newton correction with inner sup norm <=1 | EXCLUDED at this specified seed |
| w is an exact adjoint null vector | DROP; its zero Fourier output remains nonzero |
| Particular f is outside the unrestricted range | UNPROVED |
| The global coercivity inequality in C003 (3.22) | UNPROVED HERE; C004 is a separate task |
| General nonlinear no-go or original U/B/N | NOT OBTAINED |

R004 establishes a different fact: the same operator has real Fredholm
index -12, so no right inverse onto arbitrary data exists. C003 now
adds a nontrivial pairing with the SAME actual f and a quantified
necessary cost for solving it. This is a genuine actual-rhs calculation,
not a restatement of index or compactness. Neither result implies
that f is outside the range.

For precision, C003's proposed sufficient upgrade
\(\|h\|_2\le2\|\mathcal Lh\|_2\) for every real even h would,
together with \(\|f\|_2<800\), contradict (12.1).
This report does not prove, assume, anticipate or claim failure of
that inequality. No finite QR norm or symbol index is substituted
for it.

**Exactly one first open arrow for this mechanism:** the unrestricted
same-operator actual-rhs range question remains unresolved. This
packet closes only the necessary cost calculation and the stated local
Newton exclusion. Any nonlinear construction would still owe a full
real correction, all zero-normal divisibility, regularity and width
costs, nonlinear remainder control, all current-wall/radiation equations
and a positively distinct smooth endpoint.

The old R002 radial-tangential term and off-root conversion remain:
\(DT=W_h+gb+tT_s\), \(q_+=b-\Lambda T\), and a moving-trace Newton
solution induces the far-field correction with the additional
\(-\mathcal B(g\Lambda T+tT_s)\). The circle calculation does not
license dropping them on future nonconstant graphs.

General N2, X2, X0 and M remain unproved; hidden-fluid and nonnested
geometries are not reduced to these disks. All 001–004 bytes and old
failed routes remain frozen. No source family is reopened. No
additional physical incident field, nested model, Git, Goal,
configuration/service/shared-store operation, memory/search retry,
whole verifier or Lean run occurred.

U/B/N absent; no new general P branch. This is D-scope, participating
nonauthor-checked actual-RHS cost evidence. There is no new repair
requiring acceptance in this packet and no fabricated independent
acceptance of R004's separately authored endpoint algorithm.
Stage 005 completion does not close R014.
