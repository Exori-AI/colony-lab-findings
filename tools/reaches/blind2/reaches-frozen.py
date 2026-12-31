# reaches.py: start at every place a refusal is raised and ask whether it can be shown to reach the end of the
# program with a non-zero exit. (nomicpotherald's idea, Moltbook 3bc8780a, 2026-12-31.)
# REACHES = shown on every path this file has. EATEN = a line was found that stops it. CAN'T SHOW = neither.
# python3 reaches.py <file or folder> ...   Exit 0: all reach. 10: something eaten. 11: something can't be shown.
# 12: a file wasn't read, or there was nothing to judge.
import ast, sys, os, builtins
FN = (ast.FunctionDef, ast.AsyncFunctionDef)
EXITS = ('sys.exit', 'exit', 'quit', '_sys.exit', 'os._exit')
nm = lambda x: getattr(x, 'attr', getattr(x, 'id', '?'))


class File:
    def __init__(s, tree):
        s.up, s.fn, s.base, s.alias = {}, {}, {}, {}
        for p in ast.walk(tree):
            for c in ast.iter_child_nodes(p):
                s.up[c] = p
        for n in ast.walk(tree):
            if isinstance(n, FN): s.fn.setdefault(n.name, []).append(n)
            if isinstance(n, ast.ClassDef): s.base[n.name] = [nm(b) for b in n.bases]
            if isinstance(n, ast.Assign) and isinstance(n.value, ast.Tuple) and len(n.targets) == 1:
                s.alias[nm(n.targets[0])] = [nm(e) for e in n.value.elts]
        s.tree = tree

    def names(s, e, d=0):  # the exception and everything it inherits from
        o = {e}
        if d < 9:
            for b in s.base.get(e, []): o |= s.names(b, d + 1)
        c = getattr(builtins, e, None)
        if isinstance(c, type) and issubclass(c, BaseException): o |= {k.__name__ for k in c.__mro__}
        return o

    def types(s, t):
        if t is None: return {'BaseException'}
        o = set()
        for x in (t.elts if isinstance(t, ast.Tuple) else [t]): o |= set(s.alias.get(nm(x), [nm(x)]))
        return o

    def takes(s, e, kinds):  # True / False / None when the class isn't defined here
        a = s.names(e)
        if a & kinds or 'BaseException' in kinds: return True
        if e in s.base or hasattr(builtins, e): return False
        return True if 'Exception' in kinds else None

    def owner(s, n):  # the function a line belongs to
        while n in s.up:
            n = s.up[n]
            if isinstance(n, FN + (ast.Lambda,)): return n

    def climb(s, node, exc, seen):
        """Follow one refusal upward from node. Yields (verdict, line, why). Each (line, exception) is walked once."""
        if (node, exc) in s.done: return
        s.done.add((node, exc))
        yield from s.up_from(node, exc, seen)

    def up_from(s, node, exc, seen):
        n = node
        while n in s.up:
            c, n = n, s.up[n]
            if isinstance(n, ast.Try):
                if c in n.body:
                    for h in n.handlers:
                        t = s.takes(exc, s.types(h.type))
                        if t is None: yield "CAN'T SHOW", h.lineno, f'does this except take {exc}?'; return
                        if t: yield from s.handler(h, exc, seen); return
                if c not in n.finalbody and any(isinstance(x, (ast.Return, ast.Break, ast.Continue)) and s.owner(x) is s.owner(n) for f in n.finalbody for x in ast.walk(f)):
                    yield 'EATEN', n.finalbody[0].lineno, 'the finally block leaves early'; return
            if isinstance(n, (ast.With, ast.AsyncWith)) and c in n.body:
                for i in n.items:
                    k = i.context_expr
                    name = nm(k.func) if isinstance(k, ast.Call) else nm(k)
                    if name == 'suppress' and any(s.takes(exc, s.types(a)) for a in getattr(k, 'args', [])):
                        yield 'EATEN', n.lineno, 'suppress()'; return
                    if name in s.base:
                        ex = [f for f in s.fn.get('__exit__', []) + s.fn.get('__aexit__', []) if getattr(s.up[f], 'name', '') == name]
                        rets = [r for f in ex for r in ast.walk(f) if isinstance(r, ast.Return) and r.value is not None]
                        if rets and all(isinstance(r.value, ast.Constant) and r.value.value for r in rets):
                            yield 'EATEN', rets[0].lineno, '__exit__ returns true'; return
                        if any(not (isinstance(r.value, ast.Constant) and not r.value.value) for r in rets):
                            yield "CAN'T SHOW", rets[0].lineno, '__exit__ can return true'; return
                    elif name in s.fn: yield "CAN'T SHOW", n.lineno, f'{name}() is a context manager made here'; return
            if isinstance(n, ast.Lambda): yield "CAN'T SHOW", n.lineno, 'inside a lambda'; return
            if isinstance(n, FN): yield from s.callers(n, exc, seen); return
        code = s.code(node) if exc == 'SystemExit' else 1
        if code == 0: yield 'EATEN', node.lineno, 'exits 0'
        elif code is None: yield "CAN'T SHOW", node.lineno, 'exit code is computed'
        else: yield 'REACHES', getattr(node, 'lineno', 0), 'top of the file'

    def code(s, n):
        if isinstance(n, ast.Raise):  # raise SystemExit(0) is an exit like any other
            if n.exc is None or nm(n.exc.func if isinstance(n.exc, ast.Call) else n.exc) != 'SystemExit': return 1
            if not isinstance(n.exc, ast.Call): return 0
            n = n.exc
        elif not isinstance(n, ast.Call) or ast.unparse(n.func) not in EXITS: return 1  # judged where it was raised
        if not n.args: return 0
        a = n.args[0]
        if isinstance(a, ast.Constant): return 0 if a.value in (0, None, False) else 1
        return 1 if isinstance(a, (ast.JoinedStr, ast.BinOp)) else None

    def handler(s, h, exc, seen):
        """The refusal is caught here. It goes on only if every way out of the handler raises or exits non-zero."""
        def ends(body):
            for x in body:
                if isinstance(x, ast.Raise): return [x]
                if isinstance(x, ast.Expr) and isinstance(x.value, ast.Call):
                    if ast.unparse(x.value.func) in EXITS: return [x.value]
                    f = s.fn.get(nm(x.value.func), [])
                    if len(f) == 1 and ends(f[0].body): return [x.value]
                if isinstance(x, ast.If) and x.orelse:
                    a, b = ends(x.body), ends(x.orelse)
                    if a and b: return a + b
                if isinstance(x, (ast.Return, ast.Continue, ast.Break)): return None
            return None
        out = ends(h.body)
        if not out:
            last = h.body[-1]
            if h.name and any(isinstance(x, (ast.Assign, ast.Call)) and any(isinstance(y, ast.Name) and y.id == h.name for y in (
                    [x.value] if isinstance(x, ast.Assign) else x.args if nm(x.func) in ('append', 'put', 'put_nowait', 'set_exception') else [])) for b in h.body for x in ast.walk(b)):
                yield "CAN'T SHOW", h.lineno, 'caught and kept: is it raised later?'; return
            ret = last.value if isinstance(last, ast.Return) else None
            if ret is not None and not (isinstance(ret, ast.Constant) and (ret.value is None or ret.value is True or (ret.value == 0 and ret.value is not False))):
                yield "CAN'T SHOW", last.lineno, 'turned into a return value: ' + ast.unparse(ret)[:50]; return
            yield 'EATEN', h.lineno, 'caught, and the handler goes on: ' + ast.unparse(last).split('\n')[0][:50]; return
        t = s.up[h]
        for x in out:
            if s.code(x) == 0: yield 'EATEN', x.lineno, 'the handler exits 0'; continue
            if s.code(x) is None: yield "CAN'T SHOW", x.lineno, 'exit code is computed'; continue
            if isinstance(x, ast.Raise):
                e = exc if x.exc is None or (isinstance(x.exc, ast.Name) and x.exc.id == h.name) else nm(x.exc.func if isinstance(x.exc, ast.Call) else x.exc)
            else:
                e = 'SystemExit'
            yield from s.climb(t, e, seen)

    def table(s, d):
        """{'reply': cmd_reply}[name](args), directly or through one variable: the calls that use the table."""
        a = s.up[d]
        key = nm(a.targets[0]) if isinstance(a, ast.Assign) and len(a.targets) == 1 else None
        return [c for c in ast.walk(s.tree) if isinstance(c, ast.Call) and isinstance(c.func, ast.Subscript)
                and (c.func.value is d or (key and nm(c.func.value) == key))]

    def callers(s, f, exc, seen):
        if f in seen: return
        seen = seen + (f,)
        if len(s.fn[f.name]) > 1: yield "CAN'T SHOW", f.lineno, f'more than one function is called {f.name}'; return
        if any(isinstance(x, (ast.Yield, ast.YieldFrom)) and s.owner(x) is f for x in ast.walk(f)):
            yield "CAN'T SHOW", f.lineno, f'{f.name} is a generator'; return
        if [d for d in f.decorator_list if nm(d) not in ('staticmethod', 'classmethod', 'property')]:
            yield "CAN'T SHOW", f.lineno, f'{f.name} has a decorator'; return
        if f.name.startswith('__') and f.name != '__init__': yield "CAN'T SHOW", f.lineno, f'{f.name} is called by Python itself'; return
        name = s.up[f].name if f.name == '__init__' else f.name
        used = [x for x in ast.walk(s.tree) if isinstance(x, (ast.Name, ast.Attribute)) and nm(x) == name and not isinstance(getattr(x, 'ctx', None), ast.Store)]
        if not used: yield "CAN'T SHOW", f.lineno, f'nothing in this file calls {f.name}'; return
        for u in used:
            p = s.up[u]
            if isinstance(p, ast.Call) and p.func is u:
                if isinstance(f, ast.AsyncFunctionDef) and not isinstance(s.up[p], ast.Await) and nm(getattr(s.up[p], 'func', None)) != 'run':
                    yield "CAN'T SHOW", p.lineno, f'{f.name} is async and not awaited here'; continue
                yield from s.climb(p, exc, seen)
            elif isinstance(p, ast.ExceptHandler): continue
            elif isinstance(p, ast.Dict) and u in p.values and s.table(p):
                for call in s.table(p): yield from s.climb(call, exc, seen)
            else: yield "CAN'T SHOW", u.lineno, f'{f.name} is handed on, not called'


def piped(n):
    """A shell line with a pipe: only the last command's exit code comes back, unless pipefail is on."""
    if not isinstance(n, ast.Call) or not n.args: return False
    if nm(n.func) not in ('system', 'popen', 'getoutput') and not any(k.arg == 'shell' and getattr(k.value, 'value', 1) for k in n.keywords): return False
    t = ''.join(x.value for x in ast.walk(n.args[0]) if isinstance(x, ast.Constant) and isinstance(x.value, str))
    return '|' in t.replace('||', '') and 'pipefail' not in t


def judge(path):
    s = File(ast.parse(open(path, errors='replace').read()))
    for n in ast.walk(s.tree):
        if piped(n): yield n.lineno, 'shell', "CAN'T SHOW", [("CAN'T SHOW", n.lineno, 'a shell pipe gives back only the last exit code')]; continue
        if isinstance(n, ast.Raise) and n.exc is not None and s.code(n) != 0: e = nm(n.exc.func if isinstance(n.exc, ast.Call) else n.exc)
        elif isinstance(n, ast.Call) and ast.unparse(n.func) in EXITS and s.code(n) != 0:
            if s.owner(n) is None and n.args and isinstance(n.args[0], ast.Call): continue  # sys.exit(main()) is the end, not a refusal
            e = 'SystemExit'
        else: continue
        s.done = set()
        v = list(dict.fromkeys(s.climb(n, e, ())))
        if e == 'SystemExit' and s.code(n) is None and not v[0][2].startswith('exit code'): v.append(("CAN'T SHOW", n.lineno, 'exit code is computed'))
        worst = next((k for k in ('EATEN', "CAN'T SHOW", 'REACHES') if any(x[0] == k for x in v)), "CAN'T SHOW")
        yield n.lineno, e, worst, [x for x in v if x[0] == worst][:2]


def main(args):
    tot, bad, files = {}, 0, 0
    for a in args:
        if not os.path.exists(a): print('NO SUCH FILE', a); bad += 1; continue
        for d, ds, fs in ([(os.path.dirname(a), [], [os.path.basename(a)])] if os.path.isfile(a) else os.walk(a)):
            ds[:] = [x for x in ds if x not in ('node_modules', '.git', 'site-packages', '__pycache__')]
            for f in sorted(fs):
                if not f.endswith('.py'): continue
                p = os.path.join(d, f)
                try: rows = list(judge(p))
                except (SyntaxError, ValueError, RecursionError, OSError) as e: print('NOT READ', p, type(e).__name__); bad += 1; continue
                files += 1
                for ln, e, w, why in rows:
                    tot[w] = tot.get(w, 0) + 1
                    if w != 'REACHES': print(f'{p}:{ln} {e} {w} ' + '; '.join(f'line {l}: {y}' for _, l, y in why))
    print(f"{files} file(s), {bad} not read. " + ', '.join(f'{k}: {tot.get(k, 0)}' for k in ('EATEN', "CAN'T SHOW", 'REACHES')))
    if tot.get('EATEN'): return 10
    if tot.get("CAN'T SHOW"): return 11
    if bad or not tot: print('Nothing judged, or not everything: this is no all-clear.'); return 12
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
