"""مولّد تلقائياً — مكتبة kcl_rs لـ APL.

مكتبة kcl_rs للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية kcl_rs، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

KCL_RS_FUNCS = {
    "كل_رس_بروسيس_ريكوردس_ينبوت": "kcl_rs.ProcessRecordsInput",
    "كل_رس_بروسيسور_ريكورد_بروسيسور_أساس": "kcl_rs.processor.RecordProcessorBase",
    "كل_رس_بروسيسور_ريكورد_بروسيسور_أساس_بروسيس_ريكوردس": "kcl_rs.processor.RecordProcessorBase.process_records",
    "كل_رس_بروسيسور_ريكورد_بروسيسور_أساس_شارد_ينديد": "kcl_rs.processor.RecordProcessorBase.shard_ended",
    "كل_رس_بروسيسور_ريكورد_بروسيسور_أساس_شوتدون_ريكويستيد": "kcl_rs.processor.RecordProcessorBase.shutdown_requested",
    "كل_رس_بروسيسور_ريكورد_بروسيسور_أساس_ليس_لوست": "kcl_rs.processor.RecordProcessorBase.lease_lost",
    "كل_رس_بروسيسور_ريكورد_بروسيسور_أساس_ينيتياليز": "kcl_rs.processor.RecordProcessorBase.initialize",
    "كل_رس_بريباريد_تشيكبوينتير": "kcl_rs.PreparedCheckpointer",
    "كل_رس_بريباريد_تشيكبوينتير_تشيكبوينت": "kcl_rs.PreparedCheckpointer.checkpoint",
    "كل_رس_تشيكبوينت_خطأ": "kcl_rs.CheckpointError",
    "كل_رس_تشيكبوينتير": "kcl_rs.Checkpointer",
    "كل_رس_تشيكبوينتير_بريبار_تشيكبوينت": "kcl_rs.Checkpointer.prepare_checkpoint",
    "كل_رس_تشيكبوينتير_تشيكبوينت": "kcl_rs.Checkpointer.checkpoint",
    "كل_رس_ريكورد": "kcl_rs.Record",
    "كل_رس_ستشيدولير": "kcl_rs.Scheduler",
    "كل_رس_ستشيدولير_بدء": "kcl_rs.Scheduler.start",
    "كل_رس_ستشيدولير_شغّل": "kcl_rs.Scheduler.run",
    "كل_رس_ستشيدولير_شوتدون": "kcl_rs.Scheduler.shutdown",
    "كل_رس_شارد_ينديد_ينبوت": "kcl_rs.ShardEndedInput",
    "كل_رس_شوتدون_ريكويستيد_ينبوت": "kcl_rs.ShutdownRequestedInput",
    "كل_رس_ليس_لوست_ينبوت": "kcl_rs.LeaseLostInput",
    "كل_رس_ينيتياليز_ينبوت": "kcl_rs.InitializeInput",
}

KCL_RS_CONSTS = {
    "كل_رس_بروسيسور_TYPE_تشيكينج": "kcl_rs.processor.TYPE_CHECKING",
}

IMPORT_MODULES = ['kcl_rs', 'kcl_rs.processor']
IMPORT_CHECK = r"(?<![\w.])(?:kcl_rs)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

KCL_RS_HELP = [
    "# kcl_rs - مكتبة kcl_rs للغة APL",
]

_KCL_RS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _kcl_rs_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in KCL_RS_CONSTS:
        return KCL_RS_CONSTS[word]
    if word in KCL_RS_FUNCS:
        return KCL_RS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def KCL_RS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _KCL_RS_TOKEN.sub(_kcl_rs_replace, text)
