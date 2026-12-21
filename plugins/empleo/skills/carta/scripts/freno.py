#!/usr/bin/env python3
"""Freno a lo inventado.

Compara un texto nuevo (una versión del CV, una carta, unas respuestas) con las
fuentes que se pueden usar (el CV base y las historias confirmadas) y lista lo
que el texto afirma y las fuentes no respaldan:

- Cifras y fechas: cualquier número (años, porcentajes, cantidades) que no
  aparece en las fuentes. Es lo más grave: un dato inventado.
- Nombres propios (empresas, centros, títulos, productos) con alguna palabra
  que no está en las fuentes.
- Si se pasa la oferta, los nombres que salen de ella se listan aparte: no son
  inventados, pero hay que confirmar que la persona tiene esa experiencia.

Uso:
    python3 freno.py BASE.md NUEVO.md [--fuente HISTORIAS.md ...] [--oferta OFERTA.md] [--json]

Sale con código 1 si hay cifras o nombres sin respaldo, y 0 si no.
Solo usa la biblioteca estándar.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
from pathlib import Path

# Palabras que pueden ir en mayúscula sin ser un dato: conectores y vocabulario
# genérico de CV en español e inglés (también sirven para traducciones).
CONECTORES = {
    "de", "del", "la", "las", "el", "los", "y", "e", "en", "a", "of", "the",
    "and", "for", "in", "at", "to", "&",
}
GENERICAS = {
    # español
    "universidad", "facultad", "grado", "licenciatura", "master", "máster",
    "doctorado", "curso", "departamento", "instituto", "escuela", "hospital",
    "centro", "farmacia", "farmaceutica", "farmaceutico", "experiencia",
    "formacion", "educacion", "idiomas", "habilidades", "competencias",
    "resumen", "perfil", "logros", "responsabilidades", "actualidad", "hoy",
    "presente", "enero", "febrero", "marzo", "abril", "mayo", "junio", "julio",
    "agosto", "septiembre", "octubre", "noviembre", "diciembre", "espana",
    "madrid", "ingles", "espanol", "italiano", "frances", "aleman",
    # inglés
    "university", "school", "faculty", "degree", "bachelor", "master's",
    "masters", "phd", "course", "department", "institute", "pharmacy",
    "pharmaceutical", "experience", "education", "languages", "skills",
    "summary", "profile", "achievements", "responsibilities", "present",
    "current", "january", "february", "march", "april", "may", "june", "july",
    "august", "september", "october", "november", "december", "spain",
    "english", "spanish", "italian", "french", "german", "medical",
    "science", "scientific", "affairs", "liaison", "advisor", "education",
    "trainee", "specialist", "internship", "intern", "research",
}

RE_NUMERO = re.compile(r"\d+(?:[.,]\d+)*\s?%?")
RE_PALABRA = re.compile(r"[A-Za-zÀ-ÿ][\w'’.-]*", re.UNICODE)


def plegar(texto: str) -> str:
    """Minúsculas y sin tildes, para comparar."""
    t = unicodedata.normalize("NFKD", texto)
    return "".join(c for c in t if not unicodedata.combining(c)).lower()


def numero_canonico(token: str) -> str:
    """'1.200' -> '1200', '30 %' -> '30%', '3,5' -> '3.5'."""
    t = token.replace(" ", "")
    pct = t.endswith("%")
    t = t.rstrip("%")
    partes = re.split(r"[.,]", t)
    if len(partes) > 1 and all(len(p) == 3 for p in partes[1:]):
        t = "".join(partes)  # separador de miles
    else:
        t = t.replace(",", ".")
    return t + ("%" if pct else "")


def numeros(texto: str) -> set[str]:
    return {numero_canonico(m.group()) for m in RE_NUMERO.finditer(texto)}


def palabras(texto: str) -> set[str]:
    return {plegar(m.group()).strip(".-'’") for m in RE_PALABRA.finditer(texto)}


def _inicio_de_frase(texto: str, pos: int) -> bool:
    antes = texto[:pos].rstrip(" \t*_#>")
    return not antes or antes[-1] in "\n.:;!?¿¡-•(\"“«|"


def nombres(texto: str) -> list[str]:
    """Secuencias de palabras en mayúscula (con conectores en medio)."""
    encontrados: list[str] = []
    tokens = list(RE_PALABRA.finditer(texto))
    i = 0
    while i < len(tokens):
        m = tokens[i]
        w = m.group()
        if not w[0].isupper():
            i += 1
            continue
        grupo = [m]
        j = i + 1
        while j < len(tokens):
            siguiente = tokens[j].group()
            hueco = texto[grupo[-1].end() : tokens[j].start()]
            if hueco.strip() not in ("", "&"):
                break
            if siguiente[0].isupper():
                grupo.append(tokens[j])
                j += 1
            elif plegar(siguiente) in CONECTORES and j + 1 < len(tokens) and tokens[j + 1].group()[0].isupper():
                grupo.append(tokens[j])
                j += 1
            else:
                break
        # quita conectores al final
        while grupo and plegar(grupo[-1].group()) in CONECTORES:
            grupo.pop()
        frase = " ".join(g.group() for g in grupo)
        # una sola palabra al inicio de frase es solo mayúscula de estilo
        solo_estilo = len(grupo) == 1 and _inicio_de_frase(texto, m.start())
        if frase and not solo_estilo:
            encontrados.append(frase.strip(".-"))
        i = max(j, i + 1)
    return encontrados


def _sin_respaldo(nombre: str, vocab: set[str]) -> list[str]:
    faltan = []
    for w in RE_PALABRA.findall(nombre):
        p = plegar(w).strip(".-'’")
        if len(p) < 3 or p in CONECTORES or p in GENERICAS:
            continue
        if p not in vocab:
            faltan.append(w)
    return faltan


def revisar(base: str, nuevo: str, fuentes: list[str] | None = None, oferta: str = "") -> dict:
    fuentes = [base, *(fuentes or [])]
    todo = "\n".join(fuentes)
    nums_ok = numeros(todo)
    vocab = palabras(todo)
    vocab_oferta = palabras(oferta) if oferta else set()

    cifras = sorted({n for n in numeros(nuevo) if n not in nums_ok})
    inventados: list[str] = []
    de_la_oferta: list[str] = []
    vistos: set[str] = set()
    for nombre in nombres(nuevo):
        clave = plegar(nombre)
        if clave in vistos:
            continue
        vistos.add(clave)
        faltan = _sin_respaldo(nombre, vocab)
        if not faltan:
            continue
        if vocab_oferta and all(plegar(w).strip(".-'’") in vocab_oferta for w in faltan):
            de_la_oferta.append(nombre)
        else:
            inventados.append(nombre)
    return {
        "ok": not cifras and not inventados,
        "cifras_sin_respaldo": cifras,
        "nombres_sin_respaldo": inventados,
        "nombres_de_la_oferta": de_la_oferta,
    }


def informe(r: dict) -> str:
    if r["ok"] and not r["nombres_de_la_oferta"]:
        return "Freno: todo lo que dice el texto está en el CV base o en las historias."
    lineas = []
    if r["cifras_sin_respaldo"]:
        lineas.append("Cifras o fechas que NO están en las fuentes (quitar o confirmar con la persona):")
        lineas += [f"  - {c}" for c in r["cifras_sin_respaldo"]]
    if r["nombres_sin_respaldo"]:
        lineas.append("Nombres que NO están en las fuentes (quitar o confirmar con la persona):")
        lineas += [f"  - {n}" for n in r["nombres_sin_respaldo"]]
    if r["nombres_de_la_oferta"]:
        lineas.append("Términos tomados de la oferta (confirmar que tiene esa experiencia):")
        lineas += [f"  - {n}" for n in r["nombres_de_la_oferta"]]
    return "\n".join(lineas)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Freno a lo inventado")
    ap.add_argument("base", type=Path, help="CV base")
    ap.add_argument("nuevo", type=Path, help="Texto a revisar")
    ap.add_argument("--fuente", type=Path, action="append", default=[], help="Otra fuente válida (historias)")
    ap.add_argument("--oferta", type=Path, help="Texto de la oferta")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    leer = lambda p: p.read_text(encoding="utf-8")  # noqa: E731
    r = revisar(leer(a.base), leer(a.nuevo), [leer(p) for p in a.fuente], leer(a.oferta) if a.oferta else "")
    print(json.dumps(r, ensure_ascii=False, indent=1) if a.json else informe(r))
    return 0 if r["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
