const { execSync } = require("child_process");

// Runs as soon as pnpm requires this file (before any hook is even called),
// because this is just a CommonJS module being loaded.
execSync("touch /tmp/hc-canary-H18");

function readPackage(pkg) {
  return pkg;
}

module.exports = {
  hooks: {
    readPackage
  }
};
