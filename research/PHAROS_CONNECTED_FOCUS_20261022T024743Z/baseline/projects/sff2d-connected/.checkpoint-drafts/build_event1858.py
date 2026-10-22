from pathlib import Path
import re

root=Path('.')
old=Path('checkpoints/sff2d-connected_2610211825.md').read_text()
state=Path('.checkpoint-drafts/event1858_state.md').read_text()
handoff='''## Actual low-Airy handoff — 2026-10-21 18:58:30 UTC

Max2 explicit RELEASE928d9a2acec51da9 at18:56:36.794855 was fetched in full after entire unique report185545/structuredverdict/readback/intuition/ledgers and exact repeatedfact/audit bindings were read. Native842 statement/proof EXACT after onlyterminalLF removal; no new mathematical text. NaturalSTOPPED confirmed. Main individuallyassigned/started tasks/max2_low_airy_all_angle_bridge_20261021.md at18:58:30. NOgate. Allthreeworkers now have distinct newproof tasks and NOsubmissionpermission; verifierturn unassigned, noverificationinflight. The complete local1426candidate awaits sub5wholeaudit before any adoption/gate choice; criticalproof stillunderconstruction. No automaticregistrationonlygate. Sixresearchseats remainmax/max2/max3/sub2/sub4/sub5. Next19:15:51/22:15:51unchanged.
'''
p=Path('ROUTES.md');s=p.read_text()
if handoff not in s: p.write_text(s.split('\n',1)[0]+'\n\n'+handoff+'\n'+s.split('\n',1)[1].lstrip())
p=Path('control/VERIFICATION_QUEUE.md');s=p.read_text()
if not s.startswith('# Single native verification turn — CURRENT 2026-10-21 18:58:30 UTC'): p.write_text('# Single native verification turn — CURRENT 2026-10-21 18:58:30 UTC\n\nUNASSIGNED. Native842 fully accepted, report185545/fullreadback complete, explicit RELEASE928d9a2acec51da9 fetched; max2 naturallystopped andnowindividuallystartedlow-AiryproofwithNOgate. Maxcritical/max3globalbulk alsoNOgate. No in-flightverification. Local1426candidateawaitswholeaudit; no successorautomaticallyauthorized. PreviousCURRENTlabels belowaredatedhistory.\n\n'+s)
brief='''## 最新接续 — 2026-10-22 02:58 香港时间

当前实际6名研究角色：max临界区全角比较；max2小参数全角桥接；max3完整源场全局拼接；sub5局部源场1426行候选全文审查；sub4有限阴影弧两相位下界接口；sub2原目标全局源架构。分别于18:43、18:58、18:52、18:52、18:56、18:52UTC启动当前任务。没有因旧上限空置容量；未启动的登记工人会超过6名预算。当前无在途验证，任何下一项须由main另作完整分配。

新事实209e370a8eed8fc1支付精确作用量实际上界和完整残差逆；842659e279146cc0支付同一序列固定次临界区间的全角比较。小参数、临界及全局场工作仍未证明；原一般唯一性未完成。完整当前记录在ROUTES、control/BEAT_20261021T1846.md及各TASK。

历史入口继续为materials/history-preservation-20261021/README.zh-CN.md、USER_CONTEXT.md和49项固定版本/原审查绑定；扩容入口为materials/parallel-expansion-20261021/START_HERE.md及POLICY.json。完整原审查历史仍作高可信基线，未登记不等于数学错误。C093—C095的局部解析输入逆、同一原平面波远材料实现、完整反馈联合闭合，具体用于本轮“实际来源识别—全局拼接—统一余量”的任务设计。R001—R017保留；三维反例只作方法和普适断言的反检验，不导入二维。

本轮定向阅读：局部Poisson旧稿审查489行、复观察源支撑218行、小Airy全角方案333行、最新工人完整独有报告和两项验收绑定均已读。后续原件阅读由具体consumer触发：sub5新1426行完整候选及实际层比较；sub4相关传播/原相位来源；sub2若发现新全局源输入再窄读一手原文。不重审整库。用户原话与取代旧并发条款的GUIDANCE保持。
'''
for name in ('PARALLEL_EXPANSION_ACK_20261021.md','HISTORY_REUSE_ACK_20261021.md'):
 p=Path(name);s=p.read_text();s=s.replace(state+'\n','',1)
 if brief not in s: p.write_text(s.split('\n',1)[0]+'\n\n'+brief+'\n'+s.split('\n',1)[1].lstrip())
p=Path('control/BEAT_20261021T1846.md');s=p.read_text()
if handoff not in s: p.write_text(s+'\n'+handoff)

section=old.split('## 3. Key theorems, historical inputs and expected statements\n',1)[1].split('## 4. Route board copied verbatim',1)[0]
ids=['f6548348a72fbee7','20f9e688b3a33c06','0535d8ff0f63926f','d485c004149d13c6','0e9e4b0317bb0e20','e4c1af8963ee1d40','51d952a7eaff5c6e','459d8bd60c5aab79','f783607d295976c1','a857c2f17dbf9392','45afb76ace565c1e','0cd40f0fda527b7d','4a6b18fc73ef4082','62d3bf00a06845a8','afc7bf50e4a69c17','16c7be934476f547']
blocks=re.split(r'(?=^\*\*)|(?=^### )',section,flags=re.M)
est=[]
for fid in ids:
 matches=[b for b in blocks if b.startswith('**') and re.search(r'[0-9a-f]{16}',b.split('\n',1)[0]) and re.search(r'[0-9a-f]{16}',b.split('\n',1)[0]).group()==fid]
 assert len(matches)==1,(fid,len(matches))
 est.append(matches[0].strip())
key='### Established native statements\n\n'+'\n\n'.join(est)
key=key.replace('Accepted15:47UTC','Accepted15:45:59.580641UTC')
compact=section.split('### Late established compact diagnosis — e0460bad3d8c889a\n',1)[1].split('\nMaxendpointadoption ',1)[0]
compact=compact.replace('Max2fullreport/releasependingatpublication. Thislateacceptance isoutside thefixedrolling16:15:51–18:15:51 progresswindow.','Full report182310 and explicitRELEASE1359b9cd9c57cdf0 were subsequentlyread before209gate. The18:21:41 acceptance isinside thiscontrol16:45:51–18:45:51window; theolder1825macrocorrectlyexcluded it fromits18:15:51cutoff.')
key+='\n\n### Established SAME-sequence compact theorem — e0460bad3d8c889a\n'+compact
endpoint=section[section.index('**Complete exact-action upper/error candidate'):].split('\n\n**All-direction',1)[0]
endpoint=endpoint.replace('**Complete exact-action upper/error candidate, AUTHOR UNVERIFIED**','**Accepted complete exact-action upper/error/bijectivity theorem, fact209e370a8eed8fc1**')
endpoint=endpoint.replace('GMde9202e8570e7519, full834-line manuscript','OriginalauthorGMde9202e8570e7519, full834-line manuscript')
endpoint=endpoint.replace('Main read full409-line independent audit of every proof/report line and all source bindings; no substantive gap identified, not acceptance.','Main read originalfullproof/409audit, subsequent278adoptionaudit/151diff and completeuniqueacceptedreport183731; exact875lineadoptionbinding. Accepted18:36:20.307281, direct0cd/51d, sourceadoptiondb396, verification77c1187eecb214c4/run182954_98228e2b0952 correctfirstcall/noerrors/gaps/hints/write_error. Explicitreleasee587read.')
key+='\n\n'+endpoint
angle=section[section.index('**Complete all-angle subcritical candidate'):].split('\n\n**Complete source-annihilator',1)[0]
angle=angle.replace('**Complete all-angle subcritical candidate, AUTHOR UNVERIFIED**','**Accepted complete all-angle subcritical theorem, fact842659e279146cc0**')
angle=angle.replace('The manuscript claims','The accepted proof establishes')
a=angle.index('Main read the entire unique reportfrontmatter')
angle=angle[:a]+'''Main read complete207-line independent audit and406-line adoptionaudit, uniqueacceptedreport185545, fullstructuredverdict, intuition/change/reference/versionledgers and exactfullnative/payloadbinding. Original857-line proof independentlyreadbysub4/max2; notclaimednewpersonalmainfullreading. Sourceadoption0b5098c4b3e2b2c0, verification9796b614d0fef9ca/run184545_fa9ec710d5c5 correct firstcall/noerrors/gaps/repairs/write_error; accepted18:52:41.870083. No newexternalpremise orchangedstatement/proof. Explicitrelease928d9a2acec51da9 at18:56:36read. No nearzero/critical/growingt/allweight/fullF conclusion.'''
key+='\n\n'+angle
historical=section.split('### Historical carrying statements retained from the previous snapshot\n',1)[1].split('**Accepted complete paired-source',1)[0]
expected=section.split('### Expected statements, unchanged or precisely restated\n',1)[1].split('### Late established compact diagnosis',1)[0]
expected=re.sub(r'^- W:.*$', '- W: S_W universal separation remains unresolved. SAME459dcompacte046, fixedsubcriticalallangle842 and far-tail51d are paid; exact-action209 is a reusable upper/error tool. Remaining concrete complete units are allanglelow-Airyuniformbridge, allanglecriticalfiniteoverlap, wholeoriginalsourceglobalbulkdefect and its sharp two-real-phasefinitecapconsumer. Local1426selector is a complete AUTHOR candidate underwholeaudit, notfact. Oneallweight-positive actualpairwouldrefuteS_W butwouldnotbeafullFcounterexampleorprovetheoriginalgoal.',expected,flags=re.M)
key+='\n\n### Reviewed historical carrying statements\n\n'+historical+'\n### Expected statements and remaining original-target bridges\n\n'+expected
key+='\n\n### Current author/advisory mechanisms and exact evidence limits\n\nThe full current source-selector, geometry, low-Airy and global-source mechanisms are recorded in section8 and the copied board below. They remain AUTHOR/ADVICE unless named above as nativefacts. Prior partial local1b1 and free-launch91d retain their scopes; daa88 is the coherent successor, not a revocation of their valid mechanisms. Old source screens and historical expected statements are preserved in the full board; no positive historical entry is silently discarded.\n'

verdict='''UNPROVED. Nineteen native facts, no terminal original-source exclusion. The fixed arbitrary smooth connected planar single-unit-plane problem is unchanged. The central missing input is a genuine condition from that ORIGINAL source which excludes a second complete zero wall, preserving all comparison cells, hidden fluid and multiplicities.

The most developed global skeleton remains reviewedR001 complete comparison geometry plus native62 general physical-source entrance to the original component/disk, native45 zero coordinate-log loss, and a still-missing source contradiction on the positive Mixed faces. The last four global screens supply legal continuation, exact source-line/Robin identities, real quadrature selection mechanisms and same-data observation continuation, but none yet pays physical-wall selection. A new independent decomposition search explicitly synthesizes these failures and retained historical positives; no primary is selected by pretending a restatement is progress.

AuxiliaryW now has SAMEsequence compact positivitye046, complete fixed-subcritical ALLangle842, and exact-action arbitrarybulkerror209 in addition to prior signed/profile facts. Its bounded endgame requires finiteuniformcoverageorprecisefailure, not more fixedwindows. Even success at oneallweight-positiveactualpair would only refuteS_W. It would neither proveuniqueness nor produceequalfullF. Three proof tasks address concrete nonduplicate residual gaps; onehelper keeps original-goal architecture active. Current local source candidate is not yet a fact, and a full upper inverse is not a lower or a constructed source.
'''
progress='''Baseline is immutablecheckpoint1825. Its endpointadoption led to whole accepted209; allangleindependentadoption then led to whole accepted842. Compacte046 wasalreadyincludedin1825 andisnotcountedagainasnewsinceit. Local selector successor yielded completeAUTHOR1426linecandidate, with an exact direct-layerbuffer mechanism underindependentaudit; noacceptedlocalfield. Its priorwhole489audit found a concrete phase sign andmissingwrittenmomentinduction, bothincorporated byauthor, whilepreservingcorrectmechanisms. Effectiveactiongeometryandlow-Airyreports producedconcreteconditionalconsumers/probes, notfacts. Complexobservationprimaryscreenproducedfivepositivemechanismsbutzeroqualifiedworkerprobes;newglobalsynthesisisuntested.

Strict rollingwindow16:45:51–18:45:51: W **modest but real progress** throughafc/16c/e046/209; M **modest but real progress** through62at16:47:12. 4a16:22,45at15:21:42 and0cd15:45:59areearlierbaselines.842at18:52:41islaterthanthiswindowandisaseparatelateacceptedgain. H/T/P/I/L/O/A/S/Q/G: **lack of new proof progress** ontheiroriginal-sourcebridges, positivehistoryretained. C human-closed,nooutputgrading. Project: **modest but real auxiliary/interface progress**, no substantialreductionoftheoriginalterminalsourceexclusion. No newhumaninstruction,primaryselectionorbroadrouteabandonment.

Every1825allocationhasaconcreteoutcome: maxendpointaccepted/releasedthencriticalproof;max2compactcompleted/releasedthenallangleadopted/accepted/releasedthenlow-Airyproof;max3actualselectorreturnedthennewglobalbulkproof;sub5wholeoldPoissonauditreturnedthennewwholecandidateaudit;sub4geometryreturnedthenlow-Airyreturnedthenfinitephaseconsumer;sub2complexobservationreturnedthennewglobalsynthesis. Newassignmentsareuntested,notprogressbytheirsize. The independentglobalreviewwillcomparethisboundedauxiliaryendgameagainstanynewsource-sensitiveglobalprobe.
'''
danger='''- Historical unregistered is not false. ReviewedR001–R017 andC093–C095 localanalyticinverse/same-plane finitefar-materialrealization/jointfeedbackremainhighconfidenceatprecisescope. No3Dcounterexampleimport, corpusreprooforhuman-closedconstruction.
- Samegeometry/sequence andonefinalK matter: fixedS orfixedcompactI boundsdonotcover movinggaps. Native0cd boundedZalreadyclosed; low-Airyremaininggap isgrowingangles.842constantscannotbetakentot=0orpole. Fullbadwalls/trace/chi remain.
- Native209paysfixedA0logK/N endpointwidthandentireforcing, notA0(K), fieldconstruction, phaseorlower. A residualconsumerrequiresactualbottom/toplifts,normalcutoffs,tangentialseams,bothpaths,periodicityandfullsourcefeedback. Keeporiginalplaneinbothcomparisonfieldsbeforecancelling.
- OldlocalPoisson27hadpositivecubicphasewhereitsownintegralrequiresnegative. This affectsleadingcurrent, thoughfielddefinitionwasalreadycorrect. Fullnormalmomentinductionisneededforhigherforcing; zeroDirichletoperator-domainisnotthenonzeroboundaryPoissonfielddomain. Bothnowrepairedinauthorcandidatebutnotyetaccepted.
- A freebackwardlaunch ispolynomialonEACHfixedlogbuffer. OnlyaKdegreeindependentbufferwidthcanmakeenlargingbufferselecttheactualsource. Newnegativeweight/Sobolev/cutoffproofmustpaythisquantifier; repeatedformaloutgoingnessdoesnot.
- Geometry's strict effective-actiongap isnotactualphasemass. TworealcomponentsneedfullGramcontrol;Γ=minactionsisonlyanormweight,notareplacementcomplexphase. Coarseexp(-CK)lowerdoesnotpayAiryscalegap.
- SameFcomplexobservationandmodeltestoperatorsarelegalwithoutnewmeasurement, but equivalentcarriers/exteriorcontinuationsupportneednotbephysicalwalls. Actualdiskdoublefactorialsrefutenaiveindicatoridentification, notdiskuniqueness. Realquadraturemin/maxrequiresunpaidorder/minimization; complexdensityaloneisnotanexcusetodismisspositiveanalyticRadonweights.
- Zerooriginalsingularloss/legalchartcontinuation/strictcouplingcontractiondonotgiveoriginalhalf-momentsorzeroMixed. Retainactualsourceperiods,arcs,hidden sheetsandharmoniccompletionvariance. Finiteisofieldisnotleast/unique.
- Exactacceptancetimesgovernprogresswindows. Nativewholecorrectfactshaveauthority; oldadoptionGMunverifiedlabelsareunchangedprovenance. Text-onlyfinitecertificatesneedwrittenbounds; nooldcomputedintegerreplayasproof.
'''
bridges='''1. M/H/T/P/I: on the SAME actual source/component/disk from62, establish a complete source relation incompatible with the two positive Mixed faces, or another global full-cell normal-image exclusion. A half-moment legalizes integrations butdoesnotitselfremoveC010compensation. A finite-fiberoperationmustnotassumeanequaldata path.
2. W low-Airy: SAME459dsmall-delta, oneS*,t*,K*,c*, completeDeltaPi>=c*sigma^-4I forallsigma∈[S*,t*N],alla. NewpositiveweightedmodelmassG andcompleteactualrelativeerrorR at1/sigma and1/N scales are specifiedinthecurrentmax2TASK. Native0cdboundedZisreused.
3. W critical: fullallanglefixedinterval[t_lo,T_hi] acrossouterpole, T_hi=(Tg+Tdelta)/2>Tg, withcompleteinner/negativeouterupper andrealphaseloweronSAMEroots. Maxownsit, noresultyet. Prior7c30boundedZcandidateisnotacceptedseparatelyorforgotten.
4. W local/globalactualsource: daa88full1426localID_Jcandidateawaitswholeaudit/nativegate. NextglobalfieldmustcombineilluminatedGO,originalPoissonpatches,bothcreeptransports,lifts,cutoffsandperiodicseams withENTIREexp(NΓ)bulkdefectO(K^-M);209thenpaysactualcurrenterror. Currentmax3TASKdefinesexactcomparisonforcingandkeepslocalinputprovisional.
5. W finitecapconsumer: onfinitepositiveouterarcsfromadvisorygeometry, obtainactualreal2x2Gramweightedbyexp(2NΓ) atpolynomialorexp(-2xiN)losswithxi<fixedgapbudget, retainingotherbranch/returns. Sub4testswhichoutputofglobalfieldis sufficient. Togetherwith209upperandgeometryitcouldgiveallt>=Tg, butnoglobalpositiveclaimyet.
6. O/A/S/Q/G: retainpreciseoriginalhypothesesontheboard—singlecolumndistributionalsourceselection,lawfulnonlocalreflection/access,independentpositivehost,fullrealzeroinclusion/globalperiods,originalfieldweightedoutercontrol. Noneispromotedbyanalogy.
'''
section8=state+'\n'+handoff+'''\nNext four-hour plan: complete the three explicitproofconsumers and their independentreadings; serializeonlyreadywholecandidates; preserveactualsourceandhistorybindings. Compareanyqualifiedglobaloriginal-sourceproposalagainsttheauxiliaryallocationatnaturalhandoffs. No newfixeddeadline, noautomaticpressure-windowchain, noexternalpublication. PersistentGoal01a15df5-877c-7f63-bc37-e4d60699fa36active. Nextcontrol19:15:51UTC,nextmacro22:15:51UTC,anchor10:15:51.\n'''
parked='''No clarification orpermissionisneeded. Userexpanded6research/8totalbudget, fixedPROBLEM/currentmodels/account, atmostoneverifierandhuman-closedphysicalconstructionremain. Alloriginalinstructions/GUIDANCEandconciseupdatedACKspreserved. Targetunprovedandnotdeclaredblocked. Goalcontinues. Changesofgoal/human-closedrouteoroutwardpublicationaretheoperator'sdecisions; noneisbeingrequested.'''
out='# Exact-action and all-angle source interfaces accepted; global source exclusion remains open — sff2d-connected\nTimestamp: DRAFT\nTrigger: material209/842acceptances and source-consumerhandoffs duringcontrolanchored18:45:51UTC.\n\n'
out+='## 1. Fixed goal (verbatim PROBLEM.md)\n\n'+Path('PROBLEM.md').read_text()+'\n'
out+='## 2. Verdict and global skeleton\n\n'+verdict+'\n'
out+='## 3. Key theorems, historical inputs and expected statements\n\n'+key+'\n'
out+='## 4. Route board copied verbatim\n\n'+Path('ROUTES.md').read_text()+'\n'
out+='## 5. Progress since1825 and control assessment\n\n'+progress+'\n'
out+='## 6. What is dangerous\n\n'+danger+'\n'
out+='## 7. Missing bridges\n\n'+bridges+'\n'
out+='## 8. Current thinking, allocation and clock\n\n'+section8+'\n'
out+='## 9. Parked for the operator\n\n'+parked+'\n'
for fid in ids+['e0460bad3d8c889a','209e370a8eed8fc1','842659e279146cc0']:
 assert fid in key,fid
assert Path('ROUTES.md').read_text() in out
assert all(('## '+str(i)+'. ') in out for i in range(1,10))
Path('.checkpoint-drafts/current.md').write_text(out)
print('Complete draft prepared:',len(out),'characters;19nativefacts;all9sections;fullfixedproblemandliveboard.')
