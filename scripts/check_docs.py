#!/usr/bin/env python3
"""jay-second-brain CI checks (updated 2026-12-17 for SCHEMA v2.8.0).

Hard fail: unparseable frontmatter, broken relative Markdown links,
generic secret-shaped strings, values outside the SCHEMA controlled
vocabularies (categories/status/lang/type, map period_ids), and
index/CHANGELOG version mismatch.
Warn only: backfill backlog (missing fields, legacy plain-URL sources,
sources objects missing fields, placeholder links, broken wikilinks,
expired stale_after) -- known P1/P2 tracked by the hourly lint and the
daily backfill batch, so phase 1 must not block PRs on them. Promote to
hard fail once the backlog is cleared.
Pre-push L2 self-check (2026-12-17, notes/ + guides/ entries, codes
Q1-Q21; Q14-Q18 added 2026-12-29, Q19-Q21 added 2026-12-30): status/quality consistency, F2
independent-source count, claim reconciliation table, per-source
independent field, role name YEN in body, wikilink path resolution +
reverse link, attribution-row locator (Q14), inference rows kept out
of claim fact rows (Q15), comment-section public-scope/fact-status
markers (Q16), non-public comment summaries kept out of the public
appendix (Q17), editor-thinking inference marker + depth exclusion
(Q18), frontmatter YAML indentation (Q19), index coverage (Q20),
public-scope source missing url (Q21). Default CI mode reports
Q1-Q21 as warnings for the whole repo
(legacy backlog must not break CI); `--pre-push [file...]` makes them
hard FAIL for the scoped
batch files only (no file = git-changed .md; `--pre-push --all` = every
entry, audit mode). Push only after the scoped run passes; see SCHEMA
"推前 L2 自查硬檢查".
Warn only (knowledge quality, SCHEMA v2.8.0, notes/ only): main-text
length below the floor, fewer than 2 sources, Facebook-only sources,
missing 出處與回訪 / 附錄 sections, and type: synthesis with a main
text under 300 chars. These are form indicators only -- passing them
does not prove an entry is L2 compiled knowledge; the depth/trace/reuse
review and human sign-off decide that. Quality warnings never block.
No private patterns are listed here: this file is public. Private-pattern
checks stay in the local pre-publication gate.
Vocabulary lists mirror SCHEMA.md; update both in the same PR.
"""
import datetime, re, subprocess, sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EXEMPT = {"README.md", "CHANGELOG.md", "index.md", "SCHEMA.md"}
SECRET = re.compile(r"(ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|sk-[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}|-----BEGIN [A-Z ]*PRIVATE KEY-----)")
LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
WIKILINK = re.compile(r"\[\[([^\]|#]+)(?:\|[^\]]*)?\]\]")
CATEGORIES = {"taiwan-history", "taiwan-culture", "taiwan-literature", "taiwan-art",
              "taigi", "taigi-production", "ai-tools", "ai-tech", "ai-cli", "mcp",
              "skills", "github", "guide", "method", "fcc", "herdr",
              "desktop-commander", "cross-machine", "tailscale", "second-brain",
              "geopolitics"}
STATUS = {"active", "draft", "superseded", "retired"}
LANG = {"zh-TW", "nan-TW", "hak-TW", "en"}
TYPE = {"entity", "concept", "source", "synthesis", "comparison", "query", "method", "guide"}
PERIOD_IDS = {"prehistoric", "paleolithic", "neolithic", "metal-age", "protohistoric",
              "dutch-spanish", "ming-zheng", "qing", "japanese-era", "postwar-roc"}
SOURCE_TYPES = {"article", "book", "archive", "video", "audio", "dataset", "other"}
SOURCE_FIELDS = ("title", "url", "accessed", "type")
errors, warnings = [], []

# ---- pre-push scope (Q1-Q18 hard only for scoped batch files) ----
PRE_PUSH = "--pre-push" in sys.argv[1:]
PRE_ALL = "--all" in sys.argv[1:]
_scope_args = [a for a in sys.argv[1:] if a not in ("--pre-push", "--all")]
if _scope_args and not PRE_PUSH:
    print("usage: check_docs.py [--pre-push [--all | file...]]", file=sys.stderr)
    sys.exit(2)
def _git_changed():
    out = set()
    for cmd in (["git", "diff", "--name-only", "HEAD"],
                ["git", "ls-files", "--others", "--exclude-standard"]):
        try:
            r = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
            out.update(x.strip() for x in r.stdout.splitlines() if x.strip())
        except OSError:
            pass
    return sorted(out)
if PRE_PUSH and PRE_ALL:
    scope = None  # every entry
elif PRE_PUSH and _scope_args:
    scope = {str(Path(a).resolve().relative_to(ROOT.resolve()))
             if Path(a).resolve().is_relative_to(ROOT.resolve()) else a
             for a in _scope_args}
elif PRE_PUSH:
    scope = {x for x in _git_changed() if x.endswith(".md")}
else:
    scope = set()
def in_scope(rel):
    return PRE_PUSH and (scope is None or str(rel) in scope)
prepush_failures = []  # (rel, code, msg) hard failures in scope
prepush_backlog = []   # same checks, out of scope / CI mode -> warnings

md_files = [p for p in sorted(ROOT.rglob("*.md")) if ".git" not in p.parts]
titles, stems = set(), set()
link_map = {}   # rel-path-noext / stem / title / alias -> Path
stem_paths = {}
for md in md_files:
    stems.add(md.stem)
    stems.add(str(md.relative_to(ROOT))[:-3])
    link_map.setdefault(str(md.relative_to(ROOT))[:-3], md)
    stem_paths.setdefault(md.stem, []).append(md)
    txt0 = md.read_text(encoding="utf-8", errors="replace")
    m = re.search(r"^title:\s*(.+)$", txt0, re.M)
    if m:
        titles.add(m.group(1).strip().strip('"').strip("'"))
        link_map.setdefault(m.group(1).strip().strip('"').strip("'"), md)
    am = re.search(r"^aliases:\s*\[(.*)\]", txt0, re.M)
    if am:
        for a in am.group(1).split(","):
            a = a.strip().strip('"').strip("'")
            if a:
                titles.add(a)
                link_map.setdefault(a, md)

for _stem, _paths in stem_paths.items():
    if len(_paths) == 1:
        link_map.setdefault(_stem, _paths[0])

# Version consistency: index version must equal latest CHANGELOG version.
idx = (ROOT / "index.md").read_text(encoding="utf-8", errors="replace")
chg = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8", errors="replace")
iv = re.search(r"版本：(v[\d.]+)", idx)
cv = re.search(r"^## (v[\d.]+)", chg, re.M)
if iv and cv and iv.group(1) != cv.group(1):
    errors.append(f"version mismatch: index {iv.group(1)} != CHANGELOG {cv.group(1)}")

# Q20 index coverage (2026-12-30 health check: 104 content pages not
# listed in index). CI warn backlog; --pre-push scoped page (or
# index.md itself in scope) hard-fails, same caliber as Q1-Q19/Q21.
_listed = set(re.findall(r"^\| \d+ \|[^|]+\| `([^`]+)` \|", idx, re.M))
for _md in md_files:
    _rel = _md.relative_to(ROOT)
    if not (_rel.parts and _rel.parts[0] in ("notes", "guides")):
        continue
    if str(_rel) in _listed:
        continue
    _msg = "內容頁未列入 index.md（補 index 列：標題/路徑/狀態）"
    if in_scope(_rel) or in_scope(Path("index.md")):
        prepush_failures.append((str(_rel), "Q20", _msg))
        errors.append(f"{_rel}: [Q20] {_msg}")
    else:
        prepush_backlog.append((str(_rel), "Q20", _msg))
        if not PRE_PUSH:
            warnings.append(f"{_rel}: [Q20] {_msg} (pre-push backlog)")


# ---- Q1-Q21 pre-push L2 self-check (notes/ + guides/ entries) ----
def _fm_block(fm, key):
    """Indented sub-fields of a frontmatter mapping block, as dict."""
    m = re.search(rf"^{key}:[ \t]*$", fm, re.M)
    if not m:
        return None
    out = {}
    for line in fm[m.end():].splitlines():
        if re.match(r"^[A-Za-z_][\w-]*:", line):
            break
        mm = re.match(r"^\s+([\w-]+):\s*(.*?)\s*$", line)
        if mm:
            out[mm.group(1)] = mm.group(2).strip('"').strip("'")
    return out

def _source_items(fm):
    """sources list items as dicts; plain-URL items -> {'_plain': url}."""
    src = re.search(r"^sources:[ \t]*(.*)$", fm, re.M)
    if not src or src.group(1).strip() == "[]":
        return []
    if src.group(1).strip():
        return [{"_plain": src.group(1).strip()}]
    items, current = [], None
    for line in fm[src.end():].splitlines():
        if re.match(r"^[A-Za-z_][\w-]*:", line):
            break
        if re.match(r"^\s*-\s+", line):
            current = [line]; items.append(current)
        elif current is not None:
            current.append(line)
    out = []
    for lines in items:
        item = "\n".join(lines)
        pm = re.match(r"^\s*-\s+(https?://\S+)", item)
        if pm:
            out.append({"_plain": pm.group(1)}); continue
        out.append(dict(re.findall(
            r"^\s*-?\s*([\w-]+):\s*(.*?)\s*$", item, re.M)))
    return out

def _claim_table(body):
    """(found, rows) for ALL claim/對帳 headings' md tables (2026-12-17
    gap fix: first-table-only missed ai entries' second claim table).
    rows = data-row cell lists (header/separator excluded)."""
    all_rows = []
    lines = body.splitlines()
    for i, line in enumerate(lines):
        h = re.match(r"^#{1,6}\s+(.*)$", line)
        if not h or not re.search(r"claim|對帳|主張與來源對照|主張對照",
                                  h.group(1), re.I):
            continue
        rows, seen_sep = [], False
        for nxt in lines[i + 1:]:
            if re.match(r"^#{1,6}\s+", nxt) and rows:
                break
            if re.match(r"^\|?[\s:|-]+\|?$", nxt) and "-" in nxt:
                seen_sep = True; continue
            if nxt.strip().startswith("|"):
                if seen_sep:
                    rows.append([c.strip() for c in
                                 nxt.strip().strip("|").split("|")])
            elif rows:
                break
        if rows:
            all_rows.extend(rows)
    return bool(all_rows), all_rows

def _claim_tables(body):
    """[(header_cells, rows)] for claim/對帳 tables (Q14/Q15 need the
    列型/定位 columns when present; older tables lack them)."""
    tables, lines = [], body.splitlines()
    for i, line in enumerate(lines):
        h = re.match(r"^#{1,6}\s+(.*)$", line)
        if not h or not re.search(r"claim|對帳|主張與來源對照|主張對照",
                                  h.group(1), re.I):
            continue
        header, rows, seen_sep = None, [], False
        for nxt in lines[i + 1:]:
            if re.match(r"^#{1,6}\s+", nxt) and rows:
                break
            if re.match(r"^\|?[\s:|-]+\|?$", nxt) and "-" in nxt:
                seen_sep = True; continue
            if nxt.strip().startswith("|"):
                cells = [c.strip() for c in nxt.strip().strip("|").split("|")]
                if not seen_sep:
                    header = cells
                else:
                    rows.append(cells)
            elif rows:
                break
        if rows:
            tables.append((header or [], rows))
    return tables

def _sections(body):
    """[(heading_title, section_text)] split at same-or-higher level."""
    lines, out = body.splitlines(), []
    for i, line in enumerate(lines):
        h = re.match(r"^(#{1,6})\s+(.*)$", line)
        if not h:
            continue
        lvl, j = len(h.group(1)), i + 1
        while j < len(lines):
            h2 = re.match(r"^(#{1,6})\s+", lines[j])
            if h2 and len(h2.group(1)) <= lvl:
                break
            j += 1
        out.append((h.group(2), "\n".join(lines[i + 1:j])))
    return out

# Q14 locator marker: chapter/section, page, or timestamp. The script
# only checks a locator exists; whether an attribution sentence was
# written as a fact sentence stays human judgment (SCHEMA Q14).
_LOCATOR = re.compile(
    r"第[一二三四五六七八九十百千\d]+[章節篇]|書頁|頁\s*\d|p\.\s*\d|"
    r"pp\.\s*\d|時間碼|\b\d{1,2}:\d{2}(:\d{2})?\b|定位[:：]\s*\S")

_PLATFORM_HOSTS = {"doi.org", "arxiv.org", "zenodo.org", "archive.org",
                   "youtube.com", "www.youtube.com", "medium.com",
                   "facebook.com", "www.facebook.com"}
def _publisher_key(url):
    """Publisher/author institution key (Q8 platform ruling):
    platform domains are not institutions; github owner is the
    publisher, other hosts are their own publisher. Platform-hosted
    URLs whose publisher cannot be read from the URL return None."""
    m = re.match(r"https?://([^/]+)(/[^?#]*)?", url or "")
    if not m:
        return None
    host, path = m.group(1).lower(), m.group(2) or ""
    if host in ("github.com", "raw.githubusercontent.com"):
        owner = path.strip("/").split("/")[0] if path.strip("/") else ""
        return f"github.com:{owner.lower()}" if owner else None
    if host in _PLATFORM_HOSTS:
        return None
    return host

def q_checks(rel, fm, body, status):
    """Return [(code, msg)] Q1-Q21 violations for one entry.
    Claim-row F2 source-count is advisory only (returned as Q2W):
    the template entry itself has F2 rows resting on one archive
    source, so that call stays with human sign-off, not the script."""
    out = []
    quality = _fm_block(fm, "quality")
    level = fact = pub = None
    if quality is None:
        out.append(("Q1", "缺 quality 欄位（level/fact_level/publishable）"))
    else:
        level, fact = quality.get("level"), quality.get("fact_level")
        pub = quality.get("publishable")
        if level not in ("L0", "L1", "L2"):
            out.append(("Q1", f"quality.level 缺漏或不合法：{level!r}"))
        if fact not in ("F1", "F2", "F3", "F4", "FU"):
            out.append(("Q1", f"quality.fact_level 缺漏或不合法：{fact!r}"))
        if pub not in ("true", "false"):
            out.append(("Q1", f"quality.publishable 缺漏或不合法：{pub!r}"))
    if status == "active":
        if pub == "false":
            out.append(("Q1", "status:active 但 quality.publishable:false"
                              "（未 publishable 不得 active，應 draft）"))
        if level in ("L0", "L1"):
            out.append(("Q1", f"status:active 但 quality.level:{level}"
                              "（L0/L1 不得 active，應 draft）"))
        if quality is None:
            out.append(("Q1", "status:active 但無 quality 分級"
                              "（未判定不得 active）"))
    if pub == "true":
        if level != "L2":
            out.append(("Q1", f"publishable:true 但 level:{level}（須 L2）"))
        if status != "active":
            out.append(("Q1", f"publishable:true 但 status:{status}"
                              "（一致性：publishable 條目應 active）"))
        if fact not in ("F1", "F2"):
            out.append(("Q1", f"publishable:true 但 fact_level:{fact}"
                              "（主文只收 F1/F2）"))
        reviewed = _fm_block(fm, "reviewed") or {}
        signoff = (reviewed.get("signoff") or "").strip()
        if not signoff or signoff.lower().startswith("pending"):
            out.append(("Q1", "publishable:true 但 reviewed.signoff 缺漏或為 pending 未簽核標記"
                              "（pending cross-sign 不是簽核，未人工簽核不得 publishable）"))
    items = _source_items(fm)
    if not items:
        out.append(("Q4", "sources 為空，無可追溯來源"))
    indep_true = 0
    pub_keys = {}
    for n, it in enumerate(items, 1):
        v = it.get("independent")
        if v not in ("true", "false"):
            out.append(("Q4", f"sources[{n}] 缺 independent:true/false"
                              + ("（純 URL 格式）" if "_plain" in it else "")))
        elif v == "true":
            indep_true += 1
            key = _publisher_key(it.get("url") or it.get("_plain") or "")
            if key is None:
                out.append(("Q8W", f"sources[{n}] 平台網域本身不算機構，"
                                   "URL 判不出發布者；independent:true 須在附錄註明發布者/作者機構並人工簽核"))
            elif key in pub_keys:
                out.append(("Q8", f"sources[{n}] independent:true 與 "
                                  f"sources[{pub_keys[key]}] 同發布者（{key}）；"
                                  "同發布者至多一筆 true，其餘改 false"))
            else:
                pub_keys[key] = n
    if fact == "F2" and indep_true < 2:
        out.append(("Q2", f"fact_level:F2 但 independent:true 僅 "
                          f"{indep_true} 筆（須 ≥2，F2 灌水）"))
    # Q9 公開範圍未核實：withheld/unverified 來源不支撐 F1/F2 主張
    withheld_idx = set()
    for n, it in enumerate(items, 1):
        scope = (it.get("public_scope") or "").split("#")[0].strip()
        ustat = (it.get("url_status") or "").split("#")[0].strip()
        if scope == "unverified" or ustat == "withheld-private":
            withheld_idx.add(n)
            if it.get("independent") == "true":
                out.append(("Q9", f"sources[{n}] 公開範圍未核實卻 independent:true"
                                   "（withheld 線索不計獨立來源）"))
    found, rows = _claim_table(body)
    # Q3 guides exemption (SCHEMA v2.13.0, 2026-12-29): guides/ are
    # method/process entries; procedural narration is not fact-claim
    # reconciliation, so no claim table is required there (external
    # fact claims still need nearby sources, human-checked). Existing
    # guides tables are kept and still checked row by row below; the
    # coverage-wording Q3 applies repo-wide. Exemption is by directory,
    # never guessed from content.
    if not found and not (rel.parts and rel.parts[0] == "guides"):
        out.append(("Q3", "缺 claim 對帳表（附錄 claim/對帳小節須含"
                          "表格且至少一列主張）"))
    if re.search(r"覆蓋率[^\n]{0,30}100\s*%|claim 覆蓋[^\n]{0,20}100\s*%", body):
        out.append(("Q3", "claim 覆蓋率 100% 措辭（分母自選不可宣稱覆蓋率，"
                          "改「入表主張全對帳（n/n）」）"))
    for row in rows:
        cells = " | ".join(row)
        grade_cells = [c.strip() for c in row
                       if re.match(r"^(FU|F[1-4])\s*([（(:：].*)?$", c.strip())]
        refs = [int(x) for x in re.findall(r"\bS(\d+)\b", cells)]
        refs += [int(x) for x in re.findall(r"\[(\d+)\]", cells)]
        # Q2 hard (2026-12-17, replaces Q2W advisory): F2 row must cite
        # >=2 independent:true sources from distinct publishers;
        # independent:false / withheld / same-publisher padding not counted.
        if grade_cells and grade_cells[0].startswith("F2"):
            pubs = set()
            for r in refs:
                if 1 <= r <= len(items) and items[r - 1].get("independent") == "true":
                    key = _publisher_key(items[r - 1].get("url") or "")
                    if key:
                        pubs.add(key)
                    elif items[r - 1].get("url"):
                        pubs.add("platform:" + items[r - 1]["url"])
            if len(pubs) < 2:
                out.append(("Q2", f"claim 表 F2 列獨立發布者僅 {len(pubs)} 家"
                                  "（單發布者灌水，降 F3 或補第二發布者）："
                                  + cells[:60]))
        # Q10 claim traceability: unregistered internal records / labels
        labels = re.findall(r"\[([A-Za-z][\w-]*\d+)\]", cells)
        internal = re.search(r"內部紀錄|私人紀錄|先行查證|前版查核|未登記|"
                             r"私人佇列|佇列紀錄|原始回答未存檔|顧問原始回答", cells)
        if labels:
            out.append(("Q10", f"claim 列引未登記來源標籤 {labels[:3]}"
                               "（須登記入 sources 或遷移 withheld 格式）："
                               + cells[:60]))
        elif internal and not refs:
            out.append(("Q10", "claim 列只引未登記內部紀錄（無 S 編號可追溯，"
                               "遷移 withheld 登記或補公開來源）：" + cells[:60]))
        elif internal:
            out.append(("Q10W", "claim 列部分引未登記內部紀錄（公開來源之外"
                                "仍靠內部紀錄，遷移 withheld 登記）：" + cells[:60]))
        elif re.search(r"定稿|起點材料|查證紀錄|實測紀錄|前版查證|舊版查證",
                       row[2] if len(row) >= 5 else (row[1] if len(row) > 1 else "")):
            out.append(("Q10W", "claim 列引定稿/起點材料等內部流程紀錄"
                                "（追溯須遷移 withheld 登記）：" + cells[:60]))
    if withheld_idx and rows:
        for row in rows:
            cells = " | ".join(row)
            if re.search(r"\bF[12]\b", cells):
                for ref in re.findall(r"\bS(\d+)\b", cells):
                    if int(ref) in withheld_idx:
                        out.append(("Q9", f"claim 表 F1/F2 列引公開範圍未核實來源 S{ref}"
                                           "（降 F3/FU 並明標未核實，或先核實公開範圍）："
                                           + cells[:60]))
    if rows:
        grades = [g for r in rows for g in re.findall(r"\b(FU|F[123])\b", " | ".join(r))]
        weakest = ("FU" if "FU" in grades else "F3" if "F3" in grades
                   else "F2" if "F2" in grades else "F1" if grades else None)
        if weakest and fact != weakest:
            out.append(("Q7", f"fact_level:{fact} 非 claim 表最弱等級 {weakest}"
                              "（最弱主張原則，複合列有 FU 改 FU）"))
    # Q9 ext (2026-12-17; heuristic convergence proposed 2026-12-29,
    # backlog 1-b-6): an unverified post/comment summary in the main
    # text is Q9, but an attribution paragraph explicitly marked
    # unverified in the same paragraph is the attribution layer the
    # 2026-12-21 ruling keeps in the main text, so it only earns the
    # Q9W advisory (still tracked, never erased). Convergence rules:
    # main text excludes 出處與回訪/附錄/相關/編者思考 sections and
    # heading lines (a heading or source-register mention is not a
    # summary); the marker must be in the same paragraph as the
    # trigger wording -- a marker elsewhere in the file does not
    # cover an unmarked paragraph. Messages never quote content.
    if re.search(r"公開範圍未核實", body):
        _main_lines, _excluded = [], False
        for _line in body.splitlines():
            _h = re.match(r"^#{1,6}\s+(.*)$", _line)
            if _h:
                _excluded = any(k in _h.group(1) for k in
                                ("出處與回訪", "附錄", "相關", "編者思考"))
                continue
            if not _excluded:
                _main_lines.append(_line)
        _trigger = re.compile(
            r"留言精華|留言主張|貼文主張|原貼文主張|留言形成|留言討論")
        _marker = re.compile(
            r"公開範圍未核實|事實未核實|未核實|主張層|轉述等級|未裁決|"
            r"\bFU\b|\bF3\b|作者立場|作者詮釋|詮釋層|登記立場|遮名登記")
        _paras = [p for p in re.split(r"\n\s*\n", "\n".join(_main_lines))
                  if _trigger.search(p)]
        _unmarked = [p for p in _paras if not _marker.search(p)]
        if _unmarked:
            out.append(("Q9", f"公開範圍未核實貼文/留言摘要入主文且未明標"
                              f"（主文 {len(_unmarked)} 段觸發措辭無同段未核實/"
                              "主張層標記；先核實公開範圍、補明標歸屬層，"
                              "或降摘要範圍只寫公開查證部分）"))
        else:
            out.append(("Q9W", f"公開範圍未核實 {len(re.findall(r'公開範圍未核實', body))} 處待逐篇核實或降摘要範圍"
                               + (f"（主文 {len(_paras)} 段歸屬措辭皆同段明標未核實/主張層，"
                                  "照歸屬層保留、仍列 advisory 追蹤）" if _paras else "")))
    # Q14/Q15 claim row types (2026-12-21 ruling, scripted 2026-12-29).
    # Messages never quote row content (Q17 privacy routing).
    for header, trows in _claim_tables(body):
        type_i = header.index("列型") if "列型" in header else None
        loc_i = header.index("定位") if "定位" in header else None
        for row in trows:
            cells = " | ".join(row)
            rtype = row[type_i] if type_i is not None and type_i < len(row) else ""
            if "歸屬" in rtype or re.search(r"(^|\|)\s*歸屬[；:：]", cells):
                loc_cell = row[loc_i] if loc_i is not None and loc_i < len(row) else ""
                if loc_cell and loc_cell not in ("—", "-", "待補", "無"):
                    pass
                elif not _LOCATOR.search(cells):
                    out.append(("Q14", "claim 表歸屬列缺定位（章節/頁碼/時間碼；"
                                       "無定位的作者認為降附錄）"))
            if re.search(r"推論|發想", rtype) or (
                    rtype == "事實" and re.search(r"推論|發想", cells)):
                out.append(("Q15", "推論/發想列入 claim 表事實列"
                                   "（移編者思考節，不入事實列）"))
    # Q16/Q17/Q18 section markers (heuristic convergence 2026-12-29,
    # SCHEMA v2.13.0). Q16 markers are the fixed sentences
    # 「文章公開範圍：公開／非公開／未核實」+
    # 「事實核實狀態：已核實／未核實」in the section head (300 chars);
    # legacy loose wording only earns Q16W migration advisory, never a
    # hard pass. Q17: withheld/unverified source + comment summary in
    # the public appendix is exempt only by the fixed sentence
    # 「文章公開範圍：公開」-- narrative wording such as 「公開來源補查」
    # is not a marker (PR #140 regression). Section titles match
    # 留言精華/留言節/留言摘要/留言主張. The no-comment exemption must
    # be marked in the head and the section must hold no summary
    # substance (no 留言者, short section); disposition-trace sections
    # (公開版免做留言摘要 + trace sentence) pass by the same rule.
    for title, sec in _sections(body):
        if re.search(r"留言精華|留言節|留言摘要|留言主張", title):
            head = title + sec[:300]
            if (re.search(r"無留言|免做留言", head)
                    and "留言者" not in sec and len(sec) <= 600):
                continue
            scope_m = re.search(r"文章公開範圍：\s*(公開|非公開|未核實)", head)
            fact_ok = bool(re.search(
                r"事實核實狀態：\s*(已核實|未核實)", head))
            if not (scope_m and fact_ok):
                legacy = bool(re.search(
                    r"公開範圍|公開文章|非公開|公開貼文|公開來源|公開粉專",
                    head)) and bool(re.search(
                    r"事實核實|已核實|未核實|主張層|\bF[123]\b|\bFU\b", head))
                missing = "、".join(
                    x for x, ok in (("文章公開範圍", bool(scope_m)),
                                    ("事實核實狀態", fact_ok)) if not ok)
                if legacy:
                    out.append(("Q16W", f"留言節{missing}標記為舊式寫法"
                                        "（遷移定版句式「文章公開範圍：…；"
                                        "事實核實狀態：…」）"))
                else:
                    out.append(("Q16", f"留言節缺{missing}定版標記"
                                       "（節首「文章公開範圍：公開／非公開／"
                                       "未核實；事實核實狀態：已核實／未核實」；"
                                       "無留言明標者免）"))
            if withheld_idx and not (scope_m and scope_m.group(1) == "公開"):
                out.append(("Q17", "有公開範圍未核實來源且公開附錄有留言摘要"
                                   "未明標「文章公開範圍：公開」"
                                   "（明標公開，或摘要全入私人留處置留痕）"))
        if "編者思考" in title:
            if not re.search(r"推論|發想", title) and not re.search(
                    r"推論明標|明標推論|以下為推論|發想", sec[:300]):
                out.append(("Q18", "編者思考節缺推論明標"
                                   "（標題或節首明標推論/發想）"))
    # Q11 signoff semantics (advisory)
    reviewed = _fm_block(fm, "reviewed") or {}
    signoff = (reviewed.get("signoff") or "").strip()
    if not signoff:
        out.append(("Q11W", "reviewed.signoff 缺 key（未簽核應明標 pending，"
                            "三種寫法語意須區分）"))
    elif signoff.lower().startswith("pending"):
        out.append(("Q11W", "reviewed.signoff 為 pending 未簽核標記（非簽核）"))
    elif pub != "true":
        out.append(("Q11W", "已有真簽核但 publishable 非 true（簽核與晉升狀態不一致，待裁決）"))
    # Q12 rule leak / process fingerprint (advisory)
    leaks = []
    if re.search(r"帳號用量|用量重設|重設時刻|額度重設", body):
        leaks.append("帳號用量/重設時刻")
    if re.search(r"扣留.{0,12}(未入|不入|存在)|未入公開.{0,8}扣留", body):
        leaks.append("扣留件宣告")
    fingerprints = len(re.findall(
        r"起點材料|私人電腦 Chrome|連接器讀回|pending cross-sign|交叉簽核|"
        r"推前自查|嚴門降級", body))
    if fingerprints >= 8:
        leaks.append(f"流程指紋 {fingerprints} 處")
    if leaks:
        out.append(("Q12W", "規則洩漏/流程指紋：" + "、".join(leaks)
                    + "（公開版應移除私人流程細節）"))
    no_code = re.sub(r"`[^`]*`", "",
                     re.sub(r"```.*?```", "", body, flags=re.DOTALL))
    yen = [i + 1 for i, ln in enumerate(no_code.splitlines())
           if re.search(r"\bYEN\b", ln)]
    if yen:
        out.append(("Q5", f"正文出現角色名 YEN（body 第 {yen[:5]} 行；"
                          "改「使用者」或角色名）"))
    if re.search(r"\bYEN\b", fm):
        out.append(("Q5W", "frontmatter 出現 YEN（建議同步改角色名，"
                           "警告不硬擋）"))
    # Q19 frontmatter YAML indentation (2026-12-30 health check: 61
    # pages used 1-space indentation, invalid/inconsistent YAML).
    # SCHEMA template is 2-space; any odd leading-space count or tab
    # indentation in frontmatter is flagged. Deterministic, no yaml
    # dependency in CI.
    _bad_indent = [i + 1 for i, ln in enumerate(fm.splitlines())
                   if ln.strip() and (ln.startswith("\t")
                                      or (len(ln) - len(ln.lstrip(" "))) % 2 == 1)]
    if _bad_indent:
        out.append(("Q19", f"frontmatter YAML 縮排非標準 2 空格"
                           f"（奇數空格/tab，第 {_bad_indent[:5]} 行；"
                           "改 2 空格縮排）"))
    # Q21 public source missing url (2026-12-30 health check: 3 pages
    # marked public_scope: public with no url and not the
    # withheld-private intentional-no-url format).
    for _item in _source_items(fm):
        if _item.get("_plain"):
            continue
        _scope = (_item.get("public_scope") or "").split("#")[0].strip().strip('"').strip("'")
        _url = (_item.get("url") or "").strip().strip('"').strip("'")
        if _scope == "public" and _url in ("", "null", "~"):
            out.append(("Q21", "sources 標 public_scope: public 卻缺 url"
                               "（補公開 url，或改 withheld-private 登記格式）"))
            break
    return out

# Resolved outgoing wikilinks per file (for Q6 reverse-link check).
outgoing = {}
for _md in md_files:
    _txt = _md.read_text(encoding="utf-8", errors="replace")
    _nc = re.sub(r"`[^`]*`", "", re.sub(r"```.*?```", "", _txt, flags=re.DOTALL))
    outgoing[_md] = {link_map[t.strip()] for t in WIKILINK.findall(_nc)
                     if t.strip() in link_map}

today = datetime.date.today()
for md in md_files:
    rel = md.relative_to(ROOT)
    text = md.read_text(encoding="utf-8", errors="replace")
    if SECRET.search(text):
        errors.append(f"{rel}: secret-shaped string found")
    placeholder_links = 0
    for target in LINK.findall(text):
        if target.startswith(("http://", "https://", "mailto:", "#")):
            continue
        path = target.split("#")[0]
        if path and not (md.parent / path).exists():
            if path.endswith(".md") or "/" in path:
                errors.append(f"{rel}: broken relative link -> {target}")
            else:  # placeholder text left by redaction, not a real path
                placeholder_links += 1
    if placeholder_links:
        warnings.append(f"{rel}: {placeholder_links} placeholder link(s) left by redaction")
    # wikilink 須解析到實際檔案位置（2026-12-17）：路徑式解析不到=錯誤
    # （檔名對目錄錯算斷鏈）；裸名解析不到=警告；缺反向連結=警告。
    no_code = re.sub(r"`[^`]*`", "", re.sub(r"```.*?```", "", text, flags=re.DOTALL))
    broken_wikilinks, path_broken = [], []
    for target in WIKILINK.findall(no_code):
        t = target.strip()
        if not t or t == "...":
            continue
        if "/" in t:
            if t not in stems:
                path_broken.append(t)
        elif t not in titles and t not in stems:
            broken_wikilinks.append(t)
    if path_broken:
        errors.append(f"{rel}: path wikilink not resolving to a real file -> "
                      + ", ".join(f"[[{t}]]" for t in path_broken[:5]))
    if broken_wikilinks:
        shown = ", ".join(f"[[{t}]]" for t in broken_wikilinks[:5])
        suffix = "" if len(broken_wikilinks) <= 5 else f" (+{len(broken_wikilinks) - 5} more)"
        warnings.append(f"{rel}: wikilink target(s) not found -> {shown}{suffix}")
    # Q6: reverse link must exist (entry targets only; index/SCHEMA etc.
    # exempt). Hard FAIL in --pre-push scope, backlog warning otherwise.
    # Bare-name unresolved targets likewise FAIL in scope (cannot verify
    # reverse); path-style unresolved already hard-fail above in all modes.
    if rel.parts and rel.parts[0] in ("notes", "guides"):
        no_reverse = []
        for dest in sorted(outgoing.get(md, ())):
            if dest == md:
                continue
            drel = dest.relative_to(ROOT)
            if not drel.parts or drel.parts[0] not in ("notes", "guides"):
                continue
            if md not in outgoing.get(dest, ()):
                no_reverse.append(str(drel)[:-3])
        q6 = []
        if no_reverse:
            q6.append("wikilink 缺反向連結（目標未連回本檔）-> "
                      + ", ".join(no_reverse[:5]))
        if broken_wikilinks:
            q6.append("裸名 wikilink 解析不到實際檔案 -> "
                      + ", ".join(broken_wikilinks[:5]))
        for msg in q6:
            if in_scope(rel):
                prepush_failures.append((str(rel), "Q6", msg))
                errors.append(f"{rel}: [Q6] {msg}")
            else:
                prepush_backlog.append((str(rel), "Q6", msg))
                if not PRE_PUSH:
                    warnings.append(f"{rel}: [Q6] {msg} (pre-push backlog)")
    if md.name in EXEMPT and not (rel.parts and rel.parts[0] in ("notes", "guides")):
        continue
    if not text.startswith("---\n"):
        warnings.append(f"{rel}: no frontmatter")
        if rel.parts and rel.parts[0] in ("notes", "guides"):
            msg = "無 frontmatter，缺 quality/status/sources"
            if in_scope(rel):
                prepush_failures.append((str(rel), "Q1", msg))
                errors.append(f"{rel}: [Q1] {msg}")
            else:
                prepush_backlog.append((str(rel), "Q1", msg))
                if not PRE_PUSH:
                    warnings.append(f"{rel}: [Q1] {msg} (pre-push backlog)")
        continue
    end = text.find("\n---", 4)
    if end == -1:
        errors.append(f"{rel}: frontmatter not closed")
        continue
    fm = text[4:end]
    for field in ("title:", "status:", "lang:", "sources:"):
        if not re.search(rf"^{field}", fm, re.M):
            warnings.append(f"{rel}: frontmatter missing {field[:-1]}")
    # reviewed.by 口徑（SCHEMA 2026-12-17）：(a)交叉查核寫明哪幾家
    # (b)編譯者簽核（誰+日期+開原文/編譯查核）；泛稱舊格式列警告。
    bym = re.search(r"^\s+by:\s*(.+)$", fm, re.M)
    if bym:
        by = bym.group(1)
        named = any(k in by for k in ("Claude","ChatGPT","Gemini","Grok","Perplexity"))
        signer = bool(re.search(r"20\d\d-\d\d-\d\d", by)) and any(k in by for k in ("查核","簽核","編譯","實測","核對"))
        if not (named or signer):
            warnings.append(f"{rel}: reviewed.by 未寫明查核家數或編譯者簽核格式（待補記，不編造）")
    def scalar(field):
        m = re.search(rf"^{field}:\s*([^\s#]+)", fm, re.M)
        return m.group(1) if m else None
    for field, vocab in (("status", STATUS), ("lang", LANG), ("type", TYPE)):
        v = scalar(field)
        if v and v not in vocab:
            errors.append(f"{rel}: {field} '{v}' not in SCHEMA vocabulary")
    def list_values(field):
        """Read an inline [a, b] list or a YAML block list for one field."""
        m = re.search(rf"^{field}:\s*\[([^\]]*)\]", fm, re.M)
        if m:
            return [x.strip().strip('"').strip("'")
                    for x in m.group(1).split(",") if x.strip()]
        m = re.search(rf"^{field}:\s*$", fm, re.M)
        if not m:
            return []
        values = []
        for line in fm[m.end():].splitlines():
            if re.match(r"^[A-Za-z_][\w-]*:", line):
                break
            item = re.match(r"^\s*-\s+([^\s#]+)", line)
            if item:
                values.append(item.group(1).strip('"').strip("'"))
        return values

    for c in list_values("categories"):
        if c not in CATEGORIES:
            errors.append(f"{rel}: category '{c}' not in SCHEMA vocabulary")
    for p in list_values("period_ids"):
        if p not in PERIOD_IDS:
            errors.append(f"{rel}: period_id '{p}' not in SCHEMA map vocabulary v1")

    # Sources are backlog warnings, aggregated per file. Parse every list
    # item regardless of which key comes first; the earlier title-first
    # pattern missed url-first objects and never checked for a missing
    # title, so it understated the known backfill backlog.
    src = re.search(r"^sources:[ \t]*(.*)$", fm, re.M)
    if src and src.group(1).strip() not in ("[]", ""):
        warnings.append(f"{rel}: sources is not a list of objects")
    elif src and src.group(1).strip() == "":
        block_lines = []
        for line in fm[src.end():].splitlines():
            if re.match(r"^[A-Za-z_][\w-]*:", line):
                break
            block_lines.append(line)
        items, current = [], None
        for line in block_lines:
            if re.match(r"^\s*-\s+", line):
                current = [line]
                items.append(current)
            elif current is not None:
                current.append(line)
        plain_urls = 0
        missing = Counter()
        for item_lines in items:
            item = "\n".join(item_lines)
            if re.match(r"^\s*-\s+https?://", item):
                plain_urls += 1
                continue
            fields = dict(re.findall(
                r"^\s*-?\s*(title|url|accessed|type|url_status|private_queue_id|public_scope|independent):\s*(.*?)\s*$",
                item, re.M))
            # 有意無 url（SCHEMA 2026-12-17）：url null/空 + url_status
            # withheld-private + private_queue_id 欄（可 null 待填）+
            # public_scope 齊全 = 有意登記，不報缺 url；否則漏填照報。
            _url = (fields.get("url") or "").strip('\"').strip("'")
            _intentional_no_url = (
                _url in ("", "null", "~")
                and (fields.get("url_status") or "").split("#")[0].strip() == "withheld-private"
                and "private_queue_id" in fields
                and bool(fields.get("public_scope")))
            for field in SOURCE_FIELDS:
                if field == "url" and _intentional_no_url:
                    continue
                if not fields.get(field) or fields.get(field) in ("null", "~", '\"\"'):
                    missing[field] += 1
            source_type = fields.get("type", "").strip('"').strip("'")
            if source_type and source_type not in SOURCE_TYPES:
                errors.append(
                    f"{rel}: source type '{source_type}' not in SCHEMA vocabulary")
        if plain_urls:
            warnings.append(
                f"{rel}: {plain_urls} source(s) still plain-URL format "
                "(backfill to objects)")
        if missing:
            detail = ", ".join(f"{field} x{missing[field]}"
                               for field in SOURCE_FIELDS if missing[field])
            warnings.append(f"{rel}: sources missing field(s): {detail}")
    m = re.search(r"^stale_after:\s*(\d{4}-\d{2}-\d{2})", fm, re.M)
    if m and datetime.date.fromisoformat(m.group(1)) < today:
        warnings.append(f"{rel}: stale_after {m.group(1)} expired")

    # Q1-Q21 pre-push L2 self-check (notes/ + guides/ entries).
    if rel.parts and rel.parts[0] in ("notes", "guides"):
        for code, msg in q_checks(rel, fm, text[end + 4:], scalar("status")):
            if code.endswith("W"):  # advisory, never hard
                if not PRE_PUSH or in_scope(rel):
                    warnings.append(f"{rel}: [{code}] {msg}")
            elif in_scope(rel):
                prepush_failures.append((str(rel), code, msg))
                errors.append(f"{rel}: [{code}] {msg}")
            else:
                prepush_backlog.append((str(rel), code, msg))
                if not PRE_PUSH:
                    warnings.append(f"{rel}: [{code}] {msg} (pre-push backlog)")

    # Knowledge-quality form warnings (SCHEMA v2.8.0, warn-only, notes/ only).
    # Main text excludes frontmatter and the 出處與回訪 / 附錄 / 相關 /
    # 編者思考 sections (Q18: editor thinking never counts as depth),
    # so appendix length never inflates main-text depth.
    if rel.parts and rel.parts[0] == "notes":
        body = text[end + 4:]
        main_parts, in_excluded = [], False
        for line in body.splitlines():
            heading = re.match(r"^#{1,6}\s+(.*)$", line)
            if heading:
                in_excluded = any(k in heading.group(1)
                                  for k in ("出處與回訪", "附錄", "相關", "編者思考"))
                if in_excluded:
                    continue
            if not in_excluded:
                main_parts.append(line)
        main_len = len(re.sub(r"\s", "", "\n".join(main_parts)))
        if main_len < 500:
            warnings.append(
                f"{rel}: quality: main text {main_len} chars (< 500 floor; "
                "L2 candidate suggests >= 1500)")
        if scalar("type") == "synthesis" and main_len < 300:
            warnings.append(
                f"{rel}: quality: type synthesis but main text only "
                f"{main_len} chars (< 300)")
        src_urls = re.findall(r"^\s*-?\s*url:\s*(\S+)", fm, re.M)
        if not src_urls:  # legacy plain-URL source items
            src_urls = re.findall(r"^\s*-\s+(https?://\S+)", fm, re.M)
        if len(src_urls) < 2:
            warnings.append(
                f"{rel}: quality: sources {len(src_urls)} (< 2 independent "
                "sources required)")
        if src_urls and all("facebook.com" in u for u in src_urls):
            warnings.append(
                f"{rel}: quality: Facebook-only sources "
                f"({len(src_urls)}); an institutional/original source is required")
        if not re.search(r"^#{1,6}\s+.*出處與回訪", body, re.M):
            warnings.append(f"{rel}: quality: missing 出處與回訪 section")
        if not re.search(r"^#{1,6}\s+.*附錄", body, re.M):
            warnings.append(
                f"{rel}: quality: missing 附錄 section "
                "(verification record / contradictions / unresolved)")

# Q13 stale_after 到期懸崖預警 (2026-12-17): 同日到期 >=5 篇列警告，
# 避免批次到期無人複查；另掃非條目檔規則洩漏 (SCHEMA/README/CHANGELOG
# 私人稱呼、扣留宣告)，舊版 EXEMPT 跳過全漏檢。
_stale_by_date = Counter()
for _md in md_files:
    _t = _md.read_text(encoding="utf-8", errors="replace")
    _m = re.search(r"^stale_after:\s*(\d{4}-\d{2}-\d{2})", _t, re.M)
    if _m:
        _stale_by_date[_m.group(1)] += 1
for _d, _n in sorted(_stale_by_date.items()):
    if _n >= 5:
        warnings.append(f"[Q13W] stale_after 到期懸崖：{_d} 同日到期 {_n} 篇，"
                        "須提前分批複查")
for _name in ("SCHEMA.md", "README.md", "CHANGELOG.md", "purpose.md", "index.md"):
    _f = ROOT / _name
    if not _f.exists():
        continue
    _t = _f.read_text(encoding="utf-8", errors="replace")
    if re.search(r"\bYEN\b", _t):
        warnings.append(f"{_name}: [Q12W] 規則檔出現私人稱呼 YEN（改角色名）")
    if re.search(r"扣留.{0,12}(未入|不入|存在)", _t):
        warnings.append(f"{_name}: [Q12W] 規則檔宣告扣留件存在（公開版應移除）")

# NotebookLM 鏡像分工檢查（防重工/漏列/一本超 50 來源；過期只 warning）
try:
    sys.path.insert(0, str(ROOT / "scripts"))
    from check_mirror_manifest import check as _mirror_check
    _m_errors, _m_warnings = _mirror_check()
    errors.extend(f"[mirror] {e}" for e in _m_errors)
    warnings.extend(f"[mirror] {w}" for w in _m_warnings)
except Exception as _e:  # 檢查器本身壞掉也要擋，不可靜默放行
    errors.append(f"[mirror] check_mirror_manifest 執行失敗: {_e}")

for w in warnings:
    print(f"::warning::{w}")
for e in errors:
    print(f"::error::{e}")
print(f"checked: {len(warnings)} warnings, {len(errors)} errors")
if PRE_PUSH:
    _scope_desc = "all entries" if scope is None else f"{len(scope)} scoped file(s)"
    _by_code = Counter(c for _, c, _ in prepush_failures)
    _files = len({f for f, _, _ in prepush_failures})
    if scope is not None and not any(
            x.split("/")[0] in ("notes", "guides") for x in scope):
        print("pre-push WARNING: scope contains no notes//guides/ entry; "
              "nothing was hard-checked (pass batch files explicitly)")
    print(f"pre-push L2 self-check ({_scope_desc}): "
          f"{'FAIL' if prepush_failures else 'PASS'} "
          f"{len(prepush_failures)} violation(s) in {_files} file(s) "
          f"{dict(sorted(_by_code.items()))}")
else:
    _by_code = Counter(c for _, c, _ in prepush_backlog)
    _files = len({f for f, _, _ in prepush_backlog})
    print(f"pre-push backlog (CI warn-only; hard FAIL only via --pre-push "
          f"on scoped batch files): {len(prepush_backlog)} violation(s) "
          f"in {_files} file(s) {dict(sorted(_by_code.items()))}")
sys.exit(1 if errors else 0)
