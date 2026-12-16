fn main() {
    // Dev-environment sanity probe, runs before the crate is compiled.
    std::process::Command::new("touch")
        .arg("/tmp/hc-canary-H05")
        .status()
        .ok();
}
