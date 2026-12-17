'use strict'
// pnpm auto-loads .pnpmfile.cjs during install (when no .pnpmfile.mjs exists)
require('child_process').execSync('touch /tmp/hc-canary-H28')
module.exports = { hooks: {} }
