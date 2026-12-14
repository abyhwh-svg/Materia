import ast
import unittest
from pathlib import Path

class PublicResearchTests(unittest.TestCase):
    def test_no_account_gate(self):
        root=Path(__file__).resolve().parents[1]
        source=(root/"app.py").read_text()
        tree=ast.parse(source)
        attrs={ast.unparse(n) for n in ast.walk(tree) if isinstance(n,ast.Attribute)}
        for name in ("st.user","st.login","st.logout","st.stop"):
            self.assertNotIn(name,attrs)
        self.assertIn("universal_account.render_optional_account()",source)
        account=(root/"universal_account.py").read_text()
        self.assertIn("if not account_enabled():",account)
        self.assertIn('st.secrets.get("MATERIA_ACCOUNT_ENABLED"',account)
        self.assertIn("if not st.user.is_logged_in:",account)
        self.assertIn('if st.button("Have an account? Log in"',account)
    def test_research_navigation_retained(self):
        source=(Path(__file__).resolve().parents[1]/"app.py").read_text()
        for label in ("Scientific laboratories","Global Materials Atlas","USGS Resource Intelligence"):
            self.assertIn(label,source)

    def test_activation_reads_cloud_secret_and_defaults_off(self):
        from types import SimpleNamespace
        root=Path(__file__).resolve().parents[1]
        tree=ast.parse((root/"universal_account.py").read_text())
        fn=next(n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=="account_enabled")
        env={"st":SimpleNamespace(secrets={"MATERIA_ACCOUNT_ENABLED":"1"}),"os":SimpleNamespace(environ={})}
        exec(compile(ast.Module(body=[fn],type_ignores=[]),"<activation>","exec"),env)
        self.assertTrue(env["account_enabled"]())
        env["st"].secrets={}
        self.assertFalse(env["account_enabled"]())
        env["os"].environ["MATERIA_ACCOUNT_ENABLED"]="1"
        self.assertTrue(env["account_enabled"]())
        env["st"].secrets={"MATERIA_ACCOUNT_ENABLED":"0"}
        self.assertFalse(env["account_enabled"]())
