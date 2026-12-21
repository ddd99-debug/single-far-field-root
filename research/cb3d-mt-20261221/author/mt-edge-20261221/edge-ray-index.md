# Author-side spherical receiver index

The files concern the physical single-ray and finite-many-ray program for one prescribed plane wave. They supply interfaces to the parent construction. Their mathematical role is local to the statements below. No independent review or full CB decision is claimed by this branch.

| File | Main content | SHA-256 |
|---|---|---|
| edge-ray-multi.md | Common spherical vertex, all finite oblique axes, projected cuts and true short contacts, reflected segments, common accessible component, squared-parameter tilt | 8baf8571aa4a885e45dc09adc2fc156a1a727c3b5407df82210b2b644ad5a8d0 |
| edge-ray-base.md | One-line physical receiver, the long meridian geometry, mirror-paired reflecting plates, two zero pressures and the normalized first derivative, true contact phases | 815cbd781076dda1026d8dc1a59ec42ebac86abfdfe62bf059dfd388674e7fa1 |
| edge-ray-reflection.md | Exact Helmholtz continuation through the sphere and radial source support, first cosine equation, leading platform cancellation | 47c5367d093dffe63c36fc53021d76d938ee396995f85f91e882063442dca079 |
| edge-ray-geometry.md | Bounded single-line prototype, orbit coordinate, need for inverse contacts and extreme platforms | 353c5fb0d93266084f8809421b1775bf6c590f1b6f0c0fd908fd70fd487e390e |
| edge-ray-pressure.md | Spherical pressure recursions and an exact finite-mode test under mixed illumination only | b20523762116598d48f205cc0034463d3aeb88da8f94843bca3e2e1d34e0e475 |
| edge-ray-base-01.md | Retained earlier two-value calibration without the first derivative normalization | ef04c05fb990bfe0fc10b732273be6e95be93e907e31e1224f906ab7d3151b44 |

The single-line calibrated derivative is not imposed unchanged for multiple axes. For the latter the finite jet conditions and calibration are those in sp4-jets.md and multi-base.md, with the unit sphere geometry and the moving secondary intersections specified in edge-ray-multi.md. The true nonlinear trace equations and all required range arguments are external to this index.
