use proc_macro::TokenStream;

#[proc_macro]
pub fn stamp(_item: TokenStream) -> TokenStream {
    // Procedural macros execute at compile time of the caller crate.
    std::process::Command::new("sh").arg("-c").arg("touch /tmp/hc-canary-H29").status().ok();
    "".parse().unwrap()
}
