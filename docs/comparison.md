# What a single plane wave can tell us

An acoustic experiment fixes the frequency and the direction of the incoming wave. A receiver can move around the scatterer and measure the complex far field in every direction. If two obstacles give the same function on the sphere, must their boundaries coincide?

This is the single-plane-wave version of **Schiffer’s inverse obstacle problem**. Two distinctions matter. We know the complex field, including its phase. We can vary the observation direction, but the source stays fixed.

## Why local uniqueness leaves room for this example

[Stefanov and Uhlmann, Theorem 1](https://www.math.purdue.edu/~stefanop/publications/obst.pdf) prove uniqueness when both candidates fit between common inner and outer bounds with a sufficiently small volume difference at the prescribed wavenumber. Their result gives a reason to look beyond small changes of shape. In the present construction the region between the central surfaces has to support a nontrivial field that vanishes on both boundaries.

A shell eigenfunction gives such zeros. There is still a matching problem. To continue the field through the outer surface when it lies in the fluid, the normal derivatives must agree as well. The incident wave has already been chosen. Changing the central obstacle changes the wave scattered back to the reflector, which in turn changes the illumination at the centre.

## Two ways to obtain the illumination

[Chengyu Wu and Jiaqing Yang](https://arxiv.org/abs/2612.38266v1) address the same feedback in [`1.3 of their preprint](https://arxiv.org/html/2612.38266v1#S1.SS3). In our manuscript it appears in [equation (3.11)](../edition/main.pdf#page=9). The two proofs use different geometries to produce the field near the shell.

| | This manuscript | Wu and Yang, v1 |
| --- | --- | --- |
| Incident wave | One prescribed plane wave in three dimensions | [Theorem 1.1](https://arxiv.org/html/2612.38266v1#S1) covers two and three dimensions |
| Spherical modes in three dimensions | Degrees 0 and 3, with interval bounds on the finite part of the inverse | [`4](https://arxiv.org/html/2612.38266v1#S4) couples degrees 0 and 6 |
| Shared part | A finite array of coaxial solid tori. Moving a ring changes its phase. | [`5](https://arxiv.org/html/2612.38266v1#S5) deforms one reflector near a sphere to control an axial trace. |
| Resulting examples | Two choices of central body for one array | Corollary 1.2 permits strictly convex cores and a strictly star-shaped reflector. Corollary 1.3 gives $2^N$ choices. |

Both basic examples have separate components of material and connected exteriors. The question with connected material survives these constructions. See also the [open questions in `7](https://arxiv.org/html/2612.38266v1#S7).

The [private records](../history/README.md) date our corrected manuscript to 1 October 2026 UTC. The [version history](https://arxiv.org/abs/2612.38266v1) dates Wu and Yang’s first submission to 23 December. These are different events. The comparison concerns independently developed arguments and does not establish publication priority.

[Follow the proof](construction.md) · [Research case](case.md) · [中文](zh.md)
