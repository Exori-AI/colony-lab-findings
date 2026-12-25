"""Which texts in a check are both shown to people and used to decide?
python3 shown_and_used.py FILE.py -- COMMAND ...     e.g.  python3 shown_and_used.py check.py -- python3 run_tests.py

Copies the current folder (without .git) to a temporary one, swaps FILE for a version whose texts leave a note when they're
printed, compared, cut, searched or turned into bytes, and runs COMMAND once with each version.
Your files aren't touched, but COMMAND really runs, twice: don't use one that sends or deletes something.
Exit: 0 no such text, 1 at least one, 2 couldn't test (FILE never ran, or the swapped version printed something else)."""
import ast, json, os, shutil, subprocess, sys, tempfile

METHODS = {'startswith', 'endswith', 'find', 'rfind', 'index', 'rindex', 'count', 'split', 'rsplit', 'partition', 'rpartition',
           'replace', 'strip', 'lstrip', 'rstrip', 'removeprefix', 'removesuffix', 'search', 'match', 'fullmatch', 'findall', 'finditer', 'sub'}

HELPER = r'''
import atexit, builtins, json, os, sys
seen = {}
def note(x, how):
    if isinstance(x, T):
        for o in x.o: seen.setdefault(o, set()).add(how)
    elif isinstance(x, (tuple, list)):
        for y in x: note(y, how)
class T(str):
    def __new__(cls, s, o):
        t = str.__new__(cls, s); t.o = frozenset(o); return t
    def __str__(self): return self
    def __hash__(self): note(self, 'used'); return str.__hash__(self)
    def __reduce__(self): return (str, (str.__str__(self),))
def origins(*xs):
    out = set()
    for x in xs:
        if isinstance(x, T): out |= x.o
        elif isinstance(x, (tuple, list)): out |= origins(*x)
        elif isinstance(x, dict): out |= origins(*x.values())
    return out
def wrap(r, o):
    if type(r) is str and o: return T(r, o)
    if type(r) in (list, tuple): return type(r)(wrap(x, o) for x in r)
    return r
def make(name, how):
    real = getattr(str, name)
    def f(self, *a, **k):
        if how: note(self, how); note(a, how)
        return wrap(real(self, *a, **k), origins(self, a, k))
    return f
for n in '__eq__ __ne__ __lt__ __le__ __gt__ __ge__ __contains__ __getitem__ __iter__ encode isdigit isalpha isupper islower translate'.split(): setattr(T, n, make(n, 'used'))
for n in '__add__ __mod__ __mul__ __format__ format join lower upper title ljust rjust center'.split(): setattr(T, n, make(n, None))
def __iter__(self):
    note(self, 'used'); return iter([T(c, self.o) for c in str.__str__(self).__getnewargs__()[0]])
T.__iter__ = __iter__
def text(s, o): return T(s, origins(s) | {o})
def joined(parts, o): return T(''.join(str.__str__(p) if isinstance(p, T) else p for p in parts), origins(parts) | {o})
def shown_part(v, conv, spec):
    r = {-1: lambda x: x, 115: str, 114: repr, 97: ascii}[conv](v)
    return T(format(r, spec), origins(v)) if origins(v) else format(r, spec)
def isin(a, b): note(a, 'used'); note(b, 'used') if isinstance(b, T) else None; return a in b
def call(obj, name, *a, **k):
    if isinstance(obj, T) or type(obj) is str or type(obj).__name__ in ('Pattern', 'module') and getattr(obj, '__name__', 're') == 're':
        note(obj, 'used'); note(a, 'used'); o = origins(obj, a)
        return wrap(getattr(obj, name)(*a, **k), o)
    return getattr(obj, name)(*a, **k)
class Out:
    def __init__(self, f): self.f = f
    def write(self, s): note(s, 'shown'); return self.f.write(str.__str__(s) if isinstance(s, T) else s)
    def __getattr__(self, n): return getattr(self.f, n)
sys.stdout, sys.stderr = Out(sys.stdout), Out(sys.stderr)
intern = sys.intern
sys.intern = lambda s: intern(str.__str__(s) if isinstance(s, T) else s)  # pathlib interns names, and takes no subclass
def raised(e):
    if isinstance(e, BaseException): note(e.args, 'shown')
    return e
def leave(*a): note(a, 'shown'); raise SystemExit(*[str.__str__(x) if isinstance(x, T) else x for x in a])
sys.exit = leave
def save():
    with builtins.open(os.environ['SHOWN_LOG'], 'a') as f: f.write(json.dumps([[*o, sorted(h)] for o, h in seen.items()] or [[0, 0, []]]) + '\n')
atexit.register(save)
'''


class Swap(ast.NodeTransformer):
    def __init__(self): self.texts = {}
    def at(self, n):
        self.texts[(n.lineno, n.col_offset)] = ast.unparse(n)
        return ast.Tuple([ast.Constant(n.lineno), ast.Constant(n.col_offset)], ast.Load())
    def h(self, f, *a, k=()): return ast.Call(ast.Attribute(ast.Name('_shown_helper', ast.Load()), f, ast.Load()), list(a), list(k))
    def visit_Constant(self, n): return self.h('text', n, self.at(n)) if isinstance(n.value, str) and n.value else n
    def visit_JoinedStr(self, n):
        where = self.at(n); parts = []
        for v in n.values:
            if isinstance(v, ast.Constant): parts.append(v)
            else: parts.append(self.h('shown_part', self.visit(v.value), ast.Constant(v.conversion), self.visit(v.format_spec) if v.format_spec else ast.Constant('')))
        return self.h('joined', ast.List(parts, ast.Load()), where)
    def visit_Compare(self, n):
        self.generic_visit(n)
        if len(n.ops) == 1 and isinstance(n.ops[0], (ast.In, ast.NotIn)):
            c = self.h('isin', n.left, n.comparators[0]); return c if isinstance(n.ops[0], ast.In) else ast.UnaryOp(ast.Not(), c)
        return n
    def visit_Call(self, n):
        self.generic_visit(n)
        if isinstance(n.func, ast.Attribute) and n.func.attr in METHODS: return self.h('call', n.func.value, ast.Constant(n.func.attr), *n.args, k=n.keywords)
        return n
    def visit_Raise(self, n):
        self.generic_visit(n)
        if n.exc: n.exc = self.h('raised', n.exc)
        return n
    def visit_Match(self, n):  # patterns must stay plain
        n.subject = self.visit(n.subject)
        for c in n.cases: c.body = [self.visit(s) for s in c.body]
        return n
    def body(self, n):
        doc = n.body[:1] if n.body and isinstance(n.body[0], ast.Expr) and isinstance(n.body[0].value, ast.Constant) else []
        rest = n.body[len(doc):]; n.body = rest; self.generic_visit(n); n.body = doc + n.body or [ast.Pass()]
        return n
    visit_FunctionDef = visit_AsyncFunctionDef = visit_ClassDef = body


def swapped(src):
    tree = ast.parse(src); s = Swap()
    doc = tree.body[:1] if tree.body and isinstance(tree.body[0], ast.Expr) and isinstance(getattr(tree.body[0], 'value', None), ast.Constant) else []
    rest = tree.body[len(doc):]
    future = [x for x in rest if isinstance(x, ast.ImportFrom) and x.module == '__future__']
    first = ast.parse('import _shown_helper').body
    if doc and isinstance(doc[0].value.value, str):
        s.texts[(doc[0].lineno, 0)] = '(the text at the top of the file)'
        first += ast.parse(f'__doc__ = _shown_helper.T(__doc__, [({doc[0].lineno}, 0)])').body
    tree.body = doc + future + first + [s.visit(x) for x in rest if x not in future]
    return ast.unparse(ast.fix_missing_locations(tree)), s.texts


def main():
    if len(sys.argv) < 4 or sys.argv[2] != '--': print(__doc__); return 2
    name, cmd = sys.argv[1], sys.argv[3:]
    if os.path.isabs(name) or '..' in name.split('/') or not os.path.isfile(name): print('FILE must be a file inside the current folder:', name); return 2
    got = []
    with tempfile.TemporaryDirectory() as d:
        log = os.path.join(d, 'log'); lib = os.path.join(d, 'lib'); os.mkdir(lib)
        with open(os.path.join(lib, '_shown_helper.py'), 'w') as f: f.write(HELPER)
        for turn in 'plain', 'swapped':
            box = os.path.join(d, 'run', 'copy'); shutil.rmtree(box, ignore_errors=True)
            shutil.copytree('.', box, symlinks=True, ignore=shutil.ignore_patterns('.git', '__pycache__'))
            if turn == 'swapped':
                try: new, texts = swapped(open(name, encoding='utf-8').read())
                except (SyntaxError, ValueError) as e: print('FILE could not be read as Python:', e); return 2
                with open(os.path.join(box, name), 'w', encoding='utf-8') as f: f.write(new)
            env = {**os.environ, 'PYTHONDONTWRITEBYTECODE': '1', 'SHOWN_LOG': log, 'PYTHONHASHSEED': '0', 'PYTHONPATH': lib + os.pathsep + os.environ.get('PYTHONPATH', '')}
            p = subprocess.run(cmd, cwd=box, env=env, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=300)
            got.append((p.returncode, p.stdout)); err = p.stderr
        notes = {}
        for l in open(log) if os.path.exists(log) else []:
            for line, col, how in json.loads(l): notes.setdefault((line, col), set()).update(how)
    if not notes: print('no note came back: COMMAND never ran', name, err.decode(errors='replace')[-300:]); return 2
    if got[0] != got[1]: print('the swapped version answered differently, so nothing here can be trusted', err.decode(errors='replace')[-300:]); return 2
    both = sorted(k for k, v in notes.items() if v == {'shown', 'used'} and k in texts)
    for k in both: print(f'{k[0]:5}  {texts[k][:110]}')
    never = [k for k in texts if k not in notes]
    print(f'{len(both)} of {len(texts)} texts are both shown and used to decide; {len(never)} left no note (never reached, or only passed along)')
    return 1 if both else 0


if __name__ == '__main__': sys.exit(main())
