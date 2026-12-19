"""مولّد تلقائياً — مكتبة flask_resources لـ APL.

مكتبة flask_resources للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية flask_resources، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FLASK_RESOURCES_FUNCS = {
    "فلاسك_ريسورسز_إعداد_إعداد_اتر_قيمة": "flask_resources.config.ConfigAttrValue",
    "فلاسك_ريسورسز_إعداد_إعداد_اتر_قيمة_ريسولف": "flask_resources.config.ConfigAttrValue.resolve",
    "فلاسك_ريسورسز_إعداد_ريسولف_فروم_كونف": "flask_resources.config.resolve_from_conf",
    "فلاسك_ريسورسز_إعداد_فروم_كونف": "flask_resources.config.from_conf",
    "فلاسك_ريسورسز_بارسيرس_أساس_ريكويست_بارسير": "flask_resources.parsers.base.RequestParser",
    "فلاسك_ريسورسز_بارسيرس_أساس_ريكويست_بارسير_بارس": "flask_resources.parsers.base.RequestParser.parse",
    "فلاسك_ريسورسز_بارسيرس_أساس_ريكويست_بارسير_حمّل_بيانات": "flask_resources.parsers.base.RequestParser.load_data",
    "فلاسك_ريسورسز_بارسيرس_أساس_ريكويست_بارسير_ستشيما_فروم_قاموس": "flask_resources.parsers.base.RequestParser.schema_from_dict",
    "فلاسك_ريسورسز_بارسيرس_بودي_ريكويست_بودي_بارسير": "flask_resources.parsers.body.RequestBodyParser",
    "فلاسك_ريسورسز_بارسيرس_بودي_ريكويست_بودي_بارسير_بارس": "flask_resources.parsers.body.RequestBodyParser.parse",
    "فلاسك_ريسورسز_بارسيرس_ديكوراتورس_ريكويست_بارسير": "flask_resources.parsers.decorators.request_parser",
    "فلاسك_ريسورسز_بارسيرس_ديكوراتورس_ريكويست_بودي_بارسير": "flask_resources.parsers.decorators.request_body_parser",
    "فلاسك_ريسورسز_بارسيرس_ستشيما_أساس_قائمة_ستشيما": "flask_resources.parsers.schema.BaseListSchema",
    "فلاسك_ريسورسز_بارسيرس_ستشيما_أساس_قائمة_ستشيما_جلب_اجس": "flask_resources.parsers.schema.BaseListSchema.get_aggs",
    "فلاسك_ريسورسز_بارسيرس_ستشيما_أساس_قائمة_ستشيما_جلب_سورتينج_خيار": "flask_resources.parsers.schema.BaseListSchema.get_sorting_option",
    "فلاسك_ريسورسز_بارسيرس_ستشيما_أساس_قائمة_ستشيما_جلب_لينكس": "flask_resources.parsers.schema.BaseListSchema.get_links",
    "فلاسك_ريسورسز_بارسيرس_ستشيما_أساس_قائمة_ستشيما_جلب_هيتس": "flask_resources.parsers.schema.BaseListSchema.get_hits",
    "فلاسك_ريسورسز_بارسيرس_ستشيما_أساس_وبجيكت_ستشيما": "flask_resources.parsers.schema.BaseObjectSchema",
    "فلاسك_ريسورسز_بارسيرس_ستشيما_أساس_وبجيكت_ستشيما_فرّغ": "flask_resources.parsers.schema.BaseObjectSchema.dump",
    "فلاسك_ريسورسز_بارسيرس_ستشيما_مولتي_قاموس_ستشيما": "flask_resources.parsers.schema.MultiDictSchema",
    "فلاسك_ريسورسز_بارسيرس_ستشيما_مولتي_قاموس_ستشيما_سطّح_مولتيديكت": "flask_resources.parsers.schema.MultiDictSchema.flatten_multidict",
    "فلاسك_ريسورسز_بارسيرس_ستشيما_مولتي_قاموس_ستشيما_هل_قائمة_فيلد": "flask_resources.parsers.schema.MultiDictSchema.is_list_field",
    "فلاسك_ريسورسز_ديسيرياليزيرس_أساس_ديسيرياليزير_ميكسين": "flask_resources.deserializers.base.DeserializerMixin",
    "فلاسك_ريسورسز_ديسيرياليزيرس_أساس_ديسيرياليزير_ميكسين_ديسيرياليز": "flask_resources.deserializers.base.DeserializerMixin.deserialize",
    "فلاسك_ريسورسز_ديسيرياليزيرس_أساس_لودير_ميكسين": "flask_resources.deserializers.base.LoaderMixin",
    "فلاسك_ريسورسز_ديسيرياليزيرس_أساس_لودير_ميكسين_بر_حمّل": "flask_resources.deserializers.base.LoaderMixin.pre_load",
    "فلاسك_ريسورسز_ديسيرياليزيرس_أساس_لودير_ميكسين_بوست_حمّل": "flask_resources.deserializers.base.LoaderMixin.post_load",
    "فلاسك_ريسورسز_ديسيرياليزيرس_جسون_JSON_ديسيرياليزير": "flask_resources.deserializers.json.JSONDeserializer",
    "فلاسك_ريسورسز_ديسيرياليزيرس_جسون_JSON_ديسيرياليزير_ديسيرياليز": "flask_resources.deserializers.json.JSONDeserializer.deserialize",
    "فلاسك_ريسورسز_ريساورسيس_راوت": "flask_resources.resources.route",
    "فلاسك_ريسورسز_ريساورسيس_ريساورك": "flask_resources.resources.Resource",
    "فلاسك_ريسورسز_ريساورسيس_ريساورك_إعداد": "flask_resources.resources.ResourceConfig",
    "فلاسك_ريسورسز_ريساورسيس_ريساورك_إنشاء_بلويبرينت": "flask_resources.resources.Resource.create_blueprint",
    "فلاسك_ريسورسز_ريساورسيس_ريساورك_إنشاء_خطأ_هاندليرس": "flask_resources.resources.Resource.create_error_handlers",
    "فلاسك_ريسورسز_ريساورسيس_ريساورك_إنشاء_ورل_روليس": "flask_resources.resources.Resource.create_url_rules",
    "فلاسك_ريسورسز_ريساورسيس_ريساورك_اس_بلويبرينت": "flask_resources.resources.Resource.as_blueprint",
    "فلاسك_ريسورسز_ريسبونسيس_ريسبونس_هاندلير": "flask_resources.responses.ResponseHandler",
    "فلاسك_ريسورسز_ريسبونسيس_ريسبونس_هاندلير_2": "flask_resources.responses.response_handler",
    "فلاسك_ريسورسز_ريسبونسيس_ريسبونس_هاندلير_ماك_ريسبونس": "flask_resources.responses.ResponseHandler.make_response",
    "فلاسك_ريسورسز_ريسبونسيس_ريسبونس_هاندلير_ماك_هيديرس": "flask_resources.responses.ResponseHandler.make_headers",
    "فلاسك_ريسورسز_سيرياليزيرس_أساس_أساس_سيرياليزير": "flask_resources.serializers.base.BaseSerializer",
    "فلاسك_ريسورسز_سيرياليزيرس_أساس_أساس_سيرياليزير_ستشيما": "flask_resources.serializers.base.BaseSerializerSchema",
    "فلاسك_ريسورسز_سيرياليزيرس_أساس_أساس_سيرياليزير_ستشيما_بر_فرّغ_بيبيلين": "flask_resources.serializers.base.BaseSerializerSchema.pre_dump_pipeline",
    "فلاسك_ريسورسز_سيرياليزيرس_أساس_أساس_سيرياليزير_ستشيما_بوست_فرّغ_بيبيلين": "flask_resources.serializers.base.BaseSerializerSchema.post_dump_pipeline",
    "فلاسك_ريسورسز_سيرياليزيرس_أساس_أساس_سيرياليزير_سيرياليز_وبجيكت": "flask_resources.serializers.base.BaseSerializer.serialize_object",
    "فلاسك_ريسورسز_سيرياليزيرس_أساس_أساس_سيرياليزير_سيرياليز_وبجيكت_قائمة": "flask_resources.serializers.base.BaseSerializer.serialize_object_list",
    "فلاسك_ريسورسز_سيرياليزيرس_أساس_دومبير_ميكسين": "flask_resources.serializers.base.DumperMixin",
    "فلاسك_ريسورسز_سيرياليزيرس_أساس_دومبير_ميكسين_بر_فرّغ": "flask_resources.serializers.base.DumperMixin.pre_dump",
    "فلاسك_ريسورسز_سيرياليزيرس_أساس_دومبير_ميكسين_بوست_فرّغ": "flask_resources.serializers.base.DumperMixin.post_dump",
    "فلاسك_ريسورسز_سيرياليزيرس_أساس_مارشمالو_سيرياليزير": "flask_resources.serializers.base.MarshmallowSerializer",
    "فلاسك_ريسورسز_سيرياليزيرس_أساس_مارشمالو_سيرياليزير_سيرياليز_وبجيكت": "flask_resources.serializers.base.MarshmallowSerializer.serialize_object",
    "فلاسك_ريسورسز_سيرياليزيرس_أساس_مارشمالو_سيرياليزير_سيرياليز_وبجيكت_قائمة": "flask_resources.serializers.base.MarshmallowSerializer.serialize_object_list",
    "فلاسك_ريسورسز_سيرياليزيرس_أساس_مارشمالو_سيرياليزير_فرّغ_قائمة": "flask_resources.serializers.base.MarshmallowSerializer.dump_list",
    "فلاسك_ريسورسز_سيرياليزيرس_أساس_مارشمالو_سيرياليزير_فرّغ_وبج": "flask_resources.serializers.base.MarshmallowSerializer.dump_obj",
    "فلاسك_ريسورسز_سيرياليزيرس_جسون_JSON_سيرياليزير": "flask_resources.serializers.json.JSONSerializer",
    "فلاسك_ريسورسز_سيرياليزيرس_جسون_JSON_سيرياليزير_سيرياليز_وبجيكت": "flask_resources.serializers.json.JSONSerializer.serialize_object",
    "فلاسك_ريسورسز_سيرياليزيرس_جسون_JSON_سيرياليزير_سيرياليز_وبجيكت_قائمة": "flask_resources.serializers.json.JSONSerializer.serialize_object_list",
    "فلاسك_ريسورسز_سيرياليزيرس_جسون_JSON_ينكودير": "flask_resources.serializers.json.JSONEncoder",
    "فلاسك_ريسورسز_سيرياليزيرس_جسون_JSON_ينكودير_افتراضي": "flask_resources.serializers.json.JSONEncoder.default",
    "فلاسك_ريسورسز_سيرياليزيرس_جسون_فلاسك_ريكويست_خيارات": "flask_resources.serializers.json.flask_request_options",
    "فلاسك_ريسورسز_سيرياليزيرس_سيمبل_سيمبل_سيرياليزير": "flask_resources.serializers.simple.SimpleSerializer",
    "فلاسك_ريسورسز_سيرياليزيرس_سيمبل_سيمبل_سيرياليزير_سيرياليز_وبجيكت": "flask_resources.serializers.simple.SimpleSerializer.serialize_object",
    "فلاسك_ريسورسز_سيرياليزيرس_سيمبل_سيمبل_سيرياليزير_سيرياليز_وبجيكت_قائمة": "flask_resources.serializers.simple.SimpleSerializer.serialize_object_list",
    "فلاسك_ريسورسز_سيرياليزيرس_كسف_CSV_سيرياليزير": "flask_resources.serializers.csv.CSVSerializer",
    "فلاسك_ريسورسز_سيرياليزيرس_كسف_CSV_سيرياليزير_بروسيس_قاموس": "flask_resources.serializers.csv.CSVSerializer.process_dict",
    "فلاسك_ريسورسز_سيرياليزيرس_كسف_CSV_سيرياليزير_سيرياليز_وبجيكت": "flask_resources.serializers.csv.CSVSerializer.serialize_object",
    "فلاسك_ريسورسز_سيرياليزيرس_كسف_CSV_سيرياليزير_سيرياليز_وبجيكت_قائمة": "flask_resources.serializers.csv.CSVSerializer.serialize_object_list",
    "فلاسك_ريسورسز_سيرياليزيرس_كسف_CSV_سيرياليزير_مفتاح_ين_فيلد": "flask_resources.serializers.csv.CSVSerializer.key_in_field",
    "فلاسك_ريسورسز_سيرياليزيرس_كسف_CSV_سيرياليزير_هل_فيلد_ينكلوديد": "flask_resources.serializers.csv.CSVSerializer.is_field_included",
    "فلاسك_ريسورسز_سيرياليزيرس_كسف_سطر": "flask_resources.serializers.csv.Line",
    "فلاسك_ريسورسز_سيرياليزيرس_كسف_سطر_اقرأ": "flask_resources.serializers.csv.Line.read",
    "فلاسك_ريسورسز_سيرياليزيرس_كسف_سطر_اكتب": "flask_resources.serializers.csv.Line.write",
    "فلاسك_ريسورسز_كونتيكست_ريساورك_ريكويست_كتكس": "flask_resources.context.ResourceRequestCtx",
    "فلاسك_ريسورسز_كونتيكست_ريساورك_ريكويست_كتكس_حدّث": "flask_resources.context.ResourceRequestCtx.update",
    "فلاسك_ريسورسز_كونتينت_نيجوتياتيون_كونتينت_نيجوتياتور": "flask_resources.content_negotiation.ContentNegotiator",
    "فلاسك_ريسورسز_كونتينت_نيجوتياتيون_كونتينت_نيجوتياتور_طابق": "flask_resources.content_negotiation.ContentNegotiator.match",
    "فلاسك_ريسورسز_كونتينت_نيجوتياتيون_كونتينت_نيجوتياتور_طابق_حسب_اكسيبت": "flask_resources.content_negotiation.ContentNegotiator.match_by_accept",
    "فلاسك_ريسورسز_كونتينت_نيجوتياتيون_كونتينت_نيجوتياتور_طابق_حسب_فورمات": "flask_resources.content_negotiation.ContentNegotiator.match_by_format",
    "فلاسك_ريسورسز_كونتينت_نيجوتياتيون_ويث_كونتينت_نيجوتياتيون": "flask_resources.content_negotiation.with_content_negotiation",
    "فلاسك_ريسورسز_يرورس_MIME_نوع_استثناء": "flask_resources.errors.MIMETypeException",
    "فلاسك_ريسورسز_يرورس_MIME_نوع_نوت_اكسيبتيد": "flask_resources.errors.MIMETypeNotAccepted",
    "فلاسك_ريسورسز_يرورس_إنشاء_خطأ_هاندلير": "flask_resources.errors.create_error_handler",
    "فلاسك_ريسورسز_يرورس_هتبجسون_استثناء": "flask_resources.errors.HTTPJSONException",
    "فلاسك_ريسورسز_يرورس_هتبجسون_استثناء_جلب_بودي": "flask_resources.errors.HTTPJSONException.get_body",
    "فلاسك_ريسورسز_يرورس_هتبجسون_استثناء_جلب_ديسكريبتيون": "flask_resources.errors.HTTPJSONException.get_description",
    "فلاسك_ريسورسز_يرورس_هتبجسون_استثناء_جلب_هيديرس": "flask_resources.errors.HTTPJSONException.get_headers",
    "فلاسك_ريسورسز_يرورس_هتبجسون_استثناء_جلب_يرورس": "flask_resources.errors.HTTPJSONException.get_errors",
    "فلاسك_ريسورسز_يرورس_ينفاليد_كونتينت_نوع": "flask_resources.errors.InvalidContentType",
}

FLASK_RESOURCES_CONSTS = {
    "فلاسك_ريسورسز_بارسيرس_ستشيما_استثناء": "flask_resources.parsers.schema.EXCLUDE",
}

IMPORT_MODULES = ['flask_resources', 'flask_resources.config', 'flask_resources.content_negotiation', 'flask_resources.context', 'flask_resources.deserializers.base', 'flask_resources.deserializers.json', 'flask_resources.errors', 'flask_resources.parsers.base', 'flask_resources.parsers.body', 'flask_resources.parsers.decorators', 'flask_resources.parsers.schema', 'flask_resources.resources', 'flask_resources.responses', 'flask_resources.serializers.base', 'flask_resources.serializers.csv', 'flask_resources.serializers.json', 'flask_resources.serializers.simple']
IMPORT_CHECK = r"(?<![\w.])(?:flask_resources)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FLASK_RESOURCES_HELP = [
    "# flask_resources - مكتبة flask_resources للغة APL",
]

_FLASK_RESOURCES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _flask_resources_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FLASK_RESOURCES_CONSTS:
        return FLASK_RESOURCES_CONSTS[word]
    if word in FLASK_RESOURCES_FUNCS:
        return FLASK_RESOURCES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FLASK_RESOURCES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FLASK_RESOURCES_TOKEN.sub(_flask_resources_replace, text)
