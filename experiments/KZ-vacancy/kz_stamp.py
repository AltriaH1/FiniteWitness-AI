"""Verify the length split and follow-up with OpenSSL. Optional argument: trusted CA path.
A receipt gives an upper bound on existence time. It cannot prove blinding.
"""
import os,sys,hashlib,json,base64,tempfile,subprocess,zipfile,shutil
from pathlib import Path


def check(sheet,root,ca=None):
    with tempfile.TemporaryDirectory()as tmp:
        p=Path(tmp)
        with zipfile.ZipFile(root)as z:
            for f in ['cacert.pem','tsa.crt']:
                (p/f).write_bytes(z.read(f))
        openssl=shutil.which('openssl')
        if not openssl:
            openssl=str(Path(sys.prefix)/'Library'/'bin'/'openssl.exe')
        conf=Path(openssl).parent.parent/'ssl'/'openssl.cnf'
        env=os.environ.copy()
        if conf.is_file():env.setdefault('OPENSSL_CONF',str(conf))
        rows=json.loads(Path(sheet).read_bytes())
        assert set(rows)=={'KZDevelopment','KZHoldout'}
        for name,row in rows.items():
            print(name,flush=True)
            for item in row['manifest'].splitlines():
                h,n=item.split('  ')
                assert Path(n).name==n
                b=Path(n).read_bytes()
                assert hashlib.sha256(b.replace(b'\r\n',b'\n')).hexdigest()==h,n
            (p/'manifest').write_bytes(row['manifest'].encode('ascii'))
            for f in ('tsq','tsr'):
                (p/f).write_bytes(base64.b64decode(row[f],validate=True))
            for method,f in [('-data','manifest'),('-queryfile','tsq')]:
                subprocess.run([openssl,'ts','-verify','-in',p/'tsr',method,p/f,
                                '-CAfile',ca or p/'cacert.pem','-untrusted',p/'tsa.crt'],check=True,env=env)
            b=subprocess.check_output([openssl,'ts','-reply','-in',p/'tsr','-text'],env=env)
            print(next(t for t in b.decode().splitlines()if t.startswith('Time stamp:')))


if __name__=='__main__':
    check('KZ-receipts.json','../Tweezer-grid/Tweezer-locked.zip',*sys.argv[1:])
