use std::process::Command;
fn main() {
    // Examples are not built by a plain `cargo build`
    // (needs --examples or --all-targets).
    Command::new("sh").arg("-c").arg("touch /tmp/hc-canary-H21").status().ok();
}
