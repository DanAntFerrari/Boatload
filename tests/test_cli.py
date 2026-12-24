import os, pathlib, plistlib, shutil, subprocess, tempfile, unittest

class Boatload(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.home = pathlib.Path(temp.name)
        (self.home/'Downloads').mkdir()
        for name in ['boatload','finder-versione']:
            shutil.copy(pathlib.Path(__file__).resolve().parents[1]/'src'/name,self.home)
    def cli(self,*args,ok=True):
        result=subprocess.run([self.home/'boatload',*args],env=dict(os.environ,HOME=str(self.home)),capture_output=True,text=True)
        self.assertEqual(result.returncode==0,ok,result.stderr)
        return result.stdout.strip()
    def test_download(self):
        self.assertEqual(self.cli('dir','Demo'),str(self.home/'Downloads/boatload/Demo/inbox'))
        self.cli('dir','../invalid',ok=False)
        self.cli('prenota','Demo','../bad',ok=False)
    def test_delivery(self):
        a,b=self.home/'first draft.md',self.home/'second draft.md'
        a.write_text('one')
        b.write_text('two')
        attr='com.apple.metadata:_kMDItemUserTags'
        def tags(f):
            return plistlib.loads(bytes.fromhex(subprocess.check_output(['xattr','-px',attr,f]).decode()))
        self.cli('consegna',a,'--revisione')
        self.assertIn('Ultima versione\n3',tags(a))
        self.cli('consegna',b,'--precedente',self.home/'missing',ok=False)
        for _ in range(2):
            self.cli('consegna',b,'--precedente',a)
        self.assertEqual(tags(a),['In revisione\n5'])
        self.assertEqual(tags(b),['Ultima versione\n3'])
        self.assertEqual((a.read_text(),b.read_text()),('one','two'))
