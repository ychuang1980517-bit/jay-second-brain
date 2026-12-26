#!/usr/bin/env python3
"""NotebookLM 鏡像分工檢查：防重工、防漏、防一本塞爆。

分工（2026-12-26 維護者定）：台灣歷史文化（notes/taiwan-culture/）
由麻糬照歷史時期分本鏡像（已弄好，勿更動其分本）；其餘由阿文
照分類一類一本（ai-tools／ai-cli／cross-machine／taigi-production／
guides／second-brain-method），分類長大到 50 來源才開同類第二本。
每本上限 50 來源（免費版 100 本，用好 5,000 來源）。

真相是 mirror-manifest.json：每頁恰好一列，標 owner／notebook／
status（pending|mirrored）／mirrored_hash。CI 擋三件事：
1. repo 有頁、manifest 無列（漏分工）或 manifest 有列、repo 無頁（殭屍列）
2. 同頁重複列（兩邊重工）
3. 任一筆記本 >50 來源、或 owner 與分工規則不符
status=mirrored 但檔案 hash 已變 = 鏡像過期，列 warning 不擋 CI，
由每日 SYNC 依清單派工更新並回填 hash。
"""
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MANIFEST = ROOT / "mirror-manifest.json"
ROOT_DOCS = ("index.md", "SCHEMA.md", "purpose.md", "README.md", "CHANGELOG.md")
MAX_SOURCES = 50


def expected_owner(rel: str) -> str:
    return "mochi" if rel.startswith("notes/taiwan-culture/") else "arwen"


def expected_notebook(rel: str) -> str | None:
    """阿文分類一類一本；麻糬時期分本由麻糬定，回 None 不檢查。"""
    for prefix, nb in (("notes/ai-tools/", "ai-tools"),
                       ("notes/ai-cli/", "ai-cli"),
                       ("notes/cross-machine/", "cross-machine"),
                       ("guides/taigi-production/", "taigi-production"),
                       ("guides/", "guides")):
        if rel.startswith(prefix):
            return nb
    return None if rel.startswith("notes/taiwan-culture/") else "second-brain-method"


def repo_pages() -> list[str]:
    pages = [p.relative_to(ROOT).as_posix()
             for d in ("notes", "guides")
             for p in sorted((ROOT / d).rglob("*.md"))]
    pages += [d for d in ROOT_DOCS if (ROOT / d).exists()]
    return pages


def file_hash(rel: str) -> str:
    return hashlib.sha256((ROOT / rel).read_bytes()).hexdigest()[:16]


def check() -> tuple[list[str], list[str]]:
    errors, warnings = [], []
    if not MANIFEST.exists():
        return ["mirror-manifest.json 不存在"], warnings
    entries = json.loads(MANIFEST.read_text(encoding="utf-8"))["entries"]
    paths = [e["path"] for e in entries]
    for path, n in Counter(paths).items():
        if n > 1:
            errors.append(f"{path}: manifest 重複 {n} 列（重工）")
    pages = set(repo_pages())
    for path in sorted(pages - set(paths)):
        errors.append(f"{path}: 未列入 mirror-manifest（漏分工）")
    for path in sorted(set(paths) - pages):
        errors.append(f"{path}: manifest 有列但 repo 無此頁（殭屍列）")
    for nb, n in Counter(e["notebook"] for e in entries).items():
        if n > MAX_SOURCES:
            errors.append(f"筆記本 {nb}: {n} 來源 > {MAX_SOURCES} 上限")
    for e in entries:
        want = expected_owner(e["path"])
        if e["owner"] != want:
            errors.append(f"{e['path']}: owner={e['owner']}，分工規則應為 {want}")
        want_nb = expected_notebook(e["path"])
        if want_nb and not (e["notebook"] == want_nb
                            or e["notebook"].startswith(want_nb + "-")):
            errors.append(f"{e['path']}: notebook={e['notebook']}，分類應為 {want_nb}")
        if e.get("status") == "mirrored" and e["path"] in pages:
            if e.get("mirrored_hash") != file_hash(e["path"]):
                warnings.append(f"{e['path']}: 鏡像過期（{e['owner']}／{e['notebook']} 待更新）")
    return errors, warnings


def report() -> None:
    """互查清單：逐本列應有來源，對方開共享筆記本逐項打勾比對。"""
    entries = json.loads(MANIFEST.read_text(encoding="utf-8"))["entries"]
    for nb in sorted({e["notebook"] for e in entries}):
        rows = [e for e in entries if e["notebook"] == nb]
        print(f"\n## {nb}（owner={rows[0]['owner']}，{len(rows)} 來源）")
        for e in rows:
            print(f"- [{e['status']}] {e['path']}")


if __name__ == "__main__":
    if "--report" in sys.argv:
        report()
        sys.exit(0)
    errors, warnings = check()
    for w in warnings:
        print(f"::warning::{w}")
    for e in errors:
        print(f"::error::{e}")
    print(f"mirror manifest: {len(warnings)} stale, {len(errors)} errors")
    sys.exit(1 if errors else 0)
