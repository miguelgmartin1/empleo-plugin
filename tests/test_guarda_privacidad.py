import importlib.util
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("guarda", RAIZ / "scripts" / "guarda_privacidad.py")
guarda = importlib.util.module_from_spec(spec)
spec.loader.exec_module(guarda)

LISTA = """# términos ficticios
Lucía Ferrándiz
lucia.ferrandiz@ejemplo.com
Laboratorios Quimera
Coordiné la formación anual de ciento veinte profesionales sanitarios en la región
"""


def repo(tmp_path, texto, nombre="skills/x/SKILL.md"):
    f = tmp_path / nombre
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(texto, encoding="utf-8")
    return tmp_path


def test_limpio(tmp_path):
    assert guarda.revisar(repo(tmp_path, "Adapta el CV a la oferta sin inventar.\n"), LISTA) == []


def test_nombre_sin_tildes_ni_mayusculas(tmp_path):
    h = guarda.revisar(repo(tmp_path, "Ejemplo:\nlucia ferrandiz prefiere cartas cortas\n"), LISTA)
    assert h == ["skills/x/SKILL.md:2"]


def test_correo_y_empresa(tmp_path):
    r = repo(tmp_path, "escribe a Lucia.Ferrandiz@ejemplo.com\ntrabajó en LABORATORIOS QUIMERA\n")
    assert len(guarda.revisar(r, LISTA)) == 2


def test_palabra_suelta_no_basta(tmp_path):
    # «Laboratorios» solo, o «Lucía» sola, no son el término completo
    assert guarda.revisar(repo(tmp_path, "Laboratorios y Lucía.\n"), LISTA) == []


def test_frase_del_cv(tmp_path):
    h = guarda.revisar(repo(tmp_path, "Ejemplo: formación anual de ciento veinte profesionales sanitarios.\n"), LISTA)
    assert h


def test_frase_partida_entre_lineas(tmp_path):
    h = guarda.revisar(repo(tmp_path, "la formación anual de ciento\nveinte profesionales sanitarios\n"), LISTA)
    assert h


def test_sin_lista_falla(monkeypatch, capsys):
    monkeypatch.delenv("PRIVADO", raising=False)
    assert guarda.main([]) == 1


def test_no_imprime_el_termino(tmp_path, monkeypatch, capsys):
    monkeypatch.setenv("PRIVADO", LISTA)
    repo(tmp_path, "Lucía Ferrándiz\n")
    assert guarda.main(["--raiz", str(tmp_path)]) == 1
    salida = capsys.readouterr().out.lower()
    assert "ferr" not in salida and "lucia" not in salida
