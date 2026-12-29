Last updated: 2026-12-07

# مكتبة cachier للغة APL

مكتبة cachier للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `cachier`.

## التثبيت

```
عمار مكتبة تحميل cachier
```

أو من داخل مشروعك:

```apl
استورد cachier
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `cachier`، فلازم تكون متسطبة:

```
pip install cachier
```

## الكلمات اللي بتضيفها

**26 عنصراً عربياً** (الدوال: 17، الثوابت: 9).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كاتشير_إعداد_بارامس` | `cachier.config.Params` | دالة |
| `كاتشير_إعداد_بارامس_هاش_فونك` | `cachier.config.Params.hash_func` | دالة |
| `كاتشير_إعداد_جلب_افتراضي_بارامس` | `cachier.config.get_default_params` | دالة |
| `كاتشير_إعداد_جلب_جلوبال_بارامس` | `cachier.config.get_global_params` | دالة |
| `كاتشير_إعداد_ديسابل_كاتشينج` | `cachier.config.disable_caching` | دالة |
| `كاتشير_إعداد_ذاكرة_مؤقتة_ينتري` | `cachier.config.CacheEntry` | دالة |
| `كاتشير_إعداد_ضبط_افتراضي_بارامس` | `cachier.config.set_default_params` | دالة |
| `كاتشير_إعداد_ضبط_جلوبال_بارامس` | `cachier.config.set_global_params` | دالة |
| `كاتشير_إعداد_كسول_ذاكرة_مؤقتة_دير` | `cachier.config.LazyCacheDir` | دالة |
| `كاتشير_إعداد_ينابل_كاتشينج` | `cachier.config.enable_caching` | دالة |
| `كاتشير_كور_كاتشير` | `cachier.core.cachier` | دالة |
| `كاتشير_كوريس_أساس_ريكالكولاتيون_نيديد` | `cachier.cores.base.RecalculationNeeded` | دالة |
| `كاتشير_كوريس_ريديس_ميسينج_ريديس_كلينت` | `cachier.cores.redis.MissingRedisClient` | دالة |
| `كاتشير_كوريس_س_3_ميسينج_S_3_بوكيت` | `cachier.cores.s3.MissingS3Bucket` | دالة |
| `كاتشير_كوريس_سقل_ذاكرة_مؤقتة_تابل` | `cachier.cores.sql.CacheTable` | دالة |
| `كاتشير_كوريس_مونجو_ميسينج_مونجيتير` | `cachier.cores.mongo.MissingMongetter` | دالة |
| `كاتشير_وتيل_بارس_بايتات` | `cachier.util.parse_bytes` | دالة |
| `كاتشير_كور_MAX_وركيرس_ENVAR_NAME` | `cachier.core.MAX_WORKERS_ENVAR_NAME` | ثابت |
| `كاتشير_كور_افتراضي_MAX_وركيرس` | `cachier.core.DEFAULT_MAX_WORKERS` | ثابت |
| `كاتشير_كوريس_ريديس_REDIS_SLEEP_دوراتيون_IN_SEC` | `cachier.cores.redis.REDIS_SLEEP_DURATION_IN_SEC` | ثابت |
| `كاتشير_كوريس_ريديس_REDIS_افيلابل` | `cachier.cores.redis.REDIS_AVAILABLE` | ثابت |
| `كاتشير_كوريس_س_3_BOTO3_افيلابل` | `cachier.cores.s3.BOTO3_AVAILABLE` | ثابت |
| `كاتشير_كوريس_س_3_S3_SLEEP_دوراتيون_IN_SEC` | `cachier.cores.s3.S3_SLEEP_DURATION_IN_SEC` | ثابت |
| `كاتشير_كوريس_سقل_سقلالتشيمي_افيلابل` | `cachier.cores.sql.SQLALCHEMY_AVAILABLE` | ثابت |
| `كاتشير_كوريس_مونجو_MONGO_SLEEP_دوراتيون_IN_SEC` | `cachier.cores.mongo.MONGO_SLEEP_DURATION_IN_SEC` | ثابت |
| `كاتشير_كوريس_مونجو_اسيندينج` | `cachier.cores.mongo.ASCENDING` | ثابت |
