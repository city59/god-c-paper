#!/usr/bin/env python3
"""Pre-submission mechanical checks for a LaTeX manuscript (read-only).

Usage:
  python check_tex.py main.tex [--log main.log] [--bib refs.bib ...] [--format text|json]

Findings are candidates for manual review, not verdicts. The script never
modifies files.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter, OrderedDict
from pathlib import Path

INPUT_RE = re.compile(r"\\(?:input|include|subfile)\{([^}]+)\}")
LABEL_RE = re.compile(r"\\label\{([^}]+)\}")
REF_RE = re.compile(r"\\(?:ref|cref|Cref|autoref|subref|eqref|vref|nameref|Autoref)\*?\{([^}]+)\}")
CITE_RE = re.compile(r"\\(?:cite[a-zA-Z]*|nocite)\*?(?:\[[^\]]*\]){0,2}\{([^}]+)\}")
BIBRES_RE = re.compile(r"\\(?:bibliography|addbibresource)\{([^}]+)\}")
BEGIN_RE = re.compile(r"\\begin\{([a-zA-Z*]+)\}")
END_RE = re.compile(r"\\end\{([a-zA-Z*]+)\}")
FIG_ENVS = {"figure", "figure*", "wrapfigure", "SCfigure"}
TAB_ENVS = {"table", "table*", "wraptable"}
MATH_ENVS = {"equation", "equation*", "align", "align*", "gather", "gather*", "multline", "multline*",
             "eqnarray", "eqnarray*", "displaymath", "math", "tikzpicture", "verbatim", "lstlisting",
             "algorithmic", "tabular", "tabular*", "tabularx"}
ACRONYM_WHITELIST = {
    "AI", "GPU", "GPUs", "CPU", "CPUs", "RAM", "USA", "US", "UK", "EU", "PDF", "URL", "API", "APIs",
    "OK", "ID", "IDs", "TV", "PhD", "LaTeX", "TeX", "IEEE", "ACM", "MIT", "NASA", "ID", "IO", "OS",
    "II", "III", "IV", "VI", "VII", "VIII", "IX", "XI", "XII", "PyTorch", "TensorFlow", "GitHub",
    "ImageNet", "CIFAR", "COCO", "MNIST", "ResNet", "BERT", "GPT", "LLaMA", "JSON", "HTML", "HTTP",
    "SQL", "CUDA", "RGB", "FPS", "GB", "MB", "KB", "TB", "GHz", "MHz", "ms", "NVIDIA", "TODO",
}
DEFENSIVE_PATTERNS = [
    r"\bdoes not (?:necessarily )?(?:imply|mean|prove|guarantee|indicate)\b",
    r"\b(?:only|merely) (?:shows?|suggests?|indicates?|demonstrates?)\b",
    r"\bshould not be (?:interpreted|taken|construed)\b",
    r"\bwe do not claim\b",
    r"\bwe (?:acknowledge|admit) that\b",
    r"\bit (?:is|remains) (?:important|worth) (?:to note|noting)\b",
    r"仅能说明", r"不能证明", r"并不意味着", r"并不代表", r"不应被理解为", r"我们并不声称",
]


def strip_comment(line: str) -> str:
    out, i = [], 0
    while i < len(line):
        c = line[i]
        if c == "\\" and i + 1 < len(line):
            out.append(line[i:i + 2]); i += 2; continue
        if c == "%":
            break
        out.append(c); i += 1
    return "".join(out)


def resolve(base: Path, name: str, ext: str) -> Path | None:
    p = (base / name)
    for cand in (p, p.with_name(p.name + ext)):
        if cand.is_file():
            return cand
    return None


def expand(path: Path, root: Path, seen: set, missing: list) -> list:
    """Return [(file, lineno, text)] in document order, following \\input/\\include."""
    rows = []
    if path in seen:
        return rows
    seen.add(path)
    try:
        lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    except OSError as exc:
        missing.append(f"{path}: {exc}")
        return rows
    for i, raw in enumerate(lines, 1):
        text = strip_comment(raw)
        rows.append((_rel(path, root), i, text))
        for m in INPUT_RE.finditer(text):
            child = resolve(root, m.group(1).strip(), ".tex") or resolve(path.parent, m.group(1).strip(), ".tex")
            if child is None:
                missing.append(f"{_rel(path, root)}:{i}: cannot find input '{m.group(1)}'")
            else:
                rows.extend(expand(child, root, seen, missing))
    return rows


def _rel(path: Path, root: Path) -> str:
    try:
        return str(path.resolve().relative_to(root.resolve()))
    except ValueError:
        return str(path)


def braced_arg(text: str, start: int) -> tuple:
    """text[start] must be '{'. Return (content, end_index) with balanced braces."""
    depth, i = 0, start
    while i < len(text):
        if text[i] == "\\":
            i += 2; continue
        if text[i] == "{":
            depth += 1
        elif text[i] == "}":
            depth -= 1
            if depth == 0:
                return text[start + 1:i], i
        i += 1
    return text[start + 1:], len(text)


def parse_bib(paths: list) -> tuple:
    keys, titles = OrderedDict(), {}
    for p in paths:
        try:
            src = p.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        for m in re.finditer(r"@(\w+)\s*\{\s*([^,\s]+)\s*,", src):
            if m.group(1).lower() in ("comment", "string", "preamble"):
                continue
            key = m.group(2)
            keys[key] = str(p.name)
            tm = re.search(r"\btitle\s*=\s*[{\"]", src[m.end():m.end() + 4000], re.I)
            if tm:
                s = m.end() + tm.end() - 1
                title = braced_arg(src, s)[0] if src[s] == "{" else src[s + 1:src.find('"', s + 1)]
                norm = re.sub(r"[^a-z0-9]", "", title.lower())
                if norm:
                    titles.setdefault(norm, []).append(key)
    return keys, titles


def check(main: Path, log: Path | None, bibs: list) -> dict:
    root = main.parent
    missing: list = []
    rows = expand(main, root, set(), missing)
    F: "OrderedDict[str, list]" = OrderedDict((k, []) for k in [
        "build_log", "missing_files", "labels", "float_order", "unreferenced", "citations",
        "bibliography", "acronyms", "punctuation", "leftovers", "consistency", "anonymity",
        "captions", "defensive"])
    F["missing_files"] = missing

    def loc(r):
        return f"{r[0]}:{r[1]}"

    # Locate body start.
    body_idx = next((i for i, r in enumerate(rows) if "\\begin{document}" in r[2]), 0)
    appendix_idx = next((i for i, r in enumerate(rows) if re.search(r"\\appendix\b|\\begin\{appendices\}", r[2])), None)

    # Pass 1: labels with kinds, refs, cites, captions.
    env_stack: list = []
    label_kind, label_pos, label_count = {}, {}, Counter()
    float_defs = {"figure": [], "table": []}
    first_ref: dict = {}
    cites: "OrderedDict[str, str]" = OrderedDict()
    current_float_label = None
    for idx, r in enumerate(rows):
        t = r[2]
        for m in BEGIN_RE.finditer(t):
            env_stack.append(m.group(1))
        for m in LABEL_RE.finditer(t):
            lab = m.group(1)
            label_count[lab] += 1
            label_pos.setdefault(lab, idx)
            kind = None
            for env in reversed(env_stack):
                if env in FIG_ENVS:
                    kind = "figure"; break
                if env in TAB_ENVS:
                    kind = "table"; break
                if env in MATH_ENVS:
                    kind = "equation"; break
            if kind is None and appendix_idx is not None and idx >= appendix_idx and re.search(r"\\(?:sub)*section\*?\{", t):
                kind = "appendix"
            label_kind[lab] = kind
            if kind in float_defs and lab not in float_defs[kind]:
                # Only the first label inside a float defines its number (subfigure labels follow).
                if not any(label_kind.get(l) == kind and label_pos[l] >= _float_start(rows, idx) for l in float_defs[kind]):
                    float_defs[kind].append(lab)
        for m in REF_RE.finditer(t):
            for lab in (x.strip() for x in m.group(1).split(",")):
                first_ref.setdefault(lab, idx)
        for m in CITE_RE.finditer(t):
            for k in (x.strip() for x in m.group(1).split(",")):
                if k:
                    cites.setdefault(k, loc(r))
        for m in END_RE.finditer(t):
            if m.group(1) in env_stack:
                while env_stack and env_stack.pop() != m.group(1):
                    pass
        # Captions without final period.
        for m in re.finditer(r"\\caption(?:\[[^\]]*\])?\{", t):
            cap, _ = braced_arg(t, m.end() - 1)
            cs = cap.strip()
            if cs and not re.search(r"[.。!?]\s*(?:\\label\{[^}]*\}\s*)?$", cs) and m.end() + len(cap) < len(t):
                F["captions"].append(f"{loc(r)}: caption does not end with a period: '{cs[-60:]}'")
            if len(re.sub(r"\\[a-zA-Z]+|[{}]", "", cs).split()) < 6 and cs:
                F["captions"].append(f"{loc(r)}: very short caption (may not be self-contained): '{cs[:80]}'")

    for lab, n in label_count.items():
        if n > 1:
            F["labels"].append(f"duplicate \\label{{{lab}}} ({n} times), first at {loc(rows[label_pos[lab]])}")
    for lab, idx in first_ref.items():
        if lab not in label_kind and "#" not in lab:
            F["labels"].append(f"\\ref to undefined label '{lab}' at {loc(rows[idx])}")

    for kind, labs in float_defs.items():
        mentioned = [(first_ref[l], l) for l in labs if l in first_ref]
        for l in labs:
            if l not in first_ref:
                F["unreferenced"].append(f"{kind} '{l}' (defined at {loc(rows[label_pos[l]])}) is never referenced in text")
        last_pos, last_lab = -1, None
        for l in labs:
            if l not in first_ref:
                continue
            if first_ref[l] < last_pos:
                F["float_order"].append(
                    f"{kind} '{l}' (#{labs.index(l) + 1}) is first mentioned at {loc(rows[first_ref[l]])}, "
                    f"before {kind} '{last_lab}' (#{labs.index(last_lab) + 1}) which is numbered earlier")
            if first_ref[l] > last_pos:
                last_pos, last_lab = first_ref[l], l
    for lab, kind in label_kind.items():
        if kind == "appendix" and lab not in first_ref:
            F["unreferenced"].append(f"appendix section '{lab}' (at {loc(rows[label_pos[lab]])}) is never referenced from the text")
    if appendix_idx is not None and not any(label_kind.get(l) == "appendix" for l in label_kind):
        F["unreferenced"].append("appendix present but its sections have no \\label; cannot verify that the main text cites each appendix")

    # Bibliography.
    if not bibs:
        for r in rows:
            for m in BIBRES_RE.finditer(r[2]):
                for name in m.group(1).split(","):
                    p = resolve(root, name.strip(), ".bib")
                    if p:
                        bibs.append(p)
    if bibs:
        keys, titles = parse_bib(bibs)
        for k, where in cites.items():
            if k not in keys and k != "*":
                F["citations"].append(f"cited key '{k}' at {where} not found in {', '.join(p.name for p in bibs)}")
        if "*" not in cites:
            for k in keys:
                if k not in cites:
                    F["bibliography"].append(f"bib entry '{k}' is never cited")
        for norm, ks in titles.items():
            if len(ks) > 1:
                F["bibliography"].append(f"possible duplicate entries with the same title: {', '.join(ks)}")
    else:
        F["bibliography"].append("no .bib found; citation cross-check skipped (inline thebibliography not parsed)")

    # Layout changes anywhere, including the preamble.
    for r in rows:
        t = r[2]
        if re.search(r"\\vspace\*?\{\s*-", t) or re.search(r"\\(?:linespread|baselinestretch|setlength\{\\(?:textheight|textwidth|topmargin|oddsidemargin|columnsep)\})", t):
            F["consistency"].append(f"{loc(r)}: layout-squeezing command (negative \\vspace / spacing or margin change); check template rules")
        if re.search(r"\\usepackage(?:\[[^\]]*\])?\{geometry\}|\\geometry\{", t):
            F["consistency"].append(f"{loc(r)}: geometry package alters margins; most venue templates forbid this")

    # Text-level checks on body.
    body = rows[body_idx:]
    acr_first: dict = {}
    acr_defined: set = set()
    fig_styles, sec_styles = Counter(), Counter()
    for r in body:
        t = r[2]
        plain = re.sub(r"\$[^$]*\$", " ", t)
        plain = re.sub(r"\\(?:ref|cref|Cref|autoref|eqref|label|cite[a-zA-Z]*|url|href|includegraphics|begin|end|"
                       r"input|include|usepackage|documentclass|bibliographystyle|bibliography|newcommand|"
                       r"renewcommand|def|textcolor|color)\*?(?:\[[^\]]*\])?\{[^}]*\}", "zzref", plain)
        for m in re.finditer(r"\(([A-Z][A-Za-z0-9-]*[A-Z][A-Za-z0-9]*s?)\)", plain):
            acr_defined.add(m.group(1).rstrip("s")); acr_defined.add(m.group(1))
        for m in re.finditer(r"(?<![\\A-Za-z0-9])([A-Z][a-z]?[A-Z][A-Za-z0-9]*|[A-Z]{2,}[a-z]?s?)(?![A-Za-z0-9])", plain):
            a = m.group(1)
            base = a[:-1] if a.endswith("s") and a[:-1].isupper() else a
            if base in ACRONYM_WHITELIST or a in ACRONYM_WHITELIST or len(base) > 10:
                continue
            if base not in acr_first:
                prefix = plain[max(0, m.start() - 1):m.start()]
                acr_first[base] = (loc(r), prefix == "(" or base in acr_defined)
        if re.search(r"(?<![`'\\])\"[A-Za-z]", plain):
            F["punctuation"].append(f"{loc(r)}: straight double quote; use ``...''")
        for m in re.finditer(r"\b(\w+)\s+\1\b", plain, re.I):
            if not m.group(1).isdigit() and m.group(1).lower() not in ("that", "had"):
                F["punctuation"].append(f"{loc(r)}: repeated word '{m.group(0)}'")
        if re.search(r"[A-Za-z0-9)] \\(?:cite[pt]?|ref|cref|eqref)\{", t):
            F["punctuation"].append(f"{loc(r)}: normal space before \\cite/\\ref; use '~' to avoid a line break")
        if re.search(r"[A-Za-z] +[,.;:](?:\s|$)", plain):
            F["punctuation"].append(f"{loc(r)}: space before punctuation")
        if re.search(r"[，。；：（）]", plain) and re.search(r"[A-Za-z]{3,} [A-Za-z]{3,}", plain) and not re.search(r"[\u4e00-\u9fff]", plain):
            F["punctuation"].append(f"{loc(r)}: full-width punctuation in English text")
        if re.search(r"\bet al(?!\.)\b", plain):
            F["punctuation"].append(f"{loc(r)}: 'et al' without period")
        if re.search(r"\b(?:e\.g|i\.e)\.(?!,|\\@|~|\s*\\)", plain):
            F["punctuation"].append(f"{loc(r)}: 'e.g.'/'i.e.' not followed by a comma (check venue style)")
        if re.search(r"\?\?|\\todo\b|\bTODO\b|\bFIXME\b|\bXXX\b|\[CITE\??\]|\bTBD\b", t):
            F["leftovers"].append(f"{loc(r)}: placeholder or TODO: '{t.strip()[:100]}'")
        if re.search(r"\\textcolor\{red\}|\\color\{red\}|\\hl\{", t):
            F["leftovers"].append(f"{loc(r)}: colored/highlighted text (revision markup?)")
        for m in re.finditer(r"\b(Fig\.|Figure|Figs\.|Figures|fig\.|figure)~?\\(?:ref|cref)", t):
            fig_styles[m.group(1).rstrip("s").replace("Figs.", "Fig.")] += 1
        for m in re.finditer(r"\b(Sec\.|Section|section|sec\.)~?\\ref", t):
            sec_styles[m.group(1)] += 1
        if re.search(r"github\.com/|gitlab\.com/|\bour (?:previous|prior|earlier) (?:work|paper)|\bin our (?:previous|prior) ", t, re.I):
            F["anonymity"].append(f"{loc(r)}: possible de-anonymizing reference: '{t.strip()[:100]}'")
        if re.search(r"\\section\*?\{\s*Acknowledg", t, re.I):
            F["anonymity"].append(f"{loc(r)}: acknowledgments section (remove in double-blind review version)")
        for pat in DEFENSIVE_PATTERNS:
            if re.search(pat, plain, re.I):
                F["defensive"].append(f"{loc(r)}: '{t.strip()[:120]}'")
                break
    for a, (where, ok) in acr_first.items():
        if not ok:
            F["acronyms"].append(f"'{a}' first used at {where} without an expansion like 'Full Name ({a})'")
    if len([s for s in fig_styles if s.lower().startswith("fig")]) > 1:
        F["consistency"].append(f"mixed figure reference styles: {dict(fig_styles)}")
    if len(sec_styles) > 1:
        F["consistency"].append(f"mixed section reference styles: {dict(sec_styles)}")
    for r in rows[:body_idx + 40]:
        if re.search(r"\\author\{(?!\s*(?:Anonymous|Anon))", r[2]) or re.search(r"\\thanks\{|\\email\{|\\affiliation\{", r[2]):
            F["anonymity"].append(f"{loc(r)}: author/affiliation/email info present; confirm the review-mode template hides it")

    # Build log.
    if log and log.is_file():
        L = log.read_text(encoding="utf-8", errors="replace")
        for m in re.finditer(r"^! (.+)$", L, re.M):
            F["build_log"].append(f"ERROR: {m.group(1)}")
        for pat, msg in [(r"Reference `([^']+)' on page (\d+) undefined", "undefined reference '{0}' (page {1})"),
                         (r"Citation `([^']+)' on page (\d+) undefined", "undefined citation '{0}' (page {1})"),
                         (r"Label `([^']+)' multiply defined", "multiply defined label '{0}'")]:
            for m in re.finditer(pat, L):
                F["build_log"].append(msg.format(*m.groups()))
        for m in re.finditer(r"Overfull \\hbox \(([\d.]+)pt too wide\) (?:in paragraph|detected) at lines? (\d+)", L):
            if float(m.group(1)) > 1.0:
                F["build_log"].append(f"Overfull hbox {m.group(1)}pt at source line {m.group(2)} (text may run into the margin)")
        n_under = len(re.findall(r"Underfull \\hbox", L))
        if n_under:
            F["build_log"].append(f"{n_under} Underfull hbox warnings (usually cosmetic)")
        if re.search(r"There were undefined references|Rerun to get", L):
            F["build_log"].append("log asks for a rerun or reports undefined references")
    elif log:
        F["build_log"].append(f"log file not found: {log}")
    else:
        F["build_log"].append("no --log given; compile and pass the .log to check errors and overfull boxes")

    for k in F:
        F[k] = list(OrderedDict.fromkeys(F[k]))
    return F


def _float_start(rows: list, idx: int) -> int:
    for j in range(idx, -1, -1):
        if re.search(r"\\begin\{(?:figure|table|wrapfigure|wraptable|SCfigure)\*?\}", rows[j][2]):
            return j
    return idx


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("main", help="main .tex file")
    ap.add_argument("--log", help="LaTeX .log file from the latest build")
    ap.add_argument("--bib", nargs="*", default=[], help=".bib files (default: read \\bibliography)")
    ap.add_argument("--format", choices=("text", "json"), default="text")
    a = ap.parse_args()
    main_path = Path(a.main)
    if not main_path.is_file():
        print(f"not found: {main_path}", file=sys.stderr)
        return 2
    log = Path(a.log) if a.log else (main_path.with_suffix(".log") if main_path.with_suffix(".log").is_file() else None)
    res = check(main_path, log, [Path(b) for b in a.bib])
    if a.format == "json":
        print(json.dumps(res, ensure_ascii=False, indent=2))
    else:
        for k, items in res.items():
            print(f"## {k} ({len(items)})")
            for it in items[:200]:
                print(f"- {it}")
            if len(items) > 200:
                print(f"- ... {len(items) - 200} more")
            print()
    return 0


if __name__ == "__main__":
    sys.exit(main())
