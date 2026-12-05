"""مولّد تلقائياً — مكتبة planetary_computer لـ APL.

مكتبة planetary_computer للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية planetary_computer، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PLANETARY_COMPUTER_FUNCS = {
    "بلانيتاري_كومبوتير_ساس_SAS_أساس": "planetary_computer.sas.SASBase",
    "بلانيتاري_كومبوتير_ساس_SAS_توكين": "planetary_computer.sas.SASToken",
    "بلانيتاري_كومبوتير_ساس_SAS_توكين_سيجن": "planetary_computer.sas.SASToken.sign",
    "بلانيتاري_كومبوتير_ساس_SAS_توكين_مدة_حياة": "planetary_computer.sas.SASToken.ttl",
    "بلانيتاري_كومبوتير_ساس_جلب_توكين": "planetary_computer.sas.get_token",
    "بلانيتاري_كومبوتير_ساس_سيجن": "planetary_computer.sas.sign",
    "بلانيتاري_كومبوتير_ساس_سيجن_اسيت": "planetary_computer.sas.sign_asset",
    "بلانيتاري_كومبوتير_ساس_سيجن_اسيتس": "planetary_computer.sas.sign_assets",
    "بلانيتاري_كومبوتير_ساس_سيجن_عنصر": "planetary_computer.sas.sign_item",
    "بلانيتاري_كومبوتير_ساس_سيجن_عنصر_كوليكتيون": "planetary_computer.sas.sign_item_collection",
    "بلانيتاري_كومبوتير_ساس_سيجن_فرت_نص": "planetary_computer.sas.sign_vrt_string",
    "بلانيتاري_كومبوتير_ساس_سيجن_كوليكتيون": "planetary_computer.sas.sign_collection",
    "بلانيتاري_كومبوتير_ساس_سيجن_مابينج": "planetary_computer.sas.sign_mapping",
    "بلانيتاري_كومبوتير_ساس_سيجن_نص": "planetary_computer.sas.sign_string",
    "بلانيتاري_كومبوتير_ساس_سيجن_ورل": "planetary_computer.sas.sign_url",
    "بلانيتاري_كومبوتير_ساس_سيجن_ينبلاك": "planetary_computer.sas.sign_inplace",
    "بلانيتاري_كومبوتير_ساس_سيجنيد_لينك": "planetary_computer.sas.SignedLink",
    "بلانيتاري_كومبوتير_سيتينجس_سيتينجس": "planetary_computer.settings.Settings",
    "بلانيتاري_كومبوتير_سيتينجس_سيتينجس_جلب": "planetary_computer.settings.Settings.get",
    "بلانيتاري_كومبوتير_سيتينجس_ضبط_سوبسكريبتيون_مفتاح": "planetary_computer.settings.set_subscription_key",
    "بلانيتاري_كومبوتير_وتيلس_بارس_ادلفس_ورل": "planetary_computer.utils.parse_adlfs_url",
    "بلانيتاري_كومبوتير_وتيلس_بارس_بلوب_ورل": "planetary_computer.utils.parse_blob_url",
    "بلانيتاري_كومبوتير_وتيلس_هل_فرت_نص": "planetary_computer.utils.is_vrt_string",
    "بلانيتاري_كومبوتير_وتيلس_هل_فسبيك_اسيت": "planetary_computer.utils.is_fsspec_asset",
}

PLANETARY_COMPUTER_CONSTS = {
    "بلانيتاري_كومبوتير_ساس_BLOB_ستوراج_دومين": "planetary_computer.sas.BLOB_STORAGE_DOMAIN",
    "بلانيتاري_كومبوتير_سيتينجس_افتراضي_SAS_TOKEN_يندبوينت": "planetary_computer.settings.DEFAULT_SAS_TOKEN_ENDPOINT",
    "بلانيتاري_كومبوتير_سيتينجس_سيتينجس_ENV_FILE": "planetary_computer.settings.SETTINGS_ENV_FILE",
    "بلانيتاري_كومبوتير_سيتينجس_سيتينجس_ENV_بريفيكس": "planetary_computer.settings.SETTINGS_ENV_PREFIX",
}

IMPORT_MODULES = ['planetary_computer', 'planetary_computer.sas', 'planetary_computer.settings', 'planetary_computer.utils']
IMPORT_CHECK = r"(?<![\w.])(?:planetary_computer)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PLANETARY_COMPUTER_HELP = [
    "# planetary_computer - مكتبة planetary_computer للغة APL",
]

_PLANETARY_COMPUTER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _planetary_computer_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PLANETARY_COMPUTER_CONSTS:
        return PLANETARY_COMPUTER_CONSTS[word]
    if word in PLANETARY_COMPUTER_FUNCS:
        return PLANETARY_COMPUTER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PLANETARY_COMPUTER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PLANETARY_COMPUTER_TOKEN.sub(_planetary_computer_replace, text)
