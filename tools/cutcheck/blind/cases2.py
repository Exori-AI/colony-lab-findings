CASES = [
    ('two keys, rows differ in one part, reordered',
     'before.jsonl', '{"q": "add two numbers", "i": "1 2", "o": "3"}\n{"q": "add two numbers", "i": "2 2", "o": "4"}\n{"q": "say hi", "i": "2 2", "o": "hi"}\n',
     'after.jsonl', '{"q": "say hi", "i": "2 2", "o": "hi"}\n{"q": "add two numbers", "i": "2 2", "o": "4"}\n{"q": "add two numbers", "i": "1 2", "o": "3"}\n',
     ['--key', 'q', '--key', 'i'], 0),

    ('row gone that differs only in second key',
     'before.jsonl', '{"q": "sum", "i": "1", "o": "same"}\n{"q": "sum", "i": "2", "o": "same"}\n',
     'after.jsonl', '{"q": "sum", "i": "1", "o": "same"}\n',
     ['--key', 'q', '--key', 'i'], 20),

    ('empty key part, mirrored pair',
     'before.csv', 'q,i,o\nalpha,,first\n,alpha,second\n',
     'after.csv', 'q,i,o\n,alpha,second\nalpha,,first\n',
     ['--key', 'q', '--key', 'i'], 0),

    ('plus separator in keys must not collide',
     'before.jsonl', '{"q": "a + b", "i": "c", "o": "one"}\n{"q": "a", "i": "b + c", "o": "two"}\n',
     'after.jsonl', '{"q": "a", "i": "b + c", "o": "two"}\n{"q": "a + b", "i": "c", "o": "one"}\n',
     ['--key', 'q', '--key', 'i'], 0),

    ('text moved across the key boundary',
     'before.jsonl', '{"q": "a + b", "i": "c", "o": "answer"}\n',
     'after.jsonl', '{"q": "a", "i": "b + c", "o": "answer"}\n',
     ['--key', 'q', '--key', 'i'], 20),

    ('numeric keys, new row whose digits concatenate alike',
     'before.json', '[{"q": 1, "i": 23, "o": "x"}, {"q": 12, "i": 3, "o": "y"}]',
     'after.json', '[{"q": 12, "i": 3, "o": "y"}, {"q": 1, "i": 23, "o": "x"}, {"q": 123, "i": "", "o": "z"}]',
     ['--key', 'q', '--key', 'i'], 21),

    ('key number 1 rewritten as 1.0',
     'before.jsonl', '{"q": "p", "i": 1, "o": "v"}\n{"q": "p", "i": 2, "o": "w"}\n',
     'after.jsonl', '{"q": "p", "i": 1.0, "o": "v"}\n{"q": "p", "i": 2, "o": "w"}\n',
     ['--key', 'q', '--key', 'i'], 20),

    ('second key field missing in one row',
     'before.jsonl', '{"q": "a", "i": "1", "o": "x"}\n{"q": "b", "o": "y"}\n',
     'after.jsonl', '{"q": "a", "i": "1", "o": "x"}\n{"q": "b", "o": "y"}\n',
     ['--key', 'q', '--key', 'i'], 22),

    ('exact duplicate rows, no skip flag',
     'before.jsonl', '{"q": "a", "i": "1", "o": "x"}\n{"q": "a", "i": "1", "o": "x"}\n{"q": "b", "i": "1", "o": "y"}\n',
     'after.jsonl', '{"q": "a", "i": "1", "o": "x"}\n{"q": "a", "i": "1", "o": "x"}\n{"q": "b", "i": "1", "o": "y"}\n',
     ['--key', 'q', '--key', 'i'], 22),

    ('exact duplicates skipped, rest fine',
     'before.jsonl', '{"q": "a", "i": "1", "o": "x"}\n{"q": "a", "i": "1", "o": "x"}\n{"q": "b", "i": "1", "o": "y"}\n',
     'after.jsonl', '{"q": "a", "i": "1", "o": "x"}\n{"q": "a", "i": "1", "o": "x"}\n{"q": "b", "i": "1", "o": "y"}\n',
     ['--key', 'q', '--key', 'i', '--skip-repeated'], 22),

    ('loss hidden inside skipped rows',
     'before.jsonl', '{"q": "a", "i": "1", "o": "long protein MKTAYIAKQR"}\n{"q": "a", "i": "1", "o": "other text"}\n{"q": "b", "i": "1", "o": "kept"}\n',
     'after.jsonl', '{"q": "a", "i": "1", "o": "removed"}\n{"q": "a", "i": "1", "o": "other text"}\n{"q": "b", "i": "1", "o": "kept"}\n',
     ['--key', 'q', '--key', 'i', '--skip-repeated'], 22),

    ('loss in a compared row beside skipped rows',
     'before.jsonl', '{"q": "a", "i": "1", "o": "x"}\n{"q": "a", "i": "1", "o": "z"}\n{"q": "b", "i": "1", "o": "seq MKTAYIAKQR end"}\n',
     'after.jsonl', '{"q": "a", "i": "1", "o": "x"}\n{"q": "a", "i": "1", "o": "z"}\n{"q": "b", "i": "1", "o": "seq end"}\n',
     ['--key', 'q', '--key', 'i', '--skip-repeated'], 20),

    ('key repeated only in before, deduplicated after',
     'before.csv', 'q,i,o\na,1,x\na,1,x\nb,2,y\n',
     'after.csv', 'q,i,o\na,1,x\nb,2,y\n',
     ['--key', 'q', '--key', 'i', '--skip-repeated'], 22),

    ('key repeated only in after, another row gone',
     'before.tsv', 'q\ti\to\na\t1\tx\nb\t2\ty\nc\t3\tz\n',
     'after.tsv', 'q\ti\to\na\t1\tx\na\t1\tx again\nb\t2\ty\n',
     ['--key', 'q', '--key', 'i', '--skip-repeated'], 20),

    ('ok field changed, repeated rows skipped',
     'before.jsonl', '{"q": "a", "i": "1", "score": "low"}\n{"q": "d", "i": "1", "score": "low"}\n{"q": "d", "i": "1", "score": "mid"}\n',
     'after.jsonl', '{"q": "a", "i": "1", "score": "high"}\n{"q": "d", "i": "1", "score": "low"}\n{"q": "d", "i": "1", "score": "mid"}\n',
     ['--key', 'q', '--key', 'i', '--skip-repeated', '--ok', 'score'], 22),

    ('ok nested field, skip flag with nothing repeated',
     'before.jsonl', '{"q": "a b", "i": "c", "m": {"score": "low"}, "o": "t"}\n{"q": "a", "i": "b c", "m": {"score": "low"}, "o": "u"}\n',
     'after.jsonl', '{"q": "a", "i": "b c", "m": {"score": "high"}, "o": "u"}\n{"q": "a b", "i": "c", "m": {"score": "high"}, "o": "t"}\n',
     ['--key', 'q', '--key', 'i', '--skip-repeated', '--ok', 'm.score'], 0),

    ('ok does not hide loss in another field',
     'before.csv', 'q,i,score,o\na,1,3,the full answer\nd,1,3,dup\nd,1,4,dup\n',
     'after.csv', 'q,i,score,o\na,1,5,the answer\nd,1,3,dup\nd,1,4,dup\n',
     ['--key', 'q', '--key', 'i', '--skip-repeated', '--ok', 'score'], 20),

    ('new column only, two keys and skip flag',
     'before.tsv', 'q\ti\to\nwhat is it\t\ta cat\nwhat is it\tphoto two\ta dog\n',
     'after.tsv', 'q\ti\to\tsource\nwhat is it\t\ta cat\tweb\nwhat is it\tphoto two\ta dog\tweb\n',
     ['--key', 'q', '--key', 'i', '--skip-repeated'], 21),

    ('second --key has no value',
     'before.jsonl', '{"q": "a", "i": "1"}\n',
     'after.jsonl', '{"q": "a", "i": "1"}\n',
     ['--key', 'q', '--key'], 2),

    ('skip flag with --ok lacking a value',
     'before.jsonl', '{"q": "a", "i": "1"}\n',
     'after.jsonl', '{"q": "a", "i": "1"}\n',
     ['--key', 'q', '--key', 'i', '--skip-repeated', '--ok'], 2),
]
