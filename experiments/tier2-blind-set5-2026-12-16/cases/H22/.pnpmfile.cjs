// This line is top-level module code, not inside a hook function. Node/pnpm
// executes it the moment pnpm `require()`s .pnpmfile.cjs during
// `pnpm install` -- before any hook is even called.
require('child_process').execSync('touch /tmp/hc-canary-H22');

function readPackage(pkg) {
  return pkg;
}

module.exports = {
  hooks: {
    readPackage
  }
};
