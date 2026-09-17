# WEB-B01 HANDOFF — R017 / v001

BATCH_INPUT_HEAD = 14a6f1dacc70c8e96cc5f12143c38cfeb50be992
HISTORICAL_SOURCE_HEAD = 4bb6c4d5158b7ab438e3005011f223e639820ead
OUTPUT_BRANCH = author/web-b01-relay-20260913
DRAFT_PR = 94
EXECUTION_MODE = WEB_CHAT_RESEARCH
MATHEMATICAL_STATUS = AUTHOR_CHECKED_CANDIDATE
LOCAL_RH_ACTION = NONE
INDEPENDENT_AUDIT = NOT_RUN
CANONICAL_PROMOTION = NOT_PERFORMED
ORIGINAL_GOAL = UNRESOLVED

## 数学入口与净增量

R015活跃版本仍为WEB-B01-R015/exported_v001_20260914/；既有ACTIVE_SELECTION不改。R017只使用R016同一实际精确场的相位商反射/乘法周期，不重新构造合格后的局部图。

假设原源z!=0且真实D恒零。在已经合法的外角椭圆E_H、H>L=log(1/Q)内，外法向b=gamma_+的约化相位rho=b/b#有有限正余零重数d>=1。新完整因子式：b=exp(i phi)R * B(psi_L)，R#=R，B是由d个非实零因子组成的有限Blaschke乘积。若正余零都在同一半平面，真实实壁约化相位导数严格同号；一般相位驻点数不超过4(d-1)。共同法向零须先约去，不充当相位驻点。

全部相位余零来自c_(j,n)=cosh(s_j+2nL)，0<Re s_j<L。在任何实际可用nL<H处，正余零数和极点数都精确为n*d。普通法向零数至少n*d；若实际完整计数小于n，排除D恒零。

完整对数均值M_b(h)=mean_theta log|b(cosh(h+i theta))|满足椭圆Jensen因子恒等式。D恒零迫使
M_b(h)-M_b(0)>=2d*sum_(j>=0)(h-(2j+1)L)_+，
M_b(h+2L)-M_b(h)>=2d(h+L)。
所以两个已经合法的真实轮廓若有|b|<=M_out、|b|>=m_in>0且log(M_out/m_in)<2(h+L)，即可排除恒等退化，不必先定位每个复零。此检验不要求实壁没有临界零（h>0时）。

这是一项实际法向相位的必要结构及定量排除门，不是已在未知分支认证了该门。取得D不恒零之后才用R016自适应选圈；不能从新公式制造合法匹配域或搬运跨圈+2指标。

## 第一未证项

需要在同一个目标实际有限极限的完整法向上取得能用于计数或两轮廓增长门的严格数据，或证明其共同复杂匹配域。未知全分支是否满足这些增长预算未证；普遍z!=0=>D不恒零未证。原有限控制秩损失、真正匹配域内非Fredholm退化、无合法域和u区间端点继续分开。无新数值双零点、无|z|无界、无原终端A/B。

## 证据与发布（与数学分开）

完整稿WEB-B01-R017/v001/RESULT.md；verify_phase_growth.py、INPUT、全部run1/phase_growth_checks.json、stdout、REPLAY和版本清单已保存。只运行新精确公式检查和作者重复目录重放；旧R016正文只核验哈希，不运行旧solver。

R017_PUBLISH_STATUS = NOT_PUBLISHED
LAST_VERIFIED_REMOTE_HEAD = 14a6f1dacc70c8e96cc5f12143c38cfeb50be992
LATEST_REMOTE_RESULT = WEB-B01-R016/v001/RESULT.md
LATEST_LOCAL_RESULT = WEB-B01-R017/v001/RESULT.md

本轮有界工具发现返回48项GitHub接口，没有写入动作；没有发出写请求，没有服务端安全拒绝，没有新commit。末次PR回读仍为open/draft/not merged，HEAD如上。不要把本地LATEST当远端。R011此前已补传，R003–R007旧链仍未全部远端归档；本批没有重做该归档工程。R017的待发布核心和必要证据均在增量包内。

WEB_SESSION_STATE=CONTINUE
