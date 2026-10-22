"""Use explicit UTF-8 in a new checkpoint script; preserve the failed023 log."""
from pathlib import Path
import ast
p=Path(__file__).resolve().with_name('refresh_state_023.py')
q=p.with_name('refresh_state_024.py');assert not q.exists()
t=ast.parse(p.read_text(encoding='utf8'))
class UTF8(ast.NodeTransformer):
    def visit_Call(self,node):
        self.generic_visit(node)
        if isinstance(node.func,ast.Attribute) and node.func.attr in ['read_text','write_text']:
            if not any(k.arg=='encoding' for k in node.keywords):node.keywords.append(ast.keyword(arg='encoding',value=ast.Constant(value='utf8')))
        return node
t=UTF8().visit(t);ast.fix_missing_locations(t)
q.write_text(ast.unparse(t)+'\n',encoding='utf8')
print(q.name)
