import json
import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
PLUGIN = RAIZ / "plugins" / "empleo"
HERRAMIENTAS = {
    "empleo_buscar_ofertas", "empleo_dossier", "empleo_historias",
    "empleo_guardar_documento", "empleo_actualizar_candidatura", "empleo_guardar_historia",
    "empleo_guardar_feedback",
}


def test_marketplace_y_plugin_coinciden():
    m = json.loads((RAIZ / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8"))
    p = json.loads((PLUGIN / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
    assert m["plugins"][0]["name"] == p["name"] == "empleo"
    assert "version" not in p and "version" not in m["plugins"][0]  # las actualizaciones siguen a los commits


def test_conector_remoto_https():
    mcp = json.loads((PLUGIN / ".mcp.json").read_text(encoding="utf-8"))
    srv = mcp["mcpServers"]["mi-dia"]
    assert srv["type"] == "http" and srv["url"].startswith("https://")


def test_skills_con_frontmatter_valido():
    skills = sorted((PLUGIN / "skills").iterdir())
    assert len(skills) == 6
    for d in skills:
        texto = (d / "SKILL.md").read_text(encoding="utf-8")
        fm = re.match(r"---\nname: (.+)\ndescription: (.+)\n---\n", texto)
        assert fm, d
        assert fm.group(1) == d.name
        assert re.fullmatch(r"[a-z0-9-]{1,64}", d.name)
        assert len(fm.group(2)) <= 1024
        assert len(texto.splitlines()) < 500
        for ref in re.findall(r"`((?:references|scripts)/[\w.-]+)", texto):
            assert (d / ref).exists(), f"{d.name}: falta {ref}"
        for h in re.findall(r"`(empleo_\w+)`", texto):
            assert h in HERRAMIENTAS, f"{d.name}: herramienta desconocida {h}"


def test_todas_las_skills_recogen_feedback():
    for d in (PLUGIN / "skills").iterdir():
        texto = (d / "SKILL.md").read_text(encoding="utf-8")
        assert "empleo_guardar_feedback" in texto, d.name
        assert "preferencias" in texto, d.name
