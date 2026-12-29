"""Instalador por usuário. Não altera o Python do sistema e não copia credenciais."""
import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SCRIPTS = ROOT / 'plugins/video2pdf/skills/video2pdf/scripts'

def main():
    if sys.platform != 'win32' or sys.version_info[:2] != (3, 12):
        sys.exit('Use Python 3.12 para Windows de 64 bits.')
    # O desktop inclui o CLI em uma pasta cujo nome muda com as atualizações.
    codex = shutil.which('codex.exe')
    if not codex:
        candidates = list((Path(os.environ['LOCALAPPDATA'])/'OpenAI/Codex/bin').glob('*/codex.exe'))
        if not candidates:
            sys.exit('Instale o Codex para Windows e entre com sua conta ChatGPT.')
        codex = str(max(candidates, key=lambda f: f.stat().st_mtime))
    def run(*cmd):
        subprocess.run(cmd, check=True, cwd=ROOT)
    run(codex, 'login', 'status')
    packages = Path(os.environ['LOCALAPPDATA']) / 'Video2PDF/py312-v1'
    # Arquivos grandes ficam fora do Git e da cópia do plugin mantida pelo Codex.
    if not (packages/'.ready').exists():
        if not (packages/'faster_whisper/__init__.py').exists():
            run(sys.executable, '-m', 'pip', 'install', '--only-binary=:all:', '--upgrade',
                '--target', str(packages), '-r', str(SCRIPTS/'requirements.txt'))
        run(sys.executable, '-X', 'utf8', str(SCRIPTS/'guia.py'), 'verificar')
        (packages/'.ready').touch()
    else:
        run(sys.executable, '-X', 'utf8', str(SCRIPTS/'guia.py'), 'verificar')
    # Só registra a origem local. Não publica o plugin em um catálogo público.
    listing = subprocess.check_output([codex,'plugin','marketplace','list'],text=True)
    if 'video2pdf-windows' not in listing:
        run(codex,'plugin','marketplace','add',str(ROOT))
    elif str(ROOT).casefold() not in listing.casefold():
        sys.exit('Já existe outra origem video2pdf-windows. Confira codex plugin marketplace list.')
    run(codex,'plugin','add','video2pdf@video2pdf-windows')

if __name__ == '__main__':
    main()
