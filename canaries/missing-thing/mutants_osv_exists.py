"""Break osv_exists.py in one small place at a time and count how many breaks test_osv_exists.py's cases notice.

Registry and OSV answers are fetched once and reused. A break is one of: a comparison turned round, `not` taken away, `and` swapped with
`or`, the two sides of an if-else swapped, min with max, a number moved by one. `get` isn't broken, and neither is `spelling`:
test_spelling.py compares that one with pip's own parser. Noticed means a wrong exit code, the wanted text missing, or a crash.
Usage: python3 mutants_osv_exists.py
"""
import ast, contextlib, copy, io, json, os, types
import osv_exists
H = os.path.dirname(os.path.abspath(__file__)); FUNCS = {"versions", "check", "main"}
FLIP = {ast.Eq: ast.NotEq, ast.NotEq: ast.Eq, ast.Is: ast.IsNot, ast.IsNot: ast.Is, ast.In: ast.NotIn, ast.NotIn: ast.In,
        ast.Lt: ast.GtE, ast.GtE: ast.Lt, ast.Gt: ast.LtE, ast.LtE: ast.Gt}
CASES = next(ast.literal_eval(n.value) for n in ast.parse(open(os.path.join(H, "test_osv_exists.py")).read()).body
             if isinstance(n, ast.Assign) and n.targets[0].id == "CASES")
seen = {}
def get(url, data=None):
    key = url + json.dumps(data)
    if key not in seen: seen[key] = osv_exists.get(url, data)
    return seen[key]
def dead(url, data=None): raise OSError("dead network")
def breaks(tree):
    """(line, what, broken tree), one break each."""
    def spots(t):
        for f in t.body:
            if isinstance(f, ast.FunctionDef) and f.name in FUNCS: yield from ast.walk(f)
    for i, n in enumerate(spots(tree)):
        kinds = []
        if isinstance(n, ast.Compare): kinds.append("comparison")
        if isinstance(n, ast.UnaryOp) and isinstance(n.op, ast.Not): kinds.append("not")
        if isinstance(n, ast.BoolOp): kinds.append("and/or")
        if isinstance(n, ast.IfExp): kinds.append("if-else")
        if isinstance(n, ast.Name) and n.id in ("min", "max"): kinds.append("min/max")
        if isinstance(n, ast.Constant) and type(n.value) is int: kinds.append("number")
        for k in kinds:
            t = copy.deepcopy(tree); m = list(spots(t))[i]
            if k == "comparison": m.ops[0] = FLIP[type(m.ops[0])]()
            elif k == "not": m.op = ast.UAdd(); m.operand = ast.Call(ast.Name("bool", ast.Load()), [m.operand], [])
            elif k == "and/or": m.op = ast.Or() if isinstance(m.op, ast.And) else ast.And()
            elif k == "if-else": m.body, m.orelse = m.orelse, m.body
            elif k == "min/max": m.id = "max" if m.id == "min" else "min"
            else: m.value += 1
            yield n.lineno, k, ast.fix_missing_locations(t)
def wrong(tree):
    """The first case that comes out wrong, or None."""
    m = types.ModuleType("broken"); exec(compile(tree, "broken", "exec"), m.__dict__)
    for args, want, text in CASES:
        m.get = dead if "--dead-network" in args else get
        out = io.StringIO()
        try:
            with contextlib.redirect_stdout(out): code = m.main([a for a in args if a != "--dead-network"])
        except Exception as e: return args, repr(e)
        if code != want or text not in out.getvalue(): return args, code
if __name__ == "__main__":
    src = open(os.path.join(H, "osv_exists.py")).read(); tree = ast.parse(src); lines = src.splitlines()
    assert not wrong(tree), f"the unbroken one has to pass first: {wrong(tree)}"
    n = got = 0
    for line, kind, t in breaks(tree):
        w = wrong(t); n += 1; got += bool(w)
        if not w: print(f"line {line:3} {kind:10} | {lines[line - 1].strip()[:200]}")
    print(f"{n} breaks, {got} noticed, {n - got} not")
