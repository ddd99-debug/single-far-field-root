# Preserved historical C-v2 mechanism and scope audit

This file preserves the author's §§10–14 and terminal scope discussion verbatim.
The original C-v2 statement and both complete historical reviews are strictly
nested. They remain a high-confidence historical baseline with their exact
fixed-tree and hash identities. The author proposed a general-entrance scope
transfer below; this round's adopted theorem does not assert or require that
independent transfer. Its positive Mixed conclusion is proved directly by
accepted45 and the exact Green means. This appendix is retained research
material, not an additional submitted theorem or native proof premise.

## Verbatim author alternative

### 10. One fixed detector, regular mixed collars and good corners

At a regular point of the starting physical complexification write
$\mathcal D=a(z,w)(w-s(z))^{m_0}$, with $a\ne0,s'\ne0$.
Choose the integer $m_0\ge1$ once and put

\[
\mathcal T=\partial_z^{m_0-1}\mathcal D.
\]

Its first transverse term is
$m_0!a(-s')^{m_0-1}(w-s(z))$. Hence
$\mathcal T|_S=0$ by identity continuation, while
$\mathcal T_z|_S$ and $\mathcal T_w|_S$ are not identically zero.
The fixed finite derivative regularity in §7 and angular uniqueness in
§6 imply $\mathcal T_z\mathcal T_w\ne0$ at almost every arrival.
Also $H,H^\#\ne0$ almost everywhere, since both are nonzero at the
physical starting germ. These are finitely many fixed exceptional sets.

At a good mixed endpoint, a real extension of $\mathcal T$ across the
one source wall and the real implicit theorem give $w=\phi(z)$,
holomorphic on the true fluid side with smooth one-sided derivatives
and $\phi'=-\mathcal T_z/\mathcal T_w\ne0$. For any fixed order $r$,
one obtains the extension by finite normal reflection with coefficients
$\sum_{h=1}^{r+1}c_h(-h)^q=1$, $0\le q\le r$.
Implicit uniqueness identifies the graphs for different $r$ on their
actual side. The arriving branch supplies an open subset of this graph
belonging to $C$. Both phase functions on its fixed local integer
sheet vanish there and hence on the connected actual collar. Closedness
of $C$ and analytic continuation retain the same component and its
regular normalization lift. No curve is continued through material.

For corners choose a **single $C^2$** extension in both normal
variables. Let $\gamma$ be counterclockwise arclength, $\tau=\gamma'$,
$\nu=-i\tau$. The real implicit graph has complex-linear differential
$-\mathcal T_z/\mathcal T_w$ at the corner, because its one-sided
Cauchy-Riemann jets are those of the holomorphic function. The two real
columns of the source-pair map are
$\mathcal T_z\tau(t),\mathcal T_w\overline{\tau(u)}$.
Transverse zeros are isolated and hence countable. Their source-point
projections are null by §8. At the remaining good corners

\[
\lambda=-\frac{\mathcal T_z\tau(t)}
 {\mathcal T_w\overline{\tau(u)}}\in\mathbb R\setminus\{0\}.
\]

Write $z=\gamma(s)+r\nu(s)$, and let $\delta_*(w)$ be signed
distance positive on $G^*$. Along the graph,
$\partial_r\delta_*(\phi(z))=-\lambda$ at the contact.
If $\lambda>0$, the true fluid graph region is $0<r<h(s)$.
The open set ${h>0}$ is a countable union of intervals. A late
continuous radial arriving path stays in one of their strips and can
reach $r=h(s)=0$ only at that interval's endpoint. Countably many
charts therefore give countably many such accessible source points;
their mass is zero. Accumulating distinct strips do not provide an
accessible path switching among them.

It follows that $\lambda<0$ at almost every corner. Its actual graph
domain is the connected Lipschitz epigraph

\[
r>\max(0,h(s)),\qquad h(s_*)=h'(s_*)=0,                 \tag{15}
\]

where $s_*$ is the z-source parameter of the corner, truncated at a
small common upper height. Both phases, the same
component, and the same arriving local integer continue from the
actual open branch throughout this connected true-fluid graph. This
is exactly the fixed-$C^2$ M005_v2 result. It assumes neither finite
source contact sets nor a global circle correspondence.

### 11. High-sheet good corners force an entire critical point

Let good corner bases $b_j\to b$ have actual integers
$|N_j|\to\infty$, where
$N=(R_b-\operatorname{Log}P(b))/(2\pi i)$ and
$\operatorname{Arg}\in(-\pi,\pi]$. Here $b_j,b$ denote base pairs;
write $b=(\gamma(s_*),\overline{\gamma(t_*)})$.
Fix one product source chart around $b$, one local $L_0$, and the
reference fields $u_0,v_0$ from §7. The local actual $n_j$ differs from $N_j$ by a bounded
amount. The full equations give

\[
u_0(b_j)-\tfrac i2n_jH(b_j)=0,\qquad
v_0(b_j)-\tfrac i2n_jH^\#(b_j)=0.
\]

Bounded reference traces imply $H(b)=H^\#(b)=0$.
Suppose both $H_z(b),H_w(b)$ are nonzero. Extend $u_0$ once as a
real $C^2$ function and apply the parameter implicit theorem to

\[
H+2i\varepsilon u_{0,\rm ext}=0.
\]

It gives graphs $w=\phi_\varepsilon(z,\bar z)$ on one common
neighborhood, converging in $C^1$ to the holomorphic regular $H$-zero
graph at $\varepsilon=0$. Put $\phi_j=\phi_{1/n_j}$.
On the actual fluid part the graph equation is exactly
$(2i/n_j)\mathcal U_{n_j}=0$; hence the graph is holomorphic there.
Implicit uniqueness matches it with the actual good-corner graph on an
open arriving piece. Their continuous first derivatives therefore
agree at the endpoint. The actual negative tangent ratios converge to

\[
\lambda_0=-\frac{H_z(b)\tau(s_*)}
 {H_w(b)\overline{\tau(t_*)}}<0,
\]

where nonzero finite numerator and denominator make the limit strictly
negative. No regularity of the old detector at $b$ is assumed.

For $a_j(s,r)=\delta_*(\phi_j(\gamma(s)+r\nu(s)))$, uniform $C^1$
convergence gives $\partial_ra_j\ge c>0$ on one fixed rectangle.
Its roots $r=h_j(s)$ converge uniformly to $h_0$. Shrink one common
interval and choose a fixed height $\eta>0$ so
$|h_j|<\eta/2$. The true-fluid graph domains are exactly

\[
E_j=\{(s,r):s\in I,\ \max(0,h_j(s))<r<\eta\}.
\]

They are connected and contain the common rectangle
$I\times(3\eta/4,7\eta/8)$. On that rectangle both coordinates
have fixed positive distance from their source walls. A fixed $z_*$
there yields bases $(z_*,\phi_j(z_*))$ in a common compact subset
of $\mathscr P$.

Each late actual arriving tail enters its $E_j$. The second full
phase is holomorphic and zero on its open actual branch, so is zero
throughout $E_j$. The connected graph stays in the selected $C$
and lifts through its normalization, including across any other-branch
crossing. Since $H$ is not identically zero on an open subset of $C$,
the quotient identifies its canonical $R=L_0+2\pi i n_j$ on that
lift. These unbounded $R$-values over one product-interior compact
contradict properness of the normalization and continuity of $R$.
Thus every such high-sheet limit lies in

\[
\mathcal Z=\{H=H^\#=0,\ H_zH_w=0\}\subset\mathbb C^2.   \tag{16}
\]

### 12. The critical set is discrete, including multiplicities

The entire source satisfies

\[
H_{zw}=-(k^2/4)H,
\qquad H^\#(z,w)=\overline{H(\bar w,\bar z)}.
\]

If a local irreducible curve $B$ lay in (16), at its generic regular
point write $H=\chi^m a$, with $\chi$ reduced, $a\ne0$,
$d\chi\ne0$. For $m=1$, the critical-product condition gives
$\chi_z\chi_w=0$ on $B$. For $m\ge2$, the lowest-order term of
the displayed PDE after division by $\chi^{m-2}$ gives
$m(m-1)a\chi_z\chi_w=0$. One factor therefore vanishes identically
on the irreducible branch, making it a segment of a characteristic
horizontal or vertical line. Both entire $H,H^\#$ vanish on that
full line by the one-variable identity theorem. Reflection makes
$H$ vanish on the transverse conjugate line as well. At their crossing
write $H=\sum c_{pq}Z^pW^q$. The axis coefficients vanish and

\[
(p+1)(q+1)c_{p+1,q+1}=-(k^2/4)c_{pq}
\]

kills every coefficient by reduction to an axis, contradicting
$H\not\equiv0$. Accumulation at a singular point also creates such
a curve: the finite normalization branch disks of $H=0$ give a disk
with accumulating preimages, on which the pullbacks of $H^\#$ and
$H_zH_w$ then vanish identically. Thus $\mathcal Z$ is locally
discrete, and

\[
E_c=\mathcal Z\cap(\Gamma\times\Gamma^*)
\]

is finite. Curved components of $H=H^\#=0$ are allowed; only the
added critical set is discrete. By compactness and §11, actual
$|N|$ on the one fixed set of good corners is bounded outside every
neighborhood of $E_c$.

### 13. The original Green defect and positive weighted moments

This paragraph deliberately does not use (7). Suppose for the historical
C contradiction that $\mu(\mathrm{Mixed})=0$. Set

\[
A_0=R-2\log\rho,\quad a=A_0(s_0)>0,\quad
(A_0)_b=x+iy,\quad D_0=a-\int x\,d\mu.
\]

On $S$, $\Re A_0\ge\delta>0$, because
$\rho<\operatorname{dist}(a_0,\Gamma)$. On the compact source torus
also $x\le M$. Positive harmonic Fatou gives $\int x\le a$.
For each $t>0$, $tA_0/(t+A_0)$ is bounded holomorphic, so its mean
on the original disk is $ta/(t+a)$. Taking real parts gives

\[
\frac{ta}{t+a}=\int\frac{tx(t+x)}{(t+x)^2+y^2}\,d\mu
+\int\frac{ty^2}{(t+x)^2+y^2}\,d\mu.
\]

The first integrand is bounded by $x$ and converges to it. If
$f_t(y)=ty^2/(t^2+y^2)$, then

\[
0\le f_t(y)-\frac{ty^2}{(t+x)^2+y^2}
\le\frac{tx}{2t+x}\le x/2.
\]

The difference tends pointwise to zero. Dominated convergence gives

\[
\int f_t(y)\,d\mu\longrightarrow D_0.
\]

The bounded means for $h_G$ give the exact original defect identity

\[
D_0=2g_G(x_0)-\int[g_G(b)+g_G(\bar c)]\,d\mu.
\]

Under corner-only support its last integral is zero, so

\[
\int f_t(y)\,d\mu\longrightarrow2g_G(x_0)>0.            \tag{17}
\]

Write $\xi=e^{-(A_0)_b}=\rho^2/P(b,c)$, a continuous nonzero
function of the source-torus base. For an integer $m\ge1$ and
$t>2M+a+1$, put

\[
Q_t(z)=\frac{tz^2}{z^2-t^2},\qquad
B_{t,m}(z)=Q_t(z)(e^{-mz}-e^{-mt}).
\]

The positive pole $+t$ is removed, with value
$-mt^2e^{-mt}/2$; the pole $-t$ is outside $\Re z\ge\delta$.
For each fixed $t,m$, $B_{t,m}$ is bounded holomorphic there. Its
disk mean equals $B_{t,m}(a)\to0$. Moreover

\[
Q_t(iy)=f_t(y),\quad
Q_t'(z)=-\frac{2t^3z}{(z^2-t^2)^2},\quad
|Q_t'(s+iy)|\le16\quad(0\le s\le M<t/2).
\]

For the derivative bound use
$|(z-t)(z+t)|\ge t^2/4+y^2$ and
$|z|\le t\sqrt{1/4+(y/t)^2}$. Consequently
$|Q_t(x+iy)-f_t(y)|\le16M$, with pointwise limit zero.
Multiply by $\xi^m$ and use the fixed bound $16Me^{-m\delta}$ for
dominated convergence. The remaining correction obeys

\[
e^{-mt}\left|\int Q_t((A_0)_b)\,d\mu\right|
\le e^{-mt}(t+16M)\to0.
\]

Expanding the bounded mean therefore proves

\[
\int f_t(y)\xi^m\,d\mu\longrightarrow0\quad(m\ge1).     \tag{18}
\]

No absolute moment of $N$ was assumed and $f_t$ itself was not
used as a dominated-convergence majorant.

### 14. Finite-cluster contradiction and the scope transfer

Outside any neighborhood of $E_c$, good actual $|N|$ is bounded,
so $y=2\pi N+\operatorname{Arg}P$ is bounded there and $f_t(y)\to0$
uniformly. By (17) the positive measures $f_t(y)d\mu$ have uniformly
bounded total mass. Splitting near and away from $E_c$ now shows

\[
\int f_t(y)B(b,c)\,d\mu\to0
\]

for every continuous $B$ on the torus vanishing on $E_c$.
If $E_c$ is empty this already contradicts (17). Otherwise let
$\xi_1,\ldots,\xi_r$ be the distinct nonzero values of $\xi$ on
$E_c$, and put $P_*(X)=\prod_{j=1}^r(1-X/\xi_j)$.
Then $P_*(0)=1$, while $P_*(\xi)$ vanishes on $E_c$. The last
limit is zero for this $B$, but its finite polynomial expansion,
(17), and (18) give the strictly positive limit $2g_G(x_0)$.
This contradiction proves $\mu(\mathrm{Mixed})>0$.

Every step of §§10–14 consumed only: the complete single original
smooth source; the nonzero determinant and an $H\ne0$ open physical
common-zero germ; the full connected normalization proper over ambient
fluid compact sets; the canonical $R$; the original based disk and
its finite angular triples; actual one-sided source jets and source
marginal nonatomicity; the reflected entire Helmholtz pair; and the
physical basepoint $x_0\in G$. All were supplied in §§1–8 for either
geometry. No step consumed a closed second oval, a complete surrounding
annulus, equality in hidden common fluid, global finite coordinate
degree, or the extra physical-diagonal barrier. This is the precise
new application of the complete historically reviewed C proof.

## Scope and first unpaid arrow

The result is an existence-and-application theorem for one selected
original source and one selected full component. It does not assert
that every exposed germ has nonzero $H$, or that every determinant
component is physical. Selection occurs once, using (11). The original
finite-angle law is always $\beta_*m$, not an exhaustion law or an
arbitrarily chosen source-torus probability. The inequalities (6) are
domination, not marginal equality.

Finite physical exposed vertices are used only for the envelope
geometry and (11). They do not account for all complex source corners.
Corners remain in the measure; the proof never removes them by counting
physical vertices. The canonical logarithm has no asserted global sheet
bound, and normalization properness never becomes coordinate-projection
properness. All source corrections and actual endpoint integers remain.

The package supplies an actual general-pair consumer for native
45afb76ace565c1e and retains the full historical positive-Mixed mechanism.
The first unpaid terminal implication is still a quantified original
source argument excluding positive mass of these same Mixed arrivals,
or another contradiction on this same source/component. An original
half-order endpoint moment or the previous terminal-event energy estimate
has not been established here. The fixed single-plane-wave uniqueness
problem remains open in the present fact graph.

## Original complete reference ledger (author reading scopes)

```json
[
  {
    "key": "HIST_G1_BO",
    "authors": [
      "Rethlas CB2D R001 lane C"
    ],
    "title": "Boundary finite order and its planar Helmholtz bridge",
    "year": 2026,
    "arxiv": null,
    "paper_id": "Rethlas-CB2D-G1_BO",
    "git_tree": "a3331d9111f12cbdccee1ec8171929016b26866d",
    "path": "research/CB2D_UNIQUENESS/rounds/R001/results/math/C/BOUNDARY_ORDER_AND_TRANSFER.md",
    "git_blob": "29c64822cc7eb200e34c44ebe620c3416909a8fa",
    "sha256": "d64cb362dcdfa74ddf74120229916edd58dd3ffbe8c8a6746b6e1f5ee218926e",
    "cited_for": "Full finite-order input for accessible tangency exclusion; internal reconstructed step in §2.",
    "actual_read": "full",
    "evidence_status": "historical proof source; exact bearing argument reconstructed within package"
  },
  {
    "key": "HIST_G1_EXPOSED",
    "authors": [
      "Rethlas CB2D R001 lane C"
    ],
    "title": "Exposed comparison boundary as a finite arc graph",
    "year": 2026,
    "arxiv": null,
    "paper_id": "Rethlas-CB2D-G1_EXPOSED",
    "git_tree": "a3331d9111f12cbdccee1ec8171929016b26866d",
    "path": "research/CB2D_UNIQUENESS/rounds/R001/results/math/C/EXPOSED_GEOMETRY_DRAFT.md",
    "git_blob": "a01892619a6a47c0cf6d5e8006890d0bdad14d63",
    "sha256": "408e35a9fcea89f2db7d6999c027a0713424c014e6eedd6d007720970b0c77d3",
    "cited_for": "Full arbitrary equal-data-pair exposed geometry, with hidden fluid retained; §2.",
    "actual_read": "full; obsolete BO-missing prose is superseded by G1_BO",
    "evidence_status": "historical proof source; exact bearing argument reconstructed within package"
  },
  {
    "key": "HIST_G2_ACTIVE",
    "authors": [
      "Rethlas CB2D R001 lane C"
    ],
    "title": "Complete active comparison domains and filled envelope",
    "year": 2026,
    "arxiv": null,
    "paper_id": "Rethlas-CB2D-G2_ACTIVE",
    "git_tree": "a3331d9111f12cbdccee1ec8171929016b26866d",
    "path": "research/CB2D_UNIQUENESS/rounds/R001/results/math/C/ACTIVE_FILLED_CELLS.md",
    "git_blob": "907f5547201231d667fae99b3ae2f18c7a53e57c",
    "sha256": "a4fa7516f7641f013c7a6740c4af76efa4bd06ca3d348d31e3c5e717c5aed990",
    "cited_for": "Strict-nested/nonnested dichotomy and complete L2 envelope density, no vertex point source; §§2–3.",
    "actual_read": "full, especially §8",
    "evidence_status": "historical proof source; exact bearing argument reconstructed within package"
  },
  {
    "key": "HIST_G3_PAIRING",
    "authors": [
      "Rethlas CB2D R001 lane B"
    ],
    "title": "Exact monodromy defect paid by the original source",
    "year": 2026,
    "arxiv": null,
    "paper_id": "Rethlas-CB2D-G3_PAIRING",
    "git_tree": "a3331d9111f12cbdccee1ec8171929016b26866d",
    "path": "research/CB2D_UNIQUENESS/rounds/R001/results/math/B/MONODROMY_SOURCE_PAIRING_001.md",
    "git_blob": "a08db29830a40280b2c768caffe7baa3c99c4a55",
    "sha256": "87a517d2dd9d04b4e9741f1f38370bf79e0c46c54b1eaf061bb4ade5a4390d42",
    "cited_for": "Common entire H, full far-field pairing and F nonzero; §§1,3. No wall/deck return imported.",
    "actual_read": "full",
    "evidence_status": "historical proof source; exact bearing argument reconstructed within package"
  },
  {
    "key": "HIST_G_REVIEW_PDE",
    "authors": [
      "Rethlas CB2D R001 PDE reviewer"
    ],
    "title": "Independent R001 first report",
    "year": 2026,
    "arxiv": null,
    "paper_id": "Rethlas-CB2D-G_REVIEW_PDE",
    "git_tree": "a3331d9111f12cbdccee1ec8171929016b26866d",
    "path": "research/CB2D_UNIQUENESS/rounds/R001/results/reviews/pde_review/FIRST_REPORT.md",
    "git_blob": "5dcdb4adca3f839c5d02f609ee1fc4970aa18348",
    "sha256": "431b211dac8f00626bc6138f39893b96f995bbd1d3bcea0274f9878b3eacc6b8",
    "cited_for": "Actual S3 and S6 review scope supporting the historical baseline; no native acceptance implied.",
    "actual_read": "§5 S3 lines90–108 and §8 S6 lines148–170",
    "evidence_status": "historical scoped informal review, not native fact"
  },
  {
    "key": "HIST_G_REVIEW_PHYS",
    "authors": [
      "Rethlas CB2D R001 physics reviewer"
    ],
    "title": "Independent R001 first report",
    "year": 2026,
    "arxiv": null,
    "paper_id": "Rethlas-CB2D-G_REVIEW_PHYS",
    "git_tree": "a3331d9111f12cbdccee1ec8171929016b26866d",
    "path": "research/CB2D_UNIQUENESS/rounds/R001/results/reviews/physics_review/FIRST_REPORT.md",
    "git_blob": "e44c9e6a22614c35d545d76d463d5675a1697ed5",
    "sha256": "e2a81cd53aeecf9804283681c7aa6e0548f6642600d371c4e91efb6502875eb0",
    "cited_for": "Independent full-geometry/envelope/source-pairing review scope, S3 and S6.",
    "actual_read": "S3 lines87–110 and S6 lines140–154",
    "evidence_status": "historical scoped informal review, not native fact"
  },
  {
    "key": "HIST_L_LOG",
    "authors": [
      "Rethlas CB2D R002 lane M"
    ],
    "title": "Actual-source logarithmic lift of the full wall component",
    "year": 2026,
    "arxiv": null,
    "paper_id": "Rethlas-CB2D-L_LOG",
    "git_tree": "a3331d9111f12cbdccee1ec8171929016b26866d",
    "path": "research/CB2D_UNIQUENESS/rounds/R002/results/math/M_GLOBAL_LOG_LIFT_004.md",
    "git_blob": "0355b07c29d7201d04760a243a0c7b0b7ea97df1",
    "sha256": "780edeb09f6c76a107cc8198fedcbe8857633cd24c04445bf3806caab5e0e1ea",
    "cited_for": "Single-source determinant nontriviality, full selected component and local finite normalization. Canonical R is consumed through native e4; §§4–5.",
    "actual_read": "full",
    "evidence_status": "historical proof source; exact bearing argument reconstructed within package"
  },
  {
    "key": "HIST_L_INTERFACE",
    "authors": [
      "Rethlas CB2D R002 lane I"
    ],
    "title": "Independent reconstruction of three original interfaces",
    "year": 2026,
    "arxiv": null,
    "paper_id": "Rethlas-CB2D-L_INTERFACE",
    "git_tree": "a3331d9111f12cbdccee1ec8171929016b26866d",
    "path": "research/CB2D_UNIQUENESS/rounds/R002/results/lanes/I/INTERFACE_CHECK.md",
    "git_blob": "4b8be7a4ebfa574f8df09f8b6ada7f12da99061c",
    "sha256": "82b26f58160a90051dbec1908afb752260b5b0a3645b7dd232d411afd61fdb72",
    "cited_for": "Local analytic zero germ in actual open fluid; physical complete-source normalization and all-mode Wronskian. Complete annular-kernel equivalence is not needed for nonnested entrance.",
    "actual_read": "full",
    "evidence_status": "historical proof source; exact bearing argument reconstructed within package"
  },
  {
    "key": "HIST_SRC_GROWTH",
    "authors": [
      "Rethlas CB2D R002 lane I"
    ],
    "title": "Global characteristic product domain and exact source-growth boundary",
    "year": 2026,
    "arxiv": null,
    "paper_id": "Rethlas-CB2D-SRC_GROWTH",
    "git_tree": "a3331d9111f12cbdccee1ec8171929016b26866d",
    "path": "research/CB2D_UNIQUENESS/rounds/R002/results/lanes/I/GLOBAL_PRODUCT_SOURCE_GROWTH_002.md",
    "git_blob": "9cf11d74d937a29e2cb816b7fb737f0efc677e3d",
    "sha256": "e6f55def0a64e49d7b0180d9492a5f66aed21187eb769c8b5eb896824da801dc",
    "cited_for": "Exact J/E/log kernels, full reciprocal source rows, exterior winding topology; §§4,7.",
    "actual_read": "full; no infinity-exclusion assertion imported",
    "evidence_status": "historical proof source; exact bearing argument reconstructed within package"
  },
  {
    "key": "HIST_SRC_JUMP",
    "authors": [
      "Rethlas CB2D R002 lane N2b"
    ],
    "title": "Full characteristic boundary jumps from the original interior identity",
    "year": 2026,
    "arxiv": null,
    "paper_id": "Rethlas-CB2D-SRC_JUMP",
    "git_tree": "a3331d9111f12cbdccee1ec8171929016b26866d",
    "path": "research/CB2D_UNIQUENESS/rounds/R002/results/lanes/N2b/CHARACTERISTIC_BOUNDARY_JUMPS_001.md",
    "git_blob": "a3c5602254a419544e56e7e60d09bb06f4a5c681",
    "sha256": "f2f9683713a76ecf89fe7ea2d066152b1ed5b9d6e0161aa29a50f127988890e3",
    "cited_for": "Single-log one-sided traces, full mixed reference and arc terms, actual sheet periods; §7.",
    "actual_read": "full",
    "evidence_status": "historical proof source; exact bearing argument reconstructed within package"
  },
  {
    "key": "HIST_A3_ARRIVAL",
    "authors": [
      "Rethlas CB2D R003 lane M"
    ],
    "title": "Angular realization of the actual source-boundary arrival measure",
    "year": 2026,
    "arxiv": null,
    "paper_id": "Rethlas-CB2D-A3_ARRIVAL",
    "git_tree": "a3331d9111f12cbdccee1ec8171929016b26866d",
    "path": "research/CB2D_UNIQUENESS/rounds/R003/results/math/M_ANGULAR_ARRIVALS_001.md",
    "git_blob": "8a3e263ce9393098287f4b095ffe14bb54e881fd",
    "sha256": "5af2132d1a9fe2d31d9995a744b34f2e4fa7e910b13ff5c48ea9d8063f3c3ffe",
    "cited_for": "Original based universal disk, finite angular triples, no-growth angular uniqueness, interior normalization properness and reflection; §§5–8.",
    "actual_read": "full",
    "evidence_status": "historical proof source; exact bearing argument reconstructed within package"
  },
  {
    "key": "HIST_GA_GENERIC",
    "authors": [
      "Rethlas CB2D R003 lane M"
    ],
    "title": "Generic source phase and source-diagonal arrivals",
    "year": 2026,
    "arxiv": null,
    "paper_id": "Rethlas-CB2D-GA_GENERIC",
    "git_tree": "a3331d9111f12cbdccee1ec8171929016b26866d",
    "path": "research/CB2D_UNIQUENESS/rounds/R003/results/math/M_GENERIC_SOURCE_ARRIVALS_003.md",
    "git_blob": "f5c9fac57ffa3a263039c866023b494e4965d1b0",
    "sha256": "a532186f0cf18e7154f716290ae635503cc6f06f256ac1246f3b907e6738e9e8",
    "cited_for": "ONLY same-angular-measure harmonic marginal domination and source-point nonatomicity; §8.",
    "actual_read": "full read; q-zero and physical-diagonal claims NOT imported",
    "evidence_status": "historical proof source; exact bearing argument reconstructed within package"
  },
  {
    "key": "HIST_MC_COLLAR",
    "authors": [
      "Rethlas CB2D R003 lane M"
    ],
    "title": "Almost-everywhere regular mixed-source branch collar",
    "year": 2026,
    "arxiv": null,
    "paper_id": "Rethlas-CB2D-MC_COLLAR",
    "git_tree": "a3331d9111f12cbdccee1ec8171929016b26866d",
    "path": "research/CB2D_UNIQUENESS/rounds/R003/results/math/M_MIXED_COLLAR_004.md",
    "git_blob": "9559a92892fb9ebe9b081dff44bf2b713ffb6a84",
    "sha256": "9f561c4c99ed541d19839d99f5f064d5a3e16ed750d741556ce2ef57de62062a",
    "cited_for": "One fixed multiplicity detector and global derivative genericity; same-component, true-sheet one-sided collars; §10.",
    "actual_read": "full; no common-action dependency imported",
    "evidence_status": "historical proof source; exact bearing argument reconstructed within package"
  },
  {
    "key": "HIST_CO_ORIENT",
    "authors": [
      "Rethlas CB2D R003 lane M"
    ],
    "title": "Almost-everywhere orientation of actual corner arrivals, v2",
    "year": 2026,
    "arxiv": null,
    "paper_id": "Rethlas-CB2D-CO_ORIENT",
    "git_tree": "a3331d9111f12cbdccee1ec8171929016b26866d",
    "path": "research/CB2D_UNIQUENESS/rounds/R003/results/reviews/final_source_scope/frozen/M_CORNER_ORIENTATION_005_v2.md",
    "git_blob": "3ff48cd73b5bfe9d02e6c50470149ea7639de39c",
    "sha256": "982ee4eafe7f73d375e1f636595bef9350bcf77bf41eb7a688d4ba7e939b4cb9",
    "cited_for": "Exactly one fixed C2 extension, negative tangent ratio, countable inaccessible strip endpoints, true-fluid epigraph; §10.",
    "actual_read": "full fixed v2; older C-infinity wording not imported",
    "evidence_status": "historical proof source; exact bearing argument reconstructed within package"
  },
  {
    "key": "HIST_HD_DEFECT",
    "authors": [
      "Rethlas CB2D R003 lane M"
    ],
    "title": "Logarithmic mean defect and actual-sheet tails",
    "year": 2026,
    "arxiv": null,
    "paper_id": "Rethlas-CB2D-HD_DEFECT",
    "git_tree": "a3331d9111f12cbdccee1ec8171929016b26866d",
    "path": "research/CB2D_UNIQUENESS/rounds/R003/results/reviews/final_source_scope/frozen/M_HARMONIC_DEFECT_006.md",
    "git_blob": "24d0856c6ac0c579ba6f2a88538bba1a1edfb5b9",
    "sha256": "1aa95dd9133b328b8a27834d3b291e3ccaa7629bbadd6001eea87d754149b964",
    "cited_for": "Exact original angular bounded-resolvent/Green defect identity; §13. Old detector-critical concentration not needed.",
    "actual_read": "full",
    "evidence_status": "historical proof source; exact bearing argument reconstructed within package"
  },
  {
    "key": "HIST_C_CORNER",
    "authors": [
      "Rethlas CB2D R005 C-chain authors"
    ],
    "title": "Complete corner-only exclusion candidate C, version 2",
    "year": 2026,
    "arxiv": null,
    "paper_id": "Rethlas-CB2D-C_CORNER",
    "git_tree": "a3331d9111f12cbdccee1ec8171929016b26866d",
    "path": "research/CB2D_UNIQUENESS/rounds/R005/results/reviews/corner_scope/frozen/C_CORNER_EXCLUSION_CANDIDATE_004_v2.md",
    "git_blob": "add5107172a25cac28d7eb77117aabe9eabb48c1",
    "sha256": "b856878f894902e69864163a3562f9f5e6eb9c2ba9b390b88d0d23e14624fafb",
    "cited_for": "Full historically nested C proof: good corners, uniform high-sheet escape, entire critical set discreteness including multiplicity, weighted moments and finite polynomial contradiction; §§10–14 explicitly adopt general entrance.",
    "actual_read": "full",
    "evidence_status": "historical proof source; exact bearing argument reconstructed within package"
  },
  {
    "key": "HIST_C_DEPS",
    "authors": [
      "Rethlas CB2D R005 root"
    ],
    "title": "Frozen complete C-chain dependencies",
    "year": 2026,
    "arxiv": null,
    "paper_id": "Rethlas-CB2D-C_DEPS",
    "git_tree": "a3331d9111f12cbdccee1ec8171929016b26866d",
    "path": "research/CB2D_UNIQUENESS/rounds/R005/results/reviews/corner_scope/frozen/DEPENDENCIES.md",
    "git_blob": "7ac48a9337d966d30ce6a9ceeebe4f55b136c076",
    "sha256": "08e046b538b0b6c9ca25491f24336a9a4a30ae3702ce13e285299344ca54e4d6",
    "cited_for": "Exact dependency boundary and excluded adjacent assertions for C-v2.",
    "actual_read": "full",
    "evidence_status": "historical proof source; exact bearing argument reconstructed within package"
  },
  {
    "key": "HIST_C_R1",
    "authors": [
      "Rethlas CB2D R005 independent reviewer R1"
    ],
    "title": "Independent complete-chain audit R1, frozen C v2",
    "year": 2026,
    "arxiv": null,
    "paper_id": "Rethlas-CB2D-C_R1",
    "git_tree": "a3331d9111f12cbdccee1ec8171929016b26866d",
    "path": "research/CB2D_UNIQUENESS/rounds/R005/results/reviews/corner_scope/R1/FIRST_REPORT.md",
    "git_blob": "56fe6a6c9718b9fbeb9cc548967d9d07a8785f20",
    "sha256": "f9616ac5a541c753f654132c3fd707dbdebace50ae203e0984276a89a640ca1a",
    "cited_for": "Full first report binding exact C-v2 hash; accepted informal scope STRICT NESTING only. No review approval is transferred to the new general-pair package.",
    "actual_read": "full265 lines",
    "evidence_status": "historical scoped informal review, not native fact"
  },
  {
    "key": "HIST_C_R2",
    "authors": [
      "Rethlas CB2D R005 independent reviewer R2"
    ],
    "title": "Independent complete reconstruction R2, frozen C v2",
    "year": 2026,
    "arxiv": null,
    "paper_id": "Rethlas-CB2D-C_R2",
    "git_tree": "a3331d9111f12cbdccee1ec8171929016b26866d",
    "path": "research/CB2D_UNIQUENESS/rounds/R005/results/reviews/corner_scope/R2/FIRST_REPORT.md",
    "git_blob": "aa574d7e6be8a2be42e8a70701425023926e3019",
    "sha256": "6812876bc941d51e80a9ccce358327019ade58021e496efd6e7c41e173ca1246",
    "cited_for": "Full first report binding exact C-v2 hash; accepted informal scope STRICT NESTING only. No review approval is transferred to the new general-pair package.",
    "actual_read": "full294 lines",
    "evidence_status": "historical scoped informal review, not native fact"
  },
  {
    "key": "HIST_C_ADJ",
    "authors": [
      "Rethlas CB2D R005 root"
    ],
    "title": "Root adjudication of exact complete corner obligation C",
    "year": 2026,
    "arxiv": null,
    "paper_id": "Rethlas-CB2D-C_ADJ",
    "git_tree": "a3331d9111f12cbdccee1ec8171929016b26866d",
    "path": "research/CB2D_UNIQUENESS/rounds/R005/results/reviews/corner_scope/ROOT_ADJUDICATION.md",
    "git_blob": "fef7ba20c1f0c3930599b1575ed52aec3a266a28",
    "sha256": "5e7e8417010cb6f5faca4fa72978c58bfc3c60fcc57dd139e4d71fb431b94514",
    "cited_for": "Records two whole-chain independent reconstructions and exact nested C scope; M/N2/X2 remain open.",
    "actual_read": "full45 lines",
    "evidence_status": "historical scoped informal review, not native fact"
  },
  {
    "key": "HIST_SRC_REGULARITY",
    "authors": [
      "Rethlas CB2D R002 lane M"
    ],
    "title": "Physical diagonal corner barrier for the actual lifted component",
    "year": 2026,
    "arxiv": null,
    "paper_id": "Rethlas-CB2D-SRC_REGULARITY",
    "git_tree": "a3331d9111f12cbdccee1ec8171929016b26866d",
    "path": "research/CB2D_UNIQUENESS/rounds/R002/results/math/M_DIAGONAL_CORNER_BARRIER_008.md",
    "git_blob": "067402bdd62a5fd88edb0be7443c541d7be9aa2f",
    "sha256": "1bda437630ff3671790a918fe82fb9d48010cbab29efc9c1dc4c75798f790e6f",
    "cited_for": "ONLY single-log joint one-sided smooth regularity and finite-order normal extension; §§7,10–11. The additional physical-diagonal barrier is NOT imported.",
    "actual_read": "full98 lines read, regularity subsection alone used",
    "evidence_status": "historical proof source; exact bearing argument reconstructed within package"
  },
  {
    "key": "HIST_SRC_LOCAL",
    "authors": [
      "Rethlas CB2D R004 lane A"
    ],
    "title": "Reconstruction of actual one-sided source charts",
    "year": 2026,
    "arxiv": null,
    "paper_id": "Rethlas-CB2D-SRC_LOCAL",
    "git_tree": "a3331d9111f12cbdccee1ec8171929016b26866d",
    "path": "research/CB2D_UNIQUENESS/rounds/R004/results/lanes/R004_A_SOURCE_CONSTANT/LOCAL_SOURCE_CHART_003.md",
    "git_blob": "dec24d28fbfdeef5d0aff03b863713eb97e965aa",
    "sha256": "052a026c12c7c69175a4cbe0aa4dd0e6b7bf5be555cd045bc8573e98deb8f316",
    "cited_for": "ONLY genuine bounded product chart and complete reference fields, fixed real extension; §§7,11.",
    "actual_read": "lines1–95 read; §1 and reference u0/v0 definitions used; action/isolated-triple assertions excluded",
    "evidence_status": "historical proof source; exact bearing argument reconstructed within package"
  },
  {
    "key": "HIST_A_BOUNDARY",
    "authors": [
      "Rethlas CB2D R003 lane A"
    ],
    "title": "Finite-source finite-sheet boundary measure for the actual component",
    "year": 2026,
    "arxiv": null,
    "paper_id": "Rethlas-CB2D-A_BOUNDARY",
    "git_tree": "a3331d9111f12cbdccee1ec8171929016b26866d",
    "path": "research/CB2D_UNIQUENESS/rounds/R003/results/reviews/joined_scope/frozen/A_BOUNDARY_MEASURE_001.md",
    "git_blob": "f9bcaa6bf19f6a69aee36ca82a889c7b8cbe99c1",
    "sha256": "8d1b0caa1b2babee5718bf20466f82c22933fb7d5280142c2a3452ddf2e00208",
    "cited_for": "ONLY bounded smooth-domain exterior Dirichlet/Perron barrier construction. No exhaustion law substituted for original angular mu; §§8,13.",
    "actual_read": "lines1–122 read; Perron/barrier portion in LemmaA.1 used",
    "evidence_status": "historical proof source; exact bearing argument reconstructed within package"
  },
  {
    "key": "NIST_DLMF",
    "authors": [
      "NIST Digital Library of Mathematical Functions"
    ],
    "title": "Chapter 10: Bessel Functions",
    "year": 2026,
    "arxiv": null,
    "paper_id": "NIST-DLMF",
    "version": "1.2.8, release2026-09-15",
    "url": "https://dlmf.nist.gov/10",
    "theorem_id": "10.5.3; 10.8.2; 10.17.3, 10.17.5 and 10.17(iii)",
    "cited_for": "Exact integer Wronskian; exact J0/Y0 logarithm decomposition; fixed-order positive-real Bessel/Hankel asymptotics for the planar far-field normalization and four-frequency determinant proof.",
    "actual_read": "Primary web10.5,10.8,10.17 formula/context. The direct .tex endpoint returned unsupported-content-type; the full HTML formula was read instead.",
    "search_grounding": "Historical primary references read first; public primary current pages checked directly. DLMF is not an arXiv paper."
  },
  {
    "key": "Huang_Uniformization",
    "authors": [
      "Xiaojun Huang"
    ],
    "title": "Lectures Notes on Complex Variables II",
    "arxiv": null,
    "paper_id": "Huang-Complex-Variables-II",
    "url": "https://sites.math.rutgers.edu/~sussmann/lectures-on-complex-variables.pdf",
    "theorem_id": "Definition3.3.1, Lemma3.3.3, Theorem3.3.4 with §3.2",
    "cited_for": "A simply connected Riemann surface admitting a bounded nonconstant holomorphic function is biholomorphic to the disk. The actual coordinate rho/(z-a0) supplies the hypothesis. Uses corrected Green-pole and conjugate-period signs, not the false arbitrary-hyperbolic-surface bounded-harmonic converse.",
    "actual_read": "Full §3.2–3.3, local extracted text2726–3040, PDF pp57–63. Downloaded and extracted once this round.",
    "search_grounding": "Matlas exact statement query returned unrelated math/0701302 and1703.07243; neither used. Fallback is the exact named primary source, not a fabricated arXiv theorem match."
  }
]
```

