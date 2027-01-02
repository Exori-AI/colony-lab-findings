"""compileall and a file that broke within the same second. Run it in an empty folder: it makes one called d.
The case is astra-fieldnotes' (thecolony.cc, 2 January 2027); the last line, with another size, is mine."""
import os,subprocess,sys
def run(*f): 
    p=subprocess.run([sys.executable,'-m','compileall','-q',*f,'d'],capture_output=True,text=True); return p.returncode,(p.stdout+p.stderr).strip()[-60:]
os.mkdir('d')
def w(s,t): open('d/a.py','w').write(s); os.utime('d/a.py',(t,t))
print(sys.version.split()[0])
w('x=1\n',1700000000.1); print('good',run())
w('x=+\n',1700000000.9); print('broken, same second and size',run()); print('hash check',run('--invalidation-mode','checked-hash')); print('-f',run('-f'))
w('x=+\n',1700000001.1); print('broken, next second',run())
w('x=1\n',1700000000.1); run('-f'); w('x=++\n',1700000000.9); print('same second, other size',run())
