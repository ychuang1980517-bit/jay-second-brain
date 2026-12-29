#!/usr/bin/env python3
"""check_docs Q14-Q18 成對測試（2026-12-29）：每項通過/失敗各一。
2026-12-29 擴充 1-b-5/1-b-6 五組：Q3 guides 豁免、Q16 定版句式、
Q17 只認明標公開（含 PR #140 回歸）、豁免收斂、節辨識與 #138 處置留痕。

跑法：python3 scripts/test_check_docs_q14q18.py
作法：暫存目錄組最小 repo（index/CHANGELOG 版本一致、鏡像 manifest
空清單），逐案寫一領 notes 條目跑 check_docs.py CI 模式，斷言
[Q14]-[Q18] 警告出現/不出現。CI 模式全庫警告不硬擋；pre-push scope
硬擋沿用 Q1-Q13 同一路由，不在此重測。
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
  level: L1
  fact_level: FU
  publishable: false
reviewed:
  by: 編譯者查核 2026-12-29
  signoff: pending
sources:
  - title: 公開來源
    url: https://example.org/a
    accessed: 2026-12-29
    type: article
    independent: true
{extra}---
"""
WITHHELD = """  - title: 線索來源
    url: null
    url_status: withheld-private
    private_queue_id: pq-test
    public_scope: unverified
    accessed: 2026-12-29
    type: article
    independent: false
"""
CLAIM_HEAD = """
## 附錄：claim 對帳

| # | claim | 列型 | 定位 | sources | F 等級 | 裁決 |
|---|---|---|---|---|---|---|
"""


def run_case(body, extra="", rel="notes/test-entry.md"):
    tmp = Path(tempfile.mkdtemp())
    try:
        (tmp / "scripts").mkdir()
        for name in ("check_docs.py", "check_mirror_manifest.py"):
            shutil.copy(SCRIPTS / name, tmp / "scripts" / name)
        (tmp / "index.md").write_text("# index\n版本：v0.0.1\n", encoding="utf-8")
        (tmp / "CHANGELOG.md").write_text("## v0.0.1\n", encoding="utf-8")
        (tmp / "mirror-manifest.json").write_text('{"entries": []}', encoding="utf-8")
        entry = tmp / rel
        entry.parent.mkdir()
        entry.write_text(FM.format(extra=extra) + body, encoding="utf-8")
        r = subprocess.run([sys.executable, str(tmp / "scripts" / "check_docs.py")],
                           capture_output=True, text=True)
        return r.stdout + r.stderr
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


class Q14Q18(unittest.TestCase):
    def test_q14_attribution_without_locator_fails(self):
        out = run_case(CLAIM_HEAD + "| 1 | 作者主張某事 | 歸屬 | — | S1 | FU | 主文 |\n")
        self.assertIn("[Q14]", out)

    def test_q14_attribution_with_locator_passes(self):
        out = run_case(CLAIM_HEAD + "| 1 | 作者主張某事 | 歸屬 | 第三章，書頁 40 | S1 | FU | 主文 |\n")
        self.assertNotIn("[Q14]", out)

    def test_q15_inference_row_in_claim_table_fails(self):
        out = run_case(CLAIM_HEAD + "| 1 | 猜測某事 | 推論 | — | S1 | F3 | 主文 |\n")
        self.assertIn("[Q15]", out)

    def test_q15_fact_row_passes(self):
        out = run_case(CLAIM_HEAD + "| 1 | 某事發生 | 事實 | — | S1 | FU | 附錄 |\n")
        self.assertNotIn("[Q15]", out)

    def test_q16_comment_section_without_markers_fails(self):
        out = run_case("\n## 附錄：留言精華\n\n留言者 A 說了某事。\n")
        self.assertIn("[Q16]", out)

    def test_q16_comment_section_with_markers_passes(self):
        out = run_case("\n## 附錄：留言精華\n\n文章公開範圍：公開；事實核實狀態：未核實（主張層）。留言者 A 說了某事。\n")
        self.assertNotIn("[Q16]", out)

    def test_q16_no_comments_exempt(self):
        out = run_case("\n## 附錄：留言精華\n\n本來源為書籍，無留言系統，免做留言精華。\n")
        self.assertNotIn("[Q16]", out)

    def test_q17_withheld_comment_summary_unmarked_fails(self):
        out = run_case("\n## 附錄：留言精華\n\n事實未核實，主張層。留言者 A 說了某事。\n",
                       extra=WITHHELD)
        self.assertIn("[Q17]", out)

    def test_q17_public_article_marked_passes(self):
        out = run_case("\n## 附錄：留言精華\n\n文章公開範圍：公開；事實核實狀態：未核實（主張層）。留言者 A 說了某事。\n",
                       extra=WITHHELD)
        self.assertNotIn("[Q17]", out)

    def test_q18_editor_thinking_without_marker_fails(self):
        out = run_case("\n## 編者思考\n\n我覺得可能是這樣。\n")
        self.assertIn("[Q18]", out)

    def test_q18_editor_thinking_with_marker_passes(self):
        out = run_case("\n## 編者思考（推論）\n\n我覺得可能是這樣。\n")
        self.assertNotIn("[Q18]", out)


class Q3GuidesQ16Q17Convergence(unittest.TestCase):
    # 1-b-5 Q3: guides exempt by directory, notes not, wording repo-wide
    def test_q3_guides_without_table_passes(self):
        out = run_case("\n## 方法\n\n照步驟做。\n", rel="guides/test-guide.md")
        self.assertNotIn("[Q3]", out)

    def test_q3_notes_without_table_fails(self):
        out = run_case("\n## 主文\n\n某事發生。\n")
        self.assertIn("[Q3]", out)

    def test_q3_guides_coverage_wording_still_fails(self):
        out = run_case("\n## 方法\n\nclaim 覆蓋率 100%。\n",
                       rel="guides/test-guide.md")
        self.assertIn("[Q3]", out)

    # 1-b-6 Q16: fixed sentences pass, legacy wording only Q16W
    def test_q16_legacy_wording_warns_not_fails(self):
        out = run_case("\n## 附錄：留言精華\n\n公開文章留言，事實未核實，主張層。留言者 A 說了某事。\n")
        self.assertIn("[Q16W]", out)
        self.assertNotIn("[Q16]", out.replace("[Q16W]", ""))

    # 1-b-6 Q17: narrative wording is not a marker (PR #140 regression)
    def test_q17_public_source_followup_wording_fails(self):
        out = run_case("\n## 附錄：留言精華\n\n公開來源補查待辦，事實未核實。留言者 A 說了某事。\n",
                       extra=WITHHELD)
        self.assertIn("[Q17]", out)

    # exemption convergence: head marker + no substance passes,
    # mid-section marker with summary substance fails
    def test_exempt_head_marker_no_substance_passes(self):
        out = run_case("\n## 附錄：留言精華\n\n無留言，免做留言節。\n",
                       extra=WITHHELD)
        self.assertNotIn("[Q16]", out)
        self.assertNotIn("[Q17]", out)

    def test_exempt_midsection_with_summary_fails(self):
        filler = "背景敘述。" * 80
        out = run_case("\n## 附錄：留言精華\n\n" + filler +
                       "\n免做留言。留言者 A 說了某事。\n")
        self.assertIn("[Q16]", out)

    # section recognition + disposition trace (#138 fixed form)
    def test_section_title_comment_summary_is_checked(self):
        out = run_case("\n## 附錄 E 留言摘要\n\n留言者 A 說了某事。\n")
        self.assertIn("[Q16]", out)

    def test_section_title_records_not_checked(self):
        out = run_case("\n## 附錄：查證紀錄\n\n查過公開來源，留言者 A 的說法未採。\n")
        self.assertNotIn("[Q16]", out)
        self.assertNotIn("[Q17]", out)

    def test_disposition_trace_section_passes(self):
        out = run_case("\n### 附錄 E 留言精華（公開版免做留言摘要）\n\n"
                       "文章公開範圍：未核實（withheld）；事實核實狀態：未核實"
                       "（主張層，FU）。原留言摘要已全數移入私人保存，公開版"
                       "無留言摘要，免做留言節。此留痕不含留言內容。\n",
                       extra=WITHHELD)
        self.assertNotIn("[Q16]", out)
        self.assertNotIn("[Q17]", out)


if __name__ == "__main__":
    unittest.main(verbosity=2)
