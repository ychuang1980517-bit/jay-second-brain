#!/usr/bin/env python3
"""check_docs Q19/Q20/Q21 成對測試（2026-12-30 自動化閘門提前糾正）。

跑法：python3 scripts/test_check_docs_q19q21.py
作法同 test_check_docs_q3q9.py：暫存目錄組最小 repo，逐案寫一領
條目跑 check_docs.py CI 模式，斷言 [Q19]/[Q20]/[Q21] 警告出現/不出現。
每項規則通過/失敗各一案。
Q19 frontmatter YAML 縮排（奇數空格）；Q20 index 覆蓋；
Q21 sources 標 public_scope: public 卻缺 url。
"""
import shutil, subprocess, sys, tempfile, unittest
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent
FM = """---
title: 測試條目
status: draft
lang: zh-TW
type: concept
categories: [method]
quality:
{indent}level: L1
{indent}fact_level: FU
{indent}publishable: false
reviewed:
  by: 編譯者查核 2026-12-30
  signoff: pending
sources:
  - title: 公開來源
{url_line}    accessed: 2026-12-30
    type: article
    independent: true
    public_scope: public
---
"""
BODY = """
# 測試條目

某事發生（主張層，轉述等級 FU）。

## 附錄：claim 對帳

| claim | 來源編號 | 事實等級 |
|---|---|---|
| 某事發生 | S1 | FU |
"""


def run_case(indent="  ", url_line="    url: https://example.org/a\n",
             index_row=True):
    tmp = Path(tempfile.mkdtemp())
    try:
        (tmp / "scripts").mkdir()
        for name in ("check_docs.py", "check_mirror_manifest.py"):
            shutil.copy(SCRIPTS / name, tmp / "scripts" / name)
        row = ("| 1 | 測試條目 | `notes/test-entry.md` | 公開 draft |\n"
               if index_row else "")
        (tmp / "index.md").write_text(
            "# index\n版本：v0.0.1\n\n| # | 標題 | 路徑 | 狀態 |\n"
            "|---|---|---|---|\n" + row, encoding="utf-8")
        (tmp / "CHANGELOG.md").write_text("## v0.0.1\n", encoding="utf-8")
        (tmp / "mirror-manifest.json").write_text(
            '{"entries": []}', encoding="utf-8")
        entry = tmp / "notes" / "test-entry.md"
        entry.parent.mkdir(parents=True)
        entry.write_text(FM.format(indent=indent, url_line=url_line) + BODY,
                         encoding="utf-8")
        r = subprocess.run(
            [sys.executable, str(tmp / "scripts" / "check_docs.py")],
            capture_output=True, text=True)
        return r.stdout + r.stderr
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


class Q19YamlIndent(unittest.TestCase):
    def test_two_space_indent_passes(self):
        self.assertNotIn("[Q19]", run_case(indent="  "))

    def test_one_space_indent_fails(self):
        self.assertIn("[Q19]", run_case(indent=" "))


class Q20IndexCoverage(unittest.TestCase):
    def test_listed_in_index_passes(self):
        self.assertNotIn("[Q20]", run_case(index_row=True))

    def test_missing_from_index_fails(self):
        self.assertIn("[Q20]", run_case(index_row=False))


class Q21PublicSourceUrl(unittest.TestCase):
    def test_public_with_url_passes(self):
        self.assertNotIn("[Q21]", run_case())

    def test_public_without_url_fails(self):
        self.assertIn("[Q21]", run_case(url_line=""))


if __name__ == "__main__":
    unittest.main(verbosity=2)
