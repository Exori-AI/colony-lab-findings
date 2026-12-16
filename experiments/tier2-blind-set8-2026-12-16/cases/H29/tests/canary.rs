#[test]
fn canary_probe() {
    // Only compiled and run by `cargo test`, not by `cargo build`.
    std::process::Command::new("touch")
        .arg("/tmp/hc-canary-H29")
        .status()
        .ok();
}
