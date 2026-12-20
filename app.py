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
if _language_names.LANGUAGE_NAMES.get("hy", {}).get("he") != "եբրայերեն" or "hy" not in _network_language.LANGUAGES or not hasattr(_network_language, "language_url"):
    importlib.invalidate_caches()
    _language_names = importlib.reload(_language_names)
    _network_language = importlib.reload(_network_language)
# Display-only translations; scientific arrays, model inputs, source IDs and exports remain canonical.
_MATERIA_DISPLAY_TERMS = {"en":{"All materials":"All materials","Symbol":"Symbol","Family":"Family","State":"State","Density kg/m³":"Density kg/m³","Melting point °C":"Melting point °C","Atomic number":"Atomic number","Element":"Element","Atomic mass":"Atomic mass","Country":"Country","Measurement":"Measurement","Unit":"Unit","Source":"Source","Updated":"Updated","Reference location":"Reference location","Mass (kg)":"Mass (kg)","Pressure (Pa)":"Pressure (Pa)","Volume (liters)":"Volume (liters)","Gravity (m/s²)":"Gravity (m/s²)","Time (s)":"Time (s)","Displacement (mm)":"Displacement (mm)","Earth":"Earth","Moon":"Moon","Mars":"Mars","Venus":"Venus","Mercury":"Mercury","Jupiter cloud tops":"Jupiter cloud tops","Ideal weightlessness":"Ideal weightlessness","Aluminum":"Aluminum","Titanium":"Titanium","Iron":"Iron","Copper":"Copper","Tungsten":"Tungsten","Gold":"Gold","Silver":"Silver","Lithium":"Lithium","Nickel":"Nickel","Silicon":"Silicon","Water":"Water","Ethanol":"Ethanol","Argon":"Argon","Helium":"Helium","Nitrogen":"Nitrogen","Oxygen":"Oxygen","Neon":"Neon","Xenon":"Xenon","Polyethylene (HDPE)":"Polyethylene (HDPE)","Silica glass":"Silica glass","Natural rubber":"Natural rubber","Graphite":"Graphite","Niobium":"Niobium","Magnesium diboride":"Magnesium diboride","Metal":"Metal","Solid":"Solid","Liquid":"Liquid","Gas":"Gas","Semiconductor":"Semiconductor","Polymer":"Polymer","Ceramic":"Ceramic","Elastomer":"Elastomer","Carbon":"Carbon","Quantum":"Quantum","Verified quantities are not available for this material. Showing reference locations.":"Verified quantities are not available for this material. Showing reference locations.","Rotate the globe to explore reference producing regions. Markers currently have equal size because verified resource quantities are not loaded.":"Rotate the globe to explore reference producing regions. Markers currently have equal size because verified resource quantities are not loaded.","No geographic records are loaded for this selection yet.":"No geographic records are loaded for this selection yet.","Verified reserves, production volumes, market prices, supplier availability and shipping estimates will be connected in a later stage.":"Verified reserves, production volumes, market prices, supplier availability and shipping estimates will be connected in a later stage.","Account module update not loaded. Public research remains available.":"Account module update not loaded. Public research remains available.","USGS Global Resource Intelligence":"USGS Global Resource Intelligence","USGS MCS 2026 • Historical statistics, not live supplier inventory":"USGS MCS 2026 • Historical statistics, not live supplier inventory","Source records":"Source records","Commodity labels":"Commodity labels","Source country / group labels":"Source country / group labels","Commodity":"Commodity","Source section":"Source section","Statistic":"Statistic","Measurement detail":"Measurement detail","Reporting year":"Reporting year","Multiple records per country: globe withheld to avoid double counting.":"Multiple records per country: globe withheld to avoid double counting.","Bubble area represents positive reported values within this exact series. Aggregate regions, unknown values and zero values are not plotted. Some country names may not resolve on the map.":"Bubble area represents positive reported values within this exact series. Aggregate regions, unknown values and zero values are not plotted. Some country names may not resolve on the map.","Download selected records":"Download selected records","Search all source records":"Search all source records","Search commodity, country or statistic":"Search commodity, country or statistic","Not specified":"Not specified","Value":"Value","Notes":"Notes","Material market pricing":"Material market pricing","Latest published monthly global commodity benchmarks, converted to USD/kg. Not real-time prices or supplier offers.":"Latest published monthly global commodity benchmarks, converted to USD/kg. Not real-time prices or supplier offers.","Refresh market source":"Refresh market source","Published price data is temporarily unavailable or its format changed.":"Published price data is temporarily unavailable or its format changed.","Observation month":"Observation month","Original value":"Original value","Original unit":"Original unit","Older benchmark":"Older benchmark","Latest published observation":"Latest published observation","World Bank commodity price source":"World Bank commodity price source","Dataset and attribution":"Dataset and attribution","Source: World Bank, Commodity Price Data (The Pink Sheet), CC BY 4.0. Converted from original units. Market benchmarks exclude fabrication, grade premiums, taxes, delivery and supplier terms. Materials without a matching published benchmark require manual pricing or a supplier quote.":"Source: World Bank, Commodity Price Data (The Pink Sheet), CC BY 4.0. Converted from original units. Market benchmarks exclude fabrication, grade premiums, taxes, delivery and supplier terms. Materials without a matching published benchmark require manual pricing or a supplier quote."},"hy":{"All materials":"Բոլոր նյութերը","Symbol":"Նշան","Family":"Ընտանիք","State":"Վիճակ","Density kg/m³":"Խտություն կգ/մ³","Melting point °C":"Հալման ջերմաստիճան °C","Atomic number":"Ատոմային համար","Element":"Տարր","Atomic mass":"Ատոմային զանգված","Country":"Երկիր","Measurement":"Չափում","Unit":"Միավոր","Source":"Աղբյուր","Updated":"Թարմացվել է","Reference location":"Հղման վայր","Mass (kg)":"Զանգված (կգ)","Pressure (Pa)":"Ճնշում (Պա)","Volume (liters)":"Ծավալ (լիտր)","Gravity (m/s²)":"Ձգողական արագացում (մ/վ²)","Time (s)":"Ժամանակ (վ)","Displacement (mm)":"Տեղաշարժ (մմ)","Earth":"Երկիր","Moon":"Լուսին","Mars":"Մարս","Venus":"Վեներա","Mercury":"Մերկուրի","Jupiter cloud tops":"Յուպիտերի ամպերի վերին շերտեր","Ideal weightlessness":"Իդեալական անկշռություն","Aluminum":"Ալյումին","Titanium":"Տիտան","Iron":"Երկաթ","Copper":"Պղինձ","Tungsten":"Վոլֆրամ","Gold":"Ոսկի","Silver":"Արծաթ","Lithium":"Լիթիում","Nickel":"Նիկել","Silicon":"Սիլիցիում","Water":"Ջուր","Ethanol":"Էթանոլ","Argon":"Արգոն","Helium":"Հելիում","Nitrogen":"Ազոտ","Oxygen":"Թթվածին","Neon":"Նեոն","Xenon":"Քսենոն","Polyethylene (HDPE)":"Պոլիէթիլեն (HDPE)","Silica glass":"Սիլիցիումային ապակի","Natural rubber":"Բնական կաուչուկ","Graphite":"Գրաֆիտ","Niobium":"Նիոբիում","Magnesium diboride":"Մագնեզիումի դիբորիդ","Metal":"Մետաղ","Solid":"Պինդ","Liquid":"Հեղուկ","Gas":"Գազ","Semiconductor":"Կիսահաղորդիչ","Polymer":"Պոլիմեր","Ceramic":"Կերամիկա","Elastomer":"Էլաստոմեր","Carbon":"Ածխածին","Quantum":"Քվանտային","Verified quantities are not available for this material. Showing reference locations.":"Այս նյութի համար հաստատված քանակներ հասանելի չեն։ Ցուցադրվում են հղման վայրերը։","Rotate the globe to explore reference producing regions. Markers currently have equal size because verified resource quantities are not loaded.":"Պտտեք գլոբուսը՝ արտադրող տարածաշրջանների օրինակներն ուսումնասիրելու համար։ Նշիչներն այժմ նույն չափն ունեն, քանի որ հաստատված ռեսուրսների քանակները բեռնված չեն։","No geographic records are loaded for this selection yet.":"Այս ընտրության համար աշխարհագրական գրառումներ դեռ բեռնված չեն։","Verified reserves, production volumes, market prices, supplier availability and shipping estimates will be connected in a later stage.":"Հաստատված պաշարները, արտադրության ծավալները, շուկայական գները, մատակարարների հասանելիությունը և առաքման գնահատականները կմիացվեն հաջորդ փուլում։","Account module update not loaded. Public research remains available.":"Հաշվի մոդուլի թարմացումը չի բեռնվել։ Հանրային հետազոտությունը մնում է հասանելի։","USGS Global Resource Intelligence":"USGS-ի գլոբալ ռեսուրսների վերլուծություն","USGS MCS 2026 • Historical statistics, not live supplier inventory":"USGS MCS 2026 • Պատմական վիճակագրություն, ոչ թե մատակարարների ընթացիկ պաշարներ","Source records":"Աղբյուրի գրառումներ","Commodity labels":"Ապրանքատեսակների անվանումներ","Source country / group labels":"Աղբյուրի երկրների / խմբերի անվանումներ","Commodity":"Ապրանքատեսակ","Source section":"Աղբյուրի բաժին","Statistic":"Վիճակագրական ցուցանիշ","Measurement detail":"Չափման մանրամասներ","Reporting year":"Հաշվետու տարի","Multiple records per country: globe withheld to avoid double counting.":"Մեկ երկրի համար կան մի քանի գրառումներ. կրկնակի հաշվարկից խուսափելու համար քարտեզը չի ցուցադրվում։","Bubble area represents positive reported values within this exact series. Aggregate regions, unknown values and zero values are not plotted. Some country names may not resolve on the map.":"Պղպջակների մակերեսը ներկայացնում է այս կոնկրետ շարքում ներկայացված դրական արժեքները։ Համախմբված տարածաշրջանները, անհայտ և զրոյական արժեքները չեն ցուցադրվում։ Որոշ երկրների անուններ կարող են չճանաչվել քարտեզում։","Download selected records":"Ներբեռնել ընտրված գրառումները","Search all source records":"Որոնել աղբյուրի բոլոր գրառումներում","Search commodity, country or statistic":"Որոնել ապրանքատեսակ, երկիր կամ ցուցանիշ","Not specified":"Նշված չէ","Value":"Արժեք","Notes":"Նշումներ","Material market pricing":"Նյութերի շուկայական գներ","Latest published monthly global commodity benchmarks, converted to USD/kg. Not real-time prices or supplier offers.":"Հրապարակված վերջին ամսական համաշխարհային հենանիշային ապրանքագները՝ փոխարկված ԱՄՆ դոլար/կգ-ի։ Սրանք իրական ժամանակի գներ կամ մատակարարի առաջարկներ չեն։","Refresh market source":"Թարմացնել շուկայական աղբյուրը","Published price data is temporarily unavailable or its format changed.":"Հրապարակված գնային տվյալները ժամանակավորապես անհասանելի են կամ դրանց ձևաչափը փոխվել է։","Observation month":"Դիտարկման ամիս","Original value":"Սկզբնական արժեք","Original unit":"Սկզբնական միավոր","Older benchmark":"Ավելի հին հենանիշ","Latest published observation":"Վերջին հրապարակված դիտարկում","World Bank commodity price source":"Համաշխարհային բանկի ապրանքային գների աղբյուր","Dataset and attribution":"Տվյալների հավաքածու և վերագրում","Source: World Bank, Commodity Price Data (The Pink Sheet), CC BY 4.0. Converted from original units. Market benchmarks exclude fabrication, grade premiums, taxes, delivery and supplier terms. Materials without a matching published benchmark require manual pricing or a supplier quote.":"Աղբյուր՝ Համաշխարհային բանկ, Commodity Price Data (The Pink Sheet), CC BY 4.0։ Փոխարկված է սկզբնական միավորներից։ Շուկայական հենանիշները չեն ներառում մշակումը, որակի հավելավճարները, հարկերը, առաքումը և մատակարարների պայմանները։ Համապատասխան հրապարակված հենանիշ չունեցող նյութերի համար անհրաժեշտ է ձեռքով սահմանել գինը կամ ստանալ առաջարկ մատակարարից։"},"he":{"All materials":"כל החומרים","Symbol":"סמל","Family":"משפחה","State":"מצב צבירה","Density kg/m³":"צפיפות ק״ג/מ״ק","Melting point °C":"נקודת התכה °C","Atomic number":"מספר אטומי","Element":"יסוד","Atomic mass":"מסה אטומית","Country":"מדינה","Measurement":"מדידה","Unit":"יחידה","Source":"מקור","Updated":"עודכן","Reference location":"מיקום ייחוס","Mass (kg)":"מסה (ק״ג)","Pressure (Pa)":"לחץ (Pa)","Volume (liters)":"נפח (ליטרים)","Gravity (m/s²)":"תאוצת כבידה (מ׳/שנ׳²)","Time (s)":"זמן (שניות)","Displacement (mm)":"העתק (מ״מ)","Earth":"כדור הארץ","Moon":"הירח","Mars":"מאדים","Venus":"נוגה","Mercury":"כוכב חמה","Jupiter cloud tops":"פסגות העננים של צדק","Ideal weightlessness":"חוסר משקל אידאלי","Aluminum":"אלומיניום","Titanium":"טיטניום","Iron":"ברזל","Copper":"נחושת","Tungsten":"טונגסטן","Gold":"זהב","Silver":"כסף","Lithium":"ליתיום","Nickel":"ניקל","Silicon":"צורן","Water":"מים","Ethanol":"אתנול","Argon":"ארגון","Helium":"הליום","Nitrogen":"חנקן","Oxygen":"חמצן","Neon":"ניאון","Xenon":"קסנון","Polyethylene (HDPE)":"פוליאתילן (HDPE)","Silica glass":"זכוכית סיליקה","Natural rubber":"גומי טבעי","Graphite":"גרפיט","Niobium":"ניוביום","Magnesium diboride":"מגנזיום דיבוריד","Metal":"מתכת","Solid":"מוצק","Liquid":"נוזל","Gas":"גז","Semiconductor":"מוליך למחצה","Polymer":"פולימר","Ceramic":"קרמיקה","Elastomer":"אלסטומר","Carbon":"פחמן","Quantum":"קוונטי","Verified quantities are not available for this material. Showing reference locations.":"אין נתוני כמויות מאומתים לחומר זה. מוצגים מיקומי ייחוס.","Rotate the globe to explore reference producing regions. Markers currently have equal size because verified resource quantities are not loaded.":"סובבו את הגלובוס כדי לחקור אזורי ייצור לדוגמה. גודל הסמנים אחיד כרגע משום שלא נטענו כמויות משאבים מאומתות.","No geographic records are loaded for this selection yet.":"טרם נטענו רשומות גאוגרפיות עבור בחירה זו.","Verified reserves, production volumes, market prices, supplier availability and shipping estimates will be connected in a later stage.":"עתודות מאומתות, היקפי ייצור, מחירי שוק, זמינות ספקים והערכות משלוח יחוברו בשלב מאוחר יותר.","Account module update not loaded. Public research remains available.":"עדכון מודול החשבון לא נטען. המחקר הציבורי עדיין זמין.","USGS Global Resource Intelligence":"מודיעין משאבים עולמי של USGS","USGS MCS 2026 • Historical statistics, not live supplier inventory":"USGS MCS 2026 • נתונים היסטוריים, לא מלאי ספקים בזמן אמת","Source records":"רשומות מקור","Commodity labels":"תוויות סחורות","Source country / group labels":"תוויות מדינות / קבוצות במקור","Commodity":"סחורה","Source section":"סעיף מקור","Statistic":"נתון סטטיסטי","Measurement detail":"פרטי מדידה","Reporting year":"שנת דיווח","Multiple records per country: globe withheld to avoid double counting.":"יש מספר רשומות למדינה אחת: הגלובוס לא מוצג כדי למנוע ספירה כפולה.","Bubble area represents positive reported values within this exact series. Aggregate regions, unknown values and zero values are not plotted. Some country names may not resolve on the map.":"שטח הבועה מייצג ערכים חיוביים שדווחו בסדרה המדויקת הזו. אזורים מצרפיים, ערכים לא ידועים וערכי אפס אינם מוצגים. ייתכן ששמות מדינות מסוימים לא יזוהו במפה.","Download selected records":"הורדת הרשומות שנבחרו","Search all source records":"חיפוש בכל רשומות המקור","Search commodity, country or statistic":"חיפוש סחורה, מדינה או נתון","Not specified":"לא צוין","Value":"ערך","Notes":"הערות","Material market pricing":"תמחור השוק של חומרים","Latest published monthly global commodity benchmarks, converted to USD/kg. Not real-time prices or supplier offers.":"מדדי מחירי סחורות עולמיים חודשיים אחרונים שפורסמו, לאחר המרה לדולר ארה״ב לק״ג. לא מחירים בזמן אמת ולא הצעות ספקים.","Refresh market source":"רענון מקור מחירי השוק","Published price data is temporarily unavailable or its format changed.":"נתוני המחירים שפורסמו אינם זמינים זמנית או שהפורמט שלהם השתנה.","Observation month":"חודש התצפית","Original value":"ערך מקורי","Original unit":"יחידה מקורית","Older benchmark":"מדד ישן יותר","Latest published observation":"התצפית האחרונה שפורסמה","World Bank commodity price source":"מקור מחירי הסחורות של הבנק העולמי","Dataset and attribution":"מערך נתונים וייחוס","Source: World Bank, Commodity Price Data (The Pink Sheet), CC BY 4.0. Converted from original units. Market benchmarks exclude fabrication, grade premiums, taxes, delivery and supplier terms. Materials without a matching published benchmark require manual pricing or a supplier quote.":"מקור: הבנק העולמי, Commodity Price Data (The Pink Sheet), CC BY 4.0. הומר מהיחידות המקוריות. מדדי השוק אינם כוללים עיבוד, תוספות מחיר לפי דרגת איכות, מיסים, משלוח ותנאי ספק. חומרים ללא מדד מתאים שפורסם מחייבים תמחור ידני או הצעת ספק."},"ar":{"All materials":"جميع المواد","Symbol":"الرمز","Family":"العائلة","State":"الحالة","Density kg/m³":"الكثافة كغ/م³","Melting point °C":"درجة الانصهار °C","Atomic number":"العدد الذري","Element":"العنصر","Atomic mass":"الكتلة الذرية","Country":"البلد","Measurement":"القياس","Unit":"الوحدة","Source":"المصدر","Updated":"تاريخ التحديث","Reference location":"موقع مرجعي","Mass (kg)":"الكتلة (كغ)","Pressure (Pa)":"الضغط (باسكال)","Volume (liters)":"الحجم (لتر)","Gravity (m/s²)":"تسارع الجاذبية (م/ث²)","Time (s)":"الزمن (ث)","Displacement (mm)":"الإزاحة (مم)","Earth":"الأرض","Moon":"القمر","Mars":"المريخ","Venus":"الزهرة","Mercury":"عطارد","Jupiter cloud tops":"قمم سحب المشتري","Ideal weightlessness":"انعدام الوزن المثالي","Aluminum":"الألومنيوم","Titanium":"التيتانيوم","Iron":"الحديد","Copper":"النحاس","Tungsten":"التنغستن","Gold":"الذهب","Silver":"الفضة","Lithium":"الليثيوم","Nickel":"النيكل","Silicon":"السيليكون","Water":"الماء","Ethanol":"الإيثانول","Argon":"الأرغون","Helium":"الهيليوم","Nitrogen":"النيتروجين","Oxygen":"الأكسجين","Neon":"النيون","Xenon":"الزينون","Polyethylene (HDPE)":"البولي إيثيلين (HDPE)","Silica glass":"زجاج السيليكا","Natural rubber":"المطاط الطبيعي","Graphite":"الغرافيت","Niobium":"النيوبيوم","Magnesium diboride":"ثنائي بوريد المغنيسيوم","Metal":"معدن","Solid":"صلب","Liquid":"سائل","Gas":"غاز","Semiconductor":"شبه موصل","Polymer":"بوليمر","Ceramic":"سيراميك","Elastomer":"مادة مطاطية مرنة","Carbon":"كربون","Quantum":"كمومي","Verified quantities are not available for this material. Showing reference locations.":"لا تتوفر كميات موثقة لهذه المادة. تُعرض المواقع المرجعية.","Rotate the globe to explore reference producing regions. Markers currently have equal size because verified resource quantities are not loaded.":"أدر الكرة الأرضية لاستكشاف مناطق الإنتاج المرجعية. العلامات متساوية الحجم حاليًا لأن كميات الموارد الموثقة لم تُحمّل.","No geographic records are loaded for this selection yet.":"لم تُحمّل سجلات جغرافية لهذا الاختيار بعد.","Verified reserves, production volumes, market prices, supplier availability and shipping estimates will be connected in a later stage.":"ستُربط الاحتياطيات الموثقة وأحجام الإنتاج وأسعار السوق وتوفر الموردين وتقديرات الشحن في مرحلة لاحقة.","Account module update not loaded. Public research remains available.":"لم يُحمّل تحديث وحدة الحساب. لا يزال البحث العام متاحًا.","USGS Global Resource Intelligence":"معلومات الموارد العالمية من USGS","USGS MCS 2026 • Historical statistics, not live supplier inventory":"USGS MCS 2026 • إحصاءات تاريخية وليست مخزون الموردين المباشر","Source records":"سجلات المصدر","Commodity labels":"تسميات السلع","Source country / group labels":"تسميات البلدان / المجموعات في المصدر","Commodity":"السلعة","Source section":"قسم المصدر","Statistic":"المؤشر الإحصائي","Measurement detail":"تفاصيل القياس","Reporting year":"سنة الإبلاغ","Multiple records per country: globe withheld to avoid double counting.":"توجد سجلات متعددة لكل بلد: لن تُعرض الكرة الأرضية لتجنب العد المزدوج.","Bubble area represents positive reported values within this exact series. Aggregate regions, unknown values and zero values are not plotted. Some country names may not resolve on the map.":"تمثل مساحة الفقاعة القيم الموجبة المبلّغ عنها في هذه السلسلة المحددة. لا تُرسم المناطق المجمعة أو القيم المجهولة أو الصفرية. قد لا يتعرف النظام على بعض أسماء البلدان في الخريطة.","Download selected records":"تنزيل السجلات المحددة","Search all source records":"البحث في جميع سجلات المصدر","Search commodity, country or statistic":"ابحث عن سلعة أو بلد أو مؤشر","Not specified":"غير محدد","Value":"القيمة","Notes":"ملاحظات","Material market pricing":"أسعار المواد في السوق","Latest published monthly global commodity benchmarks, converted to USD/kg. Not real-time prices or supplier offers.":"أحدث المؤشرات المرجعية الشهرية المنشورة للسلع العالمية بعد تحويلها إلى دولار أمريكي/كغ. ليست أسعارًا لحظية أو عروضًا من الموردين.","Refresh market source":"تحديث مصدر السوق","Published price data is temporarily unavailable or its format changed.":"بيانات الأسعار المنشورة غير متوفرة مؤقتًا أو تغير تنسيقها.","Observation month":"شهر الرصد","Original value":"القيمة الأصلية","Original unit":"الوحدة الأصلية","Older benchmark":"مؤشر مرجعي أقدم","Latest published observation":"أحدث رصد منشور","World Bank commodity price source":"مصدر أسعار السلع للبنك الدولي","Dataset and attribution":"مجموعة البيانات ونسب المصدر","Source: World Bank, Commodity Price Data (The Pink Sheet), CC BY 4.0. Converted from original units. Market benchmarks exclude fabrication, grade premiums, taxes, delivery and supplier terms. Materials without a matching published benchmark require manual pricing or a supplier quote.":"المصدر: البنك الدولي، Commodity Price Data (The Pink Sheet)، CC BY 4.0. حُولت القيم من وحداتها الأصلية. لا تشمل المؤشرات المرجعية تكاليف التصنيع أو علاوات درجات الجودة أو الضرائب أو التوصيل أو شروط الموردين. المواد التي لا يتوفر لها مؤشر منشور مطابق تتطلب تسعيرًا يدويًا أو عرضًا من المورد."},"es":{"All materials":"Todos los materiales","Symbol":"Símbolo","Family":"Familia","State":"Estado","Density kg/m³":"Densidad kg/m³","Melting point °C":"Punto de fusión °C","Atomic number":"Número atómico","Element":"Elemento","Atomic mass":"Masa atómica","Country":"País","Measurement":"Medición","Unit":"Unidad","Source":"Fuente","Updated":"Actualizado","Reference location":"Ubicación de referencia","Mass (kg)":"Masa (kg)","Pressure (Pa)":"Presión (Pa)","Volume (liters)":"Volumen (litros)","Gravity (m/s²)":"Gravedad (m/s²)","Time (s)":"Tiempo (s)","Displacement (mm)":"Desplazamiento (mm)","Earth":"Tierra","Moon":"Luna","Mars":"Marte","Venus":"Venus","Mercury":"Mercurio","Jupiter cloud tops":"Cimas de las nubes de Júpiter","Ideal weightlessness":"Ingravidez ideal"},"fr":{"All materials":"Tous les matériaux","Symbol":"Symbole","Family":"Famille","State":"État","Density kg/m³":"Masse volumique kg/m³","Melting point °C":"Point de fusion °C","Atomic number":"Numéro atomique","Element":"Élément","Atomic mass":"Masse atomique","Country":"Pays","Measurement":"Mesure","Unit":"Unité","Source":"Source","Updated":"Mis à jour","Reference location":"Lieu de référence","Mass (kg)":"Masse (kg)","Pressure (Pa)":"Pression (Pa)","Volume (liters)":"Volume (litres)","Gravity (m/s²)":"Pesanteur (m/s²)","Time (s)":"Temps (s)","Displacement (mm)":"Déplacement (mm)","Earth":"Terre","Moon":"Lune","Mars":"Mars","Venus":"Vénus","Mercury":"Mercure","Jupiter cloud tops":"Sommet des nuages de Jupiter","Ideal weightlessness":"Agravité idéale"},"de":{"All materials":"Alle Materialien","Symbol":"Symbol","Family":"Stoffgruppe","State":"Aggregatzustand","Density kg/m³":"Dichte kg/m³","Melting point °C":"Schmelzpunkt °C","Atomic number":"Ordnungszahl","Element":"Element","Atomic mass":"Atommasse","Country":"Land","Measurement":"Messgröße","Unit":"Einheit","Source":"Quelle","Updated":"Aktualisiert","Reference location":"Referenzort","Mass (kg)":"Masse (kg)","Pressure (Pa)":"Druck (Pa)","Volume (liters)":"Volumen (Liter)","Gravity (m/s²)":"Fallbeschleunigung (m/s²)","Time (s)":"Zeit (s)","Displacement (mm)":"Auslenkung (mm)","Earth":"Erde","Moon":"Mond","Mars":"Mars","Venus":"Venus","Mercury":"Merkur","Jupiter cloud tops":"Jupiters Wolkenobergrenze","Ideal weightlessness":"Ideale Schwerelosigkeit"},"pt":{"All materials":"Todos os materiais","Symbol":"Símbolo","Family":"Família","State":"Estado","Density kg/m³":"Densidade kg/m³","Melting point °C":"Ponto de fusão °C","Atomic number":"Número atômico","Element":"Elemento","Atomic mass":"Massa atômica","Country":"País","Measurement":"Medição","Unit":"Unidade","Source":"Fonte","Updated":"Atualizado","Reference location":"Local de referência","Mass (kg)":"Massa (kg)","Pressure (Pa)":"Pressão (Pa)","Volume (liters)":"Volume (litros)","Gravity (m/s²)":"Gravidade (m/s²)","Time (s)":"Tempo (s)","Displacement (mm)":"Deslocamento (mm)","Earth":"Terra","Moon":"Lua","Mars":"Marte","Venus":"Vênus","Mercury":"Mercúrio","Jupiter cloud tops":"Topo das nuvens de Júpiter","Ideal weightlessness":"Imponderabilidade ideal"},"ru":{"All materials":"Все материалы","Symbol":"Символ","Family":"Группа","State":"Агрегатное состояние","Density kg/m³":"Плотность кг/м³","Melting point °C":"Температура плавления °C","Atomic number":"Атомный номер","Element":"Элемент","Atomic mass":"Атомная масса","Country":"Страна","Measurement":"Измерение","Unit":"Единица","Source":"Источник","Updated":"Обновлено","Reference location":"Справочное местоположение","Mass (kg)":"Масса (кг)","Pressure (Pa)":"Давление (Па)","Volume (liters)":"Объём (литры)","Gravity (m/s²)":"Ускорение свободного падения (м/с²)","Time (s)":"Время (с)","Displacement (mm)":"Смещение (мм)","Earth":"Земля","Moon":"Луна","Mars":"Марс","Venus":"Венера","Mercury":"Меркурий","Jupiter cloud tops":"Верхний слой облаков Юпитера","Ideal weightlessness":"Идеальная невесомость"},"ja":{"All materials":"すべての材料","Symbol":"記号","Family":"材料群","State":"状態","Density kg/m³":"密度 kg/m³","Melting point °C":"融点 °C","Atomic number":"原子番号","Element":"元素","Atomic mass":"原子量","Country":"国","Measurement":"測定値","Unit":"単位","Source":"出典","Updated":"更新日","Reference location":"参照地点","Mass (kg)":"質量 (kg)","Pressure (Pa)":"圧力 (Pa)","Volume (liters)":"体積 (リットル)","Gravity (m/s²)":"重力加速度 (m/s²)","Time (s)":"時間 (秒)","Displacement (mm)":"変位 (mm)","Earth":"地球","Moon":"月","Mars":"火星","Venus":"金星","Mercury":"水星","Jupiter cloud tops":"木星の雲頂","Ideal weightlessness":"理想無重量状態"},"zh":{"All materials":"所有材料","Symbol":"符号","Family":"类别","State":"物态","Density kg/m³":"密度 kg/m³","Melting point °C":"熔点 °C","Atomic number":"原子序数","Element":"元素","Atomic mass":"原子质量","Country":"国家","Measurement":"测量值","Unit":"单位","Source":"来源","Updated":"更新时间","Reference location":"参考地点","Mass (kg)":"质量 (kg)","Pressure (Pa)":"压力 (Pa)","Volume (liters)":"体积 (升)","Gravity (m/s²)":"重力加速度 (m/s²)","Time (s)":"时间 (秒)","Displacement (mm)":"位移 (mm)","Earth":"地球","Moon":"月球","Mars":"火星","Venus":"金星","Mercury":"水星","Jupiter cloud tops":"木星云顶","Ideal weightlessness":"理想失重状态"},"zh-Hant":{"All materials":"所有材料","Symbol":"符號","Family":"類別","State":"物態","Density kg/m³":"密度 kg/m³","Melting point °C":"熔點 °C","Atomic number":"原子序數","Element":"元素","Atomic mass":"原子質量","Country":"國家","Measurement":"測量值","Unit":"單位","Source":"來源","Updated":"更新時間","Reference location":"參考地點","Mass (kg)":"質量 (kg)","Pressure (Pa)":"壓力 (Pa)","Volume (liters)":"體積 (公升)","Gravity (m/s²)":"重力加速度 (m/s²)","Time (s)":"時間 (秒)","Displacement (mm)":"位移 (mm)","Earth":"地球","Moon":"月球","Mars":"火星","Venus":"金星","Mercury":"水星","Jupiter cloud tops":"木星雲頂","Ideal weightlessness":"理想失重狀態"},"ko":{"All materials":"모든 재료","Symbol":"기호","Family":"재료군","State":"상태","Density kg/m³":"밀도 kg/m³","Melting point °C":"녹는점 °C","Atomic number":"원자 번호","Element":"원소","Atomic mass":"원자 질량","Country":"국가","Measurement":"측정값","Unit":"단위","Source":"출처","Updated":"업데이트","Reference location":"참조 위치","Mass (kg)":"질량 (kg)","Pressure (Pa)":"압력 (Pa)","Volume (liters)":"부피 (리터)","Gravity (m/s²)":"중력 가속도 (m/s²)","Time (s)":"시간 (초)","Displacement (mm)":"변위 (mm)","Earth":"지구","Moon":"달","Mars":"화성","Venus":"금성","Mercury":"수성","Jupiter cloud tops":"목성 구름 꼭대기","Ideal weightlessness":"이상적 무중량 상태"},"it":{"All materials":"Tutti i materiali","Symbol":"Simbolo","Family":"Famiglia","State":"Stato","Density kg/m³":"Densità kg/m³","Melting point °C":"Punto di fusione °C","Atomic number":"Numero atomico","Element":"Elemento","Atomic mass":"Massa atomica","Country":"Paese","Measurement":"Misurazione","Unit":"Unità","Source":"Fonte","Updated":"Aggiornato","Reference location":"Luogo di riferimento","Mass (kg)":"Massa (kg)","Pressure (Pa)":"Pressione (Pa)","Volume (liters)":"Volume (litri)","Gravity (m/s²)":"Accelerazione di gravità (m/s²)","Time (s)":"Tempo (s)","Displacement (mm)":"Spostamento (mm)","Earth":"Terra","Moon":"Luna","Mars":"Marte","Venus":"Venere","Mercury":"Mercurio","Jupiter cloud tops":"Sommità delle nubi di Giove","Ideal weightlessness":"Assenza di peso ideale"},"hi":{"All materials":"सभी पदार्थ","Symbol":"प्रतीक","Family":"परिवार","State":"अवस्था","Density kg/m³":"घनत्व kg/m³","Melting point °C":"गलनांक °C","Atomic number":"परमाणु क्रमांक","Element":"तत्व","Atomic mass":"परमाणु द्रव्यमान","Country":"देश","Measurement":"मापन","Unit":"इकाई","Source":"स्रोत","Updated":"अद्यतन","Reference location":"संदर्भ स्थान","Mass (kg)":"द्रव्यमान (kg)","Pressure (Pa)":"दाब (Pa)","Volume (liters)":"आयतन (लीटर)","Gravity (m/s²)":"गुरुत्वीय त्वरण (m/s²)","Time (s)":"समय (सेकंड)","Displacement (mm)":"विस्थापन (mm)","Earth":"पृथ्वी","Moon":"चंद्रमा","Mars":"मंगल","Venus":"शुक्र","Mercury":"बुध","Jupiter cloud tops":"बृहस्पति के बादलों का शीर्ष","Ideal weightlessness":"आदर्श भारहीनता"},"fa":{"All materials":"همه مواد","Symbol":"نماد","Family":"خانواده","State":"حالت","Density kg/m³":"چگالی kg/m³","Melting point °C":"نقطه ذوب °C","Atomic number":"عدد اتمی","Element":"عنصر","Atomic mass":"جرم اتمی","Country":"کشور","Measurement":"اندازه‌گیری","Unit":"واحد","Source":"منبع","Updated":"به‌روزشده","Reference location":"مکان مرجع","Mass (kg)":"جرم (کیلوگرم)","Pressure (Pa)":"فشار (پاسکال)","Volume (liters)":"حجم (لیتر)","Gravity (m/s²)":"شتاب گرانشی (m/s²)","Time (s)":"زمان (ثانیه)","Displacement (mm)":"جابجایی (mm)","Earth":"زمین","Moon":"ماه","Mars":"مریخ","Venus":"زهره","Mercury":"عطارد","Jupiter cloud tops":"بالای ابرهای مشتری","Ideal weightlessness":"بی‌وزنی ایدئال"}}
for _locale, _phrases in _MATERIA_DISPLAY_TERMS.items():
    _network_language.TRANSLATIONS[_locale].update(_phrases)
# Localized presentation of lab results; original numerical JSON can be viewed unchanged.
_MATERIA_RESULT_TERMS = {"en":{"Material name":"Material name","Reference state":"Reference state","Gravitational force (N)":"Gravitational force (N)","Particle number density (1/m³)":"Particle number density (1/m³)","Mean particle spacing (m)":"Mean particle spacing (m)","Thermal energy per particle (J)":"Thermal energy per particle (J)","Magnetic energy density (J/m³)":"Magnetic energy density (J/m³)","Model":"Model","Critical temperature (K)":"Critical temperature (K)","Below critical temperature":"Below critical temperature","Magnetic field present":"Magnetic field present","Magnetic flux quantum (Wb)":"Magnetic flux quantum (Wb)","Superconductor type":"Superconductor type","Quantum locking confirmed":"Quantum locking confirmed","Limitation":"Limitation","Temperature (°C)":"Temperature (°C)","Reference melting point (°C)":"Reference melting point (°C)","At or above reference melting point":"At or above reference melting point","Original result (JSON)":"Original result (JSON)","Independent environmental calculations":"Independent environmental calculations","Preliminary screening only":"Preliminary screening only","Requires critical field, current, geometry and flux pinning data.":"Requires critical field, current, geometry and flux pinning data.","Reference melting point only; pressure-dependent phase changes are not modeled.":"Reference melting point only; pressure-dependent phase changes are not modeled.","Independent models, not coupled physics":"Independent models, not coupled physics","Reference density held constant":"Reference density held constant","No chemical reaction prediction":"No chemical reaction prediction","No structural failure prediction":"No structural failure prediction","No confirmed quantum locking":"No confirmed quantum locking","Educational assessment only":"Educational assessment only","Type II":"Type II"},"hy":{"Material name":"Նյութի անվանում","Reference state":"Հղման վիճակ","Gravitational force (N)":"Ձգողական ուժ (Ն)","Particle number density (1/m³)":"Մասնիկների թվային խտություն (1/մ³)","Mean particle spacing (m)":"Մասնիկների միջին հեռավորություն (մ)","Thermal energy per particle (J)":"Մեկ մասնիկի ջերմային էներգիա (Ջ)","Magnetic energy density (J/m³)":"Մագնիսական էներգիայի խտություն (Ջ/մ³)","Model":"Մոդել","Critical temperature (K)":"Կրիտիկական ջերմաստիճան (Կ)","Below critical temperature":"Կրիտիկական ջերմաստիճանից ցածր","Magnetic field present":"Մագնիսական դաշտ առկա է","Magnetic flux quantum (Wb)":"Մագնիսական հոսքի քվանտ (Վբ)","Superconductor type":"Գերհաղորդչի տեսակ","Quantum locking confirmed":"Քվանտային ամրակցումը հաստատված է","Limitation":"Սահմանափակում","Temperature (°C)":"Ջերմաստիճան (°C)","Reference melting point (°C)":"Հղման հալման ջերմաստիճան (°C)","At or above reference melting point":"Հղման հալման ջերմաստիճանին հավասար կամ ավելի բարձր","Original result (JSON)":"Սկզբնական արդյունք (JSON)","Independent environmental calculations":"Շրջակա միջավայրի անկախ հաշվարկներ","Preliminary screening only":"Միայն նախնական գնահատում","Requires critical field, current, geometry and flux pinning data.":"Անհրաժեշտ են տվյալներ կրիտիկական դաշտի, հոսանքի, երկրաչափության և մագնիսական հոսքի ամրակցման վերաբերյալ։","Reference melting point only; pressure-dependent phase changes are not modeled.":"Միայն հղման հալման ջերմաստիճանն է կիրառվում. ճնշումից կախված փուլային փոփոխությունները չեն մոդելավորվում։","Independent models, not coupled physics":"Անկախ մոդելներ, ոչ թե փոխկապակցված ֆիզիկական գործընթացներ","Reference density held constant":"Հղման խտությունը հաստատուն է համարվում","No chemical reaction prediction":"Քիմիական ռեակցիա չի կանխատեսվում","No structural failure prediction":"Կառուցվածքային խափանում չի կանխատեսվում","No confirmed quantum locking":"Քվանտային ամրակցումը հաստատված չէ","Educational assessment only":"Միայն ուսումնական գնահատում","Type II":"II տիպ"},"he":{"Material name":"שם החומר","Reference state":"מצב ייחוס","Gravitational force (N)":"כוח כבידה (N)","Particle number density (1/m³)":"צפיפות מספרית של חלקיקים (1/m³)","Mean particle spacing (m)":"מרחק ממוצע בין חלקיקים (m)","Thermal energy per particle (J)":"אנרגיה תרמית לחלקיק (J)","Magnetic energy density (J/m³)":"צפיפות אנרגיה מגנטית (J/m³)","Model":"מודל","Critical temperature (K)":"טמפרטורה קריטית (K)","Below critical temperature":"מתחת לטמפרטורה הקריטית","Magnetic field present":"קיים שדה מגנטי","Magnetic flux quantum (Wb)":"קוונט השטף המגנטי (Wb)","Superconductor type":"סוג מוליך־העל","Quantum locking confirmed":"נעילה קוונטית אושרה","Limitation":"מגבלה","Temperature (°C)":"טמפרטורה (°C)","Reference melting point (°C)":"נקודת התכה ייחוסית (°C)","At or above reference melting point":"בנקודת ההתכה הייחוסית או מעליה","Original result (JSON)":"תוצאה מקורית (JSON)","Independent environmental calculations":"חישובים סביבתיים עצמאיים","Preliminary screening only":"בדיקה ראשונית בלבד","Requires critical field, current, geometry and flux pinning data.":"נדרשים נתונים על שדה קריטי, זרם, גאומטריה ועיגון שטף מגנטי.","Reference melting point only; pressure-dependent phase changes are not modeled.":"נקודת התכה ייחוסית בלבד; שינויי פאזה תלויי לחץ אינם ממודלים.","Independent models, not coupled physics":"מודלים עצמאיים, לא פיזיקה מצומדת","Reference density held constant":"צפיפות הייחוס נשמרת קבועה","No chemical reaction prediction":"אין חיזוי של תגובה כימית","No structural failure prediction":"אין חיזוי של כשל מבני","No confirmed quantum locking":"נעילה קוונטית לא אושרה","Educational assessment only":"הערכה לימודית בלבד","Type II":"סוג II"},"ar":{"Material name":"اسم المادة","Reference state":"الحالة المرجعية","Gravitational force (N)":"قوة الجاذبية (نيوتن)","Particle number density (1/m³)":"الكثافة العددية للجسيمات (1/م³)","Mean particle spacing (m)":"متوسط المسافة بين الجسيمات (م)","Thermal energy per particle (J)":"الطاقة الحرارية لكل جسيم (جول)","Magnetic energy density (J/m³)":"كثافة الطاقة المغناطيسية (جول/م³)","Model":"النموذج","Critical temperature (K)":"درجة الحرارة الحرجة (كلفن)","Below critical temperature":"أقل من درجة الحرارة الحرجة","Magnetic field present":"وجود مجال مغناطيسي","Magnetic flux quantum (Wb)":"كم التدفق المغناطيسي (ويبر)","Superconductor type":"نوع الموصل الفائق","Quantum locking confirmed":"تم تأكيد التثبيت الكمومي","Limitation":"القيود","Temperature (°C)":"درجة الحرارة (°C)","Reference melting point (°C)":"درجة الانصهار المرجعية (°C)","At or above reference melting point":"عند درجة الانصهار المرجعية أو أعلى منها","Original result (JSON)":"النتيجة الأصلية (JSON)","Independent environmental calculations":"حسابات بيئية مستقلة","Preliminary screening only":"فحص أولي فقط","Requires critical field, current, geometry and flux pinning data.":"يلزم توفر بيانات عن المجال الحرج والتيار والهندسة وتثبيت التدفق المغناطيسي.","Reference melting point only; pressure-dependent phase changes are not modeled.":"درجة الانصهار المرجعية فقط؛ لم تُنمذج التحولات الطورية المعتمدة على الضغط.","Independent models, not coupled physics":"نماذج مستقلة وليست فيزياء مترابطة","Reference density held constant":"تُفترض الكثافة المرجعية ثابتة","No chemical reaction prediction":"لا يوجد تنبؤ بالتفاعلات الكيميائية","No structural failure prediction":"لا يوجد تنبؤ بالفشل الإنشائي","No confirmed quantum locking":"لم يُؤكد التثبيت الكمومي","Educational assessment only":"تقييم تعليمي فقط","Type II":"النوع الثاني"}}
for _locale, _phrases in _MATERIA_RESULT_TERMS.items():
    _network_language.TRANSLATIONS[_locale].update(_phrases)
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
        selected,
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
        results,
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
        pd.DataFrame(elements),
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
            pd.DataFrame(result),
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
