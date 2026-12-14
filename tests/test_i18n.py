"""Tests for stable, presentation-only English / Indonesian localization."""
import unittest
from unittest.mock import patch

import i18n
import settings_model


class LocalizationTests(unittest.TestCase):
    def test_english_is_unchanged(self):
        source = "Explore courses"
        self.assertEqual(i18n.translate_text(source, "English"), source)

    def test_indonesian_translates_known_interface_copy(self):
        self.assertEqual(
            i18n.translate_text("Explore courses", "Bahasa Indonesia"),
            "Jelajahi mata pelajaran",
        )

    def test_unknown_copy_falls_back_to_original(self):
        source = "New experimental interface notice"
        self.assertEqual(i18n.translate_text(source, "Bahasa Indonesia"), source)

    def test_new_ui_copy_has_indonesian_translations(self):
        self.assertEqual(i18n.translate_text("Learning summary", "id"), "Ringkasan pembelajaran")
        self.assertEqual(i18n.translate_text("Generate learning summary", "id"), "Buat ringkasan pembelajaran")
        self.assertEqual(
            i18n.translate_text(
                "Your draft saves automatically after each change reaches Vocogni. Wait for the saved confirmation before refreshing or closing this page.",
                "id",
            ),
            "Draf jawaban disimpan otomatis setelah perubahan diterima oleh Vocogni. Tunggu konfirmasi bahwa data telah tersimpan sebelum memuat ulang atau menutup halaman ini.",
        )

    def test_markdown_and_html_structure_is_preserved(self):
        source = "<h4>Your results</h4>"
        self.assertEqual(
            i18n.translate_text(source, "Bahasa Indonesia"),
            "<h4>Hasil Anda</h4>",
        )

    def test_non_string_values_are_not_mutated(self):
        self.assertEqual(i18n.translate_text(["English", "Bahasa Indonesia"], "id"),
                         ["English", "Bahasa Indonesia"])
        self.assertEqual(i18n.translate_text(None, "id"), None)

    def test_language_setting_is_backward_compatible(self):
        self.assertEqual(settings_model.DEFAULT_SETTINGS["language"], "English")
        self.assertEqual(settings_model.safe_value("language", "Bahasa Indonesia"),
                         "Bahasa Indonesia")
        self.assertEqual(settings_model.safe_value("language", "unsupported"),
                         "English")

    def test_word_boundaries_prevent_partial_word_rewrites(self):
        self.assertEqual(i18n.translate_text("small", "id"), "small")
        self.assertEqual(i18n.translate_text("alloy", "id"), "alloy")

    def test_legacy_settings_without_language_keep_english_default(self):
        legacy = {"appearance": "Light", "text_size": "Medium"}
        self.assertEqual(legacy.get("language", settings_model.DEFAULT_SETTINGS["language"]),
                         "English")


    def test_course_catalogue_is_loaded_without_mutating_math_content(self):
        source = "A fraction represents an amount relative to one whole (or a group treated as the whole)."
        self.assertEqual(
            i18n.translate_text(source, "Bahasa Indonesia"),
            "Pecahan menyatakan suatu jumlah dibandingkan dengan satu keseluruhan (atau suatu kelompok yang dianggap sebagai keseluruhan).",
        )
        self.assertEqual(
            i18n.translate_text("Chemical Formulae and Equations", "Bahasa Indonesia"),
            "Rumus Kimia dan Persamaan Reaksi",
        )


    def test_expanded_interface_catalogue_is_loaded(self):
        self.assertEqual(
            i18n.translate_text("Review your practice, spot recurring mistakes, and choose a useful next step.", "id"),
            "Tinjau latihan Anda, kenali kesalahan yang sering berulang, lalu tentukan langkah belajar berikutnya.",
        )
        self.assertEqual(
            i18n.translate_text("Learning Rhythm", "id"),
            "Ritme Belajar",
        )
        self.assertEqual(
            i18n.translate_text("Understand · Practice · Progress", "id"),
            "Pahami · Latih · Pantau kemajuan",
        )
        self.assertEqual(
            i18n.translate_text("Show more activity details", "id"),
            "Tampilkan detail aktivitas lainnya",
        )
        self.assertEqual(
            i18n.translate_text("Practice accuracy", "id"),
            "Akurasi latihan",
        )
        self.assertEqual(
            i18n.translate_text("No courses found", "id"),
            "Tidak ada mata pelajaran yang ditemukan.",
        )
        self.assertEqual(
            i18n.translate_text("Clear a filter or try a different search.", "id"),
            "Hapus salah satu filter atau coba kata pencarian lain.",
        )
        self.assertEqual(
            i18n.translate_text("02 · PRACTICE", "id"),
            "02 · LATIHAN",
        )
        self.assertEqual(
            i18n.translate_text("Personalized Progress recommendations are off. Your ordinary course progress remains available.", "id"),
            "Rekomendasi personal pada halaman Kemajuan sedang dinonaktifkan. Ringkasan kemajuan mata pelajaran tetap tersedia.",
        )

    def test_interface_catalogue_is_valid_and_nonempty(self):
        from pathlib import Path
        import json

        catalogue = json.loads(
            (Path(i18n.__file__).resolve().parent / "interface_locales" / "id.json").read_text(encoding="utf-8")
        )
        self.assertGreaterEqual(len(catalogue), 300)
        self.assertTrue(all(isinstance(k, str) and isinstance(v, str) and v for k, v in catalogue.items()))

    def test_choice_labels_are_translated_but_returned_option_values_are_unchanged(self):
        class FakeStreamlit:
            def selectbox(self, label, options, **kwargs):
                self.label = label
                self.options = options
                formatter = kwargs.get("format_func", str)
                self.visible_options = [formatter(value) for value in options]
                return options[1]

        fake = FakeStreamlit()
        with patch("i18n.current_language", return_value="id"):
            wrapped = i18n._LocalizedStreamlit(fake)
            selected = wrapped.selectbox(
                "Language",
                ["English", "Bahasa Indonesia"],
                key="internal-language-key",
            )

        self.assertEqual(fake.label, "Bahasa")
        self.assertEqual(fake.options, ["English", "Bahasa Indonesia"])
        self.assertEqual(fake.visible_options, ["Bahasa Inggris", "Bahasa Indonesia"])
        self.assertEqual(selected, "Bahasa Indonesia")


if __name__ == "__main__":
    unittest.main()
