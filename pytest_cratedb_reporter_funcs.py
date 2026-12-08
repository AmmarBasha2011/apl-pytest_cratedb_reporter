"""مولّد تلقائياً — مكتبة pytest_cratedb_reporter لـ APL.

مكتبة pytest_cratedb_reporter للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pytest_cratedb_reporter، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTEST_CRATEDB_REPORTER_FUNCS = {
    "بيتيست_كراتيدب_ريبورتير_بلوجين_بيتيست_ادوبتيون": "pytest_cratedb_reporter.plugin.pytest_addoption",
    "بيتيست_كراتيدب_ريبورتير_بلوجين_بيتيست_رونتيست_ماكيريبورت": "pytest_cratedb_reporter.plugin.pytest_runtest_makereport",
    "بيتيست_كراتيدب_ريبورتير_بلوجين_بيتيست_كونفيجور": "pytest_cratedb_reporter.plugin.pytest_configure",
    "بيتيست_كراتيدب_ريبورتير_بلوجين_بيتيست_ونكونفيجور": "pytest_cratedb_reporter.plugin.pytest_unconfigure",
    "بيتيست_كراتيدب_ريبورتير_بلوجين_تيست_نتيجة": "pytest_cratedb_reporter.plugin.TestResult",
    "بيتيست_كراتيدب_ريبورتير_بلوجين_جلب_مفتاح_يد": "pytest_cratedb_reporter.plugin.get_key_id",
}

PYTEST_CRATEDB_REPORTER_CONSTS = {
}

IMPORT_MODULES = ['pytest_cratedb_reporter', 'pytest_cratedb_reporter.plugin']
IMPORT_CHECK = r"(?<![\w.])(?:pytest_cratedb_reporter)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTEST_CRATEDB_REPORTER_HELP = [
    "# pytest_cratedb_reporter - مكتبة pytest_cratedb_reporter للغة APL",
]

_PYTEST_CRATEDB_REPORTER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytest_cratedb_reporter_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTEST_CRATEDB_REPORTER_CONSTS:
        return PYTEST_CRATEDB_REPORTER_CONSTS[word]
    if word in PYTEST_CRATEDB_REPORTER_FUNCS:
        return PYTEST_CRATEDB_REPORTER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTEST_CRATEDB_REPORTER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTEST_CRATEDB_REPORTER_TOKEN.sub(_pytest_cratedb_reporter_replace, text)
