Run_id: 20260909T120652Z_46f5a9be1db2. Statement: # M83 candidate: quadratic directional waves have no bounded zero wall

Candidate identifier: `M83_quadratic_vertical_waves_have_no_bounded_zero_wall`.
Status: author candidate, independently checked in this child task but not yet
submitted to or accepted by a fresh verifier.

Fix a real number k > 0 and a unit vector e in S². Directional derivatives use
physical orthonormal coordinates: write x = s + Y e with s in e-perpendicular,
so partial_e = partial_Y. By an entire Helmholtz field here we mean a
real-analytic complex-valued field on all of R³ satisfying

    (Delta + k²) W = 0.

In particular, the statements apply to fields holomorphic on all of C³ with
this equation, including the distributional spherical waves below.

## T1. Whole-boundary exclusion

If W is nonzero and partial_e³ W = 0, there is no nonempty bounded open set
Omega in R³ such that W(x) = 0 for every x in boundary(Omega).

No connectedness or boundary regularity of Omega is assumed. W need not be
real-valued. No saddle trace, hemisphere support, spectral multiplicity,
nondegeneracy of the zero set, or regularity of nodal-domain boundaries is
assumed.

## T2. Exact distributional formulation

Use the complex-linear distribution convention and define, for any
g in D'(S²),

    W_g(x) = <g(omega), exp(i k x dot omega)>.

The map g -> W_g is injective, gives an entire holomorphic Helmholtz field,
and satisfies the exact equivalence

    partial_e³ W_g = 0   iff   (omega dot e)³ g = 0 in D'(S²).

Consequently, every nonzero g satisfying this multiplication identity has
the whole-boundary exclusion in T1. The distribution g may have arbitrary
finite distributional order in directions tangent to the equatorial circle.
The hypothesis is the displayed multiplication identity, not merely set
support on {omega dot e = 0}; distributions of higher transverse order are
not included on the strength of their support alone.

The proof is analytic. No finite numerical experiment is offered as evidence
for its infinite-dimensional claims. The original fixed-k, fixed-incidence,
full-class sound-soft inverse-scattering question and the extension from a
physical exterior field to an entire field remain unresolved here.
. Proof:
# Complete proof of the M83 candidate

The notation and scope are exactly those of STATEMENT.md. All integrals over
an open set below are Lebesgue integrals. H_0^1(N) means the H^1(N)-closure of
smooth functions with compact support in N; this definition imposes no
regularity on boundary(N).

## 1. A bounded global positive nodal component

Suppose, for contradiction, that a nonempty bounded open Omega has W = 0
at every point of its boundary. A nonzero globally real-analytic field
cannot vanish on a nonempty open subset of the connected space R³: the
real-analytic identity principle follows by continuing its Taylor series
through overlapping balls along paths. Thus some x0 in Omega has W(x0) != 0.
Choose a constant phase theta with

    u = Re(exp(-i theta) W),      u(x0) = |W(x0)| > 0.

The field u is real, globally real-analytic, satisfies

    (Delta + k²)u = 0,      partial_Y³ u = 0,

and is zero on boundary(Omega). Let N be the connected component of the
global open set {u > 0} containing x0.

We have N subset Omega. Indeed, every connected open subset of R³ is path
connected (the points reachable by polygonal paths form a relatively open
and relatively closed subset). A path in N from x0 to a point outside Omega
would meet boundary(Omega), where u = 0, whereas every point of the path has
u > 0. Hence N is nonempty, connected, bounded, and open.

Also u = 0 on boundary(N). Continuity gives u >= 0 there. If a boundary
point had positive u, a small ball about it would be contained in {u > 0}
and intersect N, and would therefore belong to the same component N. This
would put the boundary point in N, a contradiction. In particular, u and
all its derivatives are bounded on the compact set closure(N), and its
boundary value is understood pointwise, without a trace theorem.

## 2. Bounded positive vertical intervals force a positive derivative

In physical orthonormal coordinates x = s + Y e, the identity partial_Y³ u
= 0 gives

    u(s,Y) = A(s) Y² + B(s) Y + C(s),

with real-analytic real coefficients. Fix any (s,Y0) in N. Let I be the
connected component containing Y0 of the open subset

    {Y in R : u(s,Y) > 0}.

Every point of I is joined to Y0 by a vertical interval of positive values,
so {s} x I lies in N. Because N is bounded, I = (alpha,beta) has two finite
distinct endpoints. By continuity and maximality, u(s,alpha) = u(s,beta) =
0. A polynomial of degree at most one cannot have two distinct roots and
be positive between them. A quadratic with positive leading coefficient
is negative between its two distinct roots. It follows that A(s) < 0.

This holds at every point in the projection of N. Therefore the globally
defined real-analytic function

    v := -partial_Y² u = -2A(s)

is strictly positive on N. It satisfies

    (Delta + k²)v = 0,      partial_Y v = 0,

by differentiation of the Helmholtz equation and the polynomial form.
In particular partial_Y² v = 0. Continuity also gives v >= 0 on closure(N).

## 3. A boundary-free H_0^1 argument

The function u restricted to N lies in H^1(N), since N is bounded and u
and its first derivatives are bounded there. For delta > 0 put

    u_delta = (u - delta)_+ on N.

Its support is contained in the compact set

    K_delta = {x in closure(N) : u(x) >= delta},

which is contained in N because u = 0 on boundary(N). The elementary
positive-part chain rule gives

    gradient(u_delta) = 1_{u > delta} gradient(u) almost everywhere on N.

For completeness, this chain rule is obtained by approximating the
Lipschitz scalar function t -> (t-delta)_+ by smooth functions with uniformly
bounded derivatives, applying the ordinary chain rule locally, and passing
to the weak derivative limit; equivalently it is the one-variable
Lipschitz chain rule on coordinate lines. A compactly supported H^1 function
inside N belongs to H_0^1(N): extend it by zero, convolve with smooth kernels
of radii smaller than its distance to the complement of N, and use
translation continuity in L² for the function and its weak derivatives.
Consequently u_delta belongs to H_0^1(N).

On N we have |u_delta-u| <= delta, and

    gradient(u_delta)-gradient(u)
      = -1_{0 < u <= delta} gradient(u) almost everywhere.

Dominated convergence, finite volume of N, and boundedness of gradient(u)
show that u_delta -> u in H^1(N) as delta decreases to zero. Hence

    u restricted to N belongs to H_0^1(N).

The classical equation for u, integrated against a smooth compactly
supported test function, gives its weak equation. Both sides are continuous
in the H^1 norm of the test function, so the equation extends to all of
H_0^1(N). Testing with u yields

    integral_N |gradient(u)|² = k² integral_N u².                 (3.1)

Neither integration over boundary(N) nor regularity of that boundary has
been used.

## 4. Legitimacy of the regularized quotient test

Fix epsilon > 0. On N, v > 0, and the functions v and gradient(v) are
bounded. Thus

    b_epsilon := 1/(v+epsilon)

and its first derivatives are bounded on N. Define

    phi_epsilon = u²/(v+epsilon),
    phi_delta,epsilon = u_delta²/(v+epsilon).

For fixed epsilon, phi_delta,epsilon is an H^1 function with compact
support in N, hence belongs to H_0^1(N) by the interior mollification just
described. Moreover u_delta² -> u² in H^1(N). The L² convergence follows
from boundedness of u and u_delta and their L² convergence. For the
gradients, use

    gradient(u_delta²) = 2 u_delta gradient(u_delta)

and split the difference from 2u gradient(u) into
2(u_delta-u)gradient(u_delta) + 2u(gradient(u_delta)-gradient(u)).
The first term tends to zero in L² because |u_delta-u| <= delta and the
gradients are uniformly L² bounded; the second tends to zero because u is
bounded. Multiplication by b_epsilon is bounded in H^1(N), by its bounded
value and gradient. Therefore phi_delta,epsilon -> phi_epsilon in H^1(N),
and

    phi_epsilon belongs to H_0^1(N).                            (4.1)

In the interior its weak and ordinary derivatives coincide, giving

    gradient(phi_epsilon)
      = 2u gradient(u)/(v+epsilon)
        - u² gradient(v)/(v+epsilon)².                          (4.2)

This argument does not assume a boundary trace, a positive lower bound on
v independent of epsilon, or a smooth nodal boundary.

## 5. The exact Picone-type identity and its limit

The smooth Helmholtz solution v has, on N, the weak identity

    integral_N gradient(v) dot gradient(phi)
       = k² integral_N v phi,        phi in H_0^1(N).

Its extension from compactly supported smooth tests is legitimate because
v and gradient(v) are bounded on the bounded set N. Use phi = phi_epsilon
from (4.1), insert (4.2), and subtract from (3.1). Expanding the square
gives the exact equality

    integral_N |gradient(u) - u gradient(v)/(v+epsilon)|²
       = k² integral_N epsilon u²/(v+epsilon).                  (5.1)

For each point of N, epsilon/(v+epsilon) tends to zero and lies between
zero and one. The right side tends to zero by dominated convergence,
with integrable dominating function k²u². The nonnegative integrand on the
left converges pointwise to

    |gradient(u) - (u/v) gradient(v)|².

Fatou's lemma applied, for example, along epsilon = 1/n proves that the
integral of this limiting function is zero. The function is continuous in
the interior of N, since v > 0 there. It therefore vanishes at every point
of N. Equivalently,

    gradient(u/v) = 0 on N.

Connectedness gives u = c v throughout N, for a constant c > 0.

## 6. Contradiction and conclusion of T1

The equality u = c v is an equality of smooth functions on the open set N,
so it can be differentiated twice in the Y direction locally in N. Since
v is independent of Y, it gives partial_Y² u = 0 on N. But the definition
of v gives partial_Y² u = -v < 0 there. This contradiction proves T1.

The argument used no first-eigenvalue assertion, simplicity theorem, Hopf
lemma, integration by parts at a singular boundary, or Sard-level boundary
approximation. Its only boundary approximation was the compactly supported
truncation of u inside N.

## 7. Entire spherical distributions and injectivity

Let g be any distribution on the compact smooth sphere. By continuity of
a distribution and a finite coordinate cover, it has finite order: for
some m and C its action is bounded by C times a finite sum of suprema of
coordinate derivatives of orders at most m of its smooth argument.
This estimate allows termwise complex differentiation of

    W_g(x) = <g, exp(i k x dot omega)>

on every compact subset of C³. For example, the exponential power series
and its omega derivatives converge uniformly on such compact subsets.
Thus W_g is holomorphic on all of C³. Differentiation gives

    (Delta+k²) W_g = <g, k²(1-|omega|²) exp(i k x dot omega)> = 0,
    partial_e³ W_g = (ik)³ W_{(omega dot e)³g}.                  (7.1)

Here multiplication of a distribution by a smooth function a is defined
by <a g,psi> = <g,a psi>. No integration-by-parts sign enters (7.1).

We give an injectivity argument to specify this foundation completely.
Push g forward to a compactly supported distribution T on R³ by

    <T,phi> = <g, phi restricted to S²>.

Evaluation of a compactly supported distribution on a noncompact smooth
function is defined by inserting a compact cutoff equal to one near its
support. If W_g is identically zero for real x, then

    Fourier(T)(xi) := <T, exp(-i xi dot omega)>
                    = W_g(-xi/k) = 0 for all real xi.

Let rho_t(x) = (4 pi t)^(-3/2) exp(-|x|²/(4t)), t > 0. Its elementary
Gaussian Fourier representation is

    rho_t(x) = (2 pi)^(-3) integral_R³
                  exp(-t|xi|²) exp(i xi dot x) dxi.

The finite-order estimate for T allows application of T inside this
integral, since each derivative contributes at most a polynomial factor
in xi against the Gaussian. Hence

    (T*rho_t)(x) = (2 pi)^(-3) integral_R³
       exp(-t|xi|²) exp(i xi dot x) Fourier(T)(xi) dxi = 0.

For every compactly supported smooth phi,

    integral_R³ (T*rho_t)(x) phi(x) dx = <T, rho_t*phi>.

As t decreases to zero, rho_t*phi and all its derivatives converge
uniformly on a neighborhood of support(T) to phi and its derivatives.
This follows directly by differentiating phi under convolution and using
uniform continuity plus the Gaussian mass tending to one near zero.
The finite-order estimate then gives <T,phi> = 0. Thus T = 0.

Every smooth function psi on S² has a compactly supported smooth extension
to R³: multiply psi(x/|x|), on an annulus about radius one, by a radial
smooth cutoff equal to one near radius one and zero outside that annulus.
Consequently T = 0 implies g = 0. This proves injectivity.

Since k > 0, the scalar (ik)³ in (7.1) is nonzero. Formula (7.1) and
injectivity give both directions of the equivalence in T2. A nonzero g
therefore gives a nonzero W_g, and T1 applies whenever (omega dot e)³g=0.

## 8. Why set support is not the multiplication hypothesis

In a local smooth chart near the equatorial circle, use t = omega dot e
as its transverse coordinate and theta as a tangential coordinate. Choose
a nonzero smooth coefficient a(theta) supported in this chart and define
the distribution locally by

    <h,psi> = - integral a(theta) partial_t³ psi(theta,0) dtheta.

Extend by zero using the chosen compact tangential support and a chart
cutoff equal to one near that support. This is a distribution supported on
the equatorial circle. However

    <t³h,psi> = -6 integral a(theta) psi(theta,0) dtheta,

which is nonzero for a suitable psi. Thus equatorial set support alone
does not imply the hypothesis in T2. Conversely, t³g=0 forces equatorial
set support, since on any open subset where t != 0 multiplication by
1/t³ is smooth; this implication does not remove the stronger
multiplication requirement. No restriction on tangential distributional
order was used in any step of the proof.


# Complete accompanying file: CHECKSUMS.sha256

```text
73f1d2929f6c179dbe7d00292bc4d000fd44ef3d1aa58e0114a56272628eb308  LIMITS_AND_PROVENANCE.md
afc2f83683c87ed8d62b5f82669bccd6ae455e2f0e186fbd159b020fe0486a07  PROOF.md
f88f69d69b30dbd92947dd3758a384c066603129b71f36937b3c01ddceadbfe2  RESUME.md
46f5a9be1db2a11bc3003a325cea2208a2ec5d4be046e84978a0475194203c85  STATEMENT.md
e3c925aee249274f9788c4c08b657fbb9053236f66d5d232c315c0848a44bf6e  freeze_packet.py

```


# Complete accompanying file: freeze_packet.py

```python
"""Create-once or read-only full-file freeze checker; standard library only."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
MANIFEST = BASE / "CHECKSUMS.sha256"


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def actual_files() -> dict[str, Path]:
    result = {}
    for path in BASE.rglob("*"):
        if path.is_symlink():
            raise ValueError(f"Symlinks are not permitted: {path}")
        if path.is_file() and path != MANIFEST:
            result[path.relative_to(BASE).as_posix()] = path
    return result


def check() -> dict:
    expected = {}
    for line in MANIFEST.read_text(encoding="utf-8").splitlines():
        sha, relative = line.split("  ", 1)
        if len(sha) != 64 or any(c not in "0123456789abcdef" for c in sha):
            raise ValueError(f"Invalid SHA-256: {sha}")
        target = (BASE / relative).resolve()
        target.relative_to(BASE)
        if target == MANIFEST or relative in expected:
            raise ValueError(f"Self-reference or duplicate: {relative}")
        expected[relative] = sha
    actual = actual_files()
    if set(expected) != set(actual):
        raise ValueError({"missing": sorted(set(expected) - set(actual)),
                          "extra": sorted(set(actual) - set(expected))})
    for relative, sha in expected.items():
        if digest(actual[relative]) != sha:
            raise ValueError(f"Hash mismatch: {relative}")
    return {
        "status": "PASS",
        "scope": "byte integrity only; no mathematical verification",
        "manifest_base": str(BASE),
        "manifest_sha256": digest(MANIFEST),
        "manifest_rows": len(expected),
        "files": [{"relative": name, "bytes": actual[name].stat().st_size,
                   "sha256": expected[name]} for name in sorted(expected)],
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--freeze", action="store_true")
    mode.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if args.freeze:
        content = "".join(f"{digest(path)}  {relative}\n"
                          for relative, path in sorted(actual_files().items()))
        with MANIFEST.open("xb") as stream:
            stream.write(content.encode("utf-8"))
    print(json.dumps(check(), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()

```


# Complete accompanying file: LIMITS_AND_PROVENANCE.md

```text
# Scope, provenance, and actual limitations

This is a new private mathematical candidate. The root agent proposed the
regularized Picone identity (5.1) and the positive-nodal-component strategy.
The child agent `hemisphere_nodal_test` independently checked the identity,
the sign of the vertical quadratic coefficient, and the quotient test, and
wrote the complete proof including the rough-boundary truncation details
and the distributional corollary. Root's proposal is not presented as an
independent external verification or as solely the child's discovery.

There are no imported mathematical proof dependencies on M74, M81, or M82.
No third-party PDF, HTML, search result, or native solver output was used to
prove the result. Elementary Sobolev approximation steps, the Gaussian
Fourier-injectivity argument, and the limiting integral identity are given
inside PROOF.md. No literature claim or novelty claim is made.

The result covers degree at most two in one fixed physical unit direction.
It is not a claim for every polynomial degree, for arbitrary distributions
merely supported on an equator, or for every strict-cap graph trace. It
does not classify saddle traces of fields quadratic in that direction.
The theorem concerns an entire field and the entire boundary of a bounded
open set, not a local zero patch or finitely many zero samples.

For a physical scattering field defined only in an exterior domain, no
entire extension or polynomial-directional identity is supplied. Therefore
this candidate does not solve the original full-class sound-soft
fixed-incidence uniqueness problem and is not an original-problem
counterexample.

Actual failures in this packet's derivation: none observed. A route relying
on smooth nodal boundaries, a first-eigenvalue simplicity theorem, or a
Hopf lemma was deliberately unnecessary; it was not run or recorded as a
failed theorem. No mathematical numerical test was run or invented.
The only program in the packet hashes the actual files and verifies their
freeze inventory. Its successful exit is file-integrity evidence only.

Fresh mathematical verification remains pending. Root will read the complete
packet and control any later export and fresh request. This child task did
not submit, publish, use Git, start another solver or agent, or read live
unfinished M82 verifier outputs.

```


# Complete accompanying file: RESUME.md

```text
# Resume at the frozen M83 candidate

Source directory relative to the relay:
`.runtime/c013_quadratic_vertical_exploration/`.

Candidate: `M83_quadratic_vertical_waves_have_no_bounded_zero_wall`.
The complete claims are T1 and T2 in STATEMENT.md; the complete analytic
proof is PROOF.md, Sections 1-8. Scope and contribution attribution are in
LIMITS_AND_PROVENANCE.md. Fresh verifier acceptance has not occurred.

The root-proposed Picone epsilon identity closes the bounded positive
nodal-domain argument without boundary regularity. Positivity of -u_YY
comes from the two finite roots on each positive vertical fiber. The
identity forces u proportional to -u_YY, contradicting Y-independence of
the latter. The exact spherical-distribution condition is
`(omega dot e)^3 g = 0`, not equatorial set support.

Use `freeze_packet.py --check` for a read-only complete manifest check.
The initial `--freeze` is create-once and refuses an existing manifest.
The manifest base is this directory. CHECKSUMS.sha256 contains every other
regular file recursively, including the checker itself; it excludes only
CHECKSUMS.sha256 and therefore has no checksum self-cycle. No file should
be added to this frozen directory for later export or verifier metadata.

Next authorized action belongs to root: complete read and, if desired,
one complete fresh verification request with all claims, proof, provenance,
and the actual integrity record. Preserve this source unchanged. Handling
M82 verifier artifacts is a separate mechanical task gated by root's
explicit actual terminal notice, not a mathematical dependency of M83.

```


# Complete accompanying file: m83_attack.md

```text
# M83 二次竖直方向 whole-wall 排除：独立攻击记录

状态：限定数学读审／攻击草稿；不是 fresh verdict、root 接受或 final scope PASS。原题 CHECKPOINT／UNRESOLVED。本阶段只写本文件，不运行 native、数学程序、Git、发布、Goal、B 或 Lean。

## 受审命题与结论

设 k>0，W 是 R³ 上整个 Helmholtz 解，满足 (Δ+k²)W=0 及 ∂Y³W=0。若 W 在某个非空有界开集 Ω 的整个拓扑边界上逐点为零，则 W=0。Ω 不要求光滑或连通。

独立检查没有找到反例或实质逻辑缺口。Root 的平方恒等式符号正确，ε 正则化也足以处理 v 在边界趋于零。原短论证需要明写“全空间正节点域为何被 Ω 困住”以及 H¹₀ 的构造；这两步可以直接补齐，不需要在粗糙边界上使用 trace、Hopf 引理、法向导数或 Green 边界积分。以下是对该短论证的合法性展开，不是另一次已接受证明。

## 1. 选择实场与全空间节点域

反设 W 非零。整个 Helmholtz 解是实解析的，因此不能在非空开集 Ω 上恒为零。取 x₀∈Ω 使 W(x₀)≠0，并选常复相位 α 使

    u=Re(αW),   u(x₀)=|W(x₀)|>0.

则 u 为实值整个 Helmholtz 解，u_YYY=0，且 u=0 于 ∂Ω。令 N 为全空间开集 {u>0} 中包含 x₀ 的连通分支。

N 必须包含于 Ω。否则，利用开连通集的路径连通性，可在 N 内从 x₀ 连到 Ω 外一点；这条路径首次离开 Ω 时经过 ∂Ω，却仍满足 u>0，与 u=0 矛盾。故 N 有界，closure(N) 紧。这里没有把 Ω 本身假定为连通。

此外 u=0 于 ∂N。连续性先给 u≥0；若某个边界点满足 u>0，其足够小的球便包含于 {u>0} 且与 N 相交，整个球属于同一分支，矛盾。此步骤不要求 ∂N 的任何正则性。

## 2. 竖直截面确实强迫严格负二次系数

固定任意 x=(X,Y,z)∈N。沿同一竖直直线记

    q(t)=u(X,t,z)=A(X,z)t²+B(X,z)t+C(X,z).

令 I=(a,b) 为包含 Y 的正集 {t:q(t)>0} 的连通区间。整段 I 的每一点都通过直线段与 x 在 {u>0} 内相连，因而都属于同一个全空间分支 N。N 有界，故 a、b 都有限；连续性及最大性给 q(a)=q(b)=0。

q 在 a<t<b 为正，故它既不可能为常数，也不可能为仿射函数；两个不同有限根强迫

    q(t)=A(X,z)(t-a)(t-b),   A(X,z)<0.

于是

    v=-u_YY=-2A(X,z)>0  于 N.

v 为光滑整个 Helmholtz 解，v_Y=0。此推断是对每个 N 中点的竖直正区间逐点进行，不假设 N 具有连通纤维、规则投影或图形边界。它也没有把“有两个边界点”误用于一段穿过负集的任意区间。

## 3. 粗糙节点域上的 H¹₀ 构造

u 及其梯度在 compact closure(N) 上有界，N 体积有限，因此 u|N∈H¹(N)∩L∞(N)。对 δ>0 定义

    uδ=(u-δ)₊  于 N.

Kδ={x∈closure(N):u(x)≥δ} 是紧集，且因 ∂N 上 u=0 而紧含 N。uδ 的支撑包含于 Kδ。选 χδ∈C∞c(N)，在 Kδ 的邻域等于 1；uδ 可写成 χδ(u-δ)₊，再作普通紧支撑 Sobolev 光滑逼近，得到 uδ∈H¹₀(N)。这里不预先假定 u 的零延拓已经属于 H¹。

在 N 内有 ∇uδ=1_{u>δ}∇u。因为 u>0 遍及 N，δ↓0 时 uδ→u，且该梯度逐点几乎处处趋于 ∇u；有限体积和有界梯度给 H¹ 收敛。因此

    u∈H¹₀(N).

此论证不使用 ∂N 的面积、容量正则性、延拓域性质或经典 trace 定理。同样可由 uδ² 的紧支撑逼近及 H¹ 收敛得到 u²∈H¹₀(N)。

## 4. 两个弱测试均合法

由 Helmholtz 方程对 C∞c(N) 的弱恒等式及密度，可用 u 测试 u，得到

    ∫N |∇u|² = k²∫N u².

固定 ε>0。v>0 于 N，且由连续性 v≥0 于 closure(N)。故

    φε=u²/(v+ε)∈H¹₀(N).

具体地，1/(v+ε) 及其一阶导数在 N 上有界，是合法的光滑乘子；或者先在 closure(N) 的邻域取 v>−ε/2，再乘紧支撑 cutoff。该论证只要求固定 ε 的界，不要求界在 ε↓0 时统一。

v∈H¹(N)，且其弱 Helmholtz 恒等式同样可扩展到 H¹₀(N) 测试。因此

    ∫N ∇v·∇(u²/(v+ε)) = k²∫N vu²/(v+ε).

两式相减并展开，恰得

    ∫N |∇u-u∇v/(v+ε)|²
      = k²∫N εu²/(v+ε).

符号为正，ε 因子也正确；不出现任何边界项。即使 v 在不规则边界上为零或任意小，固定 ε 的测试仍合法。

## 5. 极限与矛盾

N 内 v>0，且 0≤ε/(v+ε)≤1。由 u²∈L¹(N) 和支配收敛，右端趋于 0。左端的非负被积函数在 N 内逐点趋于 |∇u-(u/v)∇v|²；Fatou 引理给

    ∫N |∇u-(u/v)∇v|²=0.

u、v 光滑且 v>0，因此 ∇(u/v)=0 于 N，连通性给 u=cv，其中 c>0。这里无需 u/v 在边界有界，也不把 1/v 直接用作未经正则化的全局测试。

因为 v_Y=0，在 N 内局部求两次 Y 导数得到 u_YY=cv_YY=0；但 v=-u_YY>0，矛盾。

## 攻击结果与不可外推范围

- “粗糙边界使分部积分非法”的攻击不成立：证明只在开集内用 H¹₀ 弱测试；δ 截断给出所需空间归属。
- “正节点域可逃出 Ω”的攻击不成立：全空间正集中的连续路径无法穿越逐点零的 ∂Ω。
- “某些截面的二次首项可为零或正”的攻击不成立：每个经过 N 的最大正区间都必须有两个有限端点，严格排除这些情形。
- “v 在边界趋于零使测试非法”的攻击不成立：固定 ε 的乘子合法，随后只用支配收敛和 Fatou，不需要统一正下界或边界比值。
- 原命题的零边界应明确是连续 entire 波在整个拓扑边界逐点为零；本记录不把未经定义的粗糙 Sobolev trace 假设自动替换进去。
- 此机制特用 u_YYY=0：二次截面给 v>0，且 v 与 Y 无关。不得将它无条件推广到任意多项式竖直次数，亦不得否定已有高阶 D′ 的完整零壁面构造。
- 若后续用于角分布类，应写精确乘法恒等式 ω_Y³g=0；仅支撑在大圆上允许更高法向阶，不能替代此条件。本记录没有独立重建角谱变换的注入性。
- 本结果即使最终被接受，也只是受限 entire 类的完整壁面排除，不是一般 exterior 物理总场的分类，不给出原题 A／B 终态。

覆盖：上述节点域、截断、测试函数、恒等式及极限逐项独立检查；未运行数值程序，未读取或依赖并行作者的 M83 完整证明，未以 M81／M82 的判词作前提。数学 fresh 及最终接受由 root 另行执行。

```


# Fresh complete verification boundary

Perform one complete fresh verification of the exact entire frozen M83 STATEMENT.md and all eight sections of PROOF.md, including T1, T2 and the explicit distinction from mere equatorial support. Read all complete accompanying files. No root, author, independent precheck, M81 or M82 verdict is a premise. The local independent attack is supplied as a complete reference argument, not an accepted verifier.

T1 concerns a globally real-analytic complex field on all R3, not only a holomorphic field on all C3, with (Delta+k^2)W=0, k>0 and a physical unit vector e. The directional identity is partial_e^3 W=0. Verify the real-phase reduction, the real-analytic identity principle, existence of a nonzero point inside any nonempty open Omega, and trapping a GLOBAL positive nodal component N inside Omega using its entire topological boundary. Omega need not be connected, smooth, regular, or have a simple spectrum. Verify u=0 on every point of boundary(N), boundedness of all needed derivatives, and the complete vertical positive-component argument. It is the maximal interval of positivity, not an arbitrary interval between boundary points, that forces A(s)<0 and v=-u_YY>0 on N. Check that v solves Helmholtz and is independent of Y.

Give special scrutiny to the rough-boundary steps: K_delta compactly contained in N; the positive-part chain rule; interior mollification and H1 convergence proving u in H_0^1(N) without a trace theorem. For fixed epsilon prove u_delta^2/(v+epsilon) has compact interior support and converges in H1 to the actual quotient test. All multiplier bounds may depend on epsilon, and no bound for u/v at the boundary is available or needed. Justify extending BOTH weak equations to those tests. Check every sign in the exact identity integral |grad u-u grad v/(v+epsilon)|^2 = k^2 integral epsilon u^2/(v+epsilon). Dominated convergence is on the right; Fatou on the nonnegative left must not require unjustified uniform integrability. Verify that the interior ratio is constant on N and that differentiating twice locally gives a contradiction with v=-u_YY>0. No smooth nodal-boundary Green formula, Hopf lemma, first-eigenvalue simplicity or boundary normal derivative is to be silently inserted.

For T2 verify entireness for arbitrary finite-order intrinsic distributions, the positive Fourier convention, factor (ik)^3, compact-sphere pushforward and its injectivity. Read the entire Gaussian Fourier-injectivity proof, justify distribution/interior integrals and the approximate-identity convergence in all needed seminorms, and verify smooth compact extensions from the sphere. Check BOTH directions of the multiplication equivalence and the local third derivative example with t^3 h=-6a delta(t). No hidden finite measure, point-atom or bounded tangential-order assumption beyond the actual finite order of an arbitrary compact-manifold distribution is permitted. Mere support on the equator is not enough.

The author packet has five manifest rows, relative to the directory containing the actual freeze_packet.py; it was frozen with actual tool a5033f exit 0. Read the actual freeze writer and preserve all original bytes. This program checks file integrity only; there is no numerical proof program to replay and no finite numerical calculation was performed for M83. Do not invent a numerical certificate, a failed run, a literature reading, or a formal Lean scope. Root proposed the nodal-component and regularized Picone argument; hemisphere_nodal_test independently elaborated it; c013_scope_reader independently attacked it before reading the author's packet. None is the native fresh verdict requested here.

The conclusion is exactly whole-boundary exclusion for degree at most two in one fixed direction, plus its exact annihilator corollary. It does not classify all saddle traces, treat higher polynomial degrees, exclude all equatorial distributions, or solve strict-cap LG. No entire or polynomial-directional extension of a physical exterior total field is supplied. The original fixed k,d coefficient-one incident-plane full-class obstacle problem remains unresolved. Return one full native verdict for every supplied assertion; identify any genuine error or gap explicitly without replacing the proof silently.


Use AGENTS.md to verify the above proof for the statement.