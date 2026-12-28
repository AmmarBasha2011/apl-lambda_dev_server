"""مولّد تلقائياً — مكتبة lambda_dev_server لـ APL.

مكتبة lambda_dev_server للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية lambda_dev_server، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LAMBDA_DEV_SERVER_FUNCS = {
    "مكتبة_سيمبل_سيرفير_سيمبل_سيرفير": "lambda_dev_server.simple_server.SimpleServer",
    "مكتبة_سيمبل_سيرفير_سيمبل_سيرفير_جلب_ريكويست_يفينت": "lambda_dev_server.simple_server.SimpleServer.get_request_event",
    "مكتبة_سيمبل_سيرفير_سيمبل_سيرفير_سيرف_فوريفير": "lambda_dev_server.simple_server.SimpleServer.serve_forever",
    "مكتبة_سيمبل_سيرفير_سيمبل_سيرفير_ماك_سيرفير": "lambda_dev_server.simple_server.SimpleServer.make_server",
    "مكتبة_وسجي_سيمبل_لامبدا_هاندلير": "lambda_dev_server.wsgi.SimpleLambdaHandler",
    "مكتبة_وسجي_سيمبل_لامبدا_هاندلير_هاندل": "lambda_dev_server.wsgi.SimpleLambdaHandler.handle",
    "مكتبة_وسجي_لامبدا_كونتيكست_صف": "lambda_dev_server.wsgi.LambdaContextTuple",
}

LAMBDA_DEV_SERVER_CONSTS = {
    "مكتبة_سيمبل_سيرفير_TYPE_تشيكينج": "lambda_dev_server.simple_server.TYPE_CHECKING",
    "مكتبة_وسجي_TYPE_تشيكينج": "lambda_dev_server.wsgi.TYPE_CHECKING",
}

IMPORT_MODULES = ['lambda_dev_server', 'lambda_dev_server.simple_server', 'lambda_dev_server.wsgi']
IMPORT_CHECK = r"(?<![\w.])(?:lambda_dev_server)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LAMBDA_DEV_SERVER_HELP = [
    "# lambda_dev_server - مكتبة lambda_dev_server للغة APL",
]

_LAMBDA_DEV_SERVER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _lambda_dev_server_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LAMBDA_DEV_SERVER_CONSTS:
        return LAMBDA_DEV_SERVER_CONSTS[word]
    if word in LAMBDA_DEV_SERVER_FUNCS:
        return LAMBDA_DEV_SERVER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LAMBDA_DEV_SERVER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LAMBDA_DEV_SERVER_TOKEN.sub(_lambda_dev_server_replace, text)
