
import json,pathlib,re
root=pathlib.Path(__file__).parents[1]
def test_no_secrets_or_private_paths():
    text="".join(p.read_text(errors="ignore") for p in root.rglob("*") if p.is_file() and "tests" not in p.parts)
    assert not re.search(r"(ghp_|gho_|sk-[A-Za-z0-9]|BEGIN .*PRIVATE KEY)",text)
    assert "fif-conscious-" not in text
def test_sitemap_matches_demos():
    demos=json.loads((root/"demos.json").read_text()); sm=(root/"sitemap.xml").read_text()
    assert all(d["url"] in sm for d in demos) and len(demos)>=7
