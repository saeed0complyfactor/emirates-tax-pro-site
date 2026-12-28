"""Laws and regulations library: content/laws/*.json -> one page per language at /laws/."""
import json
from pathlib import Path

SRC = Path(__file__).parent / "content" / "laws"
TOPICS = ["corporate-tax", "free-zones", "transfer-pricing", "top-up-tax", "tax-residency", "vat", "e-invoicing", "excise", "procedures", "accounting"]
TYPES = ["law", "cabinet", "ministerial", "fta-decision", "clarification", "guide"]
CHECKED = "2026-12-29"

UI = {
    "en": {
        "label": "Laws and regulations", "title": "UAE Tax Laws and Regulations: PDF Library", "h1": "UAE tax <em>laws</em> and regulations",
        "desc": "UAE corporate tax, VAT, excise, e-invoicing and tax procedures laws, decisions and FTA guides in one searchable list, each linked to the official PDF.",
        "search": "Search by name, number or year", "all": "All topics", "all_types": "All document types", "count": "documents", "none": "Nothing matches. Try a shorter word or another topic.",
        "topic": "Topic", "type": "Document type",
        "note": "Every link opens the document on the official government site, so you always read the published text. Links last checked on 29 December 2026. Where the English and Arabic texts differ, the Arabic text prevails.",
        "en_doc": "English", "ar_doc": "Arabic", "decree": "Federal Decree-Law", "directive": "FTA Directive", "no": "No.", "of": "of", "status": {"amended": "Amended", "replaced": "Replaced"},
        "topics": ["Corporate tax", "Free zones", "Transfer pricing", "Top-up tax", "Tax residency", "VAT", "E-invoicing", "Excise tax", "Tax procedures and penalties", "Accounting, audit and payroll"],
        "types": ["Law", "Cabinet Decision", "Ministerial Decision", "FTA Decision", "Public clarification", "Guide"],
    },
    "ar": {
        "label": "القوانين واللوائح", "title": "قوانين ولوائح الضرائب في الإمارات: مكتبة PDF", "h1": "<em>قوانين</em> ولوائح الضرائب في الإمارات",
        "desc": "قوانين وقرارات ضريبة الشركات والقيمة المضافة والضريبة الانتقائية والفوترة الإلكترونية والإجراءات الضريبية وأدلة الهيئة في قائمة واحدة، مع رابط الملف الرسمي.",
        "search": "ابحث بالاسم أو الرقم أو السنة", "all": "كل الموضوعات", "all_types": "كل أنواع الوثائق", "count": "وثيقة", "none": "لا توجد نتائج. جرّب كلمة أقصر أو موضوعاً آخر.",
        "topic": "الموضوع", "type": "نوع الوثيقة",
        "note": "يفتح كل رابط الوثيقة على الموقع الحكومي الرسمي، فتقرأ دائماً النص المنشور. آخر مراجعة للروابط في 29 ديسمبر 2026. وعند اختلاف النصين العربي والإنجليزي يُعتد بالنص العربي.",
        "en_doc": "الإنجليزية", "ar_doc": "العربية", "decree": "مرسوم بقانون اتحادي", "directive": "توجيه الهيئة", "no": "رقم", "of": "لسنة", "status": {"amended": "معدّل", "replaced": "مستبدل"},
        "topics": ["ضريبة الشركات", "المناطق الحرة", "التسعير التحويلي", "الضريبة التكميلية", "الإقامة الضريبية", "ضريبة القيمة المضافة", "الفوترة الإلكترونية", "الضريبة الانتقائية", "الإجراءات الضريبية والغرامات", "المحاسبة والتدقيق والرواتب"],
        "types": ["قانون", "قرار مجلس الوزراء", "قرار وزاري", "قرار الهيئة", "توضيح عام", "دليل"],
    },
    "ru": {
        "label": "Законы и нормативные акты", "title": "Налоговые законы ОАЭ: библиотека документов PDF", "h1": "Налоговые <em>законы</em> ОАЭ",
        "desc": "Законы, решения и руководства FTA по корпоративному налогу, НДС, акцизам, электронным счетам и налоговым процедурам в одном списке со ссылками на официальные PDF.",
        "search": "Поиск по названию, номеру или году", "all": "Все темы", "all_types": "Все виды документов", "count": "документов", "none": "Ничего не найдено. Попробуйте более короткое слово или другую тему.",
        "topic": "Тема", "type": "Вид документа",
        "note": "Каждая ссылка открывает документ на официальном государственном сайте, поэтому вы всегда читаете опубликованный текст. Ссылки проверены 29 декабря 2026 года. При расхождении английского и арабского текстов приоритет имеет арабский.",
        "en_doc": "Английский", "ar_doc": "Арабский", "decree": "Федеральный декрет-закон", "directive": "Директива FTA", "no": "№", "of": "от", "status": {"amended": "Изменен", "replaced": "Заменен"},
        "topics": ["Корпоративный налог", "Свободные зоны", "Трансфертное ценообразование", "Дополнительный налог (top-up tax)", "Налоговое резидентство", "НДС", "Электронные счета", "Акцизы", "Налоговые процедуры и штрафы", "Учет, аудит и зарплата"],
        "types": ["Закон", "Решение Кабинета министров", "Министерское решение", "Решение FTA", "Публичное разъяснение", "Руководство"],
    },
}


def load():
    docs, seen = [], set()
    for f in sorted(SRC.glob("*.json")):
        for d in json.loads(f.read_text(encoding="utf-8")):
            assert d["topic"] in TOPICS and d["type"] in TYPES, (f.name, d["id"])
            assert d["id"] not in seen, f"duplicate id {d['id']}"
            assert d["url_en"] or d["url_ar"], d["id"]
            assert all(d["title"][l] for l in UI), d["id"]
            seen.add(d["id"])
            docs.append(d)
    # the main (amended, consolidated) law comes before the laws that amended it
    return sorted(docs, key=lambda d: (TYPES.index(d["type"]), d["type"] == "law" and d["status"] != "amended"))


def is_directive(d):  # FTA directives share the FTA decisions' number series, so they need their own label
    return d["title"]["en"].startswith("Directive: ")


def title(d, lang):
    t = d["title"][lang]
    t = t.split(": ", 1)[1] if is_directive(d) else t
    return t[0].upper() + t[1:]


def is_pdf(url):
    return ".pdf" in url.lower() or url.endswith("/download")


def ref(d, lang):
    """'Cabinet Decision No. 100 of 2023', or 'Guide CTGFZP1' for coded documents."""
    u, n = UI[lang], str(d["number"])
    kind = u["decree"] if d["type"] == "law" else u["directive"] if is_directive(d) else u["types"][TYPES.index(d["type"])]
    if not n:
        return f"{kind}, {d['year']}"
    if not n.isdigit():
        return f"{kind} {n}" + (f", {d['year']}" if d["year"] else "")  # undated documents carry no year
    return f"{kind} {u['no']} {n} {u['of']} {d['year']}" + (" г." if lang == "ru" else "")
