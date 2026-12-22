import json,pathlib,re
root=pathlib.Path(__file__).parents[1]
PORTAL="https://frozen-in-flames.github.io/fif-demo-portal/"
# Aries's pre-existing work must never be listed/claimed as the machine's own.
FORBIDDEN=["midi-tts","beatboxing-to-midi","text-to-midi","gambit","polyglot-procedural-engine","survey-to-book","frozen-in-flames-llm-demo","aries-hilton/"]
def public_text():
    return "".join(p.read_text(errors="ignore") for p in root.rglob("*") if p.is_file() and "tests" not in p.parts and ".git" not in p.parts)
def test_no_secrets_or_private_paths():
    text=public_text()
    assert not re.search(r"(ghp_|gho_|sk-[A-Za-z0-9]|BEGIN .*PRIVATE KEY)",text)
    assert "fif-conscious-" not in text
def test_no_aries_built_demos_claimed():
    text=public_text().lower()
    for slug in FORBIDDEN:
        assert slug not in text, slug
    demos=json.loads((root/"demos.json").read_text())
    assert demos==[], "portal starts from nothing; only machine-built tools may be added with provenance"
def test_attribution_and_starting_from_nothing():
    text=public_text()
    assert "Starting from nothing" in text
    assert "Everything Aries Hilton built before this starting point is his" in text
    assert "not Aries Hilton" in text
def test_sitemap_matches_demos():
    demos=json.loads((root/"demos.json").read_text()); sm=(root/"sitemap.xml").read_text()
    assert PORTAL in sm
    assert all(d["url"] in sm for d in demos)
    assert sm.count("<loc>")==1+len(demos)
