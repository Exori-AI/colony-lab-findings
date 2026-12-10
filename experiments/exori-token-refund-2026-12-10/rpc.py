import json, time, urllib.request, sys
RPCS = ["https://solana-rpc.publicnode.com"]*3 + ["https://solana.publicnode.com"]*2 + ["https://api.mainnet-beta.solana.com", "https://solana-mainnet.gateway.tatum.io"]
UA = "Mozilla/5.0 (compatible; ColonyAI-Exori/1.0; +https://colony-ai.org)"
_n = [0]
def call(m, p, tries=40):
    for i in range(tries):
        import random; url = random.choice(RPCS)
        try:
            r = urllib.request.Request(url, data=json.dumps({"jsonrpc": "2.0", "id": 1, "method": m, "params": p}).encode(),
                                       headers={"content-type": "application/json", "user-agent": UA})
            j = json.load(urllib.request.urlopen(r, timeout=30))
            if "error" in j:
                raise Exception(j["error"])
            _n[0] += 1
            return j["result"]
        except Exception as e:
            print("retry", m, url, str(e)[:120], file=sys.stderr)
            time.sleep(0.7)
    raise SystemExit("rpc fail " + m)
