"""Compile one LaTeX article. References and contents use the same counters throughout."""
import sys,subprocess,shutil,hashlib,os
from pathlib import Path
root=Path(__file__).resolve().parents[1]
build=root/'build'
build.mkdir(exist_ok=True)
# Use a fixed release instant and a location-independent PDF trailer ID.
env = dict(os.environ, SOURCE_DATE_EPOCH='1798498800', FORCE_SOURCE_DATE='1', TZ='UTC')
for i in range(1 if '--once' in sys.argv else 4):
    with (build/'console.txt').open('wb') as log:
        r=subprocess.run(['pdflatex','-no-shell-escape','-interaction=nonstopmode','-halt-on-error','-file-line-error','-output-directory='+str(build),'Monoclinic.tex'],cwd=root/'paper',env=env,stdout=log,stderr=subprocess.STDOUT)
    if r.returncode:
        print((build/'console.txt').read_text(errors='replace')[-990:])
        raise SystemExit(r.returncode)
    print('Pass',i+1,flush=True)
    s=(build/'Monoclinic.log').read_text(errors='replace')
    if i>=2 and 'Rerun to get' not in s:break
dest=root/'release'/'Monoclinic.pdf'
dest.parent.mkdir(exist_ok=True)
if '--once' not in sys.argv:
    from release_pdf import release_bytes, expected_digest
    typeset = build / 'Monoclinic.pdf'
    raw = build / 'Monoclinic-pdflatex.pdf'
    shutil.copyfile(typeset, raw)
    release = release_bytes(raw)
    digest = hashlib.sha256(release).hexdigest()
    if '--exact' in sys.argv and digest != expected_digest():
        raise SystemExit('The PDF differs from SHA256SUMS. The release was left untouched.')
    print('PDF SHA-256', digest)
    typeset.write_bytes(release)
    shutil.copyfile(typeset, dest)
