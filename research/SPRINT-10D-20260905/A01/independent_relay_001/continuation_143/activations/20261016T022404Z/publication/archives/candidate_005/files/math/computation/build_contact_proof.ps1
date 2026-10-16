$ErrorActionPreference = 'Stop'
$workspace = (Get-Location).Path
$resultDir = Join-Path $workspace 'results/c143'
$utf8 = [System.Text.UTF8Encoding]::new($false)
function Read-Journal([string]$name) {
  [System.IO.File]::ReadAllText((Join-Path $resultDir ('journal/'+$name))).Replace("`r`n","`n")
}
function Section([string]$text,[string]$start,[string]$end) {
  $i=$text.IndexOf($start)
  if ($i -lt 0) { throw "Missing start: $start" }
  if ($end -eq '') { return $text.Substring($i) }
  $j=$text.IndexOf($end,$i+$start.Length)
  if ($j -lt 0) { throw "Missing end: $end" }
  $text.Substring($i,$j-$i)
}
$j17=Read-Journal '017_first_contact_quartic_characteristic_reflection.md'
$j18=Read-Journal '018_forward_arc_actual_ambient_product.md'
$j19=Read-Journal '019_actual_incoming_jets_and_causal_past.md'
$j20=Read-Journal '020_paid_closed_exterior_initial_patch.md'
$j21=Read-Journal '021_timelike_analytic_energy_candidate.md'
$j22=Read-Journal '022_initial_geometry_and_energy_audit.md'
$intro=@'
# Actual full-germ continuation through the first source contact

Complete author proof of T_first_contact_continuation_Q1 in the accompanying
statement. AUTHOR_RESEARCH; no independent acceptance is inherited. The
result is local and retains exactly the visible-start hypothesis. It is
not T_Q1, general CB uniqueness, or a new excluded competitor class.

## I. Physical foundation and the first-contact setting

The imported physical theorem is local-C048, Appendix F section2,
data/c143.refs/C048_P.md lines1-46, complete proof supplied and read.
For a fixed smooth bounded obstacle with connected exterior, at every
fixed real kappa>0 the outgoing exterior Dirichlet problem is uniquely
solvable for H^(1/2) data, with fixed-annular H1 and H^(-1/2) normal-trace
bounds; smooth data have smooth traces, differentiated radiation holds,
and a zero full far field forces a zero outgoing field. No interior
nonresonance or uniform inverse over varying obstacles is assumed.

The COMPLETE carrying PROOF_PACKET_002.md sections1-2 supplies normalization,
the initial full two-variable wall germ, and the physical formulas below.
Its sections4-6 prove existence of a finite first source incidence under
the exact visible-start hypothesis. Its actual proof is a dependency;
its review verdict is not a replacement for that proof. All new arguments
are given below. No theorem from packet003 or004 is imported to fill a gap.

Write nu_D for the normal from D into its own exterior, gamma_D=partial_nu u_D,
s_D=u_D-p, p=exp(i kappa delta.y). With (Delta+kappa^2)Phi_+=-delta and
Phi_+=exp(i kappa r)/(4pi r), the complete physical exterior formula is

    s_D=-D_+p-S_+gamma_D+S_+(partial_nu p).

The whole-plane identity D_+p-S_+(partial_nu p) is0 in the exterior and
-p in the interior. Only its exterior germ is continued; the interior
real-source evaluation is not silently substituted. Thus the initial
exterior total germ is p-S_+gamma_D. Its FULL sharp is defined first by
u_D^sharp(y)=conjugate(u_D(conjugate y)); initially it is
p^- -S_-bar(gamma_D), with p^-=exp(-i kappa delta.y). All later source
deformations retain both scattered Green terms. The original phases are
unchanged by the construction.

Reduce the signed permutation Q to I by the same real coordinate change
on the complete obstacle and incident direction. The following further
real orthogonal coordinates are only a calculation device; the polynomial
and incident direction are transformed exactly. Let z_* be the first
source contact, and set z=z_* where no parameter is displayed. Before
that parameter the initial full germs have the same principal roots:
for a real source with nonzero third adapted coordinate the imaginary
part of q never vanishes, while on its zero plane q stays positive until
first contact. The whole original source wall is retained throughout.

# II. Exact first-contact geometry and the forward arc

'@
$geometry=Section $j17 '## 1.' '## 5.'
$geometry=$geometry.Replace('For sources' + "`n" + 'inside K one therefore has s>0 and the rational parameter','For every circle point other than that endpoint, s>0 and one has the rational parameter')
$geometry=$geometry.Replace(@'
Now assume closure(D) is contained in K and equal data, only for this
investigation of the strictly nested branch. Packet002 supplies the full
starting zero germ and forces a first incidence z_*. For ANY source v at
that first incidence, v belongs to K. It has X3=0, so q_(Y(z))(v) is real
for every real z>rho, and is strictly positive for rho<=z<z_*.
'@,@'
Retain the exact visible-start equal-data hypothesis, without nesting.
Packet002 supplies the full starting zero germ and forces a first
incidence z_*. Every source v at that first incidence has X3=0, so
q_(Y(z))(v) is real for every real z>rho, and is strictly positive for
rho<=z<z_*. No assumption that v belongs to K is used in this inequality.
'@)
$geometry=$geometry.Replace('every actual first-contact source in K has','every finite-parameter actual first-contact source has')
$geometry=$geometry.Replace('For sources inside K','For non-endpoint circle sources')
$geometry=$geometry.Replace('The other fixed source will be shown' + "`n" + 'strictly outside K; therefore actual strictly nested first contacts are' + "`n" + 'also nonglancing with respect to the quartic: N.w !=0.','The other fixed source will be shown strictly outside K. In particular the only possible first-contact glancing point is on that forward arc.')
$ambient=Section $j18 '## 1.' '## 4.'
$ambient=$ambient.Replace("journal017's",'Part II above').Replace('journal017','Part II').Replace('Journal017','Part II')
$ambient=$ambient.Replace('journal017','Part II')
$past=Section $j19 '## 3.' 'The actual zero restriction'
$past=$past.Replace('Journal018','Part III').Replace('journal018','Part III')
$pastZero=Section $j22 '## 1.' '## 2.'
$pastZero=$pastZero.Replace('(A1)','(W1)')
$source=Section $j20 '## 1.' '## 5.'
$source=$source.Replace('Journal018','Part III').Replace('journal018','Part III').Replace('Journal017','Part II').Replace('journal017','Part II').Replace('journal019(J10)','Part IV(J10)').Replace('journal019','Part IV')
$source=$source.Replace('no analytic Gamma_D is asserted.',@'
no analytic Gamma_D is asserted. Every initial-patch neighborhood meets
the strict incoming past in an open set. There the deformed expression
equals the actual Helmholtz germ by Stokes. The holomorphic identity
theorem therefore proves its Helmholtz equation throughout the initial
neighborhood as well; no target-dependent-chain differentiation term is
silently omitted.
'@)
$coords=Section $j21 '## 3.' '## 4.'
$coords=$coords.Replace('The previous flattening is convenient for smooth existence but not for' + "`n" + 'the analytic commutator estimate. Use instead Lorentzian Gaussian normal','For the analytic commutator estimate use Lorentzian Gaussian normal')
$coords=$coords.Replace('journal020(C13)-(C15)','Part V(C13)-(C15)')
$coordinateMargin=@'
The real wall is x=f(s,T), and at the target

    f_T=ell/n=(b/z)(1+2b^2)/(1+2z^2)<b/z<89/100.       (E1)

Shrink the real chart so |f_T|<9/10. Thus its fixed-s time tangent is
future timelike. This supplies the time parameter for the following map.

'@
$coords=$coordinateMargin+$coords
$initial=Section $j22 '## 2.' '## 3.'
$initial=$initial.Replace('Journal020','Part V').Replace('journal020','Part V').Replace('journal021','Part VI').Replace('journal021','Part VI')
foreach($n in 2..4) { $initial=$initial.Replace("(A$n)","(F$n)") }
$initial=$initial.Replace('(A1)','Part IV(W1)')
$smooth=Section $j22 '## 3.' '## 4.'
$smooth=$smooth.Replace('journal021','Part VIII below').Replace('(A5)','(S5)')
$smooth=$smooth.Replace('Choose W as in Part VIII below, now with the initial time t0=b-tau flat. On','Construct W as follows, with the initial time t0=b-tau flat. On')
$smooth=$smooth.Replace('It agrees with the actual' + "`n" + 'analytic initial germ in a full neighborhood of the compact initial' + "`n" + 'patch.','Extend the local quotient by r with smooth real cutoffs, supported away from r=R and the periodic seam. The resulting W agrees with the actual analytic initial germ in a full neighborhood of the compact initial patch.')
$flux=Section $j22 '## 4.' '## 5.'
foreach($n in 6..7) { $flux=$flux.Replace("(A$n)","(S$n)") }
$energy=Section $j21 '## 4.' '## 6.'
$energy=$energy.Replace('The initial analytic field norm and radius are supplied by' + "`n" + 'journal020','The initial analytic field norm and radius are supplied by Part V')
$energy=$energy.Replace('journal020','Part V')
$energy=$energy.Replace('physical-time slices','spacelike Gaussian-time slices').Replace('physical-time surface','Gaussian-time surface').Replace('physical time','Gaussian time')
$energy=$energy.Replace('E_m(T0)','E_m(t0)').Replace('E_m(T)','E_m(t)').Replace('L(T)','L(t)').Replace('F_m(T)','F_m(t)').Replace('(T-T0)','(t-t0)')
$application=@'
# XI. Agreement with the actual germ and the local conclusion

Use the Gaussian initial patch from Parts V-VII and construct U by Part VIII.
The source formula pays a full holomorphic neighborhood of the entire
closed initial footprint, its enlargement and all wall corners. Hence
all initial Cauchy derivatives in the energy argument are actual field
derivatives. The boundary quotient by r used for the smooth initial
extension is paid THERE by the full holomorphic zero identity; no such
quotient is assumed at the target.

On a sufficiently small exterior open portion of the strict causal past
of Y, the actual field of Part IV is defined throughout the past domain
of dependence to the initial slice. It has the same Cauchy data and the
same zero wall trace. The causal energy uniqueness in Part IX therefore
identifies the constructed U with this actual field there. Part X proves
that U is analytic in a full target neighborhood at Y. Equality on this
open set of three real Wick variables identifies the full holomorphic
germs, by the iterated identity theorem. Thus the analytic extension of U
is continuation of the SAME incoming Helmholtz germ, not merely a
solution with a newly stipulated future trace.

The constructed trace vanishes on a real analytic open piece of the
timelike wall on both sides of the target time. Its full holomorphic
extension consequently vanishes on the full two-complex-variable
quartic germ. The same construction applies independently to the FULL
sharp initial field, with its original p^- and actual conjugate source
trace. Both functions solve the complexified original Helmholtz equation.
Returning through the real orthogonal coordinates, the signed permutation,
and the physical scaling gives exactly the statement. A small full ball
about the target contains a finite part of the escape curve on both sides,
so compatible transverse germs cover that segment.

The output radius is positive and paid: it comes from the explicit
modified source gap, the known ambient source bounds, the analytic
quartic coordinate margins, the factorial majorant and a fixed-box
Sobolev constant. No uniform competitor or frequency radius is asserted.
After this analyticity is proved, local division by P is legitimate;
no pole type, global quotient, or analytic-D premise is added.

# XII. Hostile tests, limits and the first open arrow

The CLOSED initial rim is essential. For a flat wave wall x=0, the
Dirichlet solution f(t-x)-f(t+x) can have a smooth nonanalytic reflected
front when f is flat but nonanalytic at0. Its past initial data fail to
be analytic at the incoming rim. The proof above pays precisely that
rim using the actual forward source traces and a full two-form deformation.
Finite incoming jets alone would not suffice.

The analytic commutator uses the exact constant normal coefficient1.
Discarding a variable second-normal commutator in a generic flattened
chart would invalidate the proof. All mixed coefficient derivatives
and normal-order factors are retained in (E7)-(E15). The physical Wick
operator has negative mass in the usual time-evolution form; (S6)-(S7)
use a positive modified ENERGY without changing that operator.

Multiple, nonisolated and degenerate first contacts are retained. Bad
sources are separated by a compact strict sign d<0; each rim target has
at most one incident source; the explicit positive-q deformation handles
all good patches together. No arbitrary tiny-collar removability or
source analyticity of D is assumed. The entire moving source form has
both traces and the original orientation, and its entry lift is paid
by the explicit nonzero homotopy. No source period is silently reset.

Schapira's reflection paper was read and context-checked, but no theorem
from it is imported. The analytic mixed construction and its regularity
are proved here. This is not claimed as new general PDE regularity theory.
Prior native correctness verdicts do not supply any step of this new proof.

The theorem is LOCAL first-contact continuation under the exact visible
start. The newly continued field need not equal a pointwise principal-root
evaluation of the original real-source integral after crossing. No
eventual fixed compact actual cycle, far outgoing branch identity, period
vanishing or new excluded competitor class is proved. No all-Q product
domain or hidden-patch accessibility is inferred.

First open arrow: the continued actual zero-wall germ -> a paid
source-cycle/branch law through the subsequent incidence interval with
an actual far two-phase bound. T_Q1 and general CB remain UNRESOLVED.

# theorem T_first_contact_continuation_Q1

## statement

The statement is exactly STATEMENT_PACKET_005.md, including its visible
start, complete actual field, first contact and local scope.

## proof

Parts I-V pay the original field, all source geometry and full initial
source data. Parts VI-IX give the actual initial footprint, smooth mixed
solution and exact localized energy. Part X proves factorial tangential
and normal estimates and full analyticity. Part XI identifies the actual
germ and its full wall restriction. Part XII preserves the unresolved
global branch and hidden-start limitations. Independent review is a
coordinator-owned later gate; this text is an author candidate.
'@
$proof=$intro+$geometry+"`n# III. Actual forward visibility and source norms`n`n"+$ambient+"`n# IV. The actual causal past and its full zero-wall trace`n`n"+$past+$pastZero+"`n# V. One complete source deformation and closed initial patch`n`n"+$source+"`n# VI. Analytic Lorentz normal coordinates`n`n"+$coords+"`n# VII. The final closed initial footprint`n`n"+$initial+"`n# VIII. Smooth mixed solution with actual initial data`n`n"+$smooth+"`n# IX. Exact causal flux with the original mass sign`n`n"+$flux+"`n# X. Factorial estimates and full analyticity`n`n"+$energy+"`n"+$application
# Clarify references left by the preserved derivation extracts.
$proof=$proof.Replace('the preceding sections','the preceding parts')
$proof=$proof.Replace('the previous flattening','a generic flattening')
[System.IO.File]::WriteAllText((Join-Path $resultDir 'CONTACT_PROOF_WORKING.md'),$proof,$utf8)
[ordered]@{path='results/c143/CONTACT_PROOF_WORKING.md';bytes=(Get-Item -LiteralPath (Join-Path $resultDir 'CONTACT_PROOF_WORKING.md')).Length;sha256=(Get-FileHash -LiteralPath (Join-Path $resultDir 'CONTACT_PROOF_WORKING.md') -Algorithm SHA256).Hash.ToLowerInvariant()}|ConvertTo-Json -Compress
