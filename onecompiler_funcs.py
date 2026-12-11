"""مولّد تلقائياً — مكتبة onecompiler لـ APL.

مكتبة onecompiler للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية onecompiler، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ONECOMPILER_FUNCS = {
    "ونيكومبيلير_أساس_موديلس_أساس_كومبيلير_أساس_كومبيلير": "onecompiler.base_models.base_compiler.BaseCompiler",
    "ونيكومبيلير_ابي_اسينك_كومبيلير_إلى_لانج": "onecompiler.api.async_compiler.ToLang",
    "ونيكومبيلير_ابي_اسينك_كومبيلير_اسينك_كومبيلير": "onecompiler.api.async_compiler.AsyncCompiler",
    "ونيكومبيلير_ابي_اسينك_كومبيلير_اسينك_كومبيلير_كومبيلير": "onecompiler.api.async_compiler.AsyncCompiler.compiler",
    "ونيكومبيلير_ابي_كومبيلير_إلى_لانج": "onecompiler.api.compiler.ToLang",
    "ونيكومبيلير_ابي_كومبيلير_كومبيلير": "onecompiler.api.compiler.Compiler",
    "ونيكومبيلير_ابي_كومبيلير_كومبيلير_كومبيلير": "onecompiler.api.compiler.Compiler.compiler",
    "ونيكومبيلير_بيدانتيك_موديلس_ريسبونس_بروبيرتيس": "onecompiler.pydantic_models.response.Properties",
    "ونيكومبيلير_بيدانتيك_موديلس_ريسبونس_جوب": "onecompiler.pydantic_models.response.Job",
    "ونيكومبيلير_بيدانتيك_موديلس_ريسبونس_جوب_موديل_بوست_ينيت": "onecompiler.pydantic_models.response.Job.model_post_init",
    "ونيكومبيلير_بيدانتيك_موديلس_ريسبونس_ريسبونس": "onecompiler.pydantic_models.response.Response",
    "ونيكومبيلير_بيدانتيك_موديلس_ريسبونس_ملف": "onecompiler.pydantic_models.response.File",
    "ونيكومبيلير_بيدانتيك_موديلس_لانج_بروبيرتيس": "onecompiler.pydantic_models.lang.Properties",
    "ونيكومبيلير_بيدانتيك_موديلس_لانج_لانج": "onecompiler.pydantic_models.lang.Lang",
    "ونيكومبيلير_بيدانتيك_موديلس_لانج_ملف": "onecompiler.pydantic_models.lang.File",
}

ONECOMPILER_CONSTS = {
}

IMPORT_MODULES = ['onecompiler', 'onecompiler.api.async_compiler', 'onecompiler.api.compiler', 'onecompiler.base_errors.LangNotFound', 'onecompiler.base_models.base_compiler', 'onecompiler.pydantic_models.lang', 'onecompiler.pydantic_models.response']
IMPORT_CHECK = r"(?<![\w.])(?:onecompiler)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ONECOMPILER_HELP = [
    "# onecompiler - مكتبة onecompiler للغة APL",
]

_ONECOMPILER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _onecompiler_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ONECOMPILER_CONSTS:
        return ONECOMPILER_CONSTS[word]
    if word in ONECOMPILER_FUNCS:
        return ONECOMPILER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ONECOMPILER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ONECOMPILER_TOKEN.sub(_onecompiler_replace, text)
