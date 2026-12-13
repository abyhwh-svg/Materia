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
        self.assertIn('os.environ.get("MATERIA_ACCOUNT_ENABLED") != "1"',account)
        self.assertIn("if not st.user.is_logged_in:",account)
        self.assertIn('if st.button("Have an account? Log in"',account)
    def test_research_navigation_retained(self):
        source=(Path(__file__).resolve().parents[1]/"app.py").read_text()
        for label in ("Scientific laboratories","Global Materials Atlas","USGS Resource Intelligence"):
            self.assertIn(label,source)
