from pathlib import Path
import hashlib,json,datetime
ROOT=Path(__file__).resolve().parents[1]
base=(ROOT/'input/prompts/A_001.md').read_text(encoding='utf-8').split('你是')[0]
text=base+'''继续同一R008 A作者上下文的第二个实质攻击，不恢复旧轮、不重新计时。完整原用户指令及截止仍优先；本回合输出新编号，保留A001失败全文、A002修订和全部旧字节。原main正在合流你的全部冻结稿并推进真实源返回关系。两位新非作者只审冻结MAIN001的原盘正质量分支，不给本回合或你的新稿任何继承接受。

你的A002首次提供了可实际再推的源约束：高层数混合端向正规有限角点聚集时，正实lambda_H、H#共享H零支，以及完整残余W=V#-h_ent V=0，h_ent=H#_w/H_w。这些仍为作者候选，先精确核查其真实范围，再集中研究该约束与原固定单位平面波、两套真实壁源的联动。不能仅重写W、调用任意密度正性或假设共同零支已排除。完整E/J/log、原层数、原壁和隐藏流体都保留；不将外壁内零支当内场。

可检验但绝非已接受前提的两种实质入口，由你选择或改善：一是共享整个H零支和Helmholtz方程对h_ent及W的真实源跳跃/边界Cauchy数据是否加出非自动约束；二是正切触的窄真实流体带0<r<h_n(s)能否在同一S连回物理基点，需保留沿源壁的全局出口、临界点、切口和层数，不准凭局部薄带推出不连通或指数小质量。要检验完整几何和同一原源，不是任意曲面或自由复加载模型。无新约束则给精确反检验及原源所缺条件，不能把未知写不可能。

这次不要重复原Poisson下界、源Gram正定、无界x移动极点代数、已撤回的全缺陷无穷远断言。目标仍是原mu的实际源限制，最好回接正规Delta非零类或完整M/N2；某个无穷远/角点子条件的局部正确不等于整题。若第一入口受阻，在本回合实际尝试另一个有新输入的入口。你可给主控提出精确问题，但不能等网页提供下一公式。

请保存A003完整推导、RESULT_003.md、READ_LEDGER_003.json、STATE_DELTA_003.json、失败式和新依赖图及SHA256；native memory追加。约40–70分钟按真实进展形成可合流检查点，不凑时间、不因子结论correct关闭R008。自己不派新模型或审查，不改Goal/Git/配置。若需要缺失精确依赖，写出路径请求外层补入，不越出cwd。全局HARD_END仍2026-10-19T07:20:24.343136Z。
'''
p=ROOT/'input/prompts/A_002.md';assert not p.exists();p.write_text(text,encoding='utf-8')
(ROOT/'runtime/A_SECOND_PREPARATION.json').write_text(json.dumps({'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'stage':'A_002','bytes':len(p.read_bytes()),'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'dispatch_requires_A_001_completed':True,'mathematical_scope':'actual full-source consequences of corrected mixed-to-corner cluster; no inherited audit'},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'bytes':len(p.read_bytes()),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()}))
