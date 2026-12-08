# مكتبة nvidia_nat_eval للغة APL

مكتبة nat للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `nat`.

## التثبيت

```
عمار مكتبة تحميل nvidia_nat_eval
```

أو من داخل مشروعك:

```apl
استورد nat
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `nat`، فلازم تكون متسطبة:

```
pip install nvidia-nat-eval
```

## الكلمات اللي بتضيفها

**70 عنصراً عربياً** (الدوال: 63، الثوابت: 7).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `نات_اتوف_أعلام_أعلام` | `nat.atof.flags.Flags` | دالة |
| `نات_اتوف_ستشيماس_ريجيستير_ستشيما` | `nat.atof.schemas.register_schema` | دالة |
| `نات_اتوف_ستشيماس_لوكوب_ستشيما` | `nat.atof.schemas.lookup_schema` | دالة |
| `نات_اتوف_سكريبتس_اتوف_إلى_اتيف_كونفيرتير_بيانات_ستشيما_فيولاتيون_خطأ` | `nat.atof.scripts.atof_to_atif_converter.DataSchemaViolationError` | دالة |
| `نات_اتوف_سكريبتس_اتوف_إلى_اتيف_كونفيرتير_شاب_ميسماتش_خطأ` | `nat.atof.scripts.atof_to_atif_converter.ShapeMismatchError` | دالة |
| `نات_اتوف_سكريبتس_اتوف_إلى_اتيف_كونفيرتير_كونفيرت` | `nat.atof.scripts.atof_to_atif_converter.convert` | دالة |
| `نات_اتوف_سكريبتس_اتوف_إلى_اتيف_كونفيرتير_كونفيرت_ملف` | `nat.atof.scripts.atof_to_atif_converter.convert_file` | دالة |
| `نات_اتوف_يفينتس_سكوب_يفينت` | `nat.atof.events.ScopeEvent` | دالة |
| `نات_اتوف_يفينتس_مارك_يفينت` | `nat.atof.events.MarkEvent` | دالة |
| `نات_اتوف_يكستراكتورس_افتح_ي_تشات_كومبليتيونس_لم_يكستراكتور` | `nat.atof.extractors.OpenAiChatCompletionsLlmExtractor` | دالة |
| `نات_اتوف_يكستراكتورس_تول_بيلود_يكستراكتور` | `nat.atof.extractors.ToolPayloadExtractor` | دالة |
| `نات_اتوف_يكستراكتورس_تول_بيلود_يكستراكتور_يكستراكت_تول_نتيجة` | `nat.atof.extractors.ToolPayloadExtractor.extract_tool_result` | دالة |
| `نات_اتوف_يكستراكتورس_جينيريك_تول_نتيجة_يكستراكتور` | `nat.atof.extractors.GenericToolResultExtractor` | دالة |
| `نات_اتوف_يكستراكتورس_جينيريك_تول_نتيجة_يكستراكتور_يكستراكت_تول_نتيجة` | `nat.atof.extractors.GenericToolResultExtractor.extract_tool_result` | دالة |
| `نات_اتوف_يكستراكتورس_ريجيستير_انثروبيك_ميساجيس_ف_1` | `nat.atof.extractors.register_anthropic_messages_v1` | دالة |
| `نات_اتوف_يكستراكتورس_ريجيستير_تول_يكستراكتور` | `nat.atof.extractors.register_tool_extractor` | دالة |
| `نات_اتوف_يكستراكتورس_ريجيستير_جيميني_جينيرات_كونتينت_ف_1` | `nat.atof.extractors.register_gemini_generate_content_v1` | دالة |
| `نات_اتوف_يكستراكتورس_ريجيستير_لم_يكستراكتور` | `nat.atof.extractors.register_llm_extractor` | دالة |
| `نات_اتوف_يكستراكتورس_ريجيستير_مارك_يكستراكتور` | `nat.atof.extractors.register_mark_extractor` | دالة |
| `نات_اتوف_يكستراكتورس_ريسولف_تول_يكستراكتور` | `nat.atof.extractors.resolve_tool_extractor` | دالة |
| `نات_اتوف_يكستراكتورس_ريسولف_لم_يكستراكتور` | `nat.atof.extractors.resolve_llm_extractor` | دالة |
| `نات_اتوف_يكستراكتورس_ريسولف_مارك_يكستراكتور` | `nat.atof.extractors.resolve_mark_extractor` | دالة |
| `نات_اتوف_يكستراكتورس_ستشيما_طبّق` | `nat.atof.extractors.SchemaMap` | دالة |
| `نات_اتوف_يكستراكتورس_ستشيما_طبّق_لم_يكستراكتور` | `nat.atof.extractors.SchemaMapLlmExtractor` | دالة |
| `نات_اتوف_يكستراكتورس_ستشيما_طبّق_لم_يكستراكتور_يكستراكت_اوتبوت_نص` | `nat.atof.extractors.SchemaMapLlmExtractor.extract_output_text` | دالة |
| `نات_اتوف_يكستراكتورس_ستشيما_طبّق_لم_يكستراكتور_يكستراكت_تول_كالس` | `nat.atof.extractors.SchemaMapLlmExtractor.extract_tool_calls` | دالة |
| `نات_اتوف_يكستراكتورس_ستشيما_طبّق_لم_يكستراكتور_يكستراكت_ينبوت_ميساجيس` | `nat.atof.extractors.SchemaMapLlmExtractor.extract_input_messages` | دالة |
| `نات_اتوف_يكستراكتورس_لم_بيلود_يكستراكتور` | `nat.atof.extractors.LlmPayloadExtractor` | دالة |
| `نات_اتوف_يكستراكتورس_لم_بيلود_يكستراكتور_يكستراكت_اوتبوت_نص` | `nat.atof.extractors.LlmPayloadExtractor.extract_output_text` | دالة |
| `نات_اتوف_يكستراكتورس_لم_بيلود_يكستراكتور_يكستراكت_تول_كالس` | `nat.atof.extractors.LlmPayloadExtractor.extract_tool_calls` | دالة |
| `نات_اتوف_يكستراكتورس_لم_بيلود_يكستراكتور_يكستراكت_ينبوت_ميساجيس` | `nat.atof.extractors.LlmPayloadExtractor.extract_input_messages` | دالة |
| `نات_اتوف_يكستراكتورس_مارك_بيلود_يكستراكتور` | `nat.atof.extractors.MarkPayloadExtractor` | دالة |
| `نات_اتوف_يكستراكتورس_مارك_بيلود_يكستراكتور_يكستراكت_رول_اند_كونتينت` | `nat.atof.extractors.MarkPayloadExtractor.extract_role_and_content` | دالة |
| `نات_اتوف_يكستراكتورس_نات_رول_مارك_يكستراكتور` | `nat.atof.extractors.NatRoleMarkExtractor` | دالة |
| `نات_اتوف_يكستراكتورس_نات_رول_مارك_يكستراكتور_يكستراكت_رول_اند_كونتينت` | `nat.atof.extractors.NatRoleMarkExtractor.extract_role_and_content` | دالة |
| `نات_اتوف_يو_اقرأ_جسونل` | `nat.atof.io.read_jsonl` | دالة |
| `نات_اتوف_يو_اكتب_جسونل` | `nat.atof.io.write_jsonl` | دالة |
| `نات_اتيف_اتيف_ستيب_يكسترا_اتيف_انسيستري` | `nat.atif.atif_step_extra.AtifAncestry` | دالة |
| `نات_اتيف_اتيف_ستيب_يكسترا_اتيف_تول_استدعاء_يكسترا` | `nat.atif.atif_step_extra.AtifToolCallExtra` | دالة |
| `نات_اتيف_اتيف_ستيب_يكسترا_اتيف_ستيب_يكسترا` | `nat.atif.atif_step_extra.AtifStepExtra` | دالة |
| `نات_اتيف_اتيف_ستيب_يكسترا_اتيف_ينفوكاتيون_معلومات` | `nat.atif.atif_step_extra.AtifInvocationInfo` | دالة |
| `نات_اتيف_اتيف_ستيب_يكسترا_اتيف_ينفوكاتيون_معلومات_فاليدات_تيميستامب_بيرينج` | `nat.atif.atif_step_extra.AtifInvocationInfo.validate_timestamp_pairing` | دالة |
| `نات_اتيف_اجينت_اجينت` | `nat.atif.agent.Agent` | دالة |
| `نات_اتيف_تراجيكتوري_تراجيكتوري` | `nat.atif.trajectory.Trajectory` | دالة |
| `نات_اتيف_تراجيكتوري_تراجيكتوري_إلى_جسون_قاموس` | `nat.atif.trajectory.Trajectory.to_json_dict` | دالة |
| `نات_اتيف_تراجيكتوري_تراجيكتوري_فاليدات_تول_استدعاء_ريفيرينسيس` | `nat.atif.trajectory.Trajectory.validate_tool_call_references` | دالة |
| `نات_اتيف_تراجيكتوري_تراجيكتوري_فاليدات_ستيب_يدس` | `nat.atif.trajectory.Trajectory.validate_step_ids` | دالة |
| `نات_اتيف_تراجيكتوري_تراجيكتوري_فاليدات_سوباجينت_تراجيكتوري_يدس` | `nat.atif.trajectory.Trajectory.validate_subagent_trajectory_ids` | دالة |
| `نات_اتيف_تراجيكتوري_تراجيكتوري_يملك_مولتيمودال_كونتينت` | `nat.atif.trajectory.Trajectory.has_multimodal_content` | دالة |
| `نات_اتيف_تول_استدعاء_تول_استدعاء` | `nat.atif.tool_call.ToolCall` | دالة |
| `نات_اتيف_ستيب_ستيب` | `nat.atif.step.Step` | دالة |
| `نات_اتيف_ستيب_ستيب_فاليدات_اجينت_فقط_فيلدس` | `nat.atif.step.Step.validate_agent_only_fields` | دالة |
| `نات_اتيف_ستيب_ستيب_فاليدات_تيميستامب` | `nat.atif.step.Step.validate_timestamp` | دالة |
| `نات_اتيف_سكريبتس_جينيرات_اتيف_تراجيكتوري_شغّل_اند_كابتور_اتيف` | `nat.atif.scripts.generate_atif_trajectory.run_and_capture_atif` | دالة |
| `نات_اتيف_سكريبتس_جينيرات_اتيف_تراجيكتوري_مين` | `nat.atif.scripts.generate_atif_trajectory.main` | دالة |
| `نات_اتيف_سوباجينت_تراجيكتوري_ريف_سوباجينت_تراجيكتوري_ريف` | `nat.atif.subagent_trajectory_ref.SubagentTrajectoryRef` | دالة |
| `نات_اتيف_فينال_ميتريكس_فينال_ميتريكس` | `nat.atif.final_metrics.FinalMetrics` | دالة |
| `نات_اتيف_كونتينت_كونتينت_جزء` | `nat.atif.content.ContentPart` | دالة |
| `نات_اتيف_كونتينت_كونتينت_جزء_فاليدات_كونتينت_نوع` | `nat.atif.content.ContentPart.validate_content_type` | دالة |
| `نات_اتيف_كونتينت_يماج_ساورك` | `nat.atif.content.ImageSource` | دالة |
| `نات_اتيف_ميتريكس_ميتريكس` | `nat.atif.metrics.Metrics` | دالة |
| `نات_اتيف_وبسيرفاتيون_نتيجة_وبسيرفاتيون_نتيجة` | `nat.atif.observation_result.ObservationResult` | دالة |
| `نات_اتيف_وبسيرفاتيون_وبسيرفاتيون` | `nat.atif.observation.Observation` | دالة |
| `نات_اتوف_أعلام_أعلام_باراليل` | `nat.atof.flags.Flags.PARALLEL` | ثابت |
| `نات_اتوف_أعلام_أعلام_ريلوكاتابل` | `nat.atof.flags.Flags.RELOCATABLE` | ثابت |
| `نات_اتوف_أعلام_أعلام_ريموت` | `nat.atof.flags.Flags.REMOTE` | ثابت |
| `نات_اتوف_أعلام_أعلام_ستاتيفول` | `nat.atof.flags.Flags.STATEFUL` | ثابت |
| `نات_اتوف_أعلام_أعلام_ستريمينج` | `nat.atof.flags.Flags.STREAMING` | ثابت |
| `نات_اتيف_ATIF_فيرسيون` | `nat.atif.ATIF_VERSION` | ثابت |
| `نات_اتيف_تراجيكتوري_ATIF_فيرسيون` | `nat.atif.trajectory.ATIF_VERSION` | ثابت |
