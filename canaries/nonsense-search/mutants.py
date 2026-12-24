#!/usr/bin/env python3
"""Break drops_a_word.py in one small place at a time and see which case set notices.

A break is one of: a comparison turned round, `not` taken away, `and` swapped with `or`, min with max, 0 with 1.
Only the functions the verdict comes from are broken, not the asking or the printing.
A break that no set notices is either harmless or something the cases don't cover. Read those yourself.
"""
import ast, contextlib, copy, io, json, os, sys, types
H = os.path.dirname(os.path.abspath(__file__)); src = open(os.path.join(H, "drops_a_word.py")).read()
FUNCS = {"lists", "read", "count", "mention", "judge"}
FLIP = {ast.Eq: ast.NotEq, ast.NotEq: ast.Eq, ast.Is: ast.IsNot, ast.IsNot: ast.Is, ast.In: ast.NotIn, ast.NotIn: ast.In}


def breaks(tree):
    """(line, what, broken tree), one break each."""
    def spots(t):
        for f in t.body:
            if isinstance(f, ast.FunctionDef) and f.name in FUNCS: yield from ast.walk(f)
    for i, n in enumerate(spots(tree)):
        kinds = []
        if isinstance(n, ast.Compare) and type(n.ops[0]) in FLIP: kinds.append("comparison")
        if isinstance(n, ast.UnaryOp) and isinstance(n.op, ast.Not): kinds.append("not")
        if isinstance(n, ast.BoolOp): kinds.append("and/or")
        if isinstance(n, ast.Name) and n.id == "min": kinds.append("min/max")
        if isinstance(n, ast.Constant) and type(n.value) is int and n.value in (0, 1): kinds.append("0/1")
        for k in kinds:
            t = copy.deepcopy(tree); m = list(spots(t))[i]
            if k == "comparison": m.ops[0] = FLIP[type(m.ops[0])]()
            elif k == "not": m.op = ast.UAdd(); m.operand = ast.Call(ast.Name("bool", ast.Load()), [m.operand], [])
            elif k == "and/or": m.op = ast.Or() if isinstance(m.op, ast.And) else ast.And()
            elif k == "min/max": m.id = "max"
            else: m.value = 1 - m.value
            yield n.lineno, k, ast.fix_missing_locations(t)


def load(tree):
    m = types.ModuleType("drops_a_word"); exec(compile(tree, "broken", "exec"), m.__dict__); return m


def right(judge, cases):
    """True if each case still gets its verdict and exit code. A crash counts as noticed."""
    for want, answers in cases:
        try:
            if judge("penguin", "zzzzqqqxx", *answers)[:2] != (want, g["EXIT"][want]): return False
        except Exception: return False
    return True


sys.path.insert(0, H)
with contextlib.redirect_stdout(io.StringIO()), contextlib.suppress(SystemExit):
    g = {}; exec(compile(open(os.path.join(H, "cases.py")).read(), "cases", "exec"), g)
own = [(w, a) for _, w, *a in g["CASES"]]
blind = [(c["want"], [tuple(a) for a in c["answers"]]) for c in json.load(open(os.path.join(H, "blind", "cases.json")))]
tree = ast.parse(src); lines = src.splitlines()
assert right(load(tree).judge, own) and right(load(tree).judge, blind), "the unbroken checker has to pass first"
n = o = b = 0; missed = []
for line, kind, t in breaks(tree):
    j = load(t).judge; seen_o, seen_b = not right(j, own), not right(j, blind)
    n += 1; o += seen_o; b += seen_b
    if not (seen_o and seen_b): missed.append((line, kind, "own" if seen_o else "blind" if seen_b else "neither"))
for line, kind, who in missed: print(f"line {line:3} {kind:10} noticed by {who:7} | {lines[line - 1].strip()[:120]}")
print(f"{n} breaks: own cases notice {o}, blind cases notice {b}, neither notices {sum(w == 'neither' for *_, w in missed)}")
