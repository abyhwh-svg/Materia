import unittest
from datetime import date
from market_prices import discover_workbook, read_monthly_rows

class MarketPriceTests(unittest.TestCase):
    def test_latest_valid_month_and_units(self):
        rows=[("Title",None,None,None),("Month","Copper","Gold","Iron"),
              (None,"($/mt)","($/troy oz)","($/mt)"),
              ("2026M10",10000,2000,90),("2026M11",12000,2100,95),
              ("2026M12",90000,90000,100)]
        r=read_monthly_rows(rows,date(2026,12,13))
        self.assertEqual(r["Copper"]["unit_price_usd_per_kg"],12)
        self.assertEqual(r["Copper"]["price_as_of"],"2026-11-01")
        self.assertAlmostEqual(r["Gold"]["unit_price_usd_per_kg"],2100/.0311034768)
        self.assertNotIn("Iron",r)
        self.assertFalse(r["Copper"]["stale"])
    def test_unknown_unit_or_missing_value(self):
        with self.assertRaises(ValueError):
            read_monthly_rows([("Month","Copper"),(None,"$/lb"),("2026M11",5)],date(2026,12,13))
        with self.assertRaises(ValueError):
            read_monthly_rows([("Month","Copper"),(None,"$/mt"),("2026M11",None)],date(2026,12,13))
    def test_stale_flag(self):
        r=read_monthly_rows([("Month","Copper"),(None,"$/mt"),("2025M01",5000)],date(2026,12,13))
        self.assertTrue(r["Copper"]["stale"])
    def test_only_official_link(self):
        good="https://thedocs.worldbank.org/en/doc/test/related/CMO-Historical-Data-Monthly.xlsx"
        self.assertEqual(discover_workbook(f'<a href="{good}">Monthly prices</a>'),good)
        with self.assertRaises(ValueError):
            discover_workbook('<a href="https://example.org/CMO-Historical-Data-Monthly.xlsx">Fake</a>')
