$ErrorActionPreference = 'Stop'
$taskRoot = (Get-Location).Path
$oldPath = Join-Path $taskRoot 'results/R008_A/A003_FULL_DERIVATION.md'
$newPath = Join-Path $taskRoot 'results/R008_A/A004_FULL_DERIVATION.md'
if (Test-Path -LiteralPath $newPath) { throw 'Refusing to overwrite A004.' }
$oldHash = (Get-FileHash -LiteralPath $oldPath -Algorithm SHA256).Hash
$body = [IO.File]::ReadAllText($oldPath)
$body = $body.Replace('# R008 A003 —', '# R008 A004 —')
$body = $body.Replace('Theorem A003-R', 'Theorem A004-R').Replace('Lemma A003-E', 'Lemma A004-E')
$body = $body.Replace('retains a nonzero forcing and does not close', 'retains a forcing term not proved to vanish and does not close')
$body = $body.Replace('The exact nonzero forcing and arc residual are preserved.', 'The exact forcing expression, whose vanishing is unproved, and the full arc residual are preserved.')
$body = $body.Replace('Neither implication follows.', 'Neither implication is established by these branch and PDE identities. No original-source counterexample is claimed.')
$insert0 = @'

## 0. Revision and interruption provenance

This new file completes the interrupted A003 author manuscript without changing its bytes. A003 was interrupted operationally; it had no delivered final self-check and no independent acceptance. The current delivery is RESULT_003.md, whose manuscript revision is A004. This R008 A004 must not be confused with the old R007 A004 dependency.

Two unconditional phrases saying that the W forcing is nonzero are corrected: the calculation retains that expression but proves neither its universal vanishing nor its universal nonvanishing. The earlier research log's sentence "Thus W is not a homogeneous Helmholtz solution" is likewise read only as a failed attempt to establish homogeneity; it is not a proved impossibility for every original source. The exact failed shortcut is preserved in Section 3.2. The second mechanism does not use any such nonvanishing assertion.

The additions below make the same-S lift and fixed-point/domain quantifiers explicit. They do not enlarge the theorem to critical corners, arbitrary finite contacts, infinity, a global finite projection degree, or original-mu nullity. They are author self-checks; the frozen first reports cover only their stated R007 manuscripts.

'@
$needle0 = '## 1. Statement, exact hypotheses, and scope'
if (-not $body.Contains($needle0)) { throw 'Missing revision anchor 0.' }
$body = $body.Replace($needle0, $insert0 + $needle0)
$insert1 = @'

### 4.4. Why regular graph continuation keeps the original component and integer

Fix j. On the original S over this simply connected corner chart, exp(R-L0)=1, so (R-L0)/(2pi i) is a continuous integer and is constant along the path segment. The full first equation F_j=H+2iu/n_j has nonzero w derivative on its genuine product portion. Its zero set there is the single graph phi_j. Locally the actual normalized branch must map into that graph, since F_j composed with its parametrization vanishes identically. Its image has complex dimension one, and hence contains an open graph germ. Continuing that graph germ retains the same irreducible component of the reduced determinant curve. At a determinant crossing the normalization retains this germ: two different local branches both contained in a single smooth graph would be the same reduced branch. Thus no branch change is available while remaining in this chart on the same integer.

On a connected positive strip component, its graph is holomorphic and the second phase is zero on a nonempty open part. The identity theorem extends that second zero to the whole component. Lifting this graph to the normalization extends the initial lift; R=L0+2pi i n_j there, first where H is nonzero and then by continuity. If H vanished identically on such a graph patch, it would already contradict H restricted to the original connected S not being identically zero. This pays the membership and integer assertions used in the fixed-fluid-compact contradiction.

The graph charts are obtained by a smooth extension of the fixed reference fields for the real implicit construction only. On their actual product portions the original fields are holomorphic, so the resulting roots are the original holomorphic roots there. No phase equation outside the actual product is asserted at this stage. The ceiling and lateral chart sizes are fixed before selecting a tail of the sequence. A compact path in S cannot meet a source face; a hypothetical component trapped between two zeros of ell_j therefore cannot be the path component joining the actual starting point to the physical anchor.

'@
$needle1 = '## 5. An analytic actual source arc is incompatible with this infinite family of layers'
if (-not $body.Contains($needle1)) { throw 'Missing revision anchor 1.' }
$body = $body.Replace($needle1, $insert1 + $needle1)
$insert2 = @'

### 5.3. Fix the analytic point first; then choose the tail of the original sequence

This is a quantifier statement about the interval I forced by Section 4, not a uniform analyticity assertion near the original limiting base b.

Choose an interior point t* of I at which the ACTUAL geometry and both ACTUAL densities extend analytically. If this comes from B002 or the open-arc argument, choose one fixed layer j0 giving that continuation. Fix its positive source radius once and for all. Choose a compact interval J containing t* in its interior, inside both I and that source radius. Only after this choice fix Dz and the exterior cap W+ in (5.2), centered respectively at gamma(t*) and c*=bar gamma(u(t*)). The latter boundary point need not have an analytic wall; its original C-infinity source trace suffices.

For every sufficiently large index j of the ORIGINAL subsequence, Section 4 gives ell_j>0 on J. The point

    z_j*=Z(t*,ell_j(t*)/2),  w_j*=phi_j(z_j*)

lies in the original fluid product, on the same original S and integer n_j. Since ell_j(t*) tends to zero and phi_j tends to phi_0, this pair tends to (gamma(t*),c*). It therefore belongs to the FIXED Dz x W+ for all sufficiently large j. Both its coordinates are interior fluid points, however small their distances to the walls are. Since phi_j' is nonzero, a small interior graph neighborhood projects onto a nonempty OPEN set O_j in W+.

The fixed-source extension u in (5.2), including its prescribed fixed period correction, is independent of j. Uniform bounds on that one extension construct chi_j on the whole fixed W+ by (5.3). The unique first root identifies chi_j with the inverse of the actual graph on O_j. The second phase vanishes on O_j and hence, by holomorphic identity, on the whole connected W+. The open sets O_j need not share a point or have any uniform size. The root comparison at a common w in Section 5.2 is performed only AFTER this identity step.

Thus the argument uses:

    one original cluster sequence -> one forced interval I
    -> one analytic source point t* and one fixed radius
    -> a tail of THAT original sequence in the fixed comparison domain.

It does not use "each point has some radius, therefore there is a uniform radius." In particular it neither extends the source analytically at the original base b nor claims that the continuation radius at t* covers b. A contradiction for the tail at t* contradicts the original sequence that forced I.

The matching of (5.1) to u,v holds for every w in the fixed exterior cap with one fixed cut/refined lift. Their boundary traces agree on a smaller z-source interval for all these w. Continuous-trace Morera and the identity theorem identify the holomorphic functions on the exterior z cap. The entire J arc, E/Ec reference, both actual density extensions and the fixed period correction remain. Consequently D_ext agrees with D on a nonempty OPEN subset of the original Omega. That is the domain bridge used to contradict (2.3); it does not equate the continued physical field with a zero interior source integral.

'@
$needle2 = '## 6. The actual fixed unit plane supplies a good source-phase subarc'
if (-not $body.Contains($needle2)) { throw 'Missing revision anchor 2.' }
$body = $body.Replace($needle2, $insert2 + $needle2)
$insert3 = @'

The order of quantifiers in (7.2) is also essential. Fix a compact J contained in I. Section 4 supplies N_J such that every j>=N_J has an actual collar on the entire J. For any one such j and any t in its interior, Delta_j(t)!=0 would produce an analytic actual source point at that fixed t. Section 5.3 would then select a further tail of the original sequence and contradict it. Hence Delta_j=0 throughout the interior of J for every j>=N_J. There is no simultaneous lower bound for the B002 continuation radii in this argument.

'@
$needle3 = '### 7.2. Every good factor for the open-arc theorem is paid'
if (-not $body.Contains($needle3)) { throw 'Missing revision anchor 3.' }
$body = $body.Replace($needle3, $insert3 + $needle3)
$insert4 = @'

For the P!=0 history theorem, fix one sufficiently large j AFTER selecting the actual q-nonzero and phase-derivative-nonzero interval. Its mixed w value lies strictly in G*. Its full field bidisks, root margins and state ball may shrink with that chosen j; they are now fixed positive quantities. No constants uniform over the infinite layer family are needed for this ODE. The only uniform estimates in (7.3) concern the original fixed reference u,v on a fixed corner chart. The phase variation argument is applied to this actual OPEN interval, not to an angular arrival set, a single point, or a measurable zero set.

'@
$needle4 = '### 7.3. Reconstruct the required open-arc continuation'
if (-not $body.Contains($needle4)) { throw 'Missing revision anchor 4.' }
$body = $body.Replace($needle4, $insert4 + $needle4)
$utf8 = New-Object System.Text.UTF8Encoding($false)
$stream = [IO.File]::Open($newPath,[IO.FileMode]::CreateNew,[IO.FileAccess]::Write,[IO.FileShare]::None)
try { $bytes=$utf8.GetBytes($body); $stream.Write($bytes,0,$bytes.Length) } finally { $stream.Dispose() }
if ((Get-FileHash -LiteralPath $oldPath -Algorithm SHA256).Hash -ne $oldHash) { throw 'Old manuscript changed.' }
[pscustomobject]@{old_sha256=$oldHash.ToLower();new_sha256=(Get-FileHash -LiteralPath $newPath -Algorithm SHA256).Hash.ToLower();new_bytes=(Get-Item -LiteralPath $newPath).Length;old_unchanged=$true} | ConvertTo-Json
