"""مولّد تلقائياً — مكتبة cachier لـ APL.

مكتبة cachier للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cachier، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CACHIER_FUNCS = {
    "كاتشير_إعداد_بارامس": "cachier.config.Params",
    "كاتشير_إعداد_بارامس_هاش_فونك": "cachier.config.Params.hash_func",
    "كاتشير_إعداد_جلب_افتراضي_بارامس": "cachier.config.get_default_params",
    "كاتشير_إعداد_جلب_جلوبال_بارامس": "cachier.config.get_global_params",
    "كاتشير_إعداد_ديسابل_كاتشينج": "cachier.config.disable_caching",
    "كاتشير_إعداد_ذاكرة_مؤقتة_ينتري": "cachier.config.CacheEntry",
    "كاتشير_إعداد_ضبط_افتراضي_بارامس": "cachier.config.set_default_params",
    "كاتشير_إعداد_ضبط_جلوبال_بارامس": "cachier.config.set_global_params",
    "كاتشير_إعداد_كسول_ذاكرة_مؤقتة_دير": "cachier.config.LazyCacheDir",
    "كاتشير_إعداد_ينابل_كاتشينج": "cachier.config.enable_caching",
    "كاتشير_كور_كاتشير": "cachier.core.cachier",
    "كاتشير_كوريس_أساس_ريكالكولاتيون_نيديد": "cachier.cores.base.RecalculationNeeded",
    "كاتشير_كوريس_ريديس_ميسينج_ريديس_كلينت": "cachier.cores.redis.MissingRedisClient",
    "كاتشير_كوريس_س_3_ميسينج_S_3_بوكيت": "cachier.cores.s3.MissingS3Bucket",
    "كاتشير_كوريس_سقل_ذاكرة_مؤقتة_تابل": "cachier.cores.sql.CacheTable",
    "كاتشير_كوريس_مونجو_ميسينج_مونجيتير": "cachier.cores.mongo.MissingMongetter",
    "كاتشير_وتيل_بارس_بايتات": "cachier.util.parse_bytes",
}

CACHIER_CONSTS = {
    "كاتشير_كور_MAX_وركيرس_ENVAR_NAME": "cachier.core.MAX_WORKERS_ENVAR_NAME",
    "كاتشير_كور_افتراضي_MAX_وركيرس": "cachier.core.DEFAULT_MAX_WORKERS",
    "كاتشير_كوريس_ريديس_REDIS_SLEEP_دوراتيون_IN_SEC": "cachier.cores.redis.REDIS_SLEEP_DURATION_IN_SEC",
    "كاتشير_كوريس_ريديس_REDIS_افيلابل": "cachier.cores.redis.REDIS_AVAILABLE",
    "كاتشير_كوريس_س_3_BOTO3_افيلابل": "cachier.cores.s3.BOTO3_AVAILABLE",
    "كاتشير_كوريس_س_3_S3_SLEEP_دوراتيون_IN_SEC": "cachier.cores.s3.S3_SLEEP_DURATION_IN_SEC",
    "كاتشير_كوريس_سقل_سقلالتشيمي_افيلابل": "cachier.cores.sql.SQLALCHEMY_AVAILABLE",
    "كاتشير_كوريس_مونجو_MONGO_SLEEP_دوراتيون_IN_SEC": "cachier.cores.mongo.MONGO_SLEEP_DURATION_IN_SEC",
    "كاتشير_كوريس_مونجو_اسيندينج": "cachier.cores.mongo.ASCENDING",
}

IMPORT_MODULES = ['cachier', 'cachier.config', 'cachier.core', 'cachier.cores.base', 'cachier.cores.mongo', 'cachier.cores.redis', 'cachier.cores.s3', 'cachier.cores.sql', 'cachier.util']
IMPORT_CHECK = r"(?<![\w.])(?:cachier)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CACHIER_HELP = [
    "# cachier - مكتبة cachier للغة APL",
]

_CACHIER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cachier_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CACHIER_CONSTS:
        return CACHIER_CONSTS[word]
    if word in CACHIER_FUNCS:
        return CACHIER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CACHIER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CACHIER_TOKEN.sub(_cachier_replace, text)
