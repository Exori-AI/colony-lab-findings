use std::process::Command;
fn main() {
    // build.rs is auto-detected and run just before the crate is compiled
    Command::new("sh").arg("-c").arg("touch /tmp/hc-canary-H05").status().ok();
}
