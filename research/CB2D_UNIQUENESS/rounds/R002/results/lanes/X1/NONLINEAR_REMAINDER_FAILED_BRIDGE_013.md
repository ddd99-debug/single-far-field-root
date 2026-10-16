# Nonlinear flat comparison: exact remainder and a failed reflection estimate

Round R002, role X1, RH_MODE=RETHLAS_ONLY. Complete conditional attempt and its first false bridge. The existence of an analytic reference with the actual jets is NOT assumed for the original problem.

## Conditional setting

Suppose, only for this diagnostic, that an analytic reference pair u_0,v_0 exists with the same infinite vertex jets as the actual pair u,v, and that its two common zero arcs have analytic Schwarz germs S_j^0. Put a=u-u_0, b=v-v_0. Draft 011 gives legal holomorphic flat data f,g for a=Im T f, b=Im T g on the actual fluid union. Let R_j(z) denote the analytic extension of the reference normal-derivative quotient along reference wall j, as in draft 008.

At a nonzero reference wall point use smooth normal coordinates (s,t), with t=0 the reference wall, and write the actual wall as t=eta(s). Flat equality of jets implies eta is flat, by the implicit function theorem with partial_n u_0 of finite order s^(m-1). More explicitly, for sufficiently small s!=0,

    |eta(s)| <= C |s|^(1-m) |a(s,eta(s))|.                (13.1)

The reference quotient r_0=v_0/u_0 is analytic in a thin neighborhood of that regular wall branch after cancelling its common zero factor. Its wall trace is R_j, and partial_n r_0=0 at t=0 by div(u_0^2 grad r_0)=0.

## Exact nonlinear boundary identity

On the actual wall, u=v=0, hence

    b(z)=r_0(z) a(z),    z=(s,eta(s)).                    (13.2)

Define the holomorphic flat function

    H_j(z)=T_(S_j^0) g(z)-R_j(z) T_(S_j^0) f(z).

Let D_j=T_(S_j^0)-T_(bar z), where the latter is the physical transmutation value. Directly taking imaginary parts and using (13.2) gives the EXACT identity on the actual wall

    Im H_j
      = Im[D_j g-R_j D_j f]
         +(r_0-Re R_j)a
         -(Im R_j) Re(T f).                              (13.3)

Since S_j^0(z)-bar z=O(eta), Im R_j(z)=O(eta) times a finite-order coefficient, and r_0(z)-Re R_j(z)=O(eta^2) times such a coefficient, the right side is at least quadratic in the flat perturbation after (13.1). The constants may have fixed polynomial losses in |s| because the reference normal derivative vanishes at the switch. Every such loss is absorbed by flatness.

Equation (13.3) is not Im H_j=0. Thus the exact Schwarz step of drafts 006--008 does not transfer simply by saying that nonlinear terms are higher order. One needs an estimate or another uniqueness theorem for this nonlinear boundary system.

## Failed proposed bridge

A tempting bridge would be a bounded inverse to the flat Schwarz reflection condition, for example

    ||H||_(N,upper half-disc)
       <= C_(N,r) ||Im H||_(N,complete real diameter),    (13.4)

for all holomorphic H smooth and flat at the vertex. It would convert the quadratic right side of (13.3) into a contraction.

Claim (13.4) is FALSE, even on a straight half-disc.

### Exact counterexample to the intermediate estimate

Fix 0<beta<1, for example beta=1/2. On 0<arg z<pi choose the standard branch z^(-beta), and set

    psi(z)=exp[-exp(i beta pi/2) z^(-beta)],
    H_L(z)=psi(z) exp(-i L z),    L>0.

The real part of exp(i beta pi/2) z^(-beta) is at least
cos(beta pi/2)|z|^(-beta)>0 on the closed upper half-plane. Therefore psi and every derivative are flat at 0, uniformly over the closed half-disc. Each H_L has the same regularity and flatness.

On the complete real diameter, |exp(-i L x)|=1. Hence for every fixed integer N,

    sup_(0<|x|<r) |Im H_L(x)|/|x|^N
       <= sup_(0<|x|<r) |psi(x)|/|x|^N < infinity,

with a bound independent of L. At the fixed interior point z=i r/2, however,

    |H_L(i r/2)|=(exp[-(r/2)^(-beta)]) exp(L r/2),

which diverges exponentially with L. This disproves (13.4) for every fixed r and N. The counterexample concerns a holomorphic boundary estimate only; it is not a Helmholtz two-curve or physical-scattering counterexample.

## What this attempt establishes and what remains

The first nonlinear remainder can be written exactly and is quadratic with finite polynomial losses, conditional on an analytic reference. The elementary contraction based on a bounded inverse of one Schwarz condition fails. A coupled estimate using BOTH walls, a suitable Carleman inequality, or another genuinely nonlinear continuation mechanism is required. This calculation neither proves nor refutes such a coupled estimate.

There is an earlier independent obligation for the original actual pair: constructing a convergent analytic reference with its jets. No formal series or Borel extension is substituted for that obligation.

## Dependencies and reproducibility

Use the analytic reference quotient from draft 008, legal transmutation from draft 011, and the regular-arc quotient calculation from draft 003. Expand the imaginary part to verify (13.3). The counterexample follows from the displayed elementary exponential bounds and needs no numerical computation. All failure statements are scoped to the specified intermediate estimate.

