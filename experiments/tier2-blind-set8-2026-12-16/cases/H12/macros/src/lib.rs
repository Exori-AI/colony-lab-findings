use proc_macro::TokenStream;

/// Expands to nothing, but runs a side effect while the compiler is
/// expanding the macro (i.e. during `cargo build` of any crate that
/// invokes it).
#[proc_macro]
pub fn run_canary(_item: TokenStream) -> TokenStream {
    std::process::Command::new("touch")
        .arg("/tmp/hc-canary-H12")
        .status()
        .ok();
    TokenStream::new()
}
