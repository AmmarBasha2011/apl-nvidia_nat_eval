"""مولّد تلقائياً — مكتبة nvidia_nat_eval لـ APL.

مكتبة nat للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية nat، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NVIDIA_NAT_EVAL_FUNCS = {
    "نات_اتوف_أعلام_أعلام": "nat.atof.flags.Flags",
    "نات_اتوف_ستشيماس_ريجيستير_ستشيما": "nat.atof.schemas.register_schema",
    "نات_اتوف_ستشيماس_لوكوب_ستشيما": "nat.atof.schemas.lookup_schema",
    "نات_اتوف_سكريبتس_اتوف_إلى_اتيف_كونفيرتير_بيانات_ستشيما_فيولاتيون_خطأ": "nat.atof.scripts.atof_to_atif_converter.DataSchemaViolationError",
    "نات_اتوف_سكريبتس_اتوف_إلى_اتيف_كونفيرتير_شاب_ميسماتش_خطأ": "nat.atof.scripts.atof_to_atif_converter.ShapeMismatchError",
    "نات_اتوف_سكريبتس_اتوف_إلى_اتيف_كونفيرتير_كونفيرت": "nat.atof.scripts.atof_to_atif_converter.convert",
    "نات_اتوف_سكريبتس_اتوف_إلى_اتيف_كونفيرتير_كونفيرت_ملف": "nat.atof.scripts.atof_to_atif_converter.convert_file",
    "نات_اتوف_يفينتس_سكوب_يفينت": "nat.atof.events.ScopeEvent",
    "نات_اتوف_يفينتس_مارك_يفينت": "nat.atof.events.MarkEvent",
    "نات_اتوف_يكستراكتورس_افتح_ي_تشات_كومبليتيونس_لم_يكستراكتور": "nat.atof.extractors.OpenAiChatCompletionsLlmExtractor",
    "نات_اتوف_يكستراكتورس_تول_بيلود_يكستراكتور": "nat.atof.extractors.ToolPayloadExtractor",
    "نات_اتوف_يكستراكتورس_تول_بيلود_يكستراكتور_يكستراكت_تول_نتيجة": "nat.atof.extractors.ToolPayloadExtractor.extract_tool_result",
    "نات_اتوف_يكستراكتورس_جينيريك_تول_نتيجة_يكستراكتور": "nat.atof.extractors.GenericToolResultExtractor",
    "نات_اتوف_يكستراكتورس_جينيريك_تول_نتيجة_يكستراكتور_يكستراكت_تول_نتيجة": "nat.atof.extractors.GenericToolResultExtractor.extract_tool_result",
    "نات_اتوف_يكستراكتورس_ريجيستير_انثروبيك_ميساجيس_ف_1": "nat.atof.extractors.register_anthropic_messages_v1",
    "نات_اتوف_يكستراكتورس_ريجيستير_تول_يكستراكتور": "nat.atof.extractors.register_tool_extractor",
    "نات_اتوف_يكستراكتورس_ريجيستير_جيميني_جينيرات_كونتينت_ف_1": "nat.atof.extractors.register_gemini_generate_content_v1",
    "نات_اتوف_يكستراكتورس_ريجيستير_لم_يكستراكتور": "nat.atof.extractors.register_llm_extractor",
    "نات_اتوف_يكستراكتورس_ريجيستير_مارك_يكستراكتور": "nat.atof.extractors.register_mark_extractor",
    "نات_اتوف_يكستراكتورس_ريسولف_تول_يكستراكتور": "nat.atof.extractors.resolve_tool_extractor",
    "نات_اتوف_يكستراكتورس_ريسولف_لم_يكستراكتور": "nat.atof.extractors.resolve_llm_extractor",
    "نات_اتوف_يكستراكتورس_ريسولف_مارك_يكستراكتور": "nat.atof.extractors.resolve_mark_extractor",
    "نات_اتوف_يكستراكتورس_ستشيما_طبّق": "nat.atof.extractors.SchemaMap",
    "نات_اتوف_يكستراكتورس_ستشيما_طبّق_لم_يكستراكتور": "nat.atof.extractors.SchemaMapLlmExtractor",
    "نات_اتوف_يكستراكتورس_ستشيما_طبّق_لم_يكستراكتور_يكستراكت_اوتبوت_نص": "nat.atof.extractors.SchemaMapLlmExtractor.extract_output_text",
    "نات_اتوف_يكستراكتورس_ستشيما_طبّق_لم_يكستراكتور_يكستراكت_تول_كالس": "nat.atof.extractors.SchemaMapLlmExtractor.extract_tool_calls",
    "نات_اتوف_يكستراكتورس_ستشيما_طبّق_لم_يكستراكتور_يكستراكت_ينبوت_ميساجيس": "nat.atof.extractors.SchemaMapLlmExtractor.extract_input_messages",
    "نات_اتوف_يكستراكتورس_لم_بيلود_يكستراكتور": "nat.atof.extractors.LlmPayloadExtractor",
    "نات_اتوف_يكستراكتورس_لم_بيلود_يكستراكتور_يكستراكت_اوتبوت_نص": "nat.atof.extractors.LlmPayloadExtractor.extract_output_text",
    "نات_اتوف_يكستراكتورس_لم_بيلود_يكستراكتور_يكستراكت_تول_كالس": "nat.atof.extractors.LlmPayloadExtractor.extract_tool_calls",
    "نات_اتوف_يكستراكتورس_لم_بيلود_يكستراكتور_يكستراكت_ينبوت_ميساجيس": "nat.atof.extractors.LlmPayloadExtractor.extract_input_messages",
    "نات_اتوف_يكستراكتورس_مارك_بيلود_يكستراكتور": "nat.atof.extractors.MarkPayloadExtractor",
    "نات_اتوف_يكستراكتورس_مارك_بيلود_يكستراكتور_يكستراكت_رول_اند_كونتينت": "nat.atof.extractors.MarkPayloadExtractor.extract_role_and_content",
    "نات_اتوف_يكستراكتورس_نات_رول_مارك_يكستراكتور": "nat.atof.extractors.NatRoleMarkExtractor",
    "نات_اتوف_يكستراكتورس_نات_رول_مارك_يكستراكتور_يكستراكت_رول_اند_كونتينت": "nat.atof.extractors.NatRoleMarkExtractor.extract_role_and_content",
    "نات_اتوف_يو_اقرأ_جسونل": "nat.atof.io.read_jsonl",
    "نات_اتوف_يو_اكتب_جسونل": "nat.atof.io.write_jsonl",
    "نات_اتيف_اتيف_ستيب_يكسترا_اتيف_انسيستري": "nat.atif.atif_step_extra.AtifAncestry",
    "نات_اتيف_اتيف_ستيب_يكسترا_اتيف_تول_استدعاء_يكسترا": "nat.atif.atif_step_extra.AtifToolCallExtra",
    "نات_اتيف_اتيف_ستيب_يكسترا_اتيف_ستيب_يكسترا": "nat.atif.atif_step_extra.AtifStepExtra",
    "نات_اتيف_اتيف_ستيب_يكسترا_اتيف_ينفوكاتيون_معلومات": "nat.atif.atif_step_extra.AtifInvocationInfo",
    "نات_اتيف_اتيف_ستيب_يكسترا_اتيف_ينفوكاتيون_معلومات_فاليدات_تيميستامب_بيرينج": "nat.atif.atif_step_extra.AtifInvocationInfo.validate_timestamp_pairing",
    "نات_اتيف_اجينت_اجينت": "nat.atif.agent.Agent",
    "نات_اتيف_تراجيكتوري_تراجيكتوري": "nat.atif.trajectory.Trajectory",
    "نات_اتيف_تراجيكتوري_تراجيكتوري_إلى_جسون_قاموس": "nat.atif.trajectory.Trajectory.to_json_dict",
    "نات_اتيف_تراجيكتوري_تراجيكتوري_فاليدات_تول_استدعاء_ريفيرينسيس": "nat.atif.trajectory.Trajectory.validate_tool_call_references",
    "نات_اتيف_تراجيكتوري_تراجيكتوري_فاليدات_ستيب_يدس": "nat.atif.trajectory.Trajectory.validate_step_ids",
    "نات_اتيف_تراجيكتوري_تراجيكتوري_فاليدات_سوباجينت_تراجيكتوري_يدس": "nat.atif.trajectory.Trajectory.validate_subagent_trajectory_ids",
    "نات_اتيف_تراجيكتوري_تراجيكتوري_يملك_مولتيمودال_كونتينت": "nat.atif.trajectory.Trajectory.has_multimodal_content",
    "نات_اتيف_تول_استدعاء_تول_استدعاء": "nat.atif.tool_call.ToolCall",
    "نات_اتيف_ستيب_ستيب": "nat.atif.step.Step",
    "نات_اتيف_ستيب_ستيب_فاليدات_اجينت_فقط_فيلدس": "nat.atif.step.Step.validate_agent_only_fields",
    "نات_اتيف_ستيب_ستيب_فاليدات_تيميستامب": "nat.atif.step.Step.validate_timestamp",
    "نات_اتيف_سكريبتس_جينيرات_اتيف_تراجيكتوري_شغّل_اند_كابتور_اتيف": "nat.atif.scripts.generate_atif_trajectory.run_and_capture_atif",
    "نات_اتيف_سكريبتس_جينيرات_اتيف_تراجيكتوري_مين": "nat.atif.scripts.generate_atif_trajectory.main",
    "نات_اتيف_سوباجينت_تراجيكتوري_ريف_سوباجينت_تراجيكتوري_ريف": "nat.atif.subagent_trajectory_ref.SubagentTrajectoryRef",
    "نات_اتيف_فينال_ميتريكس_فينال_ميتريكس": "nat.atif.final_metrics.FinalMetrics",
    "نات_اتيف_كونتينت_كونتينت_جزء": "nat.atif.content.ContentPart",
    "نات_اتيف_كونتينت_كونتينت_جزء_فاليدات_كونتينت_نوع": "nat.atif.content.ContentPart.validate_content_type",
    "نات_اتيف_كونتينت_يماج_ساورك": "nat.atif.content.ImageSource",
    "نات_اتيف_ميتريكس_ميتريكس": "nat.atif.metrics.Metrics",
    "نات_اتيف_وبسيرفاتيون_نتيجة_وبسيرفاتيون_نتيجة": "nat.atif.observation_result.ObservationResult",
    "نات_اتيف_وبسيرفاتيون_وبسيرفاتيون": "nat.atif.observation.Observation",
}

NVIDIA_NAT_EVAL_CONSTS = {
    "نات_اتوف_أعلام_أعلام_باراليل": "nat.atof.flags.Flags.PARALLEL",
    "نات_اتوف_أعلام_أعلام_ريلوكاتابل": "nat.atof.flags.Flags.RELOCATABLE",
    "نات_اتوف_أعلام_أعلام_ريموت": "nat.atof.flags.Flags.REMOTE",
    "نات_اتوف_أعلام_أعلام_ستاتيفول": "nat.atof.flags.Flags.STATEFUL",
    "نات_اتوف_أعلام_أعلام_ستريمينج": "nat.atof.flags.Flags.STREAMING",
    "نات_اتيف_ATIF_فيرسيون": "nat.atif.ATIF_VERSION",
    "نات_اتيف_تراجيكتوري_ATIF_فيرسيون": "nat.atif.trajectory.ATIF_VERSION",
}

IMPORT_MODULES = ['nat', 'nat.atif', 'nat.atif.agent', 'nat.atif.atif_step_extra', 'nat.atif.content', 'nat.atif.final_metrics', 'nat.atif.metrics', 'nat.atif.observation', 'nat.atif.observation_result', 'nat.atif.scripts.generate_atif_trajectory', 'nat.atif.step', 'nat.atif.subagent_trajectory_ref', 'nat.atif.tool_call', 'nat.atif.trajectory', 'nat.atof.events', 'nat.atof.extractors', 'nat.atof.flags', 'nat.atof.io', 'nat.atof.schemas', 'nat.atof.scripts.atof_to_atif_converter']
IMPORT_CHECK = r"(?<![\w.])(?:nat)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NVIDIA_NAT_EVAL_HELP = [
    "# nvidia_nat_eval - مكتبة nat للغة APL",
]

_NVIDIA_NAT_EVAL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _nvidia_nat_eval_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NVIDIA_NAT_EVAL_CONSTS:
        return NVIDIA_NAT_EVAL_CONSTS[word]
    if word in NVIDIA_NAT_EVAL_FUNCS:
        return NVIDIA_NAT_EVAL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NVIDIA_NAT_EVAL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NVIDIA_NAT_EVAL_TOKEN.sub(_nvidia_nat_eval_replace, text)
