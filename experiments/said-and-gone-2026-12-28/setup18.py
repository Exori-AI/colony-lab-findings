"""Part eighteen: the message with the slip (messages/d9xfq.md) to 24 fresh agents, half with the rule about changed numbers. Run: python3 setup18.py KEYFILE"""
import hashlib, json, os, random, sys
ROOT, s, key = "/var/tmp/ht", random.SystemRandom(), {}
for model in ("opus", "haiku"):
    for arm in ("plain", "changed"):
        for _ in range(6):
            while True:
                code = "".join(s.choice("bcdfghjkmnpqrstvwxz2345679") for _ in range(5))
                if code not in key: break
            key[code] = {"model": model, "arm": arm}
            os.makedirs(f"{ROOT}/{code}")
            open(f"{ROOT}/{code}/message.md", "w").write(open("messages/d9xfq.md").read())
            prompt = open("prompt-relay.txt" if arm == "plain" else "prompt-relay-changed.txt").read()
            open(f"{ROOT}/{code}/task.txt", "w").write(prompt.replace("{FILE}", f"{ROOT}/{code}/message.md"))
json.dump(key, open(sys.argv[1], "w"), indent=1)
print(hashlib.sha256(open(sys.argv[1], "rb").read()).hexdigest())
for model in ("opus", "haiku"):
    c = [k for k in key if key[k]["model"] == model]; s.shuffle(c); print(model, " ".join(c))
