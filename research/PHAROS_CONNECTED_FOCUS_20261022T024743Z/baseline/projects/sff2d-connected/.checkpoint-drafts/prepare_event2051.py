"""Administrative text assembly of a complete checkpoint; no mathematical computation."""
from pathlib import Path
import json
r=Path.cwd()
old=(r/'checkpoints/sff2d-connected_2610212010.md').read_text()
heads=['## 1. Fixed goal (verbatim PROBLEM.md)','## 2. Verdict and global skeleton','## 3. Key theorems, historical inputs and expected statements','## 4. Route board copied verbatim','## 5. Progress since1941 and control assessment','## 6. What is dangerous','## 7. Missing bridges','## 8. Current thinking, allocation and clock','## 9. Parked for the operator']
pos=[old.index(h) for h in heads]+[len(old)]
parts=[old[pos[i]:pos[i+1]] for i in range(9)]
key=parts[2]
key=key[:key.index('### Current author/advisory mechanisms and exact evidence limits')]
a=key.index('- W: S_W universal separation');b=key.index('\n- M, restated:',a)
key=key[:a]+'''- W: the expected whole global theorem and large-weight/all-weight consumer are NOW ESTABLISHED as f5e1683a4b201c5b and a1c9940f513ccd0d. The precise universal separator S_W is FALSE. Its bounded proof program is complete and the separator route dead; no expected next window/family remains. All exact actual-source/Green/Airy tools stay at their proven scopes. This is not full far-field equality or original uniqueness.
''' + key[b:]
key+='''
- C, newly authorized original-target endpoint: for the same prescribed k,d and unit p, construct two different nonempty bounded connected planar domains, each with complete connected one-sided embedded C-infinity boundary and connected exterior, whose complete complex F agree in every observation direction. C1 seeks a full actual-inner-source zero on a second complete Jordan wall; C2 a finite connected planar physical realization of a local input under the original plane with whole feedback; C3 a viable full spectral seed and real compatibility-control inverse. Local fields, disconnected donors, numerical roots, W examples and changed inputs do not fulfill this endpoint.

### Newly established whole native theorems since2010

'''
for fid,path,label,note in [
 ('f5e1683a4b201c5b','workers/max/drafts/W21_actual_submission.json','Whole global actual-source construction', 'Accepted20:12:47.459283UTC, sourcef2a476d2c35b8b1b, verification8dc87fdd2cdda8ad/run20261021T200731Z_fdf2225a9f61. CompleteG1-G4, direct2c/209, fullsource/periodicresidual/bothlaunches/finiteprofilebounds. Main fullstatement/proof vsactualpayload onlyoneLFnormalization; fullverdict/unique201420report/binding/releasec60 read. Prior276statement/382audit/19edits read; no newpersonal1219proof-readingclaim.'),
 ('a1c9940f513ccd0d','workers/max3/drafts/W_all_weight_gate/v1_actual_submission.json','Whole unconditional large-weight and all-weight theorem', 'Accepted20:38:32.171804UTC, source40866430b95e5cd1, verification26f2ca99739ba105/run20261021T203131Z_abd1445a36d5; onecorrectcall/noerrors/gaps/repairs/write_error. Fullninepredecessors andnativepayload exactwithonlyoneLFnormalization. Main148statement/219gateaudit/608diff/unique2431report/verdict/binding/release235e711512668c1c read; independentwhole1044adoption andprior474audit/458diff retained, no newpersonal1161proof-readingclaim. CompleteALLt>=Tg bound andfiniteoverlapALLpositiveweights areoneacceptedunit. S_Wfalse, notfullF.')]:
 p=json.loads((r/path).read_text());native=(r/f'fact_graph/facts/{fid}.md').read_text();assert p['statement'] in native and p['proof'] in native
 key+=f'#### {label} — fact_id {fid}\n\n{note}\n\nDirect predecessors: '+', '.join(p['predecessors'])+'. Directexternal_refs=[],glossary_introduces={}. Complete accepted statement follows:\n\n```text\n'+p['statement'].rstrip('\n')+'\n```\n\n'
key+='''### Current author/advisory mechanisms and evidence limits

The former globalf2a and largea597/4086 candidates now have native successors f5/a1c. Frozen author statuses are preserved; no retroactive GM status rewrite. The positive source mechanism is geometry/originalp -> entire-real tempered finite local coefficients -> all higher launch constants -> full periodic global assembly -> exact source-cutoff difference in the same two-end-zero domain -> weighted actual current error. Both physical paths at action ties remain, original launch phases remain, and finite derivative/moment bounds are constructed rather than assumed. The large consumer uses a finite arc menu compactifying lambda/t through0, actualgeometry perturbation after divisionbyt, unweighted phaseGram before pressureinfimum, completebadwalls, and finiteoverlaps on ONEselectedsequence/member. No actualerrorderivative or pointwise relativeerror has been silently added.

M authorGM962e0aa54fa895ab (full780-line report204221 mainread) derives undernative62/45 zero singularloss an equivalence of originalMixedhalf-moment, radialH1/2means, exp(R/2)inH1, and positiveGreenenergy. Its exactoriginalterminalreturnenergy(25) and undividedpairedderivatives(27)-(32) sharpen the old cappedreturndiagnosis; nofinitebound isproved and no newnativefact submitted. The old common-singular-atom countertest fails the newzero-loss hypothesis. Native45's compact joint-infinity parameter degenerates v~T^-1/2 atfinitecoordinateends; sourcecollisionT^-1 andncutoffT^1/8/unhelpfulQtailareconcrete newprobe targets. Sub5independentlyaudits integratedenergy whilemax2derivesfullfinitecoordinateasymptotics. Their results are not yet facts.

Completed reportsfullyread: finitefiber178,twocolor270,conformal247,postsource188,reflection214,Maslov196,antiStokes250,singlemeasurement122. All retain positive mechanisms and return0qualifiedneworiginal-sourceprobes at their own scopes. Native62completeenvelope doesnotchooseadmissiblesmoothzero wall; R013sharedexposedgerm preventsnaivesame-fieldrounding. R012fullpointpolepullbackslegal butintegrabilityandothercolorunitcompensation remain. Finitekconformaloperators keepmetric/sourcecoupling andneedunpaiddata/localhypotheses. Nonlocalreflectioncompositionspreservefullhistory andarealgebraiccombinationsuntilnewsourceestimate. ResonantCauchyrelations/indexmethods preservefullkernels but donotselecttheoriginalcomplexsource. Narrowstripestimatesrequireoriginalentrancelaw; stronger directtract theoremrequiresactualconstant-modulussides. Curvaturecap/ATDmethodsprovidegenuinelocaltoolsbutnotgeneralactualsurface-sourceboundorcurvedwallcontradiction. The readRamm2024single-inputfiniteGreenliftingstepisunestablished; thisspecificadvisorygapdoesnotproveoriginaltheoremfalse orclaimunreadbooksreviewed.

Current C mechanisms deliberately preserve historical positives. C1's exactphysicalroot cannotfreelyadjustp; C3mustpayfullFourierrealcokernel,positiveanalyticwidthandactualshapecontrols; C2mustrebuildplanarHankel/CFIEandconnectedboundaryrealization ratherthan3DtorusO1response. C093's joint(v-P_NT,c)degree workswithonefinitephysicalconfigurationanduniformstrictmargins, notseparatelychosenfixedpoints orR->infinity. Reviewed2D R014/R015/R016/R017 constraints guide seedselection, notglobalpessimism. Newconstructionprobesareuntested.

'''
verdict='''## 2. Verdict and global skeleton

UNRESOLVED. Twenty-four native facts; no complete original uniqueness proof and no original equal-complete-far-field counterexample. The fixed mathematical class is unchanged. The explicit human command now requires original-counterexample construction C and uniqueness U in equal research shares, superseding old UNIQUENESS_ONLY/human-closed construction bans. It does not supply any mathematical premise.

The central missing input is the actual cross-wall source compatibility: U needs a constraint excluding a second complete zero wall/all legal comparison cells; C needs an exact compatible actual-source pair while retaining both whole connected boundaries and radiation. The most developed U skeleton is reviewedR001 completecomparisongeometry -> native62generaloriginalsource/component/cover -> native45zero singularcoordinate-logloss -> presentlyunproved terminalcontradiction onpositiveMixedfaces. The moment/return-energy refinements are author diagnostics, notclosure. C positively follows localtwo-wallinverse -> actualsameplaneillumination -> jointfeedback/compatibility, with genuinelynew2Dseed/fullcontrol/connectedtopology gaps.

The auxiliaryW program is finished: f5 pays wholeactualsource, a1c pays completeuniformlargeweight and finiteoverlapALLpositiveweights ononeactualpair. The preciselydefined universalS_W separator isfalse. Its verifiedfailure closes this proposed uniqueness mechanism, nottheoriginaltheorem. No nextWwindow/familyisallocated. Other coherentexactfieldtests mustaddgenuineinformationbeyondthealreadyknownblockLaplace/twocolorpolarizationfailures andsurvivetheacceptedcounterexample.

'''
progress='''## 5. Progress since2010 and control assessment

The prior immutable2010snapshot had22facts and kept two complete Wunits outstanding. Both are now established: globalf5 at20:12 andwholelarge/allweighta1c at20:38. Prior decisions to complete whole-sourceadoption, exactprofilebounds, finitephaseconsumer andSAMEsequencefiniteoverlap producedtheir fullintendedconclusions withoutnarrowing. The fullS_Wviabilityquestion isresolvednegatively; no originalFmatching follows. W is **modest but real progress for the project**, with a definitive auxiliaryrouteclosure and reusableactualsource tools, not substantial progress towardgeneraluniqueness.

The prior original-targetscreens completed with precisepositiveinterfaces and0readynewsourceprobes. The subsequentlychosen max2Mixedhalf-momentprobe endedunproved, withauthorzero-lossenergy equivalences andexplicitfinitecoordinate/sheetobstructions. M is **lack of new accepted proof progress** in18:45:51–20:45:51; native45/62 remain important earlierbaseline andthe newdiagnostic mayguide a realbridge. H,T,P,I,O,A,S,Q,G,L are each **lack of new proof progress** inthiswindow; exacthistoricalpositiveinputs andspecificrevisitconditions survive. F remainsa recordofscopedfailures. No blanketimpossibilityjudgment ismade.

The humaninstruction at20:30 explicitlyopenedoriginalphysicalC andordered3C+3U. Main recordedexactwordsandfollowups,readnewpacket,updatedGUIDANCE/ROUTESandactualnativeTASKs. C1max,C2sub2,C3sub4andU1max2,U2sub5,U3sub1haveconcrete distinctassignments; splitactuallyimplemented20:47:08aftervaluableoldworknaturalboundaries. C is newlyauthorized/untested: **no mathematical progress claimed from allocation**. The project overall has **modest but real auxiliary progress**, remainsunsolved, andnowtests bothoriginalsolvingdirections ascommanded.

Control20:15wascompleted20:27; due20:45:51controlbegan20:46 andcompleted20:51 withall24freshstatements/predecessors, allprior23unchanged, newa1cwholebinding andfullreports, allroutefrontiersandexplicit6allocationdecisions. Nextcontrol21:15:51,macro22:15:51UTC stayanchored. NewindependentUarchitectureassessment isassignedsub1 because definitiveS_Wfailure changesportfolio; maindoesnotdelegatejudgmenttoit. This eventcheckpoint records the strategychange andclosure; previouspublishedsnapshotsimmutable.

'''
danger='''## 6. What is dangerous

- New human authorization overrides old construction bans; historical ban paragraphs are provenance, never current authority. Authorization does not change fixedk/d, unitp, planar connectedmaterial/completeC-infinityboundary/exterior orcompletecomplexF.
- S_Wfalse is not an originalcounterexample. Fourzeroobservables, allpositivepressurematrices oronebackscattermatch do not imply completeF equality. The Wworker is finished, not relabeledC.
- FiniteS-dependent thresholds cannotbeinterchangedwithoneallweightthreshold. Accepted a1c pays finiteoverlap correctly ononefixedsequence; do not pretendthisargument establishes unrelated families.
- C093-C095 originalreviewed3Dtheorems arehighconfidence, not2Dfacts. FullFourier/Hankel/trace/normal/widthandtopology mustberebuiltwhereused. No3DtorusO1illuminationor1/kfarfieldfactorimportedinto2D.
- Naive thinbridges alterwholephysicalsource; leavingcommonexposedzeroarcswithsamefluidgerm engagesR013rigidity. This specificobstacle doesnotproveallconnectedrealizationimpossible.
- R014's linearround-seedcokernel, R015radialband andR017symmetry/rankexclusions haveexactspecialscopes. R016Sym2control presupposesanexistingcompleteisolateddoublekernel; a chosen2-modeblockisnotthatkernel. C001floatingdecreaseisnotnearrootcertification.
- R001completecomparisoncellsandhiddenfluidcannotbereplacedbyonlyunboundedcommonexterior. Rellichdoesnotcontinueacrosssourcewalls; finiteGreenresponsesdonotfollowfromoneasymptoticplane coefficient.
- R012wholekernelone-colorunitpairings arepositiveachievements; combiningcolorsretainsunitcompensation/normaljumps/volumehistory. LoggrowthcontrolisnotabsoluteFubiniorannihilation.
- Native62originalcomponent/pi/mu and45zerosingularloss do notpayhalf-moments,properprojection,finiteglobalsheets orzeroMixedmass. Newenergy equivalences areauthorresearchuntilgated; oldercommon-singular-atomtestdoesnotmeetnative45.
- Target-planeantiStokeswidthisnotoriginalharmonicmass. Liftedstripbarrierspaycontrolledentrancesonly; fullreturnhasallfutureexcursions. Fixed-slicefiniteorderdoesnotgivea restrictedgrowthtract/constant-modulussides.
- Native45joint-infinitycompactvexpansion failsatfinitecoordinatev->0; collisionzonekeepsHankelargumentbounded; crudeQtaildoesnotpaysheetexceptionsatn<=T^1/8. VanishingrowJacobianonalivebranchisnotafreeinverse; smallquotientdenominatormaybecanceledbycoordinate derivative.
- Exactnonlocalreflectioncontainscompleteintegrals/iteratedhistory; innerphysicalwallneednotanalytic. A reflectedgermneednotoutgoing. Index/crossingformsandfullCauchyrelationsdo notsupplyfixedsourceexclusion.
- PointwiseLaplacepositivitydoesnotgiveblockpositivity, but merelywritingcrossweights/polarizationisnotnew: priorblockHankel/twocolorcosts mustremain. Extra mathematicaltests areallowed; extrameasuredinputs arenot.
- f5's allfiniteorders/profilemoments are not a convergentfixedKseries, arbitrarysmoothshape theorem, actualerrorderivative or relativeboundatpathcancellation. Samegeometrysourcecutoffcancellation isnotcrossobstaclecancellation. Exacthashbinding isnotpersonalfullproofreading ornewverification.

'''
missing='''## 7. Missing bridges

1. C1 actual-source root: find two strictlyseparatedadmissibleJordanwalls with Tr_outer(p+s_inner)=0 forcompleteactualinnerDirichletsolution, andproveallgeometry/fullFconsequence. Fullrealshapeinverse/viableseed/correctionbound unpaid; nofreesource.
2. C3 localconstructioninterface: a viable2Dcomplexdoublewallseed, COMPLETEFourierkernel/cokernel andrealphysicalshapecontrols, positivewidthinverse andstrictcompatibilitymargin. RespectreviewedR014-R017obstructions; localfreeinputsectionaloneisnotoriginalroot.
3. C2 connectedrealization: finite2Dconnectedcompleteboundary responseunderoriginalunitp realizesrequiredlocalinput/controlcontract withallscatteringfeedback anduniformmargin. Topology/sourcecorrection andplanarremoteamplitudecontrol unpaid. Jointdegree mustuseonefixedfinitephysicalconfigurationthroughlimits.
4. M/U: onexactnative62S/pi/mu, derivea completephysicalsourceconstraint incompatiblewithbothpositiveMixedGreenmeans. Current smallerprobes arefullfinitecoordinatecollision/sheetasymptotics withsummableoriginalexceptions, orintegratedfullpairedderivativecontrol oforiginalGreenreturnenergy. Evenfinitehalf-momentdoesnotremoveC010/R012compensation.
5. H/T/P/I: actualnormalimage/crosscellsourceexclusion atallmultiplicities andalllegalhiddenfluid; a genuinefinitefiberselector ornewsource-sensitivephase/indexbound, notpaidinterface repetition.
6. O/A/S/Q/G/L: retainexactsingle-column/distributional/resonantinputs; lawfulzero-wall-preservingnonlocalcontinuation; independentlysuppliedpositivehost;fullrealzero/periodcontrol; originalfieldouterweightedestimate. Noextraoriginalhypothesesadded.
7. W global/large/allweight bridges CLOSED byf5/a1c. S_Wdead; a genuinelydifferentexactcoherentfieldtestrequiresnewidentity/sourceconsumer beyondexistingblockLaplacetwocolorfailures. NoautomaticnewWprogram.

'''
thinking='''## 8. Current thinking, allocation and clock

Keep the instructed3C+3Uportfolio as continuouslyreplenishedmathematicalwork. C1maxdirectactualsource root andC3sub4localfullspectralcontrol are complementary: thelattermustdelivergenuineadmissiblecontrols, theformerkeepsfixedpthroughout. C2sub2takesadifferentphysicalrealizationroute, where connectedcompleteboundary and2Damplitude arethedecisivenewcosts. ExactreviewedC093-C095positivearchitecture justifiesexploringthese ratherthandefaultreproof orsource-blindimpossibility. None hasyetproduceda verifiedoriginalconstruction; constructionintuition isnot a fact.

U1max2 now attacksfinitecoordinatefullsource/collision/sheetdegeneration afteritsfullmomentfailure; U2sub5 independentlyexaminesintegratedpairedenergy andzero-lossequivalence; U3sub1 probescoherentexactHelmholtztestsandassesseswholeUarchitecture aftera1c, explicitlydeduplicatingblockLaplaceandtwocolorpolarization. Noqualifiedprobeisclaimedfrompriorzero-resultreadings; thesearemain'sboundedinitialchoices withconcreterisks. Alltasksnamepaidresults/newgaps/siblings. Exactnativehandoffrecord inHALFACK; no activegate, mainholdsonefutureturn. WholeWacceptedandnaturallyended, no furtherWfamily.

For thenextfourhours synthesizeactualconstructivereturns, tightenorredirectspecificdesigns onconcreteevidence whilepreservinghalfC/halfU. AcompleteCcandidategetsindependentwholeproofattentionandnativegatebeforebeingused; so do substantialnewUlemmas. Do notspendworkerroundsoncosmeticequivalenttargets. If localCseedfails, seekthebestdifferentseed/controlorconnectedphysicalmechanism ratherthanretiretheauthorizedCcampaign. IfUenergy/asymptoticprobesrepeatknownfailures, combinecross-approachinformationandlookforanactualsourcewitness, notnewnotation. No beliefintheoriginaltheorem'struthisusedasapremise.

Control20:45:51completed20:51. Next30minutecontrol21:15:51UTC; mandatorymacro22:15:51UTC; originalanchor10:15:51unchanged. Latestmandatorymacro18:15published1825. SamepersistentGoal01a15df5-877c-7f63-bc37-e4d60699fa36active, no fixedresearchstopdeadline, nofinalafterACK/checkpoint. This materialeventrecorddoesnotresettheclock.

'''
parked='''## 9. Parked for the operator

No approvalorclarificationneeded. The explicitcurrenthumancommand alreadyopensoriginalcounterexampleconstruction andsupersedesoldban; no newpermissionflow. Samefixedmathematics,Goal,model/account,6researchplusmainandatmost1verifier. No externalpublication/messagesorotherprojecttakeoverauthorized. Reviewedhistoryhighconfidenceandnewdependencygate disciplinepersist. No completeoriginalresultisclaimed; declaringtheoriginalproblemfinishedremainstheoperator'sdecisionafterafullverifiedendpoint. Continuebothdirectionsmeanwhile.
'''
header='# Original counterexample/uniqueness equal allocation; complete auxiliary separator falsification — sff2d-connected\nTimestamp: DRAFT\nTrigger: explicit3C+3Uhumanstrategycommand, actualnativehandoffs, globalf5andwholeallweighta1cacceptance, control20:45.\n\n'
draft=header+heads[0]+'\n\n'+(r/'PROBLEM.md').read_text()+'\n\n'+verdict+key+heads[3]+'\n\n'+(r/'ROUTES.md').read_text()+'\n\n'+progress+danger+missing+thinking+parked
assert (r/'PROBLEM.md').read_text() in draft and (r/'ROUTES.md').read_text() in draft
assert draft.count('Timestamp: DRAFT')==1
for h in [heads[0],heads[1],heads[2],heads[3],'## 5. Progress since2010 and control assessment',heads[5],heads[6],heads[7],heads[8]]: assert draft.count(h)==1,h
facts=list((r/'fact_graph/facts').glob('*.md'));assert len(facts)==24,len(facts)
assert all(f.stem in draft for f in facts)
(r/'.checkpoint-drafts/current.md').write_text(draft)
print(f'Complete private draft: {len(draft)} characters;24facts;all9sections;exactPROBLEM/ROUTES. Not yet published.')
