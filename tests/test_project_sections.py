import pathlib
import sys
import types
import unittest
from contextlib import contextmanager
from unittest.mock import patch

class ResearchSectionsTests(unittest.TestCase):
    def test_categories_start_closed_and_quotes_are_separate(self):
        labels=[]
        outputs={}
        stack=[]
        @contextmanager
        def expander(name, expanded=False):
            self.assertFalse(expanded)
            labels.append(name)
            stack.append(name)
            try: yield
            finally: stack.pop()
        def record(value):
            outputs.setdefault(stack[-1] if stack else "project", []).append(str(value))
        fake=types.SimpleNamespace(expander=expander,text=record,caption=record,markdown=record)
        path=pathlib.Path(__file__).resolve().parents[1]/"project_sections_studio.py"
        ns={}
        with patch.dict(sys.modules, {"streamlit": fake}):
            exec(compile(path.read_text(), str(path), "exec"), ns)
        ns["render_project_summary"]({"materials":[{"material":"Aluminum","quantity_kg":5}],"project_data":{"connections":[{"name":"Test provider","quoted_cost":25,"currency":"USD"}],"budget":{"known_project_subtotal":25}}})
        self.assertEqual(labels,["Materials (1)","Connections (1)","Quotations (1 received)","Budget estimate","Studio"])
        self.assertIn("Test provider",outputs["Connections (1)"])
        self.assertNotIn("Quotation: USD 25.00",outputs["Connections (1)"])
        self.assertIn("Quotation: USD 25.00",outputs["Quotations (1 received)"])
        self.assertIn("Known subtotal: USD 25.00",outputs["Budget estimate"])
