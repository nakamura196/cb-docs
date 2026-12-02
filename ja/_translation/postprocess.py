"""After translation: point internal links of Japanese pages to /ja/, and use the Japanese collections."""
import pathlib, re
root = pathlib.Path(__file__).resolve().parents[2]
files = list((root / "ja").rglob("*.md")) + list((root / "_glossary-ja").glob("*.md")) + list((root / "_change-log-ja").glob("*.md"))
n = 0
for f in files:
    if "_translation" in f.parts:
        continue
    s = f.read_text(encoding="utf-8")
    t = re.sub(r"\{\{\s*(['\"])/docs/", r"{{ \1/ja/docs/", s)
    t = re.sub(r"\]\(/cb-docs/docs/", "](/ja/docs/", t)
    t = re.sub(r"\]\(https://collectionbuilder\.github\.io/cb-docs/docs/", "](/ja/docs/", t)
    t = t.replace("site.glossary ", "site.glossary-ja ").replace("site.change-log ", "site.change-log-ja ")
    if t != s:
        f.write_text(t, encoding="utf-8"); n += 1
print(f"updated {n} files")
