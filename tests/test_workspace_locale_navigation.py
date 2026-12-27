"""Verify locale continuity without Streamlit auth, tokens, or network calls."""
import ast
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock
from urllib.parse import urlsplit, urlunsplit, parse_qsl, urlencode
from locale_memory import sync_locale

ROOT = Path(__file__).resolve().parents[1]
DESTINATION = "https://intergalactic-motherboard.onrender.com/"
PENDING = {"cnh", "ctd", "nv", "rom"}


def literal(tree, name):
    return next(ast.literal_eval(n.value) for n in tree.body if isinstance(n, ast.Assign)
                and any(isinstance(t, ast.Name) and t.id == name for t in n.targets))


class WorkspaceLocaleNavigationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tree = ast.parse((ROOT / "network_language.py").read_text(encoding="utf-8"))
        cls.languages = literal(cls.tree, "LANGUAGES")
        cls.dictionary = literal(cls.tree, "TRANSLATIONS")

    def test_every_locale_and_public_return(self):
        self.assertEqual(len(self.languages), 71)
        self.assertEqual({c for c in self.languages if "Open Motherboard" not in self.dictionary[c]}, PENDING)
        st = SimpleNamespace(query_params={}, session_state={})
        env = dict(st=st, LANGUAGES=self.languages, TRANSLATIONS=self.dictionary,
                   _KEY="ns_network_language", urlsplit=urlsplit, urlunsplit=urlunsplit,
                   parse_qsl=parse_qsl, urlencode=urlencode)
        fn = [n for n in self.tree.body if isinstance(n, ast.FunctionDef) and n.name in ("language_url", "translate")]
        exec(compile(ast.Module(body=fn, type_ignores=[]), "<locale>", "exec"), env)
        for code in self.languages:
            with self.subTest(code=code):
                st.query_params = {"launch":"test-only", "project":"private-test-only"}
                st.session_state = {}
                bridge = Mock(return_value={"ok":True,"locale":code})
                sync_locale(st, bridge, self.languages)
                self.assertEqual(st.query_params["lang"], code)
                self.assertEqual(st.session_state["ns_network_language"], code)
                self.assertEqual(env["language_url"](DESTINATION), DESTINATION + "?lang=" + code)
                self.assertEqual(env["translate"]("Open Motherboard"),self.dictionary[code].get("Open Motherboard","Open Motherboard"))
                self.assertEqual(set(bridge.call_args.kwargs), {"action","locale","allowed","key","default"})
                self.assertEqual(bridge.call_args.kwargs["action"], "restore")

    def test_explicit_locale_wins_and_invalid_or_unavailable_is_safe(self):
        for returned in (None, {"ok":False,"locale":"he"}, {"ok":True,"locale":"invalid"},
                         {"ok":True,"locale":["he"]}, {"ok":True,"locale":"he"}):
            st = SimpleNamespace(query_params={"lang":"hy","launch":"test-only"}, session_state={})
            bridge=Mock(return_value=returned)
            sync_locale(st,bridge,self.languages)
            self.assertEqual(st.query_params, {"lang":"hy","launch":"test-only"})
            self.assertEqual(bridge.call_args.kwargs["action"],"remember")
            self.assertEqual(bridge.call_args.kwargs["locale"],"hy")
        for returned in (None, {"ok":False,"locale":"he"}, {"ok":True,"locale":"invalid"}, {"ok":True,"locale":["he"]}):
            st=SimpleNamespace(query_params={},session_state={})
            sync_locale(st,Mock(return_value=returned),self.languages)
            self.assertEqual(st.query_params,{})
        st=SimpleNamespace(query_params={},session_state={})
        sync_locale(st,Mock(side_effect=RuntimeError("component unavailable")),self.languages)
        self.assertEqual(st.query_params,{})
        st=SimpleNamespace(query_params={"lang":"invalid"},session_state={})
        sync_locale(st,Mock(return_value={"ok":True,"locale":"he"}),self.languages)
        self.assertEqual(st.query_params["lang"],"en")

    def test_return_link_and_sync_are_top_level(self):
        app=ast.parse((ROOT / "app.py").read_text(encoding="utf-8"))
        top=[n.value for n in app.body if isinstance(n,ast.Expr) and isinstance(n.value,ast.Call)]
        link=next(c for c in top if isinstance(c.func,ast.Attribute) and c.func.attr=="link_button"
                  and isinstance(c.args[0],ast.Call) and isinstance(c.args[0].args[0],ast.Constant)
                  and c.args[0].args[0].value=="Open Motherboard")
        self.assertEqual(ast.literal_eval(link.args[1].args[0]),DESTINATION)
        sync=next(c for c in top if isinstance(c.func,ast.Name) and c.func.id=="sync_locale")
        self.assertLess(sync.lineno,link.lineno)


if __name__ == "__main__":
    unittest.main()
