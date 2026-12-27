"""Regression checks for the Materia quantum matter and light locale expansion."""
import ast
import json
import unittest
from pathlib import Path
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parents[1]
LOCALES = ("mn", "nb", "lt", "be", "ka", "az", "es", "pt", "fr", "de", "ja", "zh", "ar", "hi", "zh-Hant", "he", "hy", "ko", "ru", "uk", "my", "fa", "it", "el", "ro", "sv", "pl", "lv", "af", "tr", "ur", "bn", "ne", "mr", "gu", "pa", "ta", "te", "kn", "ml", "si", "th", "km", "vi", "tl", "lo", "am", "sw", "so", "ig", "yo", "zu", "xh", "rw", "uz", "tk", "kk", "ky", "tt", "crh", "ps", "ti")
LEGACY_LOCALES = LOCALES
LOCALES += ("nan", "sm", "jam", "pdc")
# The correct French and German term for this scientific label is identical to English.
SHARED_SCIENTIFIC_TERMS = {("fr", "Phase (rad)"), ("de", "Phase (rad)")}


def literal_assignment(tree, name):
    for node in tree.body:
        if isinstance(node, ast.Assign) and any(isinstance(target, ast.Name) and target.id == name for target in node.targets):
            return ast.literal_eval(node.value)
    raise AssertionError(f"Missing {name}")


class QuantumLanguageTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tree = ast.parse((ROOT / "network_language.py").read_text(encoding="utf-8"))
        cls.base = literal_assignment(cls.tree, "TRANSLATIONS")
        cls.languages = literal_assignment(cls.tree, "LANGUAGES")
        cls.effective = {code: entries.copy() for code, entries in cls.base.items()}
        app = ast.parse((ROOT / "app.py").read_text(encoding="utf-8"))
        # The entrypoint layers contextual display terms over the bundled dictionary.
        for name in ("_MATERIA_DISPLAY_TERMS", "_MATERIA_RESULT_TERMS", "_MATERIA_LAB_TERMS"):
            for code, entries in literal_assignment(app, name).items():
                target = cls.effective[code]
                for key, value in entries.items():
                    english = cls.effective["en"].get(key, key)
                    if code == "en" or value not in (key, english) or target.get(key, key) in (key, english):
                        target[key] = value
        cls.ui = ast.parse((ROOT / "quantum_shuttle_ui.py").read_text(encoding="utf-8"))

    def test_actual_materia_quantum_interface_labels_have_translations(self):
        labels = set()
        for method in self.ui.body:
            if not isinstance(method, ast.FunctionDef) or method.name not in {"render_materia", "bec_panel", "photon_panel"}:
                continue
            for call in ast.walk(method):
                if not isinstance(call, ast.Call):
                    continue
                if isinstance(call.func, ast.Name) and call.func.id == "t" and call.args:
                    value = call.args[0]
                    if isinstance(value, ast.Constant) and isinstance(value.value, str):
                        labels.add(value.value)
                    elif isinstance(value, ast.IfExp):
                        labels.update((ast.literal_eval(value.body), ast.literal_eval(value.orelse)))
                if isinstance(call.func, ast.Name) and call.func.id == "line_chart":
                    for item in call.args[1].elts:
                        labels.add(ast.literal_eval(item.elts[0]))
                    labels.update((ast.literal_eval(call.args[2]), ast.literal_eval(call.args[3])))
                if isinstance(call.func, ast.Attribute) and call.func.attr == "radio":
                    labels.update(ast.literal_eval(call.args[1]))
        self.assertEqual(len(labels), 39)
        self.assertEqual(labels, set(literal_assignment(self.tree, "QUANTUM_LABELS")))
        review = json.loads((ROOT / "docs/quantum-locale-review.json").read_text(encoding="utf-8"))
        self.assertEqual(set(review["source_labels"]), labels)
        self.assertEqual(set(review["status"]["draft"]), set(LOCALES))
        self.assertEqual(set(review["status"]["priority_dialect_review"]), {"nan", "sm", "jam", "pdc"})
        self.assertEqual(set(review["status"]["awaiting_translation"]), {"cnh", "ctd", "nv", "rom"})
        self.assertEqual(len(self.languages), 71)
        self.assertEqual(set(self.languages), set(self.base))
        for code in LOCALES:
            for label in labels:
                with self.subTest(locale=code, label=label):
                    self.assertEqual(self.effective["en"].get(label), label)
                    translated = self.effective[code].get(label)
                    self.assertTrue(translated and translated.strip())
                    self.assertIn(label, self.base[code])
                    if (code, label) not in SHARED_SCIENTIFIC_TERMS:
                        self.assertNotEqual(translated, label)
                    self.assertEqual(translated, self.base[code][label])
        # Preserve the previously verified legacy labels; the draft locales still have broader localization gaps.
        for code in LEGACY_LOCALES:
            for label in ("Scientific laboratories", "Global Materials Atlas", "Quantum Laboratory", "Temperature screening does not confirm quantum locking."):
                self.assertNotEqual(self.effective[code].get(label, label), label)

        draft = literal_assignment(self.tree, "QUANTUM_DRAFT_LOCALES")
        pending = literal_assignment(self.tree, "QUANTUM_PENDING_LOCALES")
        self.assertEqual(set(draft), {"nan", "sm", "jam", "pdc"})
        self.assertEqual(set(pending), {"cnh", "ctd", "nv", "rom"})
        self.assertEqual(set(self.languages) - set(LOCALES) - {"en"}, set(pending))
        for code in pending:
            for label in labels:
                self.assertNotIn(label, self.base[code])
                self.assertEqual(self.effective[code].get(label, label), label)

    def test_quantum_translation_status_distinguishes_drafts_and_missing_locales(self):
        method = next(node for node in self.tree.body if isinstance(node, ast.FunctionDef) and node.name == "quantum_translation_status")
        st = SimpleNamespace(query_params={}, session_state={})
        env = dict(st=st, _KEY="ns_network_language",
                   LANGUAGES=self.languages, TRANSLATIONS=self.base,
                   QUANTUM_LABELS=literal_assignment(self.tree, "QUANTUM_LABELS"),
                   QUANTUM_DRAFT_LOCALES=literal_assignment(self.tree, "QUANTUM_DRAFT_LOCALES"),
                   QUANTUM_PENDING_LOCALES=literal_assignment(self.tree, "QUANTUM_PENDING_LOCALES"))
        exec(compile(ast.Module(body=[method], type_ignores=[]), "<review>", "exec"), env)
        for code in env["QUANTUM_PENDING_LOCALES"]:
            st.query_params["lang"] = code
            self.assertIn("0/39", env["quantum_translation_status"]())
            self.assertIn("shown in English", env["quantum_translation_status"]())
        for code in LOCALES:
            st.query_params["lang"] = code
            self.assertIn("39/39", env["quantum_translation_status"]())
            self.assertIn("draft translations", env["quantum_translation_status"]())
        for code in ("en", "invalid-locale"):
            st.query_params["lang"] = code
            self.assertIsNone(env["quantum_translation_status"]())
        st.query_params.clear()
        st.session_state["ns_network_language"] = "nv"
        self.assertIn("shown in English", env["quantum_translation_status"]())
        self.assertIn("st.info(quantum_locale_status)", (ROOT / "app.py").read_text(encoding="utf-8"))

    def test_scientific_units_are_preserved_in_all_expanded_locales(self):
        labels = {
            "Acceleration along measurement axis (µm/s²)": "µm/s²",
            "Pulse separation (ms)": "ms",
            "Phase (rad)": "rad",
            "Wrapped phase (rad)": "rad",
            "Ideal shot-noise scale (m/s²)": "m/s²",
        }
        for code in LOCALES:
            for label, unit in labels.items():
                with self.subTest(code=code, label=label):
                    self.assertIn(unit, self.base[code][label])

    def test_locale_selection_and_source_data_fallback(self):
        from urllib.parse import urlsplit, urlunsplit, parse_qsl, urlencode
        functions = [node for node in self.tree.body if isinstance(node, ast.FunctionDef) and node.name in ("translate", "language_url", "_remember")]
        st = SimpleNamespace(query_params={}, session_state={})
        env = dict(st=st, LANGUAGES=self.languages, TRANSLATIONS=self.base,
                   _KEY="ns_network_language", urlsplit=urlsplit, urlunsplit=urlunsplit,
                   parse_qsl=parse_qsl, urlencode=urlencode)
        exec(compile(ast.Module(body=functions, type_ignores=[]), "<locale>", "exec"), env)
        for code in LOCALES:
            st.session_state["selected_test"] = code
            env["_remember"]("selected_test")
            self.assertEqual(st.query_params["lang"], code)
            self.assertEqual(env["translate"]("Bose–Einstein condensate"), self.base[code]["Bose–Einstein condensate"])
            self.assertEqual(env["translate"](9.81), 9.81)
            self.assertIs(env["translate"](False), False)
            self.assertEqual(env["translate"]("canonical_source_id"), "canonical_source_id")
            self.assertEqual(env["language_url"]("https://example.invalid/?source=quantum#lab"), f"https://example.invalid/?source=quantum&lang={code}#lab")
        st.query_params["lang"] = "en"
        self.assertEqual(env["translate"]("Quantum matter and light"), "Quantum matter and light")


if __name__ == "__main__":
    unittest.main()
