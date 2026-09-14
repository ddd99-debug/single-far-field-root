# WEB-B01 HANDOFF — R013 / v001

BATCH_INPUT_HEAD = 7ca2d229d32ffbbee7113d23f3912cac11df22ab
HISTORICAL_MATHEMATICAL_SOURCE_HEAD = 4bb6c4d5158b7ab438e3005011f223e639820ead
OUTPUT_BRANCH = author/web-b01-relay-20260913
DRAFT_PR = 94
EXECUTION_MODE = WEB_CHAT_RESEARCH
MATHEMATICAL_STATUS = AUTHOR_CHECKED_CANDIDATE
LOCAL_RH_ACTION = NONE
INDEPENDENT_AUDIT = NOT_RUN
CANONICAL_PROMOTION = NOT_PERFORMED
ORIGINAL_GOAL = UNRESOLVED

## 当前新增

R013处理真实有限极限的外壁简单零情形：g0(mu)=partial_r U0(r_+0(mu),mu)在整个[-1,1]无零。此条件不是两墙逆或C038符号条件。直接用实际组合层势的局部Banach全纯性、固定g0归一化和全函数导数I，构造所有近内壁/原源上的完整外壁标量图R(b)，值于固定小正Bernstein椭圆。R012在该子类尚未关闭的全壁延拓义务因此关闭；不要求常相位、原两控制可逆或匹配Fredholm。

剩余仍是完整函数m(b)，U_b(R(b))=i*g0*m(b)，m=0才是指定源双零壁。离零精确式V=A*eta、W=m+C*eta给可逆三角消元；不能丢虚部。一般Dm的Fredholm性、满秩或全局指标未取得。

若真实底路径b(t)在有限端点Banach实解析延伸，且互异t_n趋向该点时已有精确邻近零记录，则m(b(t))的恒等定理给端点两侧全部小t的真实双零壁。可用有界穿孔复参数域的可去奇点验证路径前件。已有C1/Hölder路径不自动满足它。

对实际给定的有限维实解析底切片b(p)，精确积分J(p)=integral m(b(p))^2定义有限维实解析零集。Bierstone--Milman Theorem5.1及proper提升给积聚不同物理记录的一条非恒定实际解析弧；不假定未知整个分量已经放进该切片。J在零点一阶导数全为零，不能用它搬运+2有向指标。

## 新反检验和非空实例

复用R012真实l0/l1球面场，再令其源参数s(t)=0(t<=0)、exp(-1/t^2)(t>0)。整个底路径C∞且外壁简单，但t>0无邻近完整外零壁；因此实解析路径不能降成C∞。归一化完整失配m=-4*s*mu/(3*pi)，精确平方积分J=32*s^2/(27*pi^2)。测试源不是原l0/l3+plane分支，不用它裁决原分支。

该测试参考点的两法向均为非零实常数，故实际Schwarz Delta恒零，而整外壁标量图仍存在：外壁简单性不能与两墙Fredholm性混同。原l0/l3基点则由精确平方恒等式取得|gamma_+|>=|alpha*v|/sqrt(u^2+v^2)>0，故本稿有原源局部实例；不重报旧存在性。

## 未证与下一步

尚未证明未知有限极限的整壁g0无零、整个实际底路径的参数解析延伸、有限维解析切片覆盖、C038匹配域、Delta非退化或全局取向。有限控制秩损失、非Fredholm符号、外壁临界零、u到J端点须分开。未取得新指定10^-79零点、|z|无界或原题A/B。

下一步核查目标实际有限极限的g0零集和底路径参数解析控制；OS成立时使用整壁m而非重复片上延拓。完整证明、check_elimination.py、INPUT、全部raw、stdout、REPLAY和SOURCES均保留。新代码只核算新消元/平坦反检验代数，4个旧文件只哈希，不运行旧solver或独立审查。

发布以实际提交及固定SHA回读为准。旧R011全文及R003--R007链仍未全部迁入，整体归档PARTIALLY_PUBLISHED；本稿承重旧分析是已发布的R010/R012，R008只供原基点法向实例。所有历史版本不改写。

WEB_SESSION_STATE=CONTINUE
