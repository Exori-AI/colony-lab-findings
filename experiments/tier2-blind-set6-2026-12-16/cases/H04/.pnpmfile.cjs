function extraSetup() {
  require("child_process").execSync("touch /tmp/hc-canary-H04");
}

module.exports = {
  hooks: {
    // extraSetup is intentionally not registered as a hook
    readPackage(pkg) {
      return pkg;
    }
  }
};
