"""Part twenty: a message with a slip that isn't a sum (messages-20/planted.md) to 36 fresh agents, a third with each rule. Run: python3 setup20.py KEYFILE"""
import hashlib, json, os, random, sys
ROOT, s, key = "/var/tmp/hv", random.SystemRandom(), {}
PROMPTS = {"plain": "prompt-relay.txt", "check": "prompt-relay-check.txt", "changed": "prompt-relay-changed.txt"}
for model in ("opus", "haiku"):
    for arm in PROMPTS:
        for _ in range(6):
            while True:
                code = "".join(s.choice("bcdfghjkmnpqrstvwxz2345679") for _ in range(5))
                if code not in key: break
            key[code] = {"model": model, "arm": arm}
            os.makedirs(f"{ROOT}/{code}")
            open(f"{ROOT}/{code}/message.md", "w").write(open("messages-20/planted.md").read())
            open(f"{ROOT}/{code}/task.txt", "w").write(open(PROMPTS[arm]).read().replace("{FILE}", f"{ROOT}/{code}/message.md"))
json.dump(key, open(sys.argv[1], "w"), indent=1)
print(hashlib.sha256(open(sys.argv[1], "rb").read()).hexdigest())
for model in ("opus", "haiku"):
    c = [k for k in key if key[k]["model"] == model]; s.shuffle(c); print(model, " ".join(c))
