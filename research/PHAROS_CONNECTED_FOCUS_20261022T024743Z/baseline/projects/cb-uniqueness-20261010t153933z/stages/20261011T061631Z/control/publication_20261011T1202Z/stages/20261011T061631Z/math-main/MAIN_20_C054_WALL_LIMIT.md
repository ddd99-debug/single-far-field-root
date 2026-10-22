# The exact wall limit of the C054 interior-source control

Main exposed derivation,2026-10-11T11:49UTC. UNVERIFIED.
This compares two actual kernels, without adding balls, changing the
obstacle, constructing a new reference, or reopening any human-closed
construction. It supplies no new fact or submission and does not replace
the current N source-moment endpoint by pointwise controllability.

## Sources actually inspected

Original C054 carrying P.md at fixed35219379611d7b9d278a77239e939e99072511fc,
continuation_054/phase044/native_phase_044, sections1--10 and AppendixF:
sections1--6 were displayed with one truncated combined output, followed
by targeted completion recorded in the reading ledger. C054's mechanism
uses K_x(z)=U(z)G(x,z) as z ranges over an OPEN FLUID SET. Analytic
continuation in z and its oscillatory outgoing-times-plane asymptotic
give real span C. Its physical realization uses small additional balls
and a solved complete layer system. Those changes do not preserve the
original data or CB connectivity and are not applied here.

Accepted ccec61f8b1a236b2 instead supplies the existing-wall real shape
kernel q(y)P(x,y), q=partial_nu U and P(x,y)=partial_nu_y G(x,y).
Its actual control is v_h(x)=-integral h(y)q(y)P(x,y)dS_y with h real.
The two source spaces are different. Native fact/GM searches found these
antecedents and no accepted wall-limit transfer theorem.

## 1. Full normal expansion on the actual original wall

Fix a fluid target x away from a chosen collar of the inner wall. Let
n>=0 be signed distance into that own fluid, with y a coordinate on
the original wall. Write the exact operator

 L=partial_n^2+H(y,n)partial_n+Delta_(Gamma_n)+k^2,
 H=partial_n log J_n.

Both U(y,n) and G(x,(y,n)) solve L=0 on this collar and have zero
wall value. Let H0=H(y,0), H1=partial_n H(y,0), and set
C=H0^2-H1-k^2. Differentiating the actual PDE at n=0 gives

 U_n=q, U_nn=-H0 q, U_nnn=Cq-Delta_Gamma q,
 G_n=P, G_nn=-H0 P, G_nnn=CP-Delta_Gamma P.               (1)

In the third derivative, the derivative of the tangential operator
acting on the zero wall value is zero; its action on the first normal
trace is exactly Delta_Gamma q or Delta_Gamma P. No metric coefficient
has been frozen away. Taylor multiplication therefore gives

 U(y,n)G(x,(y,n))
  =n^2 qP-H0 n^3 qP
   +n^4{(7H0^2/12-H1/3-k^2/3)qP
                   -(q Delta_Gamma P+P Delta_Gamma q)/6}
   +O(n^5),                                                (2)

locally in every fixed number of y derivatives, since the actual
fields and the original wall are smooth and x is separated. This is
a finite real Taylor formula, not a claimed convergent normal series
at a merely smooth wall. All original q and Green factors remain.

## 2. The first possible independent quadrature

Suppose, as a diagnostic hypothesis at this SAME target x, the complete
existing-wall kernel has real rank one: for one constant phase phi,

                 f(y)=exp(-i phi)q(y)P(x,y) is real.        (3)

No assertion is made that this occurs at the given wall or a critical
outer point. Then the n^2 and n^3 coefficients in(2) have that same
phase. Using Delta(qP)=q Delta P+P Delta q+2 grad q.grad P,
the imaginary part of the n^4 coefficient after rotating by exp(-i phi)
is exactly

              (1/3) Im[exp(-i phi) grad q.grad P].          (4)

Thus the interior-source span does not collapse to its second normal
coefficient by a formal limit. On a patch where q=R exp(i theta) is
nonzero, R>0, (4) can also be written

       (1/3)[grad theta.grad f-2f grad log R.grad theta]
             =(R^2/3) grad theta.grad(f/R^2).              (5)

Indeed exp(-i phi)P=f/q; expanding grad q.grad(f/q) proves(5).
Formula(4) is the undivided version and remains meaningful at zeros
of q. A local phase theta is used only for(5), never imposed globally.

If(4) is nonzero somewhere, an independent quadrature is present in
the full interior kernel already at fourth normal order. This is a
conditional diagnostic, not a constructed physical instance. It cannot
be inserted as a new real boundary speed: h samples qP, while(4)
contains coupled tangential derivatives of both factors. Integrating
by parts against real speeds does not identify these two operations.

If(4) vanishes, the subsequent normal coefficients still need analysis.
C054's actual open-fluid span rules out a fixed phase on an entire
open fluid set, but it does not say which finite coefficient must break
it at a smooth wall. In particular this note does not convert a flat
normal Taylor remainder into zero by analyticity across that wall.

## 3. Relevance to the actual N endpoint

For x on the strict outer wall, separation from the inner wall makes
all preceding kernels legitimate. Pointwise rank-two improvement, even
if proved, would still not establish that the real complete-divisor
moments M_j annihilate the GLOBAL phase kernel H0. The latter requires
one h satisfying the full outer phase equation, not separate pointwise
choices of h. Therefore neither C054's interior source mechanism nor
this normal expansion closes the current N remainder or original-pair
consumer. The explicit new interface is(4), with all source factors;
there is no permission to delete it, choose new source strengths, add
components or connect them by material tubes.

C029's inspected general criterion needs zero-free actual exterior and
lambda2 of the reference greater than k^2. C043 phase031/032, both fully
read by main, retain respectively the small-capacity hypothesis and the
actual nested-pair sequence with its nonzero limiting inner and outer
sources. No equal-data path from the fixed original pair to either
criterion has been supplied. These alternatives remain scoped inputs,
not unexamined substitutes for the missing source estimate.
