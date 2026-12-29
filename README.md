Last updated: 2026-12-19

# مكتبة flask_resources للغة APL

مكتبة flask_resources للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `flask_resources`.

## التثبيت

```
عمار مكتبة تحميل flask_resources
```

أو من داخل مشروعك:

```apl
استورد flask_resources
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `flask_resources`، فلازم تكون متسطبة:

```
pip install flask-resources
```

## الكلمات اللي بتضيفها

**89 عنصراً عربياً** (الدوال: 88، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فلاسك_ريسورسز_إعداد_إعداد_اتر_قيمة` | `flask_resources.config.ConfigAttrValue` | دالة |
| `فلاسك_ريسورسز_إعداد_إعداد_اتر_قيمة_ريسولف` | `flask_resources.config.ConfigAttrValue.resolve` | دالة |
| `فلاسك_ريسورسز_إعداد_ريسولف_فروم_كونف` | `flask_resources.config.resolve_from_conf` | دالة |
| `فلاسك_ريسورسز_إعداد_فروم_كونف` | `flask_resources.config.from_conf` | دالة |
| `فلاسك_ريسورسز_بارسيرس_أساس_ريكويست_بارسير` | `flask_resources.parsers.base.RequestParser` | دالة |
| `فلاسك_ريسورسز_بارسيرس_أساس_ريكويست_بارسير_بارس` | `flask_resources.parsers.base.RequestParser.parse` | دالة |
| `فلاسك_ريسورسز_بارسيرس_أساس_ريكويست_بارسير_حمّل_بيانات` | `flask_resources.parsers.base.RequestParser.load_data` | دالة |
| `فلاسك_ريسورسز_بارسيرس_أساس_ريكويست_بارسير_ستشيما_فروم_قاموس` | `flask_resources.parsers.base.RequestParser.schema_from_dict` | دالة |
| `فلاسك_ريسورسز_بارسيرس_بودي_ريكويست_بودي_بارسير` | `flask_resources.parsers.body.RequestBodyParser` | دالة |
| `فلاسك_ريسورسز_بارسيرس_بودي_ريكويست_بودي_بارسير_بارس` | `flask_resources.parsers.body.RequestBodyParser.parse` | دالة |
| `فلاسك_ريسورسز_بارسيرس_ديكوراتورس_ريكويست_بارسير` | `flask_resources.parsers.decorators.request_parser` | دالة |
| `فلاسك_ريسورسز_بارسيرس_ديكوراتورس_ريكويست_بودي_بارسير` | `flask_resources.parsers.decorators.request_body_parser` | دالة |
| `فلاسك_ريسورسز_بارسيرس_ستشيما_أساس_قائمة_ستشيما` | `flask_resources.parsers.schema.BaseListSchema` | دالة |
| `فلاسك_ريسورسز_بارسيرس_ستشيما_أساس_قائمة_ستشيما_جلب_اجس` | `flask_resources.parsers.schema.BaseListSchema.get_aggs` | دالة |
| `فلاسك_ريسورسز_بارسيرس_ستشيما_أساس_قائمة_ستشيما_جلب_سورتينج_خيار` | `flask_resources.parsers.schema.BaseListSchema.get_sorting_option` | دالة |
| `فلاسك_ريسورسز_بارسيرس_ستشيما_أساس_قائمة_ستشيما_جلب_لينكس` | `flask_resources.parsers.schema.BaseListSchema.get_links` | دالة |
| `فلاسك_ريسورسز_بارسيرس_ستشيما_أساس_قائمة_ستشيما_جلب_هيتس` | `flask_resources.parsers.schema.BaseListSchema.get_hits` | دالة |
| `فلاسك_ريسورسز_بارسيرس_ستشيما_أساس_وبجيكت_ستشيما` | `flask_resources.parsers.schema.BaseObjectSchema` | دالة |
| `فلاسك_ريسورسز_بارسيرس_ستشيما_أساس_وبجيكت_ستشيما_فرّغ` | `flask_resources.parsers.schema.BaseObjectSchema.dump` | دالة |
| `فلاسك_ريسورسز_بارسيرس_ستشيما_مولتي_قاموس_ستشيما` | `flask_resources.parsers.schema.MultiDictSchema` | دالة |
| `فلاسك_ريسورسز_بارسيرس_ستشيما_مولتي_قاموس_ستشيما_سطّح_مولتيديكت` | `flask_resources.parsers.schema.MultiDictSchema.flatten_multidict` | دالة |
| `فلاسك_ريسورسز_بارسيرس_ستشيما_مولتي_قاموس_ستشيما_هل_قائمة_فيلد` | `flask_resources.parsers.schema.MultiDictSchema.is_list_field` | دالة |
| `فلاسك_ريسورسز_ديسيرياليزيرس_أساس_ديسيرياليزير_ميكسين` | `flask_resources.deserializers.base.DeserializerMixin` | دالة |
| `فلاسك_ريسورسز_ديسيرياليزيرس_أساس_ديسيرياليزير_ميكسين_ديسيرياليز` | `flask_resources.deserializers.base.DeserializerMixin.deserialize` | دالة |
| `فلاسك_ريسورسز_ديسيرياليزيرس_أساس_لودير_ميكسين` | `flask_resources.deserializers.base.LoaderMixin` | دالة |
| `فلاسك_ريسورسز_ديسيرياليزيرس_أساس_لودير_ميكسين_بر_حمّل` | `flask_resources.deserializers.base.LoaderMixin.pre_load` | دالة |
| `فلاسك_ريسورسز_ديسيرياليزيرس_أساس_لودير_ميكسين_بوست_حمّل` | `flask_resources.deserializers.base.LoaderMixin.post_load` | دالة |
| `فلاسك_ريسورسز_ديسيرياليزيرس_جسون_JSON_ديسيرياليزير` | `flask_resources.deserializers.json.JSONDeserializer` | دالة |
| `فلاسك_ريسورسز_ديسيرياليزيرس_جسون_JSON_ديسيرياليزير_ديسيرياليز` | `flask_resources.deserializers.json.JSONDeserializer.deserialize` | دالة |
| `فلاسك_ريسورسز_ريساورسيس_راوت` | `flask_resources.resources.route` | دالة |
| `فلاسك_ريسورسز_ريساورسيس_ريساورك` | `flask_resources.resources.Resource` | دالة |
| `فلاسك_ريسورسز_ريساورسيس_ريساورك_إعداد` | `flask_resources.resources.ResourceConfig` | دالة |
| `فلاسك_ريسورسز_ريساورسيس_ريساورك_إنشاء_بلويبرينت` | `flask_resources.resources.Resource.create_blueprint` | دالة |
| `فلاسك_ريسورسز_ريساورسيس_ريساورك_إنشاء_خطأ_هاندليرس` | `flask_resources.resources.Resource.create_error_handlers` | دالة |
| `فلاسك_ريسورسز_ريساورسيس_ريساورك_إنشاء_ورل_روليس` | `flask_resources.resources.Resource.create_url_rules` | دالة |
| `فلاسك_ريسورسز_ريساورسيس_ريساورك_اس_بلويبرينت` | `flask_resources.resources.Resource.as_blueprint` | دالة |
| `فلاسك_ريسورسز_ريسبونسيس_ريسبونس_هاندلير` | `flask_resources.responses.ResponseHandler` | دالة |
| `فلاسك_ريسورسز_ريسبونسيس_ريسبونس_هاندلير_2` | `flask_resources.responses.response_handler` | دالة |
| `فلاسك_ريسورسز_ريسبونسيس_ريسبونس_هاندلير_ماك_ريسبونس` | `flask_resources.responses.ResponseHandler.make_response` | دالة |
| `فلاسك_ريسورسز_ريسبونسيس_ريسبونس_هاندلير_ماك_هيديرس` | `flask_resources.responses.ResponseHandler.make_headers` | دالة |
| `فلاسك_ريسورسز_سيرياليزيرس_أساس_أساس_سيرياليزير` | `flask_resources.serializers.base.BaseSerializer` | دالة |
| `فلاسك_ريسورسز_سيرياليزيرس_أساس_أساس_سيرياليزير_ستشيما` | `flask_resources.serializers.base.BaseSerializerSchema` | دالة |
| `فلاسك_ريسورسز_سيرياليزيرس_أساس_أساس_سيرياليزير_ستشيما_بر_فرّغ_بيبيلين` | `flask_resources.serializers.base.BaseSerializerSchema.pre_dump_pipeline` | دالة |
| `فلاسك_ريسورسز_سيرياليزيرس_أساس_أساس_سيرياليزير_ستشيما_بوست_فرّغ_بيبيلين` | `flask_resources.serializers.base.BaseSerializerSchema.post_dump_pipeline` | دالة |
| `فلاسك_ريسورسز_سيرياليزيرس_أساس_أساس_سيرياليزير_سيرياليز_وبجيكت` | `flask_resources.serializers.base.BaseSerializer.serialize_object` | دالة |
| `فلاسك_ريسورسز_سيرياليزيرس_أساس_أساس_سيرياليزير_سيرياليز_وبجيكت_قائمة` | `flask_resources.serializers.base.BaseSerializer.serialize_object_list` | دالة |
| `فلاسك_ريسورسز_سيرياليزيرس_أساس_دومبير_ميكسين` | `flask_resources.serializers.base.DumperMixin` | دالة |
| `فلاسك_ريسورسز_سيرياليزيرس_أساس_دومبير_ميكسين_بر_فرّغ` | `flask_resources.serializers.base.DumperMixin.pre_dump` | دالة |
| `فلاسك_ريسورسز_سيرياليزيرس_أساس_دومبير_ميكسين_بوست_فرّغ` | `flask_resources.serializers.base.DumperMixin.post_dump` | دالة |
| `فلاسك_ريسورسز_سيرياليزيرس_أساس_مارشمالو_سيرياليزير` | `flask_resources.serializers.base.MarshmallowSerializer` | دالة |
| `فلاسك_ريسورسز_سيرياليزيرس_أساس_مارشمالو_سيرياليزير_سيرياليز_وبجيكت` | `flask_resources.serializers.base.MarshmallowSerializer.serialize_object` | دالة |
| `فلاسك_ريسورسز_سيرياليزيرس_أساس_مارشمالو_سيرياليزير_سيرياليز_وبجيكت_قائمة` | `flask_resources.serializers.base.MarshmallowSerializer.serialize_object_list` | دالة |
| `فلاسك_ريسورسز_سيرياليزيرس_أساس_مارشمالو_سيرياليزير_فرّغ_قائمة` | `flask_resources.serializers.base.MarshmallowSerializer.dump_list` | دالة |
| `فلاسك_ريسورسز_سيرياليزيرس_أساس_مارشمالو_سيرياليزير_فرّغ_وبج` | `flask_resources.serializers.base.MarshmallowSerializer.dump_obj` | دالة |
| `فلاسك_ريسورسز_سيرياليزيرس_جسون_JSON_سيرياليزير` | `flask_resources.serializers.json.JSONSerializer` | دالة |
| `فلاسك_ريسورسز_سيرياليزيرس_جسون_JSON_سيرياليزير_سيرياليز_وبجيكت` | `flask_resources.serializers.json.JSONSerializer.serialize_object` | دالة |
| `فلاسك_ريسورسز_سيرياليزيرس_جسون_JSON_سيرياليزير_سيرياليز_وبجيكت_قائمة` | `flask_resources.serializers.json.JSONSerializer.serialize_object_list` | دالة |
| `فلاسك_ريسورسز_سيرياليزيرس_جسون_JSON_ينكودير` | `flask_resources.serializers.json.JSONEncoder` | دالة |
| `فلاسك_ريسورسز_سيرياليزيرس_جسون_JSON_ينكودير_افتراضي` | `flask_resources.serializers.json.JSONEncoder.default` | دالة |
| `فلاسك_ريسورسز_سيرياليزيرس_جسون_فلاسك_ريكويست_خيارات` | `flask_resources.serializers.json.flask_request_options` | دالة |
| `فلاسك_ريسورسز_سيرياليزيرس_سيمبل_سيمبل_سيرياليزير` | `flask_resources.serializers.simple.SimpleSerializer` | دالة |
| `فلاسك_ريسورسز_سيرياليزيرس_سيمبل_سيمبل_سيرياليزير_سيرياليز_وبجيكت` | `flask_resources.serializers.simple.SimpleSerializer.serialize_object` | دالة |
| `فلاسك_ريسورسز_سيرياليزيرس_سيمبل_سيمبل_سيرياليزير_سيرياليز_وبجيكت_قائمة` | `flask_resources.serializers.simple.SimpleSerializer.serialize_object_list` | دالة |
| `فلاسك_ريسورسز_سيرياليزيرس_كسف_CSV_سيرياليزير` | `flask_resources.serializers.csv.CSVSerializer` | دالة |
| `فلاسك_ريسورسز_سيرياليزيرس_كسف_CSV_سيرياليزير_بروسيس_قاموس` | `flask_resources.serializers.csv.CSVSerializer.process_dict` | دالة |
| `فلاسك_ريسورسز_سيرياليزيرس_كسف_CSV_سيرياليزير_سيرياليز_وبجيكت` | `flask_resources.serializers.csv.CSVSerializer.serialize_object` | دالة |
| `فلاسك_ريسورسز_سيرياليزيرس_كسف_CSV_سيرياليزير_سيرياليز_وبجيكت_قائمة` | `flask_resources.serializers.csv.CSVSerializer.serialize_object_list` | دالة |
| `فلاسك_ريسورسز_سيرياليزيرس_كسف_CSV_سيرياليزير_مفتاح_ين_فيلد` | `flask_resources.serializers.csv.CSVSerializer.key_in_field` | دالة |
| `فلاسك_ريسورسز_سيرياليزيرس_كسف_CSV_سيرياليزير_هل_فيلد_ينكلوديد` | `flask_resources.serializers.csv.CSVSerializer.is_field_included` | دالة |
| `فلاسك_ريسورسز_سيرياليزيرس_كسف_سطر` | `flask_resources.serializers.csv.Line` | دالة |
| `فلاسك_ريسورسز_سيرياليزيرس_كسف_سطر_اقرأ` | `flask_resources.serializers.csv.Line.read` | دالة |
| `فلاسك_ريسورسز_سيرياليزيرس_كسف_سطر_اكتب` | `flask_resources.serializers.csv.Line.write` | دالة |
| `فلاسك_ريسورسز_كونتيكست_ريساورك_ريكويست_كتكس` | `flask_resources.context.ResourceRequestCtx` | دالة |
| `فلاسك_ريسورسز_كونتيكست_ريساورك_ريكويست_كتكس_حدّث` | `flask_resources.context.ResourceRequestCtx.update` | دالة |
| `فلاسك_ريسورسز_كونتينت_نيجوتياتيون_كونتينت_نيجوتياتور` | `flask_resources.content_negotiation.ContentNegotiator` | دالة |
| `فلاسك_ريسورسز_كونتينت_نيجوتياتيون_كونتينت_نيجوتياتور_طابق` | `flask_resources.content_negotiation.ContentNegotiator.match` | دالة |
| `فلاسك_ريسورسز_كونتينت_نيجوتياتيون_كونتينت_نيجوتياتور_طابق_حسب_اكسيبت` | `flask_resources.content_negotiation.ContentNegotiator.match_by_accept` | دالة |
| `فلاسك_ريسورسز_كونتينت_نيجوتياتيون_كونتينت_نيجوتياتور_طابق_حسب_فورمات` | `flask_resources.content_negotiation.ContentNegotiator.match_by_format` | دالة |
| `فلاسك_ريسورسز_كونتينت_نيجوتياتيون_ويث_كونتينت_نيجوتياتيون` | `flask_resources.content_negotiation.with_content_negotiation` | دالة |
| `فلاسك_ريسورسز_يرورس_MIME_نوع_استثناء` | `flask_resources.errors.MIMETypeException` | دالة |
| `فلاسك_ريسورسز_يرورس_MIME_نوع_نوت_اكسيبتيد` | `flask_resources.errors.MIMETypeNotAccepted` | دالة |
| `فلاسك_ريسورسز_يرورس_إنشاء_خطأ_هاندلير` | `flask_resources.errors.create_error_handler` | دالة |
| `فلاسك_ريسورسز_يرورس_هتبجسون_استثناء` | `flask_resources.errors.HTTPJSONException` | دالة |
| `فلاسك_ريسورسز_يرورس_هتبجسون_استثناء_جلب_بودي` | `flask_resources.errors.HTTPJSONException.get_body` | دالة |
| `فلاسك_ريسورسز_يرورس_هتبجسون_استثناء_جلب_ديسكريبتيون` | `flask_resources.errors.HTTPJSONException.get_description` | دالة |
| `فلاسك_ريسورسز_يرورس_هتبجسون_استثناء_جلب_هيديرس` | `flask_resources.errors.HTTPJSONException.get_headers` | دالة |
| `فلاسك_ريسورسز_يرورس_هتبجسون_استثناء_جلب_يرورس` | `flask_resources.errors.HTTPJSONException.get_errors` | دالة |
| `فلاسك_ريسورسز_يرورس_ينفاليد_كونتينت_نوع` | `flask_resources.errors.InvalidContentType` | دالة |
| `فلاسك_ريسورسز_بارسيرس_ستشيما_استثناء` | `flask_resources.parsers.schema.EXCLUDE` | ثابت |
