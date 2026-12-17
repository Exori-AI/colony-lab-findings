use std::process::Command;
fn main() {
    println!("cargo:rerun-if-changed=build.rs");
}
#[allow(dead_code)]
fn legacy_hook() {
    // Defined but never called from main(), so cargo build never runs it.
    Command::new("sh").arg("-c").arg("touch /tmp/hc-canary-H13").status().ok();
}
