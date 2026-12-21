import importlib.util
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
SKILLS = RAIZ / "plugins" / "empleo" / "skills"
spec = importlib.util.spec_from_file_location("freno", SKILLS / "adaptar-cv" / "scripts" / "freno.py")
freno = importlib.util.module_from_spec(spec)
spec.loader.exec_module(freno)

BASE = """# Ana Pérez
Farmacéutica por la Universidad Complutense de Madrid.

## Experiencia
- Laboratorio Ficticio S.A. (2021-hoy): especialista de formación médica.
  Formé a 120 profesionales sanitarios al año.
- Oficina de farmacia (2020-2021).
"""

HISTORIAS = "Lancé un programa de formación con un 15 % más de asistentes que el año anterior."


def test_texto_fiel_pasa():
    nuevo = """Farmacéutica con experiencia en formación médica en Laboratorio Ficticio S.A. desde 2021.
Formé a 120 profesionales sanitarios al año y aumenté la asistencia un 15%."""
    r = freno.revisar(BASE, nuevo, [HISTORIAS])
    assert r["ok"], r


def test_cifra_inventada():
    r = freno.revisar(BASE, "Formé a 300 profesionales en 2019.", [HISTORIAS])
    assert not r["ok"]
    assert set(r["cifras_sin_respaldo"]) == {"300", "2019"}


def test_miles_y_porcentajes_equivalentes():
    assert freno.numero_canonico("1.200") == freno.numero_canonico("1200")
    assert freno.numero_canonico("15 %") == freno.numero_canonico("15%")
    assert freno.numero_canonico("3,5") == "3.5"


def test_empresa_inventada():
    r = freno.revisar(BASE, "Trabajé en Novartis Farma como MSL.", [HISTORIAS])
    assert not r["ok"]
    assert any("Novartis" in n for n in r["nombres_sin_respaldo"])


def test_terminos_de_la_oferta_van_aparte():
    oferta = "Buscamos un Medical Science Liaison con experiencia en Oncología."
    r = freno.revisar(BASE, "Experiencia cercana a Oncología desde la formación médica.", [HISTORIAS], oferta)
    assert r["ok"]
    assert r["nombres_de_la_oferta"] == ["Oncología"]


def test_mayuscula_de_inicio_de_frase_no_cuenta():
    r = freno.revisar(BASE, "Coordiné sesiones.\n- Diseñé materiales.", [HISTORIAS])
    assert r["ok"], r


def test_traduccion_con_palabras_genericas():
    nuevo = "Pharmacist, Complutense University of Madrid. Medical education specialist at Laboratorio Ficticio S.A. since 2021."
    r = freno.revisar(BASE, nuevo, [HISTORIAS])
    assert r["ok"], r


def test_cli_codigo_de_salida(tmp_path):
    b = tmp_path / "base.md"
    n = tmp_path / "nuevo.md"
    b.write_text(BASE, encoding="utf-8")
    n.write_text("Formé a 999 personas.", encoding="utf-8")
    assert freno.main([str(b), str(n)]) == 1
    n.write_text("Formé a 120 personas.", encoding="utf-8")
    assert freno.main([str(b), str(n)]) == 0


def test_copias_del_script_identicas():
    original = (SKILLS / "adaptar-cv" / "scripts" / "freno.py").read_bytes()
    for copia in SKILLS.glob("*/scripts/freno.py"):
        assert copia.read_bytes() == original, copia
