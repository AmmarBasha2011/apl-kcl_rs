Last updated: 2026-12-05

# مكتبة kcl_rs للغة APL

مكتبة kcl_rs للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `kcl_rs`.

## التثبيت

```
عمار مكتبة تحميل kcl_rs
```

أو من داخل مشروعك:

```apl
استورد kcl_rs
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `kcl_rs`، فلازم تكون متسطبة:

```
pip install kcl-rs
```

## الكلمات اللي بتضيفها

**23 عنصراً عربياً** (الدوال: 22، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كل_رس_بروسيس_ريكوردس_ينبوت` | `kcl_rs.ProcessRecordsInput` | دالة |
| `كل_رس_بروسيسور_ريكورد_بروسيسور_أساس` | `kcl_rs.processor.RecordProcessorBase` | دالة |
| `كل_رس_بروسيسور_ريكورد_بروسيسور_أساس_بروسيس_ريكوردس` | `kcl_rs.processor.RecordProcessorBase.process_records` | دالة |
| `كل_رس_بروسيسور_ريكورد_بروسيسور_أساس_شارد_ينديد` | `kcl_rs.processor.RecordProcessorBase.shard_ended` | دالة |
| `كل_رس_بروسيسور_ريكورد_بروسيسور_أساس_شوتدون_ريكويستيد` | `kcl_rs.processor.RecordProcessorBase.shutdown_requested` | دالة |
| `كل_رس_بروسيسور_ريكورد_بروسيسور_أساس_ليس_لوست` | `kcl_rs.processor.RecordProcessorBase.lease_lost` | دالة |
| `كل_رس_بروسيسور_ريكورد_بروسيسور_أساس_ينيتياليز` | `kcl_rs.processor.RecordProcessorBase.initialize` | دالة |
| `كل_رس_بريباريد_تشيكبوينتير` | `kcl_rs.PreparedCheckpointer` | دالة |
| `كل_رس_بريباريد_تشيكبوينتير_تشيكبوينت` | `kcl_rs.PreparedCheckpointer.checkpoint` | دالة |
| `كل_رس_تشيكبوينت_خطأ` | `kcl_rs.CheckpointError` | دالة |
| `كل_رس_تشيكبوينتير` | `kcl_rs.Checkpointer` | دالة |
| `كل_رس_تشيكبوينتير_بريبار_تشيكبوينت` | `kcl_rs.Checkpointer.prepare_checkpoint` | دالة |
| `كل_رس_تشيكبوينتير_تشيكبوينت` | `kcl_rs.Checkpointer.checkpoint` | دالة |
| `كل_رس_ريكورد` | `kcl_rs.Record` | دالة |
| `كل_رس_ستشيدولير` | `kcl_rs.Scheduler` | دالة |
| `كل_رس_ستشيدولير_بدء` | `kcl_rs.Scheduler.start` | دالة |
| `كل_رس_ستشيدولير_شغّل` | `kcl_rs.Scheduler.run` | دالة |
| `كل_رس_ستشيدولير_شوتدون` | `kcl_rs.Scheduler.shutdown` | دالة |
| `كل_رس_شارد_ينديد_ينبوت` | `kcl_rs.ShardEndedInput` | دالة |
| `كل_رس_شوتدون_ريكويستيد_ينبوت` | `kcl_rs.ShutdownRequestedInput` | دالة |
| `كل_رس_ليس_لوست_ينبوت` | `kcl_rs.LeaseLostInput` | دالة |
| `كل_رس_ينيتياليز_ينبوت` | `kcl_rs.InitializeInput` | دالة |
| `كل_رس_بروسيسور_TYPE_تشيكينج` | `kcl_rs.processor.TYPE_CHECKING` | ثابت |
