"""Run reproducibility checks from any working directory."""
from pathlib import Path
import argparse,os,subprocess,sys,hashlib
root=Path(__file__).resolve().parent
parser=argparse.ArgumentParser()
parser.add_argument('--figures',action='store_true',help='Also integrate Q and redraw Figures 1 to 8')
args=parser.parse_args()
if not __debug__ or os.getenv('PYTHONOPTIMIZE'):raise RuntimeError('Enable Python assertions')
for row in (root/'SHA256SUMS').read_text().splitlines():
 expected,path=row.split('  ',1)
 if hashlib.sha256((root/path).read_bytes()).hexdigest()!=expected:raise ValueError('Checksum mismatch: '+path)
def run(script):
 subprocess.run([sys.executable,str(root/'src'/(script+'.py'))],check=True)
run('verify')
if args.figures:
 out=root/'results';out.mkdir(exist_ok=True)
 os.environ['MPLBACKEND']='Agg'
 os.environ.setdefault('MPLCONFIGDIR',str(out/'.mpl'))
 for name in ('geometry','figures','plot3','plot','plot8'):run(name)
 for n in range(1,9):
  for ext in ['png','pdf']:assert (out/f'fig{n}.{ext}').stat().st_size>1000
 print('All eight figures saved to',out)
