"""مولّد تلقائياً — مكتبة amazon_kclpy لـ APL.

مكتبة amazon_kclpy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية amazon_kclpy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AMAZON_KCLPY_FUNCS = {
    "امازون_كلبي_تشيكبوينت_خطأ_تشيكبوينت_خطأ": "amazon_kclpy.checkpoint_error.CheckpointError",
    "امازون_كلبي_ديسباتش_مالفورميد_اكتيون": "amazon_kclpy.dispatch.MalformedAction",
    "امازون_كلبي_ديسباتش_ميساج_ديكود": "amazon_kclpy.dispatch.message_decode",
    "امازون_كلبي_ف_2_بروسيسور_V_1_إلى_V_2_بروسيسور": "amazon_kclpy.v2.processor.V1toV2Processor",
    "امازون_كلبي_ف_2_بروسيسور_V_1_إلى_V_2_بروسيسور_بروسيس_ريكوردس": "amazon_kclpy.v2.processor.V1toV2Processor.process_records",
    "امازون_كلبي_ف_2_بروسيسور_V_1_إلى_V_2_بروسيسور_شوتدون": "amazon_kclpy.v2.processor.V1toV2Processor.shutdown",
    "امازون_كلبي_ف_2_بروسيسور_V_1_إلى_V_2_بروسيسور_شوتدون_ريكويستيد": "amazon_kclpy.v2.processor.V1toV2Processor.shutdown_requested",
    "امازون_كلبي_ف_2_بروسيسور_V_1_إلى_V_2_بروسيسور_ينيتياليز": "amazon_kclpy.v2.processor.V1toV2Processor.initialize",
    "امازون_كلبي_ف_2_بروسيسور_ريكورد_بروسيسور_أساس": "amazon_kclpy.v2.processor.RecordProcessorBase",
    "امازون_كلبي_ف_2_بروسيسور_ريكورد_بروسيسور_أساس_بروسيس_ريكوردس": "amazon_kclpy.v2.processor.RecordProcessorBase.process_records",
    "امازون_كلبي_ف_2_بروسيسور_ريكورد_بروسيسور_أساس_شوتدون": "amazon_kclpy.v2.processor.RecordProcessorBase.shutdown",
    "امازون_كلبي_ف_2_بروسيسور_ريكورد_بروسيسور_أساس_شوتدون_ريكويستيد": "amazon_kclpy.v2.processor.RecordProcessorBase.shutdown_requested",
    "امازون_كلبي_ف_2_بروسيسور_ريكورد_بروسيسور_أساس_ينيتياليز": "amazon_kclpy.v2.processor.RecordProcessorBase.initialize",
    "امازون_كلبي_ف_3_بروسيسور_V_2_إلى_V_3_بروسيسور": "amazon_kclpy.v3.processor.V2toV3Processor",
    "امازون_كلبي_ف_3_بروسيسور_V_2_إلى_V_3_بروسيسور_بروسيس_ريكوردس": "amazon_kclpy.v3.processor.V2toV3Processor.process_records",
    "امازون_كلبي_ف_3_بروسيسور_V_2_إلى_V_3_بروسيسور_شارد_ينديد": "amazon_kclpy.v3.processor.V2toV3Processor.shard_ended",
    "امازون_كلبي_ف_3_بروسيسور_V_2_إلى_V_3_بروسيسور_شوتدون_ريكويستيد": "amazon_kclpy.v3.processor.V2toV3Processor.shutdown_requested",
    "امازون_كلبي_ف_3_بروسيسور_V_2_إلى_V_3_بروسيسور_ليس_لوست": "amazon_kclpy.v3.processor.V2toV3Processor.lease_lost",
    "امازون_كلبي_ف_3_بروسيسور_V_2_إلى_V_3_بروسيسور_ينيتياليز": "amazon_kclpy.v3.processor.V2toV3Processor.initialize",
    "امازون_كلبي_ف_3_بروسيسور_ريكورد_بروسيسور_أساس": "amazon_kclpy.v3.processor.RecordProcessorBase",
    "امازون_كلبي_ف_3_بروسيسور_ريكورد_بروسيسور_أساس_بروسيس_ريكوردس": "amazon_kclpy.v3.processor.RecordProcessorBase.process_records",
    "امازون_كلبي_ف_3_بروسيسور_ريكورد_بروسيسور_أساس_شارد_ينديد": "amazon_kclpy.v3.processor.RecordProcessorBase.shard_ended",
    "امازون_كلبي_ف_3_بروسيسور_ريكورد_بروسيسور_أساس_شوتدون_ريكويستيد": "amazon_kclpy.v3.processor.RecordProcessorBase.shutdown_requested",
    "امازون_كلبي_ف_3_بروسيسور_ريكورد_بروسيسور_أساس_ليس_لوست": "amazon_kclpy.v3.processor.RecordProcessorBase.lease_lost",
    "امازون_كلبي_ف_3_بروسيسور_ريكورد_بروسيسور_أساس_ينيتياليز": "amazon_kclpy.v3.processor.RecordProcessorBase.initialize",
    "امازون_كلبي_كل_KCL_بروسيس": "amazon_kclpy.kcl.KCLProcess",
    "امازون_كلبي_كل_KCL_بروسيس_شغّل": "amazon_kclpy.kcl.KCLProcess.run",
    "امازون_كلبي_كل_تشيكبوينتير": "amazon_kclpy.kcl.Checkpointer",
    "امازون_كلبي_كل_تشيكبوينتير_تشيكبوينت": "amazon_kclpy.kcl.Checkpointer.checkpoint",
    "امازون_كلبي_كل_ريكورد_بروسيسور_أساس": "amazon_kclpy.kcl.RecordProcessorBase",
    "امازون_كلبي_كل_ريكورد_بروسيسور_أساس_بروسيس_ريكوردس": "amazon_kclpy.kcl.RecordProcessorBase.process_records",
    "امازون_كلبي_كل_ريكورد_بروسيسور_أساس_شوتدون": "amazon_kclpy.kcl.RecordProcessorBase.shutdown",
    "امازون_كلبي_كل_ريكورد_بروسيسور_أساس_شوتدون_ريكويستيد": "amazon_kclpy.kcl.RecordProcessorBase.shutdown_requested",
    "امازون_كلبي_كل_ريكورد_بروسيسور_أساس_ينيتياليز": "amazon_kclpy.kcl.RecordProcessorBase.initialize",
    "امازون_كلبي_ميساجيس_بروسيس_ريكوردس_ينبوت": "amazon_kclpy.messages.ProcessRecordsInput",
    "امازون_كلبي_ميساجيس_بروسيس_ريكوردس_ينبوت_ديسباتش": "amazon_kclpy.messages.ProcessRecordsInput.dispatch",
    "امازون_كلبي_ميساجيس_تشيكبوينت_ينبوت": "amazon_kclpy.messages.CheckpointInput",
    "امازون_كلبي_ميساجيس_ريكورد": "amazon_kclpy.messages.Record",
    "امازون_كلبي_ميساجيس_ريكورد_جلب": "amazon_kclpy.messages.Record.get",
    "امازون_كلبي_ميساجيس_شارد_ينديد_ينبوت": "amazon_kclpy.messages.ShardEndedInput",
    "امازون_كلبي_ميساجيس_شارد_ينديد_ينبوت_ديسباتش": "amazon_kclpy.messages.ShardEndedInput.dispatch",
    "امازون_كلبي_ميساجيس_شوتدون_ريكويستيد_ينبوت": "amazon_kclpy.messages.ShutdownRequestedInput",
    "امازون_كلبي_ميساجيس_شوتدون_ريكويستيد_ينبوت_ديسباتش": "amazon_kclpy.messages.ShutdownRequestedInput.dispatch",
    "امازون_كلبي_ميساجيس_شوتدون_ينبوت": "amazon_kclpy.messages.ShutdownInput",
    "امازون_كلبي_ميساجيس_شوتدون_ينبوت_تيرمينات": "amazon_kclpy.messages.ShutdownInput.terminate",
    "امازون_كلبي_ميساجيس_شوتدون_ينبوت_زومبي": "amazon_kclpy.messages.ShutdownInput.zombie",
    "امازون_كلبي_ميساجيس_ليس_لوست_تشيكبوينتير": "amazon_kclpy.messages.LeaseLostCheckpointer",
    "امازون_كلبي_ميساجيس_ليس_لوست_تشيكبوينتير_تشيكبوينت": "amazon_kclpy.messages.LeaseLostCheckpointer.checkpoint",
    "امازون_كلبي_ميساجيس_ليس_لوست_ينبوت": "amazon_kclpy.messages.LeaseLostInput",
    "امازون_كلبي_ميساجيس_ليس_لوست_ينبوت_ديسباتش": "amazon_kclpy.messages.LeaseLostInput.dispatch",
    "امازون_كلبي_ميساجيس_ميساج_ديسباتشير": "amazon_kclpy.messages.MessageDispatcher",
    "امازون_كلبي_ميساجيس_ميساج_ديسباتشير_اكتيون": "amazon_kclpy.messages.MessageDispatcher.action",
    "امازون_كلبي_ميساجيس_ميساج_ديسباتشير_ديسباتش": "amazon_kclpy.messages.MessageDispatcher.dispatch",
    "امازون_كلبي_ميساجيس_ينيتياليز_ينبوت": "amazon_kclpy.messages.InitializeInput",
    "امازون_كلبي_ميساجيس_ينيتياليز_ينبوت_ديسباتش": "amazon_kclpy.messages.InitializeInput.dispatch",
}

AMAZON_KCLPY_CONSTS = {
}

IMPORT_MODULES = ['amazon_kclpy', 'amazon_kclpy.checkpoint_error', 'amazon_kclpy.dispatch', 'amazon_kclpy.kcl', 'amazon_kclpy.messages', 'amazon_kclpy.v2.processor', 'amazon_kclpy.v3.processor']
IMPORT_CHECK = r"(?<![\w.])(?:amazon_kclpy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AMAZON_KCLPY_HELP = [
    "# amazon_kclpy - مكتبة amazon_kclpy للغة APL",
]

_AMAZON_KCLPY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _amazon_kclpy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AMAZON_KCLPY_CONSTS:
        return AMAZON_KCLPY_CONSTS[word]
    if word in AMAZON_KCLPY_FUNCS:
        return AMAZON_KCLPY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AMAZON_KCLPY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AMAZON_KCLPY_TOKEN.sub(_amazon_kclpy_replace, text)
