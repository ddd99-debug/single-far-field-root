# Complete actual shape evolution: finite-return audit

Worker stage11n; execution_backend: PHAROS; 2026-10-21.
AUTHOR DERIVATION — UNVERIFIED. This is the bounded probe requested in TASK.md.
No fact_submit is authorized or made. The formulas below belong to one
calculation, not to newly accepted facts. Its finite-process consumers do
not establish a new fixed-plane exclusion.

## Objects and scope

Fix k>0 and d in S², and retain p(x)=exp(ik d·x), coefficient one.
Let D_t, 0≤t≤T, be an explicitly given smooth isotopy of nonempty bounded
open obstacles, with complete compact embedded one-sided smooth boundaries
Γ_t and connected complete own exteriors G_t=R³\closure(D_t).
The embeddings Φ_t:Γ_0→Γ_t extend to ambient diffeomorphisms equal to the
identity outside one ball. They are C² in t and smooth in space; all
regularity statements are local in this class. For formulas involving
higher time derivatives, assume the corresponding time smoothness.

Write V=hν+τ, where ν points from material into its exterior, h is real,
and τ is tangential. Put H=div_Γ ν; a sphere has H=2/R. Dot means the
material derivative after pullback by Φ_t. The induced area is
dS_t=j_t dS_0, with j_t>0. Write T_τ f=τ·∇_Γ f and M_a for multiplication
by a. Surface differential operators below are those of the current
whole Γ_t, pulled to Γ_0 when used in an operator equation.

P_t f is the outgoing solution of (Δ+k²)u=0 in ALL G_t with complete
Dirichlet trace f, and Λ_t f=∂_ν P_t f is the SCALAR outgoing DtN.
The pulled scalar operator is
\[
 \widetilde\Lambda_t f
   =[\Lambda_t(f\circ\Phi_t^{-1})]\circ\Phi_t .
\]
The actual total field and source are
\[
 U_t=p-P_t(p|_{\Gamma_t}),\qquad
 q_t=\partial_\nu U_t=\partial_\nu p-\Lambda_t(p|_{\Gamma_t}).
\]
An occurrence of Λ without a tilde in a material equation means this
pulled scalar operator; it never means the reference-area density.

## A. Local coupled interface

For pure normal pullback, τ=0, the author calculation gives
\[
 \dot q=-\Lambda(hq)-Hhq,                                      \tag{1}
\]
\[
 \dot{\widetilde\Lambda}
 =-\Lambda M_h\Lambda-\operatorname{div}_\Gamma(h\nabla_\Gamma)
       -k^2M_h-M_{Hh}\Lambda .                               \tag{2}
\]
For each fixed integer s≥0, the claimed operator differentiation is in
\[
 C^1\bigl(t;\mathcal L(H^{s+2}(\Gamma_0),H^s(\Gamma_0))\bigr).
                                                                    \tag{3}
\]
For a C² path controlled in a sufficiently high fixed spatial norm
(C^{s+4} suffices in the proof's coordinate estimates), the Taylor
remainder in this operator space is O(|t-t_0|²) locally. No assertion of
a smaller derivative loss is used.

For general τ, add T_τ q to (1) and [T_τ,Λ] to (2). In particular the
normal material derivative is
\[
 \dot\nu=-\nabla_\Gamma h+(D_\Gamma\nu)\tau,                    \tag{4}
\]
not just -∇_Γ h when τ≠0. Also
\[
 \dot j=j(Hh+\operatorname{div}_\Gamma\tau).
\]

For pure normal motion set
\[
 \mathsf D=j\widetilde\Lambda,\quad Q=jq,\quad m=h/j,\quad
 \mathcal L=-j\operatorname{div}_\Gamma(h\nabla_\Gamma)-k^2jh .
\]
These are density objects on the reference area, and
\[
 \dot{\mathsf D}=-\mathsf D M_m\mathsf D+\mathcal L,\qquad
 \dot Q=-\mathsf D(mQ).                                      \tag{5}
\]
For general τ the extra term in the first equation is
j[T_τ,Λ]+j(div_Γτ)Λ, and the source equation is
\[
 \dot Q=-j\Lambda(hq)+j\operatorname{div}_\Gamma(\tau q).
                                                                    \tag{6}
\]

If instead the incident field is a differentiable entire Helmholtz
family p_t, define q_t[a]=∂_ν a-Λ_t(a|Γ_t). Equations (1) and (6)
receive respectively q_t[\dot p_t] and j q_t[\dot p_t].
The Eulerian total-field derivative then satisfies
\[
 U'_t= -P_t(hq_t)+\dot p_t-P_t(\dot p_t|_{\Gamma_t});
\]
only U'_t-\dot p_t is required to be outgoing. Fixed p is the zero-source
specialization, not an equivalence with variable incidence.

## B. The finite-process consumer and its exact reduction

Add the genuine EXTRA assumption that the given path is nested and
outward: D_s⊆D_t for s≤t, h≥0, and closure(D_0)⊂D_T. No such path is
inferred for a general CB pair or for different topologies.

Freeze the initial ACTUAL field U^0=U_0. Put on Γ_t
\[
 f_t=U^0|_{\Gamma_t},\quad n_t=\partial_\nu U^0|_{\Gamma_t},
 \quad b_t=j_t n_t .
\]
In a pure normal parametrization the complete system is
\[
 \dot f=m b,\qquad \dot b=\mathcal L f,\qquad
 b=\mathsf D f+Q .                                          \tag{7}
\]
Thus q is still the actual source of U_t, not freely prescribed Cauchy
data. Fixed-p endpoint far-field equality is equivalent to f_T=0;
also f_0=0. The exact real energy is
\[
 \frac d{dt}\operatorname{Re}\int_{\Gamma_0}\bar f b\,dS_0
  =\int_{\Gamma_t}h\left(
      |n|^2+|\nabla_\Gamma f|^2-k^2|f|^2\right)dS_t.           \tag{8}
\]
After integration, the right side equals
\[
 \int_{D_T\setminus\overline D_0}
             (|\nabla U^0|^2-k^2|U^0|^2)\,dx=0.             \tag{9}
\]
It is exactly the full-shell Green row, not an independent necessary
restriction. Every shell mode at k² remains; no spectral inverse or
projection is introduced.

The attempted fixed-plane improvement also has a precise remainder.
Let W=U^0/p, w=W|Γ_t, z=∂_ν W|Γ_t, c=d·ν, and d_τ=d-cν. Then
\[
 \dot w=hz,\quad
 \dot z=-(Hh+2ikhc)z-\operatorname{div}_\Gamma(h\nabla_\Gamma w)
                         -2ikh\,d_\tau\cdot\nabla_\Gamma w. \tag{10}
\]
Endpoint equality yields
\[
 E+R=0,\quad
 E=\int_0^T\!\!\int_{\Gamma_t}h
           (|z|^2+|\nabla_\Gamma w|^2),                     \tag{11}
\]
\[
 R=2k\int_0^T\!\!\int_{\Gamma_t}
       h\,\operatorname{Im}\{\bar w(cz+d_\tau\cdot\nabla_\Gamma w)\}.
\]
These are exactly E=∫_Ω|∇W|² and
R=2k Im∫_Ω\bar W d·∇W. The remainder is the original-plane phase
current, with no proved opposite bound. Cauchy–Schwarz gives only
|R|≤2k M^{1/2}E^{1/2}, M=∫_Ω|W|², hence E≤4k²M. It does not exclude
the actual shell field and is weaker than the ordinary shell
nonresonance test for U^0.

## C. The noncommuting-multiplier consumer

Let a,b be real smooth tests transported with the reference wall
(\dot a=\dot b=0). Define
C_a=[\mathsf D,M_a] and K_ab=[[\mathsf D,M_a],M_b]. Then
\[
 \begin{split}
 \dot K_{ab}={}&-\mathsf D M_m K_{ab}-K_{ab}M_m\mathsf D\\
 &-C_aM_mC_b-C_bM_mC_a
       -2j h\,M_{\nabla_\Gamma a\cdot\nabla_\Gamma b}.        \tag{12}
 \end{split}
\]
The quadratic commutator products have not disappeared and are not
adjoint squares. In particular there is no justified sign after
retaining them. Moreover, for every nonzero h≥0 on the same wall,
\[
 \langle\mathcal L1,1\rangle=-k^2\int_{\Gamma_t}h<0,
\]
whereas localized high-frequency tests in a patch h>0 have positive
quadratic form. Hence the local term itself is indefinite. The
calculation does not remove or divide by a zero eigenvalue.

For clarity about where the specific plane enters, define
\[
 \mathscr A=M_{p^{-1}}\Lambda M_p-ik M_c .
\]
It satisfies
\[
 \dot{\mathscr A}
  =-\mathscr A M_h\mathscr A-M_{Hh+2ikhc}\mathscr A
       -\operatorname{div}_\Gamma(h\nabla_\Gamma)
       -2ikh\,d_\tau\cdot\nabla_\Gamma .                    \tag{13}
\]
Here q/p=-\mathscr A1. The local differential part annihilates 1;
the k² potential cancels, while the imaginary drift remains. This
recovers the current R in (11), rather than a sign improvement.

## Outcome boundary

The full coupled equations have been checked at author scope; the two
proposed finite-process consumers have failed to yield a new exclusion.
This is not a theorem that no other consumer can work.

Fact bac853bef83a2581 supplies a strictly positive smoothing unitary
path with an exact delta return. This probe neither realizes that
path by obstacles nor proves that it violates a particular realizable
wall-source/DtN interface: the model has not supplied Γ,h,Λ,q with which
to test (1)–(13). Extra physical constraints are now explicit, but an
exclusion from them remains unproved.

R019's auxiliary entire incidence has a smooth remainder in addition
to a plane atom; its variable-incidence term above is retained.
Nothing here rules out all delta-plus-smooth compatibility, redoes
that construction, or substitutes the auxiliary field for p. No
general N, X, CB or SC result and no READY_FOR_GATE recommendation
are claimed.
