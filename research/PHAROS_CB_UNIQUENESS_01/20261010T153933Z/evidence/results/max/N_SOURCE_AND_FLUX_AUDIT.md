# Strict-nesting source and all-order Green audit

Execution backend: PHAROS. Author: max. This file reconstructs old interfaces; it is not an accepted fact and not a new uniqueness result. The original CB/SC target is unresolved. Historical inputs: task_packet/RESEARCH_REVIEW §§4--5; R037 §§4--5; R024--R027. None is a fact predecessor.

## Geometry and normalization

Fix k>0 and d in S^2 before choosing obstacles; p(x)=exp(ik d.x) has coefficient one. Let D_- and D_+ satisfy the full CB hypotheses in PROBLEM.md and closure(D_-) compactly contained in D_+. Put Gamma_±=boundary D_±, G_±=R^3\closure(D_±), Omega=D_+\closure(D_-), and E=ker(-Delta_{Omega,D}-k^2) over C. Both walls and every resonant mode remain.

Omega is connected. For x in Omega, connectedness and openness of G_- give a path from x to a point outside a large ball containing D_+. Up to its first crossing of Gamma_+, it lies in Omega. A terminal piece of that path lies in an interior collar of Gamma_+. Compact strict separation permits this collar to avoid closure(D_-). The collar is connected because Gamma_+ is connected. Thus every shell component meets the same connected collar. This uses the whole connected outer boundary and the connected own exterior of D_-; no component is discarded.

The shell has smooth disjoint boundary components. Dirichlet elliptic regularity makes every v in E smooth up to both walls. E is finite dimensional, with all its real eigenspace complexified. An elementary compactness proof uses integral|grad v|^2=k^2 integral|v|^2 and compact embedding H_0^1(Omega)->L^2(Omega): an infinite L^2-orthonormal family in E would be H^1-bounded and could not have an L^2-convergent subsequence.

All nu_± point from the corresponding material toward its own exterior. The shell outward normal is nu_+ on Gamma_+ and -nu_- on Gamma_-.

## N0, including the weak gluing direction

Let U_±=p+s_± be the actual sound-soft exterior solutions, with outgoing s_±. Define Lambda_+^out as outgoing exterior Dirichlet-to-Neumann map with the material-outward nu_+, and
 q_+[p]=partial_nu p-Lambda_+^out(p|Gamma_+),
 N_+v=partial_nu_+ v|Gamma_+
with the latter trace taken from the shell. Then
 F_-=F_+  iff  q_+[p] is in N_+ E.                       (N0)

For necessity, Rellich applied to s_--s_+ gives equality outside a large sphere. Unique continuation in connected G_+ gives U_-=U_+ throughout G_+. The shell restriction v=U_-|Omega is zero on Gamma_- and Gamma_+, and its outer derivative equals q_+[p]. It is nonzero: otherwise unique continuation in G_- would force U_-=0 there, inconsistent with unit plane incidence plus an outgoing field.

For sufficiency, suppose v in E has outer normal q_+[p]. Define u=v in Omega and u=U_+ in G_+. The zero traces on both sides of Gamma_+ agree, so u is H^1 locally across that wall. Green's formula for a compactly supported test function has outer-shell interface term q_+[p], and exterior-region term -q_+[p]; these cancel. There is no value jump. Thus (Delta+k^2)u=0 weakly in G_-; interior elliptic regularity then makes it a genuine smooth solution across Gamma_+. It is zero on the entire Gamma_-, and u-p is outgoing because outside D_+ it equals s_+. Exterior Dirichlet uniqueness identifies it with U_-. This argument never extends the material-zero fields globally as H^2.

## Whole-interior source condition and its sign

Use Phi_k(x)=exp(ik|x|)/(4pi|x|), with (Delta+k^2)Phi_k=-delta, and S_+q=integral_Gamma+ Phi_k(x-y)q(y)dS_y. For the mathematical zero extension W_+=1_{G_+}U_+, one has
 (Delta+k^2)W_+=q_+[p] delta_Gamma+,
 W_+-p=-S_+q_+[p].
The latter follows either by the exterior Green representation or by subtracting the two outgoing distributional solutions. Hence
 S_+q_+[p]=p throughout D_+.                              (S)

Conversely, if S_+q=p throughout D_+, then by continuity of the single layer u=p-S_+q has zero exterior boundary trace. It is the actual U_+ by outgoing uniqueness. The jump relation in the same normal is
 partial_nu^ext S_+q-partial_nu^int S_+q=-q.
Since the interior derivative of S_+q equals partial_nu p, the exterior derivative of u equals q. Thus q=q_+[p]. The full-interior equality is essential: boundary equality alone leaves possible interior Dirichlet eigenfunctions.

Combining this with N0 gives the phase-sensitive condition
 A v:=S_+N_+v=p throughout D_+.                          (SC)
A is injective on E. If Av=0 in D_+, then the layer has zero boundary trace and its outgoing exterior is zero. Its normal jump gives N_+v=0. Zero outer Cauchy data, weak extension by zero across Gamma_+, and unique continuation on connected Omega give v=0. This is a useful property of the exact source map; it does not exclude p from its finite-dimensional image.

## Fixed-order polynomial Green identities

For a complete closed wall Gamma with material-outward normal let
 B_Gamma(f,g)=(1/(2i)) integral_Gamma [conjugate(f)partial_nu g-g partial_nu conjugate(f)].
Set X_j=-(i/k)partial_j and ell_v(P)=B_Gamma+(v,P(X)v).

For smooth Helmholtz solutions f,g in a collar, the Green current has zero divergence. Move Gamma_+ a small distance into Omega to a complete parallel surface Sigma with a two-sided collar in Omega. Every fixed derivative of v is smooth there and solves Helmholtz. A sufficiently small rigid translation of Sigma stays in that collar. Conservation of the Green current under this isotopy implies
 B_Sigma(partial_j f,g)+B_Sigma(f,partial_j g)=0.
Because the first slot is conjugate linear, X_j is formally selfadjoint for this pairing. Applying this finitely many times and returning the flux to Gamma_+ gives, for arbitrary finite complex polynomials P,Q,
 B_Gamma+(P(X)v,Q(X)v)=ell_v(conjugate(P)Q).              (G1)
Also
 ell_v((|omega|^2-1)P)=0,  ell_v(1)=0.                   (G2)
The first is the Helmholtz equation and the second is v=0 on Gamma_+. Hermitian symmetry gives ell_v(conjugate(P))=conjugate(ell_v(P)).

No derivative is asserted to preserve E. No constant here is uniform in the polynomial degree. Smoothness supplies all fixed jets, not a measure representation.

Applying Green's identity across the whole shell gives, for every P,Q,
 B_Gamma+(P(X)v,Q(X)v)=B_Gamma-(P(X)v,Q(X)v),             (G3)
where Gamma_- uses nu_- pointing into the shell. The whole inner zero wall implies ell_- (1)=0, and (G3) transfers the complete functional without a sign reversal. It does not supply a new positive or negative bound for its high-order moments.

For example the degree-one identity is
 ell_v(omega_j)=(1/(2k)) integral_Gamma+ nu_{+,j}|N_+v|^2.
The same vector equals its inner-wall counterpart. This is force conservation, not a condition forcing zero tangential drift in the abstract functional.

## Physical FF4 calculation

If (SC) holds, N0 glues v to U_+ across Gamma_+, so every fixed finite jet agrees. Move the Green flux to a large sphere. Use FF4,
 s(r theta)=exp(ikr)F(theta)/(4pi r)+O(r^-2),
and c_k=k/(16pi^2). Differentiating a fixed enclosing-sphere Green representation justifies differentiated asymptotics for every fixed polynomial.

The scattered-scattered part equals
 c_k integral conjugate(P(omega))Q(omega)|F(omega)|^2 d omega.
The plane-plane part is zero since its current is k d times a constant and the integral of d.nu on a closed surface is zero.

For an outgoing Helmholtz field w with FF4 far field F_w, exterior Green representation gives exactly
 integral_S_R [conjugate(p)partial_r w-w partial_r conjugate(p)]=-F_w(d).
For w=Q(X)s, F_w(d)=Q(d)F(d). Thus
 B(p,s)=iF(d)/2,  B(s,p)=-i conjugate(F(d))/2.
Together the two cross terms equal
 -Im F(d) conjugate(P(d))Q(d).
Taking P=Q=1 and using the zero complete wall gives the FF4 optical theorem
 Im F(d)=c_k integral |F|^2.
Consequently
 ell_v(f)=c_k integral [f(omega)-f(d)]|F(omega)|^2 d omega. (G4)
All phases needed for (SC) were used to identify the physical field, but G4 itself retains only |F|^2. F is nonzero: Rellich plus zero far field would make s=0, incompatible with p's nonzero value on a nonempty entire wall.

The signed measure in (G4) is
 c_k |F|^2 d omega-c_k ||F||_2^2 delta_d.
It has a strictly negative atom at d, while the remaining density is smooth and nonnegative. The detector P_N=t^N has
 ell_v(P_N)->-c_k||F||_2^2<0.
Its integral positive-density term tends to zero by dominated convergence. The full uniform bound is
 |ell_v(f)|<=2c_k||F||_2^2 ||f||_infinity.

## What the atom probe does and does not settle

The separate candidate CONDITIONAL_POSITIVITY_STATEMENT/PROOF classifies every Hermitian ell with (G2) and ell(|R|^2)>=0 for R(d)=0. It is submitted independently because the abstract theorem does not require this PDE audit as a predecessor. Its precise implication for the probe, after acceptance, is that all-order positivity and bounded detectors still allow a tangent derivative at d; full uniform boundedness permits the exact negative atom, rather than excluding it. The explicit abstract drift example is not asserted to arise from a legal shell.

Thus the first unproved shell-specific arrow is still:
  (two complete zero walls + full complex source (SC))
  -> an extra restriction excluding the physical coefficient vector.
Equations (G1)--(G4), finite-dimensionality of E, and the detector limit do not supply that extra restriction. The proposed universal no-atom statement for actual legal shells has not been proved or refuted.

CB enters shell connectedness and the exact whole-wall setup. The new abstract classification itself uses neither CB nor the second wall. It excludes no new original obstacle pair.

