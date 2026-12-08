"""مولّد تلقائياً — مكتبة inoutlists لـ APL.

مكتبة inoutlists للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية inoutlists، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

INOUTLISTS_FUNCS = {
    "يناوتليستس_دومبيرس_دومبير": "inoutlists.dumpers.Dumper",
    "يناوتليستس_دومبيرس_دومبير_CSV": "inoutlists.dumpers.DumperCSV",
    "يناوتليستس_دومبيرس_دومبير_CSV_فرّغ": "inoutlists.dumpers.DumperCSV.dump",
    "يناوتليستس_دومبيرس_دومبير_JSON": "inoutlists.dumpers.DumperJSON",
    "يناوتليستس_دومبيرس_دومبير_JSON_فرّغ": "inoutlists.dumpers.DumperJSON.dump",
    "يناوتليستس_دومبيرس_دومبير_بانداس": "inoutlists.dumpers.DumperPandas",
    "يناوتليستس_دومبيرس_دومبير_بانداس_فرّغ": "inoutlists.dumpers.DumperPandas.dump",
    "يناوتليستس_دومبيرس_دومبير_فرّغ": "inoutlists.dumpers.Dumper.dump",
    "يناوتليستس_دومبيرس_فرّغ": "inoutlists.dumpers.dump",
    "يناوتليستس_لوديرس_حمّل": "inoutlists.loaders.load",
    "يناوتليستس_لوديرس_لودير": "inoutlists.loaders.Loader",
    "يناوتليستس_لوديرس_لودير_EUXML": "inoutlists.loaders.LoaderEUXML",
    "يناوتليستس_لوديرس_لودير_EUXML_جلب_ادتيونال_ينفورماتيون": "inoutlists.loaders.LoaderEUXML.getAddtionalInformation",
    "يناوتليستس_لوديرس_لودير_EUXML_جلب_ادريسيس": "inoutlists.loaders.LoaderEUXML.getAddresses",
    "يناوتليستس_لوديرس_لودير_EUXML_جلب_بروجرامس": "inoutlists.loaders.LoaderEUXML.getPrograms",
    "يناوتليستس_لوديرس_لودير_EUXML_جلب_بلاسيس_من_بيرث": "inoutlists.loaders.LoaderEUXML.getPlacesOfBirth",
    "يناوتليستس_لوديرس_لودير_EUXML_جلب_داتيس_من_بيرث": "inoutlists.loaders.LoaderEUXML.getDatesOfBirth",
    "يناوتليستس_لوديرس_لودير_EUXML_جلب_ناتيوناليتيس": "inoutlists.loaders.LoaderEUXML.getNationalities",
    "يناوتليستس_لوديرس_لودير_EUXML_جلب_ناميس": "inoutlists.loaders.LoaderEUXML.getNames",
    "يناوتليستس_لوديرس_لودير_EUXML_جلب_نوع": "inoutlists.loaders.LoaderEUXML.getType",
    "يناوتليستس_لوديرس_لودير_EUXML_جلب_يد": "inoutlists.loaders.LoaderEUXML.getId",
    "يناوتليستس_لوديرس_لودير_EUXML_جلب_يدينتيفيكاتيونس": "inoutlists.loaders.LoaderEUXML.getIdentifications",
    "يناوتليستس_لوديرس_لودير_EUXML_حمّل": "inoutlists.loaders.LoaderEUXML.load",
    "يناوتليستس_لوديرس_لودير_UNXML": "inoutlists.loaders.LoaderUNXML",
    "يناوتليستس_لوديرس_لودير_UNXML_جلب_ادتيونال_ينفورماتيون": "inoutlists.loaders.LoaderUNXML.getAddtionalInformation",
    "يناوتليستس_لوديرس_لودير_UNXML_جلب_ادريسيس": "inoutlists.loaders.LoaderUNXML.getAddresses",
    "يناوتليستس_لوديرس_لودير_UNXML_جلب_بروجرامس": "inoutlists.loaders.LoaderUNXML.getPrograms",
    "يناوتليستس_لوديرس_لودير_UNXML_جلب_بلاسيس_من_بيرث": "inoutlists.loaders.LoaderUNXML.getPlacesOfBirth",
    "يناوتليستس_لوديرس_لودير_UNXML_جلب_داتيس_من_بيرث": "inoutlists.loaders.LoaderUNXML.getDatesOfBirth",
    "يناوتليستس_لوديرس_لودير_UNXML_جلب_ناتيوناليتيس": "inoutlists.loaders.LoaderUNXML.getNationalities",
    "يناوتليستس_لوديرس_لودير_UNXML_جلب_ناميس": "inoutlists.loaders.LoaderUNXML.getNames",
    "يناوتليستس_لوديرس_لودير_UNXML_جلب_نوع": "inoutlists.loaders.LoaderUNXML.getType",
    "يناوتليستس_لوديرس_لودير_UNXML_جلب_يد": "inoutlists.loaders.LoaderUNXML.getId",
    "يناوتليستس_لوديرس_لودير_UNXML_جلب_يدينتيفيكاتيونس": "inoutlists.loaders.LoaderUNXML.getIdentifications",
    "يناوتليستس_لوديرس_لودير_UNXML_حمّل": "inoutlists.loaders.LoaderUNXML.load",
    "يناوتليستس_لوديرس_لودير_XML": "inoutlists.loaders.LoaderXML",
    "يناوتليستس_لوديرس_لودير_XML_حمّل": "inoutlists.loaders.LoaderXML.load",
    "يناوتليستس_لوديرس_لودير_XML_ستشيما_فاليداتيون": "inoutlists.loaders.LoaderXML.schemaValidation",
    "يناوتليستس_لوديرس_لودير_جلب_ISO_كود_فروم_كاونتري_اسم": "inoutlists.loaders.Loader.getISOCodeFromCountryName",
    "يناوتليستس_لوديرس_لودير_جلب_ادتيونال_ينفورماتيون": "inoutlists.loaders.Loader.getAddtionalInformation",
    "يناوتليستس_لوديرس_لودير_جلب_ادريسيس": "inoutlists.loaders.Loader.getAddresses",
    "يناوتليستس_لوديرس_لودير_جلب_بروجرامس": "inoutlists.loaders.Loader.getPrograms",
    "يناوتليستس_لوديرس_لودير_جلب_بلاسيس_من_بيرث": "inoutlists.loaders.Loader.getPlacesOfBirth",
    "يناوتليستس_لوديرس_لودير_جلب_داتيس_من_بيرث": "inoutlists.loaders.Loader.getDatesOfBirth",
    "يناوتليستس_لوديرس_لودير_جلب_كاونتري_اسم_فروم_ISO_كود": "inoutlists.loaders.Loader.getCountryNameFromISOCode",
    "يناوتليستس_لوديرس_لودير_جلب_ناتيوناليتيس": "inoutlists.loaders.Loader.getNationalities",
    "يناوتليستس_لوديرس_لودير_جلب_ناميس": "inoutlists.loaders.Loader.getNames",
    "يناوتليستس_لوديرس_لودير_جلب_نوع": "inoutlists.loaders.Loader.getType",
    "يناوتليستس_لوديرس_لودير_جلب_يد": "inoutlists.loaders.Loader.getId",
    "يناوتليستس_لوديرس_لودير_جلب_يدينتيفيكاتيونس": "inoutlists.loaders.Loader.getIdentifications",
    "يناوتليستس_لوديرس_لودير_حمّل": "inoutlists.loaders.Loader.load",
    "يناوتليستس_لوديرس_لودير_حمّل_قائمة_ينتري": "inoutlists.loaders.Loader.loadListEntry",
    "يناوتليستس_لوديرس_لودير_ديدوب_ديكتس_قائمة": "inoutlists.loaders.Loader.dedupDictsList",
    "يناوتليستس_لوديرس_لودير_ديدوب_قائمة": "inoutlists.loaders.Loader.dedupList",
    "يناوتليستس_لوديرس_لودير_ستريب_ادفانك": "inoutlists.loaders.Loader.stripAdvance",
    "يناوتليستس_لوديرس_لودير_لكسمل_جد_نص": "inoutlists.loaders.Loader.lxmlFindText",
    "يناوتليستس_لوديرس_لودير_لكسمل_جلب_اتريب_قيمة": "inoutlists.loaders.Loader.lxmlGetAttribValue",
    "يناوتليستس_لوديرس_لودير_وفاكسمل": "inoutlists.loaders.LoaderOFACXML",
    "يناوتليستس_لوديرس_لودير_وفاكسمل_جلب_ISO_تاريخ_فروم_OFAC_تاريخ": "inoutlists.loaders.LoaderOFACXML.getISODateFromOFACDate",
    "يناوتليستس_لوديرس_لودير_وفاكسمل_جلب_ادتيونال_ينفورماتيون": "inoutlists.loaders.LoaderOFACXML.getAddtionalInformation",
    "يناوتليستس_لوديرس_لودير_وفاكسمل_جلب_ادريسيس": "inoutlists.loaders.LoaderOFACXML.getAddresses",
    "يناوتليستس_لوديرس_لودير_وفاكسمل_جلب_اسم_OFAC": "inoutlists.loaders.LoaderOFACXML.getNameOFAC",
    "يناوتليستس_لوديرس_لودير_وفاكسمل_جلب_بروجرامس": "inoutlists.loaders.LoaderOFACXML.getPrograms",
    "يناوتليستس_لوديرس_لودير_وفاكسمل_جلب_بلاسيس_من_بيرث": "inoutlists.loaders.LoaderOFACXML.getPlacesOfBirth",
    "يناوتليستس_لوديرس_لودير_وفاكسمل_جلب_داتيس_من_بيرث": "inoutlists.loaders.LoaderOFACXML.getDatesOfBirth",
    "يناوتليستس_لوديرس_لودير_وفاكسمل_جلب_كاونتري_من_بيرث_OFAC": "inoutlists.loaders.LoaderOFACXML.getCountryOfBirthOFAC",
    "يناوتليستس_لوديرس_لودير_وفاكسمل_جلب_ناتيوناليتيس": "inoutlists.loaders.LoaderOFACXML.getNationalities",
    "يناوتليستس_لوديرس_لودير_وفاكسمل_جلب_ناميس": "inoutlists.loaders.LoaderOFACXML.getNames",
    "يناوتليستس_لوديرس_لودير_وفاكسمل_جلب_نوع": "inoutlists.loaders.LoaderOFACXML.getType",
    "يناوتليستس_لوديرس_لودير_وفاكسمل_جلب_يد": "inoutlists.loaders.LoaderOFACXML.getId",
    "يناوتليستس_لوديرس_لودير_وفاكسمل_جلب_يدينتيفيكاتيونس": "inoutlists.loaders.LoaderOFACXML.getIdentifications",
    "يناوتليستس_لوديرس_لودير_وفاكسمل_حمّل": "inoutlists.loaders.LoaderOFACXML.load",
}

INOUTLISTS_CONSTS = {
}

IMPORT_MODULES = ['inoutlists', 'inoutlists.dumpers', 'inoutlists.loaders']
IMPORT_CHECK = r"(?<![\w.])(?:inoutlists)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

INOUTLISTS_HELP = [
    "# inoutlists - مكتبة inoutlists للغة APL",
]

_INOUTLISTS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _inoutlists_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in INOUTLISTS_CONSTS:
        return INOUTLISTS_CONSTS[word]
    if word in INOUTLISTS_FUNCS:
        return INOUTLISTS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def INOUTLISTS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _INOUTLISTS_TOKEN.sub(_inoutlists_replace, text)
