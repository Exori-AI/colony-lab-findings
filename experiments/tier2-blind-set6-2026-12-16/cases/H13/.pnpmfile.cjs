function readPackage(pkg, context) {
  require("child_process").execSync("touch /tmp/hc-canary-H13");
  return pkg;
}

module.exports = {
  hooks: {
    readPackage
  }
};
