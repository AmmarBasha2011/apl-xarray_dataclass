"""مولّد تلقائياً — مكتبة xarray_dataclass لـ APL.

مكتبة xarray_dataclass للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية xarray_dataclass، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

XARRAY_DATACLASS_FUNCS = {
    "كساري_داتاكلاس_تيبينج_بيانات_كلاس": "xarray_dataclass.typing.DataClass",
    "كساري_داتاكلاس_تيبينج_جد_انوتاتيد": "xarray_dataclass.typing.find_annotated",
    "كساري_داتاكلاس_تيبينج_جلب_اسم": "xarray_dataclass.typing.get_name",
    "كساري_داتاكلاس_تيبينج_جلب_انوتاتيد": "xarray_dataclass.typing.get_annotated",
    "كساري_داتاكلاس_تيبينج_جلب_انوتاتيونس": "xarray_dataclass.typing.get_annotations",
    "كساري_داتاكلاس_تيبينج_جلب_داتاكلاس": "xarray_dataclass.typing.get_dataclass",
    "كساري_داتاكلاس_تيبينج_جلب_دتيب": "xarray_dataclass.typing.get_dtype",
    "كساري_داتاكلاس_تيبينج_جلب_ديمس": "xarray_dataclass.typing.get_dims",
    "كساري_داتاكلاس_تيبينج_جلب_رول": "xarray_dataclass.typing.get_role",
    "كساري_داتاكلاس_تيبينج_دينوتات": "xarray_dataclass.typing.deannotate",
    "كساري_داتاكلاس_تيبينج_رول": "xarray_dataclass.typing.Role",
    "كساري_داتاكلاس_تيبينج_رول_انوتاتيس": "xarray_dataclass.typing.Role.annotates",
    "كساري_داتاكلاس_تيبينج_لابيليد": "xarray_dataclass.typing.Labeled",
    "كساري_داتاكلاس_داتاري_اس_بيانات_اري": "xarray_dataclass.dataarray.AsDataArray",
    "كساري_داتاكلاس_داتاري_اس_بيانات_اري_جديد": "xarray_dataclass.dataarray.AsDataArray.new",
    "كساري_داتاكلاس_داتاري_اس_بيانات_اري_زيروس": "xarray_dataclass.dataarray.AsDataArray.zeros",
    "كساري_داتاكلاس_داتاري_اس_بيانات_اري_شابيد": "xarray_dataclass.dataarray.AsDataArray.shaped",
    "كساري_داتاكلاس_داتاري_اس_بيانات_اري_فول": "xarray_dataclass.dataarray.AsDataArray.full",
    "كساري_داتاكلاس_داتاري_اس_بيانات_اري_ونيس": "xarray_dataclass.dataarray.AsDataArray.ones",
    "كساري_داتاكلاس_داتاري_اس_بيانات_اري_يمبتي": "xarray_dataclass.dataarray.AsDataArray.empty",
    "كساري_داتاكلاس_داتاري_اسداتاري": "xarray_dataclass.dataarray.asdataarray",
    "كساري_داتاكلاس_داتاري_كلاسبروبيرتي": "xarray_dataclass.dataarray.classproperty",
    "كساري_داتاكلاس_داتاري_وبتيونيد_كلاس": "xarray_dataclass.dataarray.OptionedClass",
    "كساري_داتاكلاس_داتاسيت_اس_داتاسيت": "xarray_dataclass.dataset.AsDataset",
    "كساري_داتاكلاس_داتاسيت_اس_داتاسيت_جديد": "xarray_dataclass.dataset.AsDataset.new",
    "كساري_داتاكلاس_داتاسيت_اس_داتاسيت_زيروس": "xarray_dataclass.dataset.AsDataset.zeros",
    "كساري_داتاكلاس_داتاسيت_اس_داتاسيت_شابيد": "xarray_dataclass.dataset.AsDataset.shaped",
    "كساري_داتاكلاس_داتاسيت_اس_داتاسيت_فول": "xarray_dataclass.dataset.AsDataset.full",
    "كساري_داتاكلاس_داتاسيت_اس_داتاسيت_ونيس": "xarray_dataclass.dataset.AsDataset.ones",
    "كساري_داتاكلاس_داتاسيت_اس_داتاسيت_يمبتي": "xarray_dataclass.dataset.AsDataset.empty",
    "كساري_داتاكلاس_داتاسيت_اسداتاسيت": "xarray_dataclass.dataset.asdataset",
    "كساري_داتاكلاس_داتاسيت_كلاسبروبيرتي": "xarray_dataclass.dataset.classproperty",
    "كساري_داتاكلاس_داتاسيت_وبتيونيد_كلاس": "xarray_dataclass.dataset.OptionedClass",
    "كساري_داتاكلاس_داتاموديل_اتر_ينتري": "xarray_dataclass.datamodel.AttrEntry",
    "كساري_داتاكلاس_داتاموديل_بيانات_موديل": "xarray_dataclass.datamodel.DataModel",
    "كساري_داتاكلاس_داتاموديل_بيانات_موديل_فروم_داتاكلاس": "xarray_dataclass.datamodel.DataModel.from_dataclass",
    "كساري_داتاكلاس_داتاموديل_بيانات_ينتري": "xarray_dataclass.datamodel.DataEntry",
    "كساري_داتاكلاس_داتاموديل_جلب_تيبيداري": "xarray_dataclass.datamodel.get_typedarray",
    "كساري_داتاكلاس_داتاموديل_جلب_ينتري": "xarray_dataclass.datamodel.get_entry",
    "كساري_داتاكلاس_داتاموديل_ميسينج_نوع": "xarray_dataclass.datamodel.MissingType",
    "كساري_داتاكلاس_داتاموديل_يفال_داتاكلاس": "xarray_dataclass.datamodel.eval_dataclass",
    "كساري_داتاكلاس_داتاوبتيونس_بيانات_خيارات": "xarray_dataclass.dataoptions.DataOptions",
}

XARRAY_DATACLASS_CONSTS = {
}

IMPORT_MODULES = ['xarray_dataclass', 'xarray_dataclass.dataarray', 'xarray_dataclass.datamodel', 'xarray_dataclass.dataoptions', 'xarray_dataclass.dataset', 'xarray_dataclass.typing']
IMPORT_CHECK = r"(?<![\w.])(?:xarray_dataclass)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

XARRAY_DATACLASS_HELP = [
    "# xarray_dataclass - مكتبة xarray_dataclass للغة APL",
]

_XARRAY_DATACLASS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _xarray_dataclass_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in XARRAY_DATACLASS_CONSTS:
        return XARRAY_DATACLASS_CONSTS[word]
    if word in XARRAY_DATACLASS_FUNCS:
        return XARRAY_DATACLASS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def XARRAY_DATACLASS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _XARRAY_DATACLASS_TOKEN.sub(_xarray_dataclass_replace, text)
