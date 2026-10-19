# Higher aligned contact with a nonzero mixed derivative

AUTHOR_RESEARCH. Outside both accepted packets. This is a complete proposed application of the finite corridor construction, with an explicit endpoint condition. It does not claim all higher contacts satisfy that condition.

## Statement

Let Y0=(a0,0,0), Re a0=A>0, be an original physically labelled endpoint with

P_a=P_s=P_aa=0, P_b!=0, P_as!=0.

The original a contact then has order 3 or 4. Under these assumptions the actual two-phase fields have a proposed full ambient seed at Y0, with actual tube matching and the local Q-zero label. No further curvature inequality is needed in this case. The proof below retains the original quartic, support foot, direction and both fields.

## 1. A connected actual Q/T component

Write Q as b=psi(a,s), and alpha=a-a0. Its quadratic expansion is

psi(a0+alpha,s)=c alpha s+d s^2+O((|alpha|+|s|)^3),

where c=-P_as/P_b!=0 and d=-P_ss/(2P_b). There is no alpha^2 term because P_aa=0. The actual tube function on Q has quadratic part

G2=A Re(c alpha s+d s^2)-(Im s)^2.

In the real two coordinates of alpha and two of s, its alpha block is zero and its cross block is invertible, because c!=0. A real linear shear of alpha removes the entire s-square block. The remaining form is an invertible cross form between two real 2-vectors and has signature (2,2). The exact real analytic congruence construction in ALIGNED_STRICT_FOLD_CORRIDOR.md section 1 therefore gives a connected local set Q/T. The incoming physical root lift supplies a Q-open zero germ in this set, so both actual restrictions vanish throughout it. This proves the needed zero component; no zero is inferred merely from a root formula.

## 2. One complete simple root corridor

Choose any constants 1/(2A)<p<q. Choose a sufficiently thin fixed annulus (1-h)delta<|s|<(1+h)delta with A p>(1+h)^2/2. Set b=B-s^2/(2A), |B|<q delta^2.

Seek a=a0+s z. With w=B/s^2, the root equation becomes

c z+d=w-1/(2A)+O(s),

uniformly for w in a fixed bounded disc containing all these B/s^2 and for bounded z. The error is holomorphic in (z,w,s), including s=0: every term of total degree at least three in (alpha,s) becomes divisible by s^3 after alpha=s z. At s=0 there is the single simple solution

z0(w)=[w-1/(2A)-d]/c.

Choose a bounded w disc slightly larger than needed and a fixed small-radius z disc about each z0(w). The derivative is c+O(s), and Rouche on those discs gives a unique holomorphic z=z(w,s) uniformly for all small s. Equivalently the uniform analytic implicit theorem applies because c is a fixed nonzero constant and the w closure is compact. These local solutions agree by uniqueness. Consequently

phi(B,s)=a0+s z(B/s^2,s)

is one globally holomorphic Q-root graph on the entire B-disc times annulus, with no root permutation. It has |phi-a0|=O(delta) and psi_a=c s+O(delta^2), hence is simple uniformly. Other roots are not selected or labelled by this construction.

Around each original characteristic-b step center, the same full b radius c_b delta^2 and s radius c_s delta are available. Cauchy inequalities give phi_b=O(delta^-1), phi_s=O(1), phi_ss=O(delta^-1). Thus the exact same separate Goursat coefficient bounds K_C=O(delta^-1), K_D=O(1), K_E=O(delta^-1) hold.

At B=p delta^2 the complete annulus and a fixed small a disc lie in the actual T by the exact inequality A p delta^2-|s|^2/2>0 and a fixed small perturbation of Re a. The selected root lies in the connected zero component from section 1, so its full initial graph trace is zero.

## 3. Full field corridor, Hartogs filling and physical identity

Apply sections 3-5 of ALIGNED_STRICT_FOLD_CORRIDOR.md with this graph. These sections use only the following already verified data: a full joint root-graph corridor; the displayed three derivative bounds; a complete actual initial tube band; and the actual zero trace on the selected graph. They do not use P_aa!=0 or the strict fold inequality once those data have been supplied.

For explicit scale accounting, choose fixed N, d_step=p/N small compared with c_b, and steps B_j=(p-j d_step)delta^2. At angular center s_theta the characteristic initial slice is b_j=B_j-s_theta^2/(2A). Choose a finite decreasing sequence S_j=c_j delta and fixed positive A_j, with initial polydiscs contained in the preceding actual band and 4d_step A_j/c_j^2<1/4. With B_g=4d_step delta^2, the four leading majorant contributions have sizes O(delta/A_j), O(delta/c_j), O(delta), and 4d_step A_j/c_j^2. Choose all finite constants first, then one small delta. The recurrence converges on boxes covering each next band.

The angular boxes glue on their convex intersections through the preceding field band at b=B_j-s^2/(2A). The selected root graph is globally defined and keeps its zero label by identity from that band. After finitely many steps there is one actual field on an open neighborhood of [0,p delta^2] in B times a full s annulus and a positive a disc, with finite compact bounds.

In Psi(a,B,s)=(a,B-s^2/(2A),s), the full fiber circle is paid for every base point in that connected corridor. A nonempty base core at B=p delta^2 has its entire fiber disc in the original T. The Laurent identity theorem fills the fiber disc. Open-core matching propagates down s=0, a=a0, B>0 to the final endpoint ball/T overlap. The equation and full local Q zero follow by identity. Both actual phases use this same geometry and their own original initial data.

## Scope and first remaining case

The conclusion adds only this explicit mixed higher-contact class. It does not assert P_as!=0 universally. Together with the strict-fold candidate, the unhandled aligned classes still include folds with |1-A(P_ss-P_as^2/P_aa)/P_b|<=1 and higher contacts with P_as=0. Every such possible foot remains in the original M.

The original 007 same-leaf consequence and finite compact K_E cover can be applied only after a seed is established. No whole-M claim, Xi compression, new carrying interval, useful middle, T_QN or general CB follows here. The independent acceptance boundary remains exactly reviews 001 and 002.
