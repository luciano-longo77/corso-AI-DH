#!/usr/bin/env python3
"""Costruisce index.html dalle lezioni in moduli/MM-L-*.md.

Uso:  python3 strumenti/build.py   (dalla cartella del corso)
I link REPO:percorso diventano link al repository del protocollo su GitHub.
"""
import json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
ST = ROOT / "strumenti"
REPO = "https://github.com/luciano-longo77/AI-assisted-transcription-protocol/blob/main/"


def field(md, name):
    m = re.search(r"^\*\*" + name + r"\*\*:\s*(.+)$", md, re.M)
    return m.group(1).strip() if m else ""


def main():
    lessons = []
    for f in sorted(ROOT.glob("moduli/[0-9][0-9]-[0-9]*-*.md"),
                    key=lambda p: (int(p.name[:2]), int(p.name.split("-")[1]))):
        md = f.read_text(encoding="utf-8")
        md = re.sub(r"\]\(REPO:([^)\s]+)\)", lambda m: "](" + REPO + m.group(1) + ")", md)
        t = re.search(r"^# (.+)$", md, re.M)
        lessons.append({
            "mod": f.name[:2], "les": int(f.name.split("-")[1]), "file": f.name,
            "title": t.group(1).strip() if t else f.stem,
            "parte": field(md, "Parte"), "durata": field(md, "Durata"),
            "percorsi": re.findall(r"P[1-6]", field(md, "Percorsi")),
            "md": md,
        })
    tpl = (ST / "template.html").read_text(encoding="utf-8")
    data = json.dumps(lessons, ensure_ascii=False).replace("</", "<\\/")
    marked = (ST / "vendor/marked.min.js").read_text(encoding="utf-8").replace("</script", "<\\/script")
    out = (tpl.replace("/*MARKED*/", marked, 1)
              .replace("/*DATA*/", data, 1)
              .replace("/*GS*/", (ST / "_gs.js").read_text(encoding="utf-8"), 1)
              .replace("/*CER*/", (ST / "_cer.js").read_text(encoding="utf-8"), 1))
    (ROOT / "index.html").write_text(out, encoding="utf-8")
    words = sum(len(l["md"].split()) for l in lessons)
    print(f"{len(lessons)} lezioni, {words} parole -> index.html")


if __name__ == "__main__":
    main()
