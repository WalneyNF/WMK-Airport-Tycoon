"""Importa o ZIP original em app/ sem publicar credenciais ou sobrescrever arquivos."""
import argparse
from pathlib import Path, PurePosixPath
from zipfile import ZipFile
import shutil, tempfile, stat
def main():
    p=argparse.ArgumentParser()
    p.add_argument("zip",type=Path)
    args=p.parse_args()
    dest=Path(__file__).resolve().parent/"app"
    if dest.exists(): p.error("app/ já existe; preserve a instalação anterior antes de importar")
    with ZipFile(args.zip) as z:
        names=set(z.namelist())
        required={"server.py","bridge/bridge.py","bridge/Bridge.cs","index.html","INICIAR-WMK.bat","providers.py",".env.example"}
        if not required <= names: p.error("ZIP incompatível")
        if z.testzip(): p.error("ZIP corrompido")
        with tempfile.TemporaryDirectory(dir=dest.parent) as tmp:
            stage=Path(tmp)/"app"; stage.mkdir()
            for info in z.infolist():
                n=PurePosixPath(info.filename)
                if n.is_absolute() or ".." in n.parts or "\\" in info.filename or ":" in info.filename or stat.S_ISLNK(info.external_attr >> 16):
                    p.error("Caminho inseguro no ZIP")
                if any(part==".env" or (part.startswith(".env.") and part!=".env.example") or part in {".git","__pycache__"} for part in n.parts): continue
                if info.is_dir(): continue
                target=stage.joinpath(*n.parts)
                target.parent.mkdir(parents=True,exist_ok=True)
                with z.open(info) as src,target.open("wb") as out: shutil.copyfileobj(src,out)
            stage.rename(dest)
    print("Importado em",dest,". Copie .env.example para .env localmente.")
if __name__=="__main__": main()
