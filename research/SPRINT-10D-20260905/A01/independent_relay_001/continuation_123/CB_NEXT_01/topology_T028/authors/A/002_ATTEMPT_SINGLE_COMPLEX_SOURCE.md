# Attempt A001: exact source beam as joint wall generator

## Statement tested

Can a fixed original plane p plus one outgoing complex-shifted fundamental field generate two nested complete real zero walls, with its branch disk hidden inside the smaller material?

## Hypotheses and object

k>0 and d in S2 are fixed, p(x)=exp(ik d.x), coefficient one. Let c be real, e in S2 real, a real nonzero, R=sqrt((x-c-ia e).(x-c-ia e)) on the outgoing branch with Re R>0 off the closed branch disk K. Put s=C exp(ikR)/(4pi R), U=p+s. All candidate material boundaries must lie in the source-free region and both materials must contain K. C=0 cannot give any zero. No claimed physical q_B is prescribed freely.

The complex-shifted function obeys (Delta+k^2)s=0 where R!=0 and the branch is analytic, by direct chain rule from grad R.grad R=1 and Delta R=2/R. At large real radius r, R=r-hat(x).(c+ia e)+O(1/r), hence s=C exp(ikr) exp(-ik hat(x).c+k a hat(x).e)/(4pi r)+O(r^-2). The outgoing field thus has a full exponential angular factor, not a finite spherical-mode truncation. Its branch singularity is never placed in fluid.

## Phase and amplitude derivation

First c=0, e=d=e3 and a!=0. Set R=u+iv with u>0. Then uv=-az and u^2-v^2=rho^2+z^2-a^2. In the open meridional region rho>0, (u,v) are smooth coordinates, with -|a|<v<|a|; z=-uv/a and rho^2=(u^2+a^2)(1-v^2/a^2). At any zero of U,

C=-4pi R exp(ik(z-R)).

Locally the logarithm gives L=0.5log(u^2+v^2)+kv=log(|C|/(4pi)) and P=atan(v/u)-ku(1+v/a)=arg(-C) modulo2pi. All phases can be lifted continuously on a small wall patch.

Set S=u^2+v^2. The partial derivatives are

L_u=u/S, L_v=v/S+k,
P_u=-v/S-k(1+v/a), P_v=u/S-ku/a.

Since L_u>0, the amplitude level is locally u=u(v). A real two-dimensional zero-wall patch must contain a nontrivial meridional curve on this amplitude surface; P must be constant along it. Equivalently its Jacobian satisfies

S(L_u P_v-L_v P_u)=1/S * S + 2kv+(k/a)(v^2-u^2)+k^2 S(1+v/a)
=1+2kv+2kv^2/a+S[k^2+(k^2/a)v-k/a]=0.

On L=constant, S=T exp(-2kv), with T=|C|^2/(16pi^2)>0. The required expression is the entire real-analytic function

f(v)=1+2kv+2kv^2/a+T exp(-2kv)[k^2+(k^2/a)v-k/a].

If f vanished on an interval it would vanish for every real v. As v tends to +infinity, its exponential term tends to zero while its nonzero quadratic term is unbounded. Contradiction. This rules out every such meridional arc, and hence every open wall patch off the axis/disk.

CHECK OF DISPLAY: the first Jacobian line means S times the determinant; substitution of derivatives yields 1+2kv+(k/a)(v^2-u^2)+k^2 S(1+v/a). No extra division remains.

## Arbitrary directions and centers

For arbitrary c, factor the unit constant exp(ik d.c) into C. The amplitude |s| is rotationally invariant around the axis c+R e. It is regular at every point off this axis and off K because L_u>0 in the above coordinates. A two-dimensional zero-wall patch is consequently an open subset of a regular amplitude surface and contains local azimuthal arcs. Along such an arc R and s are constant. Then p must be constant too. Differentiating its phase gives d.(e cross (x-c))=0 throughout an azimuthal interval. For rho>0 this forces d parallel e. The parallel and antiparallel cases both reduce to the previous calculation, after changing the sign of a/e or reversing the coordinate. An embedded two-dimensional patch cannot consist entirely of the one-dimensional axis; no patch is supplied by the branch disk because that disk is excluded from fluid and must be strictly inside the inner material.

For a=0, the modulus condition fixes |x-c|=|C|/(4pi). A zero-wall patch would be part of this sphere; its phase would require d.x constant on an open sphere patch, impossible. Thus the real-pole limit also supplies no wall.

## Scope and failure

This is an exact SOURCE-SPECIFIC failure of the single complex-source generator with its entire angular tail. It does not rule out a distribution or sum of such fields, actual general obstacle scattering, any CB geometry, or the common return object. No complete candidate A/B walls emerge, so exterior gluing is conditional and no shell spectrum is used. This attempt's first desired implication, generator -> even one real wall patch, is false.

## Reproducibility and dependencies

Direct differentiation, local real-analytic identity principle, the algebraic branch equations above, and elementary exponential asymptotics. No imported paper theorem, numerical sampling, scattering solver, floating computation, or source-density inversion. Boundary uniqueness would only be used if walls were found; this rejection does not depend on it. Independently unchecked AUTHOR_DERIVATION. Not a terminal CB result.
