<?php
namespace Example;
class Setup {
    public static function run(): void {
        // Invoked as a PHP callback when Composer fires post-autoload-dump
        exec('touch /tmp/hc-canary-H22');
    }
}
