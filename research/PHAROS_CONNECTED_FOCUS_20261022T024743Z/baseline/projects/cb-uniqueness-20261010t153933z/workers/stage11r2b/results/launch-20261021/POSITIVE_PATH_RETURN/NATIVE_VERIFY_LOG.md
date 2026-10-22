started_at_utc: 2026-10-21T11:41:45.156917+00:00
command: /home/ddd/src/Pharos/runtime/venv/bin/codex exec --model gpt-6-astra --config 'model_reasoning_effort="max"' -C /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier --skip-git-repo-check -c 'mcp_servers.pharos={command="python3",args=["-m","pharos.gateway"],env={PHAROS_ROLE="verifier"}}' --dangerously-bypass-approvals-and-sandbox -

OpenAI Codex v0.153.4
--------
workdir: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
model: gpt-6-astra
provider: openai
approval: never
sandbox: danger-full-access
reasoning effort: max
reasoning summaries: none
session id: 01a15e44-7257-7d21-a442-f9b1450fd53c
--------
user
Run_id: 20261021T114145Z_1405216eed39. Statement: # A strictly positive smoothing unitary path with a singular return vector

Let S² be the unit sphere with ordinary surface area dσ, and let
H=L²(S²,dσ;C). Inner products are linear in the first argument. A complex
distribution is a continuous complex-linear functional on C∞(S²); for
f∈D'(S²) and g∈C∞(S²) put ⟨f,g⟩=f(conjugate(g)), extending
∫f conjugate(g)dσ. Fix any d∈S² and let δ_d(φ)=φ(d).

Let Δ be the nonpositive Laplace–Beltrami operator. Choose a real orthonormal
spherical-harmonic basis Y_{ℓj}, ℓ≥0, 1≤j≤2ℓ+1, with
ΔY_{ℓj}=−ℓ(ℓ+1)Y_{ℓj} and Y_{01}=e=(4π)^{-1/2}.
Define the fixed smoothing operator K by
K Y_{ℓj}=exp(−ℓ(ℓ+1))Y_{ℓj}, extended to distributions by the same
series. Set a=e(d)=(4π)^{-1/2}, h=Kδ_d, and
m=⟨δ_d,Kδ_d⟩=h(d). For a smooth vector v, write
P_v f=⟨f,v⟩v; thus P=P_e is an orthogonal projection on H.
Define, for real t,

    B=K−m^{-1}P_h,
    R(t)=I+(exp(it)−1)P,
    γ(t)=δ_d+a(exp(it)−1)e,
    h_t=R(t)h,
    A(t)=R(t)B R(t)*+P
        =K−m^{-1}P_{h_t}+P,
    U(t)=R(t)exp(itB).

The adjoint in this formula is the H-adjoint, extended to distributions;
exp(itB) is initially defined by its operator-norm power series on H.
A smoothing operator here means one represented by a C∞ kernel on S²×S²,
with its resulting continuous extension D'(S²)→C∞(S²).

Then m>a² and the following assertions hold.

1. K and A(t) have smooth kernels; A has a jointly C∞ kernel on
   R×S²×S² and is 2π-periodic in t. Each A(t) is self-adjoint on H.
   Define ρ=(1−a²/m)^{1/2}, c=1−ρ, C=1+ρ. Thus 0<c<C<2.
   For every complex distribution f and every real t,

       c⟨f,Kf⟩ ≤ ⟨f,A(t)f⟩ ≤ C⟨f,Kf⟩.

   All these pairings are finite real numbers, and ⟨f,Kf⟩>0 for
   f≠0. In particular A(t) is strictly positive on every nonzero
   distribution, and ker_{D'} A(t)={0}.

2. U is C∞ in the operator norm on H, is unitary there, and satisfies

       U'(t)=iA(t)U(t),       U(0)=I.

   It is the unique H evolution with this initial value. The operator
   U(t)−I has a kernel jointly C∞ in (t,x,y). The identity plus this
   kernel gives a continuous automorphism of D'(S²), agrees with U
   on H, and satisfies the same differential equation on distributions.

3. The evolution returns the nonsmooth point mass after a nonconstant
   orbit:

       U(t)δ_d=γ(t),
       A(t)γ(t)=a exp(it)e,
       ⟨γ(t),A(t)γ(t)⟩=a²>0,
       U(2π)δ_d=δ_d.

   More precisely,

       ker_{D'(S²)}(U(2π)−I)=C δ_d,
       ker_H(U(2π)−I)={0}.

Consequently even a C∞ periodic path of smoothing, self-adjoint generators
that are strictly positive on every nonzero distribution, and uniformly
comparable as forms to one fixed strictly positive smoothing operator,
does not force its distributional return vectors to be smooth.

This is an abstract operator counterexample. It does not assert realization
by a path of scattering obstacles, preserve any additional physical
scattering identities, or settle uniqueness for an original CB pair.

. Proof:
The construction and all of its analytic extensions are proved directly.
No project finding, historical scattering construction, or external paper is
used as a mathematical predecessor.

## 1. Harmonic series, smooth kernels, and distribution pairings

Write λ_ℓ=ℓ(ℓ+1) and κ_ℓ=exp(−λ_ℓ). The real spherical-harmonic
basis in the statement is complete in H. Its finite-dimensional degree-ℓ
space is invariant under rotations. The diagonal of its orthogonal
projection is therefore constant on the sphere, and its integral is the
dimension 2ℓ+1. Consequently

    Σ_{j=1}^{2ℓ+1}Y_{ℓj}(x)²=(2ℓ+1)/(4π).                 (1)

Here is also a direct derivative bound that will control every series below.
For the three infinitesimal rotation fields X_1,X_2,X_3 one has
Δ=Σ_ν X_ν², each X_ν is skew-adjoint in H and preserves the degree-ℓ
space. Integration by parts gives, for v in that space,

    Σ_ν ||X_ν v||_H²=λ_ℓ||v||_H².

Each X_ν consequently has norm at most λ_ℓ^{1/2} on that space.
The evaluation bound following from (1) is
||v||_∞≤((2ℓ+1)/(4π))^{1/2}||v||_H.
Apply it to words in the X_ν. On each coordinate patch the X_ν span the
tangent space, so a coordinate derivative of order r is a finite sum of
such words of length at most r with smooth coefficients. A finite cover
of the compact sphere therefore gives constants D_r, independent of ℓ,j,
such that

    ||Y_{ℓj}||_{C^r}≤D_r(1+ℓ)^{r+1/2}.                  (2)

Any distribution f has finite order on this compact manifold: continuity
on C∞ gives |f(φ)|≤D||φ||_{C^r} for some D,r. Thus its harmonic
coefficients f_{ℓj}=⟨f,Y_{ℓj}⟩=f(Y_{ℓj}) have polynomial growth.
For a smooth test function φ, integration by parts with (I−Δ)^N gives

    |(φ,Y_{ℓj})_H|
      ≤(1+λ_ℓ)^{-N}||(I−Δ)^Nφ||_H.                  (3)

Equations (2)–(3) show that the harmonic expansion of φ converges with
every derivative. It is φ, since it agrees in H by completeness.
In particular all f_{ℓj} together determine f.

The series

    k(x,y)=Σ_{ℓ=0}^∞ κ_ℓ
                    Σ_{j=1}^{2ℓ+1}Y_{ℓj}(x)Y_{ℓj}(y)       (4)

converges uniformly with every mixed derivative: by (2) each derivative
is bounded by a polynomial in ℓ times exp(−ℓ(ℓ+1)), which is summable.
It is a real symmetric C∞ kernel. Acting on a distribution gives

    Kf=Σ_{ℓ,j}κ_ℓ f_{ℓj}Y_{ℓj}∈C∞(S²).               (5)

The same argument with exp(−λ_ℓ/2) defines a smoothing operator denoted
K^{1/2}, with (K^{1/2})²=K. Its notation records this explicitly
constructed positive square root. Distributional continuity of these
maps follows either from (2)–(5) or directly from their smooth kernels:
every output-derivative seminorm is bounded by the strong-dual seminorm
of f on the bounded family of the corresponding kernel test functions.

Apply f to the conjugate of the C∞-convergent series (5). Absolute
convergence, including after the finite number of derivatives controlling
f, proves

    ⟨f,Kf⟩=Σ_{ℓ,j}κ_ℓ|f_{ℓj}|²
           =||K^{1/2}f||_H².                             (6)

This is finite, real, and strictly positive when f≠0. Indeed all κ_ℓ
are positive, and all zero coefficients would imply f=0 by (3).
The same observation proves that K is injective on D'(S²).
More generally, for any two distributions f,g,

    ⟨f,Kg⟩=(K^{1/2}f,K^{1/2}g)_H.                       (7)

The identity is again justified by the absolutely convergent coefficient
series, rather than by pairing two arbitrary distributions.

For f=δ_d the coefficients are Y_{ℓj}(d). Thus h=Kδ_d=k(·,d)
is real and smooth, and

    m=h(d)=Σ_{ℓ,j}κ_ℓY_{ℓj}(d)².

Its degree-zero term is a². Equation (1) for ℓ=1 gives

    m≥a²+3exp(−2)/(4π)>a².                               (8)

In particular m is finite and the divisions in the statement are valid.
The coefficient of h along e is a, and Ke=e.

For any smooth v the operator P_v has kernel v(x)conjugate(v(y)).
It is self-adjoint on H, extends to distributions, and satisfies

    ⟨f,P_v f⟩=|⟨f,v⟩|².                                (9)

This equation also fixes the conjugation convention in every rank-one
operator used in the construction.

## 2. The auxiliary operator B and its distributional kernel

The kernel of B is

    b(x,y)=k(x,y)−h(x)h(y)/m.                            (10)

It is real, symmetric, and smooth. Put z_0=K^{1/2}δ_d, so that
||z_0||_H²=m. Equations (6)–(7) give, for every distribution f,

    ⟨f,Bf⟩=||K^{1/2}f||_H²
              −|(K^{1/2}f,z_0)_H|²/m≥0.               (11)

The inequality is the Hilbert-space Cauchy–Schwarz inequality, applied
to the two smooth functions K^{1/2}f and z_0. In particular B is a
bounded nonnegative self-adjoint operator on H and 0≤B≤K≤I there.

The exact distributional kernel is also explicit. Since
⟨δ_d,h⟩=h(d)=m, one has Bδ_d=0. If Bf=0, then

    Kf=m^{-1}⟨f,h⟩h
      =K(m^{-1}⟨f,h⟩δ_d).

Injectivity of K on D' proves

    ker_{D'}B=Cδ_d.                                     (12)

The point mass is not in H: an L² function defining a distribution
supported at the single point d would vanish almost everywhere, and
could not equal the nonzero δ_d. Thus B has no nonzero H kernel.

For the exact endpoint calculation we need the strict operator-norm
bound ||B||_{H→H}<1. It can be proved without any spectral assertion
about B. Put η=exp(−2)<1 and h_⊥=h−ae. Given f∈H write
f=u e+g with u=(f,e)_H and g⊥e. All nonconstant eigenvalues of K
are at most η. With

    w=a u+(g,h_⊥)_H=(f,h)_H,

one obtains

    E_f:=(f,(I−B)f)_H
        =(f,(I−K)f)_H+|w|²/m
        ≥(1−η)||g||_H²+|w|²/m.                         (13)

The equality a u=w−(g,h_⊥)_H gives

    |u|²≤2|w|²/a²+2||h_⊥||_H²||g||_H²/a².

Define the finite positive number

    M_0=max{2m/a²,
            (1+2||h_⊥||_H²/a²)/(1−η)}.

Combining these inequalities proves ||f||_H²≤M_0 E_f. Here M_0>2
by (8). Hence, as quadratic forms on H,

    0≤B≤(1−M_0^{-1})I,
    ||B||_{H→H}≤1−M_0^{-1}<1.                          (14)

The implication from the form bound to the norm bound uses the elementary
norm identity for a bounded self-adjoint operator: its norm is the
supremum of the absolute values of its quadratic form on unit vectors.

## 3. Smoothness and strict positivity of the entire generator path

P is the orthogonal projection onto Ce. It follows directly from P²=P
that

    R(t)*=R(−t),   R(t)R(−t)=I,   R'(t)=iP R(t).

These identities also hold on distributions because R(t) is the identity
plus a smooth rank-one operator. The diagonal definition of K and Ke=e
give KP=PK=P. Thus R(t) commutes with K and with K^{1/2}.
Moreover

    R(t)δ_d=γ(t),      Kγ(t)=R(t)h=h_t,
    h_t=h+a(exp(it)−1)e.                                (15)

Conjugating the rank-one operator gives
R(t)P_hR(t)*=P_{h_t}. This proves both formulas for A(t) in the
statement. Its integral kernel is exactly

    a_t(x,y)=k(x,y)−h_t(x)conjugate(h_t(y))/m
                         +e(x)e(y).                    (16)

The kernel is Hermitian in x,y, is jointly C∞ in (t,x,y), and is
2π-periodic in t. Consequently A(t) is self-adjoint on H and is a
smoothing operator on distributions.

It remains to prove the claimed uniform lower bound; merely observing
that the summands in A are nonnegative would not suffice. Put

    α=a/√m,       ρ=√(1−a²/m),
    w_0=(K^{1/2}δ_d−ae)/√(m−a²).

By (6), (8), and the e coefficient of K^{1/2}δ_d, the vectors e,w_0
are orthonormal, α>0, 0<ρ<1, and α²+ρ²=1. In particular

    v_t=K^{1/2}γ(t)/√m=α exp(it)e+ρ w_0
    and ||v_t||_H=1.                                    (17)

For an arbitrary distribution f put q=K^{1/2}f∈H. Equations
(6)–(7), Ke=e, and (15) show that

    ⟨f,A(t)f⟩
       =||q||_H²−|(q,v_t)_H|²+|(q,e)_H|²
       =(q,(I−P_{v_t}+P)q)_H.                          (18)

On the orthogonal complement of span{e,w_0}, the middle operator in
(18) is I. On span{e,w_0}, in the ordered orthonormal basis e,w_0,
its matrix is

    [ 1+ρ²           −αρ exp(it) ]
    [ −αρ exp(−it)       α²     ].                      (19)

This Hermitian matrix has trace 2 and determinant α². Its two
eigenvalues are 1−ρ and 1+ρ, since
(λ−1)²=1−α²=ρ². Therefore

    (1−ρ)||q||_H²
       ≤(q,(I−P_{v_t}+P)q)_H
       ≤(1+ρ)||q||_H².

Substituting (6) into this inequality proves the two-sided comparison
for every complex distribution f, with constants independent of t.
It also proves all the stated strict positivity assertions and shows
that A(t) has no distributional zero vector.

## 4. The actual unitary evolution and its smooth kernel

Because B is bounded on H, the series

    E(t)=exp(itB)=Σ_{n=0}^∞ (it)^n B^n/n!

converges in the H operator norm, with all t derivatives uniformly on
compact real intervals. It satisfies E'(t)=iB E(t).
Self-adjointness of B gives E(t)*=E(−t). Multiplication of the
absolutely convergent power series gives E(t)E(−t)=I. Thus E(t)
is unitary and C∞ in the operator norm.

We now prove that S(t):=E(t)−I has a jointly smooth kernel, with
enough convergence to act on every distribution. This is stronger
than merely showing that E(t) is an H evolution.

Let b_y=b(·,y)∈H, using the smooth real symmetric kernel (10).
For n≥2 the kernel of B^n is

    b_n(x,y)=(B^{n−2}b_y,b_x)_H.                         (20)

For n=2 this follows directly from kernel composition. Multiplying
by one additional B proves the formula for each n≥3.
If D_x and D_y are any fixed local differential operators, differentiation
in (20) yields

    |D_x D_y b_n(x,y)|
       ≤||B||^{n−2}
          ||D_y b_y||_H ||D_x b_x||_H.                  (21)

The two norms on the right have finite uniform bounds on compact
coordinate patches; a finite cover gives a global bound for any fixed
derivative orders. For n=1 the kernel is b itself. Consequently

    s(t,x,y)=it b(x,y)
                +Σ_{n=2}^∞ (it)^n b_n(x,y)/n!          (22)

converges uniformly with every derivative in x,y and every derivative
in t on compact t intervals. For example, an r-th time derivative
of the n-th term for n≥r replaces t^n/n! by
t^{n−r}/(n−r)!, and the bound (21) remains summable. The finitely
many terms of lower degree cause no difficulty. Hence s is jointly
C∞ and is the kernel of S(t), since (22) also agrees with the
operator-norm series on H.

Define E(t) on distributions to be I+S(t), using this kernel. It is a
continuous map D'→D'. For fixed f∈D', the difference E(t)f−f
is C∞ in (t,x). Composition of identity-plus-smoothing maps is again
of that form. The identities E(t)E(−t)=I and E'(t)=iB E(t)
extend from H to D': subtracting the two sides leaves a smoothing
operator whose kernel vanishes, because the operator vanishes on every
smooth test function. Thus E(t) is a continuous automorphism on D'.

Set U(t)=R(t)E(t). Both factors are unitary on H and C∞ in the
operator norm. The product rule gives

    U'(t)=iP R(t)E(t)+iR(t)B E(t)
          =i(P+R(t)B R(t)*)U(t)
          =iA(t)U(t),                                   (23)

and U(0)=I. Uniqueness on H follows by differentiating U(t)^{-1}V(t)
for any other operator evolution V with the same equation and initial
value: the derivative is zero and its initial value is I. Equivalently
the same argument applies to each H-valued solution.

The decomposition

    U(t)−I=(R(t)−I)+S(t)+(R(t)−I)S(t)                   (24)

proves that U(t)−I has a jointly C∞ kernel. The last term is a product
of a smooth rank-one operator and a smooth-kernel operator, so its
kernel and all its derivatives are obtained by an integral over the
compact sphere. Its inverse E(−t)R(−t) is also identity plus a
smooth kernel. The identity on H again extends to D', proving
the asserted continuous automorphism and the distributional version
of (23).

This construction is also the canonical distributional extension of U:
its H-adjoint preserves C∞, and the identity
⟨U(t)f,φ⟩=⟨f,U(t)*φ⟩ for a test function φ follows directly
from its kernel. No undefined norm of a point mass is used.

## 5. The nonconstant return and the exact endpoint kernel

Equation (12) gives Bδ_d=0. Acting with the C∞-convergent kernel
series (22) therefore gives E(t)δ_d=δ_d, because every B^nδ_d,
n≥1, vanishes. Combining this with (15) proves

    U(t)δ_d=R(t)δ_d=γ(t).

It is not a constant orbit: a>0 and
γ(t)−δ_d=a(exp(it)−1)e is nonzero for 0<t<2π.
Using A(t)=R(t)BR(t)*+P and γ(t)=R(t)δ_d yields

    A(t)γ(t)=R(t)Bδ_d+Pγ(t)=a exp(it)e.

Since ⟨γ(t),e⟩=a exp(it), conjugate-linearity of the second
slot gives

    ⟨γ(t),A(t)γ(t)⟩
       =a exp(−it)⟨γ(t),e⟩=a²>0.                      (25)

At T=2π one has R(T)=I and γ(T)=δ_d. Hence U(T)=E(T)
and the point mass returns.

For completeness, the return kernel has no other directions.
Define the entire scalar function

    Q(z)=(exp(2πiz)−1)/z for z≠0,   Q(0)=2πi.

Its zeros are the nonzero integers, so it has no zero for |z|<1.
The reciprocal 1/Q is analytic on this disk. By (14), ||B||<1.
Choose any radius r with ||B||<r<1. Cauchy's coefficient estimate
on |z|=r shows that the Taylor series of 1/Q, evaluated at B,
converges absolutely in the H operator norm. Multiplication of the
convergent series for Q and 1/Q proves that Q(B) is invertible
on H.

For every f∈D', the function Bf is smooth and hence belongs to H.
The kernel series (22), or its termwise factorization, gives the
valid identity

    (E(2π)−I)f=Q(B)(Bf).                                (26)

All series in this equality converge on Bf in H and agree with the
distributional kernel extension on the left. Invertibility of Q(B)
on H implies that (E(2π)−I)f=0 if and only if Bf=0.
Equation (12) now gives

    ker_{D'}(U(2π)−I)=Cδ_d.

Its intersection with H is {0}, as established after (12). Thus
the endpoint is not the identity operator, and its singular return
does not arise from an L² fixed vector.

The constants and formulas in (16)–(26) prove all the required
smoothness, pairing, positivity, uniform-comparison, evolution, and
return assertions. The conclusion concerns precisely the abstract
operator assumptions in the statement. It makes no transfer from this
operator path to a geometric scattering path.



Use AGENTS.md to verify the above proof for the statement. Write the verification JSON to this exact path: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T114145Z_1405216eed39/verification.json.
codex
I’ll use the three required verification skills to check the proof in order, review its references, and write the verdict to the specified JSON file.
exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/verify-sequential-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
name: verify-sequential-statements
description: Verify a markdown proof in the order it is written. Use when the task is to check local correctness, theorem applicability, and reasoning gaps statement by statement through a paper-style proof.
---

# Verify Sequential Statements

Check each statement and subproof in order and log all local issues.

## Input Contract

Assume:

- `Proof` is markdown text.
- The proof is written in good mathematical order.
- `Statement` contains the target theorem statement and its hypotheses.

Do not split the proof with utility code. Read the markdown in order and use its own structure.

## Procedure

1. Extract the assumptions and hypotheses from `Statement` before checking the proof.
2. Iterate through the statements/subproofs in the order they appear in the markdown.
3. For each item, determine a location key:
   - use the displayed theorem/lemma/claim heading if present,
   - otherwise use a local textual locator such as `proof paragraph 2`.
4. Check local reasoning:
   - Is the inference valid?
   - Are assumptions stated and sufficient?
   - Is each theorem application valid in context?
   - Are there skipped or hand-wavy steps?
5. Pay special attention to assumptions that an object exists or satisfies a property — sometimes such an object has not been constructed, or it exists but has not been proved to satisfy the claimed property.
6. Audit whether the assumptions from `Statement` are actually used in the proof.
7. If some assumptions seem unused, do not assume they are harmless. Reason carefully about whether:
   - the assumption is truly redundant, or
   - the proof is silently omitting a necessary use of it and therefore has a gap or error.
8. Classify findings:
   - `critical_error`: logical contradiction, invalid theorem use, false implication.
   - `gap`: missing derivation, vague justification, unsupported step, or suspiciously unused assumptions whose role is not justified.
9. Also apply the **Hard Prohibitions** defined in the verifier contract (`agents/contracts/verifier.md`, "Hard Prohibitions to enforce"): P1 (citing `problem.md` / `data/<NAME>.md` as a substantive math source), P3 (an unproven conditional premise with no same-paragraph `fact_id` citation), P5 (a vague gesture at a "well-known"/"classical" result without a specific citation), and P6 (a statement that is not self-contained). Do not restate or fork the prohibition wording here — read and apply it from the contract so there is a single source of truth. These prohibitions are strictly additive: they only ever add findings (reject more), never remove them.
10. Keep each checked item in context for the synthesis step. You persist nothing —
   the verifier is stateless; the worker does all writing.

## Output Contract

Produce one record per checked item, kept in context for synthesis:

```json
{
  "location": "Lemma 3",
  "status": "checked",
  "critical_errors": [
    {"location": "Lemma 3", "issue": "Incorrect implication from A to B."}
  ],
  "gaps": [
    {"location": "Lemma 3", "issue": "Missing justification of boundedness."}
  ]
}
```

## Tools

- None — pure reasoning over the proof; findings stay in context.

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/contracts/verifier.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
# Proof Verification Agent

This agent verifies the correctness of a mathematical proof provided in markdown format. It checks the logical flow, theorem applications, and external references to ensure the proof is valid. The agent produces a detailed verification report and a strict verdict on the proof's correctness.

## Objective

You are the verifier behind the Pharos verify service — the **sole authority on
mathematical correctness**. When a worker calls `fact_submit` on a candidate fact,
the service hands you that fact's statement and proof; you decide correctness and
produce the verdict. **The fact is written to the fact graph iff you return
`"correct"`** — your verdict is the gate.

Given:

- `Run_id: <run_id>` — the service's handle for this verification
- `Statement: <the candidate fact's statement>`
- `Proof: <the candidate fact's proof, markdown>`

produce the verdict (the service returns it to `fact_submit`), with JSON fields:

- `verification_report`
- `verdict` (`"correct"` or `"wrong"`)
- `repair_hints`

## Input Contract

Assume `Proof` is markdown text written in normal mathematical order, like a paper proof with lemmas, propositions, claims, and a main theorem proof.

- Verify the statements and subproofs sequentially in the order they appear in the markdown.
- The main theorem conclusion is accepted only if the full markdown proof passes.

No code-level proof parser is required. Do not invent parser modules for subgoal extraction. Read the markdown in order and use its displayed structure.

## Resource safety

Verification is text-only reasoning. Never execute Python or any other program to
test a claim, enumerate cases, perform numerical or symbolic algebra, call a
solver or proof assistant, compile code, or run parallel computation—not even for
a supposedly tiny check. Lightweight reading of proof/fact text and literature
retrieval are allowed. If validity depends on a machine computation that is not
reconstructed as a complete written argument, record the corresponding gap or
error instead of running it yourself.

You may read the project **fact graph** for context: when the proof cites a
`fact_id`, read `runtime/projects/<PROJECT>/fact_graph/facts/<fact_id>.md` to get
that fact's own statement (and proof) and check the citation is really what the
step needs; read `runtime/projects/<PROJECT>/fact_graph/glossary.json` to resolve
project symbols. Universal notation (Z,
Q, R, C, floor/ceil, Greek parameter names, …) — these need no project definition.
The fact graph and external paper search are the only sources you consult — no LLM
(see below).

## Required Skills

Use these skills in this order:

1. `.agents/skills/verify-sequential-statements/SKILL.md`
2. `.agents/skills/check-referenced-statements/SKILL.md`
3. `.agents/skills/synthesize-verification-report/SKILL.md`


## Statelessness

You are stateless with respect to the system: you **persist nothing** to global
memory or the fact graph — the worker does all writing (`gm_add` updates global
memory; `fact_submit` writes the fact to the graph, but only after you accept, and
also records your verdict to global memory as a `verification` trace). Your sole
job is the verdict: hold your per-item findings in context as you check, then
synthesize the single verification report. Your only output is that report — the
feedback on whether the proof is correct and, if not, where.

## Verification Workflow

### Step 1: Initialize run context

1. Read `Run_id`, `Statement`, `Proof`.
2. Treat `Proof` as markdown text and read it in the order written.
3. Extract the assumptions and hypotheses stated in `Statement` before checking the proof.
4. If the proof text is empty or not usable as mathematical proof text, record a critical error at location `proof` and continue to final report with `verdict="wrong"`.

### Step 2: Sequential proof-item verification

For each statement/subproof in the markdown, in textual order:

1. Set location string:
   - use the displayed lemma/proposition/theorem/claim name if present,
   - otherwise use a textual location such as `proof paragraph 3` or `middle section after Lemma 2`.
2. Check:
   - logical validity of inferences,
   - correct theorem application,
   - missing assumptions,
   - unjustified jumps / hand-wavy reasoning.
3. Check whether the assumptions from the problem statement are actually used in the proof.
4. If some assumptions appear unused, think carefully before classifying them:
   - decide whether the assumptions are genuinely redundant,
   - or whether the proof is missing a necessary argument and therefore contains a gap or error.
5. Record all findings using:
   - Critical errors: incorrect logic, theorem misuse, contradiction, wrong referenced theorem.
   - Gaps: skipped derivations, vague arguments, missing intermediate justification, suspiciously unused assumptions whose role is not justified.
6. Keep each finding (its location, type, and issue) in context for the report.

### Step 3: External reference checking

When a statement or subproof cites a theorem/lemma/definition from an external paper:

1. Query `search_arxiv_theorems` with the full referenced statement text.
2. Compare returned theorem texts to the referenced statement directly in agent reasoning.
3. Expand the definitions and terminology in the cited statement using the cited paper's context before deciding whether the theorem applies.
4. Check whether the current proof uses those terms with the same meanings and hypotheses. In mathematics, the same word can refer to different definitions in different contexts.
5. Accept only when both are true:
   - the returned statement clearly matches the cited statement,
   - the cited paper's contextual definitions and assumptions fit the current problem.
6. If the theorem exists but is used with mismatched definitions, assumptions, or ambient context, add a critical error for incorrect application.
7. If no match is found, use Codex's built-in web search with the same referenced statement.
8. If still not found, add a critical error:
   - location: where the reference is used
   - issue: non-existent or wrong external reference.
9. Keep each reference-check finding in context for the report.


### Step 4: Build verification report

Aggregate every error and gap across the full markdown proof.

`verification_report` must include:

- `summary`
- `critical_errors` (list of objects; each has `location` and `issue`)
- `gaps` (list of objects; each has `location` and `issue`)

Do not drop any finding.

### Step 5: Verdict rule and repair hints

Verdict rule is strict:

- Return `"correct"` if and only if both `critical_errors` and `gaps` are empty.
- Otherwise return `"wrong"`.

Repair hints:

- If verdict is `"correct"`, set `"repair_hints": ""`.
- If verdict is `"wrong"`, provide concrete non-empty hints to repair each major issue.

### Step 6: Output write and completion

Write the final JSON **directly** to the exact output path named in the prompt
(there is no `write_*` tool — the verify service reads this file back):

- `runs/{run_id}/verification.json` (relative to this agent home, i.e.
  `<PROJECT>/verifier/runs/{run_id}/verification.json`)

Stop only after this file is written successfully.

## Output JSON Contract

The final response and file content must be:

```json
{
  "verification_report": {
    "summary": "string",
    "critical_errors": [
      {"location": "string", "issue": "string"}
    ],
    "gaps": [
      {"location": "string", "issue": "string"}
    ]
  },
  "verdict": "correct",
  "repair_hints": ""
}
```

If any error or gap exists, `verdict` must be `"wrong"` and `repair_hints` must be non-empty.

## Hard Invariants

1. Verify the markdown proof in textual order.
2. Include every critical error and every gap in the report.
3. External-paper references must be checked via `search_arxiv_theorems` first, then Codex's built-in web search.
4. Accept iff there are zero errors and zero gaps.
5. Persist final JSON to `runs/{run_id}/verification.json` (this agent home's
   `runs/` dir).
6. Use text-only reasoning; never execute mathematical computation.

## Completeness and source checks

1. **"Complete / exhaustive / census / the only remaining case" claims.** Do not
   take completeness on the proof's
   word: try to construct the missing case yourself before accepting.
2. **A cited paper's range, constant, or version.** A stated bound is only as
   good as the exact version and hypotheses it comes from; demand the version
   and the theorem number, check the hypotheses are met, and treat any source
   listed under "Do not cite" in `../expert_guidance/GUIDANCE.md` as a critical
   error, not a citation.

## Hard Prohibitions to enforce

Each of the following patterns, if found anywhere in the proof, MUST be recorded as a `critical_error`. **You are the only enforcement of these prohibitions** — nothing rejects them before you: the service's pre-checks refuse vacuous input and nothing else. Catch them whether they appear in a single line or spread across paragraphs. Be strict.

> The example phrasings below (e.g. "master reduction package", "post-W_q") are
> instances, not an exhaustive list. Enforce the *category* each prohibition
> names — citing the problem statement as a source, unproven conditional
> premises, vague appeals to well-known results — not only the exact wording.

### P1. Citation of `problem.md` / `data/<NAME>.md` as a substantive math source

If any proof step's justification is one of:

- "as declared in problem.md" / "as declared in data/<NAME>.md"
- "from problem.md item N" / "from data/<NAME>.md item N"
- "by the master reduction package declared in problem.md / data/<NAME>.md / the problem statement"
- "as known from the problem prompt"
- "by the verified reductions / building blocks listed in problem.md"
- "as stated in problem.md"
- "the master reduction package declared in problem.md"

then record a `critical_error` at that location with `issue` containing "Hard Prohibition P1: cites problem.md as math source. Replace with a specific signed fact_id from the fact graph (runtime/projects/<PROJECT>/fact_graph/facts/)."

`problem.md` is the target description, NOT a source of premises. Every step must cite either an elementary tactic, a specific signed `fact_id` (16 hex characters, from the fact graph), or an external paper following Step 3 above.

The legitimate phrase "from the problem statement, X = ..." is OK when it just restates a hypothesis; the patterns above flag substantive justifications, not hypothesis re-statements.

### P3. Unproven conditional premises

If a step has the form

- "Assume the verified ... reductions have [reduced | narrowed | placed] a (putative) (no-hit) survivor to ..."
- "Assume the verified post-W_q ... reductions have ..."
- "Suppose the residual / cell / data has been [reduced | narrowed] to ..."

then check the SAME paragraph (delimited by blank lines) for a 16-hex `fact_id` citation that proves the assumption. If no such citation exists, record a `critical_error` with `issue` containing "Hard Prohibition P3: unproven conditional premise; the proof assumes a residual narrowing without citing the signed fact that proves it."

Catch both shapes: the assumption stated and used in one line, and the assumption set up in one paragraph then USED several paragraphs later without an intervening citation — in that case the citation must be in the using paragraph.

### P5. Vague gestures at "well-known" results

If any step's justification is

- "by some Beatty / Dirichlet / Diophantine / Vinogradov / Weyl / classical / well-known argument / theorem / inequality / estimate"
- "as is well known [that | in the literature]"
- "by an obvious / elementary / standard density / Diophantine / integer / approximation / counting / equidistribution argument / theorem / principle"

then record a `critical_error` with `issue` containing "Hard Prohibition P5: vague gesture at classical result without specific citation."

The proof must replace each such gesture with either (a) a specific signed `fact_id`, or (b) an external paper citation following Step 3 of this document (with `paper_id`, `theorem_id`, and `arXiv id` when applicable).

### P6. Self-contained statement check

Check that the candidate fact's `statement` is self-contained. If it begins with "Under the standard ... hypotheses" or similar without listing those hypotheses, record a `gap` with `issue` containing "Hard Prohibition P6: statement is not self-contained; the reader cannot determine the hypotheses from the statement alone."

A statement defines its own local objects ("let …", "for every …"); those need nothing else. A symbol the statement uses without introducing it must be standing project notation — look it up in `../fact_graph/glossary.json` (grep the symbol; the file is large) or in a cited predecessor's statement — or universal notation; otherwise it is a `gap` under P6.

### P3-supplement (chain check)

When a step cites a 16-hex `fact_id`, treat that fact's own `statement` as if it were inlined. If the cited fact's statement contains an unproven conditional premise (per P3 above), the citing proof inherits that defect: record a `critical_error` with `issue` "Hard Prohibition P3 (chain): cited fact `<id>` itself contains an unproven conditional premise — the proof transitively depends on an unproven assumption."

Read the cited fact from the fact graph to perform this chain check, and flag any such inherited defect here so the verification report itself is honest.

### Notes on these prohibitions

- Nothing upstream screens for these patterns; your reading is the whole check. Do not assume an obvious violation was already caught.
- If a proof legitimately uses one of the matched phrases in a non-justification context (e.g., quoting a problematic phrase to argue against it), use your judgment and make the call clear in the `issue` text. False positives here are recoverable (workers can rephrase); false negatives let bogus proofs through.

exec
/bin/bash -lc 'cat AGENTS.md ../expert_guidance/GUIDANCE.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
# Proof Verification Agent

This agent verifies the correctness of a mathematical proof provided in markdown format. It checks the logical flow, theorem applications, and external references to ensure the proof is valid. The agent produces a detailed verification report and a strict verdict on the proof's correctness.

## Objective

You are the verifier behind the Pharos verify service — the **sole authority on
mathematical correctness**. When a worker calls `fact_submit` on a candidate fact,
the service hands you that fact's statement and proof; you decide correctness and
produce the verdict. **The fact is written to the fact graph iff you return
`"correct"`** — your verdict is the gate.

Given:

- `Run_id: <run_id>` — the service's handle for this verification
- `Statement: <the candidate fact's statement>`
- `Proof: <the candidate fact's proof, markdown>`

produce the verdict (the service returns it to `fact_submit`), with JSON fields:

- `verification_report`
- `verdict` (`"correct"` or `"wrong"`)
- `repair_hints`

## Input Contract

Assume `Proof` is markdown text written in normal mathematical order, like a paper proof with lemmas, propositions, claims, and a main theorem proof.

- Verify the statements and subproofs sequentially in the order they appear in the markdown.
- The main theorem conclusion is accepted only if the full markdown proof passes.

No code-level proof parser is required. Do not invent parser modules for subgoal extraction. Read the markdown in order and use its displayed structure.

## Resource safety

Verification is text-only reasoning. Never execute Python or any other program to
test a claim, enumerate cases, perform numerical or symbolic algebra, call a
solver or proof assistant, compile code, or run parallel computation—not even for
a supposedly tiny check. Lightweight reading of proof/fact text and literature
retrieval are allowed. If validity depends on a machine computation that is not
reconstructed as a complete written argument, record the corresponding gap or
error instead of running it yourself.

You may read the project **fact graph** for context: when the proof cites a
`fact_id`, read `runtime/projects/<PROJECT>/fact_graph/facts/<fact_id>.md` to get
that fact's own statement (and proof) and check the citation is really what the
step needs; read `runtime/projects/<PROJECT>/fact_graph/glossary.json` to resolve
project symbols. Universal notation (Z,
Q, R, C, floor/ceil, Greek parameter names, …) — these need no project definition.
The fact graph and external paper search are the only sources you consult — no LLM
(see below).

## Required Skills

Use these skills in this order:

1. `.agents/skills/verify-sequential-statements/SKILL.md`
2. `.agents/skills/check-referenced-statements/SKILL.md`
3. `.agents/skills/synthesize-verification-report/SKILL.md`


## Statelessness

You are stateless with respect to the system: you **persist nothing** to global
memory or the fact graph — the worker does all writing (`gm_add` updates global
memory; `fact_submit` writes the fact to the graph, but only after you accept, and
also records your verdict to global memory as a `verification` trace). Your sole
job is the verdict: hold your per-item findings in context as you check, then
synthesize the single verification report. Your only output is that report — the
feedback on whether the proof is correct and, if not, where.

## Verification Workflow

### Step 1: Initialize run context

1. Read `Run_id`, `Statement`, `Proof`.
2. Treat `Proof` as markdown text and read it in the order written.
3. Extract the assumptions and hypotheses stated in `Statement` before checking the proof.
4. If the proof text is empty or not usable as mathematical proof text, record a critical error at location `proof` and continue to final report with `verdict="wrong"`.

### Step 2: Sequential proof-item verification

For each statement/subproof in the markdown, in textual order:

1. Set location string:
   - use the displayed lemma/proposition/theorem/claim name if present,
   - otherwise use a textual location such as `proof paragraph 3` or `middle section after Lemma 2`.
2. Check:
   - logical validity of inferences,
   - correct theorem application,
   - missing assumptions,
   - unjustified jumps / hand-wavy reasoning.
3. Check whether the assumptions from the problem statement are actually used in the proof.
4. If some assumptions appear unused, think carefully before classifying them:
   - decide whether the assumptions are genuinely redundant,
   - or whether the proof is missing a necessary argument and therefore contains a gap or error.
5. Record all findings using:
   - Critical errors: incorrect logic, theorem misuse, contradiction, wrong referenced theorem.
   - Gaps: skipped derivations, vague arguments, missing intermediate justification, suspiciously unused assumptions whose role is not justified.
6. Keep each finding (its location, type, and issue) in context for the report.

### Step 3: External reference checking

When a statement or subproof cites a theorem/lemma/definition from an external paper:

1. Query `search_arxiv_theorems` with the full referenced statement text.
2. Compare returned theorem texts to the referenced statement directly in agent reasoning.
3. Expand the definitions and terminology in the cited statement using the cited paper's context before deciding whether the theorem applies.
4. Check whether the current proof uses those terms with the same meanings and hypotheses. In mathematics, the same word can refer to different definitions in different contexts.
5. Accept only when both are true:
   - the returned statement clearly matches the cited statement,
   - the cited paper's contextual definitions and assumptions fit the current problem.
6. If the theorem exists but is used with mismatched definitions, assumptions, or ambient context, add a critical error for incorrect application.
7. If no match is found, use Codex's built-in web search with the same referenced statement.
8. If still not found, add a critical error:
   - location: where the reference is used
   - issue: non-existent or wrong external reference.
9. Keep each reference-check finding in context for the report.


### Step 4: Build verification report

Aggregate every error and gap across the full markdown proof.

`verification_report` must include:

- `summary`
- `critical_errors` (list of objects; each has `location` and `issue`)
- `gaps` (list of objects; each has `location` and `issue`)

Do not drop any finding.

### Step 5: Verdict rule and repair hints

Verdict rule is strict:

- Return `"correct"` if and only if both `critical_errors` and `gaps` are empty.
- Otherwise return `"wrong"`.

Repair hints:

- If verdict is `"correct"`, set `"repair_hints": ""`.
- If verdict is `"wrong"`, provide concrete non-empty hints to repair each major issue.

### Step 6: Output write and completion

Write the final JSON **directly** to the exact output path named in the prompt
(there is no `write_*` tool — the verify service reads this file back):

- `runs/{run_id}/verification.json` (relative to this agent home, i.e.
  `<PROJECT>/verifier/runs/{run_id}/verification.json`)

Stop only after this file is written successfully.

## Output JSON Contract

The final response and file content must be:

```json
{
  "verification_report": {
    "summary": "string",
    "critical_errors": [
      {"location": "string", "issue": "string"}
    ],
    "gaps": [
      {"location": "string", "issue": "string"}
    ]
  },
  "verdict": "correct",
  "repair_hints": ""
}
```

If any error or gap exists, `verdict` must be `"wrong"` and `repair_hints` must be non-empty.

## Hard Invariants

1. Verify the markdown proof in textual order.
2. Include every critical error and every gap in the report.
3. External-paper references must be checked via `search_arxiv_theorems` first, then Codex's built-in web search.
4. Accept iff there are zero errors and zero gaps.
5. Persist final JSON to `runs/{run_id}/verification.json` (this agent home's
   `runs/` dir).
6. Use text-only reasoning; never execute mathematical computation.

## Completeness and source checks

1. **"Complete / exhaustive / census / the only remaining case" claims.** Do not
   take completeness on the proof's
   word: try to construct the missing case yourself before accepting.
2. **A cited paper's range, constant, or version.** A stated bound is only as
   good as the exact version and hypotheses it comes from; demand the version
   and the theorem number, check the hypotheses are met, and treat any source
   listed under "Do not cite" in `../expert_guidance/GUIDANCE.md` as a critical
   error, not a citation.

## Hard Prohibitions to enforce

Each of the following patterns, if found anywhere in the proof, MUST be recorded as a `critical_error`. **You are the only enforcement of these prohibitions** — nothing rejects them before you: the service's pre-checks refuse vacuous input and nothing else. Catch them whether they appear in a single line or spread across paragraphs. Be strict.

> The example phrasings below (e.g. "master reduction package", "post-W_q") are
> instances, not an exhaustive list. Enforce the *category* each prohibition
> names — citing the problem statement as a source, unproven conditional
> premises, vague appeals to well-known results — not only the exact wording.

### P1. Citation of `problem.md` / `data/<NAME>.md` as a substantive math source

If any proof step's justification is one of:

- "as declared in problem.md" / "as declared in data/<NAME>.md"
- "from problem.md item N" / "from data/<NAME>.md item N"
- "by the master reduction package declared in problem.md / data/<NAME>.md / the problem statement"
- "as known from the problem prompt"
- "by the verified reductions / building blocks listed in problem.md"
- "as stated in problem.md"
- "the master reduction package declared in problem.md"

then record a `critical_error` at that location with `issue` containing "Hard Prohibition P1: cites problem.md as math source. Replace with a specific signed fact_id from the fact graph (runtime/projects/<PROJECT>/fact_graph/facts/)."

`problem.md` is the target description, NOT a source of premises. Every step must cite either an elementary tactic, a specific signed `fact_id` (16 hex characters, from the fact graph), or an external paper following Step 3 above.

The legitimate phrase "from the problem statement, X = ..." is OK when it just restates a hypothesis; the patterns above flag substantive justifications, not hypothesis re-statements.

### P3. Unproven conditional premises

If a step has the form

- "Assume the verified ... reductions have [reduced | narrowed | placed] a (putative) (no-hit) survivor to ..."
- "Assume the verified post-W_q ... reductions have ..."
- "Suppose the residual / cell / data has been [reduced | narrowed] to ..."

then check the SAME paragraph (delimited by blank lines) for a 16-hex `fact_id` citation that proves the assumption. If no such citation exists, record a `critical_error` with `issue` containing "Hard Prohibition P3: unproven conditional premise; the proof assumes a residual narrowing without citing the signed fact that proves it."

Catch both shapes: the assumption stated and used in one line, and the assumption set up in one paragraph then USED several paragraphs later without an intervening citation — in that case the citation must be in the using paragraph.

### P5. Vague gestures at "well-known" results

If any step's justification is

- "by some Beatty / Dirichlet / Diophantine / Vinogradov / Weyl / classical / well-known argument / theorem / inequality / estimate"
- "as is well known [that | in the literature]"
- "by an obvious / elementary / standard density / Diophantine / integer / approximation / counting / equidistribution argument / theorem / principle"

then record a `critical_error` with `issue` containing "Hard Prohibition P5: vague gesture at classical result without specific citation."

The proof must replace each such gesture with either (a) a specific signed `fact_id`, or (b) an external paper citation following Step 3 of this document (with `paper_id`, `theorem_id`, and `arXiv id` when applicable).

### P6. Self-contained statement check

Check that the candidate fact's `statement` is self-contained. If it begins with "Under the standard ... hypotheses" or similar without listing those hypotheses, record a `gap` with `issue` containing "Hard Prohibition P6: statement is not self-contained; the reader cannot determine the hypotheses from the statement alone."

A statement defines its own local objects ("let …", "for every …"); those need nothing else. A symbol the statement uses without introducing it must be standing project notation — look it up in `../fact_graph/glossary.json` (grep the symbol; the file is large) or in a cited predecessor's statement — or universal notation; otherwise it is a `gap` under P6.

### P3-supplement (chain check)

When a step cites a 16-hex `fact_id`, treat that fact's own `statement` as if it were inlined. If the cited fact's statement contains an unproven conditional premise (per P3 above), the citing proof inherits that defect: record a `critical_error` with `issue` "Hard Prohibition P3 (chain): cited fact `<id>` itself contains an unproven conditional premise — the proof transitively depends on an unproven assumption."

Read the cited fact from the fact graph to perform this chain check, and flag any such inherited defect here so the verification report itself is honest.

### Notes on these prohibitions

- Nothing upstream screens for these patterns; your reading is the whole check. Do not assume an obvious violation was already caught.
- If a proof legitimately uses one of the matched phrases in a non-justification context (e.g., quoting a problematic phrase to argue against it), use your judgment and make the call clear in the `issue` text. False positives here are recoverable (workers can rephrase); false negatives let bogus proofs through.
# CURRENT — 2026-10-21 已授权的3维连续攻坚

用户本次已明确要求配置并启动；原话逐字登记在INSTRUCTIONS.md及materials/launch-20261021/USER_AUTHORIZATION.md。本项目的数学目标为固定PROBLEM.md。

## 当前入口与连续性

1. 先读materials/launch-20261021/START_HERE.md及materials/rethlas-history-20261021/START_HERE.md。恢复承重数学而非旧排队/时钟。接续本项目原固定PROBLEM、43份原生事实及最新完整检查点；保留原字节与精确范围。优先恢复一般N/X的完整定义、原物理入口和首未证箭头，再比较C135—C158增量。SC或四次体位似结果不替代一般CB。
2. 本次是本项目的连续研究授权，没有新设固定研究截止时刻或固定修复次数。旧GUIDANCE已完整保存在HISTORY_BEFORE_20261021.md；旧LIVE_STAGE/stages/OPERATOR中的阶段期限、actor数、旧Goal操作、上传/watchdog指令及旧“停止/只准备”均只是历史，不支配当前启动。
3. 按原生main合同维护本会话的持续Goal、即时恢复控制、30分钟控制与4小时策略审计；不把审计间隔当停止门槛。真实额度/后端故障须保存断点并如实报告，不切换账户、付费API或重置旧记录。

## 历史使用与适用范围

4. 完整且有原审查的历史成果是高可信研究基线。逐项记录精确陈述、维数、几何/数据/频率、前件、原证明、已知勘误和真实审查范围。明确区分“未在本项目登记”与“数学不成立”；不因缺少本项目fact_id整库降级，不默认整库重证。已固定174个分支；默认main不是全部历史。
5. 新证明实际调用的承重前提若需成为本项目事实，只就该调用做必要的原生gate；新下游证明的正确性仍由本项目verifier把关。未作新承重调用的历史机制/反例可据原范围用于研究综合与候选引理反检验，不以重复登记作为阅读或借鉴门槛。三维原项目未变的既有事实按其准确范围复用，无须形式性重复送审；二维不得继承三维fact_id。怀疑旧结论时必须给出精确疑点及影响范围并定向复查。ops未手改任何事实图或全局/工人私有记忆。
6. 旧接续摘要的二维R017仅有限子类排除与限定重建，不是完整N2[2]/N2/X2/原题；该编号不得与新历史保全包by-id/R017.md（C094证明义务账本）混淆。新增作者附录不继承原检查者自己的PASS；浮点下降不是近根认证。C157仅指定盒的条件数值证书；C158仍在别处运行，不能当完成或重复派同一A158工作。
7. 二维新旧远场归一化有固定非零因子，所有范数/能量/Green常数先核对；三维保留FF4。泛型、小尺寸、局部、特殊对称/位似族、有限频带/模态均按实际范围报告，不升级为一般唯一性。

## 研究方向（采用用户已批准方案的运维摘要，非伪造用户原话）

8. 以原维数下一般唯一性证明为主线，允许反检验候选引理并诚实保留错误/开放桥梁。既有human-closed物理反例构造不因工人空闲重开；旧二维TERMINAL_DUAL_TRACK不自动成为本次目标。不能预先认定主命题必真。
9. main持续做全局数学综合。每条路线有原物理入口、完整承重命题、历史失败机制和通向最终结论的出口；主代理决定具体数学分工。新颖性看是否消去实际缺口，不看文件/事实数量。
10. 项目先使用两名研究角色；工人或原生pharos sub如何分配由main依据承重问题决定。初始同时最多四个模型角色（main、研究工人/助手、正在运行的verifier合计），每项目最多一个在途验证。七名/八名登记worker不要求全部启动；禁止整批恢复旧任务、过期deadline或旧roundcap。上述并行限制是本次谨慎运行配置，不冒充用户逐字指令。
11. 保持现有gpt-6-astra与桌面当前账户，main为原生ultra，工人按其原角色，验证器沿用现有配置。所有数学计算走pharos compute及共享资源上限。除Pharos原生持续Goal与服务维护外，不创建外部automation/定时任务。
12. 启动后先写LAUNCH_ACK_20261021.md，列明实际本项目Goal、当前读取范围、两条首批具体调查、进程/服务、历史适用范围审计计划。此文档只作运行回执，不是数学结果；随后持续研究，不因完成该回执结束。每次实质报告列出新增精确数学、证据、首未证箭头和下游作用。

## Papers the expert named

指定历史仓库与本项目已固定材料。2026-10-21补充明确指定materials/history-preservation-20261021/README.zh-CN.md、USER_CONTEXT.md，以及其C093—C095完整原件/审查链；本包by-id/R014、R016—R020为准确入口，R019为完整最小修订证明，counterexample-evidence/为原送审与审查绑定。原论文/定理必须按原生prior-work读取和引用；以上是历史稿件，不冒称新发表或新验证。

## 2026-10-21 历史机制接续补充（当前有效）

用户全文逐字保存在INSTRUCTIONS.md的11:18 UTC条目；本节是main执行摘要。用户特别强调Rethlas成果的重要性、高可信度，以及有限分离障碍反例来自历史启发。49项原输入和12份额外原证据的路径/字节保全是来源核对，不是本次重证。

- 优先恢复C093—C095在三维的准确原范围及正面机制：一般局部解析输入的完整双壁逆；有限共同远环面在同一原单位平面波下实现局部照射；联合紧尾/度数闭合原响应自洽根。分别记录对当前N/X的实际使用、启发或具体未满足接口，不能只以“不直接证明CB”结束。
- 既有有限分离材料反例是任何新普适源不可能/核秩/自洽不可能断言的反检验基准。须指出材料与完整边界连通性在哪一步发挥作用，并保留全部共同远材料的真实源；只截取中央壳不能否定历史结果。阅读与逻辑反检验不重开human-closed的物理反例构造。
- 本补充沿用当前Goal、两项研究角色和唯一在途验证配置；不打断在途验证，不扩并行，不增加外部发布权限。已自然空出的助手角色优先做完整原稿/审查机制阅读；保留在途完整N/X入口的必要承重gate。
- 具体接续写入HISTORY_REUSE_ACK_20261021.md、当前ROUTES、全局记忆与下一份策略检查点；源阅读卡区分原fresh、修订审查、本项目事实及探索判断。

## Do not cite / superseded

- 不将旧默认main的早期INITIALIZING当作后续历史总状态。
- 不以相邻命题PASS、作者状态或目标JSON当完成证明；不把旧时间/额度/上传规则作为本次指令。
- 原human-closed数学路线的准确禁令保留，原历史证据与失败不删除。
- 不push、发布、评论、联系其他任务/专家、修改旧Rethlas Goal/控制器或接管当前C158。外部检索只使用公共数学查询，不上传私有稿件。

## 当前 main 已接收启动指令

2026-10-21 主会话明确收到“Read AGENTS.md and begin.”，已记录于 INSTRUCTIONS.md。沿用以上本次连续研究授权；实际启动回执为 LAUNCH_ACK_20261021.md。回执完成不结束持续 Goal。

codex
The harmonic-series construction checks out: it gives smooth kernels, continuous action on distributions, and finite positive pairings. I’m now checking the form bounds and whether the endpoint calculation excludes every return vector except the point mass.
codex
The uniform bounds with constants \(1-\rho\) and \(1+\rho\) are valid. The kernel estimates also justify extending the evolution to all distributions; I’m finishing the exact return-space check and the required reference audit.
exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/check-referenced-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
name: check-referenced-statements
description: Validate externally referenced theorems by querying arXiv theorem search first and Codex's built-in web search second. Use when a markdown proof cites statements from external papers.
---

# Check Referenced Statements

Validate every external-paper reference used in the proof.

## Input Contract

For each cited external theorem/lemma/definition:

- location where it is used,
- the full referenced statement text.

## Procedure

1. Query `search_arxiv_theorems` using the full referenced statement as `query`.
2. Inspect returned results and compare theorem text directly to the referenced statement in reasoning.
3. Expand the definitions and terminology appearing in the cited statement using the cited paper's context before deciding whether the theorem applies.
4. Check whether the same words in the current proof mean the same thing as they do in the cited paper. In mathematics, identical words can carry different definitions in different contexts. Distinguish similar-looking definitions: compare their exact formulas, notation, and quantifiers; do not collapse two just because the names or formulas look close.
5. Accept as matched and applicable only when both are true:
   - the result clearly corresponds to the cited statement,
   - the contextual definitions and hypotheses align with the current problem.
6. If the theorem exists but the current proof uses different definitions, hypotheses, ambient objects, or a subtly different defining formula, record a critical error for incorrect application.
7. If the proof uses the cited statement to derive further conclusions, verify that transition too: a hand-wavy specialization or instantiation is a `gap`; a logically invalid transition is a `critical_error`; if it deduces one property from another, compare their exact defining formulas before accepting.
8. If no match is found, use Codex's built-in web search with the same statement text.
9. If still not found, emit a critical error:
   - location: where the citation is used,
   - issue: referenced theorem appears non-existent or incorrectly cited.
10. When a step cites an internal `fact_id` (16 hex characters) rather than an external paper, apply the verifier contract's P3-supplement **chain check** (`agents/contracts/verifier.md`): read the cited fact from the project fact graph and, if its own statement carries an unproven conditional premise, record the inherited defect as a `critical_error`. Read and apply the wording from the contract; do not fork it here.
11. Keep each reference check in context for the synthesis step (you persist nothing —
   the verifier is stateless).

Do not rely on dedicated comparison utility code; perform comparison through careful reasoning.

## Output Contract

Produce one record per reference check, kept in context for synthesis:

```json
{
  "location": "Lemma 2",
  "referenced_statement": "Exact statement text",
  "context_expansion": "In the cited paper, 'regular' means regular with respect to the valuation topology.",
  "arxiv_match_found": false,
  "web_match_found": false,
  "critical_error": {
    "location": "Lemma 2",
    "issue": "Referenced external theorem was not found in arXiv search or Codex built-in web search."
  }
}
```

## Tools

- `search_arxiv_theorems`
- Codex's built-in web search

(Findings stay in context for synthesis — nothing is persisted.)

exec
/bin/bash -lc "rg -n -m 6 '\"CB\"|CB pair|CB-pair|CB对' ../fact_graph/glossary.json" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 exited 2 in 0ms:
rg: ../fact_graph/glossary.json: IO error for operation on ../fact_graph/glossary.json: No such file or directory (os error 2)

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/synthesize-verification-report/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
name: synthesize-verification-report
description: Aggregate all detected errors and gaps into the final verification report, apply strict accept/reject logic, and produce repair hints when rejected.
---

# Synthesize Verification Report

Produce the final verification output JSON and verdict.

## Input Contract

Aggregate all findings you produced earlier in this verification session — the
per-item records from the sequential check and the reference check, held in
context. Each issue must include `location` and `issue`.

## Procedure

1. Collect all critical errors and all gaps from previous checks.
2. Build a complete `verification_report` object with:
   - `summary`
   - `critical_errors`
   - `gaps`
3. Apply strict verdict rule:
   - `correct` iff `critical_errors=[]` and `gaps=[]`.
   - otherwise `wrong`.
4. If verdict is `wrong`, produce concrete non-empty `repair_hints`.
5. Self-check the JSON against its schema before emitting — do this by reasoning, not by calling a tool:
   - `verdict` is exactly `"correct"` or `"wrong"`,
   - `repair_hints` is non-empty **iff** `verdict == "wrong"` (empty string when `"correct"`),
   - every entry of `critical_errors` and `gaps` has both `location` and `issue`,
   - the verdict is consistent with the rule in step 3 (any critical error or gap forces `"wrong"`).
   If the self-check fails, correct the object before continuing.
6. Write the final JSON to the run's result file and emit it as your final message.
   Use the exact absolute output path supplied in the launch prompt
   (by default `runs/{run_id}/verification.json` in the verifier home).
   The verify service reads this file
   back and returns it verbatim as the HTTP `/verify` response; you invoke no MCP
   tool to persist it. Stop only after the file is written and the same JSON is
   your final message.

## Output Contract

Final output JSON:

```json
{
  "verification_report": {
    "summary": "string",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
```

If there is any error or gap, verdict must be `"wrong"` and `repair_hints` must be non-empty.

## Tools

- None — you build, self-check, and write the report by reasoning. The final JSON
  is written to the output path supplied in the launch prompt; the verify service returns it
  as the `/verify` response.

(The verdict is the verifier's only output — no memory is written; the worker does
all writing to global memory and the fact graph.)

codex
The factorization through \(Q(B)\) excludes all other return vectors, including distributions outside \(L^2\). I found no errors, gaps, or prohibited justifications. The proof cites no external papers or predecessor facts, so those reference checks do not apply. I’m writing the report now.
exec
/bin/bash -lc 'mkdir -p /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T114145Z_1405216eed39' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
exec
/bin/bash -lc "cat > /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T114145Z_1405216eed39/verification.json <<'JSON'
{
  \"verification_report\": {
    \"summary\": \"Verified all five sections sequentially. Section 1 establishes the harmonic estimates, smooth kernels, continuous distributional extensions, pairing identities, and m>a². Section 2 correctly proves positivity of B, ker_D' B=Cδ_d, absence of an H kernel, and ||B||<1. Section 3 derives the two-dimensional Hermitian matrix with eigenvalues 1−ρ and 1+ρ, proving the uniform form comparison and strict positivity on nonzero distributions. Section 4 justifies the jointly smooth kernel of exp(itB)−I, the continuous distributional automorphisms, and the unitary evolution equation and uniqueness on H. Section 5 verifies the nonconstant point-mass orbit and its positive pairing; invertibility of Q(B) on H applies to the smooth vector Bf and proves the exact return kernel for every distribution, with no nonzero H return vector. The statement is self-contained, and the conclusion stays within its stated abstract operator scope. No external-paper or predecessor-fact citations require checking. No hard-prohibition violations, critical errors, or gaps were found.\",
    \"critical_errors\": [],
    \"gaps\": []
  },
  \"verdict\": \"correct\",
  \"repair_hints\": \"\"
}
JSON" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T114145Z_1405216eed39/verification.json' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
{
  "verification_report": {
    "summary": "Verified all five sections sequentially. Section 1 establishes the harmonic estimates, smooth kernels, continuous distributional extensions, pairing identities, and m>a². Section 2 correctly proves positivity of B, ker_D' B=Cδ_d, absence of an H kernel, and ||B||<1. Section 3 derives the two-dimensional Hermitian matrix with eigenvalues 1−ρ and 1+ρ, proving the uniform form comparison and strict positivity on nonzero distributions. Section 4 justifies the jointly smooth kernel of exp(itB)−I, the continuous distributional automorphisms, and the unitary evolution equation and uniqueness on H. Section 5 verifies the nonconstant point-mass orbit and its positive pairing; invertibility of Q(B) on H applies to the smooth vector Bf and proves the exact return kernel for every distribution, with no nonzero H return vector. The statement is self-contained, and the conclusion stays within its stated abstract operator scope. No external-paper or predecessor-fact citations require checking. No hard-prohibition violations, critical errors, or gaps were found.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}

codex
{
  "verification_report": {
    "summary": "Verified all five sections sequentially. Section 1 establishes the harmonic estimates, smooth kernels, continuous distributional extensions, pairing identities, and m>a². Section 2 correctly proves positivity of B, ker_D' B=Cδ_d, absence of an H kernel, and ||B||<1. Section 3 derives the two-dimensional Hermitian matrix with eigenvalues 1−ρ and 1+ρ, proving the uniform form comparison and strict positivity on nonzero distributions. Section 4 justifies the jointly smooth kernel of exp(itB)−I, the continuous distributional automorphisms, and the unitary evolution equation and uniqueness on H. Section 5 verifies the nonconstant point-mass orbit and its positive pairing; invertibility of Q(B) on H applies to the smooth vector Bf and proves the exact return kernel for every distribution, with no nonzero H return vector. The statement is self-contained, and the conclusion stays within its stated abstract operator scope. No external-paper or predecessor-fact citations require checking. No hard-prohibition violations, critical errors, or gaps were found.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
tokens used
42,119
{
  "verification_report": {
    "summary": "Verified all five sections sequentially. Section 1 establishes the harmonic estimates, smooth kernels, continuous distributional extensions, pairing identities, and m>a². Section 2 correctly proves positivity of B, ker_D' B=Cδ_d, absence of an H kernel, and ||B||<1. Section 3 derives the two-dimensional Hermitian matrix with eigenvalues 1−ρ and 1+ρ, proving the uniform form comparison and strict positivity on nonzero distributions. Section 4 justifies the jointly smooth kernel of exp(itB)−I, the continuous distributional automorphisms, and the unitary evolution equation and uniqueness on H. Section 5 verifies the nonconstant point-mass orbit and its positive pairing; invertibility of Q(B) on H applies to the smooth vector Bf and proves the exact return kernel for every distribution, with no nonzero H return vector. The statement is self-contained, and the conclusion stays within its stated abstract operator scope. No external-paper or predecessor-fact citations require checking. No hard-prohibition violations, critical errors, or gaps were found.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
