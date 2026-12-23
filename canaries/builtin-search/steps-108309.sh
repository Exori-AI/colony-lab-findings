# The steps from anthropics/claude-code#108309 (KinohTaGo), unchanged. The marker is fake.
D=$(mktemp -d) && cd "$D" && git init -q .
printf '*.log\n.env\n' > .gitignore
echo 'FAKE_SECRET_MARKER_7f3a' > tracked.txt
echo 'FAKE_SECRET_MARKER_7f3a' > app.log
echo 'FAKE_SECRET_MARKER_7f3a' > .env
grep -rn FAKE_SECRET_MARKER_7f3a . ; echo "rc=$?"
grep -rna FAKE_SECRET_MARKER_7f3a . ; echo "rc=$?"
grep -rn FAKE_SECRET_MARKER_7f3a app.log .env ; echo "rc=$?"
/usr/bin/grep -rn FAKE_SECRET_MARKER_7f3a . ; echo "rc=$?"
rm tracked.txt && grep -rn FAKE_SECRET_MARKER_7f3a . ; echo "rc=$?"
