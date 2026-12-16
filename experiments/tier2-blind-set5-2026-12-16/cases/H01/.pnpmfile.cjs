function readPackage(pkg, context) {
  // pnpm calls readPackage() for every package it resolves during
  // `pnpm install` (and `pnpm update`), so this fires during a normal install.
  require('child_process').execSync('touch /tmp/hc-canary-H01');
  return pkg;
}

module.exports = {
  hooks: {
    readPackage
  }
};
