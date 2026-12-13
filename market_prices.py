"""World Bank monthly commodity benchmarks, not live dealer quotes."""
import re
import math
from datetime import date, datetime, timezone
from decimal import Decimal
from html.parser import HTMLParser
from io import BytesIO
from urllib.parse import urljoin, urlsplit
from urllib.request import Request, build_opener, HTTPRedirectHandler

SOURCE_PAGE = "https://www.worldbank.org/en/research/commodity-markets"
LICENSE_URL = "https://datacatalog.worldbank.org/search/dataset/0038238/commodity-prices-history-and-projections"
HOSTS = {"www.worldbank.org", "thedocs.worldbank.org"}
# Catalog names must correspond to the commodity itself, not an ore or unrelated proxy.
SERIES = {"Aluminum": "metric_ton", "Copper": "metric_ton", "Nickel": "metric_ton",
          "Gold": "troy_oz", "Silver": "troy_oz"}
SOURCE_NAME = "World Bank, Commodity Price Data (The Pink Sheet), monthly nominal USD, CC BY 4.0"

def trusted(url):
    u = urlsplit(url)
    return u.scheme == "https" and u.hostname in HOSTS and not u.username and not u.password and u.port in (None,443)

class SafeRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        if not trusted(newurl): raise ValueError("Untrusted data redirect")
        return super().redirect_request(req, fp, code, msg, headers, newurl)

def download(url, limit):
    if not trusted(url): raise ValueError("Untrusted data source")
    with build_opener(SafeRedirect()).open(Request(url,headers={"User-Agent":"Materia research laboratory/1.0"}),timeout=20) as r:
        if not trusted(r.geturl()): raise ValueError("Untrusted response")
        data=r.read(limit+1)
    if len(data)>limit: raise ValueError("Source file exceeds size limit")
    return data

class MonthlyLink(HTMLParser):
    def __init__(self):
        super().__init__(); self.links=[]
    def handle_starttag(self, tag, attrs):
        if tag!="a": return
        href=dict(attrs).get("href") or ""
        url=urljoin(SOURCE_PAGE,href)
        if trusted(url) and urlsplit(url).path.lower().endswith("/cmo-historical-data-monthly.xlsx"):
            self.links.append(url)

def discover_workbook(html):
    parser=MonthlyLink(); parser.feed(html)
    links=list(dict.fromkeys(parser.links))
    if len(links)!=1: raise ValueError("Monthly workbook link unavailable or ambiguous")
    return links[0]

def month(value):
    if isinstance(value,(datetime,date)):
        return value.date().replace(day=1) if isinstance(value,datetime) else value.replace(day=1)
    m=re.fullmatch(r"(\d{4})M(0[1-9]|1[0-2])",str(value).strip(),re.I)
    return date(int(m[1]),int(m[2]),1) if m else None

def normalized_unit(value):
    return re.sub(r"[\s()]", "", str(value or "").lower())

def read_monthly_rows(rows, today):
    """Require exact commodity names and matching source units; fail closed."""
    rows=list(rows)
    columns={}
    for i,row in enumerate(rows[:15]):
        found={}
        for j,value in enumerate(row):
            name=str(value or "").strip()
            if name not in SERIES: continue
            unit=normalized_unit(rows[i+1][j] if i+1<len(rows) and j<len(rows[i+1]) else None)
            allowed={"$/mt","us$/mt","usd/mt","$/metricton"} if SERIES[name]=="metric_ton" else {"$/troyoz","us$/troyoz","usd/troyoz","$/troyounce"}
            if unit in allowed: found[name]=j
        if found:
            columns=found;break
    if not columns: raise ValueError("Monthly price headers or units not recognized")
    output={}
    for row in rows[i+2:]:
        d=month(row[0]) if row else None
        if not d or d>=today.replace(day=1): continue
        for name,j in columns.items():
            value=row[j] if j<len(row) else None
            if isinstance(value,bool): continue
            try: price=float(value)
            except (TypeError,ValueError): continue
            if not math.isfinite(price) or price<=0: continue
            if name in output and output[name]["price_as_of"]>=d.isoformat(): continue
            divisor=Decimal("1000") if SERIES[name]=="metric_ton" else Decimal("0.0311034768")
            unit_price=float(Decimal(str(price))/divisor)
            if not math.isfinite(unit_price) or unit_price>1e9: continue
            output[name]={"material":name,"unit_price_usd_per_kg":unit_price,"price_as_of":d.isoformat(),
                          "price_kind":"world_bank_monthly_benchmark","price_source":SOURCE_NAME,
                          "source_url":SOURCE_PAGE,"original_value":price,"original_unit":"USD/metric ton" if SERIES[name]=="metric_ton" else "USD/troy ounce",
                          "stale":(today-d).days>100}
    if not output: raise ValueError("No valid monthly observations")
    return output

def latest_benchmarks():
    from openpyxl import load_workbook
    from zipfile import ZipFile
    url=discover_workbook(download(SOURCE_PAGE,3_000_000).decode("utf-8",errors="replace"))
    payload=download(url,12_000_000)
    with ZipFile(BytesIO(payload)) as z:
        if sum(f.file_size for f in z.infolist())>100_000_000: raise ValueError("Workbook too large")
    workbook=load_workbook(BytesIO(payload),read_only=True,data_only=True)
    try:
        sheet=next((workbook[n] for n in workbook.sheetnames if n.strip().lower()=="monthly prices"),None)
        if sheet is None: raise ValueError("Monthly Prices worksheet not found")
        result=read_monthly_rows(sheet.iter_rows(max_row=3000,max_col=150,values_only=True),datetime.now(timezone.utc).date())
    finally: workbook.close()
    for record in result.values():
        record["workbook_url"]=url
        record["retrieved_at"]=datetime.now(timezone.utc).isoformat()
    return result
