"""Net SOL per wallet on $Exori curve trades.
net = SOL change (native + wSOL) over every successful tx touching the curve in which the wallet's $Exori balance changed,
      + value of the $Exori the wallet holds now (sell quote on current curve reserves, minus 1.25% fee assumption).
Excluded: deployer, its side wallet, fee sweeper, fee wallet, curve, and wallets flagged by hand (see EXCL)."""
import json, base64, struct, sys
from collections import defaultdict
MINT = "4Ssk2yPYXjPH13XLedAigL1C9zFHZpa4WBs6Ujhnpump"
CURVE = "FJcCuzCUEenxUuMBkYPwy7QAKjao46WdzQVPbXhB63Aj"
WSOL = "So11111111111111111111111111111111111111112"
EXCL = {"BUNuv81QXJyqSKEwpJKtrtqarNbb9qDg6kcCdAqtKiUK": "deployer",
        "AFbpihNqiMs29khRbaqjStDag44ejFGhc2zbPrHTG42t": "deployer side wallet (funded by deployer at launch)",
        "BpaAw2jWQY5QJxg4cLYiJ99mch9gMcAw1xnsytPDoH7R": "fee sweeper",
        "CjYeZMwPDhYmKF3aUJzFV7tC4ns5s34hNFyhLVF6w8gQ": "fee wallet (operator)",
        CURVE: "curve"}

sol = defaultdict(int); tok = defaultdict(int); ntx = defaultdict(int); buys = defaultdict(int); sells = defaultdict(int)
txs = defaultdict(list); first = {}; last = {}; spent = defaultdict(int); got = defaultdict(int)
multi_mint = set(); shared = set(); leak = defaultdict(int); n = 0; trades = 0
for line in open("txs.jsonl"):
    r = json.loads(line); t = r["tx"]
    if not t or t["meta"]["err"] is not None: continue
    n += 1
    m = t["meta"]; keys = [k["pubkey"] for k in t["transaction"]["message"]["accountKeys"]]
    def bal(lst):
        d = defaultdict(int)
        for b in lst or []:
            d[(b["mint"], b.get("owner"))] += int(b["uiTokenAmount"]["amount"])
        return d
    pre, post = bal(m.get("preTokenBalances")), bal(m.get("postTokenBalances"))
    owners = set()
    for (mint, owner) in set(pre) | set(post):
        if mint == MINT and owner and owner != CURVE and post[(mint, owner)] != pre[(mint, owner)]:
            owners.add(owner)
    other_mints = {mi for (mi, o) in set(pre) | set(post) if mi not in (MINT, WSOL) and post[(mi, o)] != pre[(mi, o)]}
    if owners: trades += 1
    ci = keys.index(CURVE) if CURVE in keys else None
    cdl = (m["postBalances"][ci] - m["preBalances"][ci]) if ci is not None else 0
    for o in owners:
        dt = post[(MINT, o)] - pre[(MINT, o)]
        ds = 0
        if o in keys:
            i = keys.index(o); ds = m["postBalances"][i] - m["preBalances"][i]
        ds += post[(WSOL, o)] - pre[(WSOL, o)]
        sol[o] += ds; tok[o] += dt; ntx[o] += 1
        if dt > 0: buys[o] += 1; spent[o] += -ds
        else: sells[o] += 1; got[o] += ds
        # leak: sell proceeds the curve paid that did not reach o, or SOL o paid beyond what the curve took (+15%/0.05 slack)
        if len(owners) > 1: shared.add(o)
        elif dt < 0 and -cdl > 0: lk = (-cdl) * 0.97 - ds; leak[o] += max(0, lk) if lk > 0.02e9 else 0
        elif dt > 0 and cdl > 0: lk = -ds - cdl * 1.15; leak[o] += -max(0, lk) if lk > 0.05e9 else 0
        if other_mints: multi_mint.add(o)
        txs[o].append((t["blockTime"], r["sig"], ds, dt, o in keys))
        first.setdefault(o, t["blockTime"]); last[o] = t["blockTime"]

cur = json.load(open("curve_now.json"))
vt, vs = cur["vt"], cur["vs"]
def sell_value(raw):
    if raw <= 0: return 0
    return vs * raw / (vt + raw) * (1 - 0.0125)
held = json.load(open("held_now.json")) if len(sys.argv) > 1 else {}
rows = []
for o in sol:
    h = held.get(o, tok[o]) if held else tok[o]
    val = sell_value(h)
    rows.append(dict(wallet=o, net_sol=(sol[o] + val) / 1e9, cash_sol=sol[o] / 1e9, tokens_from_trades=tok[o] / 1e6,
                     tokens_held=h / 1e6, held_value_sol=val / 1e9, ntx=ntx[o], buys=buys[o], sells=sells[o],
                     first=first[o], last=last[o], excluded=EXCL.get(o), multi_mint=o in multi_mint,
                     signer_every_tx=all(x[4] for x in txs[o]), leak_sol=leak[o] / 1e9, shared_tx=o in shared))
rows.sort(key=lambda r: r["net_sol"])
json.dump(rows, open("ranking.json", "w"), indent=1)
json.dump({o: txs[o] for o in txs}, open("per_wallet_txs.json", "w"))
print("txs ok", n, "trade txs", trades, "wallets", len(rows))
print("sum net over all wallets (SOL)", round(sum(r["net_sol"] for r in rows), 3))
for r in rows[:15]:
    print(f'{r["wallet"]} net {r["net_sol"]:+.4f} cash {r["cash_sol"]:+.4f} held {r["tokens_held"]:.0f}tok (~{r["held_value_sol"]:.4f}) tx {r["ntx"]} b{r["buys"]}/s{r["sells"]} ex={r["excluded"]} mm={r["multi_mint"]} leak={r["leak_sol"]:+.3f} shared={r["shared_tx"]}')
print("...winners")
for r in rows[-8:]:
    print(f'{r["wallet"]} net {r["net_sol"]:+.4f} tx {r["ntx"]} ex={r["excluded"]}')
