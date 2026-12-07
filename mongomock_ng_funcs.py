"""مولّد تلقائياً — مكتبة mongomock_ng لـ APL.

مكتبة mongomock_ng للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mongomock_ng، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MONGOMOCK_NG_FUNCS = {
    "مونجوموك_نج_اجريجات_بروسيس_بيبيلين": "mongomock_ng.aggregate.process_pipeline",
    "مونجوموك_نج_اجريجات_فاليدات_ستاج_اسم": "mongomock_ng.aggregate.validate_stage_name",
    "مونجوموك_نج_اقرأ_بريفيرينسيس_ينسور_اقرأ_بريفيرينك_نوع": "mongomock_ng.read_preferences.ensure_read_preference_type",
    "مونجوموك_نج_اقرأ_كونسيرن_اقرأ_كونسيرن": "mongomock_ng.read_concern.ReadConcern",
    "مونجوموك_نج_اكتب_كونسيرن_اكتب_كونسيرن": "mongomock_ng.write_concern.WriteConcern",
    "مونجوموك_نج_بروفيلير_جلب_بروفيلير": "mongomock_ng.profiler.get_profiler",
    "مونجوموك_نج_بروفيلير_كويري_بروفيلير": "mongomock_ng.profiler.QueryProfiler",
    "مونجوموك_نج_بروفيلير_كويري_بروفيلير_إيقاف": "mongomock_ng.profiler.QueryProfiler.stop",
    "مونجوموك_نج_بروفيلير_كويري_بروفيلير_اوتو_يكسبورت": "mongomock_ng.profiler.QueryProfiler.auto_export",
    "مونجوموك_نج_بروفيلير_كويري_بروفيلير_بدء": "mongomock_ng.profiler.QueryProfiler.start",
    "مونجوموك_نج_بروفيلير_كويري_بروفيلير_ريبورت": "mongomock_ng.profiler.QueryProfiler.report",
    "مونجوموك_نج_بروفيلير_كويري_بروفيلير_ريسيت": "mongomock_ng.profiler.QueryProfiler.reset",
    "مونجوموك_نج_بروفيلير_كويري_بروفيلير_ريكورد": "mongomock_ng.profiler.QueryProfiler.record",
    "مونجوموك_نج_بروفيلير_كويري_بروفيلير_يكسبورت_جسون": "mongomock_ng.profiler.QueryProfiler.export_json",
    "مونجوموك_نج_بروفيلير_كويري_ريكورد": "mongomock_ng.profiler.QueryRecord",
    "مونجوموك_نج_بروفيلير_نورماليز_محمول": "mongomock_ng.profiler.normalize_predicate",
    "مونجوموك_نج_ثريد_RW_قفل": "mongomock_ng.thread.RWLock",
    "مونجوموك_نج_ثريد_RW_قفل_ريدير": "mongomock_ng.thread.RWLock.reader",
    "مونجوموك_نج_ثريد_RW_قفل_وريتير": "mongomock_ng.thread.RWLock.writer",
    "مونجوموك_نج_جريدفس_ينابل_جريدفس_ينتيجراتيون": "mongomock_ng.gridfs.enable_gridfs_integration",
    "مونجوموك_نج_جيوسباتيال_بارس_جيوجسون": "mongomock_ng.geospatial.parse_geojson",
    "مونجوموك_نج_جيوسباتيال_بارس_نير_سبيك": "mongomock_ng.geospatial.parse_near_spec",
    "مونجوموك_نج_جيوسباتيال_بوينت_فروم_جيوجسون": "mongomock_ng.geospatial.point_from_geojson",
    "مونجوموك_نج_جيوسباتيال_بوينت_ين_بوليجون": "mongomock_ng.geospatial.point_in_polygon",
    "مونجوموك_نج_جيوسباتيال_بوينت_ين_بوليجون_ري_كاستينج": "mongomock_ng.geospatial.point_in_polygon_ray_casting",
    "مونجوموك_نج_جيوسباتيال_بوينت_ين_مولتيبوليجون": "mongomock_ng.geospatial.point_in_multipolygon",
    "مونجوموك_نج_جيوسباتيال_جيو_ويثين": "mongomock_ng.geospatial.geo_within",
    "مونجوموك_نج_جيوسباتيال_جيو_ينتيرسيكتس": "mongomock_ng.geospatial.geo_intersects",
    "مونجوموك_نج_جيوسباتيال_فاليدات_جيوجسون": "mongomock_ng.geospatial.validate_geojson",
    "مونجوموك_نج_جيوسباتيال_فاليدات_كورد_مدى": "mongomock_ng.geospatial.validate_coord_range",
    "مونجوموك_نج_جيوسباتيال_نير_صفّي": "mongomock_ng.geospatial.near_filter",
    "مونجوموك_نج_جيوسباتيال_هافيرسين_ديستانك": "mongomock_ng.geospatial.haversine_distance",
    "مونجوموك_نج_جيوسباتيال_يكستراكت_نير_سبيكس": "mongomock_ng.geospatial.extract_near_specs",
    "مونجوموك_نج_داتاباس_داتاباس": "mongomock_ng.database.Database",
    "مونجوموك_نج_داتاباس_داتاباس_أسقط_كوليكتيون": "mongomock_ng.database.Database.drop_collection",
    "مونجوموك_نج_داتاباس_داتاباس_إنشاء_كوليكتيون": "mongomock_ng.database.Database.create_collection",
    "مونجوموك_نج_داتاباس_داتاباس_جلب_كوليكتيون": "mongomock_ng.database.Database.get_collection",
    "مونجوموك_نج_داتاباس_داتاباس_ديريفيرينك": "mongomock_ng.database.Database.dereference",
    "مونجوموك_نج_داتاباس_داتاباس_رينام_كوليكتيون": "mongomock_ng.database.Database.rename_collection",
    "مونجوموك_نج_داتاباس_داتاباس_قائمة_كوليكتيون_ناميس": "mongomock_ng.database.Database.list_collection_names",
    "مونجوموك_نج_داتاباس_داتاباس_قائمة_كوليكتيونس": "mongomock_ng.database.Database.list_collections",
    "مونجوموك_نج_داتاباس_داتاباس_كوماند": "mongomock_ng.database.Database.command",
    "مونجوموك_نج_داتاباس_داتاباس_ويث_خيارات": "mongomock_ng.database.Database.with_options",
    "مونجوموك_نج_ستور_داتاباس_ستور": "mongomock_ng.store.DatabaseStore",
    "مونجوموك_نج_ستور_داتاباس_ستور_إنشاء_كوليكتيون": "mongomock_ng.store.DatabaseStore.create_collection",
    "مونجوموك_نج_ستور_داتاباس_ستور_رينام": "mongomock_ng.store.DatabaseStore.rename",
    "مونجوموك_نج_ستور_داتاباس_ستور_قائمة_كريتيد_كوليكتيون_ناميس": "mongomock_ng.store.DatabaseStore.list_created_collection_names",
    "مونجوموك_نج_ستور_سيرفير_ستور": "mongomock_ng.store.ServerStore",
    "مونجوموك_نج_ستور_سيرفير_ستور_قائمة_كريتيد_داتاباس_ناميس": "mongomock_ng.store.ServerStore.list_created_database_names",
    "مونجوموك_نج_ستور_كوليكتيون_ستور": "mongomock_ng.store.CollectionStore",
    "مونجوموك_نج_ستور_كوليكتيون_ستور_أسقط": "mongomock_ng.store.CollectionStore.drop",
    "مونجوموك_نج_ستور_كوليكتيون_ستور_أسقط_فهرس": "mongomock_ng.store.CollectionStore.drop_index",
    "مونجوموك_نج_ستور_كوليكتيون_ستور_إنشاء": "mongomock_ng.store.CollectionStore.create",
    "مونجوموك_نج_ستور_كوليكتيون_ستور_إنشاء_فهرس": "mongomock_ng.store.CollectionStore.create_index",
    "مونجوموك_نج_ستور_كوليكتيون_ستور_ابورت_ترانساكتيون": "mongomock_ng.store.CollectionStore.abort_transaction",
    "مونجوموك_نج_ستور_كوليكتيون_ستور_بداية_ترانساكتيون": "mongomock_ng.store.CollectionStore.begin_transaction",
    "مونجوموك_نج_ستور_كوليكتيون_ستور_كوميت_ترانساكتيون": "mongomock_ng.store.CollectionStore.commit_transaction",
    "مونجوموك_نج_سيسيون_ترانساكتيون_خيارات": "mongomock_ng.session.TransactionOptions",
    "مونجوموك_نج_سيسيون_سيسيون_خيارات": "mongomock_ng.session.SessionOptions",
    "مونجوموك_نج_سيسيون_كلينت_سيسيون": "mongomock_ng.session.ClientSession",
    "مونجوموك_نج_سيسيون_كلينت_سيسيون_ابورت_ترانساكتيون": "mongomock_ng.session.ClientSession.abort_transaction",
    "مونجوموك_نج_سيسيون_كلينت_سيسيون_بدء_ترانساكتيون": "mongomock_ng.session.ClientSession.start_transaction",
    "مونجوموك_نج_سيسيون_كلينت_سيسيون_كوميت_ترانساكتيون": "mongomock_ng.session.ClientSession.commit_transaction",
    "مونجوموك_نج_سيسيون_كلينت_سيسيون_نهاية_سيسيون": "mongomock_ng.session.ClientSession.end_session",
    "مونجوموك_نج_سيسيون_كلينت_سيسيون_ويث_ترانساكتيون": "mongomock_ng.session.ClientSession.with_transaction",
    "مونجوموك_نج_فيلتيرينج_بسون_كومبار": "mongomock_ng.filtering.bson_compare",
    "مونجوموك_نج_فيلتيرينج_بسون_كومبارابل": "mongomock_ng.filtering.BsonComparable",
    "مونجوموك_نج_فيلتيرينج_تكرار_مفتاح_كانديداتيس": "mongomock_ng.filtering.iter_key_candidates",
    "مونجوموك_نج_فيلتيرينج_ريجيستير_بارس_يكسبريسيون": "mongomock_ng.filtering.register_parse_expression",
    "مونجوموك_نج_فيلتيرينج_ريسولف_رتّب_مفتاح": "mongomock_ng.filtering.resolve_sort_key",
    "مونجوموك_نج_فيلتيرينج_ريسولف_مفتاح": "mongomock_ng.filtering.resolve_key",
    "مونجوموك_نج_فيلتيرينج_صفّي_ابليس": "mongomock_ng.filtering.filter_applies",
    "مونجوموك_نج_فيلتيرينج_وبيراتور_يق": "mongomock_ng.filtering.operator_eq",
    "مونجوموك_نج_كوديك_خيارات_كوديك_خيارات": "mongomock_ng.codec_options.CodecOptions",
    "مونجوموك_نج_كوديك_خيارات_كوديك_خيارات_إلى_بيمونجو": "mongomock_ng.codec_options.CodecOptions.to_pymongo",
    "مونجوموك_نج_كوديك_خيارات_كوديك_خيارات_ويث_خيارات": "mongomock_ng.codec_options.CodecOptions.with_options",
    "مونجوموك_نج_كوديك_خيارات_نوع_ريجيستري": "mongomock_ng.codec_options.TypeRegistry",
    "مونجوموك_نج_كوديك_خيارات_هل_سوبورتيد": "mongomock_ng.codec_options.is_supported",
    "مونجوموك_نج_كوليكتيون_بولك_اكتب_وبيراتيون": "mongomock_ng.collection.BulkWriteOperation",
    "مونجوموك_نج_كوليكتيون_بولك_اكتب_وبيراتيون_احذف": "mongomock_ng.collection.BulkWriteOperation.remove",
    "مونجوموك_نج_كوليكتيون_بولك_اكتب_وبيراتيون_احذف_واحد": "mongomock_ng.collection.BulkWriteOperation.remove_one",
    "مونجوموك_نج_كوليكتيون_بولك_اكتب_وبيراتيون_حدّث": "mongomock_ng.collection.BulkWriteOperation.update",
    "مونجوموك_نج_كوليكتيون_بولك_اكتب_وبيراتيون_حدّث_واحد": "mongomock_ng.collection.BulkWriteOperation.update_one",
    "مونجوموك_نج_كوليكتيون_بولك_اكتب_وبيراتيون_ريبلاك_واحد": "mongomock_ng.collection.BulkWriteOperation.replace_one",
    "مونجوموك_نج_كوليكتيون_بولك_اكتب_وبيراتيون_ريجيستير_احذف_وب": "mongomock_ng.collection.BulkWriteOperation.register_remove_op",
    "مونجوموك_نج_كوليكتيون_بولك_اكتب_وبيراتيون_ريجيستير_حدّث_وب": "mongomock_ng.collection.BulkWriteOperation.register_update_op",
    "مونجوموك_نج_كوليكتيون_بولك_اكتب_وبيراتيون_وبسيرت": "mongomock_ng.collection.BulkWriteOperation.upsert",
    "مونجوموك_نج_كوليكتيون_بولك_وبيراتيون_بويلدير": "mongomock_ng.collection.BulkOperationBuilder",
    "مونجوموك_نج_كوليكتيون_بولك_وبيراتيون_بويلدير_أدرج": "mongomock_ng.collection.BulkOperationBuilder.insert",
    "مونجوموك_نج_كوليكتيون_بولك_وبيراتيون_بويلدير_أضف_أدرج": "mongomock_ng.collection.BulkOperationBuilder.add_insert",
    "مونجوموك_نج_كوليكتيون_بولك_وبيراتيون_بويلدير_أضف_احذف": "mongomock_ng.collection.BulkOperationBuilder.add_delete",
    "مونجوموك_نج_كوليكتيون_بولك_وبيراتيون_بويلدير_أضف_حدّث": "mongomock_ng.collection.BulkOperationBuilder.add_update",
    "مونجوموك_نج_كوليكتيون_بولك_وبيراتيون_بويلدير_أضف_ريبلاك": "mongomock_ng.collection.BulkOperationBuilder.add_replace",
    "مونجوموك_نج_كوليكتيون_بولك_وبيراتيون_بويلدير_جد": "mongomock_ng.collection.BulkOperationBuilder.find",
    "مونجوموك_نج_كوليكتيون_بولك_وبيراتيون_بويلدير_يكسيكوت": "mongomock_ng.collection.BulkOperationBuilder.execute",
    "مونجوموك_نج_كوليكتيون_فاليدات_اجينست_فاليداتور": "mongomock_ng.collection.validate_against_validator",
    "مونجوموك_نج_كوليكتيون_فاليدات_اكتب_كونسيرن_بارامس": "mongomock_ng.collection.validate_write_concern_params",
    "مونجوموك_نج_كوليكتيون_فاليدات_قائمة_ور_مابينج": "mongomock_ng.collection.validate_list_or_mapping",
    "مونجوموك_نج_كوليكتيون_فاليدات_هل_مابينج": "mongomock_ng.collection.validate_is_mapping",
    "مونجوموك_نج_كوليكتيون_فاليدات_هل_موتابل_مابينج": "mongomock_ng.collection.validate_is_mutable_mapping",
    "مونجوموك_نج_كوليكتيون_فاليدات_وك_فور_حدّث": "mongomock_ng.collection.validate_ok_for_update",
    "مونجوموك_نج_كوليكتيون_فاليدات_وك_فور_ريبلاك": "mongomock_ng.collection.validate_ok_for_replace",
    "مونجوموك_نج_كوليكتيون_كورسور": "mongomock_ng.collection.Cursor",
    "مونجوموك_نج_كوليكتيون_كورسور_أغلق": "mongomock_ng.collection.Cursor.close",
    "مونجوموك_نج_كوليكتيون_كورسور_أقصى_وقت_مس": "mongomock_ng.collection.Cursor.max_time_ms",
    "مونجوموك_نج_كوليكتيون_كورسور_التالي": "mongomock_ng.collection.Cursor.next",
    "مونجوموك_نج_كوليكتيون_كورسور_الو_ديسك_وس": "mongomock_ng.collection.Cursor.allow_disk_use",
    "مونجوموك_نج_كوليكتيون_كورسور_باتش_حجم": "mongomock_ng.collection.Cursor.batch_size",
    "مونجوموك_نج_كوليكتيون_كورسور_حد": "mongomock_ng.collection.Cursor.limit",
    "مونجوموك_نج_كوليكتيون_كورسور_رتّب": "mongomock_ng.collection.Cursor.sort",
    "مونجوموك_نج_كوليكتيون_كورسور_ريويند": "mongomock_ng.collection.Cursor.rewind",
    "مونجوموك_نج_كوليكتيون_كورسور_سكيب": "mongomock_ng.collection.Cursor.skip",
    "مونجوموك_نج_كوليكتيون_كورسور_كلون": "mongomock_ng.collection.Cursor.clone",
    "مونجوموك_نج_كوليكتيون_كورسور_كولاتيون": "mongomock_ng.collection.Cursor.collation",
    "مونجوموك_نج_كوليكتيون_كورسور_مميز": "mongomock_ng.collection.Cursor.distinct",
    "مونجوموك_نج_كوليكتيون_كورسور_هينت": "mongomock_ng.collection.Cursor.hint",
    "مونجوموك_نج_كوليكتيون_كورسور_يكسبلين": "mongomock_ng.collection.Cursor.explain",
    "مونجوموك_نج_كوليكتيون_كوليكتيون": "mongomock_ng.collection.Collection",
    "مونجوموك_نج_كوليكتيون_كوليكتيون_أدرج": "mongomock_ng.collection.Collection.insert",
    "مونجوموك_نج_كوليكتيون_كوليكتيون_أدرج_كثير": "mongomock_ng.collection.Collection.insert_many",
    "مونجوموك_نج_كوليكتيون_كوليكتيون_أدرج_واحد": "mongomock_ng.collection.Collection.insert_one",
    "مونجوموك_نج_كوليكتيون_كوليكتيون_أسقط": "mongomock_ng.collection.Collection.drop",
    "مونجوموك_نج_كوليكتيون_كوليكتيون_أسقط_فهرس": "mongomock_ng.collection.Collection.drop_index",
    "مونجوموك_نج_كوليكتيون_كوليكتيون_أسقط_ينديكسيس": "mongomock_ng.collection.Collection.drop_indexes",
    "مونجوموك_نج_كوليكتيون_كوليكتيون_إنشاء_فهرس": "mongomock_ng.collection.Collection.create_index",
    "مونجوموك_نج_كوليكتيون_كوليكتيون_إنشاء_ينديكسيس": "mongomock_ng.collection.Collection.create_indexes",
    "مونجوموك_نج_كوليكتيون_كوليكتيون_اجريجات": "mongomock_ng.collection.Collection.aggregate",
    "مونجوموك_نج_كوليكتيون_كوليكتيون_اجريجات_راو_باتشيس": "mongomock_ng.collection.Collection.aggregate_raw_batches",
    "مونجوموك_نج_كوليكتيون_كوليكتيون_احذف": "mongomock_ng.collection.Collection.remove",
    "مونجوموك_نج_كوليكتيون_كوليكتيون_احذف_كثير": "mongomock_ng.collection.Collection.delete_many",
    "مونجوموك_نج_كوليكتيون_كوليكتيون_احذف_واحد": "mongomock_ng.collection.Collection.delete_one",
    "مونجوموك_نج_كوليكتيون_كوليكتيون_بولك_اكتب": "mongomock_ng.collection.Collection.bulk_write",
    "مونجوموك_نج_كوليكتيون_كوليكتيون_جد": "mongomock_ng.collection.Collection.find",
    "مونجوموك_نج_كوليكتيون_كوليكتيون_جد_اند_موديفي": "mongomock_ng.collection.Collection.find_and_modify",
    "مونجوموك_نج_كوليكتيون_كوليكتيون_جد_راو_باتشيس": "mongomock_ng.collection.Collection.find_raw_batches",
    "مونجوموك_نج_كوليكتيون_كوليكتيون_جد_واحد": "mongomock_ng.collection.Collection.find_one",
    "مونجوموك_نج_كوليكتيون_كوليكتيون_جد_واحد_اند_احذف": "mongomock_ng.collection.Collection.find_one_and_delete",
    "مونجوموك_نج_كوليكتيون_كوليكتيون_جد_واحد_اند_حدّث": "mongomock_ng.collection.Collection.find_one_and_update",
    "مونجوموك_نج_كوليكتيون_كوليكتيون_جد_واحد_اند_ريبلاك": "mongomock_ng.collection.Collection.find_one_and_replace",
    "مونجوموك_نج_كوليكتيون_كوليكتيون_حدّث": "mongomock_ng.collection.Collection.update",
    "مونجوموك_نج_كوليكتيون_كوليكتيون_حدّث_كثير": "mongomock_ng.collection.Collection.update_many",
    "مونجوموك_نج_كوليكتيون_كوليكتيون_حدّث_واحد": "mongomock_ng.collection.Collection.update_one",
    "مونجوموك_نج_كوليكتيون_كوليكتيون_خيارات": "mongomock_ng.collection.Collection.options",
    "مونجوموك_نج_كوليكتيون_كوليكتيون_ريبلاك_واحد": "mongomock_ng.collection.Collection.replace_one",
    "مونجوموك_نج_كوليكتيون_كوليكتيون_رينام": "mongomock_ng.collection.Collection.rename",
    "مونجوموك_نج_كوليكتيون_كوليكتيون_ساف": "mongomock_ng.collection.Collection.save",
    "مونجوموك_نج_كوليكتيون_كوليكتيون_عدد": "mongomock_ng.collection.Collection.count",
    "مونجوموك_نج_كوليكتيون_كوليكتيون_عدد_دوكومينتس": "mongomock_ng.collection.Collection.count_documents",
    "مونجوموك_نج_كوليكتيون_كوليكتيون_فهرس_ينفورماتيون": "mongomock_ng.collection.Collection.index_information",
    "مونجوموك_نج_كوليكتيون_كوليكتيون_قائمة_ينديكسيس": "mongomock_ng.collection.Collection.list_indexes",
    "مونجوموك_نج_كوليكتيون_كوليكتيون_مميز": "mongomock_ng.collection.Collection.distinct",
    "مونجوموك_نج_كوليكتيون_كوليكتيون_ويث_خيارات": "mongomock_ng.collection.Collection.with_options",
    "مونجوموك_نج_كوليكتيون_كوليكتيون_يستيماتيد_دوكومينت_عدد": "mongomock_ng.collection.Collection.estimated_document_count",
    "مونجوموك_نج_كوليكتيون_كوليكتيون_ينسور_فهرس": "mongomock_ng.collection.Collection.ensure_index",
    "مونجوموك_نج_كوليكتيون_كوليكتيون_ينيتياليز_ورديريد_بولك_وب": "mongomock_ng.collection.Collection.initialize_ordered_bulk_op",
    "مونجوموك_نج_كوليكتيون_كوليكتيون_ينيتياليز_ونورديريد_بولك_وب": "mongomock_ng.collection.Collection.initialize_unordered_bulk_op",
    "مونجوموك_نج_كوماند_كورسور_كوماند_كورسور": "mongomock_ng.command_cursor.CommandCursor",
    "مونجوموك_نج_كوماند_كورسور_كوماند_كورسور_أغلق": "mongomock_ng.command_cursor.CommandCursor.close",
    "مونجوموك_نج_كوماند_كورسور_كوماند_كورسور_التالي": "mongomock_ng.command_cursor.CommandCursor.next",
    "مونجوموك_نج_كوماند_كورسور_كوماند_كورسور_باتش_حجم": "mongomock_ng.command_cursor.CommandCursor.batch_size",
    "مونجوموك_نج_مونجو_كلينت_مونجو_كلينت": "mongomock_ng.mongo_client.MongoClient",
    "مونجوموك_نج_مونجو_كلينت_مونجو_كلينت_أسقط_داتاباس": "mongomock_ng.mongo_client.MongoClient.drop_database",
    "مونجوموك_نج_مونجو_كلينت_مونجو_كلينت_أغلق": "mongomock_ng.mongo_client.MongoClient.close",
    "مونجوموك_نج_مونجو_كلينت_مونجو_كلينت_اليف": "mongomock_ng.mongo_client.MongoClient.alive",
    "مونجوموك_نج_مونجو_كلينت_مونجو_كلينت_بدء_سيسيون": "mongomock_ng.mongo_client.MongoClient.start_session",
    "مونجوموك_نج_مونجو_كلينت_مونجو_كلينت_جلب_افتراضي_داتاباس": "mongomock_ng.mongo_client.MongoClient.get_default_database",
    "مونجوموك_نج_مونجو_كلينت_مونجو_كلينت_جلب_داتاباس": "mongomock_ng.mongo_client.MongoClient.get_database",
    "مونجوموك_نج_مونجو_كلينت_مونجو_كلينت_سيرفير_معلومات": "mongomock_ng.mongo_client.MongoClient.server_info",
    "مونجوموك_نج_مونجو_كلينت_مونجو_كلينت_قائمة_داتاباس_ناميس": "mongomock_ng.mongo_client.MongoClient.list_database_names",
    "مونجوموك_نج_نوت_يمبليمينتيد_ريس_فور_فيتور": "mongomock_ng.not_implemented.raise_for_feature",
    "مونجوموك_نج_نوت_يمبليمينتيد_وارن_عند_فيتور": "mongomock_ng.not_implemented.warn_on_feature",
    "مونجوموك_نج_نوت_يمبليمينتيد_يجنور_فيتور": "mongomock_ng.not_implemented.ignore_feature",
    "مونجوموك_نج_هيلبيرس_إلى_هاشابل": "mongomock_ng.helpers.to_hashable",
    "مونجوموك_نج_هيلبيرس_إلى_هاشابل_نتيجة": "mongomock_ng.helpers.ToHashableResult",
    "مونجوموك_نج_هيلبيرس_إنشاء_فهرس_قائمة": "mongomock_ng.helpers.create_index_list",
    "مونجوموك_نج_هيلبيرس_احذف_قيمة_حسب_دوت": "mongomock_ng.helpers.delete_value_by_dot",
    "مونجوموك_نج_هيلبيرس_باتش_تاريخ_ووقت_اوارينيس_ين_دوكومينت": "mongomock_ng.helpers.patch_datetime_awareness_in_document",
    "مونجوموك_نج_هيلبيرس_بارس_وري": "mongomock_ng.helpers.parse_uri",
    "مونجوموك_نج_هيلبيرس_برينت_ديبريكاتيون_وارنينج": "mongomock_ng.helpers.print_deprecation_warning",
    "مونجوموك_نج_هيلبيرس_جلب_قيمة_حسب_دوت": "mongomock_ng.helpers.get_value_by_dot",
    "مونجوموك_نج_هيلبيرس_جلب_كورينت_تيميستامب": "mongomock_ng.helpers.get_current_timestamp",
    "مونجوموك_نج_هيلبيرس_جين_فهرس_اسم": "mongomock_ng.helpers.gen_index_name",
    "مونجوموك_نج_هيلبيرس_ضبط_قيمة_حسب_دوت": "mongomock_ng.helpers.set_value_by_dot",
    "مونجوموك_نج_هيلبيرس_فيلدس_قائمة_إلى_قاموس": "mongomock_ng.helpers.fields_list_to_dict",
    "مونجوموك_نج_هيلبيرس_قسّم_هوستس": "mongomock_ng.helpers.split_hosts",
    "مونجوموك_نج_هيلبيرس_ماك_تاريخ_ووقت_تيميزون_اوار_ين_دوكومينت": "mongomock_ng.helpers.make_datetime_timezone_aware_in_document",
    "مونجوموك_نج_هيلبيرس_مونجودب_إلى_منطقي": "mongomock_ng.helpers.mongodb_to_bool",
    "مونجوموك_نج_هيلبيرس_هاشديكت": "mongomock_ng.helpers.hashdict",
    "مونجوموك_نج_هيلبيرس_هاشديكت_اسحب": "mongomock_ng.helpers.hashdict.pop",
    "مونجوموك_نج_هيلبيرس_هاشديكت_اسحب_عنصراً": "mongomock_ng.helpers.hashdict.popitem",
    "مونجوموك_نج_هيلبيرس_هاشديكت_امسح": "mongomock_ng.helpers.hashdict.clear",
    "مونجوموك_نج_هيلبيرس_هاشديكت_حدّث": "mongomock_ng.helpers.hashdict.update",
    "مونجوموك_نج_هيلبيرس_هاشديكت_ضبط_افتراضي": "mongomock_ng.helpers.hashdict.setdefault",
    "مونجوموك_نج_هيلبيرس_وارن_نوب": "mongomock_ng.helpers.warn_noop",
    "مونجوموك_نج_هيلبيرس_وتكنو": "mongomock_ng.helpers.utcnow",
    "مونجوموك_نج_وبجيكت_يد_وبجيكت_يد": "mongomock_ng.object_id.ObjectId",
}

MONGOMOCK_NG_CONSTS = {
    "مونجوموك_نج_سيرفير_فيرسيون": "mongomock_ng.SERVER_VERSION",
    "مونجوموك_نج_مونجو_كلينت_مونجو_كلينت_HOST": "mongomock_ng.mongo_client.MongoClient.HOST",
    "مونجوموك_نج_مونجو_كلينت_مونجو_كلينت_PORT": "mongomock_ng.mongo_client.MongoClient.PORT",
    "مونجوموك_نج_هيلبيرس_HAVE_بيمونجو": "mongomock_ng.helpers.HAVE_PYMONGO",
    "مونجوموك_نج_هيلبيرس_اسيندينج": "mongomock_ng.helpers.ASCENDING",
    "مونجوموك_نج_هيلبيرس_ديسيندينج": "mongomock_ng.helpers.DESCENDING",
}

IMPORT_MODULES = ['mongomock_ng', 'mongomock_ng.aggregate', 'mongomock_ng.codec_options', 'mongomock_ng.collection', 'mongomock_ng.command_cursor', 'mongomock_ng.database', 'mongomock_ng.filtering', 'mongomock_ng.geospatial', 'mongomock_ng.gridfs', 'mongomock_ng.helpers', 'mongomock_ng.mongo_client', 'mongomock_ng.not_implemented', 'mongomock_ng.object_id', 'mongomock_ng.patch', 'mongomock_ng.profiler', 'mongomock_ng.read_concern', 'mongomock_ng.read_preferences', 'mongomock_ng.session', 'mongomock_ng.store', 'mongomock_ng.thread', 'mongomock_ng.write_concern']
IMPORT_CHECK = r"(?<![\w.])(?:mongomock_ng)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MONGOMOCK_NG_HELP = [
    "# mongomock_ng - مكتبة mongomock_ng للغة APL",
]

_MONGOMOCK_NG_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mongomock_ng_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MONGOMOCK_NG_CONSTS:
        return MONGOMOCK_NG_CONSTS[word]
    if word in MONGOMOCK_NG_FUNCS:
        return MONGOMOCK_NG_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MONGOMOCK_NG_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MONGOMOCK_NG_TOKEN.sub(_mongomock_ng_replace, text)
