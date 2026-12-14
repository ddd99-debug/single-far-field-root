"""Rebuild the local AI reader's guide without modifying any frozen archive."""
from pathlib import Path
import hashlib, json, csv, re, io, collections, datetime
root = Path(__file__).resolve().parent
gen = root / 'upstream-rethlas/agents/generation'
base = root.parent / 'cb3d-publish-20261213'
dest = base / 'research/cb3d-20261213'
mem = gen / 'memory/cb3d/original'
refs = gen / 'data/cb3d/original.refs'
history = gen / 'data/cb3d/history'
def sha(data):
    return hashlib.sha256(data).hexdigest()
def read(p):
    return p.read_text('utf-8-sig')
def obj(p):
    return json.loads(p.read_bytes())
def file(p):
    return p.relative_to(root).as_posix()
frozen = obj(base / 'map-readback.json')
state = obj(root / 'resume-exact-20261213.json')
assert state['map_commit']==frozen['commit']=='47c37915b946b0c0c6643b77aefab4506d40908d'
for name, h in frozen['file_sha256'].items():
    assert sha((base / name).read_bytes())==sha((history / name).read_bytes())==h
tsv = (base / 'map-index.tsv').read_bytes()
keys = tsv.decode().splitlines()[0].split('\t')
frows = list(csv.DictReader(io.StringIO(tsv.decode()),delimiter='\t',quoting=csv.QUOTE_NONE))
assert len(frows)==12201 and tsv.endswith(b'\n')
added, groups, counts = [], collections.defaultdict(list), collections.Counter()
def clean(s):
    if not isinstance(s,str):s=json.dumps(s,ensure_ascii=False)
    return ' '.join(s.split())
def add(group, key, status, p, title, related='', line='', digest=None, stamp=''):
    if digest is None:digest=sha(p.read_bytes())
    values=(group,key,status,file(p),line,clean(title)[:405],related,digest,'',stamp)
    added.append('\t'.join(clean(k) for k in values)+'\n')
    counts[group]+=1
known=collections.Counter(Path(r['path']).stem for r in frows if r['group']=='M')
for channel,old in sorted(known.items()):
    src=mem / (channel+'.jsonl')
    snapshot=(dest/'native/memory'/src.name).read_bytes()
    raw=src.read_bytes()
    assert raw.startswith(snapshot) and len(snapshot.splitlines())==old
    for line,entry in enumerate(raw.splitlines()[old:],old+1):
        m=json.loads(entry)
        d=m['record']
        part=d.get('branch_id','')
        ident=d.get('id',d.get('plan_id',''))
        desc=next((d[j]for j in ('title','subgoal','goal','state','summary','claim','description','result','attempt_summary','stuck_points','evidence') if d.get(j)),d)
        add('M',channel+'#'+str(line),'record',src,desc,' '.join((part,ident)),line,sha(entry),m['timestamp_utc'])
        if channel in ('proof_steps','failed_paths','counterexamples'):
            groups[part].append((channel,ident,line))
refnames = {}
for ref in refs.iterdir():
    num = re.match(r'^(\d+)_',ref.name)
    if not num or int(num[1])<2335:continue
    num=int(num[1])
    assert num not in refnames
    refnames[num]=ref
for num, ref in sorted(refnames.items()):
    add('R','R'+str(num),'local',ref,read(ref).splitlines()[0].lstrip('# ')if ref.suffix=='.md' else ref.name)
notes = {
2335:('单锥识别入射半球','以辛傅里叶对称和 Cauchy 跳跃恢复入射。适用于规定延拓类，不能由单个锥上的性质推出第二张壁。'),
2338:('分离源在相反锥上的增长','两侧真分离时能检测另一侧的非零控制。连成一个材料之后，不能假设存在这样的分离平面。'),
2341:('平面波扣除后的内在距离界','单壁估计严格加强。相减后的必要条件却由任意非零壳层 Dirichlet 模态满足。'),
2344:('容量、曲率与调和延拓','扣掉两项调和代价仍不能区别一般模态。原稿与增加相减反检验的第二稿各有独立回执。'),
2347:('特征平面能量的角向修正','两种有限部差一个含对数权的角向项。用相同球截断和同一复远场时修正抵消。'),
2350:('两个高度的单侧衰减','无界边缘模型的频带缺失与远端单位波矛盾。紧双壁的局部平行极限不提供另一端。'),
2353:('一个远处连通薄体的局部控制','真实入射近似合成局部波并控制反馈。近似成本和外露控制壁仍在，不能换成无源精确双壁。'),
2356:('一个真物体上的精确接触圆','实纬圈、复接触圆及任意指定有限阶可以同时精确匹配，下一阶可分离。杆和反射面仍露在外面。'),
2359:('多重接触与任意多个实卵形线','Green 互易和普通出口的唯一性允许任意多层几何模型。没有给出物理双壁。'),
2362:('收缩接触树的解析延拓','物理子午坐标也可作为未知量。需验证秩、解析对应、收缩及迹不延拓等条件。'),
2365:('闭零周期与入射漂移旋转','排除虚部全局参数化且通量对所有局部解同号的方案。有折叠的投影和只对指定解同号的方案未定。'),
2368:('光滑自然球与解析相切','在 R1776 的自然球条件下去掉联合接触面积为零的假设。P388 说明一般极小球并不自动满足这些延拓条件。'),
2371:('双符号在不同增长区的传递','两张共同零图可在不同根层，两符号可在不同区域取得增长差。一般实双壁未被证明给出这类图。'),
2374:('固定轴向直线上的单图逃逸','允许多处源接触，无需预定收敛率。须有完整复扇区、固定缩放开片、共同连续根及恒定极限偏移。')}
notes[2377]=('任意接近指数型仍失去联合延拓','光滑紧支源可满足精确光学恒等式、(M) 及所有单阶延拓。没有建立零点图或声软壁，只排除一项增长推断。')
notes[2380]=('真实直线积分与完整双层径向场','直线积分与双层径向场的联合延拓等价。逐参数有限覆盖零图给出每阶倾角导数的延拓。恢复联合延拓另需有限指数型控制。首稿漏证参数正则性，复审稿已补足。')
notes[2383]=('固定复特征平面与移动图的无界方位阶','任一符号不能在固定平面上整片消失。共用移动零图若使所有平面迹在某个共同有限覆盖上单值，则其中出现的负整数阶无界。未排除本性奇点和无限分支。')
notes[2386]=('移到固定物理高度后的系数消去','中心轴避开闭材料且平方根可连续选取时，不存在横向平方有界、覆盖轴向零参数邻域的共同全纯零图。不能假定一般零面具有该覆盖或增长界。')
notes[2389]=('任意速率的有限多值轴向零面','中心轴避开闭材料且根可连续选取。每一重根仅用零值。单个物理符号的消失即迫使同一目标换根后仍消失，两符号不能共用这族零面。需要中心处横向纤维有限。')
notes[2392]=('收缩环域上的换根分离与中心退化','不同环域可有不同次数、不同的有限分支族。中心纤维允许含整盘。排除两物理符号在整列环域中同时消失。仍需中心轴避开闭材料、有根标记并有绕中心的整圈参数。')
notes[2395]=('三条高度零图的复三角形检验','同一物理符号同一标记。在有限覆盖零图的归一化高度趋零而实际高度无界时，首项幂次至少为 1/4。没有排除有界根、临界幂或全部次线性情形。')
notes[2398]=('非轴向避障直线上的统一空窗','在任一紧参数片，所有直线的公共零面在 [R,2R] 的平方根径向坐标中合计只占 o(R) 个单位带。任意移动纤维的计数弱极限奇异且无原子。给出整片通用的切口和有限分支组。不能排除无穷稀疏组或推出双壁必有逃逸。')
notes[2401]=('轴向避障线附近非轴回返的单中心增长率','无须预设单值图，两个校正场的对数模在同一子列上具有相反的单中心增长率，乘积在指定径向窗口中依测度趋于一。须有同一区域内的非极逃逸和清楚的轴向线。不能把增长率当作真实点源。')
pending=[]
notes[2404]=('穿孔倾角覆盖上的孤立简单回返图','在 R2401 的逃逸及避障假设下，逐个紧集可取到简单全纯回返图，每个固定大小的径向窗口最终只有该交点。中心化极限在零倾角有一阶极点，留数平方为 (a−P)/(2σ)。该结论不提供每张图各自在零点的延拓。')
notes[2407]=('所有高回返进入轴向区域后的重数和横向集中','在 R2401 的逃逸假设下，高处标签有相对间隔。每条充分远的径向纤维上，中心区的交点总重数趋于无穷，且至多对数增长。在选定尺度上，除有界个外，交点趋向同一个横向坐标。75-AGX 有不满足完整方程的仿例，75-AG3 给出它缺少的系数关系。')
notes[2410]=('全尺度的特征圆盘与双符号增长率','在 R2407 的非极逃逸假设下，每个径向尺度序列都有单中心子列，包括相邻标签比无界的空档。非零极限标签给单图并精确到达 Z=0。中心可依子列而变，尚未由实双壁推出逃逸。')
notes[2413]=('所有尺度共用一条实测轴','R2410 的假设下，从整组根的 Laurent 一次系数得到可求和的平均斜率改变量，固定带符号斜率和实测轴。接上 75-RIG1–3 证明全偏移平面的增长率及 R2324 的完整角阶估计 M。未设轴向有限分歧图。')
notes[2416]=('实测横向半径和回返高度的无界比值','在 R2413 假设下，近最高权系数给出的半径必须覆盖偏移盘到轴心的距离，74-BOR2 的 (515.1) 必须失效。按绝对值排序的标签相邻比值无界。仍需判定哪些实壁会产生这样的逃逸。')
notes[2419]=('排除避开实壁的轴向图中所有非零倾角逃逸','整片含轴向的偏移和倾角乘积避开实壁，且距离可连续选支时，共同零因子在非零倾角的每个紧集上有界。用同一实测半径的严格正性与消失相矛盾。未含仅向零倾角的逃逸、孤立零点或不经过轴向的分支。')
notes[2422]=('有限轴向图在同一选支上须有反向增长','非零首项时，至少一套标记层须出现两个相反的最大增长率。每个偏移处的根号凸包都须包含两个端点。零首项和实壁到共同零图的桥梁仍待解决。')
notes[2425]=('穿过材料投影的双选支估计','在非零首项的共同轴向图假设下，任意固定幂次收缩的倾角上有保持两选支之和的全纯近似，带任意高指数精度与尖锐增长上界。固定开集上的精确延拓和真实双壁仍未得到。')
notes[2428]=('格林势传递同一选支的两相约束','R2422 与 R2425 的对接取 b=a。对数偏移的例外集有容量上界，近似的一相总场可精确为零、另一相指数小。反射扇区里一个固定符号的修正自身有零点超代数贴近初始真实零图。未得到新偏移上的真实零图。附录 II 末段交叉编号 (1) 有误，所需 L_* 为零见 (S)。')
notes[2431]=('非零轴向零图不能亚纯延拓到倒数偏移原点','R2425 的图改写为 x=1/b，w=ikt/g，Y=u/g。在 w 的负分次幂等于零处沿固定路径作联合解析延拓，即使 x 再取固定有限次根，也不能与联合原点处的亚纯函数芽相合。允许移动极点和不定点。未强迫任意匹配产生此图或其延拓。')
notes[2434]=('近零一阶数据分布的远场分离下界','对总场除以入射波，在近零值处只记数值及梯度。两物体若不互为平移，分布差的总变差下极限至少为两份远场压力之和。匹配时只需有界非零分支，允许隐藏流体。未证明远场决定该分布。')
notes[2437]=('真实内壁上的双端复子午接触','轴向入射且旋转体与轴相交。一次双端零值接触区间迫使两个真实壁面参数在同一稠密开集解析。无需收缩或简单根。自然延拓边缘若没有真实 Dirichlet 条件，不能套用。')
notes[2440]=('光滑边缘有普通出口的双端接触路径','两端各有一个普通出口时，双端偏导和普通出口的偏导在共同稠密开集线性无关。恒等回路迫使两列的传递乘积为单位矩阵。各端满秩的不动点返回导数为一。无需物理坐标解析对应，不能删去普通出口或固定点的秩条件。')
notes[2443]=('排除普通出口解析相连的两端接触','在光滑自然子午核上，若两个边缘点之间有共同零点，且各有一个内端普通零点，则两内端不能由解析映射相连。特别排除恰有两个相邻边缘顶点、其余为正则内点的闭链。三个及以上相邻边缘顶点仍待处理。')
notes[2446]=('旋转角与横向中心的可数限制','对保留真实平面漂移且在所有局部解上通量同号的积分曲面，允许实部和虚部投影折叠。边界落在指定波的全纯延拓零集时，旋转角与横向中心至多有可数对，固定有限紧图册时只有有限对。未排除只对实际解同号的通量。')
notes[2449]=('轴向零图的首个分数幂偏移与超出该尺度的增长','单一物理符号在同一选支上的所有覆盖根若都消失，在任意扇区和任意慢扩大的偏移带中，校正后的对数增长必超过该偏移指数的量级。R2425 的较宽上界仍容许这种增长，尚未由物理双壁推出图的存在。')
notes[2452]=('特征面上增长沿横向变量传播','只假定有限圆盘上的对数上界和缩到中心的全纯零图。圆心的上极限沿固定 z 的连通 l 切片为常数，退化尺度时各子盘最大值也如此。还未从真实双壁推出这些条件。')
notes[2455]=('远中心下平移能量差的正负等分','对按 s 缩放的任意固定有界正测度频率窗，s=o(中心距离的平方根) 时，严格正负的体积占比各趋一半。严格嵌套下未滤波总能量增加，平移滤波后两种符号都能实现。所需谱仍含有实际壁面压力。')
notes[2458]=('任意小的平移也能双向颠倒能量顺序','真实壁上的跳跃、角像折叠及余法向确定实脚。两张不交非球壁可取同一远锥内几乎处处中心，任意小平移球里两种能量比均无上界。无需相同远场。')
notes[2461]=('从远处强度在平行线段上的极值辨认指定入射','无需预设候选场的入射和辐射类型。允许连续有界位移和强度 o(1/r) 误差。结论至常相位和共轭，不能替代壳层向整个外域的延拓。')
notes[2464]=('无界端的双 Lipschitz 变换','整个远端满足复值误差 o(1) 及强度误差 o(1/r) 时，换坐标不能混合两种辐射符号。固定双壁匹配解的此类连续路径仅可改变共同常相位，精确复合时场恒定。不排除孤立匹配。')
notes[2467]=('旋转体的一致外场界与全壁压力零点','固定包围球，任意方向的单位平面入射，对所有旋转体同时控制远场和稍大球外场，同列对手也统一有界。轴向入射时每一实相位的法向导数在完整母线上的零点数有统一上界。子午面平面分离承重，不控制近闭腔增益。')
notes[2470]=('排除轴向坍缩零壁屏障','轴对称且轴向入射，允许严格嵌套或暴露横截。若收缩圆柱外侧满足指定通量界，内侧不能有贯穿固定区间的屏障。跨轴光滑非零极限足够。内部增益无需设界。附录式 (A3) 前的 o(A1) 应读为 o(1)，见接续记录勘误。')
notes[2473]=('局部孔组排除任意移动的第二张复零片','R849 的内板障碍推进到实际可移动的零壁。在真实解析参考体压力相位变化处，内板迹弱收敛，局部网格间隔 h、孔组直径及变差 O(h²)，中心组净质量至少 ch²，其他组合计相位满足加权 Dini 条件。取一行消去中心项来继续公共复零点，另一行在偏移 h^(3/2) 处单项压倒其余。没有推出任意几何具备这样的局部迹。')
notes[2476]=('R848 双模共振体可选成对所有合法竞争者均唯一','精确二重本征值 k²、整个法向导数逼近、两相增益发散与严格单列可识别并存。局部孔组阻碍经极限公共因子传播到整球，竞争体只能在球内留正间隔，第二本征值严格单调性与完整内板解析性分两向排除。含一般零片极限引理及实际采样、平滑、激励全链。限制落在参考序列，竞争体允许任意拓扑和隐藏共同流体。')
notes[2479]=('正频率反演图上的孤立移动奇点可去','排除整个球环上逐变量满足 Helmholtz 方程的局部反演 Green 核。允许非对称核及任意阶奇性。不排除额外射线奇性，也不排除真实双壁。')
notes[2482]=('同一非对称解析双壁上的相反转动量','精确二重本征空间内的共轭模态在两壁上有相同的压力模长及反射流，复场值平面转动量严格异号。其整域层势空间不含任何实方向纯平面波。只排除先验符号论证。')
notes[2485]=('横向投影轮廓上的平行逃逸对数控制','填补 P333 在入射赤道上的一个缺口。对唯一支撑且正曲率的横向法向，可能逃逸的坏集相对闭且长度零。无压力非零假设，含 P256–260 全证明。尚未给出实际零壁的存在性结论。')
notes[2488]=('保持精确二重谱时的实延拓障碍','固定内壁，任意给定二重壳层都能用任意小的实解析外壁扰动保留整个二重谱，同时让 R1240 入射空间与所有非零整入射分离。构造中延拓障碍覆盖每一个外壁点。距离尺度须预先指定，不能直接用于未扰动的原壁。')
notes[2491]=('非线性双壁孤立与任意小斜角的排除','C095 同心双球的指定参数段附近，每个固定整入射至多有一对近邻精确匹配，壁面差由入射的有限阶范数控制。任意近邻轴对称整背景加小的非零平面波若精确匹配，方向必为轴向，双壁亦必轴对称。倾角可任意快趋零，位移无比例限制。用全方向母线延拓、正交换子和 24 组区间证书补上 69-AR1–9 的有限阶缺口。背景仍在，不排除远离此构型的纯波匹配。')
notes[2494]=('移动零片控制无固定采样尺度的内侧振幅','内平行面的迹弱收敛，且每个 h × h² 小盒中的质量为 O(h^(2+γ))。若一组实虚部组合有高阶控制，满足全方向判据时，任意小的移动零片都会强制内侧迹局部一致收敛，连一个趋近的内侧零点都被排除。包括任意尺度的实振幅调制，不要求按格点采样。条件尚未从任意实际双壁推出。')
notes[2497]=('允许平方积分集中的内侧迹紧性','只需内侧一组实虚部组合有对数权重，外部零片即迫使内侧迹在局部强收敛于参考场，指数小于 2。可排除面积不消失的接触。孤立接触和任意相位尚未覆盖。')
notes[2500]=('稀疏远端根的平均位移与偏移方向的增长率','对任意次数的有限回返族，增长率若在一个偏移圆盘上变化，就固定同一序列上的平均虚位移极限。两侧均无局部恒定段时控制所有同尺度同时零点。未证明一般双壁必须产生回返。')
notes[2503]=('正测度回返集与边缘极限','在光滑且 Levi 形式非零的延拓边缘，固定有限高带内每条近边直线只需有一个有界值。可只覆盖正测度紧集的非等方接近区域。无需预设场的增长界。不能从 75-EC2 的到达子列直接推出这个条件。')
notes[2506]=('从真实切开算子的幂恢复最小附加入射量','T=(log n)/(π√(m²+k²)) 上分别恢复两种辐射振幅。普通平方范数还有等量能量移到无穷高频。齐次投影扣除多重共振的自由度。严格嵌套检验内侧，横截在每个非空侧各检验纯波。仍需决定最小量能否为零。')
guide=[]
for i,(tag,st) in enumerate(state['manuscripts'].items()):
    p=root/(tag+'.md')
    h=sha(p.read_bytes())
    assert h==st['sha256']
    matches=[n for n,f in refnames.items() if f.suffix=='.md' and sha(f.read_bytes())==h]
    if not matches:
        assert any(r['same_source'] and r['status']!='correct' for r in st['reviews'])
        title=read(p).splitlines()[0].lstrip('# ')
        add('D','D'+str(1203+i),'unpublished',p,title)
        pending.append(f'尚未登记为核验通过的原稿 [{title}]({p.name})。请先检查相应的审核状态。')
        continue
    num,=matches
    title,scope=notes[num]
    add('D','D'+str(1203+i),'local',p,title,'R'+str(num))
    exact=[]
    for review in st['reviews']:
        folder=root/review['folder']
        bd=folder/'binding.json'
        b=obj(bd)
        r=obj(folder/'request.json')
        pv=p if review['same_source']else root/(tag+'-v1.md')
        assert r['proof'].encode()==pv.read_bytes() and sha(pv.read_bytes())==b['proof_sha256']
        assert b['body_sha256']==sha((folder/'response-body.json').read_bytes())
        assert b['response_equals_native_result'] and b['input_strings_present_in_native_prompt']
        for file_name,h0 in b['service_sources_sha256'].items():
            assert sha((folder/file_name).read_bytes())==h0
        add('V',folder.name,b['verdict'],bd,title,pv.name+' '+b['run_id'])
        if review['same_source']:
            assert b['verdict']=='correct' and not b['critical_errors'] and not b['gaps']
            assert refnames[num+1].read_bytes()==bd.read_bytes()
            assert refnames[num+2].read_bytes()==(folder/'response-body.json').read_bytes()
            exact.append(bd)
        else:
            add('D','D'+str(1203+i)+'v1','prior',pv,title+'，第一稿',folder.name)
    bd,=exact
    guide.append(f"| [R{num}]({p.name}) | {title} | {scope} | [绑定]({file(bd)}) · [审核原文]({file(bd.parent/'response-body.json')}) |")
for filename,head in (('axial-screen-status-16.md','数值搜索及加密反检验'),('axial-screen-manifest-16.json','数值搜索校验清单'),('shell-harmonic-subtraction-16.md','R2344 的相减短稿'),('resume-exact-20261213.md','数学进度与未决问题'),('resume-exact-20261213.json','本轮运行和版本记录')):
    add('LOCAL',filename,'working',root/filename,head)
live = tsv+''.join(added).encode('utf8')
data=list(csv.DictReader(io.StringIO(live.decode()),delimiter='\t',quoting=csv.QUOTE_NONE))
assert len(data)==len(frows)+len(added) and all(None not in x and None not in x.values() for x in data)
assert not ({(r['group'],r['key']) for r in frows}&{(r['group'],r['key']) for r in data[len(frows):]})
assert len({(r['group'],r['key'])for r in data[len(frows):]})==len(added)

lines = []
def by_id(records,channel):
    return '、'.join(x[1]+'@'+str(x[2]) for x in records if x[0]==channel) or '—'
for part,items in sorted(groups.items(),key=lambda pair:min((a[2]for a in pair[1] if a[0]=='proof_steps'),default=99999)):
    lines.append('| '+part+' | '+' | '.join(by_id(items,x) for x in ('proof_steps','counterexamples','failed_paths'))+' |')
now=datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds')
cold='https://github.com/ddd99-debug/single-far-field-root/blob/'+state['map_commit']+'/map.md'
memrel=file(mem)
intro=fr"""# 三维单远场 CB 唯一性问题 · 接手 AI 的研究地图

**本地工作版 · {json.loads((root/'resume-exact-20261213.json').read_text(encoding='utf-8-sig'))['goal']} · OPEN · NOT_LEAN_FORMALIZED**  
本地索引生成时间为 {now}。当前目标状态以本页页首及 [STATE.md](STATE.md) 为准。见[接续记录](resume-exact-20261213.md)和[运行与审核清单](resume-exact-20261213.json)。下半部属于 12 月 13 日早先的[冻结版本]({cold})，保留当时的状态。本文不会启动或停止任何进程。

[恢复后查重](#live) · [新增原稿及回执](#reviewed) · [分支与失败记录](#memory) · [冻结导读全文](#frozen) · [原题与符号](#problem) · [历史归档](#history) · [推理主干](#spine) · [设定目标后的成果](#new) · [蓝图全表](#blueprint) · [本地合并索引](map-index.tsv)

<a id="live"></a>
## 恢复后先读这几条

1. 打开[任务原文]({file(gen/'data/cb3d/original.md')})。任意预先给定实数 \(k>0\)、单位方向 \(d\)，系数严格为一的 \(e^{{ikd\cdot x}}\)，完整复远场采用 \(e^{{ikr}}/(4\pi r)\) 约定。材料、完整单侧嵌入的光滑边界、自身完整外域各自连通。允许把手、打结和有界共同流体分支。任何归一化都要给出返回原实验的变换。
2. 从 [R17][R17] 的几何入口和 [R4][R4] 的壳层问题出发，对照 [R252][R252]、[R985][R985]、[R1240][R1240]。在严格嵌套中要同一个壳层模态提供内外两面的真实压力，外面须与给定纯波的真实出射场匹配。交叉时分别在两个有界比较区域取本征态，在共同材料内的小球上检验两套单层是否准确再现指定平面波。无界共同流体上的相等不能直接传入隐藏流体。
3. 想得到全局矛盾时，先检查推导在哪一步使用了纯入射、整壁和连通性。按 [R5][R5]、[R6][R6]、[R13][R13] 的订正版本检验非连通精确匹配，再用 [R998][R998] 检验连通的混合入射，用 [R1365][R1365] 检验直接加连接管的设想。下文 R2353、2356 还会检验有限个接触圈和任意有限阶的论证。
4. 反例必须给出两件完整合法的真物体。不能保留外露的共同控制器，不能留下角谱修正，不能把数值误差、极限夹层或有限阶的零迹当成第二张物理零壁。原题仍缺少独立全链核验过的一般证明或精确反例。

<a id="reviewed"></a>
## 恢复后的独立核验稿

下表的 {len(guide)} 份当前稿均有独立 Rethlas 回执，裁决为 correct，所列缺口和关键错误均为空。每行的 R 号指原稿，随后两号依次是绑定文件和原始应答。核验范围止于相应稿件的陈述及论证。阅读时检查各稿 Statement，尤其是新增几何条件、复延拓的选支和增长假设。

| 入口 | 内容 | 对原题的用途与限制 | 独立记录 |
|---|---|---|---|
"""+'\n'.join(guide)+'\n\n'+'\n\n'.join(pending)+fr"""

[距离稿第一版](intrinsic-travel-of-the-plane-subtracted-gradient-v1.md)的[退稿记录](intrinsic-travel-of-the-plane-subtracted-gradient-review-01/response-body.json)保留。第一版未交代完整复远场经 Rellich 推至非零壳层模态的步骤。R2341 已补齐。R2344 增订前的[第一版](capacitary-gap-in-the-intrinsic-travel-test-v1.md)也有[单独回执](capacitary-gap-in-the-intrinsic-travel-test-review-01/binding.json)。[壳层相减短稿](shell-harmonic-subtraction-16.md)和[轴对称数值筛查](axial-screen-status-16.md)另存。48 个数值终点均未给出合法精确反例，重拟合后的误差不能当成理论下界。

<a id="memory"></a>
## 如何查作者原文与失败机制

下面各项属于原生作者记录，除上表有对应原稿和回执的具体结论外，须分别查明核验状态。@ 后是本地 JSONL 的一基行号。分支、文件、行号共同定位一条记录。特别注意 75-T1 两次出现，75-wall 在第 2992 行讨论平移负指标，75-phase 在第 3012 行讨论临界相位提升。75-ZG1 首式另见 75-ZG1a。模型反例只检验相应推理。

- **实域压力和双壁传递**　75-wall、75-stress、75-cut、75-normal 检查纯波端点形状核、所有中心的应力、阈值态和双向传递。壳层有真正二重态也能使单项估计成立。要留意 75-NX 系列的放大和 75-JX 的混合项。75-charge 中 75-TH1、TH2 说明 R2356 的杆会暴露，沿轴线的局部符号可排除所述近邻候选。
- **入射分量与相位**　75-ray、75-phase、75-coupling、75-angular、75-phase-fit、75-weight 追踪斜通量的周期、连续移频、角向原函数、临界相位提升与带复权的路径。不能把出射条件换为共轭条件，也不能把复振荡平均换成正平均。相关反检验见 75-F7、F8、F11–F13。
- **共同复零面的接触**　75-hull、75-analytic、75-tie 讨论有限方向覆盖与压力秩，75-transport 的 OC3 配合 OC4 阅读。R2359 解释为何只数普通接触不够。R2362、2368 的解析性结论各要独立检查接触树和自然球的适用条件。
- **逃逸和边缘**　先读 P256–257、P503–508。75-UE 和 RI 的增长条件不能在每个真实源片直接使用。75-end 的 EA1–3 给任意开片内任意高截断以上的有限到达，参数可以随截断改变。EB1–3 使用连续径向剖面。EC1–4 在光滑、Levi 非零等条件下用局部一致有界性替代连续性。继续越过材料后不保证这些界。75-EDX 是单张图反演的方程层面障碍。R2312、2317、2324、2327 和 R2374 分别处理不同的极向逃逸情形。查重细节见[接续笔记](resume-exact-20261213.md)。

| 原生分支 | [证明及推导]({memrel}/proof_steps.jsonl) | [反检验]({memrel}/counterexamples.jsonl) | [失败记录]({memrel}/failed_paths.jsonl) |
|---|---|---|---|
"""+'\n'.join(lines)+fr"""

### 两个时间范围的索引

[合并索引](map-index.tsv) 共 {len(data):,} 行数据。前 12,201 行与[旧索引]({file(history/'map-index.tsv')})逐字节相同，按下半部第 10 节解释。旧记录的路径从对应提交的仓库根目录计算。本地也可从本目录的同级目录 `../cb3d-publish-20261213/` 访问该研究快照。原始历史提交须按各自 SHA 提取。

追加 {len(added)} 行，其中 {counts['R']} 份编号资料，{counts['D']} 份文稿版本，{counts['V']} 次审核，{counts['M']} 条作者记忆和 {counts['LOCAL']} 项其他记录。追加行的 commit 为空，文件相对本文目录，M 的 digest 是不含换行的原始行的 SHA-256，其余是文件字节的 SHA-256。新增的 D 编号是本地检索号。V 指向绑定文件，完整请求、日志和应答在同一目录。各类计数有交叠。事件流水留在原生运行目录。可按 related 检索作者的分支和 id，也可直接按 group 与 key 检索。更新生成器为 [build-live-map.py](build-live-map.py)。

---

<a id="frozen"></a>
## 冻结导读全文

以下保留早先的研究状态与指令语境，历史归档自述中的“当前”均指冻结时点。为便于本地打开，研究包链接按其本地副本定位，旧索引链接指向冻结副本。

"""
body=read(base/'map.md')
body=body.replace('](map-index.tsv)',']('+file(history/'map-index.tsv')+')')
body=re.sub(r'(?m)^(\[\w+\]: )research/',r'\g<1>../cb3d-publish-20261213/research/',body)
body=body.replace('# 三维单远场 CB 唯一性问题 · 给接手 AI 的研究地图','### 三维单远场 CB 唯一性问题 · 给接手 AI 的研究地图',1)
labels=set(re.findall(r'^\[(\w+)\]: ',body,re.M))
for missing in sorted(set(re.findall(r'\]\[(\w+)\]',intro+body))-labels):
    row,=[r for r in frows if r['group']=='R' and r['key']==missing]
    link='../cb3d-publish-20261213/'+row['path']
    assert (root/link).exists()
    body+='\n['+missing+']: '+link+'\n'
md=(intro+body).encode('utf8')
# Keep the Git snapshot immutable. Only regenerate local working files.
for name,content in (('map-index.tsv',live),('map.md',md)):
    target=root/name
    if target.exists():
        prior=target.read_bytes()
        if name.endswith('.md'):
            assert prior.startswith('# 三维单远场 CB 唯一性问题 · 接手 AI 的研究地图'.encode('utf8'))
        else:assert prior.startswith(tsv)
    tmp=root/(name+'.building')
    tmp.write_bytes(content)
    tmp.replace(target)
print(now,len(guide),len(data),dict(counts),len(md))
