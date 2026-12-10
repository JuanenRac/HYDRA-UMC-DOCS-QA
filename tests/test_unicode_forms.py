# =============================================================================
# HYDRA-UMC-DOCS-QA - tests/test_unicode_forms.py
# Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>
# GPL-3.0-or-later - see LICENSE
# =============================================================================
"""A word is the same word however its characters were written."""
from __future__ import annotations

import unicodedata
import unittest

from hydra_umc_docs_qa.index import tokenize


class UnicodeFormTests(unittest.TestCase):
    def same(self, written: str, typed: str) -> None:
        self.assertEqual(tokenize(written), tokenize(typed), f"{written!r} and {typed!r}")
        self.assertTrue(tokenize(typed))

    def test_accents_written_as_a_letter_and_a_mark(self) -> None:
        for word in ("calibración", "configuração", "réglage", "Öffnung", "più"):
            with self.subTest(word=word):
                self.same(unicodedata.normalize("NFD", word), word)

    def test_a_ligature_of_a_pdf(self) -> None:
        self.same("con\ufb01guration", "configuration")

    def test_full_width_letters_and_half_width_kana(self) -> None:
        self.same("\uff28\uff39\uff24\uff32\uff21", "HYDRA")
        self.same("\uff77\uff6c\uff98\uff8c\uff9e\uff9a\uff70\uff7c\uff6e\uff9d", "キャリブレーション")

    def test_case_beyond_lower(self) -> None:
        self.same("STRASSE", "Straße")


if __name__ == "__main__":
    unittest.main()
