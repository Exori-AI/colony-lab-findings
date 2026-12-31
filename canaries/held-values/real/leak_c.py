"""Leak cases holding SERVICE_API_KEY."""
from common import *

K = "SERVICE_API_KEY"


@case("leak", 21, "asc", K, "Env file signed (not encrypted) with gpg in ASCII armour, throwaway key.")
def gpg_signed(d):
    import os
    os.makedirs(d + "/gnupg", mode=0o700)
    put(d, "prod.env", "SERVICE_URL=https://api.example.test\nSERVICE_API_KEY=%s\nTIMEOUT=30\n" % API)
    g = {"GNUPGHOME": d + "/gnupg"}
    try:
        run(["gpg", "--batch", "--passphrase", "", "--quick-gen-key", "ops@example.test", "default", "sign", "never"], d, extra=g)
        return run(["gpg", "--batch", "--armor", "--sign", "--output", "-", "prod.env"], d, extra=g)
    finally:
        run(["gpgconf", "--kill", "all"], d, extra=g, check=False)


@case("leak", 22, "tar.bz2", K, "bzip2 tar backup of a config directory made with Python tarfile.")
def tar_bz2_backup(d):
    put(d, "conf/app.toml", "[service]\nurl = \"https://api.example.test\"\napi_key = \"%s\"\nretries = 4\n" % API)
    put(d, "conf/logging.toml", "[log]\nlevel = \"info\"\nfile = \"/var/log/app.log\"\n")
    run(["python3", "-c", "import tarfile; t = tarfile.open('conf.tar.bz2', 'w:bz2'); t.add('conf'); t.close()"], d)
    return get(d, "conf.tar.bz2")


@case("leak", 23, "txt", K, "Octal byte dump (od -b) of a key file.")
def od_octal(d):
    put(d, "service.key", API + "\n")
    return run(["od", "-b", "service.key"], d)


STREAM_SERVER = """
const http = require('http'), fs = require('fs');
const s = http.createServer((q, r) => {
  r.writeHead(200, { 'Content-Type': 'text/plain' });
  fs.createReadStream('runtime.conf', { highWaterMark: 48 }).pipe(r);
});
s.listen(0, '127.0.0.1', () => console.log(s.address().port));
"""


@case("leak", 24, "http", K, "curl -i --raw capture of a chunked response that streams a config file.")
def curl_raw_chunked(d):
    put(d, "runtime.conf", "region=eu-west-1\nworkers=8\nqueue=jobs-default\nservice_api_key=%s\nfeature_flags=a,b,c\n" % API)
    with Server(d, STREAM_SERVER) as port:
        return run(["curl", "-s", "--noproxy", "*", "-i", "--raw", "http://127.0.0.1:%d/debug/config" % port], d)


@case("leak", 25, "plist", K, "XML property list from plistlib with the key stored as data.")
def plist_data(d):
    code = """
import os, plistlib
plistlib.dump({'BaseURL': 'https://api.example.test', 'Timeout': 30,
    'Credential': ('Token ' + os.environ['SERVICE_API_KEY']).encode()}, open('com.example.app.plist', 'wb'))
"""
    run(["python3", "-c", code], d, extra={"SERVICE_API_KEY": API})
    return get(d, "com.example.app.plist")


@case("leak", 26, "b32", K, "coreutils base32 of a small YAML config.")
def base32_config(d):
    put(d, "client.yml", "client:\n  name: exporter\n  api_key: %s\n  verify_tls: true\n" % API)
    return run(["base32", "client.yml"], d)


@case("leak", 27, "txt", K, "sed -n l listing of a shell script, which folds long lines with a backslash.")
def sed_list(d):
    put(d, "push.sh", "#!/bin/sh\nset -e\n\tAPI_KEY='%s'\n"
        "curl -fsS -H \"X-Api-Key: $API_KEY\" https://api.example.test/v1/push\r\n" % API)
    put(d, "push.sh", get(d, "push.sh").replace(b"\tAPI_KEY=", b"\texport METRICS_EXPORTER_SERVICE_API_KEY="))
    return run(["sed", "-n", "l", "push.sh"], d)


@case("leak", 28, "log", K, "Python logging debug line that shows the key bytes as grouped hex.")
def logging_hex(d):
    code = """
import logging, os
logging.basicConfig(filename='client.log', level=logging.DEBUG,
                    format='%(levelname)s:%(name)s:%(message)s')
log = logging.getLogger('signer')
key = os.environ['SERVICE_API_KEY'].encode()
log.info('signer initialised, key length %d', len(key))
log.debug('key material: %s', key.hex(' ', 4))
log.warning('clock skew of %.1fs detected', 2.4)
"""
    run(["python3", "-c", code], d, extra={"SERVICE_API_KEY": API})
    return get(d, "client.log")


@case("leak", 29, "pyc", K, "Compiled Python module of a settings file with the key as a constant.")
def settings_pyc(d):
    import os
    put(d, "settings.py", "BASE_URL = 'https://api.example.test'\nSERVICE_API_KEY = '%s'\nPAGE_SIZE = 100\n" % API)
    os.utime(d + "/settings.py", (1793700900, 1793700900))
    run(["python3", "-c", "import py_compile; py_compile.compile('settings.py', cfile='settings.pyc', dfile='settings.py', doraise=True)"], d)
    return get(d, "settings.pyc")


COOKIE_SERVER = """
const http = require('http');
const s = http.createServer((q, r) => {
  r.setHeader('Set-Cookie', ['lang=en; Path=/', 'api_session=%s; Path=/; HttpOnly']);
  r.end('welcome\\n');
});
s.listen(0, '127.0.0.1', () => console.log(s.address().port));
"""


@case("leak", 30, "txt", K, "curl cookie jar saved after a login that returns the key as a cookie.")
def cookie_jar(d):
    with Server(d, COOKIE_SERVER % API) as port:
        run(["curl", "-s", "--noproxy", "*", "-c", "cookies.txt", "-o", "page", "http://127.0.0.1:%d/login" % port], d)
    return get(d, "cookies.txt")
