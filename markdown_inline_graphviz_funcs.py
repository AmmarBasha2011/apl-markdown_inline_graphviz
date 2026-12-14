"""مولّد تلقائياً — مكتبة markdown_inline_graphviz لـ APL.

مكتبة markdown_inline_graphviz للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية markdown_inline_graphviz، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MARKDOWN_INLINE_GRAPHVIZ_FUNCS = {
    "ماركدون_ينلين_جرافيز_ماك_يكستينسيون": "markdown_inline_graphviz.makeExtension",
    "ماركدون_ينلين_جرافيز_ينلين_جرافيز_بريبروسيسور": "markdown_inline_graphviz.InlineGraphvizPreprocessor",
    "ماركدون_ينلين_جرافيز_ينلين_جرافيز_بريبروسيسور_شغّل": "markdown_inline_graphviz.InlineGraphvizPreprocessor.run",
    "ماركدون_ينلين_جرافيز_ينلين_جرافيز_يكستينسيون": "markdown_inline_graphviz.InlineGraphvizExtension",
    "ماركدون_ينلين_جرافيز_ينلين_جرافيز_يكستينسيون_مدّد_ماركدون": "markdown_inline_graphviz.InlineGraphvizExtension.extendMarkdown",
}

MARKDOWN_INLINE_GRAPHVIZ_CONSTS = {
}

IMPORT_MODULES = ['markdown_inline_graphviz']
IMPORT_CHECK = r"(?<![\w.])(?:markdown_inline_graphviz)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MARKDOWN_INLINE_GRAPHVIZ_HELP = [
    "# markdown_inline_graphviz - مكتبة markdown_inline_graphviz للغة APL",
]

_MARKDOWN_INLINE_GRAPHVIZ_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _markdown_inline_graphviz_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MARKDOWN_INLINE_GRAPHVIZ_CONSTS:
        return MARKDOWN_INLINE_GRAPHVIZ_CONSTS[word]
    if word in MARKDOWN_INLINE_GRAPHVIZ_FUNCS:
        return MARKDOWN_INLINE_GRAPHVIZ_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MARKDOWN_INLINE_GRAPHVIZ_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MARKDOWN_INLINE_GRAPHVIZ_TOKEN.sub(_markdown_inline_graphviz_replace, text)
