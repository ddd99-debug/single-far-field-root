# Remote planar scope index

Status: INDEX/SCOPE_SCREEN, not proof verification. Frozen read-only heads; no history execution.

Requested search terms: planar|two-dimensional|2D|conformal|Schwarz|Jordan|Hankel|复化|二维

| fixed commit | branches | tree paths | matching text files |
|---|---|---:|---:|
| dc01325b6479331ee2a272a5f96cfba102964387 | refs/heads/author/cb2d-r001-20261016 | 49073 | 5011 |
| 7eff01a74b74b3a9a3803b0845a37c1171e3ab57 | refs/heads/author/rethlas-c138-sphere-interior-20261015 | 48416 | 4926 |
| 7cc51ec9ce79bf19e49b0514fa8bfce5756096df | refs/heads/author/rethlas-c139-ball-all-cb-20261015 | 48625 | 4958 |
| c4833fd514b5d40435431caa0e02a44278c9c39e | refs/heads/author/rethlas-c140-prolate-global-20261015 | 48654 | 4960 |
| 92baae644a7c72590ea19fb4c95fa12a9595a82b | refs/heads/author/rethlas-c141-prolate-oblique-20261015 | 48767 | 4973 |
| 3f3e0bbc3ced0ebf48b17fffe07c0fc15ead51cc | refs/heads/author/rethlas-c142-pending-10h-20261015 | 48789 | 4974 |
| f4788f132341cad3e94de5e98ab789add29b72bb | refs/heads/author/rethlas-c142-triaxial-10h-20261016 | 49067 | 5006 |
| 5ceefce2053549caf05c6061511c9892b67a48e2 | refs/heads/author/rethlas-c143-quartic-sheets-20261016 | 49111 | 5007 |
| dfe8aca4e31a26fcec01e2a7ee17e499f373e384 | refs/heads/main | 208 | 40 |
| 31cf2cc7af7553435af831df730ea884bc726eac | refs/heads/root/pharos-cb-stage04-20261011T164627Z | 46238 | 4605 |
| 2c6417812ffa99a1145b23029bf6670ea2224e76 | refs/heads/root/pharos-cb-stage04-plan-20261011t1615z | 44849 | 4307 |
| 066d5e12f01e77ad8004d2f21829ec28ce787d63 | refs/heads/root/pharos-cb-stage04-review-20261012t0423z | 46255 | 4612 |
| f184f58d69c56dfbe10eeffccb2215d7cc311875 | refs/heads/root/pharos-cb-stage05-20261012T061036Z | 46466 | 4656 |
| 90cc140b1569ac04fa75d877c4e1d34e68b7ef87 | refs/heads/root/pharos-cb-stage05-review-20261012 | 46470 | 4660 |
| e32391baff1e77ddfc75891b77064a14ee15bbbc | refs/heads/root/pharos-cb-stage07-20261012T174825Z | 47171 | 4814 |
| 207a346027c9b679d3743cd91b9750dba25597e8 | refs/heads/root/pharos-cb-stage07-hard-20261012t171403z | 46651 | 4690 |
| 73aa125228ab6367459b29f45fa2c3ec436df923 | refs/heads/root/pharos-cb-stage11-10h-20261014T075449Z | 53598 | 6026 |
| d573d809bc2edba73f8d3cb925dfe075ff3908ae | refs/heads/root/pharos-cb-stage11-10h-20261014t055935z | 49367 | 5272 |
| bbbeeaa447a7e291404a203bec96ceb1c7b72dd1 | refs/heads/root/pharos-cb-stage11-12h-20261014-58f621 | 49366 | 5271 |
| 530b1591b2a0df4fef8947b1d0c146a82a32fc73 | refs/heads/root/pharos-cb-stage11-20261013T170103Z | 51106 | 5533 |

Detailed line samples are under data/cb2d/CB2D-R001-20261016.refs/branch_screens/. These broad matches include 3D uses of Hankel and planar meridians and are not 2D result counts.

Two specifically named source files were fully scope-read by the supervisor:

- ref `f4788f132341cad3e94de5e98ab789add29b72bb`, path `research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/evidence/results/max2/planar_third_angle_statement_v3.md`, SHA256 `ce8834552b409b989a64c9a67f867cfeef0835a139c8b33ae2993a00d5bdc20e`. Local: `data/cb2d/CB2D-R001-20261016.refs/screened_planar_statement_v3.md`.
- ref `f4788f132341cad3e94de5e98ab789add29b72bb`, path `research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_113/topology_T018/authors/A/COMPLETE_CONFORMAL_TRANSPORT_007.md`, SHA256 `225fdbd3c9455f2b59ee2d4ee528168c7ed891ce6324aeddc642e7ccf8e4c6fb`. Local: `data/cb2d/CB2D-R001-20261016.refs/screened_conformal_transport007.md`.

The planar third-angle statement is explicitly in R^3/S^2 and requires a planar closed intersection curve, positive curvature, a curvature bound and wall-jet hypotheses. Its terminal sentence excludes general X/CB/SC uniqueness. Treat as D3 scope warning; it is not planar 2D scattering.

C113 conformal transport 007 is a 3D common-meridian operator calculation in spherical Legendre norms with finite source/control parameters. Its final section leaves actual critical-ellipse bounds and the full certificate unpaid. Treat as D2/D3 unless a precisely identified argument is independently reproved in 2D. No uniqueness theorem is transferred.

The newer C143 branch was indexed at `5ceefce2053549caf05c6061511c9892b67a48e2`. Its title and matches are not accepted evidence; no new theorem is imported by this scan.

Search coverage is the listed branch snapshots, not all branches or a world-first survey. Fixed task/source references remain authoritative.
