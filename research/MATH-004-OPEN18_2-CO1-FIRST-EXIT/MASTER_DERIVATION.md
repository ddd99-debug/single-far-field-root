# Master derivation

## 1. Statement audit before proof search

The authority fixes \(k>0\), \(d\in\mathbb S^2\), and the incident field

\[
p_d(x)=e^{ikd\cdot x}
\]

with coefficient one. Let

\[
\overline{D_-}\Subset D_+,\qquad
\Gamma_\pm=\partial D_\pm,\qquad
\Omega=D_+\setminus\overline{D_-}.
\]

The normals \(\nu_\pm\) point out of \(D_\pm\) into their physical exteriors.
Consequently the shell outward normal is

\[
n_\Omega=-\nu_-\quad\text{on }\Gamma_-,
\qquad
n_\Omega=\nu_+\quad\text{on }\Gamma_+.
\]

Put

\[
X_+=H^{-1/2}(\Gamma_+;\mathbb C),\qquad
Y_+=H^{1/2}(\Gamma_+;\mathbb C),
\]

and

\[
E=E_k(\Omega)
=\{\phi\in H_0^1(\Omega):(\Delta+k^2)\phi=0\},
\qquad
T_+\phi=\partial_{\nu_+}\phi|_{\Gamma_+}.
\]

PRE-N2 means only

\[
\dim_{\mathbb C}E=2.
\]

It does not mean collision, does not identify a basis of \(E\) with a
physical field and its conjugate, and does not restrict a later feature rank
to one or two.

The issue first introduces the physical field for \(D_-\):

\[
U_-=U_{D_-}=p_d+u_-^s,\qquad
(\Delta+k^2)U_-=0\text{ in }D_-^e,\qquad
U_-|_{\Gamma_-}=0,
\]

where \(u_-^s\) is classical Sommerfeld outgoing. Its phrase “the exact
physical outer-wall Neumann trace induced by the coefficient-one total field
for \(D_-\)” therefore has the literal value

\[
\widetilde q:=\partial_{\nu_+}U_-|_{\Gamma_+}\in X_+.
\tag{1.1}
\]

This provenance must be checked before importing any historical membership
equivalence.

## 2. Imported bridge and historical endpoint

The merged G-001--G-004 bridge is used without re-proving it. In its proper
scope it gives the common-unbounded-exterior equality and the real/complex
multiplicity lower bound for a genuine far-field collision. It does not
supply collision for a PRE-N2 pair.

ROUND013 equation (18.2) leaves open the existence of a strict-nested,
symmetry-neutral, coefficient-one collision with
\(\dim_{\mathbb C}E=2\). “Symmetry-neutral” retains the ROUND013 meaning:
an accidental doublet with no protecting common symmetry, or an accidental
crossing on which the common symmetry acts trivially on both branches. It is
not weakened to “not a sphere.”

The load-bearing ROUND027 statements are as follows. Let

\[
S_\Omega:X_+\longrightarrow Y_+
\]

be its shell Schur operator. Then

\[
T_+:E\overset{\cong}{\longrightarrow}\ker S_\Omega.
\tag{2.1}
\]

ROUND027 does **not** use (1.1) in its physical residual theorem. It defines
the distinct density

\[
q^+:=\partial_{\nu_+}U_+|_{\Gamma_+},
\qquad U_+=U_{D_+}=p_d+u_+^s,
\tag{2.2}
\]

which is the coefficient-one physical trace for scattering by the outer
obstacle. Exterior Green representation and boundary Cauchy uniqueness give

\[
S_+q^+=p_d\quad\text{in }D_+,
\]

and hence the two correctly sourced identities

\[
V_{++}q^+=p_d|_{\Gamma_+},
\qquad
V_{-+}q^+=p_d|_{\Gamma_-}.
\tag{2.3}
\]

Combining (2.3) with Poisson descent yields

\[
S_\Omega q^+
=p_d|_{\Gamma_+}-P_{+-}p_d|_{\Gamma_-}
=U_-|_{\Gamma_+}.
\tag{2.4}
\]

Let

\[
f:=U_-|_{\Gamma_+}\in Y_+.
\tag{2.5}
\]

Equations (2.1) and (2.4), followed by exterior Dirichlet uniqueness, give the
historical exact fork

\[
q^+\in T_+E
\iff S_\Omega q^+=0
\iff f=0
\iff A_-=A_+.
\tag{2.6}
\]

Every arrow in (2.6) is pre-collision. The only physical trace in it is
\(q^+\), not \(\widetilde q\).

## 3. New route-local provenance identity

Define the outgoing exterior Dirichlet-to-Neumann map at the fixed \(k\),

\[
\Lambda_+^+:Y_+\longrightarrow X_+,\qquad
\Lambda_+^+g
=\partial_{\nu_+}v_g|_{\Gamma_+},
\tag{3.1}
\]

where \(v_g\) is the unique outgoing solution in \(D_+^e\) with
\(v_g|_{\Gamma_+}=g\). The derivative uses the same obstacle normal as
\(T_+\). The exterior Dirichlet problem is unique for real \(k>0\), so (3.1)
does not require an interior nonresonance assumption.

In \(D_+^e\), the incident fields in \(U_-\) and \(U_+\) cancel. Thus

\[
v:=U_--U_+=u_-^s-u_+^s
\]

is outgoing and has trace

\[
v|_{\Gamma_+}=U_-|_{\Gamma_+}-0=f.
\]

By (3.1),

\[
\partial_{\nu_+}v|_{\Gamma_+}=\Lambda_+^+f.
\]

Using (1.1) and (2.2) gives the exact trace-transfer formula

\[
\boxed{\widetilde q-q^+=\Lambda_+^+f.}
\tag{3.2}
\]

Apply \(S_\Omega\) and use (2.4):

\[
\boxed{
S_\Omega\widetilde q
=(I+S_\Omega\Lambda_+^+)f.
}
\tag{3.3}
\]

The types in (3.3) are

\[
f\in Y_+
\xrightarrow{\ \Lambda_+^+\ }X_+
\xrightarrow{\ S_\Omega\ }Y_+.
\]

No Gramian, collision basis, or unknown-residual-built separator is involved.

From (2.1) and (3.3), the issue's literal membership condition is exactly

\[
\boxed{
\widetilde q\in T_+E
\iff
(I+S_\Omega\Lambda_+^+)f=0.
}
\tag{3.4}
\]

The issue states that the left side of (3.4) implies \(f=0\). Fiberwise, for
each admissible PRE-N2 pair and its own boundary spaces and operators, that is
the zero-fiber assertion

\[
(I+S_\Omega\Lambda_{D_+}^+)f_{D_-,D_+}=0
\Longrightarrow f_{D_-,D_+}=0.
\tag{3.5}
\]

It is neither (2.6) nor a supplied theorem or assumption in the issue.

## 4. Independent mixed-boundary derivation

The defect can be found without layer potentials. Suppose the literal
membership in (3.4) holds. By definition of \(T_+E\), there is
\(\phi\in E\) such that

\[
T_+\phi=\widetilde q.
\tag{4.1}
\]

Define

\[
h:=U_-|_\Omega-\phi.
\tag{4.2}
\]

Both summands solve Helmholtz in the shell, so

\[
(\Delta+k^2)h=0\quad\text{in }\Omega.
\tag{4.3}
\]

On the inner wall, both \(U_-\) and \(\phi\) vanish:

\[
h|_{\Gamma_-}=0.
\tag{4.4}
\]

On the outer wall, (1.1) and (4.1) give

\[
\partial_{\nu_+}h|_{\Gamma_+}=0.
\tag{4.5}
\]

The Dirichlet trace of \(h\) on the outer wall is

\[
h|_{\Gamma_+}=U_-|_{\Gamma_+}=f,
\tag{4.6}
\]

because \(\phi|_{\Gamma_+}=0\). Thus nonzero \(f\) is exactly a nonzero outer
trace carried by a member of the mixed space

\[
M_{DN}(\Omega;k):=
\{h\in H^1(\Omega):(\Delta+k^2)h=0,\quad
h|_{\Gamma_-}=0,\quad
\partial_{\nu_+}h|_{\Gamma_+}=0\}.
\tag{4.7}
\]

If \(M_{DN}(\Omega;k)=\{0\}\), then (4.2)--(4.6) do imply \(f=0\).
Thus one sufficient added hypothesis for the literal fork is

\[
k^2\notin
\sigma_{DN}(\Omega;\Gamma_-\mathrm{D},\Gamma_+\mathrm{N}).
\tag{4.8}
\]

But PRE-N2 assumes a two-dimensional **Dirichlet--Dirichlet** eigenspace and
contains no mixed-spectrum hypothesis. The two spectral problems are
different, and no relation excluding (4.8) is supplied. Boundary Cauchy
uniqueness also does not apply: (4.4) and (4.5) are imposed on different
boundary components.

This derivation does not assert that every mixed mode is realized by a
coefficient-one physical residual. It proves the narrower audit finding: the
claimed unconditional converse is not the ROUND027 residual theorem and is
not established by the issue's hypotheses. A new fiberwise physical
zero-remainder theorem could in principle establish it; mixed nonresonance is
one sufficient, but not necessary, alternative.

## 5. Why collision does not repair the pre-collision definition

If a collision already holds, \(f=0\). Equation (3.2) then gives

\[
\widetilde q=q^+,
\]

and \(U_-|_\Omega\in E\), so both traces belong to \(T_+E\). Thus

\[
\text{collision}\Longrightarrow
\widetilde q\in T_+E
\]

is valid.

The reverse step cannot use \(\widetilde q=q^+\), because (3.2) shows that this
equality is equivalent to \(\Lambda_+^+f=0\). Exterior uniqueness then forces
\(f=0\), which is the collision conclusion itself. Substituting \(q^+\) for
\(\widetilde q\) before membership is therefore circular.

## 6. Exact repair alternatives

There are three mathematically distinct repairs.

1. **Restore ROUND027 provenance.** Define

   \[
   q_{+,d}:=\partial_{\nu_+}U_{D_+}|_{\Gamma_+}.
   \]

   Then (2.6) is the exact PRE-N2 fork, without a mixed nonresonance
   assumption.

2. **Retain the \(D_-\) trace and add (4.8).** This sufficient repair narrows
   OPEN-18.2 and is not authorized by Issue #78.

3. **Use the full outer Cauchy pair.** Require

   \[
   \bigl(U_-|_{\Gamma_+},
   \partial_{\nu_+}U_-|_{\Gamma_+}\bigr)
   \in
   \{(0,T_+\phi):\phi\in E\}.
   \]

   Its first component directly imposes collision, so it is not the advertised
   one-trace membership detector.

Issue #78 was declared complete authority. Choosing any repair would alter
that authority. The permitted outcome INPUT_INVALID is therefore forced.

## 7. Consequences and non-consequences

Proved in this round:

- the trace provenance mismatch;
- the typed transfer identity (3.2);
- the literal Schur residual identity (3.3);
- the mixed-DN remainder (4.2)--(4.7);
- the exact hypothesis that would rescue the literal converse.

Not proved or claimed:

- a nonzero physically attained element of the mixed-DN trace space;
- a symmetry-neutral PRE-N2 collision or its nonexistence;
- a linear separator for the corrected \(D_+\)-trace problem;
- the fiberwise physical zero-remainder assertion (3.5);
- UA-GLOBAL-001 or terminal uniqueness;
- any target counterexample.

The corrected problem retains the MATH-003 first open arrow
CO1-ANN-AFFINE-SEPARATOR. The literal problem would instead first require
the narrower operational arrow

~~~text
LITERAL-QMINUS-PHYSICAL-ZERO-FIBER:
for each admissible PRE-N2 pair, its own physical residual f satisfies
(I + S_Omega Lambda_Dplus) f = 0 only if f = 0.
~~~

This is the exact unsupplied converse of the literal membership equation, not
a claimed new checkpoint arrow. The genuinely new route-local result is the
DtN transfer identity (3.2)--(3.4), which shows why the historical
\(q^+\)-membership equation cannot simply be relabeled with \(\widetilde q\).
