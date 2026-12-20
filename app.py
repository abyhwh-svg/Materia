"""Materia - Global Materials Laboratory."""

import importlib
import streamlit as st
import pandas as pd
import plotly.express as px

import catalog
import engine
import fields
import oscillation
import quantum
import chamber
import resources
import usgs_atlas
import universal_account
import market_price_ui
st.set_page_config(
    page_title="Materia",
    page_icon="🌐",
    layout="wide"
)
# Streamlit Cloud can retain imported modules across Git updates.
# Refresh language-name dependencies before a cached localization module.
import network_language_names as _language_names
import network_language as _network_language
from hashlib import sha256 as _locale_sha256
from pathlib import Path as _LocalePath

# Refresh the cached language modules once per source revision, not just when a
# particular language was first introduced. Streamlit reruns preserve imports.
_locale_revision = tuple(
    _locale_sha256(_LocalePath(module.__file__).read_bytes()).hexdigest()
    for module in (_language_names, _network_language)
)
if getattr(_network_language, "_loaded_source_revision", None) != _locale_revision:
    importlib.invalidate_caches()
    _language_names = importlib.reload(_language_names)
    _network_language = importlib.reload(_network_language)
    _network_language._loaded_source_revision = _locale_revision

def _merge_locale_display_terms(locale, terms):
    """Prefer contextual translations without replacing a translation with English."""
    target = _network_language.TRANSLATIONS[locale]
    for key, value in terms.items():
        english = _network_language.TRANSLATIONS["en"].get(key, key)
        if locale == "en" or value not in (key, english) or target.get(key, key) in (key, english):
            target[key] = value
# Display-only translations; scientific arrays, model inputs, source IDs and exports remain canonical.
_MATERIA_DISPLAY_TERMS = {"en":{"All materials":"All materials","Symbol":"Symbol","Family":"Family","State":"State","Density kg/m³":"Density kg/m³","Melting point °C":"Melting point °C","Atomic number":"Atomic number","Element":"Element","Atomic mass":"Atomic mass","Country":"Country","Measurement":"Measurement","Unit":"Unit","Source":"Source","Updated":"Updated","Reference location":"Reference location","Mass (kg)":"Mass (kg)","Pressure (Pa)":"Pressure (Pa)","Volume (liters)":"Volume (liters)","Gravity (m/s²)":"Gravity (m/s²)","Time (s)":"Time (s)","Displacement (mm)":"Displacement (mm)","Earth":"Earth","Moon":"Moon","Mars":"Mars","Venus":"Venus","Mercury":"Mercury","Jupiter cloud tops":"Jupiter cloud tops","Ideal weightlessness":"Ideal weightlessness","Aluminum":"Aluminum","Titanium":"Titanium","Iron":"Iron","Copper":"Copper","Tungsten":"Tungsten","Gold":"Gold","Silver":"Silver","Lithium":"Lithium","Nickel":"Nickel","Silicon":"Silicon","Water":"Water","Ethanol":"Ethanol","Argon":"Argon","Helium":"Helium","Nitrogen":"Nitrogen","Oxygen":"Oxygen","Neon":"Neon","Xenon":"Xenon","Polyethylene (HDPE)":"Polyethylene (HDPE)","Silica glass":"Silica glass","Natural rubber":"Natural rubber","Graphite":"Graphite","Niobium":"Niobium","Magnesium diboride":"Magnesium diboride","Metal":"Metal","Solid":"Solid","Liquid":"Liquid","Gas":"Gas","Semiconductor":"Semiconductor","Polymer":"Polymer","Ceramic":"Ceramic","Elastomer":"Elastomer","Carbon":"Carbon","Quantum":"Quantum","Verified quantities are not available for this material. Showing reference locations.":"Verified quantities are not available for this material. Showing reference locations.","Rotate the globe to explore reference producing regions. Markers currently have equal size because verified resource quantities are not loaded.":"Rotate the globe to explore reference producing regions. Markers currently have equal size because verified resource quantities are not loaded.","No geographic records are loaded for this selection yet.":"No geographic records are loaded for this selection yet.","Verified reserves, production volumes, market prices, supplier availability and shipping estimates will be connected in a later stage.":"Verified reserves, production volumes, market prices, supplier availability and shipping estimates will be connected in a later stage.","Account module update not loaded. Public research remains available.":"Account module update not loaded. Public research remains available.","USGS Global Resource Intelligence":"USGS Global Resource Intelligence","USGS MCS 2026 • Historical statistics, not live supplier inventory":"USGS MCS 2026 • Historical statistics, not live supplier inventory","Source records":"Source records","Commodity labels":"Commodity labels","Source country / group labels":"Source country / group labels","Commodity":"Commodity","Source section":"Source section","Statistic":"Statistic","Measurement detail":"Measurement detail","Reporting year":"Reporting year","Multiple records per country: globe withheld to avoid double counting.":"Multiple records per country: globe withheld to avoid double counting.","Bubble area represents positive reported values within this exact series. Aggregate regions, unknown values and zero values are not plotted. Some country names may not resolve on the map.":"Bubble area represents positive reported values within this exact series. Aggregate regions, unknown values and zero values are not plotted. Some country names may not resolve on the map.","Download selected records":"Download selected records","Search all source records":"Search all source records","Search commodity, country or statistic":"Search commodity, country or statistic","Not specified":"Not specified","Value":"Value","Notes":"Notes","Material market pricing":"Material market pricing","Latest published monthly global commodity benchmarks, converted to USD/kg. Not real-time prices or supplier offers.":"Latest published monthly global commodity benchmarks, converted to USD/kg. Not real-time prices or supplier offers.","Refresh market source":"Refresh market source","Published price data is temporarily unavailable or its format changed.":"Published price data is temporarily unavailable or its format changed.","Observation month":"Observation month","Original value":"Original value","Original unit":"Original unit","Older benchmark":"Older benchmark","Latest published observation":"Latest published observation","World Bank commodity price source":"World Bank commodity price source","Dataset and attribution":"Dataset and attribution","Source: World Bank, Commodity Price Data (The Pink Sheet), CC BY 4.0. Converted from original units. Market benchmarks exclude fabrication, grade premiums, taxes, delivery and supplier terms. Materials without a matching published benchmark require manual pricing or a supplier quote.":"Source: World Bank, Commodity Price Data (The Pink Sheet), CC BY 4.0. Converted from original units. Market benchmarks exclude fabrication, grade premiums, taxes, delivery and supplier terms. Materials without a matching published benchmark require manual pricing or a supplier quote."},"hy":{"All materials":"Բոլոր նյութերը","Symbol":"Նշան","Family":"Ընտանիք","State":"Վիճակ","Density kg/m³":"Խտություն կգ/մ³","Melting point °C":"Հալման ջերմաստիճան °C","Atomic number":"Ատոմային համար","Element":"Տարր","Atomic mass":"Ատոմային զանգված","Country":"Երկիր","Measurement":"Չափում","Unit":"Միավոր","Source":"Աղբյուր","Updated":"Թարմացվել է","Reference location":"Հղման վայր","Mass (kg)":"Զանգված (կգ)","Pressure (Pa)":"Ճնշում (Պա)","Volume (liters)":"Ծավալ (լիտր)","Gravity (m/s²)":"Ձգողական արագացում (մ/վ²)","Time (s)":"Ժամանակ (վ)","Displacement (mm)":"Տեղաշարժ (մմ)","Earth":"Երկիր","Moon":"Լուսին","Mars":"Մարս","Venus":"Վեներա","Mercury":"Մերկուրի","Jupiter cloud tops":"Յուպիտերի ամպերի վերին շերտեր","Ideal weightlessness":"Իդեալական անկշռություն","Aluminum":"Ալյումին","Titanium":"Տիտան","Iron":"Երկաթ","Copper":"Պղինձ","Tungsten":"Վոլֆրամ","Gold":"Ոսկի","Silver":"Արծաթ","Lithium":"Լիթիում","Nickel":"Նիկել","Silicon":"Սիլիցիում","Water":"Ջուր","Ethanol":"Էթանոլ","Argon":"Արգոն","Helium":"Հելիում","Nitrogen":"Ազոտ","Oxygen":"Թթվածին","Neon":"Նեոն","Xenon":"Քսենոն","Polyethylene (HDPE)":"Պոլիէթիլեն (HDPE)","Silica glass":"Սիլիցիումային ապակի","Natural rubber":"Բնական կաուչուկ","Graphite":"Գրաֆիտ","Niobium":"Նիոբիում","Magnesium diboride":"Մագնեզիումի դիբորիդ","Metal":"Մետաղ","Solid":"Պինդ","Liquid":"Հեղուկ","Gas":"Գազ","Semiconductor":"Կիսահաղորդիչ","Polymer":"Պոլիմեր","Ceramic":"Կերամիկա","Elastomer":"Էլաստոմեր","Carbon":"Ածխածին","Quantum":"Քվանտային","Verified quantities are not available for this material. Showing reference locations.":"Այս նյութի համար հաստատված քանակներ հասանելի չեն։ Ցուցադրվում են հղման վայրերը։","Rotate the globe to explore reference producing regions. Markers currently have equal size because verified resource quantities are not loaded.":"Պտտեք գլոբուսը՝ արտադրող տարածաշրջանների օրինակներն ուսումնասիրելու համար։ Նշիչներն այժմ նույն չափն ունեն, քանի որ հաստատված ռեսուրսների քանակները բեռնված չեն։","No geographic records are loaded for this selection yet.":"Այս ընտրության համար աշխարհագրական գրառումներ դեռ բեռնված չեն։","Verified reserves, production volumes, market prices, supplier availability and shipping estimates will be connected in a later stage.":"Հաստատված պաշարները, արտադրության ծավալները, շուկայական գները, մատակարարների հասանելիությունը և առաքման գնահատականները կմիացվեն հաջորդ փուլում։","Account module update not loaded. Public research remains available.":"Հաշվի մոդուլի թարմացումը չի բեռնվել։ Հանրային հետազոտությունը մնում է հասանելի։","USGS Global Resource Intelligence":"USGS-ի գլոբալ ռեսուրսների վերլուծություն","USGS MCS 2026 • Historical statistics, not live supplier inventory":"USGS MCS 2026 • Պատմական վիճակագրություն, ոչ թե մատակարարների ընթացիկ պաշարներ","Source records":"Աղբյուրի գրառումներ","Commodity labels":"Ապրանքատեսակների անվանումներ","Source country / group labels":"Աղբյուրի երկրների / խմբերի անվանումներ","Commodity":"Ապրանքատեսակ","Source section":"Աղբյուրի բաժին","Statistic":"Վիճակագրական ցուցանիշ","Measurement detail":"Չափման մանրամասներ","Reporting year":"Հաշվետու տարի","Multiple records per country: globe withheld to avoid double counting.":"Մեկ երկրի համար կան մի քանի գրառումներ. կրկնակի հաշվարկից խուսափելու համար քարտեզը չի ցուցադրվում։","Bubble area represents positive reported values within this exact series. Aggregate regions, unknown values and zero values are not plotted. Some country names may not resolve on the map.":"Պղպջակների մակերեսը ներկայացնում է այս կոնկրետ շարքում ներկայացված դրական արժեքները։ Համախմբված տարածաշրջանները, անհայտ և զրոյական արժեքները չեն ցուցադրվում։ Որոշ երկրների անուններ կարող են չճանաչվել քարտեզում։","Download selected records":"Ներբեռնել ընտրված գրառումները","Search all source records":"Որոնել աղբյուրի բոլոր գրառումներում","Search commodity, country or statistic":"Որոնել ապրանքատեսակ, երկիր կամ ցուցանիշ","Not specified":"Նշված չէ","Value":"Արժեք","Notes":"Նշումներ","Material market pricing":"Նյութերի շուկայական գներ","Latest published monthly global commodity benchmarks, converted to USD/kg. Not real-time prices or supplier offers.":"Հրապարակված վերջին ամսական համաշխարհային հենանիշային ապրանքագները՝ փոխարկված ԱՄՆ դոլար/կգ-ի։ Սրանք իրական ժամանակի գներ կամ մատակարարի առաջարկներ չեն։","Refresh market source":"Թարմացնել շուկայական աղբյուրը","Published price data is temporarily unavailable or its format changed.":"Հրապարակված գնային տվյալները ժամանակավորապես անհասանելի են կամ դրանց ձևաչափը փոխվել է։","Observation month":"Դիտարկման ամիս","Original value":"Սկզբնական արժեք","Original unit":"Սկզբնական միավոր","Older benchmark":"Ավելի հին հենանիշ","Latest published observation":"Վերջին հրապարակված դիտարկում","World Bank commodity price source":"Համաշխարհային բանկի ապրանքային գների աղբյուր","Dataset and attribution":"Տվյալների հավաքածու և վերագրում","Source: World Bank, Commodity Price Data (The Pink Sheet), CC BY 4.0. Converted from original units. Market benchmarks exclude fabrication, grade premiums, taxes, delivery and supplier terms. Materials without a matching published benchmark require manual pricing or a supplier quote.":"Աղբյուր՝ Համաշխարհային բանկ, Commodity Price Data (The Pink Sheet), CC BY 4.0։ Փոխարկված է սկզբնական միավորներից։ Շուկայական հենանիշները չեն ներառում մշակումը, որակի հավելավճարները, հարկերը, առաքումը և մատակարարների պայմանները։ Համապատասխան հրապարակված հենանիշ չունեցող նյութերի համար անհրաժեշտ է ձեռքով սահմանել գինը կամ ստանալ առաջարկ մատակարարից։"},"he":{"All materials":"כל החומרים","Symbol":"סמל","Family":"משפחה","State":"מצב צבירה","Density kg/m³":"צפיפות ק״ג/מ״ק","Melting point °C":"נקודת התכה °C","Atomic number":"מספר אטומי","Element":"יסוד","Atomic mass":"מסה אטומית","Country":"מדינה","Measurement":"מדידה","Unit":"יחידה","Source":"מקור","Updated":"עודכן","Reference location":"מיקום ייחוס","Mass (kg)":"מסה (ק״ג)","Pressure (Pa)":"לחץ (Pa)","Volume (liters)":"נפח (ליטרים)","Gravity (m/s²)":"תאוצת כבידה (מ׳/שנ׳²)","Time (s)":"זמן (שניות)","Displacement (mm)":"העתק (מ״מ)","Earth":"כדור הארץ","Moon":"הירח","Mars":"מאדים","Venus":"נוגה","Mercury":"כוכב חמה","Jupiter cloud tops":"פסגות העננים של צדק","Ideal weightlessness":"חוסר משקל אידאלי","Aluminum":"אלומיניום","Titanium":"טיטניום","Iron":"ברזל","Copper":"נחושת","Tungsten":"טונגסטן","Gold":"זהב","Silver":"כסף","Lithium":"ליתיום","Nickel":"ניקל","Silicon":"צורן","Water":"מים","Ethanol":"אתנול","Argon":"ארגון","Helium":"הליום","Nitrogen":"חנקן","Oxygen":"חמצן","Neon":"ניאון","Xenon":"קסנון","Polyethylene (HDPE)":"פוליאתילן (HDPE)","Silica glass":"זכוכית סיליקה","Natural rubber":"גומי טבעי","Graphite":"גרפיט","Niobium":"ניוביום","Magnesium diboride":"מגנזיום דיבוריד","Metal":"מתכת","Solid":"מוצק","Liquid":"נוזל","Gas":"גז","Semiconductor":"מוליך למחצה","Polymer":"פולימר","Ceramic":"קרמיקה","Elastomer":"אלסטומר","Carbon":"פחמן","Quantum":"קוונטי","Verified quantities are not available for this material. Showing reference locations.":"אין נתוני כמויות מאומתים לחומר זה. מוצגים מיקומי ייחוס.","Rotate the globe to explore reference producing regions. Markers currently have equal size because verified resource quantities are not loaded.":"סובבו את הגלובוס כדי לחקור אזורי ייצור לדוגמה. גודל הסמנים אחיד כרגע משום שלא נטענו כמויות משאבים מאומתות.","No geographic records are loaded for this selection yet.":"טרם נטענו רשומות גאוגרפיות עבור בחירה זו.","Verified reserves, production volumes, market prices, supplier availability and shipping estimates will be connected in a later stage.":"עתודות מאומתות, היקפי ייצור, מחירי שוק, זמינות ספקים והערכות משלוח יחוברו בשלב מאוחר יותר.","Account module update not loaded. Public research remains available.":"עדכון מודול החשבון לא נטען. המחקר הציבורי עדיין זמין.","USGS Global Resource Intelligence":"מודיעין משאבים עולמי של USGS","USGS MCS 2026 • Historical statistics, not live supplier inventory":"USGS MCS 2026 • נתונים היסטוריים, לא מלאי ספקים בזמן אמת","Source records":"רשומות מקור","Commodity labels":"תוויות סחורות","Source country / group labels":"תוויות מדינות / קבוצות במקור","Commodity":"סחורה","Source section":"סעיף מקור","Statistic":"נתון סטטיסטי","Measurement detail":"פרטי מדידה","Reporting year":"שנת דיווח","Multiple records per country: globe withheld to avoid double counting.":"יש מספר רשומות למדינה אחת: הגלובוס לא מוצג כדי למנוע ספירה כפולה.","Bubble area represents positive reported values within this exact series. Aggregate regions, unknown values and zero values are not plotted. Some country names may not resolve on the map.":"שטח הבועה מייצג ערכים חיוביים שדווחו בסדרה המדויקת הזו. אזורים מצרפיים, ערכים לא ידועים וערכי אפס אינם מוצגים. ייתכן ששמות מדינות מסוימים לא יזוהו במפה.","Download selected records":"הורדת הרשומות שנבחרו","Search all source records":"חיפוש בכל רשומות המקור","Search commodity, country or statistic":"חיפוש סחורה, מדינה או נתון","Not specified":"לא צוין","Value":"ערך","Notes":"הערות","Material market pricing":"תמחור השוק של חומרים","Latest published monthly global commodity benchmarks, converted to USD/kg. Not real-time prices or supplier offers.":"מדדי מחירי סחורות עולמיים חודשיים אחרונים שפורסמו, לאחר המרה לדולר ארה״ב לק״ג. לא מחירים בזמן אמת ולא הצעות ספקים.","Refresh market source":"רענון מקור מחירי השוק","Published price data is temporarily unavailable or its format changed.":"נתוני המחירים שפורסמו אינם זמינים זמנית או שהפורמט שלהם השתנה.","Observation month":"חודש התצפית","Original value":"ערך מקורי","Original unit":"יחידה מקורית","Older benchmark":"מדד ישן יותר","Latest published observation":"התצפית האחרונה שפורסמה","World Bank commodity price source":"מקור מחירי הסחורות של הבנק העולמי","Dataset and attribution":"מערך נתונים וייחוס","Source: World Bank, Commodity Price Data (The Pink Sheet), CC BY 4.0. Converted from original units. Market benchmarks exclude fabrication, grade premiums, taxes, delivery and supplier terms. Materials without a matching published benchmark require manual pricing or a supplier quote.":"מקור: הבנק העולמי, Commodity Price Data (The Pink Sheet), CC BY 4.0. הומר מהיחידות המקוריות. מדדי השוק אינם כוללים עיבוד, תוספות מחיר לפי דרגת איכות, מיסים, משלוח ותנאי ספק. חומרים ללא מדד מתאים שפורסם מחייבים תמחור ידני או הצעת ספק."},"ar":{"All materials":"جميع المواد","Symbol":"الرمز","Family":"العائلة","State":"الحالة","Density kg/m³":"الكثافة كغ/م³","Melting point °C":"درجة الانصهار °C","Atomic number":"العدد الذري","Element":"العنصر","Atomic mass":"الكتلة الذرية","Country":"البلد","Measurement":"القياس","Unit":"الوحدة","Source":"المصدر","Updated":"تاريخ التحديث","Reference location":"موقع مرجعي","Mass (kg)":"الكتلة (كغ)","Pressure (Pa)":"الضغط (باسكال)","Volume (liters)":"الحجم (لتر)","Gravity (m/s²)":"تسارع الجاذبية (م/ث²)","Time (s)":"الزمن (ث)","Displacement (mm)":"الإزاحة (مم)","Earth":"الأرض","Moon":"القمر","Mars":"المريخ","Venus":"الزهرة","Mercury":"عطارد","Jupiter cloud tops":"قمم سحب المشتري","Ideal weightlessness":"انعدام الوزن المثالي","Aluminum":"الألومنيوم","Titanium":"التيتانيوم","Iron":"الحديد","Copper":"النحاس","Tungsten":"التنغستن","Gold":"الذهب","Silver":"الفضة","Lithium":"الليثيوم","Nickel":"النيكل","Silicon":"السيليكون","Water":"الماء","Ethanol":"الإيثانول","Argon":"الأرغون","Helium":"الهيليوم","Nitrogen":"النيتروجين","Oxygen":"الأكسجين","Neon":"النيون","Xenon":"الزينون","Polyethylene (HDPE)":"البولي إيثيلين (HDPE)","Silica glass":"زجاج السيليكا","Natural rubber":"المطاط الطبيعي","Graphite":"الغرافيت","Niobium":"النيوبيوم","Magnesium diboride":"ثنائي بوريد المغنيسيوم","Metal":"معدن","Solid":"صلب","Liquid":"سائل","Gas":"غاز","Semiconductor":"شبه موصل","Polymer":"بوليمر","Ceramic":"سيراميك","Elastomer":"مادة مطاطية مرنة","Carbon":"كربون","Quantum":"كمومي","Verified quantities are not available for this material. Showing reference locations.":"لا تتوفر كميات موثقة لهذه المادة. تُعرض المواقع المرجعية.","Rotate the globe to explore reference producing regions. Markers currently have equal size because verified resource quantities are not loaded.":"أدر الكرة الأرضية لاستكشاف مناطق الإنتاج المرجعية. العلامات متساوية الحجم حاليًا لأن كميات الموارد الموثقة لم تُحمّل.","No geographic records are loaded for this selection yet.":"لم تُحمّل سجلات جغرافية لهذا الاختيار بعد.","Verified reserves, production volumes, market prices, supplier availability and shipping estimates will be connected in a later stage.":"ستُربط الاحتياطيات الموثقة وأحجام الإنتاج وأسعار السوق وتوفر الموردين وتقديرات الشحن في مرحلة لاحقة.","Account module update not loaded. Public research remains available.":"لم يُحمّل تحديث وحدة الحساب. لا يزال البحث العام متاحًا.","USGS Global Resource Intelligence":"معلومات الموارد العالمية من USGS","USGS MCS 2026 • Historical statistics, not live supplier inventory":"USGS MCS 2026 • إحصاءات تاريخية وليست مخزون الموردين المباشر","Source records":"سجلات المصدر","Commodity labels":"تسميات السلع","Source country / group labels":"تسميات البلدان / المجموعات في المصدر","Commodity":"السلعة","Source section":"قسم المصدر","Statistic":"المؤشر الإحصائي","Measurement detail":"تفاصيل القياس","Reporting year":"سنة الإبلاغ","Multiple records per country: globe withheld to avoid double counting.":"توجد سجلات متعددة لكل بلد: لن تُعرض الكرة الأرضية لتجنب العد المزدوج.","Bubble area represents positive reported values within this exact series. Aggregate regions, unknown values and zero values are not plotted. Some country names may not resolve on the map.":"تمثل مساحة الفقاعة القيم الموجبة المبلّغ عنها في هذه السلسلة المحددة. لا تُرسم المناطق المجمعة أو القيم المجهولة أو الصفرية. قد لا يتعرف النظام على بعض أسماء البلدان في الخريطة.","Download selected records":"تنزيل السجلات المحددة","Search all source records":"البحث في جميع سجلات المصدر","Search commodity, country or statistic":"ابحث عن سلعة أو بلد أو مؤشر","Not specified":"غير محدد","Value":"القيمة","Notes":"ملاحظات","Material market pricing":"أسعار المواد في السوق","Latest published monthly global commodity benchmarks, converted to USD/kg. Not real-time prices or supplier offers.":"أحدث المؤشرات المرجعية الشهرية المنشورة للسلع العالمية بعد تحويلها إلى دولار أمريكي/كغ. ليست أسعارًا لحظية أو عروضًا من الموردين.","Refresh market source":"تحديث مصدر السوق","Published price data is temporarily unavailable or its format changed.":"بيانات الأسعار المنشورة غير متوفرة مؤقتًا أو تغير تنسيقها.","Observation month":"شهر الرصد","Original value":"القيمة الأصلية","Original unit":"الوحدة الأصلية","Older benchmark":"مؤشر مرجعي أقدم","Latest published observation":"أحدث رصد منشور","World Bank commodity price source":"مصدر أسعار السلع للبنك الدولي","Dataset and attribution":"مجموعة البيانات ونسب المصدر","Source: World Bank, Commodity Price Data (The Pink Sheet), CC BY 4.0. Converted from original units. Market benchmarks exclude fabrication, grade premiums, taxes, delivery and supplier terms. Materials without a matching published benchmark require manual pricing or a supplier quote.":"المصدر: البنك الدولي، Commodity Price Data (The Pink Sheet)، CC BY 4.0. حُولت القيم من وحداتها الأصلية. لا تشمل المؤشرات المرجعية تكاليف التصنيع أو علاوات درجات الجودة أو الضرائب أو التوصيل أو شروط الموردين. المواد التي لا يتوفر لها مؤشر منشور مطابق تتطلب تسعيرًا يدويًا أو عرضًا من المورد."},"es":{"All materials":"Todos los materiales","Symbol":"Símbolo","Family":"Familia","State":"Estado","Density kg/m³":"Densidad kg/m³","Melting point °C":"Punto de fusión °C","Atomic number":"Número atómico","Element":"Elemento","Atomic mass":"Masa atómica","Country":"País","Measurement":"Medición","Unit":"Unidad","Source":"Fuente","Updated":"Actualizado","Reference location":"Ubicación de referencia","Mass (kg)":"Masa (kg)","Pressure (Pa)":"Presión (Pa)","Volume (liters)":"Volumen (litros)","Gravity (m/s²)":"Gravedad (m/s²)","Time (s)":"Tiempo (s)","Displacement (mm)":"Desplazamiento (mm)","Earth":"Tierra","Moon":"Luna","Mars":"Marte","Venus":"Venus","Mercury":"Mercurio","Jupiter cloud tops":"Cimas de las nubes de Júpiter","Ideal weightlessness":"Ingravidez ideal"},"fr":{"All materials":"Tous les matériaux","Symbol":"Symbole","Family":"Famille","State":"État","Density kg/m³":"Masse volumique kg/m³","Melting point °C":"Point de fusion °C","Atomic number":"Numéro atomique","Element":"Élément","Atomic mass":"Masse atomique","Country":"Pays","Measurement":"Mesure","Unit":"Unité","Source":"Source","Updated":"Mis à jour","Reference location":"Lieu de référence","Mass (kg)":"Masse (kg)","Pressure (Pa)":"Pression (Pa)","Volume (liters)":"Volume (litres)","Gravity (m/s²)":"Pesanteur (m/s²)","Time (s)":"Temps (s)","Displacement (mm)":"Déplacement (mm)","Earth":"Terre","Moon":"Lune","Mars":"Mars","Venus":"Vénus","Mercury":"Mercure","Jupiter cloud tops":"Sommet des nuages de Jupiter","Ideal weightlessness":"Agravité idéale"},"de":{"All materials":"Alle Materialien","Symbol":"Symbol","Family":"Stoffgruppe","State":"Aggregatzustand","Density kg/m³":"Dichte kg/m³","Melting point °C":"Schmelzpunkt °C","Atomic number":"Ordnungszahl","Element":"Element","Atomic mass":"Atommasse","Country":"Land","Measurement":"Messgröße","Unit":"Einheit","Source":"Quelle","Updated":"Aktualisiert","Reference location":"Referenzort","Mass (kg)":"Masse (kg)","Pressure (Pa)":"Druck (Pa)","Volume (liters)":"Volumen (Liter)","Gravity (m/s²)":"Fallbeschleunigung (m/s²)","Time (s)":"Zeit (s)","Displacement (mm)":"Auslenkung (mm)","Earth":"Erde","Moon":"Mond","Mars":"Mars","Venus":"Venus","Mercury":"Merkur","Jupiter cloud tops":"Jupiters Wolkenobergrenze","Ideal weightlessness":"Ideale Schwerelosigkeit"},"pt":{"All materials":"Todos os materiais","Symbol":"Símbolo","Family":"Família","State":"Estado","Density kg/m³":"Densidade kg/m³","Melting point °C":"Ponto de fusão °C","Atomic number":"Número atômico","Element":"Elemento","Atomic mass":"Massa atômica","Country":"País","Measurement":"Medição","Unit":"Unidade","Source":"Fonte","Updated":"Atualizado","Reference location":"Local de referência","Mass (kg)":"Massa (kg)","Pressure (Pa)":"Pressão (Pa)","Volume (liters)":"Volume (litros)","Gravity (m/s²)":"Gravidade (m/s²)","Time (s)":"Tempo (s)","Displacement (mm)":"Deslocamento (mm)","Earth":"Terra","Moon":"Lua","Mars":"Marte","Venus":"Vênus","Mercury":"Mercúrio","Jupiter cloud tops":"Topo das nuvens de Júpiter","Ideal weightlessness":"Imponderabilidade ideal"},"ru":{"All materials":"Все материалы","Symbol":"Символ","Family":"Группа","State":"Агрегатное состояние","Density kg/m³":"Плотность кг/м³","Melting point °C":"Температура плавления °C","Atomic number":"Атомный номер","Element":"Элемент","Atomic mass":"Атомная масса","Country":"Страна","Measurement":"Измерение","Unit":"Единица","Source":"Источник","Updated":"Обновлено","Reference location":"Справочное местоположение","Mass (kg)":"Масса (кг)","Pressure (Pa)":"Давление (Па)","Volume (liters)":"Объём (литры)","Gravity (m/s²)":"Ускорение свободного падения (м/с²)","Time (s)":"Время (с)","Displacement (mm)":"Смещение (мм)","Earth":"Земля","Moon":"Луна","Mars":"Марс","Venus":"Венера","Mercury":"Меркурий","Jupiter cloud tops":"Верхний слой облаков Юпитера","Ideal weightlessness":"Идеальная невесомость"},"ja":{"All materials":"すべての材料","Symbol":"記号","Family":"材料群","State":"状態","Density kg/m³":"密度 kg/m³","Melting point °C":"融点 °C","Atomic number":"原子番号","Element":"元素","Atomic mass":"原子量","Country":"国","Measurement":"測定値","Unit":"単位","Source":"出典","Updated":"更新日","Reference location":"参照地点","Mass (kg)":"質量 (kg)","Pressure (Pa)":"圧力 (Pa)","Volume (liters)":"体積 (リットル)","Gravity (m/s²)":"重力加速度 (m/s²)","Time (s)":"時間 (秒)","Displacement (mm)":"変位 (mm)","Earth":"地球","Moon":"月","Mars":"火星","Venus":"金星","Mercury":"水星","Jupiter cloud tops":"木星の雲頂","Ideal weightlessness":"理想無重量状態"},"zh":{"All materials":"所有材料","Symbol":"符号","Family":"类别","State":"物态","Density kg/m³":"密度 kg/m³","Melting point °C":"熔点 °C","Atomic number":"原子序数","Element":"元素","Atomic mass":"原子质量","Country":"国家","Measurement":"测量值","Unit":"单位","Source":"来源","Updated":"更新时间","Reference location":"参考地点","Mass (kg)":"质量 (kg)","Pressure (Pa)":"压力 (Pa)","Volume (liters)":"体积 (升)","Gravity (m/s²)":"重力加速度 (m/s²)","Time (s)":"时间 (秒)","Displacement (mm)":"位移 (mm)","Earth":"地球","Moon":"月球","Mars":"火星","Venus":"金星","Mercury":"水星","Jupiter cloud tops":"木星云顶","Ideal weightlessness":"理想失重状态"},"zh-Hant":{"All materials":"所有材料","Symbol":"符號","Family":"類別","State":"物態","Density kg/m³":"密度 kg/m³","Melting point °C":"熔點 °C","Atomic number":"原子序數","Element":"元素","Atomic mass":"原子質量","Country":"國家","Measurement":"測量值","Unit":"單位","Source":"來源","Updated":"更新時間","Reference location":"參考地點","Mass (kg)":"質量 (kg)","Pressure (Pa)":"壓力 (Pa)","Volume (liters)":"體積 (公升)","Gravity (m/s²)":"重力加速度 (m/s²)","Time (s)":"時間 (秒)","Displacement (mm)":"位移 (mm)","Earth":"地球","Moon":"月球","Mars":"火星","Venus":"金星","Mercury":"水星","Jupiter cloud tops":"木星雲頂","Ideal weightlessness":"理想失重狀態"},"ko":{"All materials":"모든 재료","Symbol":"기호","Family":"재료군","State":"상태","Density kg/m³":"밀도 kg/m³","Melting point °C":"녹는점 °C","Atomic number":"원자 번호","Element":"원소","Atomic mass":"원자 질량","Country":"국가","Measurement":"측정값","Unit":"단위","Source":"출처","Updated":"업데이트","Reference location":"참조 위치","Mass (kg)":"질량 (kg)","Pressure (Pa)":"압력 (Pa)","Volume (liters)":"부피 (리터)","Gravity (m/s²)":"중력 가속도 (m/s²)","Time (s)":"시간 (초)","Displacement (mm)":"변위 (mm)","Earth":"지구","Moon":"달","Mars":"화성","Venus":"금성","Mercury":"수성","Jupiter cloud tops":"목성 구름 꼭대기","Ideal weightlessness":"이상적 무중량 상태"},"it":{"All materials":"Tutti i materiali","Symbol":"Simbolo","Family":"Famiglia","State":"Stato","Density kg/m³":"Densità kg/m³","Melting point °C":"Punto di fusione °C","Atomic number":"Numero atomico","Element":"Elemento","Atomic mass":"Massa atomica","Country":"Paese","Measurement":"Misurazione","Unit":"Unità","Source":"Fonte","Updated":"Aggiornato","Reference location":"Luogo di riferimento","Mass (kg)":"Massa (kg)","Pressure (Pa)":"Pressione (Pa)","Volume (liters)":"Volume (litri)","Gravity (m/s²)":"Accelerazione di gravità (m/s²)","Time (s)":"Tempo (s)","Displacement (mm)":"Spostamento (mm)","Earth":"Terra","Moon":"Luna","Mars":"Marte","Venus":"Venere","Mercury":"Mercurio","Jupiter cloud tops":"Sommità delle nubi di Giove","Ideal weightlessness":"Assenza di peso ideale"},"hi":{"All materials":"सभी पदार्थ","Symbol":"प्रतीक","Family":"परिवार","State":"अवस्था","Density kg/m³":"घनत्व kg/m³","Melting point °C":"गलनांक °C","Atomic number":"परमाणु क्रमांक","Element":"तत्व","Atomic mass":"परमाणु द्रव्यमान","Country":"देश","Measurement":"मापन","Unit":"इकाई","Source":"स्रोत","Updated":"अद्यतन","Reference location":"संदर्भ स्थान","Mass (kg)":"द्रव्यमान (kg)","Pressure (Pa)":"दाब (Pa)","Volume (liters)":"आयतन (लीटर)","Gravity (m/s²)":"गुरुत्वीय त्वरण (m/s²)","Time (s)":"समय (सेकंड)","Displacement (mm)":"विस्थापन (mm)","Earth":"पृथ्वी","Moon":"चंद्रमा","Mars":"मंगल","Venus":"शुक्र","Mercury":"बुध","Jupiter cloud tops":"बृहस्पति के बादलों का शीर्ष","Ideal weightlessness":"आदर्श भारहीनता"},"fa":{"All materials":"همه مواد","Symbol":"نماد","Family":"خانواده","State":"حالت","Density kg/m³":"چگالی kg/m³","Melting point °C":"نقطه ذوب °C","Atomic number":"عدد اتمی","Element":"عنصر","Atomic mass":"جرم اتمی","Country":"کشور","Measurement":"اندازه‌گیری","Unit":"واحد","Source":"منبع","Updated":"به‌روزشده","Reference location":"مکان مرجع","Mass (kg)":"جرم (کیلوگرم)","Pressure (Pa)":"فشار (پاسکال)","Volume (liters)":"حجم (لیتر)","Gravity (m/s²)":"شتاب گرانشی (m/s²)","Time (s)":"زمان (ثانیه)","Displacement (mm)":"جابجایی (mm)","Earth":"زمین","Moon":"ماه","Mars":"مریخ","Venus":"زهره","Mercury":"عطارد","Jupiter cloud tops":"بالای ابرهای مشتری","Ideal weightlessness":"بی‌وزنی ایدئال"}}
for _locale, _phrases in _MATERIA_DISPLAY_TERMS.items():
    _merge_locale_display_terms(_locale, _phrases)
# Localized presentation of lab results; original numerical JSON can be viewed unchanged.
_MATERIA_RESULT_TERMS = {"en":{"Material name":"Material name","Reference state":"Reference state","Gravitational force (N)":"Gravitational force (N)","Particle number density (1/m³)":"Particle number density (1/m³)","Mean particle spacing (m)":"Mean particle spacing (m)","Thermal energy per particle (J)":"Thermal energy per particle (J)","Magnetic energy density (J/m³)":"Magnetic energy density (J/m³)","Model":"Model","Critical temperature (K)":"Critical temperature (K)","Below critical temperature":"Below critical temperature","Magnetic field present":"Magnetic field present","Magnetic flux quantum (Wb)":"Magnetic flux quantum (Wb)","Superconductor type":"Superconductor type","Quantum locking confirmed":"Quantum locking confirmed","Limitation":"Limitation","Temperature (°C)":"Temperature (°C)","Reference melting point (°C)":"Reference melting point (°C)","At or above reference melting point":"At or above reference melting point","Original result (JSON)":"Original result (JSON)","Independent environmental calculations":"Independent environmental calculations","Preliminary screening only":"Preliminary screening only","Requires critical field, current, geometry and flux pinning data.":"Requires critical field, current, geometry and flux pinning data.","Reference melting point only; pressure-dependent phase changes are not modeled.":"Reference melting point only; pressure-dependent phase changes are not modeled.","Independent models, not coupled physics":"Independent models, not coupled physics","Reference density held constant":"Reference density held constant","No chemical reaction prediction":"No chemical reaction prediction","No structural failure prediction":"No structural failure prediction","No confirmed quantum locking":"No confirmed quantum locking","Educational assessment only":"Educational assessment only","Type II":"Type II"},"hy":{"Material name":"Նյութի անվանում","Reference state":"Հղման վիճակ","Gravitational force (N)":"Ձգողական ուժ (Ն)","Particle number density (1/m³)":"Մասնիկների թվային խտություն (1/մ³)","Mean particle spacing (m)":"Մասնիկների միջին հեռավորություն (մ)","Thermal energy per particle (J)":"Մեկ մասնիկի ջերմային էներգիա (Ջ)","Magnetic energy density (J/m³)":"Մագնիսական էներգիայի խտություն (Ջ/մ³)","Model":"Մոդել","Critical temperature (K)":"Կրիտիկական ջերմաստիճան (Կ)","Below critical temperature":"Կրիտիկական ջերմաստիճանից ցածր","Magnetic field present":"Մագնիսական դաշտ առկա է","Magnetic flux quantum (Wb)":"Մագնիսական հոսքի քվանտ (Վբ)","Superconductor type":"Գերհաղորդչի տեսակ","Quantum locking confirmed":"Քվանտային ամրակցումը հաստատված է","Limitation":"Սահմանափակում","Temperature (°C)":"Ջերմաստիճան (°C)","Reference melting point (°C)":"Հղման հալման ջերմաստիճան (°C)","At or above reference melting point":"Հղման հալման ջերմաստիճանին հավասար կամ ավելի բարձր","Original result (JSON)":"Սկզբնական արդյունք (JSON)","Independent environmental calculations":"Շրջակա միջավայրի անկախ հաշվարկներ","Preliminary screening only":"Միայն նախնական գնահատում","Requires critical field, current, geometry and flux pinning data.":"Անհրաժեշտ են տվյալներ կրիտիկական դաշտի, հոսանքի, երկրաչափության և մագնիսական հոսքի ամրակցման վերաբերյալ։","Reference melting point only; pressure-dependent phase changes are not modeled.":"Միայն հղման հալման ջերմաստիճանն է կիրառվում. ճնշումից կախված փուլային փոփոխությունները չեն մոդելավորվում։","Independent models, not coupled physics":"Անկախ մոդելներ, ոչ թե փոխկապակցված ֆիզիկական գործընթացներ","Reference density held constant":"Հղման խտությունը հաստատուն է համարվում","No chemical reaction prediction":"Քիմիական ռեակցիա չի կանխատեսվում","No structural failure prediction":"Կառուցվածքային խափանում չի կանխատեսվում","No confirmed quantum locking":"Քվանտային ամրակցումը հաստատված չէ","Educational assessment only":"Միայն ուսումնական գնահատում","Type II":"II տիպ"},"he":{"Material name":"שם החומר","Reference state":"מצב ייחוס","Gravitational force (N)":"כוח כבידה (N)","Particle number density (1/m³)":"צפיפות מספרית של חלקיקים (1/m³)","Mean particle spacing (m)":"מרחק ממוצע בין חלקיקים (m)","Thermal energy per particle (J)":"אנרגיה תרמית לחלקיק (J)","Magnetic energy density (J/m³)":"צפיפות אנרגיה מגנטית (J/m³)","Model":"מודל","Critical temperature (K)":"טמפרטורה קריטית (K)","Below critical temperature":"מתחת לטמפרטורה הקריטית","Magnetic field present":"קיים שדה מגנטי","Magnetic flux quantum (Wb)":"קוונט השטף המגנטי (Wb)","Superconductor type":"סוג מוליך־העל","Quantum locking confirmed":"נעילה קוונטית אושרה","Limitation":"מגבלה","Temperature (°C)":"טמפרטורה (°C)","Reference melting point (°C)":"נקודת התכה ייחוסית (°C)","At or above reference melting point":"בנקודת ההתכה הייחוסית או מעליה","Original result (JSON)":"תוצאה מקורית (JSON)","Independent environmental calculations":"חישובים סביבתיים עצמאיים","Preliminary screening only":"בדיקה ראשונית בלבד","Requires critical field, current, geometry and flux pinning data.":"נדרשים נתונים על שדה קריטי, זרם, גאומטריה ועיגון שטף מגנטי.","Reference melting point only; pressure-dependent phase changes are not modeled.":"נקודת התכה ייחוסית בלבד; שינויי פאזה תלויי לחץ אינם ממודלים.","Independent models, not coupled physics":"מודלים עצמאיים, לא פיזיקה מצומדת","Reference density held constant":"צפיפות הייחוס נשמרת קבועה","No chemical reaction prediction":"אין חיזוי של תגובה כימית","No structural failure prediction":"אין חיזוי של כשל מבני","No confirmed quantum locking":"נעילה קוונטית לא אושרה","Educational assessment only":"הערכה לימודית בלבד","Type II":"סוג II"},"ar":{"Material name":"اسم المادة","Reference state":"الحالة المرجعية","Gravitational force (N)":"قوة الجاذبية (نيوتن)","Particle number density (1/m³)":"الكثافة العددية للجسيمات (1/م³)","Mean particle spacing (m)":"متوسط المسافة بين الجسيمات (م)","Thermal energy per particle (J)":"الطاقة الحرارية لكل جسيم (جول)","Magnetic energy density (J/m³)":"كثافة الطاقة المغناطيسية (جول/م³)","Model":"النموذج","Critical temperature (K)":"درجة الحرارة الحرجة (كلفن)","Below critical temperature":"أقل من درجة الحرارة الحرجة","Magnetic field present":"وجود مجال مغناطيسي","Magnetic flux quantum (Wb)":"كم التدفق المغناطيسي (ويبر)","Superconductor type":"نوع الموصل الفائق","Quantum locking confirmed":"تم تأكيد التثبيت الكمومي","Limitation":"القيود","Temperature (°C)":"درجة الحرارة (°C)","Reference melting point (°C)":"درجة الانصهار المرجعية (°C)","At or above reference melting point":"عند درجة الانصهار المرجعية أو أعلى منها","Original result (JSON)":"النتيجة الأصلية (JSON)","Independent environmental calculations":"حسابات بيئية مستقلة","Preliminary screening only":"فحص أولي فقط","Requires critical field, current, geometry and flux pinning data.":"يلزم توفر بيانات عن المجال الحرج والتيار والهندسة وتثبيت التدفق المغناطيسي.","Reference melting point only; pressure-dependent phase changes are not modeled.":"درجة الانصهار المرجعية فقط؛ لم تُنمذج التحولات الطورية المعتمدة على الضغط.","Independent models, not coupled physics":"نماذج مستقلة وليست فيزياء مترابطة","Reference density held constant":"تُفترض الكثافة المرجعية ثابتة","No chemical reaction prediction":"لا يوجد تنبؤ بالتفاعلات الكيميائية","No structural failure prediction":"لا يوجد تنبؤ بالفشل الإنشائي","No confirmed quantum locking":"لم يُؤكد التثبيت الكمومي","Educational assessment only":"تقييم تعليمي فقط","Type II":"النوع الثاني"}}
for _locale, _phrases in _MATERIA_RESULT_TERMS.items():
    _merge_locale_display_terms(_locale, _phrases)
# Expanded laboratory and material terminology; source values remain unchanged.
_MATERIA_LAB_TERMS = {"en":{"Symbol":"Symbol","Family":"Family","State":"State","Density kg/m³":"Density kg/m³","Melting point °C":"Melting point °C","Atomic number":"Atomic number","Element":"Element","Atomic mass":"Atomic mass","Country":"Country","Measurement":"Measurement","Unit":"Unit","Source":"Source","Updated":"Updated","Reference location":"Reference location","Mass (kg)":"Mass (kg)","Pressure (Pa)":"Pressure (Pa)","Volume (liters)":"Volume (liters)","Gravity (m/s²)":"Gravity (m/s²)","Time (s)":"Time (s)","Displacement (mm)":"Displacement (mm)","Earth":"Earth","Moon":"Moon","Mars":"Mars","Venus":"Venus","Mercury":"Mercury","Jupiter cloud tops":"Jupiter cloud tops","Ideal weightlessness":"Ideal weightlessness","Aluminum":"Aluminum","Aluminium":"Aluminium","Titanium":"Titanium","Iron":"Iron","Copper":"Copper","Tungsten":"Tungsten","Gold":"Gold","Silver":"Silver","Lithium":"Lithium","Nickel":"Nickel","Silicon":"Silicon","Water":"Water","Ethanol":"Ethanol","Argon":"Argon","Helium":"Helium","Nitrogen":"Nitrogen","Oxygen":"Oxygen","Neon":"Neon","Xenon":"Xenon","Polyethylene (HDPE)":"Polyethylene (HDPE)","Silica glass":"Silica glass","Natural rubber":"Natural rubber","Graphite":"Graphite","Niobium":"Niobium","Magnesium diboride":"Magnesium diboride","Metal":"Metal","Solid":"Solid","Liquid":"Liquid","Gas":"Gas","Semiconductor":"Semiconductor","Polymer":"Polymer","Ceramic":"Ceramic","Elastomer":"Elastomer","Carbon":"Carbon","Quantum":"Quantum","Material name":"Material name","Reference state":"Reference state","Gravitational force (N)":"Gravitational force (N)","Particle number density (1/m³)":"Particle number density (1/m³)","Mean particle spacing (m)":"Mean particle spacing (m)","Thermal energy per particle (J)":"Thermal energy per particle (J)","Magnetic energy density (J/m³)":"Magnetic energy density (J/m³)","Model":"Model","Critical temperature (K)":"Critical temperature (K)","Below critical temperature":"Below critical temperature","Magnetic field present":"Magnetic field present","Magnetic flux quantum (Wb)":"Magnetic flux quantum (Wb)","Superconductor type":"Superconductor type","Quantum locking confirmed":"Quantum locking confirmed","Limitation":"Limitation","Temperature (°C)":"Temperature (°C)","Reference melting point (°C)":"Reference melting point (°C)","At or above reference melting point":"At or above reference melting point","Original result (JSON)":"Original result (JSON)","Independent environmental calculations":"Independent environmental calculations","Preliminary screening only":"Preliminary screening only","Requires critical field, current, geometry and flux pinning data.":"Requires critical field, current, geometry and flux pinning data.","Reference melting point only; pressure-dependent phase changes are not modeled.":"Reference melting point only; pressure-dependent phase changes are not modeled.","Independent models, not coupled physics":"Independent models, not coupled physics","Reference density held constant":"Reference density held constant","No chemical reaction prediction":"No chemical reaction prediction","No structural failure prediction":"No structural failure prediction","No confirmed quantum locking":"No confirmed quantum locking","Educational assessment only":"Educational assessment only","Type II":"Type II","Verified quantities are not available for this material. Showing reference locations.":"Verified quantities are not available for this material. Showing reference locations.","Rotate the globe to explore reference producing regions. Markers currently have equal size because verified resource quantities are not loaded.":"Rotate the globe to explore reference producing regions. Markers currently have equal size because verified resource quantities are not loaded.","No geographic records are loaded for this selection yet.":"No geographic records are loaded for this selection yet.","Verified reserves, production volumes, market prices, supplier availability and shipping estimates will be connected in a later stage.":"Verified reserves, production volumes, market prices, supplier availability and shipping estimates will be connected in a later stage.","Temperature screening does not confirm quantum locking.":"Temperature screening does not confirm quantum locking.","This currently compares physical properties. It does not predict chemical reactions or new compounds.":"This currently compares physical properties. It does not predict chemical reactions or new compounds.","Account module update not loaded. Public research remains available.":"Account module update not loaded. Public research remains available.","Open Motherboard":"Open Motherboard","🌐 MATERIA":"🌐 MATERIA","Scientific laboratories":"Scientific laboratories","Global Materials Atlas":"Global Materials Atlas","USGS Resource Intelligence":"USGS Resource Intelligence","Material Market Pricing":"Material Market Pricing","Materials Library":"Materials Library","Fields and Forces":"Fields and Forces","Oscillation Laboratory":"Oscillation Laboratory","Quantum Laboratory":"Quantum Laboratory","Environmental Chamber":"Environmental Chamber","Combination Laboratory":"Combination Laboratory","Select Earth view":"Select Earth view","Select material":"Select material","All materials":"All materials","All in category":"All in category","Hard materials":"Hard materials","Soft materials":"Soft materials","Solids":"Solids","Liquids":"Liquids","Gases":"Gases","Plasma":"Plasma","Composites":"Composites","Quantum materials":"Quantum materials","Globe measurement":"Globe measurement","Reference locations":"Reference locations","Total resources":"Total resources","Recoverable reserves":"Recoverable reserves","Annual production":"Annual production","Select one material to compare resource quantities consistently.":"Select one material to compare resource quantities consistently.","Resource Economics":"Resource Economics","Search materials, symbols or families":"Search materials, symbols or families","Periodic Table Reference":"Periodic Table Reference","Invisible World Laboratory":"Invisible World Laboratory","Gravitational environment":"Gravitational environment","Temperature (K)":"Temperature (K)","Magnetic field (T)":"Magnetic field (T)","Gravitational force":"Gravitational force","Oscillation & Resonance":"Oscillation & Resonance","Frequency (Hz)":"Frequency (Hz)","Amplitude (mm)":"Amplitude (mm)","Decay rate (1/s)":"Decay rate (1/s)","Oscillation period":"Oscillation period","Quantum Physics & Locking":"Quantum Physics & Locking","Superconducting material":"Superconducting material","Combined Testing Chamber":"Combined Testing Chamber","Material":"Material","Assess material":"Assess material","Material Combination Laboratory":"Material Combination Laboratory","Material A":"Material A","Material B":"Material B","Compare materials":"Compare materials","Materia V1 — Independent scientific engine":"Materia V1 — Independent scientific engine","element:Mercury":"Mercury","Hydrogen":"Hydrogen","Sodium":"Sodium","Magnesium":"Magnesium","Calcium":"Calcium","Potassium":"Potassium","Chlorine":"Chlorine","Fluorine":"Fluorine","Sulfur":"Sulfur","Sulphur":"Sulphur","Phosphorus":"Phosphorus","Zinc":"Zinc","Lead":"Lead","Tin":"Tin","Chromium":"Chromium","Manganese":"Manganese","Boron":"Boron","Beryllium":"Beryllium","Bromine":"Bromine","Iodine":"Iodine"},"my":{"Symbol":"သင်္ကေတ","Family":"အမျိုးအစားစု","State":"ဒြပ်အခြေအနေ","Density kg/m³":"သိပ်သည်းဆ kg/m³","Melting point °C":"အရည်ပျော်မှတ် °C","Atomic number":"အက်တမ်အမှတ်စဉ်","Element":"ဒြပ်စင်","Atomic mass":"အက်တမ်ဒြပ်ထု","Country":"နိုင်ငံ","Measurement":"တိုင်းတာချက်","Unit":"ယူနစ်","Source":"အရင်းအမြစ်","Updated":"ပြင်ဆင်သည့်ရက်စွဲ","Reference location":"ကိုးကားတည်နေရာ","Mass (kg)":"ဒြပ်ထု (kg)","Pressure (Pa)":"ဖိအား (Pa)","Volume (liters)":"ထုထည် (လီတာ)","Gravity (m/s²)":"ဆွဲငင်အားအရှိန် (m/s²)","Time (s)":"အချိန် (စက္ကန့်)","Displacement (mm)":"နေရာရွေ့လျားမှု (mm)","Earth":"ကမ္ဘာ","Moon":"လ","Mars":"အင်္ဂါဂြိုဟ်","Venus":"သောကြာဂြိုဟ်","Mercury":"ဗုဒ္ဓဟူးဂြိုဟ်","Jupiter cloud tops":"ကြာသပတေးဂြိုဟ် မိုးတိမ်လွှာထိပ်ပိုင်း","Ideal weightlessness":"သီအိုရီအရ အလေးချိန်မဲ့အခြေအနေ","Aluminum":"အလူမီနီယမ်","Aluminium":"အလူမီနီယမ်","Titanium":"တိုက်တေနီယမ်","Iron":"သံ","Copper":"ကြေးနီ","Tungsten":"အဖြိုက်နက်","Gold":"ရွှေ","Silver":"ငွေ","Lithium":"လီသီယမ်","Nickel":"နီကယ်","Silicon":"ဆီလီကွန်","Water":"ရေ","Ethanol":"အီသနော (အရက်ဓာတ်)","Argon":"အာဂွန်","Helium":"ဟီလီယမ်","Nitrogen":"နိုက်ထရိုဂျင်","Oxygen":"အောက်ဆီဂျင်","Neon":"နီယွန်","Xenon":"ဇီနွန်","Polyethylene (HDPE)":"သိပ်သည်းဆမြင့် ပေါလီအီသလင်း (HDPE)","Silica glass":"ဆီလီကာ ဖန်","Natural rubber":"သဘာဝရော်ဘာ","Graphite":"ဂရပ်ဖိုက် (ခဲနက်)","Niobium":"နီအိုဘီယမ်","Magnesium diboride":"မဂ္ဂနီဆီယမ် ဒိုင်ဘိုရိုက်","Metal":"သတ္တု","Solid":"အစိုင်အခဲ","Liquid":"အရည်","Gas":"ဓာတ်ငွေ့","Semiconductor":"တစ်ပိုင်းလျှပ်ကူးပစ္စည်း","Polymer":"ပေါ်လီမာ","Ceramic":"ကြွေထည်ပစ္စည်း","Elastomer":"ပျော့ပျောင်း၍ ပြန်ကျုံ့နိုင်သော ပေါ်လီမာ","Carbon":"ကာဗွန်","Quantum":"ကွမ်တမ်ဆိုင်ရာ","Material name":"ပစ္စည်းအမည်","Reference state":"ကိုးကားဒြပ်အခြေအနေ","Gravitational force (N)":"ဆွဲငင်အား (N)","Particle number density (1/m³)":"တစ်ကုဗမီတာလျှင် အမှုန်အရေအတွက် (1/m³)","Mean particle spacing (m)":"အမှုန်များကြား ပျမ်းမျှအကွာအဝေး (m)","Thermal energy per particle (J)":"အမှုန်တစ်ခုလျှင် အပူစွမ်းအင် (J)","Magnetic energy density (J/m³)":"သံလိုက်စွမ်းအင် သိပ်သည်းဆ (J/m³)","Model":"တွက်ချက်မှုပုံစံ","Critical temperature (K)":"သတ်မှတ်အရေးပါ အပူချိန် (K)","Below critical temperature":"အရေးပါ အပူချိန်အောက်တွင်","Magnetic field present":"သံလိုက်စက်ကွင်း ရှိသည်","Magnetic flux quantum (Wb)":"သံလိုက်စီးဆင်းမှု ကွမ်တမ် (Wb)","Superconductor type":"စူပါလျှပ်ကူးပစ္စည်း အမျိုးအစား","Quantum locking confirmed":"ကွမ်တမ်ပိတ်လှောင်တည်ငြိမ်မှု အတည်ပြုထားသည်","Limitation":"ကန့်သတ်ချက်","Temperature (°C)":"အပူချိန် (°C)","Reference melting point (°C)":"ကိုးကား အရည်ပျော်မှတ် (°C)","At or above reference melting point":"ကိုးကား အရည်ပျော်မှတ်နှင့် တူညီ သို့မဟုတ် အထက်","Original result (JSON)":"မူရင်းရလဒ် (JSON)","Independent environmental calculations":"သီးခြား ပတ်ဝန်းကျင်ဆိုင်ရာ တွက်ချက်မှုများ","Preliminary screening only":"ကနဦး စစ်ဆေးမှုသာ","Requires critical field, current, geometry and flux pinning data.":"သတ်မှတ်အရေးပါ စက်ကွင်း၊ လျှပ်စီးကြောင်း၊ ပုံသဏ္ဌာန်နှင့် သံလိုက်စီးဆင်းမှု ချုပ်နှောင်မှုဆိုင်ရာ ဒေတာ လိုအပ်သည်။","Reference melting point only; pressure-dependent phase changes are not modeled.":"ကိုးကား အရည်ပျော်မှတ်ကိုသာ အသုံးပြုသည်။ ဖိအားပေါ်မူတည်သော ဒြပ်အခြေအနေ ပြောင်းလဲမှုများကို မတွက်ချက်ပါ။","Independent models, not coupled physics":"သီးခြား တွက်ချက်မှုပုံစံများ၊ အပြန်အလှန်သက်ရောက်မှုများကို ပေါင်းစပ်မတွက်ချက်ပါ","Reference density held constant":"ကိုးကားသိပ်သည်းဆကို မပြောင်းလဲဘဲ ထားသည်","No chemical reaction prediction":"ဓာတုတုံ့ပြန်မှုကို မခန့်မှန်းပါ","No structural failure prediction":"ဖွဲ့စည်းပုံ ပျက်စီးမှုကို မခန့်မှန်းပါ","No confirmed quantum locking":"အတည်ပြုထားသော ကွမ်တမ်ပိတ်လှောင်တည်ငြိမ်မှု မရှိပါ","Educational assessment only":"ပညာရေးဆိုင်ရာ အကဲဖြတ်ချက်သာ","Type II":"ဒုတိယ အမျိုးအစား","Verified quantities are not available for this material. Showing reference locations.":"ဤပစ္စည်းအတွက် အတည်ပြုထားသော ပမာဏများ မရရှိနိုင်ပါ။ ကိုးကားတည်နေရာများကို ပြသထားသည်။","Rotate the globe to explore reference producing regions. Markers currently have equal size because verified resource quantities are not loaded.":"ထုတ်လုပ်ရာ ကိုးကားဒေသများကို လေ့လာရန် ကမ္ဘာလုံးကို လှည့်ပါ။ အတည်ပြုထားသော သယံဇာတပမာဏများ မရရှိသေးသဖြင့် အမှတ်အသားများ၏ အရွယ်အစား တူညီနေသည်။","No geographic records are loaded for this selection yet.":"ဤရွေးချယ်မှုအတွက် ပထဝီဝင်မှတ်တမ်းများ မဖွင့်ရသေးပါ။","Verified reserves, production volumes, market prices, supplier availability and shipping estimates will be connected in a later stage.":"အတည်ပြုထားသော သယံဇာတသိုက်များ၊ ထုတ်လုပ်မှုပမာဏများ၊ စျေးကွက်ဈေးနှုန်းများ၊ ပေးသွင်းသူများထံမှ ရရှိနိုင်မှုနှင့် သယ်ယူပို့ဆောင်ခ ခန့်မှန်းချက်များကို နောက်ပိုင်းတွင် ချိတ်ဆက်မည်။","Temperature screening does not confirm quantum locking.":"အပူချိန်စစ်ဆေးမှုတစ်ခုတည်းဖြင့် ကွမ်တမ်ပိတ်လှောင်တည်ငြိမ်မှုကို အတည်မပြုနိုင်ပါ။","This currently compares physical properties. It does not predict chemical reactions or new compounds.":"လောလောဆယ် ရုပ်ပိုင်းဆိုင်ရာ ဂုဏ်သတ္တိများကိုသာ နှိုင်းယှဉ်သည်။ ဓာတုတုံ့ပြန်မှု သို့မဟုတ် ဒြပ်ပေါင်းအသစ်များကို မခန့်မှန်းပါ။","Account module update not loaded. Public research remains available.":"အကောင့်စနစ် အပ်ဒိတ် မဖွင့်ရသေးပါ။ အများပြည်သူသုံး သုတေသနကို ဆက်လက်အသုံးပြုနိုင်သည်။","Open Motherboard":"Motherboard ဖွင့်ရန်","🌐 MATERIA":"🌐 MATERIA","Scientific laboratories":"သိပ္ပံဓာတ်ခွဲခန်းများ","Global Materials Atlas":"ကမ္ဘာလုံးဆိုင်ရာ ပစ္စည်းမြေပုံ","USGS Resource Intelligence":"USGS သယံဇာတ အချက်အလက်ဆန်းစစ်မှု","Material Market Pricing":"ပစ္စည်းစျေးကွက် ဈေးနှုန်းများ","Materials Library":"ပစ္စည်းအချက်အလက် စာကြည့်တိုက်","Fields and Forces":"စက်ကွင်းများနှင့် အားများ","Oscillation Laboratory":"တုန်ခါမှု ဓာတ်ခွဲခန်း","Quantum Laboratory":"ကွမ်တမ် ဓာတ်ခွဲခန်း","Environmental Chamber":"ပတ်ဝန်းကျင်စမ်းသပ်ခန်း","Combination Laboratory":"ပစ္စည်းပေါင်းစပ်မှု ဓာတ်ခွဲခန်း","Select Earth view":"ကမ္ဘာမြင်ကွင်း ရွေးချယ်ရန်","Select material":"ပစ္စည်း ရွေးချယ်ရန်","All materials":"ပစ္စည်းအားလုံး","All in category":"ဤအမျိုးအစားရှိ အားလုံး","Hard materials":"မာကျောသော ပစ္စည်းများ","Soft materials":"ပျော့ပျောင်းသော ပစ္စည်းများ","Solids":"အစိုင်အခဲများ","Liquids":"အရည်များ","Gases":"ဓာတ်ငွေ့များ","Plasma":"ပလာစမာ","Composites":"ပေါင်းစပ်ပစ္စည်းများ","Quantum materials":"ကွမ်တမ်ပစ္စည်းများ","Globe measurement":"ကမ္ဘာလုံးရှိ တိုင်းတာချက်","Reference locations":"ကိုးကားတည်နေရာများ","Total resources":"သယံဇာတ စုစုပေါင်း","Recoverable reserves":"ထုတ်ယူနိုင်သော သယံဇာတသိုက်များ","Annual production":"နှစ်စဉ်ထုတ်လုပ်မှု","Select one material to compare resource quantities consistently.":"သယံဇာတပမာဏများကို တစ်သမတ်တည်း နှိုင်းယှဉ်ရန် ပစ္စည်းတစ်မျိုး ရွေးချယ်ပါ။","Resource Economics":"သယံဇာတ စီးပွားရေး","Search materials, symbols or families":"ပစ္စည်းများ၊ သင်္ကေတများ သို့မဟုတ် အမျိုးအစားစုများ ရှာဖွေရန်","Periodic Table Reference":"ဒြပ်စင် အလှည့်ကျဇယား ကိုးကားချက်","Invisible World Laboratory":"မမြင်ရသော ကမ္ဘာ့ဖြစ်စဉ်များ ဓာတ်ခွဲခန်း","Gravitational environment":"ဆွဲငင်အား ပတ်ဝန်းကျင်","Temperature (K)":"အပူချိန် (K)","Magnetic field (T)":"သံလိုက်စက်ကွင်း (T)","Gravitational force":"ဆွဲငင်အား","Oscillation & Resonance":"တုန်ခါမှုနှင့် ပဲ့တင်ထပ်မှု","Frequency (Hz)":"ကြိမ်နှုန်း (Hz)","Amplitude (mm)":"တုန်ခါမှု အမြင့်ဆုံး ရွေ့လျားအကွာအဝေး (mm)","Decay rate (1/s)":"တုန်ခါမှုပမာဏ လျော့နည်းနှုန်း (1/s)","Oscillation period":"တုန်ခါမှု တစ်ပတ်ကြာချိန်","Quantum Physics & Locking":"ကွမ်တမ်ရူပဗေဒနှင့် ပိတ်လှောင်တည်ငြိမ်မှု","Superconducting material":"လျှပ်စစ်ခုခံမှုမဲ့ စူပါလျှပ်ကူးပစ္စည်း","Combined Testing Chamber":"ပေါင်းစပ်စမ်းသပ်ခန်း","Material":"ပစ္စည်း","Assess material":"ပစ္စည်းကို အကဲဖြတ်ရန်","Material Combination Laboratory":"ပစ္စည်းပေါင်းစပ်မှု ဓာတ်ခွဲခန်း","Material A":"ပစ္စည်း A","Material B":"ပစ္စည်း B","Compare materials":"ပစ္စည်းများ နှိုင်းယှဉ်ရန်","Materia V1 — Independent scientific engine":"Materia V1 — သီးခြား သိပ္ပံတွက်ချက်မှုစနစ်","element:Mercury":"ပြဒါး","Hydrogen":"ဟိုက်ဒရိုဂျင်","Sodium":"ဆိုဒီယမ်","Magnesium":"မဂ္ဂနီဆီယမ်","Calcium":"ကယ်လ်စီယမ်","Potassium":"ပိုတက်စီယမ်","Chlorine":"ကလိုရင်း","Fluorine":"ဖလိုရင်း","Sulfur":"ကန့်","Sulphur":"ကန့်","Phosphorus":"ဖော့စဖရပ်","Zinc":"သွပ်","Lead":"ခဲ","Tin":"သံဖြူ","Chromium":"ခရိုမီယမ်","Manganese":"မန်းဂနိစ်","Boron":"ဘိုရွန်","Beryllium":"ဘယ်ရီလီယမ်","Bromine":"ဘရိုမင်း","Iodine":"အိုင်အိုဒင်း"},"es":{"Symbol":"Símbolo","Family":"Familia","State":"Estado físico","Density kg/m³":"Densidad kg/m³","Melting point °C":"Punto de fusión °C","Atomic number":"Número atómico","Element":"Elemento","Atomic mass":"Masa atómica","Country":"País","Measurement":"Medición","Unit":"Unidad","Source":"Fuente","Updated":"Actualizado","Reference location":"Ubicación de referencia","Mass (kg)":"Masa (kg)","Pressure (Pa)":"Presión (Pa)","Volume (liters)":"Volumen (litros)","Gravity (m/s²)":"Gravedad (m/s²)","Time (s)":"Tiempo (s)","Displacement (mm)":"Desplazamiento (mm)","Earth":"Tierra","Moon":"Luna","Mars":"Marte","Venus":"Venus","Mercury":"Mercurio","Jupiter cloud tops":"Cimas de las nubes de Júpiter","Ideal weightlessness":"Ingravidez ideal","Aluminum":"Aluminio","Aluminium":"Aluminio","Titanium":"Titanio","Iron":"Hierro","Copper":"Cobre","Tungsten":"Wolframio","Gold":"Oro","Silver":"Plata","Lithium":"Litio","Nickel":"Níquel","Silicon":"Silicio","Water":"Agua","Ethanol":"Etanol","Argon":"Argón","Helium":"Helio","Nitrogen":"Nitrógeno","Oxygen":"Oxígeno","Neon":"Neón","Xenon":"Xenón","Polyethylene (HDPE)":"Polietileno de alta densidad (HDPE)","Silica glass":"Vidrio de sílice","Natural rubber":"Caucho natural","Graphite":"Grafito","Niobium":"Niobio","Magnesium diboride":"Diboruro de magnesio","Metal":"Metal","Solid":"Sólido","Liquid":"Líquido","Gas":"Gas","Semiconductor":"Semiconductor","Polymer":"Polímero","Ceramic":"Cerámica","Elastomer":"Elastómero","Carbon":"Carbono","Quantum":"Cuántico","Material name":"Nombre del material","Reference state":"Estado de referencia","Gravitational force (N)":"Fuerza gravitatoria (N)","Particle number density (1/m³)":"Densidad numérica de partículas (1/m³)","Mean particle spacing (m)":"Separación media entre partículas (m)","Thermal energy per particle (J)":"Energía térmica por partícula (J)","Magnetic energy density (J/m³)":"Densidad de energía magnética (J/m³)","Model":"Modelo","Critical temperature (K)":"Temperatura crítica (K)","Below critical temperature":"Por debajo de la temperatura crítica","Magnetic field present":"Campo magnético presente","Magnetic flux quantum (Wb)":"Cuanto de flujo magnético (Wb)","Superconductor type":"Tipo de superconductor","Quantum locking confirmed":"Anclaje cuántico confirmado","Limitation":"Limitación","Temperature (°C)":"Temperatura (°C)","Reference melting point (°C)":"Punto de fusión de referencia (°C)","At or above reference melting point":"En el punto de fusión de referencia o por encima","Original result (JSON)":"Resultado original (JSON)","Independent environmental calculations":"Cálculos ambientales independientes","Preliminary screening only":"Solo evaluación preliminar","Requires critical field, current, geometry and flux pinning data.":"Requiere datos de campo crítico, corriente, geometría y anclaje de flujo.","Reference melting point only; pressure-dependent phase changes are not modeled.":"Solo el punto de fusión de referencia; no se modelan cambios de fase dependientes de la presión.","Independent models, not coupled physics":"Modelos independientes, sin acoplamiento físico","Reference density held constant":"Se mantiene constante la densidad de referencia","No chemical reaction prediction":"No predice reacciones químicas","No structural failure prediction":"No predice fallos estructurales","No confirmed quantum locking":"No se confirma el anclaje cuántico","Educational assessment only":"Solo evaluación educativa","Type II":"Tipo II","Verified quantities are not available for this material. Showing reference locations.":"No hay cantidades verificadas disponibles para este material. Se muestran ubicaciones de referencia.","Rotate the globe to explore reference producing regions. Markers currently have equal size because verified resource quantities are not loaded.":"Gira el globo para explorar regiones productoras de referencia. Los marcadores tienen el mismo tamaño porque no se han cargado cantidades verificadas.","No geographic records are loaded for this selection yet.":"Aún no se han cargado registros geográficos para esta selección.","Verified reserves, production volumes, market prices, supplier availability and shipping estimates will be connected in a later stage.":"Las reservas verificadas, los volúmenes de producción, los precios del mercado, la disponibilidad de proveedores y las estimaciones de envío se conectarán en una etapa posterior.","Temperature screening does not confirm quantum locking.":"La evaluación de temperatura no confirma el anclaje cuántico.","This currently compares physical properties. It does not predict chemical reactions or new compounds.":"Actualmente compara propiedades físicas. No predice reacciones químicas ni nuevos compuestos.","Account module update not loaded. Public research remains available.":"No se ha cargado la actualización del módulo de cuentas. La investigación pública sigue disponible.","Open Motherboard":"Abrir Motherboard","🌐 MATERIA":"🌐 MATERIA","Scientific laboratories":"Laboratorios científicos","Global Materials Atlas":"Atlas mundial de materiales","USGS Resource Intelligence":"Inteligencia de recursos del USGS","Material Market Pricing":"Precios de mercado de materiales","Materials Library":"Biblioteca de materiales","Fields and Forces":"Campos y fuerzas","Oscillation Laboratory":"Laboratorio de oscilación","Quantum Laboratory":"Laboratorio cuántico","Environmental Chamber":"Cámara ambiental","Combination Laboratory":"Laboratorio de combinaciones","Select Earth view":"Seleccionar vista de la Tierra","Select material":"Seleccionar material","All materials":"Todos los materiales","All in category":"Todos en la categoría","Hard materials":"Materiales duros","Soft materials":"Materiales blandos","Solids":"Sólidos","Liquids":"Líquidos","Gases":"Gases","Plasma":"Plasma","Composites":"Materiales compuestos","Quantum materials":"Materiales cuánticos","Globe measurement":"Medición en el globo","Reference locations":"Ubicaciones de referencia","Total resources":"Recursos totales","Recoverable reserves":"Reservas recuperables","Annual production":"Producción anual","Select one material to compare resource quantities consistently.":"Selecciona un solo material para comparar de manera coherente las cantidades de recursos.","Resource Economics":"Economía de recursos","Search materials, symbols or families":"Buscar materiales, símbolos o familias","Periodic Table Reference":"Referencia de la tabla periódica","Invisible World Laboratory":"Laboratorio del mundo invisible","Gravitational environment":"Entorno gravitatorio","Temperature (K)":"Temperatura (K)","Magnetic field (T)":"Campo magnético (T)","Gravitational force":"Fuerza gravitatoria","Oscillation & Resonance":"Oscilación y resonancia","Frequency (Hz)":"Frecuencia (Hz)","Amplitude (mm)":"Amplitud (mm)","Decay rate (1/s)":"Tasa de decaimiento (1/s)","Oscillation period":"Período de oscilación","Quantum Physics & Locking":"Física cuántica y anclaje","Superconducting material":"Material superconductor","Combined Testing Chamber":"Cámara de ensayos combinados","Material":"Material","Assess material":"Evaluar material","Material Combination Laboratory":"Laboratorio de combinación de materiales","Material A":"Material A","Material B":"Material B","Compare materials":"Comparar materiales","Materia V1 — Independent scientific engine":"Materia V1 — Motor científico independiente","element:Mercury":"Mercurio","Hydrogen":"Hidrógeno","Sodium":"Sodio","Magnesium":"Magnesio","Calcium":"Calcio","Potassium":"Potasio","Chlorine":"Cloro","Fluorine":"Flúor","Sulfur":"Azufre","Sulphur":"Azufre","Phosphorus":"Fósforo","Zinc":"Zinc","Lead":"Plomo","Tin":"Estaño","Chromium":"Cromo","Manganese":"Manganeso","Boron":"Boro","Beryllium":"Berilio","Bromine":"Bromo","Iodine":"Yodo"},"hy":{"element:Mercury":"Սնդիկ","Hydrogen":"Ջրածին","Sodium":"Նատրիում","Magnesium":"Մագնեզիում","Calcium":"Կալցիում","Potassium":"Կալիում","Chlorine":"Քլոր","Fluorine":"Ֆտոր","Sulfur":"Ծծումբ","Sulphur":"Ծծումբ","Phosphorus":"Ֆոսֆոր","Zinc":"Ցինկ","Lead":"Կապար","Tin":"Անագ","Chromium":"Քրոմ","Manganese":"Մանգան","Boron":"Բոր","Beryllium":"Բերիլիում","Bromine":"Բրոմ","Iodine":"Յոդ","Aluminium":"Ալյումին"},"he":{"element:Mercury":"כספית","Hydrogen":"מימן","Sodium":"נתרן","Magnesium":"מגנזיום","Calcium":"סידן","Potassium":"אשלגן","Chlorine":"כלור","Fluorine":"פלואור","Sulfur":"גופרית","Sulphur":"גופרית","Phosphorus":"זרחן","Zinc":"אבץ","Lead":"עופרת","Tin":"בדיל","Chromium":"כרום","Manganese":"מנגן","Boron":"בורון","Beryllium":"בריליום","Bromine":"ברום","Iodine":"יוד","Aluminium":"אלומיניום"},"ar":{"element:Mercury":"الزئبق","Hydrogen":"الهيدروجين","Sodium":"الصوديوم","Magnesium":"المغنيسيوم","Calcium":"الكالسيوم","Potassium":"البوتاسيوم","Chlorine":"الكلور","Fluorine":"الفلور","Sulfur":"الكبريت","Sulphur":"الكبريت","Phosphorus":"الفوسفور","Zinc":"الزنك","Lead":"الرصاص","Tin":"القصدير","Chromium":"الكروم","Manganese":"المنغنيز","Boron":"البورون","Beryllium":"البيريليوم","Bromine":"البروم","Iodine":"اليود","Aluminium":"الألومنيوم"},"ko":{"Open Motherboard":"마더보드 열기","Scientific laboratories":"과학 실험실","Global Materials Atlas":"세계 재료 지도","USGS Resource Intelligence":"USGS 자원 정보","Material Market Pricing":"재료 시장 가격","Materials Library":"재료 자료실","Fields and Forces":"장과 힘","Oscillation Laboratory":"진동 실험실","Quantum Laboratory":"양자 실험실","Environmental Chamber":"환경 시험 챔버","Combination Laboratory":"재료 조합 실험실","Select Earth view":"지구 보기 선택","Select material":"재료 선택","All in category":"분류 내 전체","Hard materials":"경질 재료","Soft materials":"연질 재료","Solids":"고체","Liquids":"액체","Gases":"기체","Plasma":"플라스마","Composites":"복합재료","Quantum materials":"양자 재료","Globe measurement":"지구본 측정 항목","Reference locations":"참고 위치","Total resources":"총자원량","Recoverable reserves":"회수 가능 매장량","Annual production":"연간 생산량","Select one material to compare resource quantities consistently.":"자원량을 일관되게 비교하려면 재료 하나를 선택하세요.","Resource Economics":"자원 경제학","Search materials, symbols or families":"재료, 기호 또는 재료 계열 검색","Periodic Table Reference":"주기율표 참고 자료","Invisible World Laboratory":"보이지 않는 세계 실험실","Gravitational environment":"중력 환경","Temperature (K)":"온도 (K)","Magnetic field (T)":"자기장 (T)","Gravitational force":"중력","Oscillation & Resonance":"진동과 공명","Frequency (Hz)":"주파수 (Hz)","Amplitude (mm)":"진폭 (mm)","Decay rate (1/s)":"감쇠율 (1/s)","Oscillation period":"진동 주기","Quantum Physics & Locking":"양자 물리학과 양자 고정","Superconducting material":"초전도 재료","Combined Testing Chamber":"복합 시험 챔버","Material":"재료","Assess material":"재료 평가","Material Combination Laboratory":"재료 조합 실험실","Material A":"재료 A","Material B":"재료 B","Compare materials":"재료 비교","Materia V1 — Independent scientific engine":"Materia V1 — 독립 과학 엔진","Global Materials, Environmental Forces & Quantum Physics Laboratory":"세계 재료, 환경력 및 양자 물리학 실험실","Temperature screening does not confirm quantum locking.":"온도만으로는 양자 고정 여부를 확인할 수 없습니다.","This currently compares physical properties. It does not predict chemical reactions or new compounds.":"현재는 물리적 특성을 비교합니다. 화학 반응이나 새로운 화합물을 예측하지 않습니다.","Verified quantities are not available for this material. Showing reference locations.":"이 재료에 대한 검증된 수량이 없습니다. 참고 위치를 표시합니다.","No geographic records are loaded for this selection yet.":"이 선택에 해당하는 지리적 기록이 아직 없습니다.","Rotate the globe to explore reference producing regions. Markers currently have equal size because verified resource quantities are not loaded.":"지구본을 회전하여 참고 생산 지역을 살펴보세요. 검증된 자원량이 아직 로드되지 않았으므로 현재 표시는 모두 같은 크기입니다.","Verified reserves, production volumes, market prices, supplier availability and shipping estimates will be connected in a later stage.":"검증된 매장량, 생산량, 시장 가격, 공급업체의 공급 가능 여부 및 배송 예상 정보는 이후 단계에서 연결할 예정입니다."},"vi":{"Open Motherboard":"Mở bảng điều khiển trung tâm","Scientific laboratories":"Các phòng thí nghiệm khoa học","Global Materials Atlas":"Bản đồ vật liệu toàn cầu","USGS Resource Intelligence":"Thông tin tài nguyên USGS","Material Market Pricing":"Giá vật liệu trên thị trường","Materials Library":"Thư viện vật liệu","Fields and Forces":"Trường và lực","Oscillation Laboratory":"Phòng thí nghiệm dao động","Quantum Laboratory":"Phòng thí nghiệm lượng tử","Environmental Chamber":"Buồng thử nghiệm môi trường","Combination Laboratory":"Phòng thí nghiệm kết hợp vật liệu","Select Earth view":"Chọn chế độ xem Trái Đất","Select material":"Chọn vật liệu","All materials":"Tất cả vật liệu","All in category":"Tất cả trong danh mục","Hard materials":"Vật liệu cứng","Soft materials":"Vật liệu mềm","Solids":"Chất rắn","Liquids":"Chất lỏng","Gases":"Chất khí","Plasma":"Trạng thái plasma","Composites":"Vật liệu composite","Quantum materials":"Vật liệu lượng tử","Globe measurement":"Chỉ số trên quả địa cầu","Reference locations":"Vị trí tham chiếu","Total resources":"Tổng tài nguyên","Recoverable reserves":"Trữ lượng có thể thu hồi","Annual production":"Sản lượng hằng năm","Select one material to compare resource quantities consistently.":"Chọn một vật liệu để so sánh lượng tài nguyên một cách nhất quán.","Resource Economics":"Kinh tế tài nguyên","Search materials, symbols or families":"Tìm kiếm vật liệu, ký hiệu hoặc họ vật liệu","Periodic Table Reference":"Tham chiếu bảng tuần hoàn","Invisible World Laboratory":"Phòng thí nghiệm thế giới vô hình","Gravitational environment":"Môi trường trọng lực","Temperature (K)":"Nhiệt độ (K)","Magnetic field (T)":"Từ trường (T)","Gravitational force":"Lực hấp dẫn","Oscillation & Resonance":"Dao động và cộng hưởng","Frequency (Hz)":"Tần số (Hz)","Amplitude (mm)":"Biên độ (mm)","Decay rate (1/s)":"Tốc độ suy giảm (1/s)","Oscillation period":"Chu kỳ dao động","Quantum Physics & Locking":"Vật lý lượng tử và khóa lượng tử","Superconducting material":"Vật liệu siêu dẫn","Combined Testing Chamber":"Buồng thử nghiệm kết hợp","Material":"Vật liệu","Assess material":"Đánh giá vật liệu","Material Combination Laboratory":"Phòng thí nghiệm kết hợp vật liệu","Material A":"Vật liệu A","Material B":"Vật liệu B","Compare materials":"So sánh vật liệu","Materia V1 — Independent scientific engine":"Materia V1 — Công cụ khoa học độc lập","Global Materials, Environmental Forces & Quantum Physics Laboratory":"Phòng thí nghiệm vật liệu toàn cầu, các lực môi trường và vật lý lượng tử","Mass (kg)":"Khối lượng (kg)","Pressure (Pa)":"Áp suất (Pa)","Volume (liters)":"Thể tích (L)","Gravity (m/s²)":"Gia tốc trọng trường (m/s²)","Time (s)":"Thời gian (s)","Displacement (mm)":"Độ dịch chuyển (mm)","Temperature screening does not confirm quantum locking.":"Chỉ sàng lọc theo nhiệt độ không xác nhận được hiện tượng khóa lượng tử.","This currently compares physical properties. It does not predict chemical reactions or new compounds.":"Hiện tại công cụ chỉ so sánh các tính chất vật lý, không dự đoán phản ứng hóa học hoặc hợp chất mới.","Verified quantities are not available for this material. Showing reference locations.":"Chưa có số lượng đã được xác minh cho vật liệu này. Đang hiển thị các vị trí tham chiếu.","No geographic records are loaded for this selection yet.":"Chưa có dữ liệu địa lý cho lựa chọn này.","Rotate the globe to explore reference producing regions. Markers currently have equal size because verified resource quantities are not loaded.":"Xoay quả địa cầu để khám phá các khu vực sản xuất tham chiếu. Hiện tại các điểm đánh dấu có cùng kích thước vì chưa tải số lượng tài nguyên đã xác minh.","Verified reserves, production volumes, market prices, supplier availability and shipping estimates will be connected in a later stage.":"Trữ lượng đã xác minh, sản lượng, giá thị trường, khả năng cung ứng của nhà cung cấp và ước tính vận chuyển sẽ được kết nối ở giai đoạn sau."},"th":{"Open Motherboard":"เปิดแผงควบคุมหลัก","Scientific laboratories":"ห้องปฏิบัติการวิทยาศาสตร์","Global Materials Atlas":"แผนที่วัสดุทั่วโลก","USGS Resource Intelligence":"ข้อมูลทรัพยากร USGS","Material Market Pricing":"ราคาวัสดุในตลาด","Materials Library":"คลังข้อมูลวัสดุ","Fields and Forces":"สนามและแรง","Oscillation Laboratory":"ห้องปฏิบัติการการสั่น","Quantum Laboratory":"ห้องปฏิบัติการควอนตัม","Environmental Chamber":"ห้องทดสอบสภาพแวดล้อม","Combination Laboratory":"ห้องปฏิบัติการผสมวัสดุ","Select Earth view":"เลือกมุมมองโลก","Select material":"เลือกวัสดุ","All materials":"วัสดุทั้งหมด","All in category":"ทั้งหมดในหมวดหมู่","Hard materials":"วัสดุแข็ง","Soft materials":"วัสดุอ่อน","Solids":"ของแข็ง","Liquids":"ของเหลว","Gases":"ก๊าซ","Plasma":"พลาสมา","Composites":"วัสดุผสม","Quantum materials":"วัสดุควอนตัม","Globe measurement":"ตัวชี้วัดบนลูกโลก","Reference locations":"ตำแหน่งอ้างอิง","Total resources":"ทรัพยากรรวม","Recoverable reserves":"ปริมาณสำรองที่สามารถสกัดได้","Annual production":"การผลิตรายปี","Select one material to compare resource quantities consistently.":"เลือกวัสดุหนึ่งชนิดเพื่อเปรียบเทียบปริมาณทรัพยากรอย่างสอดคล้องกัน","Resource Economics":"เศรษฐศาสตร์ทรัพยากร","Search materials, symbols or families":"ค้นหาวัสดุ สัญลักษณ์ หรือกลุ่มวัสดุ","Periodic Table Reference":"ข้อมูลอ้างอิงตารางธาตุ","Invisible World Laboratory":"ห้องปฏิบัติการโลกที่มองไม่เห็น","Gravitational environment":"สภาพแวดล้อมแรงโน้มถ่วง","Temperature (K)":"อุณหภูมิ (K)","Magnetic field (T)":"สนามแม่เหล็ก (T)","Gravitational force":"แรงโน้มถ่วง","Oscillation & Resonance":"การสั่นและการสั่นพ้อง","Frequency (Hz)":"ความถี่ (Hz)","Amplitude (mm)":"แอมพลิจูด (mm)","Decay rate (1/s)":"อัตราการลดทอน (1/s)","Oscillation period":"คาบการสั่น","Quantum Physics & Locking":"ฟิสิกส์ควอนตัมและการตรึงควอนตัม","Superconducting material":"วัสดุตัวนำยวดยิ่ง","Combined Testing Chamber":"ห้องทดสอบแบบรวม","Material":"วัสดุ","Assess material":"ประเมินวัสดุ","Material Combination Laboratory":"ห้องปฏิบัติการผสมวัสดุ","Material A":"วัสดุ A","Material B":"วัสดุ B","Compare materials":"เปรียบเทียบวัสดุ","Materia V1 — Independent scientific engine":"Materia V1 — ระบบคำนวณวิทยาศาสตร์อิสระ","Global Materials, Environmental Forces & Quantum Physics Laboratory":"ห้องปฏิบัติการวัสดุทั่วโลก แรงในสภาพแวดล้อม และฟิสิกส์ควอนตัม","Mass (kg)":"มวล (kg)","Pressure (Pa)":"ความดัน (Pa)","Volume (liters)":"ปริมาตร (L)","Gravity (m/s²)":"ความเร่งเนื่องจากแรงโน้มถ่วง (m/s²)","Time (s)":"เวลา (s)","Displacement (mm)":"การกระจัด (mm)","Temperature screening does not confirm quantum locking.":"การตรวจสอบอุณหภูมิเพียงอย่างเดียวไม่ยืนยันการตรึงควอนตัม","This currently compares physical properties. It does not predict chemical reactions or new compounds.":"ขณะนี้ระบบเปรียบเทียบคุณสมบัติทางกายภาพเท่านั้น ไม่ได้ทำนายปฏิกิริยาเคมีหรือสารประกอบใหม่","Verified quantities are not available for this material. Showing reference locations.":"ไม่มีข้อมูลปริมาณที่ยืนยันแล้วสำหรับวัสดุนี้ จึงแสดงตำแหน่งอ้างอิง","No geographic records are loaded for this selection yet.":"ยังไม่มีข้อมูลตำแหน่งทางภูมิศาสตร์สำหรับตัวเลือกนี้","Rotate the globe to explore reference producing regions. Markers currently have equal size because verified resource quantities are not loaded.":"หมุนลูกโลกเพื่อสำรวจภูมิภาคผู้ผลิตที่ใช้อ้างอิง ขณะนี้เครื่องหมายมีขนาดเท่ากัน เนื่องจากยังไม่ได้โหลดข้อมูลปริมาณทรัพยากรที่ตรวจสอบแล้ว","Verified reserves, production volumes, market prices, supplier availability and shipping estimates will be connected in a later stage.":"ข้อมูลปริมาณสำรองที่ยืนยันแล้ว ปริมาณการผลิต ราคาตลาด ความพร้อมของผู้จัดหา และค่าประมาณการขนส่งจะเชื่อมต่อในขั้นตอนต่อไป"},"nb":{"Open Motherboard":"Åpne hovedportalen","Scientific laboratories":"Vitenskapelige laboratorier","Global Materials Atlas":"Globalt materialatlas","USGS Resource Intelligence":"Ressursinformasjon fra USGS","Material Market Pricing":"Markedspriser på materialer","Materials Library":"Materialbibliotek","Fields and Forces":"Felt og krefter","Oscillation Laboratory":"Svingningslaboratorium","Quantum Laboratory":"Kvantefysikklaboratorium","Environmental Chamber":"Miljøtestkammer","Combination Laboratory":"Materialkombinasjonslaboratorium","Select Earth view":"Velg visning av jorden","Select material":"Velg materiale","All materials":"Alle materialer","All in category":"Alle i kategorien","Hard materials":"Harde materialer","Soft materials":"Myke materialer","Solids":"Faste stoffer","Liquids":"Væsker","Gases":"Gasser","Plasma":"Plasmatilstand","Composites":"Komposittmaterialer","Quantum materials":"Kvantematerialer","Globe measurement":"Måleparameter på globusen","Reference locations":"Referansesteder","Total resources":"Totale ressurser","Recoverable reserves":"Utvinnbare reserver","Annual production":"Årlig produksjon","Select one material to compare resource quantities consistently.":"Velg ett materiale for å sammenligne ressursmengder på en konsistent måte.","Resource Economics":"Ressursøkonomi","Search materials, symbols or families":"Søk etter materialer, symboler eller materialgrupper","Periodic Table Reference":"Referanse til periodesystemet","Invisible World Laboratory":"Laboratorium for den usynlige verden","Gravitational environment":"Gravitasjonsmiljø","Temperature (K)":"Temperatur (K)","Magnetic field (T)":"Magnetfelt (T)","Gravitational force":"Gravitasjonskraft","Oscillation & Resonance":"Svingning og resonans","Frequency (Hz)":"Frekvens (Hz)","Amplitude (mm)":"Svingningsamplitude (mm)","Decay rate (1/s)":"Dempingsrate (1/s)","Oscillation period":"Svingningsperiode","Quantum Physics & Locking":"Kvantefysikk og kvantelåsing","Superconducting material":"Superledende materiale","Combined Testing Chamber":"Kombinert testkammer","Material":"Materiale","Assess material":"Vurder materiale","Material Combination Laboratory":"Laboratorium for materialkombinasjon","Material A":"Materiale A","Material B":"Materiale B","Compare materials":"Sammenlign materialer","Materia V1 — Independent scientific engine":"Materia V1 — Uavhengig vitenskapelig beregningsmotor","Global Materials, Environmental Forces & Quantum Physics Laboratory":"Laboratorium for globale materialer, miljøkrefter og kvantefysikk","Mass (kg)":"Masse (kg)","Pressure (Pa)":"Trykk (Pa)","Volume (liters)":"Volum (liter)","Gravity (m/s²)":"Tyngdeakselerasjon (m/s²)","Time (s)":"Tid (s)","Displacement (mm)":"Forskyvning (mm)","Temperature screening does not confirm quantum locking.":"Temperaturvurdering alene bekrefter ikke kvantelåsing.","This currently compares physical properties. It does not predict chemical reactions or new compounds.":"Dette sammenligner for øyeblikket fysiske egenskaper. Det forutsier ikke kjemiske reaksjoner eller nye forbindelser.","Verified quantities are not available for this material. Showing reference locations.":"Verifiserte mengder er ikke tilgjengelige for dette materialet. Viser referansesteder.","No geographic records are loaded for this selection yet.":"Ingen geografiske data er lastet inn for dette valget ennå.","Rotate the globe to explore reference producing regions. Markers currently have equal size because verified resource quantities are not loaded.":"Drei globusen for å utforske referanseområder for produksjon. Markørene har foreløpig lik størrelse fordi verifiserte ressursmengder ikke er lastet inn.","Verified reserves, production volumes, market prices, supplier availability and shipping estimates will be connected in a later stage.":"Verifiserte reserver, produksjonsmengder, markedspriser, leverandørtilgjengelighet og fraktanslag vil bli koblet til i en senere fase."},"lt":{"Open Motherboard":"Atverti pagrindinį portalą","Scientific laboratories":"Mokslinės laboratorijos","Global Materials Atlas":"Pasaulio medžiagų atlasas","USGS Resource Intelligence":"USGS išteklių informacija","Material Market Pricing":"Medžiagų rinkos kainos","Materials Library":"Medžiagų biblioteka","Fields and Forces":"Laukai ir jėgos","Oscillation Laboratory":"Virpesių laboratorija","Quantum Laboratory":"Kvantinės fizikos laboratorija","Environmental Chamber":"Aplinkos bandymų kamera","Combination Laboratory":"Medžiagų derinimo laboratorija","Select Earth view":"Pasirinkti Žemės vaizdą","Select material":"Pasirinkti medžiagą","All materials":"Visos medžiagos","All in category":"Visos kategorijos medžiagos","Hard materials":"Kietos medžiagos","Soft materials":"Minkštos medžiagos","Solids":"Kietieji kūnai","Liquids":"Skysčiai","Gases":"Dujos","Plasma":"Plazma","Composites":"Kompozitai","Quantum materials":"Kvantinės medžiagos","Globe measurement":"Gaublyje rodomas rodiklis","Reference locations":"Referencinės vietos","Total resources":"Bendrieji ištekliai","Recoverable reserves":"Išgaunamos atsargos","Annual production":"Metinė gamyba","Select one material to compare resource quantities consistently.":"Pasirinkite vieną medžiagą, kad nuosekliai palygintumėte išteklių kiekius.","Resource Economics":"Išteklių ekonomika","Search materials, symbols or families":"Ieškoti medžiagų, simbolių ar medžiagų grupių","Periodic Table Reference":"Periodinės elementų lentelės nuoroda","Invisible World Laboratory":"Nematomo pasaulio laboratorija","Gravitational environment":"Gravitacinė aplinka","Temperature (K)":"Temperatūra (K)","Magnetic field (T)":"Magnetinis laukas (T)","Gravitational force":"Gravitacijos jėga","Oscillation & Resonance":"Virpesiai ir rezonansas","Frequency (Hz)":"Dažnis (Hz)","Amplitude (mm)":"Amplitudė (mm)","Decay rate (1/s)":"Slopinimo koeficientas (1/s)","Oscillation period":"Virpesių periodas","Quantum Physics & Locking":"Kvantinė fizika ir kvantinis fiksavimas","Superconducting material":"Superlaidžioji medžiaga","Combined Testing Chamber":"Kombinuotų bandymų kamera","Material":"Medžiaga","Assess material":"Įvertinti medžiagą","Material Combination Laboratory":"Medžiagų derinimo laboratorija","Material A":"Medžiaga A","Material B":"Medžiaga B","Compare materials":"Palyginti medžiagas","Materia V1 — Independent scientific engine":"Materia V1 — Nepriklausomas mokslinis skaičiavimo modulis","Global Materials, Environmental Forces & Quantum Physics Laboratory":"Pasaulio medžiagų, aplinkos jėgų ir kvantinės fizikos laboratorija","Mass (kg)":"Masė (kg)","Pressure (Pa)":"Slėgis (Pa)","Volume (liters)":"Tūris (litrai)","Gravity (m/s²)":"Gravitacinis pagreitis (m/s²)","Time (s)":"Laikas (s)","Displacement (mm)":"Poslinkis (mm)","Temperature screening does not confirm quantum locking.":"Vien temperatūros patikra nepatvirtina kvantinio fiksavimo.","This currently compares physical properties. It does not predict chemical reactions or new compounds.":"Šiuo metu lyginamos tik fizinės savybės. Cheminės reakcijos ar nauji junginiai neprognozuojami.","Verified quantities are not available for this material. Showing reference locations.":"Patvirtintų šios medžiagos kiekių nėra. Rodomos referencinės vietos.","No geographic records are loaded for this selection yet.":"Šiam pasirinkimui geografinių duomenų dar neįkelta.","Rotate the globe to explore reference producing regions. Markers currently have equal size because verified resource quantities are not loaded.":"Sukite gaublį ir tyrinėkite referencinius gamybos regionus. Šiuo metu žymekliai yra vienodo dydžio, nes patikrinti išteklių kiekiai neįkelti.","Verified reserves, production volumes, market prices, supplier availability and shipping estimates will be connected in a later stage.":"Patikrintos atsargos, gamybos apimtys, rinkos kainos, tiekėjų prieinamumas ir siuntimo įverčiai bus prijungti vėlesniame etape."},"be":{"Open Motherboard":"Адкрыць галоўны партал","Scientific laboratories":"Навуковыя лабараторыі","Global Materials Atlas":"Сусветны атлас матэрыялаў","USGS Resource Intelligence":"Інфармацыя аб рэсурсах USGS","Material Market Pricing":"Рынкавыя цэны на матэрыялы","Materials Library":"Бібліятэка матэрыялаў","Fields and Forces":"Палі і сілы","Oscillation Laboratory":"Лабараторыя ваганняў","Quantum Laboratory":"Квантавая лабараторыя","Environmental Chamber":"Камера выпрабаванняў навакольнага асяроддзя","Combination Laboratory":"Лабараторыя спалучэння матэрыялаў","Select Earth view":"Выбраць выгляд Зямлі","Select material":"Выбраць матэрыял","All materials":"Усе матэрыялы","All in category":"Усе матэрыялы катэгорыі","Hard materials":"Цвёрдыя матэрыялы","Soft materials":"Мяккія матэрыялы","Solids":"Цвёрдыя целы","Liquids":"Вадкасці","Gases":"Газы","Plasma":"Плазма","Composites":"Кампазіты","Quantum materials":"Квантавыя матэрыялы","Globe measurement":"Паказчык на глобусе","Reference locations":"Даведачныя месцы","Total resources":"Агульныя рэсурсы","Recoverable reserves":"Запасы, прыдатныя для здабычы","Annual production":"Гадавая вытворчасць","Select one material to compare resource quantities consistently.":"Выберыце адзін матэрыял, каб паслядоўна параўнаць колькасць рэсурсаў.","Resource Economics":"Эканоміка рэсурсаў","Search materials, symbols or families":"Пошук матэрыялаў, сімвалаў або груп","Periodic Table Reference":"Даведнік па перыядычнай табліцы","Invisible World Laboratory":"Лабараторыя нябачнага свету","Gravitational environment":"Гравітацыйнае асяроддзе","Temperature (K)":"Тэмпература (K)","Magnetic field (T)":"Магнітнае поле (T)","Gravitational force":"Сіла цяжару","Oscillation & Resonance":"Ваганні і рэзананс","Frequency (Hz)":"Частата (Hz)","Amplitude (mm)":"Амплітуда (mm)","Decay rate (1/s)":"Каэфіцыент згасання (1/s)","Oscillation period":"Перыяд ваганняў","Quantum Physics & Locking":"Квантавая фізіка і квантавая фіксацыя","Superconducting material":"Звышправодны матэрыял","Combined Testing Chamber":"Камбінаваная выпрабавальная камера","Material":"Матэрыял","Assess material":"Ацаніць матэрыял","Material Combination Laboratory":"Лабараторыя спалучэння матэрыялаў","Material A":"Матэрыял A","Material B":"Матэрыял B","Compare materials":"Параўнаць матэрыялы","Materia V1 — Independent scientific engine":"Materia V1 — Незалежны навуковы вылічальны модуль","Global Materials, Environmental Forces & Quantum Physics Laboratory":"Лабараторыя сусветных матэрыялаў, сіл навакольнага асяроддзя і квантавай фізікі","Mass (kg)":"Маса (kg)","Pressure (Pa)":"Ціск (Pa)","Volume (liters)":"Аб’ём (літры)","Gravity (m/s²)":"Паскарэнне свабоднага падзення (m/s²)","Time (s)":"Час (s)","Displacement (mm)":"Перамяшчэнне (mm)","Temperature screening does not confirm quantum locking.":"Праверка тэмпературы сама па сабе не пацвярджае квантавую фіксацыю.","This currently compares physical properties. It does not predict chemical reactions or new compounds.":"Цяпер параўноўваюцца фізічныя ўласцівасці. Хімічныя рэакцыі і новыя злучэнні не прадказваюцца.","Verified quantities are not available for this material. Showing reference locations.":"Правераныя аб’ёмы гэтага матэрыялу недаступныя. Паказваюцца даведачныя месцы.","No geographic records are loaded for this selection yet.":"Для гэтага выбару геаграфічныя даныя яшчэ не загружаны.","Rotate the globe to explore reference producing regions. Markers currently have equal size because verified resource quantities are not loaded.":"Паварочвайце глобус, каб даследаваць даведачныя рэгіёны вытворчасці. Пакуль пазнакі маюць аднолькавы памер, бо правераныя колькасці рэсурсаў не загружаны.","Verified reserves, production volumes, market prices, supplier availability and shipping estimates will be connected in a later stage.":"Правераныя запасы, аб’ёмы вытворчасці, рынкавыя цэны, даступнасць пастаўшчыкоў і ацэнкі дастаўкі будуць падключаны пазней."},"ka":{"Open Motherboard":"მთავარი პორტალის გახსნა","Scientific laboratories":"სამეცნიერო ლაბორატორიები","Global Materials Atlas":"მასალების მსოფლიო ატლასი","USGS Resource Intelligence":"USGS-ის რესურსების ინფორმაცია","Material Market Pricing":"მასალების საბაზრო ფასები","Materials Library":"მასალების ბიბლიოთეკა","Fields and Forces":"ველები და ძალები","Oscillation Laboratory":"რხევების ლაბორატორია","Quantum Laboratory":"კვანტური ფიზიკის ლაბორატორია","Environmental Chamber":"გარემოს პირობების საცდელი კამერა","Combination Laboratory":"მასალების კომბინირების ლაბორატორია","Select Earth view":"დედამიწის ხედის არჩევა","Select material":"მასალის არჩევა","All materials":"ყველა მასალა","All in category":"ყველა მასალა კატეგორიაში","Hard materials":"მაგარი მასალები","Soft materials":"რბილი მასალები","Solids":"მყარი სხეულები","Liquids":"სითხეები","Gases":"აირები","Plasma":"პლაზმა","Composites":"კომპოზიტური მასალები","Quantum materials":"კვანტური მასალები","Globe measurement":"გლობუსზე გამოსახული მაჩვენებელი","Reference locations":"საცნობარო ადგილები","Total resources":"მთლიანი რესურსები","Recoverable reserves":"მოპოვებადი მარაგები","Annual production":"წლიური წარმოება","Select one material to compare resource quantities consistently.":"რესურსების რაოდენობის თანმიმდევრული შედარებისთვის აირჩიეთ ერთი მასალა.","Resource Economics":"რესურსების ეკონომიკა","Search materials, symbols or families":"მასალების, სიმბოლოების ან ჯგუფების ძიება","Periodic Table Reference":"პერიოდული სისტემის ცნობარი","Invisible World Laboratory":"უხილავი სამყაროს ლაბორატორია","Gravitational environment":"გრავიტაციული გარემო","Temperature (K)":"ტემპერატურა (K)","Magnetic field (T)":"მაგნიტური ველი (T)","Gravitational force":"გრავიტაციული ძალა","Oscillation & Resonance":"რხევა და რეზონანსი","Frequency (Hz)":"სიხშირე (Hz)","Amplitude (mm)":"ამპლიტუდა (mm)","Decay rate (1/s)":"მილევის სიჩქარე (1/s)","Oscillation period":"რხევის პერიოდი","Quantum Physics & Locking":"კვანტური ფიზიკა და კვანტური ჩაკეტვა","Superconducting material":"ზეგამტარი მასალა","Combined Testing Chamber":"კომბინირებული საცდელი კამერა","Material":"მასალა","Assess material":"მასალის შეფასება","Material Combination Laboratory":"მასალების კომბინირების ლაბორატორია","Material A":"მასალა A","Material B":"მასალა B","Compare materials":"მასალების შედარება","Materia V1 — Independent scientific engine":"Materia V1 — დამოუკიდებელი სამეცნიერო გამოთვლითი სისტემა","Global Materials, Environmental Forces & Quantum Physics Laboratory":"მსოფლიო მასალების, გარემოს ძალებისა და კვანტური ფიზიკის ლაბორატორია","Mass (kg)":"მასა (kg)","Pressure (Pa)":"წნევა (Pa)","Volume (liters)":"მოცულობა (ლიტრი)","Gravity (m/s²)":"გრავიტაციული აჩქარება (m/s²)","Time (s)":"დრო (s)","Displacement (mm)":"გადაადგილება (mm)","Temperature screening does not confirm quantum locking.":"მხოლოდ ტემპერატურის შემოწმება არ ადასტურებს კვანტურ ჩაკეტვას.","This currently compares physical properties. It does not predict chemical reactions or new compounds.":"ამჟამად შედარებულია მხოლოდ ფიზიკური თვისებები. ქიმიური რეაქციებისა და ახალი ნაერთების პროგნოზირება არ ხდება.","Verified quantities are not available for this material. Showing reference locations.":"ამ მასალის დადასტურებული რაოდენობები ხელმისაწვდომი არ არის. ნაჩვენებია საცნობარო ადგილები.","No geographic records are loaded for this selection yet.":"ამ არჩევანისთვის გეოგრაფიული მონაცემები ჯერ არ არის ჩატვირთული.","Rotate the globe to explore reference producing regions. Markers currently have equal size because verified resource quantities are not loaded.":"დაატრიალეთ გლობუსი წარმოების საცნობარო რეგიონების შესასწავლად. ამჟამად ნიშნულები ერთნაირი ზომისაა, რადგან რესურსების დადასტურებული რაოდენობები არ არის ჩატვირთული.","Verified reserves, production volumes, market prices, supplier availability and shipping estimates will be connected in a later stage.":"დადასტურებული მარაგები, წარმოების მოცულობები, საბაზრო ფასები, მომწოდებელთა ხელმისაწვდომობა და გადაზიდვის შეფასებები მოგვიანებით დაუკავშირდება."},"mn":{"Open Motherboard":"Үндсэн порталыг нээх","Scientific laboratories":"Шинжлэх ухааны лабораториуд","Global Materials Atlas":"Дэлхийн материалын атлас","USGS Resource Intelligence":"USGS-ийн нөөцийн мэдээлэл","Material Market Pricing":"Материалын зах зээлийн үнэ","Materials Library":"Материалын сан","Fields and Forces":"Орон ба хүч","Oscillation Laboratory":"Хэлбэлзлийн лаборатори","Quantum Laboratory":"Квантын лаборатори","Environmental Chamber":"Орчны туршилтын камер","Combination Laboratory":"Материал хослуулах лаборатори","Select Earth view":"Дэлхийн харагдацыг сонгох","Select material":"Материал сонгох","All materials":"Бүх материал","All in category":"Ангиллын бүх материал","Hard materials":"Хатуу материал","Soft materials":"Зөөлөн материал","Solids":"Хатуу биет","Liquids":"Шингэн","Gases":"Хий","Plasma":"Плазм","Composites":"Нийлмэл материал","Quantum materials":"Квантын материал","Globe measurement":"Дэлхийн бөмбөрцөг дээрх хэмжигдэхүүн","Reference locations":"Лавлах байршлууд","Total resources":"Нийт нөөц","Recoverable reserves":"Олборлох боломжтой нөөц","Annual production":"Жилийн үйлдвэрлэл","Select one material to compare resource quantities consistently.":"Нөөцийн хэмжээг ижил нөхцөлөөр харьцуулахын тулд нэг материал сонгоно уу.","Resource Economics":"Нөөцийн эдийн засаг","Search materials, symbols or families":"Материал, тэмдэг эсвэл бүлгээр хайх","Periodic Table Reference":"Үелэх системийн лавлах","Invisible World Laboratory":"Үл үзэгдэх ертөнцийн лаборатори","Gravitational environment":"Таталцлын орчин","Temperature (K)":"Температур (K)","Magnetic field (T)":"Соронзон орон (T)","Gravitational force":"Таталцлын хүч","Oscillation & Resonance":"Хэлбэлзэл ба резонанс","Frequency (Hz)":"Давтамж (Hz)","Amplitude (mm)":"Далайц (mm)","Decay rate (1/s)":"Унтралтын хурд (1/s)","Oscillation period":"Хэлбэлзлийн үе","Quantum Physics & Locking":"Квантын физик ба квант түгжээ","Superconducting material":"Хэт дамжуулагч материал","Combined Testing Chamber":"Хосолсон туршилтын камер","Material":"Материал","Assess material":"Материалыг үнэлэх","Material Combination Laboratory":"Материал хослуулах лаборатори","Material A":"Материал A","Material B":"Материал B","Compare materials":"Материал харьцуулах","Materia V1 — Independent scientific engine":"Materia V1 — Бие даасан шинжлэх ухааны тооцооллын систем","Global Materials, Environmental Forces & Quantum Physics Laboratory":"Дэлхийн материал, орчны хүч, квантын физикийн лаборатори","Mass (kg)":"Масс (kg)","Pressure (Pa)":"Даралт (Pa)","Volume (liters)":"Эзлэхүүн (литр)","Gravity (m/s²)":"Таталцлын хурдатгал (m/s²)","Time (s)":"Хугацаа (s)","Displacement (mm)":"Шилжилт (mm)","Temperature screening does not confirm quantum locking.":"Зөвхөн температурыг шалгах нь квант түгжээг батлахгүй.","This currently compares physical properties. It does not predict chemical reactions or new compounds.":"Одоогоор зөвхөн физик шинж чанарыг харьцуулна. Химийн урвал болон шинэ нэгдлийг таамаглахгүй.","Verified quantities are not available for this material. Showing reference locations.":"Энэ материалын баталгаажсан тоо хэмжээ байхгүй. Лавлах байршлыг харуулж байна.","No geographic records are loaded for this selection yet.":"Энэ сонголтод газарзүйн мэдээлэл хараахан ачаалагдаагүй байна.","Rotate the globe to explore reference producing regions. Markers currently have equal size because verified resource quantities are not loaded.":"Үйлдвэрлэгч лавлах бүс нутгийг судлахын тулд бөмбөрцгийг эргүүлнэ үү. Баталгаажуулсан нөөцийн хэмжээ ачаалагдаагүй тул тэмдэглэгээнүүд одоогоор ижил хэмжээтэй байна.","Verified reserves, production volumes, market prices, supplier availability and shipping estimates will be connected in a later stage.":"Баталгаажуулсан нөөц, үйлдвэрлэлийн хэмжээ, зах зээлийн үнэ, нийлүүлэгчийн боломжит нийлүүлэлт болон тээврийн тооцоог дараагийн шатанд холбоно."},"az":{"Open Motherboard":"Əsas portalı aç","Scientific laboratories":"Elmi laboratoriyalar","Global Materials Atlas":"Dünya materialları atlası","USGS Resource Intelligence":"USGS resurs məlumatları","Material Market Pricing":"Materialların bazar qiymətləri","Materials Library":"Materiallar kitabxanası","Fields and Forces":"Sahələr və qüvvələr","Oscillation Laboratory":"Rəqslər laboratoriyası","Quantum Laboratory":"Kvant laboratoriyası","Environmental Chamber":"Ətraf mühit sınaq kamerası","Combination Laboratory":"Material birləşdirmə laboratoriyası","Select Earth view":"Yer kürəsinin görünüşünü seç","Select material":"Materialı seç","All materials":"Bütün materiallar","All in category":"Kateqoriyadakı bütün materiallar","Hard materials":"Sərt materiallar","Soft materials":"Yumşaq materiallar","Solids":"Bərk cisimlər","Liquids":"Mayelər","Gases":"Qazlar","Plasma":"Plazma","Composites":"Kompozit materiallar","Quantum materials":"Kvant materialları","Globe measurement":"Yer kürəsində göstərilən ölçü","Reference locations":"İstinad məkanları","Total resources":"Ümumi resurslar","Recoverable reserves":"Çıxarıla bilən ehtiyatlar","Annual production":"İllik istehsal","Select one material to compare resource quantities consistently.":"Resurs miqdarlarını ardıcıl müqayisə etmək üçün bir material seçin.","Resource Economics":"Resurs iqtisadiyyatı","Search materials, symbols or families":"Material, simvol və ya qrup axtar","Periodic Table Reference":"Dövri cədvəl üzrə məlumat","Invisible World Laboratory":"Görünməz dünya laboratoriyası","Gravitational environment":"Qravitasiya mühiti","Temperature (K)":"Temperatur (K)","Magnetic field (T)":"Maqnit sahəsi (T)","Gravitational force":"Cazibə qüvvəsi","Oscillation & Resonance":"Rəqslər və rezonans","Frequency (Hz)":"Tezlik (Hz)","Amplitude (mm)":"Amplituda (mm)","Decay rate (1/s)":"Sönmə sürəti (1/s)","Oscillation period":"Rəqs periodu","Quantum Physics & Locking":"Kvant fizikası və kvant kilidlənməsi","Superconducting material":"İfrat keçirici material","Combined Testing Chamber":"Birləşdirilmiş sınaq kamerası","Material":"Material","Assess material":"Materialı qiymətləndir","Material Combination Laboratory":"Material birləşdirmə laboratoriyası","Material A":"A materialı","Material B":"B materialı","Compare materials":"Materialları müqayisə et","Materia V1 — Independent scientific engine":"Materia V1 — Müstəqil elmi hesablama sistemi","Global Materials, Environmental Forces & Quantum Physics Laboratory":"Dünya materialları, ətraf mühit qüvvələri və kvant fizikası laboratoriyası","Mass (kg)":"Kütlə (kg)","Pressure (Pa)":"Təzyiq (Pa)","Volume (liters)":"Həcm (litr)","Gravity (m/s²)":"Qravitasiya təcili (m/s²)","Time (s)":"Zaman (s)","Displacement (mm)":"Yerdəyişmə (mm)","Temperature screening does not confirm quantum locking.":"Təkcə temperaturun yoxlanması kvant kilidlənməsini təsdiqləmir.","This currently compares physical properties. It does not predict chemical reactions or new compounds.":"Hazırda fiziki xassələr müqayisə olunur. Kimyəvi reaksiyalar və ya yeni birləşmələr proqnozlaşdırılmır.","Verified quantities are not available for this material. Showing reference locations.":"Bu material üçün təsdiqlənmiş miqdarlar mövcud deyil. İstinad məkanları göstərilir.","No geographic records are loaded for this selection yet.":"Bu seçim üçün coğrafi məlumatlar hələ yüklənməyib.","Rotate the globe to explore reference producing regions. Markers currently have equal size because verified resource quantities are not loaded.":"İstinad istehsal bölgələrini araşdırmaq üçün Yer kürəsini fırladın. Təsdiqlənmiş resurs miqdarları yüklənmədiyinə görə işarələr hazırda eyni ölçüdədir.","Verified reserves, production volumes, market prices, supplier availability and shipping estimates will be connected in a later stage.":"Təsdiqlənmiş ehtiyatlar, istehsal həcmləri, bazar qiymətləri, təchizatçıların mövcudluğu və daşınma təxminləri sonrakı mərhələdə qoşulacaq."},"tr":{"Open Motherboard":"Ana portalı aç","Scientific laboratories":"Bilimsel laboratuvarlar","Global Materials Atlas":"Küresel malzeme atlası","USGS Resource Intelligence":"USGS kaynak bilgileri","Material Market Pricing":"Malzeme piyasa fiyatları","Materials Library":"Malzeme kütüphanesi","Fields and Forces":"Alanlar ve kuvvetler","Oscillation Laboratory":"Salınım laboratuvarı","Quantum Laboratory":"Kuantum laboratuvarı","Environmental Chamber":"Çevresel test odası","Combination Laboratory":"Malzeme birleştirme laboratuvarı","Select Earth view":"Dünya görünümünü seç","Select material":"Malzeme seç","All materials":"Tüm malzemeler","All in category":"Kategorideki tüm malzemeler","Hard materials":"Sert malzemeler","Soft materials":"Yumuşak malzemeler","Solids":"Katılar","Liquids":"Sıvılar","Gases":"Gazlar","Plasma":"Plazma","Composites":"Kompozit malzemeler","Quantum materials":"Kuantum malzemeleri","Globe measurement":"Küre üzerindeki ölçüm","Reference locations":"Referans konumları","Total resources":"Toplam kaynaklar","Recoverable reserves":"Çıkarılabilir rezervler","Annual production":"Yıllık üretim","Select one material to compare resource quantities consistently.":"Kaynak miktarlarını tutarlı biçimde karşılaştırmak için bir malzeme seçin.","Resource Economics":"Kaynak ekonomisi","Search materials, symbols or families":"Malzeme, simge veya malzeme grubu ara","Periodic Table Reference":"Periyodik tablo referansı","Invisible World Laboratory":"Görünmez dünya laboratuvarı","Gravitational environment":"Kütleçekim ortamı","Temperature (K)":"Sıcaklık (K)","Magnetic field (T)":"Manyetik alan (T)","Gravitational force":"Kütleçekim kuvveti","Oscillation & Resonance":"Salınım ve rezonans","Frequency (Hz)":"Frekans (Hz)","Amplitude (mm)":"Genlik (mm)","Decay rate (1/s)":"Sönüm oranı (1/s)","Oscillation period":"Salınım periyodu","Quantum Physics & Locking":"Kuantum fiziği ve kuantum kilitlenmesi","Superconducting material":"Süperiletken malzeme","Combined Testing Chamber":"Birleşik test odası","Material":"Malzeme","Assess material":"Malzemeyi değerlendir","Material Combination Laboratory":"Malzeme birleştirme laboratuvarı","Material A":"Malzeme A","Material B":"Malzeme B","Compare materials":"Malzemeleri karşılaştır","Materia V1 — Independent scientific engine":"Materia V1 — Bağımsız bilimsel hesaplama motoru","Global Materials, Environmental Forces & Quantum Physics Laboratory":"Küresel malzemeler, çevresel kuvvetler ve kuantum fiziği laboratuvarı","Mass (kg)":"Kütle (kg)","Pressure (Pa)":"Basınç (Pa)","Volume (liters)":"Hacim (litre)","Gravity (m/s²)":"Yerçekimi ivmesi (m/s²)","Time (s)":"Zaman (s)","Displacement (mm)":"Yer değiştirme (mm)","Temperature screening does not confirm quantum locking.":"Yalnızca sıcaklığa dayalı değerlendirme kuantum kilitlenmesini doğrulamaz.","This currently compares physical properties. It does not predict chemical reactions or new compounds.":"Şu anda fiziksel özellikler karşılaştırılmaktadır. Kimyasal tepkimeler veya yeni bileşikler tahmin edilmez.","Verified quantities are not available for this material. Showing reference locations.":"Bu malzeme için doğrulanmış miktarlar mevcut değil. Referans konumları gösteriliyor.","No geographic records are loaded for this selection yet.":"Bu seçim için henüz coğrafi kayıt yüklenmemiştir.","Rotate the globe to explore reference producing regions. Markers currently have equal size because verified resource quantities are not loaded.":"Referans üretim bölgelerini keşfetmek için küreyi döndürün. Doğrulanmış kaynak miktarları yüklenmediğinden işaretçilerin boyutları şimdilik eşittir.","Verified reserves, production volumes, market prices, supplier availability and shipping estimates will be connected in a later stage.":"Doğrulanmış rezervler, üretim hacimleri, piyasa fiyatları, tedarikçi mevcudiyeti ve sevkiyat tahminleri daha sonraki bir aşamada bağlanacaktır."},"uz":{"Open Motherboard":"Asosiy portalni ochish","Scientific laboratories":"Ilmiy laboratoriyalar","Global Materials Atlas":"Jahon materiallari atlasi","USGS Resource Intelligence":"USGS resurs ma’lumotlari","Material Market Pricing":"Materiallarning bozor narxlari","Materials Library":"Materiallar kutubxonasi","Fields and Forces":"Maydonlar va kuchlar","Oscillation Laboratory":"Tebranish laboratoriyasi","Quantum Laboratory":"Kvant laboratoriyasi","Environmental Chamber":"Atrof-muhit sinov kamerasi","Combination Laboratory":"Materiallarni birlashtirish laboratoriyasi","Select Earth view":"Yer ko‘rinishini tanlash","Select material":"Materialni tanlash","All materials":"Barcha materiallar","All in category":"Toifadagi barcha materiallar","Hard materials":"Qattiq materiallar","Soft materials":"Yumshoq materiallar","Solids":"Qattiq jismlar","Liquids":"Suyuqliklar","Gases":"Gazlar","Plasma":"Plazma","Composites":"Kompozit materiallar","Quantum materials":"Kvant materiallari","Globe measurement":"Globusdagi o‘lchov ko‘rsatkichi","Reference locations":"Ma’lumot uchun joylar","Total resources":"Jami resurslar","Recoverable reserves":"Qazib olinadigan zaxiralar","Annual production":"Yillik ishlab chiqarish","Select one material to compare resource quantities consistently.":"Resurs miqdorlarini izchil taqqoslash uchun bitta materialni tanlang.","Resource Economics":"Resurslar iqtisodiyoti","Search materials, symbols or families":"Material, belgi yoki material guruhini qidirish","Periodic Table Reference":"Davriy jadval ma’lumotnomasi","Invisible World Laboratory":"Ko‘rinmas dunyo laboratoriyasi","Gravitational environment":"Gravitatsion muhit","Temperature (K)":"Harorat (K)","Magnetic field (T)":"Magnit maydon (T)","Gravitational force":"Tortishish kuchi","Oscillation & Resonance":"Tebranish va rezonans","Frequency (Hz)":"Chastota (Hz)","Amplitude (mm)":"Amplituda (mm)","Decay rate (1/s)":"So‘nish tezligi (1/s)","Oscillation period":"Tebranish davri","Quantum Physics & Locking":"Kvant fizikasi va kvant mahkamlanishi","Superconducting material":"O‘ta o‘tkazuvchan material","Combined Testing Chamber":"Birlashtirilgan sinov kamerasi","Material":"Material","Assess material":"Materialni baholash","Material Combination Laboratory":"Materiallarni birlashtirish laboratoriyasi","Material A":"A materiali","Material B":"B materiali","Compare materials":"Materiallarni taqqoslash","Materia V1 — Independent scientific engine":"Materia V1 — Mustaqil ilmiy hisoblash tizimi","Global Materials, Environmental Forces & Quantum Physics Laboratory":"Jahon materiallari, muhit kuchlari va kvant fizikasi laboratoriyasi","Mass (kg)":"Massa (kg)","Pressure (Pa)":"Bosim (Pa)","Volume (liters)":"Hajm (litr)","Gravity (m/s²)":"Erkin tushish tezlanishi (m/s²)","Time (s)":"Vaqt (s)","Displacement (mm)":"Siljish (mm)","Temperature screening does not confirm quantum locking.":"Faqat haroratni tekshirish kvant mahkamlanishini tasdiqlamaydi.","This currently compares physical properties. It does not predict chemical reactions or new compounds.":"Hozir faqat fizik xususiyatlar taqqoslanadi. Kimyoviy reaksiyalar yoki yangi birikmalar bashorat qilinmaydi.","Verified quantities are not available for this material. Showing reference locations.":"Bu materialning tasdiqlangan miqdorlari mavjud emas. Ma’lumot uchun joylar ko‘rsatilmoqda.","No geographic records are loaded for this selection yet.":"Bu tanlov uchun geografik ma’lumotlar hali yuklanmagan.","Rotate the globe to explore reference producing regions. Markers currently have equal size because verified resource quantities are not loaded.":"Ishlab chiqarish bo‘yicha ma’lumot uchun hududlarni ko‘rish uchun globusni aylantiring. Tasdiqlangan resurs miqdorlari yuklanmaganligi sababli belgilar hozircha bir xil o‘lchamda.","Verified reserves, production volumes, market prices, supplier availability and shipping estimates will be connected in a later stage.":"Tasdiqlangan zaxiralar, ishlab chiqarish hajmlari, bozor narxlari, yetkazib beruvchilar mavjudligi va jo‘natish taxminlari keyingi bosqichda ulanadi."},"kk":{"Open Motherboard":"Бас порталын ашу","Scientific laboratories":"Ғылыми зертханалар","Global Materials Atlas":"Әлемдік материалдар атласы","USGS Resource Intelligence":"USGS ресурстар туралы ақпарат","Material Market Pricing":"Материалдардың нарықтық бағалары","Materials Library":"Материалдар кітапханасы","Fields and Forces":"Өрістер мен күштер","Oscillation Laboratory":"Тербелістер зертханасы","Quantum Laboratory":"Кванттық зертхана","Environmental Chamber":"Қоршаған орта сынақ камерасы","Combination Laboratory":"Материалдарды біріктіру зертханасы","Select Earth view":"Жер көрінісін таңдау","Select material":"Материалды таңдау","All materials":"Барлық материалдар","All in category":"Санаттағы барлық материалдар","Hard materials":"Қатты материалдар","Soft materials":"Жұмсақ материалдар","Solids":"Қатты денелер","Liquids":"Сұйықтықтар","Gases":"Газдар","Plasma":"Плазма","Composites":"Композиттік материалдар","Quantum materials":"Кванттық материалдар","Globe measurement":"Глобустағы өлшем көрсеткіші","Reference locations":"Анықтамалық орындар","Total resources":"Жалпы ресурстар","Recoverable reserves":"Өндіруге болатын қорлар","Annual production":"Жылдық өндіріс","Select one material to compare resource quantities consistently.":"Ресурс мөлшерін бірізді салыстыру үшін бір материалды таңдаңыз.","Resource Economics":"Ресурстар экономикасы","Search materials, symbols or families":"Материалдарды, таңбаларды немесе топтарды іздеу","Periodic Table Reference":"Периодтық кесте анықтамалығы","Invisible World Laboratory":"Көрінбейтін әлем зертханасы","Gravitational environment":"Гравитациялық орта","Temperature (K)":"Температура (K)","Magnetic field (T)":"Магнит өрісі (T)","Gravitational force":"Тартылыс күші","Oscillation & Resonance":"Тербеліс және резонанс","Frequency (Hz)":"Жиілік (Hz)","Amplitude (mm)":"Амплитуда (mm)","Decay rate (1/s)":"Өшу жылдамдығы (1/s)","Oscillation period":"Тербеліс периоды","Quantum Physics & Locking":"Кванттық физика және кванттық бекітілу","Superconducting material":"Асқын өткізгіш материал","Combined Testing Chamber":"Біріктірілген сынақ камерасы","Material":"Материал","Assess material":"Материалды бағалау","Material Combination Laboratory":"Материалдарды біріктіру зертханасы","Material A":"Материал A","Material B":"Материал B","Compare materials":"Материалдарды салыстыру","Materia V1 — Independent scientific engine":"Materia V1 — Тәуелсіз ғылыми есептеу жүйесі","Global Materials, Environmental Forces & Quantum Physics Laboratory":"Әлемдік материалдар, қоршаған орта күштері және кванттық физика зертханасы","Mass (kg)":"Масса (kg)","Pressure (Pa)":"Қысым (Pa)","Volume (liters)":"Көлем (литр)","Gravity (m/s²)":"Еркін түсу үдеуі (m/s²)","Time (s)":"Уақыт (s)","Displacement (mm)":"Орын ауыстыру (mm)","Temperature screening does not confirm quantum locking.":"Тек температураны тексеру кванттық бекітілуді растамайды.","This currently compares physical properties. It does not predict chemical reactions or new compounds.":"Қазіргі уақытта тек физикалық қасиеттер салыстырылады. Химиялық реакциялар немесе жаңа қосылыстар болжанбайды.","Verified quantities are not available for this material. Showing reference locations.":"Бұл материалдың тексерілген мөлшері жоқ. Анықтамалық орындар көрсетілуде.","No geographic records are loaded for this selection yet.":"Бұл таңдау үшін географиялық деректер әлі жүктелмеген.","Rotate the globe to explore reference producing regions. Markers currently have equal size because verified resource quantities are not loaded.":"Өндіруші анықтамалық аймақтарды зерттеу үшін глобусты айналдырыңыз. Ресурстардың тексерілген мөлшерлері жүктелмегендіктен, белгілердің көлемі әзірге бірдей.","Verified reserves, production volumes, market prices, supplier availability and shipping estimates will be connected in a later stage.":"Тексерілген қорлар, өндіріс көлемдері, нарықтық бағалар, жеткізушілердің қолжетімділігі және тасымалдау болжамдары кейінгі кезеңде қосылады."}}
for _locale, _phrases in _MATERIA_LAB_TERMS.items():
    _merge_locale_display_terms(_locale, _phrases)
t = _network_language.language_menu()

_RESULT_LABELS = {
    "name":"Material name", "material":"Material", "symbol":"Symbol", "family":"Family",
    "reference_state":"Reference state", "density_kg_m3":"Density kg/m³",
    "melting_point_c":"Melting point °C", "atomic_number":"Atomic number",
    "mass_kg":"Mass (kg)", "weight_n":"Gravitational force (N)",
    "temperature_k":"Temperature (K)", "pressure_pa":"Pressure (Pa)",
    "particle_density_m3":"Particle number density (1/m³)", "particle_spacing_m":"Mean particle spacing (m)",
    "thermal_energy_per_particle_j":"Thermal energy per particle (J)",
    "magnetic_energy_density_j_m3":"Magnetic energy density (J/m³)",
    "model":"Model", "critical_temperature_k":"Critical temperature (K)",
    "magnetic_field_t":"Magnetic field (T)", "below_critical_temperature":"Below critical temperature",
    "magnetic_field_present":"Magnetic field present", "flux_quantum_wb":"Magnetic flux quantum (Wb)",
    "superconductor_type":"Superconductor type", "locking_confirmed":"Quantum locking confirmed",
    "limitation":"Limitation", "temperature_c":"Temperature (°C)",
    "reference_melting_point_c":"Reference melting point (°C)",
    "above_reference_melting_point":"At or above reference melting point",
}
def _localized_result(value):
    if isinstance(value, dict):
        display = {}
        for key, item in value.items():
            label = _RESULT_LABELS.get(key, key)
            translated = t(label)
            display_key = translated if translated != label else key
            if display_key in display:
                display_key = f"{display_key} ({key})"
            display[display_key] = _localized_result(item)
        return display
    if isinstance(value, list):
        return [_localized_result(item) for item in value]
    return t(value) if isinstance(value, str) else value

def _show_result(value, include_original=True):
    translated = _localized_result(value)
    st.json(translated)
    if include_original and translated != value:
        with st.expander(t("Original result (JSON)")):
            st.json(value)


def _column_labels(column_names):
    return {name: st.column_config.Column(t(name)) for name in column_names if t(name) != name}


def _display_catalog(df):
    """Translate known labels on a separate frame, not on source/model inputs."""
    display = df.copy()
    for column in ("Material", "Family", "State", "material"):
        if column in display.columns:
            display[column] = display[column].map(lambda item: t(item) if isinstance(item, str) else item)
    if "Element" in display.columns:
        def element_label(item):
            if not isinstance(item, str):
                return item
            if item == "Mercury":
                translated = t("element:Mercury")
                return translated if translated != "element:Mercury" else item
            return t(item)
        display["Element"] = display["Element"].map(element_label)
    return display

def _search_materials(query):
    # Keep the canonical catalog rows and search localized names as well.
    needle = query.casefold().strip()
    return [
        row for row in catalog.rows
        if needle in " ".join(str(value) for value in row).casefold()
        or needle in " ".join(t(value) for value in row[:4]).casefold()
    ]

# Refresh only cached user-interface modules from an older Streamlit build.
for _module in (usgs_atlas, market_price_ui):
    if not getattr(_module, "MATERIA_LOCALIZED_UI", False):
        importlib.invalidate_caches()
        importlib.reload(_module)

language_url = getattr(_network_language, "language_url", lambda destination: destination)

# Public research remains available; account access is optional.
# Streamlit reruns app.py in a persistent process. Refresh an outdated
# imported account module once, rather than reusing its old functions.
if getattr(universal_account, "ACCOUNT_MODULE_BUILD", None) != "A11":
    importlib.invalidate_caches()
    universal_account = importlib.reload(universal_account)
if getattr(universal_account, "ACCOUNT_MODULE_BUILD", None) == "A11":
    universal_account.render_optional_account()
else:
    st.warning(t("Account module update not loaded. Public research remains available."))
with st.sidebar:
    st.link_button(t("Open Motherboard"), language_url("https://intergalactic-motherboard.onrender.com/"))
    st.caption("Materia build A11 · Account module " + str(getattr(universal_account, "ACCOUNT_MODULE_BUILD", "older revision")) )

# WEBSITE APPEARANCE

st.markdown("""
<style>
.stApp {
    background: #08111e;
    color: #e2edf7;
}
h1, h2, h3 {
    color: #8ed9ef !important;
}
[data-testid="stSidebar"] {
    background: #101e30;
}
</style>
""", unsafe_allow_html=True)


st.title(t("🌐 MATERIA"))

st.caption(
    t("Global Materials, Environmental Forces "
    "& Quantum Physics Laboratory")
)


# MATERIAL DATABASE

columns = [
    "Material",
    "Symbol",
    "Family",
    "State",
    "Density kg/m³",
    "Melting point °C",
    "Atomic number"
]

materials = pd.DataFrame(
    catalog.rows,
    columns=columns
)


# NAVIGATION

page = st.sidebar.radio(
    t("Scientific laboratories"),
    [
        "Global Materials Atlas",
        "USGS Resource Intelligence",
        "Material Market Pricing",
        "Materials Library",
        "Fields and Forces",
        "Oscillation Laboratory",
        "Quantum Laboratory",
        "Environmental Chamber",
        "Combination Laboratory"
    ], format_func=t
)


# GLOBAL MATERIALS ATLAS

if page == "Material Market Pricing":
    market_price_ui.show(t)
elif page == "USGS Resource Intelligence":
    usgs_atlas.show(t)

elif page == "Global Materials Atlas":

    st.header(t("Global Materials Atlas"))

    category = st.radio(
        t("Select Earth view"),
        catalog.globe_categories,
        horizontal=True, format_func=t
    )

    selected = materials.copy()

    if category in [
        "Solids", "Liquids", "Gases"
    ]:

        state = {
            "Solids": "Solid",
            "Liquids": "Liquid",
            "Gases": "Gas"
        }[category]

        selected = selected[
            selected["State"] == state
        ]

    elif category == "Hard materials":

        selected = selected[
            selected["Family"].isin([
                "Metal",
                "Ceramic",
                "Semiconductor"
            ])
        ]

    elif category == "Soft materials":

        selected = selected[
            selected["Family"].isin([
                "Polymer",
                "Elastomer"
            ])
        ]

    elif category == "Quantum materials":

        selected = selected[
            selected["Family"] == "Quantum"
        ]

    elif category in ["Plasma", "Composites"]:

        selected = selected.iloc[0:0]

    options = ["All in category"] + (
        selected["Material"].tolist()
    )

    choice = st.selectbox(
        t("Select material"),
        options, format_func=t, key="atlas_material_choice"
    )

    if choice != "All in category":

        selected = selected[
            selected["Material"] == choice
        ]

    locations = pd.DataFrame(
        catalog.geo_rows,
        columns=["Material", "Country"]
    )

    locations = locations.merge(
        selected,
        on="Material"
    )

    measurement = st.selectbox(
        t("Globe measurement"),
        [
            "Reference locations",
            "Total resources",
            "Recoverable reserves",
            "Annual production"
        ]
    , format_func=t)

    metric_map = {
        "Total resources": "resource_quantity",
        "Recoverable reserves": "recoverable_reserves",
        "Annual production": "annual_production"
    }

    locations["Bubble diameter"] = 14.0
    locations["Measurement"] = "Reference location"

    if measurement != "Reference locations":

        if choice == "All in category":

            st.info(
                t("Select one material to compare "
                "resource quantities consistently.")
            )

        else:

            metric =metric_map[measurement]


            records = resources.globe_bubbles(
                choice,
                metric
            )

            if records:

                bubble_data = pd.DataFrame([
                    {
                        "Material": r["material"],
                        "Country": r["country"],
                        "Quantity": r[metric],
                        "Unit": r["quantity_unit"],
                        "Source": r["source"],
                        "Updated": r["last_updated"],
                        "Diameter": (
                            2 * r["bubble_radius"]
                        )
                    }
                    for r in records
                ])

                locations = locations.merge(
                    bubble_data,
                    on=["Material", "Country"],
                    how="inner"
                )

                locations["Bubble diameter"] = (
                    locations["Diameter"]
                )

                locations["Measurement"] = (
                    locations["Quantity"].astype(str)
                    + " "
                    + locations["Unit"]
                )

            else:

                st.warning(
                    t("Verified quantities are not "
                    "available for this material. "
                    "Showing reference locations.")
                )

    hover_columns = {
        "Density kg/m³": True,
        "Country": True,
        "Measurement": True,
        "Bubble diameter": False
    }

    for column in ["Source", "Updated"]:

        if column in locations.columns:
            hover_columns[column] =True

    display_locations = locations.copy()
    display_locations["Measurement"] = display_locations["Measurement"].map(t)
    fig = px.scatter_geo(
        display_locations,
        locations="Country",
        locationmode="ISO-3",
        color="Material",
        hover_name="Material",
        hover_data=hover_columns,
        size="Bubble diameter",
        projection="orthographic",
        labels={column: t(column) for column in display_locations.columns}
    )

    for trace in fig.data:
        trace.name = t(trace.name)
        if trace.hovertext is not None:
            trace.hovertext = [t(label) for label in trace.hovertext]
        trace.marker.sizemode ="diameter"
        trace.marker.sizeref = 1
        trace.marker.opacity = 0.65
        trace.marker.line.width = 1
        trace.marker.line.color ="#8ED9EF"

    fig.update_geos(
        showland=True,
        landcolor="#627b76",
        showocean=True,
        oceancolor="#123958",
        showcountries=True,
        countrycolor="#a4b9b8",
        showcoastlines=True,
        coastlinecolor="#91b3c6",
        bgcolor="#08111e"
    )

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="#08111e",
        height=600,
        margin=dict(l=0, r=0, t=0, b=0)
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.caption(
        t("Rotate the globe to explore reference "
        "producing regions. Markers currently "
        "have equal size because verified "
        "resource quantities are not loaded.")
    )

    if locations.empty:

        st.info(
            t("No geographic records are loaded "
            "for this selection yet.")
        )

    st.dataframe(
        _display_catalog(selected),
        use_container_width=True,
        hide_index=True,
        column_config=_column_labels(selected.columns)
    )

    st.subheader(t("Resource Economics"))

    st.info(
        t("Verified reserves, production volumes, "
        "market prices, supplier availability "
        "and shipping estimates will be "
        "connected in a later stage.")
    )


# MATERIALS LIBRARY

elif page == "Materials Library":

    st.header(t("Materials Library"))

    search = st.text_input(
        t("Search materials, symbols or families")
    )

    results = pd.DataFrame(
        _search_materials(search),
        columns=columns
    )

    st.dataframe(
        _display_catalog(results),
        use_container_width=True,
        hide_index=True,
        column_config=_column_labels(results.columns)
    )

    st.subheader(t("Periodic Table Reference"))

    import periodictable

    elements = []

    for element in periodictable.elements:

        if element.number > 0:

            elements.append({
                "Atomic number": element.number,
                "Symbol": element.symbol,
                "Element": element.name.title(),
                "Atomic mass": element.mass
            })

    st.dataframe(
        _display_catalog(pd.DataFrame(elements)),
        use_container_width=True,
        hide_index=True,
        column_config=_column_labels(["Atomic number","Symbol","Element","Atomic mass"])
    )


# FIELDS AND FORCES

elif page == "Fields and Forces":

    st.header(t("Invisible World Laboratory"))

    mass = st.number_input(
        t("Mass (kg)"), min_value=0.0, value=10.0
    )

    environment = st.selectbox(
        t("Gravitational environment"),
        list(fields.ENVIRONMENTS.keys()), format_func=t, key="gravity_environment"
    )

    gravity = fields.ENVIRONMENTS[environment]

    temperature = st.number_input(
        t("Temperature (K)"),
        min_value=0.01,
        value=293.15
    )

    pressure = st.number_input(
        t("Pressure (Pa)"),
        min_value=0.0,
        value=101325.0
    )

    magnetic = st.number_input(
        t("Magnetic field (T)"),
        min_value=0.0,
        value=0.0
    )

    result = fields.environment_assessment(
        mass,
        gravity,
        temperature,
        pressure,
        magnetic
    )

    st.metric(
        t("Gravitational force"),
        f"{result['weight_n']:.3f} N"
    )

    _show_result(result)


# OSCILLATION LABORATORY

elif page == "Oscillation Laboratory":

    st.header(t("Oscillation & Resonance"))

    import numpy as np

    frequency = st.slider(
        t("Frequency (Hz)"), 0.1, 20.0, 2.0
    )

    amplitude = st.slider(
        t("Amplitude (mm)"), 1.0, 100.0, 20.0
    )

    decay = st.slider(
        t("Decay rate (1/s)"), 0.0, 2.0, 0.3
    )

    time = np.linspace(0, 5, 1000)

    displacement = (
        amplitude
        * np.exp(-decay * time)
        * np.cos(2 * np.pi * frequency * time)
    )

    wave = pd.DataFrame({
        "Time (s)": time,
        "Displacement (mm)": displacement
    })

    fig = px.line(
        wave,
        x="Time (s)",
        y="Displacement (mm)",
        template="plotly_dark", labels={name: t(name) for name in wave.columns}
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.metric(
        t("Oscillation period"),
        f"{oscillation.period(frequency):.4f} s"
    )


# QUANTUM LABORATORY

elif page == "Quantum Laboratory":

    st.header(t("Quantum Physics & Locking"))

    material = st.selectbox(
        t("Superconducting material"),
        list(quantum.SUPERCONDUCTORS.keys()), format_func=t, key="superconducting_material"
    )

    temperature = st.slider(
        t("Temperature (K)"), 1.0, 300.0, 77.0
    )

    magnetic = st.slider(
        t("Magnetic field (T)"), 0.0, 10.0, 0.5
    )

    result = quantum.quantum_locking(
        material,
        temperature,
        magnetic
    )

    _show_result(result)

    st.warning(
        t("Temperature screening does not "
        "confirm quantum locking.")
    )


# ENVIRONMENTAL CHAMBER

elif page == "Environmental Chamber":

    st.header(t("Combined Testing Chamber"))

    material = st.selectbox(
        t("Material"),
        materials["Material"].tolist(), format_func=t, key="chamber_material"
    )

    volume = st.number_input(
        t("Volume (liters)"),
        min_value=0.01,
        value=1.0
    )

    gravity = st.number_input(
        t("Gravity (m/s²)"),
        min_value=0.0,
        value=9.81
    )

    temperature = st.number_input(
        t("Temperature (K)"),
        min_value=0.01,
        value=293.15
    )

    pressure = st.number_input(
        t("Pressure (Pa)"),
        min_value=0.0,
        value=101325.0
    )

    magnetic = st.number_input(
        t("Magnetic field (T)"),
        min_value=0.0,
        value=0.0
    )

    if st.button(t("Assess material")):

        result = chamber.assess_material(
            material,
            volume,
            gravity,
            temperature,
            pressure,
            magnetic
        )

        _show_result(result["material"], include_original=False)
        _show_result(result["mass_and_weight"], include_original=False)
        _show_result(result["environment"], include_original=False)
        _show_result(result["thermal_screening"], include_original=False)

        if result["quantum"] is not None:
            _show_result(result["quantum"], include_original=False)

        st.write([t(message) for message in result["limitations"]])
        original_sections = {key: result[key] for key in ("material", "mass_and_weight", "environment", "thermal_screening", "quantum", "limitations")}
        if any(_localized_result(value) != value for value in original_sections.values()):
            with st.expander(t("Original result (JSON)")):
                st.json(original_sections)


# COMBINATION LABORATORY

elif page == "Combination Laboratory":

    st.header(t("Material Combination Laboratory"))

    left, middle, right = st.columns([4, 1, 4])

    with left:

        first = st.selectbox(
            t("Material A"),
            materials["Material"].tolist(), format_func=t, key="combination_first"
        )

    with middle:
        st.header("+")

    with right:

        second = st.selectbox(
            t("Material B"),
            materials["Material"].tolist(),
            index=1, format_func=t, key="combination_second"
        )

    if st.button(t("Compare materials")):

        result = chamber.compare_materials(
            [first, second]
        )

        st.dataframe(
            _display_catalog(pd.DataFrame(result)),
            use_container_width=True,
            column_config={key: st.column_config.Column(t(label)) for key, label in {"material":"Material","density_kg_m3":"Density kg/m³","mass_kg":"Mass (kg)","weight_n":"Gravitational force"}.items()}
        )

        st.info(
            t("This currently compares physical "
            "properties. It does not predict "
            "chemical reactions or new compounds.")
        )


st.sidebar.divider()

st.sidebar.caption(
    t("Materia V1 — Independent scientific engine")
)
