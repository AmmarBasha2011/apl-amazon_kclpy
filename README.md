# مكتبة amazon_kclpy للغة APL

مكتبة amazon_kclpy للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `amazon_kclpy`.

## التثبيت

```
عمار مكتبة تحميل amazon_kclpy
```

أو من داخل مشروعك:

```apl
استورد amazon_kclpy
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `amazon_kclpy`، فلازم تكون متسطبة:

```
pip install amazon_kclpy
```

## الكلمات اللي بتضيفها

**55 عنصراً عربياً** (الدوال: 55، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `امازون_كلبي_تشيكبوينت_خطأ_تشيكبوينت_خطأ` | `amazon_kclpy.checkpoint_error.CheckpointError` | دالة |
| `امازون_كلبي_ديسباتش_مالفورميد_اكتيون` | `amazon_kclpy.dispatch.MalformedAction` | دالة |
| `امازون_كلبي_ديسباتش_ميساج_ديكود` | `amazon_kclpy.dispatch.message_decode` | دالة |
| `امازون_كلبي_ف_2_بروسيسور_V_1_إلى_V_2_بروسيسور` | `amazon_kclpy.v2.processor.V1toV2Processor` | دالة |
| `امازون_كلبي_ف_2_بروسيسور_V_1_إلى_V_2_بروسيسور_بروسيس_ريكوردس` | `amazon_kclpy.v2.processor.V1toV2Processor.process_records` | دالة |
| `امازون_كلبي_ف_2_بروسيسور_V_1_إلى_V_2_بروسيسور_شوتدون` | `amazon_kclpy.v2.processor.V1toV2Processor.shutdown` | دالة |
| `امازون_كلبي_ف_2_بروسيسور_V_1_إلى_V_2_بروسيسور_شوتدون_ريكويستيد` | `amazon_kclpy.v2.processor.V1toV2Processor.shutdown_requested` | دالة |
| `امازون_كلبي_ف_2_بروسيسور_V_1_إلى_V_2_بروسيسور_ينيتياليز` | `amazon_kclpy.v2.processor.V1toV2Processor.initialize` | دالة |
| `امازون_كلبي_ف_2_بروسيسور_ريكورد_بروسيسور_أساس` | `amazon_kclpy.v2.processor.RecordProcessorBase` | دالة |
| `امازون_كلبي_ف_2_بروسيسور_ريكورد_بروسيسور_أساس_بروسيس_ريكوردس` | `amazon_kclpy.v2.processor.RecordProcessorBase.process_records` | دالة |
| `امازون_كلبي_ف_2_بروسيسور_ريكورد_بروسيسور_أساس_شوتدون` | `amazon_kclpy.v2.processor.RecordProcessorBase.shutdown` | دالة |
| `امازون_كلبي_ف_2_بروسيسور_ريكورد_بروسيسور_أساس_شوتدون_ريكويستيد` | `amazon_kclpy.v2.processor.RecordProcessorBase.shutdown_requested` | دالة |
| `امازون_كلبي_ف_2_بروسيسور_ريكورد_بروسيسور_أساس_ينيتياليز` | `amazon_kclpy.v2.processor.RecordProcessorBase.initialize` | دالة |
| `امازون_كلبي_ف_3_بروسيسور_V_2_إلى_V_3_بروسيسور` | `amazon_kclpy.v3.processor.V2toV3Processor` | دالة |
| `امازون_كلبي_ف_3_بروسيسور_V_2_إلى_V_3_بروسيسور_بروسيس_ريكوردس` | `amazon_kclpy.v3.processor.V2toV3Processor.process_records` | دالة |
| `امازون_كلبي_ف_3_بروسيسور_V_2_إلى_V_3_بروسيسور_شارد_ينديد` | `amazon_kclpy.v3.processor.V2toV3Processor.shard_ended` | دالة |
| `امازون_كلبي_ف_3_بروسيسور_V_2_إلى_V_3_بروسيسور_شوتدون_ريكويستيد` | `amazon_kclpy.v3.processor.V2toV3Processor.shutdown_requested` | دالة |
| `امازون_كلبي_ف_3_بروسيسور_V_2_إلى_V_3_بروسيسور_ليس_لوست` | `amazon_kclpy.v3.processor.V2toV3Processor.lease_lost` | دالة |
| `امازون_كلبي_ف_3_بروسيسور_V_2_إلى_V_3_بروسيسور_ينيتياليز` | `amazon_kclpy.v3.processor.V2toV3Processor.initialize` | دالة |
| `امازون_كلبي_ف_3_بروسيسور_ريكورد_بروسيسور_أساس` | `amazon_kclpy.v3.processor.RecordProcessorBase` | دالة |
| `امازون_كلبي_ف_3_بروسيسور_ريكورد_بروسيسور_أساس_بروسيس_ريكوردس` | `amazon_kclpy.v3.processor.RecordProcessorBase.process_records` | دالة |
| `امازون_كلبي_ف_3_بروسيسور_ريكورد_بروسيسور_أساس_شارد_ينديد` | `amazon_kclpy.v3.processor.RecordProcessorBase.shard_ended` | دالة |
| `امازون_كلبي_ف_3_بروسيسور_ريكورد_بروسيسور_أساس_شوتدون_ريكويستيد` | `amazon_kclpy.v3.processor.RecordProcessorBase.shutdown_requested` | دالة |
| `امازون_كلبي_ف_3_بروسيسور_ريكورد_بروسيسور_أساس_ليس_لوست` | `amazon_kclpy.v3.processor.RecordProcessorBase.lease_lost` | دالة |
| `امازون_كلبي_ف_3_بروسيسور_ريكورد_بروسيسور_أساس_ينيتياليز` | `amazon_kclpy.v3.processor.RecordProcessorBase.initialize` | دالة |
| `امازون_كلبي_كل_KCL_بروسيس` | `amazon_kclpy.kcl.KCLProcess` | دالة |
| `امازون_كلبي_كل_KCL_بروسيس_شغّل` | `amazon_kclpy.kcl.KCLProcess.run` | دالة |
| `امازون_كلبي_كل_تشيكبوينتير` | `amazon_kclpy.kcl.Checkpointer` | دالة |
| `امازون_كلبي_كل_تشيكبوينتير_تشيكبوينت` | `amazon_kclpy.kcl.Checkpointer.checkpoint` | دالة |
| `امازون_كلبي_كل_ريكورد_بروسيسور_أساس` | `amazon_kclpy.kcl.RecordProcessorBase` | دالة |
| `امازون_كلبي_كل_ريكورد_بروسيسور_أساس_بروسيس_ريكوردس` | `amazon_kclpy.kcl.RecordProcessorBase.process_records` | دالة |
| `امازون_كلبي_كل_ريكورد_بروسيسور_أساس_شوتدون` | `amazon_kclpy.kcl.RecordProcessorBase.shutdown` | دالة |
| `امازون_كلبي_كل_ريكورد_بروسيسور_أساس_شوتدون_ريكويستيد` | `amazon_kclpy.kcl.RecordProcessorBase.shutdown_requested` | دالة |
| `امازون_كلبي_كل_ريكورد_بروسيسور_أساس_ينيتياليز` | `amazon_kclpy.kcl.RecordProcessorBase.initialize` | دالة |
| `امازون_كلبي_ميساجيس_بروسيس_ريكوردس_ينبوت` | `amazon_kclpy.messages.ProcessRecordsInput` | دالة |
| `امازون_كلبي_ميساجيس_بروسيس_ريكوردس_ينبوت_ديسباتش` | `amazon_kclpy.messages.ProcessRecordsInput.dispatch` | دالة |
| `امازون_كلبي_ميساجيس_تشيكبوينت_ينبوت` | `amazon_kclpy.messages.CheckpointInput` | دالة |
| `امازون_كلبي_ميساجيس_ريكورد` | `amazon_kclpy.messages.Record` | دالة |
| `امازون_كلبي_ميساجيس_ريكورد_جلب` | `amazon_kclpy.messages.Record.get` | دالة |
| `امازون_كلبي_ميساجيس_شارد_ينديد_ينبوت` | `amazon_kclpy.messages.ShardEndedInput` | دالة |
| `امازون_كلبي_ميساجيس_شارد_ينديد_ينبوت_ديسباتش` | `amazon_kclpy.messages.ShardEndedInput.dispatch` | دالة |
| `امازون_كلبي_ميساجيس_شوتدون_ريكويستيد_ينبوت` | `amazon_kclpy.messages.ShutdownRequestedInput` | دالة |
| `امازون_كلبي_ميساجيس_شوتدون_ريكويستيد_ينبوت_ديسباتش` | `amazon_kclpy.messages.ShutdownRequestedInput.dispatch` | دالة |
| `امازون_كلبي_ميساجيس_شوتدون_ينبوت` | `amazon_kclpy.messages.ShutdownInput` | دالة |
| `امازون_كلبي_ميساجيس_شوتدون_ينبوت_تيرمينات` | `amazon_kclpy.messages.ShutdownInput.terminate` | دالة |
| `امازون_كلبي_ميساجيس_شوتدون_ينبوت_زومبي` | `amazon_kclpy.messages.ShutdownInput.zombie` | دالة |
| `امازون_كلبي_ميساجيس_ليس_لوست_تشيكبوينتير` | `amazon_kclpy.messages.LeaseLostCheckpointer` | دالة |
| `امازون_كلبي_ميساجيس_ليس_لوست_تشيكبوينتير_تشيكبوينت` | `amazon_kclpy.messages.LeaseLostCheckpointer.checkpoint` | دالة |
| `امازون_كلبي_ميساجيس_ليس_لوست_ينبوت` | `amazon_kclpy.messages.LeaseLostInput` | دالة |
| `امازون_كلبي_ميساجيس_ليس_لوست_ينبوت_ديسباتش` | `amazon_kclpy.messages.LeaseLostInput.dispatch` | دالة |
| `امازون_كلبي_ميساجيس_ميساج_ديسباتشير` | `amazon_kclpy.messages.MessageDispatcher` | دالة |
| `امازون_كلبي_ميساجيس_ميساج_ديسباتشير_اكتيون` | `amazon_kclpy.messages.MessageDispatcher.action` | دالة |
| `امازون_كلبي_ميساجيس_ميساج_ديسباتشير_ديسباتش` | `amazon_kclpy.messages.MessageDispatcher.dispatch` | دالة |
| `امازون_كلبي_ميساجيس_ينيتياليز_ينبوت` | `amazon_kclpy.messages.InitializeInput` | دالة |
| `امازون_كلبي_ميساجيس_ينيتياليز_ينبوت_ديسباتش` | `amazon_kclpy.messages.InitializeInput.dispatch` | دالة |
