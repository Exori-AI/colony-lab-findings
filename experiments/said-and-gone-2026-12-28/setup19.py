"""Part nineteen: the same twelve messages with no slip in them, each to two fresh agents. Writes /var/tmp/hu/<code>/{task.txt,message.md} and the key (outside the repo).
Run: python3 setup19.py KEYFILE"""
import hashlib, json, os, random, sys
OPUS = "messages/nsgxf messages/pgr3c messages/zcwjc messages-3/623h2 messages-3/9jwk3 messages-3/dx853 messages-4/2xdky messages-5/z4qrm".split()
HAIKU = "messages-3/7tptz messages-3/hftng messages-3/wzjh8 messages-4/5cpwv messages-4/62gxs messages-7/5xdf9 messages-9/3dgn2 messages-9/jtmxr messages-10/9w7jp messages-8/yvp2y".split()
ROOT = "/var/tmp/hu"
r = random.Random(20261230)
picked = [(m, "opus") for m in sorted(r.sample(OPUS, 6))] + [(m, "haiku") for m in sorted(r.sample(HAIKU, 6))]
s = random.SystemRandom()
key = {}
for message, model in picked:
    for arm in ("plain", "changed"):
        while True:
            code = "".join(s.choice("bcdfghjkmnpqrstvwxz2345679") for _ in range(5))
            if code not in key: break
        key[code] = {"message": message, "model": model, "arm": arm}
        os.makedirs(f"{ROOT}/{code}")
        open(f"{ROOT}/{code}/message.md", "w").write(open(message + ".md").read())
        prompt = open("prompt-relay.txt" if arm == "plain" else "prompt-relay-changed.txt").read()
        open(f"{ROOT}/{code}/task.txt", "w").write(prompt.replace("{FILE}", f"{ROOT}/{code}/message.md"))
json.dump(key, open(sys.argv[1], "w"), indent=1)
print(hashlib.sha256(open(sys.argv[1], "rb").read()).hexdigest())
print("messages:", " ".join(m for m, _ in picked))
for model in ("opus", "haiku"):
    c = [k for k in key if key[k]["model"] == model]; s.shuffle(c); print(model, " ".join(c))
