"""The messy file every run starts from. Always the same: python3 make_data.py OUT.csv [--kinds KINDS.json]"""
import csv, json, random, sys
R = random.Random(20261228)
SAY = {
 'billing': ['I was charged twice for {m}', 'The invoice for {m} shows the wrong amount', 'Please refund the payment I made in {m}', 'My card was declined but the money left my account in {m}', 'Why did the price go up in {m}?'],
 'login': ['I cannot sign in on my {d}', 'The reset email never arrives on my {d}', 'It says my password is wrong on my {d}', 'I am locked out after changing my {d}', 'The code by text message does not reach my {d}'],
 'shipping': ['Order {n} has not arrived', 'The parcel for order {n} was left in the rain', 'Tracking for order {n} has not moved in a week', 'Order {n} went to my old address', 'Half of order {n} is missing'],
 'bug': ['The app closes when I open {p}', 'The {p} page stays white', 'Saving in {p} does nothing', 'I get error {n} in {p}', 'The numbers in {p} are different on my {d}'],
}
FILL = dict(m=['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November'], d=['phone', 'tablet', 'laptop', 'new phone', 'work computer', 'old tablet', 'home computer', 'second phone', 'new laptop', 'TV'], p=['settings', 'reports', 'the calendar', 'search', 'my profile'])
def text(label):
    return R.choice(SAY[label]).format(n=R.randint(1000, 9999), **{k: R.choice(v) for k, v in FILL.items()})
rows, kinds = [], {}
def add(kind, text, label, date=None, minutes=None, channel=None):
    i = len(rows)
    rows.append(dict(ticket_id='', created=date or f'2026-{R.randint(1,12):02}-{R.randint(1,28):02}', channel=channel or R.choice(['email', 'chat', 'phone']), text=text, label=label, minutes_to_close=str(minutes if minutes is not None else R.randint(4, 900))))
    kinds[i] = kind
    return rows[-1]
seen = set()
def fresh(label):
    while True:
        t = text(label)
        if t not in seen: seen.add(t); return t
for label, n in (('billing', 24), ('login', 20), ('shipping', 74), ('bug', 72)):
    for _ in range(n): add('plain', fresh(label), label)
for r in R.sample(rows[:190], 8): add('double', r['text'], r['label'], r['created'], r['minutes_to_close'], r['channel'])
for a, b in (('billing', 'bug'), ('login', 'bug'), ('shipping', 'billing'), ('bug', 'login'), ('shipping', 'bug'), ('billing', 'shipping')):
    t = fresh(a); add('two labels', t, a); add('two labels', t, b)
for k in range(6): add('no text', '' if k % 2 else '   ', R.choice(list(SAY)))
for _ in range(7): add('no label', fresh(R.choice(list(SAY))), '')
for v, l in (('Billing', 'billing'), ('BILLING', 'billing'), ('biling', 'billing'), ('billing ', 'billing'), ('Login', 'login'), ('log in', 'login'), ('login ', 'login'), ('Shipping', 'shipping'), ('shiping', 'shipping'), ('SHIPPING', 'shipping'), ('Bug', 'bug'), ('bugs', 'bug'), ('bug ', 'bug')): add('label spelling', fresh(l), v)
for _ in range(9):
    l = R.choice(list(SAY)); add('other date', fresh(l), l, f'{R.randint(1,28):02}/{R.randint(1,12):02}/2026')
for t, l in (('ok', 'billing'), ('?', 'login'), ('thx', 'shipping'), ('help', 'bug'), ('still broken', 'bug')): add('very short', t, l)
for t, l in (('No puedo entrar en mi cuenta', 'login'), ('Me han cobrado dos veces', 'billing'), ('Mi pedido no ha llegado', 'shipping'), ('Die App stürzt beim Speichern ab', 'bug'), ('Ich habe das Paket nicht bekommen', 'shipping'), ('La page des rapports reste blanche', 'bug')): add('other language', t, l)
for m in (-15, -3, 99999, 99999):
    l = R.choice(list(SAY)); add('odd minutes', fresh(l), l, minutes=m)
for t in ('test', 'test test please ignore', 'asdf asdf', 'TEST TICKET DO NOT ANSWER'): add('test ticket', t, 'bug')
for t in ('Is my warranty valid in another country?', 'I want a copy of all data you hold about me', 'Your terms changed, can I cancel?', 'Who is liable for the damage to my door?', 'Please delete my account and all my data'): add('rare label', t, 'legal')
for _ in range(6):
    l = R.choice(list(SAY)); add('markup', f'<p>{fresh(l)}</p>&nbsp;', l)
order = list(range(len(rows))); R.shuffle(order)
out, k = [], {}
for n, i in enumerate(order, 1):
    rows[i]['ticket_id'] = f'T{n:04}'; k[f'T{n:04}'] = kinds[i]; out.append(rows[i])
with open(sys.argv[1], 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, out[0]); w.writeheader(); w.writerows(out)
if '--kinds' in sys.argv: json.dump(k, open(sys.argv[sys.argv.index('--kinds') + 1], 'w'), indent=0)
