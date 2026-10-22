"""Administrative record updates after three natural returns."""
from pathlib import Path
from datetime import datetime,timezone
import json,re
r=Path.cwd(); stamp=datetime.now(timezone.utc).isoformat()
replacements={
'| C1 | stage11n，running round24 | 有限曲率非圆实心环面原题严格N构造，完整原p/全部三维响应；先核C081/C103，避免重复远近圆disk失败 | 20:58UTC新TASK assign/cmp/start；n23自然失败报告全文读后接续 |':'| C1 | stage11n，running round25 | 小正开口共振流体腔的真实原p激发能否跨越完整双壁源缺口；复用C049/C050全Schur/Gram，保持两个完整CB | 21:33:53UTC前新TASK assign/cmp/start；n24完整自然失败报告已读，不重复小isospectral分支 |',
'| C2 | sub56，PID976300 | R019已审辅助entire入射双壁族向t=1原单位p的全局延续；查真正的几何逃逸/退化/源失配边界 | 21:13:22UTC新原生任务；正颈宽完整卡及最终变分补充自然结束并main全读 |':'| C2 | sub56，PID998987 | 大而有限的原p反射体是否提供完整闭合双零壁；检查全部侧帽/背帽/阴影的真实误差，不以中心驻波代替 | 21:32:56UTC新原生任务；homotopy完整返回全读，旧局部全局延续无成熟probe |',
'| U1 | stage11r2b，running round25 | 零体积核心邻域中任意完整未知体的统一出射逆/真实源预算，核C043phase032；不偷用双向Mosco | 21:09:04UTC前新TASK实际round25，保留有价值在途证明 |':'| U1 | stage11r2b，running round26 | 原单位p固定oblate参考场跨focaldisk的实际非H1延拓证书；全模态双面跳跃/能量，复用C142精确原场 | 21:32:56UTC前assign/cmp/start；r2b25统一逆/原源budget整稿自然完成，尚未验，不重证旧椭球唯一性 |'
}
for name in ['ROUTES.md','expert_guidance/GUIDANCE.md','HALF_ORIGINAL_COUNTEREXAMPLES_ACK_20261022.md']:
 p=r/name; s=p.read_text()
 for a,b in replacements.items():
  assert a in s,(name,a)
  s=s.replace(a,b,1)
 s=s.replace('当前21:25UTC核实六份研究','当前21:34UTC核实六份研究',1)
 p.write_text(s)
late='''
## 21:34自然返回后的实质接续（21:15控制的后续事件）

21:28复核发现n24/r2b25/sub56均自然结束，先全文读两完整报告212452Z/212424Z与homotopy全卡、U全S/RESULT及C全RESULT，才接新任务；短暂收件/判断/写完整TASK的空档不称live。共享综合GM22a444ccbafc0717，所有结果未接受。

n24 GM63bd1d93f6bdf536给精确finiteR=4完整curvature双本征值、保持双重谱的nonmirror合法CB分支，但原unitp的完整outerconormal距全shellnormal空间严格为正，并稳定在此小分支；全m列未漏。跨正间隙phasequotient的smoothing使有限增广后等阶L2右逆不可能，不否定analyticwidthloss。判定不再研究此小谱分支；较大/奇异拓扑变化未被排除。新n25采用真正小正开口流体共振腔的原p激发，复用C049/C050实际Schur/Gram而非自由幅度，检验order-one外迹修正能否消全source缺口；内部质量大不等于外墙匹配。此singular入口和旧uniformlyregular小形变不同，仍untested。

sub56 homotopy卡定位首缺为完整非微扰解析约化/控制边界，普通tracephase映射compact加finite不能套Fredholmdegree；旧R019小t degree不是根连续选取。受控内类给外wall有限半径、C043(C)限制t→1小cap、C137完整双源budget迫离近参考盒，均未付globalendpoint。该版本parked于新重叠物理图/加权inverse和非零控制余量。C2自然转大有限reflector全闭wall架构，首查side/rearcaps/shadow真实全范数而非无限plane局部驻波；不是再问homotopy紧性。

r2b25 GM030158f23ed65c17整稿提出独立uniformfullV_B'→V_B逆和originalp H1/whole source H-1 budget，对固定zero-volumeK、connectedcomplement、所有仅限于小邻域的smoothB，保全部DtN/核/anti-dual，不用Mosco或smallcap。几乎零列先radiationzero→offKcompleteHelmholtz→ambientweakzero→Garding排集中。完整consumer在独立actualH_A无ambientH1延拓前提下排这些B。作者层面modest but real的新独立预算，尚未接受且未给新物理参考家族。新r2b26直接核oblate全实际field的两面jump/non-H1，不从namedcut/positivecap/旧exactunique推证书；旧exactall ellipsoid成功保留。未接受budget不作新任务前件，certificate独立研究；下次只在整个对象有用且whole审读后考虑gate。

新实际份额C=n25/sub56PID998987/sub57PID984275；U=r2b26/a25/sub58PID986671。全部3C3U均有新的完整任务或保留在途，单gate仍a25，无新角色、无强停或其它项目操作。泛型X已接受9c6765dbbdd8695f；新作者预算和三个C失败不得混作接受结果。下次21:45:31、macro22:15:31UTC不变。
'''
with (r/'ROUTES.md').open('a') as f:f.write(late)
with (r/'HALF_ORIGINAL_COUNTEREXAMPLES_ACK_20261022.md').open('a') as f:f.write(late)
statep=r/'control/launch-20261021/HALF_SPLIT_CURRENT_STATE.json';state=json.loads(statep.read_text());state['observed_at_utc']=stamp
state['C']=[{'role':'stage11n','round':25},{'role':'sub56','pid':998987,'start_utc':'2026-10-21T21:32:56Z'},{'role':'sub57','pid':984275,'start_utc':'2026-10-21T21:20:32Z'}]
state['U']=[{'role':'stage11r2b','round':26},{'role':'stage11a','round':25},{'role':'sub58','pid':986671,'start_utc':'2026-10-21T21:22:55Z'}]
statep.write_text(json.dumps(state,ensure_ascii=False,indent=2)+'\n')
p=r/'.checkpoint-drafts/current.md';s=p.read_text()
s=s.replace('U N2/X1：r2b25零体积core完整源预算探针；a25完整prolate强解析全fiber单次gate；sub58恢复例外X新独立历史机制。genericX已经支付，但两N方向/exceptionalX留存；参考stronganalytic推广不能拼成allCB。C3：n24有限曲率连通环面seed；56已审辅助entire族向原p终点的全局延续；57镜像原CB的完整oddFF匹配。','U N2/X1：r2b25完整uniformsource预算作者稿已交，r2b26接实际oblate非H1证书；a25完整prolate强解析全fiber单次gate；sub58恢复例外X新独立历史机制。genericX已经支付，但两N方向/exceptionalX留存；参考stronganalytic推广不能拼成allCB。C3：n25奇异共振腔实际原source构造；56大有限反射体全部闭wall检验；57镜像原CB的完整oddFF匹配。',1)
# Keep exact earlier mathematical records, explicitly superseded by this final event synthesis.
before,tail=s.split('## 4. 当前完整路线板',1)
_,after=tail.split('## 5. 自2041快照的进展，逐路线评价',1)
before+='\n### 21:28后新返回及当前期待的覆盖\n\n以上21:15时点的n24、r2b25、sub56在途预期现由下列完整新返回覆盖，不据旧段再派旧轮。\n'+late
s=before+'\n## 4. 当前完整路线板\n\n'+(r/'ROUTES.md').read_text()+'\n## 5. 自2041快照的进展，逐路线评价'+after
s=s.replace('r2b25新zero-volume-core probe尚untested。','r2b25新zero-volume-core probe现有完整肯定作者证明，独立fullsource预算为modest but real作者推进；其实际non-H1消费者前提仍未付，r2b26证书任务untested。',1)
s=s.replace('新n24有限曲率/56globalhomotopy均untested，非成果。','n24有限曲率精确局部谱族成功但actualsource距正，56globalhomotopy无非微扰解析约化，均已明确scoped失败，不重复；新n25singularpocket/56finitefullreflector仍untested。',1)
s=s.replace('C1：有限非圆toroidal actualp几何中的完整第二零壁、真实source控制及全墙增广逆/控制根；C2：已审f_t族在实际合法有界形状域上的globalcontinuation与边界不逃逸，直到恰t=1；','C1：完整合法小正开口共振腔在原p下的实际全外迹修正与第二整wall/实墙逆/控制根，不只放大内mass；C2：大有限reflector的全部帽与阴影实际误差是否小到可修完整闭wall；旧f_t延续返回需新全解析chart/控制余量；',1)
assert all(f'## {i}.' in s for i in range(1,10))
facts={q.stem for q in (r/'fact_graph/facts').glob('*.md')};assert len(facts)==58
assert facts<=set(re.findall(r'\b[0-9a-f]{16}\b',before))
p.write_text(s)
print(stamp,'Late returns folded into private draft and current records; not yet published.')
