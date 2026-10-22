started_at_utc: 2026-10-11T09:38:23.011865+00:00
command: /home/ddd/.local/bin/codex exec --model gpt-6-astra --config 'model_reasoning_effort="max"' -C /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier --skip-git-repo-check -c 'mcp_servers.pharos={command="python3",args=["-m","pharos.gateway"],env={PHAROS_ROLE="verifier"}}' --dangerously-bypass-approvals-and-sandbox -

OpenAI Codex v0.155.0
--------
workdir: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
model: gpt-6-astra
provider: openai
approval: never
sandbox: danger-full-access
reasoning effort: max
reasoning summaries: none
session id: 01a12a53-e781-7fa1-bf25-470b2d2cc694
--------
user
Run_id: 20261011T093823Z_c6df8b411ddb. Statement: Let k,kappa>0, alpha in {pi/3,2pi/3}, eta=cos(3alpha), zeta=sin(alpha),
theta in R/(2pi Z), v_1=(1,0), v_2=(cos(alpha),sin(alpha)). Let x,y be
real transverse coordinates, z=x+iy, w=x-iy, T_0=x^2+y^2, and
C_d=(z^d+w^d)/2, H_d=(z^d-w^d)/(2i). These extend as polynomials in
independent complex z,w. Let Delta=partial_x^2+partial_y^2 and
J=k^2+kappa^2(partial_theta^2+1/4).

For d>=2 and a homogeneous polynomial F of degree d-2, define the
linear operator I_d by
I_d(z^a w^e)=z^(a+1)w^(e+1)/[4(a+1)(e+1)], a+e=d-2, and set
tau_d(F)=I_dF(v_2)-cos(d alpha)I_dF(v_1).
If d is not divisible by3, define
G_dF=I_dF-I_dF(v_1)C_d-tau_d(F)H_d/sin(d alpha).
If d is divisible by3, define
E_d=4(d-1)H_(d-2)/[cos(d alpha)eta zeta],
Q_dF=F-tau_d(F)E_d, and
G_dF=I_dQ_dF-I_dQ_dF(v_1)C_d.
For nonresonant d also write Q_d=I. On a formal series in x,y, let
(GF)_d=G_dF_(d-2), with degrees below2 zero. All these operators act
coefficientwise in theta and retain the stated projection at every
resonant degree.

Set P_4=(T_0 C_2-C_4)/12. Given tau>0, choose an integer L>=1 so that
k^2+kappa^2/4-kappa^2 ell^2<=-kappa^2 ell^2/2 for all ell>=L, and put
a(theta)=sum_(ell>=L)exp(-tau ell)exp(iell theta),
F(theta,x,y)=a(theta)P_4(x,y).
This input is periodic and holomorphic in theta on every closed strip
of width less than tau, polynomial in x,y, and zero on both complete
straight lines through v_1,v_2.

The unique formal solution of
(I+GJ)U=F is U=sum_(h>=0)(-GJ)^hF. Each coefficient is smooth periodic,
and every homogeneous coefficient has both zero wall values. However
U is NOT the Taylor series of a jointly holomorphic germ near
(theta,x,y)=(0,0,0). In particular no positive transverse and angular
radius loss makes this specified complement inverse an operator taking
arbitrary analytic zero-wall data to analytic germs.

More explicitly, let R=(Delta+J)U-a(theta)C_2 and evaluate it on the
second wall (x,y)=t v_2. Its degree-(6j+4) coefficient r_j(theta) is
(9/8)4^(-3j)v_j J^(3j+1)a(theta)/(6j+4)!, where the rational sequence
v_j is defined by
v_j+sum_(s=1)^j (6j-6s+5)_(3s)v_(j-s)/(3s+1)!=j+1.
Here (q)_h=q(q+1)...(q+h-1), (q)_0=1. It satisfies
6^j(j!)^3<=(-1)^jv_j<=11^j(j!)^3 for every j>=0.
For some c,A>0 and all sufficiently large j,
|r_j(0)|>=c A^j(j!)^3/(j+1)^2, so its ordinary normal Taylor series
diverges on every positive ray radius.

This statement concerns the specified projected inverse. The input is
not asserted to satisfy the remaining compatibility equations of the
full curved-wall Helmholtz problem, or to lie in its reachable forcing
range. It does not establish divergence of a normalized complete formal
seed, nonexistence of actual fluid germs, or a physical counterpair.

. Proof:
First verify the polynomial operators in the statement. One has
Delta=4partial_z partial_w, so Delta I_d=I. Its kernel on degree d
is span{C_d,H_d}. At d divisible by3,
sin((d-2)alpha)=cos(d alpha)eta zeta, and
I_d H_(d-2)=T_0 H_(d-2)/[4(d-1)], giving tau_d(E_d)=1.
Consequently G_d maps into the polynomials zero on both lines,
Delta G_d=Q_d, and at resonant d its pure H_d coefficient is zero.
At nonresonant d the displayed two-ray solve is unique. These statements
also prove that G raises degree by2 and that the formal inverse exists
and is unique coefficient by coefficient.

For a scalar lambda and a harmonic series K=sum_l K_l H_l, define
E_0 K=sum_(l,h>=0)(-lambda)^h K_l T_0^h H_l/[4^h h!(l+1)_h],
with the actually present positive l. The identity
Delta(T_0^h H_l)=4h(l+h)T_0^(h-1)H_l shows
(Delta+lambda)E_0K=0. Its pure harmonic coefficients are exactly K.
Conversely the equation determines every mixed z,w coefficient from
the pure coefficients, by applying partial_z partial_w, so these are
all formal odd solutions of the homogeneous equation. This is the
radial extension used below; no convergence theorem is needed.

Fix alpha=pi/3 and let lambda be a nonzero complex scalar. Use the
G_d,Q_d defined in the statement and write

  P_4=[(x^2+y^2)C_2-C_4]/12=G_4 C_2,
  U=(I+lambda G)^(-1)P_4.

All degrees of U are even and >=4; it has both straight-wall traces zero.
It is a formal series, with no convergence assumed. By applying Delta
to its defining equation,

  (Delta+lambda)U=C_2+R,
  R=(I-Q)lambda U.                                     (D1)

At resonant target degree d in 3N, (I-Q) has range H_(d-2).
Parity therefore implies

  R=sum_(j>=1) r_(6j-2) H_(6j-2).                       (D2)

Let U_e,U_o be the even and odd parts under y->-y. Then
(Delta+lambda)U_e=C_2, while (Delta+lambda)U_o=R. Both have zero trace
on y=0. The even part also has zero normal derivative there, so it is
uniquely given coefficientwise by its analytic Cauchy recursion. This
part is an entire function of x,y for each fixed lambda: a particular
solution is C_2/lambda, and the required homogeneous correction is the
even Cauchy solution with polynomial trace -x^2/lambda. Expanding
cos(y sqrt(partial_x^2+lambda)) on that degree-two polynomial shows
absolute convergence directly from the (2h)! denominator.
Explicitly, for either choice of sqrt(lambda),

  U_e=x^2(1-cos(sqrt(lambda)y))/lambda-y^2/lambda
                       +y sin(sqrt(lambda)y)/lambda^(3/2). (D1a)

The sine/cosine power series make this independent of the root choice;
the apparent negative powers also cancel at lambda=0. Direct
differentiation gives (Delta+lambda)U_e=C_2 and its two zero Cauchy
data at y=0. Thus no general Cauchy theorem is needed for this input.

## 2. The exact radial trace transform and its inverse

For a one-variable monomial t^l, l>=1, define the formal transform

  T_lambda(t^l)=sum_(h>=0) (-lambda/4)^h t^(l+2h)
                                    /[h!(l+1)_h].       (D3)

This is precisely the trace along any fixed ray of the harmonic-input
solution E_0 in just proved, with that ray's harmonic value factored out.
The inverse is

  T_lambda^(-1)(t^l)
    =sum_(h>=0) (lambda/4)^h t^(l+2h)/[h!(l+h)_h],       (D4)

with the h=0 denominator defined as1. To prove inversion rather than
assume it, the coefficient at excess2p in T_lambda T_lambda^(-1),
after extracting (lambda/4)^p, is

  sum_(h=0)^p (-1)^(p-h)(l+2h) Gamma(l+h)
                  /[h!(p-h)! Gamma(l+p+h+1)].

For p=0 it is1. For p>=1, express the Gamma ratio using the elementary
beta integral, obtained by p integrations by parts. The sum becomes

  (-1)^p/(p!)^2 integral_0^1
          t^(l-1)(1-t)^(2p-1)[l(1-t)-2pt] dt
   =(-1)^p/(p!)^2 [t^l(1-t)^(2p)]_0^1=0.

Each coefficient involves finitely many terms, so this proves the
formal inverse. It also gives explicit denominators for further
analytic estimates; no inverse theorem has been imported.

## 3. The residue's scalar projected equation

Because R is harmonic, every odd solution of its equation has the form

  U_o=R/lambda+E_0 K,

where K is an odd harmonic series. The H_(6j) coefficient of U is zero
by the chosen G complement; (D2) has no such coefficient. Hence K has
no degree divisible by6. Put

  r(t)=R(tc,t zeta), k(t)=K(tc,t zeta),
  v(t)=-U_e(tc,t zeta),

where now c=1/2 and zeta=sqrt(3)/2. The second zero wall is equivalent to

  T_lambda k+r/lambda=v.                               (D5)

The series r is supported in degrees4 modulo6, k in degrees2 or4
modulo6. The nonzero sine ray factors at these degrees let one recover
R and K uniquely from r and k. If P_0 denotes selection of degrees
divisible by6, (D4)--(D5) therefore give

  P_0 T_lambda^(-1)r=lambda P_0 T_lambda^(-1)v.           (D6)

This is a complete scalar equation for the unknown residue r. Once it
is solved, k=T_lambda^(-1)(v-r/lambda) reconstructs the odd part and
thus the original complement solution.
As a small exact check, (D1a) at x=t/2,y=sqrt(3)t/2 gives
v(t)=3lambda t^6/1280+O(t^8), with its t^4 coefficient zero.
The leading part of (D6) then gives r(t)=3lambda t^4/64+O(t^6),
which agrees with the explicit rank-one correction at d=6.

For r_l t^l with l=4 modulo6, only h=1+3s in (D4) enters P_0.
Let E=t partial_t, and let L_0(t^l)=t^(l+2)/(l+1). Its inverse on
these shifted series is t^(-2)(E-1). Applying (4/lambda)L_0^(-1)
to (D6) gives the exact equation

  A_lambda r=4L_0^(-1)P_0 T_lambda^(-1)v,
  A_lambda=I+sum_(s>=1) (lambda/4)^(3s) t^(6s)
                /[(3s+1)!(E+3s+1)_(3s)].               (D7)

The last denominator means its value on t^l is
(l+3s+1)...(l+6s), with3s factors. The cancellation producing (D7)
is explicit: L_0^(-1) contributes l+6s+1, canceling the final factor
of (l+3s+1)_(3s+1). In particular the first term after identity is

  (lambda/4)^3 t^6/[24(E+4)(E+5)(E+6)].                 (D8)

Equation (D7) is triangular and formally solvable. It exposes a
different balance from a harmonic Bessel chain: lambda^(3s) is paid
by3s Euler denominators while raising transverse degree by6s. This
observation is not an asymptotic lower bound, since ALL terms of
A_lambda participate in its inverse. The finite probe alone supplies
no such bound. Section5 supplies a written recurrence estimate instead.

The right-hand side can also be made entirely explicit. The even
homogeneous correction in (D1a) has harmonic trace
-T_lambda^(-1)(t^2)/lambda at y=0. Rotation to alpha multiplies its
degree-(2+2h) harmonic coefficient by cos((2+2h)alpha). Hence

 P_0 T_lambda^(-1)v
   =3/(2lambda) sum_(j>=1) (lambda/4)^(3j-1)
                              3j t^(6j)/(6j-1)!.

If

 r(t)=(9lambda/8) sum_(j>=0)(lambda/4)^(3j)u_j t^(6j+4),
 v_j=(6j+4)!u_j,

then (D7) is precisely the scalar recurrence

 v_j+sum_(s=1)^j
       (6j-6s+5)_(3s) v_(j-s)/(3s+1)!=j+1.             (D9)

For example v_0=1, v_1=-27/4, v_2=3645/8, v_3=-3287061/32.
These follow by finite rational substitutions in (D9). Section5 controls
the entire recurrence rather than extrapolate those finite values.

## 5. A rigorous factorial obstruction for arbitrary analytic input

For (D9) put w_j=(-1)^j v_j. Then w_0=1 and w_1=27/4. For j>=1 set

  a_(j,s)=(6j-6s+5)_(3s)/(3s+1)!, 1<=s<=j.

The recurrence is

 w_j=sum_(s=1)^j (-1)^(s+1)a_(j,s)w_(j-s)+(-1)^j(j+1). (D10)

We prove inductively, retaining every term, that

       6j^3 w_(j-1)<=w_j<=11j^3 w_(j-1), j>=1.         (D11)

The base is27/4. For j>=2, a_(j,1)=9j^3-j/4. To bound the entire
remainder, put k=j-s and group the3s numerator factors into s triples.
The q-th triple has center6k+3q+3, q=1,...,s. Its product is center^3
minus center, at most[6(k+q)]^3 because3q+3<=6q. Hence

  a_(j,s)<=216^s[j!/(j-s)!]^3/(3s+1)!.

The previously proved lower bounds for w_(j-1)/w_(j-s) yield, for s>=2,

 a_(j,s)w_(j-s)<=6j^3 w_(j-1)36^s/(3s+1)!.

The first term of sum_(s>=2)36^s/(3s+1)! is9/35, and each successive
ratio is at most36/(8*9*10)=1/20. Thus the sum is at most36/133;
six times that value is less than7/4. Also w_(j-1)>=6 and
(j+1)/j^3<=3/8, so (j+1)/(j^3w_(j-1))<=1/16. Even with the worst
sign on every remainder term, (D10) therefore gives

 w_j/(j^3w_(j-1))>=35/4-7/4-1/16=111/16>6,
 w_j/(j^3w_(j-1))<=9+7/4+1/16=173/16<11.

This proves positivity and both inequalities in (D11). Multiplication
gives the all-j bounds

             6^j(j!)^3<=(-1)^jv_j<=11^j(j!)^3.          (D12)

This proof uses no numerical asymptotic.

Now restore J=k^2+kappa^2(partial_theta^2+1/4), with k,kappa>0 fixed.
Choose tau>0 and an integer L large enough that

 J_ell=k^2+kappa^2/4-kappa^2ell^2<=-kappa^2ell^2/2
                                           for ell>=L.

This is a Fourier test of an operator, not a choice of physical modes.
Put

 a(theta)=sum_(ell>=L) exp(-tau ell)exp(iell theta),
 F(theta,x,y)=a(theta)P_4(x,y).

The input is holomorphic on every smaller closed theta strip, polynomial
in x,y, and zero on BOTH straight walls. The formal complement solution
U=(I+GJ)^(-1)F has smooth periodic coefficients. Its residual
R=(Delta+J)U-a C_2 has second-wall ray coefficient at degree6j+4

 r_j(theta)=(9/8)4^(-3j)v_j J^(3j+1)a(theta)/(6j+4)!.   (D13)

For ell>=L the sign of J_ell^(3j+1) is(-1)^(j+1), whereas that of
v_j is(-1)^j. Thus at theta=0 ALL Fourier summands in (D13) have the
same negative sign. Their absolute values add without cancellation.
For large j put p=6j+2 and ell_j=ceil(p/tau)>=L. Keeping this term gives

 |r_j(0)|>=(9/8)4^(-3j)w_j/(p+2)!
        *(kappa^2/2)^(3j+1)*(p/tau)^p exp(-p-tau).       (D14)

Since (p+2)!<=(p+2)^(p+2) and (p/(p+2))^p>=exp(-2), (D12) makes
the right side at least

                    c A^j(j!)^3/(j+1)^2               (D15)

for some fixed c,A>0. For example choose any positive A smaller than
6*4^(-3)*(kappa^2/2)^3*exp(-6)*tau^(-6), and reduce c to cover the
finite threshold. For EVERY rho>0, |r_j(0)|rho^(6j+4) fails to tend
to zero. The ordinary normal Taylor series of this residual therefore
diverges at theta=0 on every positive second-wall ray radius.

If U were a jointly holomorphic germ on any positive transverse
polydisc and positive theta strip, applying Delta+J, subtracting the
analytic a C_2, and restricting to this ray would produce a convergent
series for R. This contradicts (D15). Thus this chosen full constant
complement inverse does NOT send arbitrary analytic zero-wall input
to an analytic germ, even after shrinking to any positive radii.

This is NOT divergence of a normalized complete two-wall/PDE seed. P_4 a is
complementary input with an unfulfilled residual R, and is not a solution
of all Schur kernel equations. Membership in the full PDE's actual reachable forcing range has not
been shown. The example rejects only arbitrary-data
analytic elimination for this SPECIFIED projection G. A valid full
proof must use the coupled kernel equations, restrict to the genuine
correlated range, or choose and justify a different elimination.

The same counterexample applies at alpha=2pi/3. Reflection x->-x maps
the first pair of complete lines to the second pair, preserves Delta,J
and P_4, and sends H_d to -H_d for even d while fixing C_d. All degrees
used here are even. In the resonant G_d formula eta changes from-1 to+1, so its explicit
E_d and Q_d transform by exactly the same reflection; the zero H_d
complement is preserved. Thus the entire G recurrence is intertwined,
and the second-wall ray residue and its lower bound are identical.



Use AGENTS.md to verify the above proof for the statement. Write the verification JSON to this exact path: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T093823Z_c6df8b411ddb/verification.json.
codex
I’ll use the three required verification skills to check the proof in order, then write the verdict to the specified JSON file.
exec
/bin/bash -lc pwd in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier

exec
/bin/bash -lc 'rg --files -g AGENTS.md -g SKILL.md .agents /home/ddd/src/Pharos/agents/skills/verify 2>/dev/null' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
/home/ddd/src/Pharos/agents/skills/verify/check-referenced-statements/SKILL.md
/home/ddd/src/Pharos/agents/skills/verify/synthesize-verification-report/SKILL.md
/home/ddd/src/Pharos/agents/skills/verify/verify-sequential-statements/SKILL.md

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
/bin/bash -lc 'cat AGENTS.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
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

codex
The polynomial projections, formal inverse, and radial trace inversion check out. I’m now checking how the projected equation produces the residue recurrence, followed by the factorial lower bound.
codex
The scalar recurrence and its constants agree with the projection formulas. The induction also controls every term in the recurrence, including the alternating remainder. I’m checking the Fourier lower bound and the reflection argument for the second angle.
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

codex
The Fourier estimate gives the claimed factorial growth, and reflection preserves the construction for \(\alpha=2\pi/3\). I found no errors or gaps. The proof has no external-paper or fact-graph citations to check; I’m preparing the verification JSON.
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

exec
/bin/bash -lc 'mkdir -p /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T093823Z_c6df8b411ddb' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
exec
/bin/bash -lc "cat > /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T093823Z_c6df8b411ddb/verification.json <<'JSON'
{
  \"verification_report\": {
    \"summary\": \"The proof is correct and the statement is self-contained. Sequential verification confirms the polynomial right inverses and resonant projections, the zero-wall property, and existence and uniqueness of the formal inverse. The harmonic extension and the displayed beta-integral calculation establish the radial trace transform and its formal inverse. The complement condition yields the scalar projected equation; its Euler-factor cancellation and explicit right-hand side give precisely recurrence (D9) and residue formula (D13). The induction bounds the entire recurrence remainder and proves 6"'^j(j!)''^3 <= (-1)''^j v_j <= 11''^j(j!)''^3 for every j >= 0. The chosen Fourier modes have strictly negative J eigenvalues, so their residue contributions at theta = 0 have the same sign. Selecting ell = ceil((6j+2)/tau) gives the claimed factorial lower bound and zero radius of convergence of the residual trace. This contradicts joint holomorphy of U. Reflection intertwines the specified projections on all even degrees and preserves the second-wall trace for alpha = 2pi/3. The conclusion is correctly restricted to the specified inverse on arbitrary analytic zero-wall data. No external-paper or fact-graph citations require checking, and no hard-prohibition violations, critical errors, or gaps were found.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
JSON' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T093823Z_c6df8b411ddb/verification.json' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
{
  "verification_report": {
    "summary": "The proof is correct and the statement is self-contained. Sequential verification confirms the polynomial right inverses and resonant projections, the zero-wall property, and existence and uniqueness of the formal inverse. The harmonic extension and the displayed beta-integral calculation establish the radial trace transform and its formal inverse. The complement condition yields the scalar projected equation; its Euler-factor cancellation and explicit right-hand side give precisely recurrence (D9) and residue formula (D13). The induction bounds the entire recurrence remainder and proves 6^j(j!)^3 <= (-1)^j v_j <= 11^j(j!)^3 for every j >= 0. The chosen Fourier modes have strictly negative J eigenvalues, so their residue contributions at theta = 0 have the same sign. Selecting ell = ceil((6j+2)/tau) gives the claimed factorial lower bound and zero radius of convergence of the residual trace. This contradicts joint holomorphy of U. Reflection intertwines the specified projections on all even degrees and preserves the second-wall trace for alpha = 2pi/3. The conclusion is correctly restricted to the specified inverse on arbitrary analytic zero-wall data. No external-paper or fact-graph citations require checking, and no hard-prohibition violations, critical errors, or gaps were found.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}

codex
{
  "verification_report": {
    "summary": "The proof is correct and the statement is self-contained. Sequential verification confirms the polynomial right inverses and resonant projections, the zero-wall property, and existence and uniqueness of the formal inverse. The harmonic extension and the displayed beta-integral calculation establish the radial trace transform and its formal inverse. The complement condition yields the scalar projected equation; its Euler-factor cancellation and explicit right-hand side give precisely recurrence (D9) and residue formula (D13). The induction bounds the entire recurrence remainder and proves 6^j(j!)^3 <= (-1)^j v_j <= 11^j(j!)^3 for every j >= 0. The chosen Fourier modes have strictly negative J eigenvalues, so their residue contributions at theta = 0 have the same sign. Selecting ell = ceil((6j+2)/tau) gives the claimed factorial lower bound and zero radius of convergence of the residual trace. This contradicts joint holomorphy of U. Reflection intertwines the specified projections on all even degrees and preserves the second-wall trace for alpha = 2pi/3. The conclusion is correctly restricted to the specified inverse on arbitrary analytic zero-wall data. No external-paper or fact-graph citations require checking, and no hard-prohibition violations, critical errors, or gaps were found.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
tokens used
42,050
{
  "verification_report": {
    "summary": "The proof is correct and the statement is self-contained. Sequential verification confirms the polynomial right inverses and resonant projections, the zero-wall property, and existence and uniqueness of the formal inverse. The harmonic extension and the displayed beta-integral calculation establish the radial trace transform and its formal inverse. The complement condition yields the scalar projected equation; its Euler-factor cancellation and explicit right-hand side give precisely recurrence (D9) and residue formula (D13). The induction bounds the entire recurrence remainder and proves 6^j(j!)^3 <= (-1)^j v_j <= 11^j(j!)^3 for every j >= 0. The chosen Fourier modes have strictly negative J eigenvalues, so their residue contributions at theta = 0 have the same sign. Selecting ell = ceil((6j+2)/tau) gives the claimed factorial lower bound and zero radius of convergence of the residual trace. This contradicts joint holomorphy of U. Reflection intertwines the specified projections on all even degrees and preserves the second-wall trace for alpha = 2pi/3. The conclusion is correctly restricted to the specified inverse on arbitrary analytic zero-wall data. No external-paper or fact-graph citations require checking, and no hard-prohibition violations, critical errors, or gaps were found.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
