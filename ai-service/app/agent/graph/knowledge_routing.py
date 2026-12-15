import re


EXPLICIT_KNOWLEDGE_PREFIXES = (
    "知识库:",
    "知识库：",
    "kb:",
    "kb：",
)


EXPLICIT_KNOWLEDGE_SCOPES = (
    "知识库",
    "资料库",
    "文档库",
    "knowledge base",
    "内部资料",
    "上传文档",
    "上传的文档",
    "文档里",
    "文档中",
    "资料里",
    "资料中",
    "文件里",
    "文件中",
)


SMALL_TALK_INPUTS = {
    "hi",
    "hello",
    "hey",
    "你好",
    "您好",
    "嗨",
    "哈喽",
    "在吗",
    "在不在",
    "谢谢",
    "感谢",
    "ok",
    "好的",
    "你是谁",
    "你能做什么",
}


WEATHER_KEYWORDS = (
    "天气",
    "气温",
    "温度",
    "weather",
)


CURRENT_TIME_PATTERNS = (
    r"现在几点",
    r"当前时间",
    r"现在时间",
    r"今天几号",
    r"今天日期",
    r"当前日期",
    r"what time is it",
    r"current time",
    r"today'?s date",
)


CALCULATION_PATTERNS = (
    r"^(?:请)?(?:帮我)?(?:计算|算一下|算算)",
    r"(?:等于多少|结果是多少)[？?]?$",
    r"^\s*[-+]?\d+(?:\.\d+)?\s*[-+*/%^]\s*[-+]?\d+",
)


def normalize_user_input(user_input):
    if not isinstance(user_input, str):
        return ""

    return user_input.lower().strip()


def is_small_talk(text):
    normalized = text.strip(" 。.!！?？~～")
    return normalized in SMALL_TALK_INPUTS


def matches_any_pattern(text, patterns):
    for pattern in patterns:
        if re.search(pattern, text, flags=re.IGNORECASE):
            return True

    return False


def is_local_tool_request(text):
    if any(keyword in text for keyword in WEATHER_KEYWORDS):
        return True

    if matches_any_pattern(text, CURRENT_TIME_PATTERNS):
        return True

    if matches_any_pattern(text, CALCULATION_PATTERNS):
        return True

    return False


def should_use_knowledge_search(user_input):
    """知识问答页默认检索，明确的非知识库请求除外。"""
    text = normalize_user_input(user_input)

    if not text:
        return False

    if text.startswith(EXPLICIT_KNOWLEDGE_PREFIXES):
        return True

    if any(scope in text for scope in EXPLICIT_KNOWLEDGE_SCOPES):
        return True

    if is_small_talk(text):
        return False

    if is_local_tool_request(text):
        return False

    return True
