"""Aplica a marca ARENAFIO ao código do RustDesk antes da build.

Roda na build, não fica gravado no código: a branch `arenafio` segue o RustDesk sem conflito ao
sincronizar. Servidor e chave vêm das variáveis RENDEZVOUS_SERVER e RS_PUB_KEY (secrets do repo).
Os créditos e a licença do RustDesk (AGPL-3.0) ficam como estão.
"""

import os
import shutil
import sys
from pathlib import Path

NOME = "ARENAFIO-Suporte"
DESCRICAO = "ARENAFIO Suporte remoto"
RAIZ = Path(__file__).resolve().parent.parent
ICONES = RAIZ / "arenafio" / "icones"


def trocar(caminho: str, antigo: str, novo: str) -> None:
    arquivo = RAIZ / caminho
    texto = arquivo.read_text(encoding="utf-8")
    if texto.count(antigo) != 1:
        sys.exit(f"{caminho}: esperava 1 ocorrência de {antigo!r}, achei {texto.count(antigo)}")
    arquivo.write_text(texto.replace(antigo, novo), encoding="utf-8")


def main() -> None:
    servidor = os.environ.get("RENDEZVOUS_SERVER", "").strip()
    chave = os.environ.get("RS_PUB_KEY", "").strip()
    if not servidor or not chave:
        sys.exit("RENDEZVOUS_SERVER e RS_PUB_KEY são obrigatórios")

    config = "libs/hbb_common/src/config.rs"
    trocar(config, 'RwLock::new("RustDesk".to_owned())', f'RwLock::new("{NOME}".to_owned())')
    trocar(config, '&["rs-ny.rustdesk.com"]', f'&["{servidor}"]')
    trocar(
        config,
        'RS_PUB_KEY: &str = "OeVuKk5nlHiXp+APNn0Y3pC1Iwpwn44JGqrQCsWqmBw="',
        f'RS_PUB_KEY: &str = "{chave}"',
    )

    trocar("Cargo.toml", 'ProductName = "RustDesk"', f'ProductName = "{NOME}"')
    trocar(
        "Cargo.toml",
        'FileDescription = "RustDesk Remote Desktop"',
        f'FileDescription = "{DESCRICAO}"',
    )
    rc = "flutter/windows/runner/Runner.rc"
    trocar(rc, '"FileDescription", "RustDesk Remote Desktop"', f'"FileDescription", "{DESCRICAO}"')
    trocar(rc, '"ProductName", "RustDesk"', f'"ProductName", "{NOME}"')

    for origem, destinos in {
        "icon.ico": ["res/icon.ico", "flutter/windows/runner/resources/app_icon.ico"],
        "tray-icon.ico": ["res/tray-icon.ico"],
        "icon.png": ["res/icon.png"],
        "icon.svg": ["flutter/assets/icon.svg"],
    }.items():
        for destino in destinos:
            shutil.copyfile(ICONES / origem, RAIZ / destino)
    print(f"Marca aplicada: {NOME}, servidor {servidor}")


if __name__ == "__main__":
    main()
