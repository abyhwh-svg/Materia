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
        self.assertIn('if st.button(_account_entry_label("Have an account? Log in", "Log in")',account)
    def test_research_navigation_retained(self):
        source=(Path(__file__).resolve().parents[1]/"app.py").read_text()
        for label in ("Scientific laboratories","Global Materials Atlas","USGS Resource Intelligence"):
            self.assertIn(label,source)

    def test_activation_reads_cloud_secret_and_defaults_off(self):
        from types import SimpleNamespace
        root=Path(__file__).resolve().parents[1]
        tree=ast.parse((root/"universal_account.py").read_text())
        fns=[n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name in ("account_enabled","account_setup_status")]
        url="https://jrlxluvsmljcpvxuhgfd.supabase.co"
        auth={"redirect_uri":"https://materia-global.streamlit.app/oauth2callback","cookie_secret":"dummy-cookie","client_id":"dummy-id","client_secret":"dummy-secret","server_metadata_url":url+"/auth/v1/.well-known/openid-configuration"}
        env={"PROJECT_URL":url,"st":SimpleNamespace(secrets={"MATERIA_ACCOUNT_ENABLED":"1","auth":auth}),"os":SimpleNamespace(environ={})}
        exec(compile(ast.Module(body=fns,type_ignores=[]),"<activation>","exec"),env)
        self.assertTrue(env["account_enabled"]())
        env["st"].secrets={"auth":auth}
        self.assertTrue(env["account_enabled"]())
        env["st"].secrets["MATERIA_ACCOUNT_ENABLED"]="0"
        self.assertFalse(env["account_enabled"]())
        env["st"].secrets={"MATERIA_ACCOUNT_ENABLED":"1"}
        self.assertFalse(env["account_enabled"]())
        env["st"].secrets={}
        self.assertFalse(env["account_enabled"]())
        env["st"].secrets={"auth":dict(auth,server_metadata_url="https://other.example")}
        self.assertFalse(env["account_enabled"]())
        env["st"].secrets={"auth":dict(auth,client_secret="REPLACE_WITH_SECRET")}
        self.assertFalse(env["account_enabled"]())
        env["st"].secrets={"auth":auth}
        env["os"].environ["MATERIA_ACCOUNT_ENABLED"]="0"
        self.assertFalse(env["account_enabled"]())

    def test_diagnostic_never_logs_secrets(self):
        import logging
        from types import SimpleNamespace
        root=Path(__file__).resolve().parents[1]
        tree=ast.parse((root/"universal_account.py").read_text())
        fns=[n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name in ("account_enabled","account_setup_status","log_account_setup")]
        env={"PROJECT_URL":"https://jrlxluvsmljcpvxuhgfd.supabase.co","__name__":"materia_test","logging":logging,"st":SimpleNamespace(secrets={"MATERIA_ACCOUNT_ENABLED":"0","auth":{"client_secret":"DO_NOT_LOG"}}),"os":SimpleNamespace(environ={})}
        exec(compile(ast.Module(body=fns,type_ignores=[]),"<diagnostic>","exec"),env)
        with self.assertLogs("materia_test",level="WARNING") as captured:
            env["log_account_setup"]()
        output=" ".join(captured.output)
        self.assertIn("activation=not enabled; auth fields=incomplete",output)
        self.assertNotIn("DO_NOT_LOG",output)

    def test_entrypoint_refreshes_outdated_account_module(self):
        from types import SimpleNamespace
        root=Path(__file__).resolve().parents[1]
        tree=ast.parse((root/"app.py").read_text())
        checks=[n for n in tree.body if isinstance(n,ast.If) and "ACCOUNT_MODULE_BUILD" in ast.unparse(n.test)]
        calls=[]
        current=SimpleNamespace(ACCOUNT_MODULE_BUILD="A12",render_optional_account=lambda:calls.append("render"))
        env={"universal_account":SimpleNamespace(ACCOUNT_MODULE_BUILD="A3"),"importlib":SimpleNamespace(invalidate_caches=lambda:calls.append("invalidate"),reload=lambda module:current),"st":SimpleNamespace(warning=lambda msg:calls.append("warning"))}
        code=compile(ast.Module(body=checks,type_ignores=[]),"<entrypoint>","exec")
        exec(code,env)
        self.assertEqual(calls,["invalidate","render"])
        calls.clear()
        exec(code,env)
        self.assertEqual(calls,["render"])

    def test_private_session_recovery_preserves_owner_checks(self):
        root=Path(__file__).resolve().parents[1]
        source=(root/"universal_account.py").read_text()
        self.assertIn('data.update({"user_id": owner, "platform": "Materia", "currency": "USD"})',source)
        self.assertIn('identity_exp > time.time()',source)
        self.assertIn('st.user.tokens["access"]',source)
        self.assertIn('if exc.code == 401',source)
        self.assertIn('Reconnect account',source)
        self.assertIn('row.get("user_id")!=owner',source)
