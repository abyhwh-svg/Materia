"""Display-only localization regression checks, no live account or API calls."""
import ast
import json
import string
import unittest
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]

def literal(tree, name):
    return next(ast.literal_eval(n.value) for n in tree.body if isinstance(n,ast.Assign)
                and any(isinstance(t,ast.Name) and t.id==name for t in n.targets))

def merge(data, group):
    for code, entries in group.items():
        for key, value in entries.items():
            english = data["en"].get(key, key)
            if code=="en" or value not in (key,english) or data[code].get(key,key) in (key,english):
                data[code][key]=value

class HomepageLocalizationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app=(ROOT/"app.py").read_text(encoding="utf-8")
        cls.tree=ast.parse(cls.app)
        cls.account=(ROOT/"universal_account.py").read_text(encoding="utf-8")
        cls.net=ast.parse((ROOT/"network_language.py").read_text(encoding="utf-8"))
        cls.data=literal(cls.net,"TRANSLATIONS")
        for name in ("_MATERIA_DISPLAY_TERMS","_MATERIA_RESULT_TERMS","_MATERIA_LAB_TERMS"):
            merge(cls.data,literal(cls.tree,name))
        merge(cls.data,json.loads((ROOT/"materia_home_locale.json").read_text(encoding="utf-8")))
        cls.keys=json.loads((ROOT/"tests/homepage_locale_keys.json").read_text(encoding="utf-8"))
    def translated(self, code, key):
        return key in self.keys['invariant'] or bool(self.data[code].get(key)) and (
            code=="en" or self.data[code][key]!=self.data['en'].get(key,key))
    def test_71_options_and_67_core_locale_navigation(self):
        self.assertEqual(len(self.data),71)
        self.assertEqual(len(self.keys["core"]),19)
        missing={l for l in self.data if not all(self.translated(l,k) for k in self.keys["core"])}
        self.assertEqual(missing,{"cnh","ctd","nv","rom"})
        for l in set(self.data)-missing:
            self.assertTrue(self.translated(l,"translation in development"))
    def test_three_chinese_variants_cover_scientific_home_and_account(self):
        self.assertEqual(len(self.keys['elements']),118)
        for l in ("nan","zh","zh-Hant"):
            for group in ("main","catalog","quantum","account","status","elements"):
                for key in self.keys[group]:
                    self.assertTrue(self.translated(l,key),(l,group,key))
                    expected={f for _,f,_,_ in string.Formatter().parse(key) if f}
                    if expected:
                        actual={f for _,f,_,_ in string.Formatter().parse(self.data[l][key]) if f}
                        self.assertEqual(actual,expected)
    def test_country_names_preserve_iso_and_material_data(self):
        names=json.loads((ROOT/"atlas_country_names.json").read_text(encoding="utf-8"))['names']
        self.assertEqual(len(names),61)
        self.assertEqual(len(names['zh-Hant']),11)
        self.assertEqual(names['zh-Hant']['USA'],'美國')
        self.assertIn('locations="Country"',self.app)
        self.assertIn('locationmode="ISO-3"',self.app)
        self.assertIn('display_locations = locations.copy()',self.app)
        self.assertIn('size="Bubble diameter"',self.app)
        self.assertIn('selected["Material"] == choice',self.app)
    def test_periodic_table_display_does_not_mutate_symbols_or_data(self):
        f=next(n for n in self.tree.body if isinstance(n,ast.FunctionDef) and n.name=="_display_catalog")
        raw=pd.DataFrame({"Element":["Mercury","Hydrogen","Nihonium"],"Symbol":["Hg","H","Nh"],"Atomic number":[80,1,113]})
        for locale in ("nan","zh","zh-Hant"):
            env={"t":lambda key:self.data[locale].get(key,key)}
            exec(compile(ast.Module(body=[f],type_ignores=[]),"<display>","exec"),env)
            shown=env["_display_catalog"](raw)
            self.assertEqual(shown["Element"].tolist(),["汞", "氢" if locale=="zh" else "氫","鉨"])
            self.assertEqual(shown["Symbol"].tolist(),raw["Symbol"].tolist())
            self.assertEqual(shown["Atomic number"].tolist(),raw["Atomic number"].tolist())
            self.assertEqual(raw["Element"].tolist(),["Mercury","Hydrogen","Nihonium"])
    def test_account_controls_use_display_only_localization(self):
        self.assertIn('key="materia_optional_login"',self.account)
        self.assertIn('st.login()',self.account)
        self.assertIn('key="material_price_method"',self.account)
        self.assertIn('pricing == "Latest published market benchmark"',self.account)
        self.assertIn('line = {"material": name',self.account)
        self.assertIn('if not account_enabled():',self.account)
        self.assertIn('row.get("user_id")!=owner',self.account)
        self.assertIn('ACCOUNT_MODULE_BUILD = "A12"',self.account)
        self.assertIn('ACCOUNT_UI_BUILD = 113',self.account)
        self.assertIn('key="scientific_lab_navigation"',self.app)
        self.assertIn('key="materials_library_search"',self.app)

if __name__=="__main__":
    unittest.main()
