"""مولّد تلقائياً — مكتبة drf_jwt لـ APL.

مكتبة rest_framework_jwt للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية rest_framework_jwt، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DRF_JWT_FUNCS = {
    "ريست_فراميورك_جوت_بلاكليست_ابس_بلاكليستيد_توكين_إعداد": "rest_framework_jwt.blacklist.apps.BlacklistedTokenConfig",
    "ريست_فراميورك_جوت_بلاكليست_ابس_بلاكليستيد_توكين_إعداد_ريدي": "rest_framework_jwt.blacklist.apps.BlacklistedTokenConfig.ready",
    "ريست_فراميورك_جوت_بلاكليست_ميجراتيونس_0002_أضف_توكين_يد_أضف_توكين_يد_قيم": "rest_framework_jwt.blacklist.migrations.0002_add_token_id.add_token_id_values",
    "ريست_فراميورك_جوت_بلاكليست_ميجراتيونس_0002_أضف_توكين_يد_ميجراتيون": "rest_framework_jwt.blacklist.migrations.0002_add_token_id.Migration",
    "ريست_فراميورك_جوت_بيرميسيونس_هل_سوبير_وسير": "rest_framework_jwt.permissions.IsSuperUser",
    "ريست_فراميورك_جوت_بيرميسيونس_هل_سوبير_وسير_يملك_بيرميسيون": "rest_framework_jwt.permissions.IsSuperUser.has_permission",
}

DRF_JWT_CONSTS = {
    "ريست_فراميورك_جوت_فيرسيون": "rest_framework_jwt.VERSION",
}

IMPORT_MODULES = ['rest_framework_jwt', 'rest_framework_jwt.blacklist.apps', 'rest_framework_jwt.blacklist.migrations.0002_add_token_id', 'rest_framework_jwt.permissions']
IMPORT_CHECK = r"(?<![\w.])(?:rest_framework_jwt)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DRF_JWT_HELP = [
    "# drf_jwt - مكتبة rest_framework_jwt للغة APL",
]

_DRF_JWT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _drf_jwt_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DRF_JWT_CONSTS:
        return DRF_JWT_CONSTS[word]
    if word in DRF_JWT_FUNCS:
        return DRF_JWT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DRF_JWT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DRF_JWT_TOKEN.sub(_drf_jwt_replace, text)
