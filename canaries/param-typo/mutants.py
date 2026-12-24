#!/usr/bin/env python3
"""Break param_typo.py in one small place at a time and see which case set notices.

Asks each case's five questions once, with the real checker, and replays those answers to every broken one.
A break is one of: a comparison turned round, `not` taken away, `and` swapped with `or`, 0 with 1, a threshold like 0.9 cut by a third.
Only the functions the verdict comes from are broken, not the asking. Noticed means a wrong verdict, a wrong exit code or a crash.
"""
import ast, copy, os, sys, types
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H, os.path.join(H, "blind")]
import cases, cases_blind, param_typo, server, server_blind
FUNCS = {"leaves", "strip_echo", "find_word", "like", "judge"}
FLIP = {ast.Eq: ast.NotEq, ast.NotEq: ast.Eq, ast.Is: ast.IsNot, ast.IsNot: ast.Is, ast.In: ast.NotIn, ast.NotIn: ast.In,
        ast.Lt: ast.GtE, ast.GtE: ast.Lt, ast.Gt: ast.LtE, ast.LtE: ast.Gt}


def record(srv, rows):
    s, base = srv.start(); out = []
    for path, param, want, code, *_ in rows:
        got = param_typo.plan(base + path, param)
        if not got: continue                               # settled before the judge is asked
        typo, value, *urls = got
        out.append((want, code, (param, typo, value, *[param_typo.ask(u) for u in urls + [urls[-1], base + path]])))
    return out


def breaks(tree):
    """(line, what, broken tree), one break each. A chain like 0 <= x < 1 gives one break for each sign."""
    def spots(t):
        for f in t.body:
            if isinstance(f, ast.FunctionDef) and f.name in FUNCS: yield from ast.walk(f)
    for i, n in enumerate(spots(tree)):
        kinds = []
        if isinstance(n, ast.Compare): kinds += [("comparison", k) for k in range(len(n.ops))]
        if isinstance(n, ast.UnaryOp) and isinstance(n.op, ast.Not): kinds.append(("not", 0))
        if isinstance(n, ast.BoolOp): kinds.append(("and/or", 0))
        if isinstance(n, ast.Constant) and type(n.value) is int and n.value in (0, 1): kinds.append(("0/1", 0))
        if isinstance(n, ast.Constant) and type(n.value) is float: kinds.append(("threshold", 0))
        for k, at in kinds:
            t = copy.deepcopy(tree); m = list(spots(t))[i]
            if k == "comparison": m.ops[at] = FLIP[type(m.ops[at])]()
            elif k == "not": m.op = ast.UAdd(); m.operand = ast.Call(ast.Name("bool", ast.Load()), [m.operand], [])
            elif k == "and/or": m.op = ast.Or() if isinstance(m.op, ast.And) else ast.And()
            elif k == "0/1": m.value = 1 - m.value
            else: m.value = round(m.value * 2 / 3, 3)
            yield n.lineno, k, ast.fix_missing_locations(t)


def wrong(tree, rows):
    """How many cases come out wrong."""
    m = types.ModuleType("broken"); exec(compile(tree, "broken", "exec"), m.__dict__); bad = 0
    for want, code, args in rows:
        try: bad += m.judge(*args)[:2] != (want, code)
        except Exception: bad += 1
    return bad


src = open(os.path.join(H, "param_typo.py")).read(); tree = ast.parse(src); lines = src.splitlines()
own, blind = record(server, cases.CASES), record(server_blind, cases_blind.CASES)
assert not wrong(tree, own) and not wrong(tree, blind), "the unbroken checker has to pass first"
n = o = b = no = 0
for line, kind, t in breaks(tree):
    a, z = wrong(t, own) > 0, wrong(t, blind) > 0
    n += 1; o += a; b += z; no += not (a or z)
    if not (a and z): print(f"line {line:3} {kind:10} noticed by {'own' if a else 'blind' if z else 'neither':7} | {lines[line - 1].strip()[:140]}")
print(f"{n} breaks: own {len(own)} cases notice {o}, blind {len(blind)} cases notice {b}, neither notices {no}")
