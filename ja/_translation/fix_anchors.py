"""After translation and a local build: repair links to headings in the Japanese pages.

Headings are translated, so their automatic ids change and links such as
#strongly-suggested-fields break. For every such link whose target heading exists
in the English page, give the Japanese heading at the same position the English id.

Usage: zsh build.local.zsh && python3 ja/_translation/fix_anchors.py   (reads _site; safe to run again)
"""
import pathlib
import re
from urllib.parse import unquote, urljoin, urlsplit

root = pathlib.Path(__file__).resolve().parents[2]
site = root / "_site"

# Links that are already broken in the English original: (file, old, new)
BROKEN_UPSTREAM = [
    ("ja/docs/add-more/timelinejs.md", "(#step-2-curating-your-timeline)", "(#step-2-curating-your-timelinejs-feature)"),
    ("ja/docs/metadata/object-paths.md", "#example-paths-for-external-or-self-hosted-objects", "#example-paths-for-self-hosted-objects"),
    ("ja/docs/objects/csv-objects.md", "#object-detail-fields-strongly-suggested", "#object-location-fields"),
    ("ja/docs/objects/derivatives.md", "#object-deployment", "#object-hosting"),
    ("ja/docs/objects/derivatives.md", "(#create-small-and-thumb-derivatives)", "(#thumb-and-small-derivative-specifications)"),
    ("ja/docs/walkthroughs/derivatives-walkthrough.md", "/derivatives/#create-small-and-thumb-derivatives", "/derivatives/#generate-derivatives-rake-task"),
    ("ja/docs/pages/interpretive.md", "/pages/features/#jumbotron", "/pages/features/"),
    ("ja/docs/software/ruby_mac.md", "(#homebrew)", "(#install-homebrew)"),
    ("ja/docs/advanced/gitlab.md", "'/cb-docs/docs/", "'/ja/docs/"),
    ("ja/docs/deploy/build.md", "'/cb-docs/docs/", "'/ja/docs/"),
    ("ja/docs/add-more/google-search.md", "'/cb-docs/docs/", "'/ja/docs/"),
    ("ja/docs/theme/locations.md", "'/customization/", "'/ja/docs/customization/"),
    ("ja/docs/theme/subjects.md", "'/customization/", "'/ja/docs/customization/"),
    ("ja/docs/metadata/index.md", "(/cb-docs/images/", "(/assets/images/"),
    ("_change-log-ja/compound.md", "compound-objects.html", "compound-objects/"),
    # the glossary uses file names as ids, see ja/docs/glossary.md
    ("ja/docs/software/github.md", "/glossary/#github-organizations", "/glossary/#github-orgs"),
    ("ja/docs/config/index.md", "/glossary/#yaml", "/glossary/#yml"),
    ("ja/docs/pages/basics.md", "/glossary/#yaml", "/glossary/#yml"),
    ("ja/docs/walkthroughs/csv-walkthrough.md", "/software/git/#install-github-desktop", "/software/git/#using-git-and-guis"),
    # the English headings end in "video version", so these two ids do not exist there either
    ("ja/docs/walkthroughs/csv-walkthrough.md", "## 7. アップロード用のメタデータを準備する", "{: id=\"7-prepare-your-metadata-for-upload\" }"),
    ("ja/docs/walkthroughs/csv-walkthrough.md", "## 9. VS Code を使って変更をコミットする", "{: id=\"9-commit-your-changes-using-visual-studio-code\" }"),
]
for name, old, new in BROKEN_UPSTREAM:
    f = root / name
    s = f.read_text(encoding="utf-8")
    if new.startswith("{:"):  # an id for the heading line that starts with `old`
        s = re.sub(rf"^({re.escape(old)}[^\n]*)\n(?!{re.escape(new)})", lambda m: m.group(1) + "\n" + new + "\n", s, flags=re.M)
    else:
        s = s.replace(old, new)
    f.write_text(s, encoding="utf-8")


def html(url):
    f = site / url.strip("/") / "index.html"
    return f.read_text(encoding="utf-8") if f.is_file() else ""


def heading_ids(text):
    return re.findall(r'<h[1-6][^>]*? id="([^"]*)"', text)


def source(url):
    p = root / url.strip("/")
    return next((f for f in (p.with_name(p.name + ".md"), p / "index.md") if f.is_file()), None)


def heading_lines(lines):
    out, fence = [], False
    start = lines.index("---", 1) + 1 if lines[0] == "---" else 0  # skip front matter
    for n, line in enumerate(lines):
        if n < start:
            continue
        if re.match(r"\s*(```|~~~)", line):
            fence = not fence
        elif not fence and re.match(r"#{1,6} ", line):
            out.append(n)
    return out


wanted = {}
sources = [f for d in ("ja", "_glossary-ja", "_change-log-ja") for f in (root / d).rglob("*.md") if "_translation" not in f.parts]
for f in sources:
    here = "/" + str(f.relative_to(root).with_suffix("")).removesuffix("index").strip("/") + "/"
    for link in re.findall(r"""(?:\]\(|\{\{\s*['"])([^)'"\s]*#[^)'"\s]+)""", f.read_text(encoding="utf-8")):
        u = urlsplit(urljoin("http://x" + here, link))
        if u.netloc == "x" and u.path.startswith("/ja/"):
            wanted.setdefault(u.path.rstrip("/") + "/", set()).add(unquote(u.fragment))

added = 0
for url, frags in sorted(wanted.items()):
    f = source(url)
    en, ja = heading_ids(html(url.removeprefix("/ja"))), heading_ids(html(url))
    if not f or not en:
        continue
    lines = f.read_text(encoding="utf-8").split("\n")
    heads = heading_lines(lines)
    todo = [i for i, x in enumerate(en) if x in frags and x not in ja]
    if not todo:
        continue
    if not len(en) == len(ja) == len(heads):
        print(f"SKIP {url}: headings en={len(en)} ja={len(ja)} source={len(heads)}")
        continue
    for i in reversed(todo):
        ial = f'{{: id="{en[i]}" }}'
        if lines[heads[i] + 1 : heads[i] + 2] != [ial]:
            lines.insert(heads[i] + 1, ial)
            added += 1
    f.write_text("\n".join(lines), encoding="utf-8")
print(f"added {added} heading ids")
