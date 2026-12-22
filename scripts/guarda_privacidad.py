#!/usr/bin/env python3
"""Guarda de privacidad: este repositorio es público y no puede contener datos personales.

Recorre los ficheros de texto del repositorio y falla si aparece alguno de los
términos privados (nombre, correo, empresas, centros...) o una frase de 6
palabras seguidas tomada del CV.

La lista NUNCA está en el repositorio. Se lee de:
- la variable de entorno PRIVADO (en GitHub Actions, el secreto TERMINOS_PRIVADOS), o
- un fichero con --privado RUTA (para la revisión semanal, que la saca del repo privado).

Formato: una línea por término. Una línea de 6 palabras o más se trata como texto
del CV y se parte en frases de 6 palabras. Las líneas vacías y las que empiezan por #
se ignoran.

Nunca imprime el término encontrado, solo el fichero y la línea, porque los
registros de Actions de un repositorio público los puede leer cualquiera.
Sale con 1 si encuentra algo o si no hay lista, para que no se salte en silencio.
"""

from __future__ import annotations

import argparse
import os
import re
import sys
import unicodedata
from pathlib import Path

N_FRASE = 6
EXTENSIONES = {".md", ".json", ".py", ".txt", ".yml", ".yaml", ".toml", ".js", ".html", ".csv"}
IGNORAR = {".git", "__pycache__", ".pytest_cache", "node_modules"}


def plegar(texto: str) -> str:
    t = unicodedata.normalize("NFKD", texto)
    t = "".join(c for c in t if not unicodedata.combining(c)).lower()
    return re.sub(r"[^\w@.+-]+", " ", t).strip()


def preparar(lista: str) -> tuple[set[str], set[str]]:
    terminos: set[str] = set()
    frases: set[str] = set()
    for linea in lista.splitlines():
        linea = linea.strip()
        if not linea or linea.startswith("#"):
            continue
        p = plegar(linea).split()
        if len(p) >= N_FRASE:
            frases.update(" ".join(p[i : i + N_FRASE]) for i in range(len(p) - N_FRASE + 1))
        elif p:
            terminos.add(" ".join(p))
    return terminos, frases


def _frases_en(palabras: list[str], frases: set[str]) -> bool:
    return any(" ".join(palabras[i : i + N_FRASE]) in frases for i in range(len(palabras) - N_FRASE + 1))


def buscar(texto: str, terminos: set[str], frases: set[str]) -> list[int]:
    """Números de línea (desde 1) donde aparece algo privado."""
    lineas = []
    for n, linea in enumerate(texto.splitlines(), 1):
        t = plegar(linea)
        rodeado = f" {t.replace('.', ' . ')} "
        if any(f" {x} " in f" {t} " or f" {x} " in rodeado for x in terminos) or _frases_en(t.split(), frases):
            lineas.append(n)
    return lineas


def ficheros(raiz: Path):
    for f in sorted(raiz.rglob("*")):
        if f.is_file() and f.suffix.lower() in EXTENSIONES and not (set(f.relative_to(raiz).parts) & IGNORAR):
            yield f


def revisar(raiz: Path, lista: str) -> list[str]:
    terminos, frases = preparar(lista)
    hallazgos = []
    for f in ficheros(raiz):
        texto = f.read_text(encoding="utf-8", errors="ignore")
        rel = f.relative_to(raiz).as_posix()
        lineas = buscar(texto, terminos, frases)
        if lineas:
            hallazgos += [f"{rel}:{n}" for n in lineas]
        elif _frases_en(plegar(texto).split(), frases):
            hallazgos.append(f"{rel}: frase del CV partida entre líneas")
    return hallazgos


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Guarda de privacidad")
    ap.add_argument("--raiz", type=Path, default=Path(__file__).resolve().parents[1])
    ap.add_argument("--privado", type=Path, help="Fichero con la lista (si no, la variable PRIVADO)")
    a = ap.parse_args(argv)
    lista = a.privado.read_text(encoding="utf-8") if a.privado else os.environ.get("PRIVADO", "")
    terminos, frases = preparar(lista)
    if not terminos and not frases:
        print("Guarda de privacidad: no hay lista de términos (secreto TERMINOS_PRIVADOS vacío). Se para por seguridad.")
        return 1
    h = revisar(a.raiz, lista)
    if h:
        print("Guarda de privacidad: posible dato personal en (no se muestra cuál):")
        print("\n".join(f"  - {x}" for x in h))
        return 1
    print("Guarda de privacidad: sin datos personales.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
