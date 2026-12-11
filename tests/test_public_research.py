import ast
import unittest
from pathlib import Path

class PublicResearchTests(unittest.TestCase):
    def test_no_account_gate_or_private_project_fetch(self):
        source=(Path(__file__).resolve().parents[1]/"app.py").read_text()
        tree=ast.parse(source)
        attrs={ast.unparse(n) for n in ast.walk(tree) if isinstance(n,ast.Attribute)}
        for name in ("st.user","st.login","st.logout","universal_account.display_user_projects"):
            self.assertNotIn(name,attrs)
        self.assertNotIn("import universal_account",source)
    def test_research_navigation_retained(self):
        source=(Path(__file__).resolve().parents[1]/"app.py").read_text()
        for label in ("Scientific laboratories","Global Materials Atlas","USGS Resource Intelligence"):
            self.assertIn(label,source)
