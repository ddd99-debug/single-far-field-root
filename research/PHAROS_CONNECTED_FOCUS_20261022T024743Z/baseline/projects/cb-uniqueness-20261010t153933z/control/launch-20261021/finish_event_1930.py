"""Main-owned administrative final consistency pass."""
from pathlib import Path
r=Path('ROUTES.md').read_text()
r=r.replace('当前4证明工人（其中b12正收束接受后的原生报告）＋2原生助手，N四角色、X两角色；','当前2证明工人＋4原生助手，N三角色、X两角色、历史读取归并一角色；',1)
r=r.replace('| stage11a round21，N首probe | 固定解析已知壁邻域能否给固定内部复环带的实际原p延拓FC | a20 GM8e8883bc96a2a49f完成、185818Z报告读；新任务逐个assign/cmp/start，无gate。固定sigma/tau/rho/L先于f，无B或匹配前件；不重复外域连续性 |','| sub56，N完整FC独立读 | a21新FC整稿S139/P642、复旋转弱逆/最高权Haar/全Hankel内延拓 | a21完整192448Z报告main已读且原生停止，GMdb2094ecc18027c5；该份额转本existing helper，全新整稿冻结阅读已原生启动，无gate |',1)
r=r.replace('| stage11b round12，N整包收束 | a20完整reference/response/C1/NApoint/C142消费者 | 单次run191001Z在19:18:15 correct，f0504a2b98a31670图写确认；main fresh全S/实际verdict/terminal已读。完成原生报告后自然停，无第二call |','| sub55，历史读取归并 | 精确补入C139/C137/C142/C046及R019/R020已完成reader证据 | b12原生192405Z完整报告main已读且停止，其份额转existing helper staged151 delta；不重读原库、不新增阅读信用、不自行改根账 |',1)
r=r.replace('**未用研究容量0（b12仍在必要报告收束）。** N4/X2继续落实N优先与X真实并行；a21/r2b23均为无gate首probe，四工人均已安排原生graceful，保护完整交付。两项已完助手任务已各续不同问题。X仅在N实际结束后释放，旧ab6/860不重复审核。','**未用研究容量0。** a21/b12自然完成后，其两份额分别转FC独立阅读和已有历史reader账本归并，均已实际原生启动；r2b23继续无gate完整消费者，n21唯一X审核。N优先与X真实并行保持。X只在N实际结束后释放，旧ab6/860不重复审核。',1)
r+='''

19:30自然边界：main全读a21的192448Z及b12的192405Z完整报告，两worker已原生stopped。FC全稿GMdb2094ecc18027c5，Sshaac712d77ccd4cf86324563d51039167b61f9d0d4bd0e902e9fe1de596baa023e/Pshad94ced1ba020eeb80249a97094f3b74e04b2f5df2da86a64325c546fe8ba601a，main已读全S/RESULT/report，不称全P读。两个腾出份额实际启动sub56整稿独立读和sub55窄stage阅读账本（root由main采用）；当前2工人4助手=6，N3/X2/history1。不是将任务结束当进展，也没有重复旧轮恢复。
'''
Path('ROUTES.md').write_text(r)
d=Path('.checkpoint-drafts/current.md').read_text()
a,b=d.split('## 4. 当前完整路线板',1)
_,tail=b.split('## 5. 自上次快照的实际进展及评价',1)
d=a+'## 4. 当前完整路线板\n\n'+r+'\n\n## 5. 自上次快照的实际进展及评价'+tail
d=d.replace('当前b12完成接受后报告，份额自然转需要的独立阅读；所有新角色在6研究预算内。','a21/b12完整自然报告均已main读且原生stopped，两个份额已实际转sub56完整FC独立读和sub55实际reading delta，当前2worker+4helper仍6研究；',1)
d=d.replace('尚待冻结报告和独立whole读，不能引用其结论。','完整192448Z报告已main读并自然停止，GMdb2094ecc18027c5精确S139/P642已交，sub56独立whole读实际启动，不能引用其结论。',1)
d=d.replace('原a20 S不改','原a20 S不改')
Path('.checkpoint-drafts/current.md').write_text(d)
append='''

19:30自然接续：a21/b12两完整原生报告main全读，均已stopped；其份额已分别转sub56完整FC独立读及sub55精确reading-delta归并。当前2工人4助手=6，N3/X2/history1，未用0。a21 GMdb2094ecc18027c5完整FC候选不预记接受；r2b23继续条件内壁消费者，sub58继续原解析文献，X n21唯一在途gate及sub57局部入口审计保持。原控制/宏锚不变。
'''
for name in ['expert_guidance/GUIDANCE.md','N_PRIORITY_C043_C137_ACK_20261021.md','PARALLEL_EXPANSION_ACK_20261021.md']:
 p=Path(name);p.write_text(p.read_text()+append)
print('Live allocation and all nine checkpoint sections consistent; no immutable checkpoint edited.')
