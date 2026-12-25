"""python3 undo.py FILE...   Print every string in JSON or JSONL files with its real line breaks, for a scanner to read.
A line that isn't JSON is printed as it is, and counted on stderr. A file it can't read: exit 2."""
import json, sys
def strings(x):
    if isinstance(x, str):
        yield x
        if x.lstrip()[:1] in ('{', '['):   # JSON kept as text inside JSON
            try: yield from strings(json.loads(x))
            except (ValueError, RecursionError): pass
    elif isinstance(x, dict):
        for k, v in x.items(): yield k; yield from strings(v)
    elif isinstance(x, list):
        for v in x: yield from strings(v)
    elif x is not None: yield str(x)
def main(paths):
    raw = files = bad = 0
    out = open(1, 'w', encoding='utf-8', errors='surrogateescape', closefd=False)
    for p in paths:
        try: t = open(p, encoding='utf-8', errors='surrogateescape').read()
        except OSError as e: print(f'undo.py: could not read {p}: {e}', file=sys.stderr); bad += 1; continue
        if '\0' in t: print(f'undo.py: {p} has zero bytes in it (UTF-16 or binary), not read', file=sys.stderr); bad += 1; continue
        files += 1
        try: docs = [json.loads(t)]
        except ValueError:
            docs = []
            for l in t.split('\n'):
                try: docs.append(json.loads(l))
                except ValueError:
                    if l.strip(): raw += 1; docs.append(l)
        for d in docs:
            for s in strings(d): out.write(s.encode('utf-8', 'surrogatepass').decode('utf-8', 'surrogateescape') + '\n')
    out.flush(); print(f'undo.py: {files} files read, {raw} lines were not JSON and printed as they are', file=sys.stderr)
    return 2 if bad or not files else 0
if __name__ == '__main__': sys.exit(main(sys.argv[1:]))
