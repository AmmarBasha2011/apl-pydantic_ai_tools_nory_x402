"""مولّد تلقائياً — مكتبة pydantic_ai_tools_nory_x402 لـ APL.

مكتبة pydantic_ai_tools_nory_x402 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pydantic_ai_tools_nory_x402، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYDANTIC_AI_TOOLS_NORY_X402_FUNCS = {
    "بيدانتيك_ي_تولس_نوري_كس_402_تولس_بيمينت_ريكويريمينتس": "pydantic_ai_tools_nory_x402.tools.PaymentRequirements",
    "بيدانتيك_ي_تولس_نوري_كس_402_تولس_ترانساكتيون_ستاتوس": "pydantic_ai_tools_nory_x402.tools.TransactionStatus",
    "بيدانتيك_ي_تولس_نوري_كس_402_تولس_سيتليمينت_نتيجة": "pydantic_ai_tools_nory_x402.tools.SettlementResult",
    "بيدانتيك_ي_تولس_نوري_كس_402_تولس_فيريفيكاتيون_نتيجة": "pydantic_ai_tools_nory_x402.tools.VerificationResult",
    "بيدانتيك_ي_تولس_نوري_كس_402_تولس_نوري_جلب_بيمينت_ريكويريمينتس_تول": "pydantic_ai_tools_nory_x402.tools.NoryGetPaymentRequirementsTool",
    "بيدانتيك_ي_تولس_نوري_كس_402_تولس_نوري_جلب_بيمينت_ريكويريمينتس_تول_2": "pydantic_ai_tools_nory_x402.tools.nory_get_payment_requirements_tool",
    "بيدانتيك_ي_تولس_نوري_كس_402_تولس_نوري_سيتل_بيمينت_تول": "pydantic_ai_tools_nory_x402.tools.NorySettlePaymentTool",
    "بيدانتيك_ي_تولس_نوري_كس_402_تولس_نوري_سيتل_بيمينت_تول_2": "pydantic_ai_tools_nory_x402.tools.nory_settle_payment_tool",
    "بيدانتيك_ي_تولس_نوري_كس_402_تولس_نوري_فيريفي_بيمينت_تول": "pydantic_ai_tools_nory_x402.tools.NoryVerifyPaymentTool",
    "بيدانتيك_ي_تولس_نوري_كس_402_تولس_نوري_فيريفي_بيمينت_تول_2": "pydantic_ai_tools_nory_x402.tools.nory_verify_payment_tool",
    "بيدانتيك_ي_تولس_نوري_كس_402_تولس_نوري_كس_402_تولس": "pydantic_ai_tools_nory_x402.tools.nory_x402_tools",
    "بيدانتيك_ي_تولس_نوري_كس_402_تولس_نوري_لوكوب_ترانساكتيون_تول": "pydantic_ai_tools_nory_x402.tools.NoryLookupTransactionTool",
    "بيدانتيك_ي_تولس_نوري_كس_402_تولس_نوري_لوكوب_ترانساكتيون_تول_2": "pydantic_ai_tools_nory_x402.tools.nory_lookup_transaction_tool",
    "بيدانتيك_ي_تولس_نوري_كس_402_تولس_نوري_هيلث_تشيك_تول": "pydantic_ai_tools_nory_x402.tools.NoryHealthCheckTool",
    "بيدانتيك_ي_تولس_نوري_كس_402_تولس_نوري_هيلث_تشيك_تول_2": "pydantic_ai_tools_nory_x402.tools.nory_health_check_tool",
    "بيدانتيك_ي_تولس_نوري_كس_402_تولس_هيلث_ستاتوس": "pydantic_ai_tools_nory_x402.tools.HealthStatus",
}

PYDANTIC_AI_TOOLS_NORY_X402_CONSTS = {
    "بيدانتيك_ي_تولس_نوري_كس_402_تولس_NORY_API_BASE": "pydantic_ai_tools_nory_x402.tools.NORY_API_BASE",
}

IMPORT_MODULES = ['pydantic_ai_tools_nory_x402', 'pydantic_ai_tools_nory_x402.tools']
IMPORT_CHECK = r"(?<![\w.])(?:pydantic_ai_tools_nory_x402)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYDANTIC_AI_TOOLS_NORY_X402_HELP = [
    "# pydantic_ai_tools_nory_x402 - مكتبة pydantic_ai_tools_nory_x402 للغة APL",
]

_PYDANTIC_AI_TOOLS_NORY_X402_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pydantic_ai_tools_nory_x402_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYDANTIC_AI_TOOLS_NORY_X402_CONSTS:
        return PYDANTIC_AI_TOOLS_NORY_X402_CONSTS[word]
    if word in PYDANTIC_AI_TOOLS_NORY_X402_FUNCS:
        return PYDANTIC_AI_TOOLS_NORY_X402_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYDANTIC_AI_TOOLS_NORY_X402_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYDANTIC_AI_TOOLS_NORY_X402_TOKEN.sub(_pydantic_ai_tools_nory_x402_replace, text)
