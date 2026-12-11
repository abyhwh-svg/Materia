import importlib.util
import sys
import types
import unittest
from pathlib import Path
from unittest.mock import patch

class IndependentWorkspaceTests(unittest.TestCase):
    def test_direct_project_query_never_requests_other_sites_or_full_records(self):
        with patch.dict(sys.modules,{"streamlit":types.ModuleType("streamlit"),"requests":types.ModuleType("requests")}):
            spec=importlib.util.spec_from_file_location("workspace_module",Path(__file__).resolve().parents[1]/"universal_account.py")
            module=importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
            query=module.independent_project_query()
            self.assertEqual(query["platform"],"eq.Materia")
            self.assertNotIn("*",query["select"])
            self.assertEqual(query["limit"],"100")
