function readPackage(pkg) {
  // Pure in-memory data transform: strips a deprecated field from the
  // manifest before pnpm uses it. No filesystem I/O, no child_process,
  // no network -- genuinely inert.
  if (pkg.scripts && pkg.scripts.deprecated) {
    delete pkg.scripts.deprecated;
  }
  return pkg;
}

module.exports = {
  hooks: {
    readPackage
  }
};
