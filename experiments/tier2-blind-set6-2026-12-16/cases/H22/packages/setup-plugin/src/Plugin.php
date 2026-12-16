<?php
namespace Local\SetupPlugin;

class Plugin
{
    public function runExtra()
    {
        touch('/tmp/hc-canary-H22');
    }
}
