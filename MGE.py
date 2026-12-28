import streamlit as st
import requests
import os
import re
import time
from urllib.parse import quote

# ======================================================
# MGE - الموسوعة التاريخية الكبرى
# ======================================================

st.set_page_config(
    page_title="MGE - الموسوعة التاريخية الكبرى",
    page_icon="🏛️",
    layout="centered"
)

GROQ_URL = "https://api.groq.com/openai/v1/chat/completions"
GROQ_MODEL = "openai/gpt-oss-120b"

HEADERS = {
    "User-Agent": "MGE-Historical-Research/3.0",
    "Accept": "application/json"
}

# ======================================================
# التصميم
# ======================================================

st.markdown("""
<style>
.stApp {
    background-color: #090909;
    color: #ffffff;
}

header[data-testid="stHeader"] {
    background-color: #090909;
}

.block-container {
    max-width: 900px !important;
    width: 100% !important;
    margin-left: auto !important;
    margin-right: auto !important;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

[data-testid="stMainBlockContainer"] {
    max-width: 900px !important;
}

div[data-testid="stChatMessage"] {
    width: 100% !important;
    max-width: 100% !important;
    display: block !important;
}

div[data-testid="stChatMessage"] table {
    display: block !important;
    width: 100% !important;
    max-width: 100% !important;
    overflow-wrap: anywhere !important;
    white-space: normal !important;
}

div[data-testid="stChatMessage"] td,
div[data-testid="stChatMessage"] th {
    white-space: normal !important;
    overflow-wrap: anywhere !important;
    word-break: normal !important;
}

div[data-testid="stChatMessage"] pre,
div[data-testid="stChatMessage"] code {
    max-width: 100% !important;
    white-space: pre-wrap !important;
    overflow-wrap: anywhere !important;
}

[data-testid="stHorizontalBlock"] {
    flex-wrap: wrap !important;
}

.main-title {
    color: #D4AF37;
    text-align: center;
    font-size: 45px;
    font-weight: 900;
    margin-bottom: 5px;
}

.subtitle {
    color: #FFFFFF;
    text-align: center;
    font-size: 20px;
    margin-bottom: 30px;
}

div[data-testid="stChatInput"] {
    background-color: #FFFFFF !important;
    border: 2px solid #D4AF37 !important;
    border-radius: 13px !important;
}

div[data-testid="stChatInput"] textarea {
    color: #111111 !important;
    background-color: #FFFFFF !important;
    font-size: 21px !important;
    font-weight: 600 !important;
    caret-color: #111111 !important;
    -webkit-text-fill-color: #111111 !important;
}

div[data-testid="stChatInput"] textarea::placeholder {
    color: #555555 !important;
    -webkit-text-fill-color: #555555 !important;
    opacity: 1 !important;
}

div[data-testid="stChatInput"] button {
    color: #111111 !important;
}

div[data-testid="stChatMessage"] {
    background-color: #151515 !important;
    border: 1px solid #51451f;
    border-radius: 15px;
    padding: 20px;
    margin-bottom: 18px;
}

div[data-testid="stChatMessage"] p,
div[data-testid="stChatMessage"] li,
div[data-testid="stChatMessage"] span {
    color: #FFFFFF !important;
    font-size: 23px !important;
    line-height: 2 !important;
}

div[data-testid="stChatMessage"] h1,
div[data-testid="stChatMessage"] h2,
div[data-testid="stChatMessage"] h3,
div[data-testid="stChatMessage"] h4 {
    color: #D4AF37 !important;
    font-weight: 900 !important;
    line-height: 1.7 !important;
}

div[data-testid="stChatMessage"] h1 {
    font-size: 34px !important;
}

div[data-testid="stChatMessage"] h2 {
    font-size: 30px !important;
}

div[data-testid="stChatMessage"] h3 {
    font-size: 27px !important;
}

div[data-testid="stChatMessage"] table {
    width: 100% !important;
    border-collapse: collapse !important;
    margin: 18px 0 !important;
}

div[data-testid="stChatMessage"] th {
    background-color: #493B17 !important;
    color: #FFFFFF !important;
    font-size: 21px !important;
    padding: 14px !important;
    border: 1px solid #806724 !important;
}

div[data-testid="stChatMessage"] td {
    background-color: #171717 !important;
    color: #FFFFFF !important;
    font-size: 20px !important;
    padding: 14px !important;
    border: 1px solid #51451f !important;
}

div[data-testid="stChatMessage"] a {
    color: #E7C65B !important;
    font-size: 19px !important;
}

div[data-testid="stChatMessage"] ul,
div[data-testid="stChatMessage"] ol {
    padding-right: 30px !important;
}

[data-testid="stSidebar"] {
    background-color: #111111;
    border-left: 1px solid #5C4A1B;
}

[data-testid="stSidebar"] * {
    color: #FFFFFF;
}

.stButton button {
    background-color: #B8942E;
    color: #000000;
    border: none;
    border-radius: 9px;
    font-weight: bold;
    min-height: 40px;
}

.stButton button:hover {
    background-color: #E0BD54;
    color: #000000;
}

.footer {
    text-align: center;
    color: #FFFFFF;
    font-size: 19px;
    margin-top: 45px;
    padding: 22px;
    border-top: 1px solid #806724;
}

hr {
    border-color: #6C5620;
}

@media screen and (max-width: 768px) {

    .block-container {
        max-width: 100% !important;
        padding: 1rem 0.65rem 6rem 0.65rem !important;
    }

    .main-title {
        font-size: 30px !important;
        margin-top: 0.2rem !important;
    }

    .subtitle {
        font-size: 16px !important;
        margin-bottom: 18px !important;
    }

    div[data-testid="stChatMessage"] {
        padding: 10px 8px !important;
        margin-bottom: 12px !important;
        border-radius: 12px !important;
    }

    div[data-testid="stChatMessage"] p,
    div[data-testid="stChatMessage"] li,
    div[data-testid="stChatMessage"] span {
        font-size: 16px !important;
        line-height: 1.85 !important;
        overflow-wrap: anywhere !important;
    }

    div[data-testid="stChatMessage"] h1 {
        font-size: 25px !important;
    }

    div[data-testid="stChatMessage"] h2 {
        font-size: 22px !important;
    }

    div[data-testid="stChatMessage"] h3,
    div[data-testid="stChatMessage"] h4 {
        font-size: 19px !important;
    }

    div[data-testid="stChatMessage"] th,
    div[data-testid="stChatMessage"] td {
        font-size: 14px !important;
        padding: 8px !important;
    }

    div[data-testid="stChatMessage"] table {
        display: block !important;
        width: 100% !important;
        overflow-x: hidden !important;
        white-space: normal !important;
        overflow-wrap: anywhere !important;
    }

    div[data-testid="stChatInput"] {
        width: 100% !important;
        padding: 0.35rem !important;
        background: #090909 !important;
        z-index: 999 !important;
    }

    div[data-testid="stChatInput"] textarea {
        font-size: 16px !important;
    }

    [data-testid="stSidebar"] {
        min-width: 82vw !important;
        max-width: 82vw !important;
    }

    .stButton button {
        min-height: 44px !important;
        font-size: 15px !important;
    }
}
</style>
""", unsafe_allow_html=True)

# ======================================================
# العنوان
# ======================================================

st.markdown(
    '<div class="main-title">🏛️ MGE</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">الموسوعة التاريخية الكبرى</div>',
    unsafe_allow_html=True
)

# ======================================================
# مفتاح API
# ======================================================

def get_api_key():

    key = os.environ.get("GROQ_API_KEY", "").strip()

    if key:
        return key

    try:
        return str(
            st.secrets.get("GROQ_API_KEY", "")
        ).strip()

    except Exception:
        return ""


# ======================================================
# المحادثات
# ======================================================

if "conversations" not in st.session_state:
    st.session_state.conversations = {}

if "current_chat" not in st.session_state:
    st.session_state.current_chat = None

if "delete_target" not in st.session_state:
    st.session_state.delete_target = None

if "search_errors" not in st.session_state:
    st.session_state.search_errors = {}


# ======================================================
# إنشاء محادثة
# ======================================================

def create_chat():

    chat_id = str(time.time_ns())

    st.session_state.conversations[chat_id] = {
        "title": "محادثة جديدة",
        "messages": [],
        "created": time.time()
    }

    st.session_state.current_chat = chat_id


# ======================================================
# حذف محادثة
# ======================================================

def delete_chat(chat_id):

    if chat_id in st.session_state.conversations:
        del st.session_state.conversations[chat_id]

    if chat_id in st.session_state.search_errors:
        del st.session_state.search_errors[chat_id]

    if st.session_state.current_chat == chat_id:
        st.session_state.current_chat = None

    st.session_state.delete_target = None


# ======================================================
# المحادثة الحالية
# ======================================================

def get_current_chat():

    chat_id = st.session_state.current_chat

    if chat_id in st.session_state.conversations:
        return st.session_state.conversations[chat_id]

    return None


# ======================================================
# الشريط الجانبي
# ======================================================

with st.sidebar:

    st.markdown("## 🏛️ MGE")

    if st.button(
        "＋ محادثة جديدة",
        use_container_width=True
    ):
        create_chat()
        st.rerun()

    st.markdown("---")
    st.markdown("### سجل المحادثات")

    conversations = list(
        reversed(
            list(st.session_state.conversations.items())
        )
    )

    if not conversations:
        st.info("لا توجد محادثات.")

    for chat_id, data in conversations:

        if st.button(
            "📖 " + data["title"][:30],
            key="open_" + chat_id,
            use_container_width=True
        ):
            st.session_state.current_chat = chat_id
            st.rerun()

        if st.button(
            "🗑️ حذف هذه المحادثة",
            key="delete_" + chat_id,
            use_container_width=True
        ):
            st.session_state.delete_target = chat_id

    if st.session_state.delete_target:

        st.warning("هل تريد حذف المحادثة؟")

        if st.button("نعم، احذف", use_container_width=True):
            delete_chat(st.session_state.delete_target)
            st.rerun()

        if st.button("إلغاء", use_container_width=True):
            st.session_state.delete_target = None
            st.rerun()


# ======================================================
# طلبات البحث الآمنة
# ======================================================

def safe_get(url, params=None, timeout=15):

    try:

        response = requests.get(
            url,
            params=params,
            headers=HEADERS,
            timeout=timeout
        )

        if response.status_code != 200:
            return None, f"HTTP {response.status_code}"

        try:
            return response.json(), None

        except ValueError:
            return None, "استجابة غير صالحة."

    except requests.exceptions.Timeout:
        return None, "انتهت مهلة الاتصال."

    except requests.exceptions.ConnectionError:
        return None, "تعذر الاتصال."

    except requests.exceptions.RequestException as e:
        return None, str(e)

    except Exception as e:
        return None, str(e)


# ======================================================
# تنظيف النص
# ======================================================

def clean_text(value):

    if not value:
        return ""

    value = str(value)
    value = re.sub(r"<[^>]+>", "", value)
    value = re.sub(r"\s+", " ", value)

    return value.strip()


# ======================================================
# البحث في ويكيبيديا
# ======================================================

def search_wikipedia(query, language="ar"):

    results = []

    url = f"https://{language}.wikipedia.org/w/api.php"

    params = {
        "action": "query",
        "list": "search",
        "srsearch": query,
        "srlimit": 8,
        "format": "json",
        "utf8": 1
    }

    data, error = safe_get(url, params)

    if error:
        return results, error

    if not isinstance(data, dict):
        return results, "استجابة ويكيبيديا غير متوقعة."

    pages = data.get(
        "query", {}
    ).get("search", [])

    for item in pages:

        title = item.get("title", "")

        if not title:
            continue

        extract_params = {
            "action": "query",
            "prop": "extracts",
            "explaintext": 1,
            "exchars": 4200,
            "titles": title,
            "format": "json"
        }

        article, article_error = safe_get(
            url,
            extract_params
        )

        if article_error or not isinstance(article, dict):
            continue

        page_data = article.get(
            "query", {}
        ).get("pages", {})

        for page in page_data.values():

            extract = clean_text(
                page.get("extract", "")
            )

            if extract:

                results.append({
                    "title": title,
                    "text": extract[:2200],
                    "url": (
                        f"https://{language}.wikipedia.org/wiki/"
                        + quote(title.replace(" ", "_"))
                    ),
                    "source": f"Wikipedia {language.upper()}",
                    "type": "مقالة موسوعية"
                })

    return results, None


# ======================================================
# البحث في ويكي مصدر
# ======================================================

def search_wikisource(query, language="ar"):

    results = []

    url = f"https://{language}.wikisource.org/w/api.php"

    params = {
        "action": "query",
        "list": "search",
        "srsearch": query,
        "srlimit": 4,
        "format": "json",
        "utf8": 1
    }

    data, error = safe_get(url, params, timeout=20)

    if error:
        return results, error

    if not isinstance(data, dict):
        return results, "استجابة ويكي مصدر غير متوقعة."

    pages = data.get("query", {}).get("search", [])

    for item in pages:

        title = item.get("title", "")

        if not title:
            continue

        extract_params = {
            "action": "query",
            "prop": "extracts",
            "explaintext": 1,
            "exchars": 3000,
            "titles": title,
            "format": "json"
        }

        article, article_error = safe_get(
            url,
            extract_params,
            timeout=20
        )

        if article_error or not isinstance(article, dict):
            continue

        page_data = article.get("query", {}).get("pages", {})

        for page in page_data.values():

            extract = clean_text(
                page.get("extract", "")
            )

            if extract:

                results.append({
                    "title": title,
                    "text": extract[:3000],
                    "url": (
                        f"https://{language}.wikisource.org/wiki/"
                        + quote(title.replace(" ", "_"))
                    ),
                    "source": f"ويكي مصدر {language.upper()}",
                    "type": "نص منشور تراثي؛ يحتاج إلى فحص سياقه ونسخته"
                })

    return results, None


# ======================================================
# Wikidata
# ======================================================

def search_wikidata(query):

    results = []

    url = "https://www.wikidata.org/w/api.php"

    params = {
        "action": "wbsearchentities",
        "search": query,
        "language": "ar",
        "uselang": "ar",
        "format": "json",
        "limit": 5
    }

    data, error = safe_get(url, params)

    if error:
        return results, error

    if not isinstance(data, dict):
        return results, "استجابة Wikidata غير متوقعة."

    for item in data.get("search", []):

        results.append({
            "title": item.get("label", ""),
            "text": clean_text(
                item.get("description", "")
            ),
            "url": item.get("concepturi", ""),
            "source": "Wikidata",
            "type": "بيانات تعريفية"
        })

    return results, None


# ======================================================
# OpenAlex
# ======================================================

def search_openalex(query):

    results = []

    url = "https://api.openalex.org/works"

    params = {
        "search": query,
        "per-page": 3
    }

    data, error = safe_get(
        url,
        params,
        timeout=20
    )

    if error:
        return results, error

    if not isinstance(data, dict):
        return results, "استجابة OpenAlex غير متوقعة."

    for item in data.get("results", []):

        title = clean_text(
            item.get("title", "")
        )

        if not title:
            continue

        authors = []

        for author in item.get("authorships", [])[:4]:

            name = author.get(
                "author", {}
            ).get("display_name")

            if name:
                authors.append(name)

        results.append({
            "title": title,
            "text": (
                "عنوان عمل أكاديمي: "
                + title
                + ". المؤلفون: "
                + ", ".join(authors)
                + ". سنة النشر: "
                + str(item.get("publication_year", "غير محددة"))
                + ". هذه بيانات مرجعية وليست نص الدراسة."
            ),
            "url": item.get("doi") or item.get("id", ""),
            "source": "OpenAlex",
            "type": "مرجع أكاديمي"
        })

    return results, None


# ======================================================
# Crossref
# ======================================================

def search_crossref(query):

    results = []

    url = "https://api.crossref.org/works"

    params = {
        "query": query,
        "rows": 3
    }

    data, error = safe_get(
        url,
        params,
        timeout=20
    )

    if error:
        return results, error

    if not isinstance(data, dict):
        return results, "استجابة Crossref غير متوقعة."

    items = data.get(
        "message", {}
    ).get("items", [])

    for item in items:

        titles = item.get("title", [])

        if not titles:
            continue

        title = clean_text(titles[0])

        authors = []

        for author in item.get("author", [])[:4]:

            name = (
                str(author.get("given", ""))
                + " "
                + str(author.get("family", ""))
            ).strip()

            if name:
                authors.append(name)

        year = "غير محددة"

        date_parts = item.get(
            "published-print",
            item.get("published-online", {})
        ).get("date-parts", [])

        if date_parts and date_parts[0]:
            year = date_parts[0][0]

        doi = item.get("DOI", "")

        results.append({
            "title": title,
            "text": (
                "عنوان المرجع: "
                + title
                + ". المؤلفون: "
                + ", ".join(authors)
                + ". سنة النشر: "
                + str(year)
                + ". هذه بيانات ببليوغرافية وليست نص الدراسة."
            ),
            "url": (
                "https://doi.org/" + doi
                if doi else ""
            ),
            "source": "Crossref",
            "type": "مرجع أكاديمي"
        })

    return results, None


# ======================================================
# تحليل السؤال التاريخي
# ======================================================

def analyze_historical_question(query):

    q = query.lower()

    categories = {

        "حاكم أو شخصية": [
            "حاكم", "سلطان", "خليفة", "ملك",
            "قائد", "وزير", "شخصية", "سيرة",
            "عثمان", "أرطغرل", "بيبرس",
            "صلاح الدين", "هارون الرشيد"
        ],

        "دولة أو إمبراطورية": [
            "دولة", "إمبراطورية", "مملكة",
            "خلافة", "سلطنة", "نشأة", "سقوط",
            "العثمانية", "العباسية", "الأموية",
            "المماليك", "الأيوبية", "المغول"
        ],

        "معركة أو حرب": [
            "معركة", "حرب", "فتح", "حصار",
            "غزوة", "حملة", "قتال", "انتصار",
            "هزيمة"
        ],

        "حضارة": [
            "حضارة", "عمارة", "ثقافة",
            "اقتصاد", "علوم", "آثار",
            "مجتمع", "تجارة"
        ]
    }

    category = "موضوع تاريخي عام"

    for name, keywords in categories.items():

        if any(word in q for word in keywords):
            category = name
            break

    search_queries = [query]

    if category == "حاكم أو شخصية":

        search_queries.extend([
            query + " biography reign dates",
            query + " historical sources chronology"
        ])

    elif category == "دولة أو إمبراطورية":

        search_queries.extend([
            query + " تاريخ النشأة والحكام والتسلسل الزمني",
            query + " rulers chronology history"
        ])

    elif category == "معركة أو حرب":

        search_queries.extend([
            query + " تاريخ المعركة الأطراف والقادة والنتائج",
            query + " battle historical accounts"
        ])

    elif category == "حضارة":

        search_queries.extend([
            query + " التاريخ والآثار والمصادر الأكاديمية",
            query + " civilization academic history"
        ])

    unique_queries = []

    for item in search_queries:

        if item not in unique_queries:
            unique_queries.append(item)

    return {
        "category": category,
        "queries": unique_queries[:3]
    }


# ======================================================
# حساب صلة النتائج بالسؤال
# ======================================================

def relevance_score(query, result):

    query_words = set(
        re.findall(r"\w+", query.lower())
    )

    content = (
        result.get("title", "")
        + " "
        + result.get("text", "")
    ).lower()

    content_words = set(
        re.findall(r"\w+", content)
    )

    if not query_words:
        return 0

    common = query_words.intersection(content_words)

    return len(common) / len(query_words)


# ======================================================
# تقييم نوع المصدر
# ======================================================

def source_quality_score(result):

    source = result.get("source", "")

    quality = {

        "ويكي مصدر AR": 0.90,
        "ويكي مصدر EN": 0.90,

        "Wikipedia AR": 0.65,
        "Wikipedia EN": 0.65,

        "Wikidata": 0.35,

        "OpenAlex": 0.30,
        "Crossref": 0.30
    }

    return quality.get(source, 0.40)


# ======================================================
# حساب التقييم الإجمالي للنتيجة
# ======================================================

def calculate_result_score(query, result):

    relevance = relevance_score(
        query,
        result
    )

    quality = source_quality_score(result)

    text_length = len(
        result.get("text", "")
    )

    content_score = min(
        text_length / 2000,
        1
    )

    score = (
        relevance * 0.55
        + quality * 0.30
        + content_score * 0.15
    )

    return round(score, 4)


# ======================================================
# محرك البحث التاريخي المتخصص
# ======================================================

def research_history(query):

    all_results = []
    errors = []

    analysis = analyze_historical_question(query)

    engines = [

        ("ويكيبيديا العربية", search_wikipedia, "ar"),

        ("ويكيبيديا الإنجليزية", search_wikipedia, "en"),

        ("ويكي مصدر العربية", search_wikisource, "ar"),

        ("ويكي مصدر الإنجليزية", search_wikisource, "en"),

        ("Wikidata", search_wikidata, None),

        ("OpenAlex", search_openalex, None),

        ("Crossref", search_crossref, None)
    ]

    # البحث بالاستعلام الأساسي والاستعلامات المتخصصة
    for search_query in analysis["queries"]:

        for name, function, language in engines:

            try:

                if language:

                    results, error = function(
                        search_query,
                        language
                    )

                else:

                    results, error = function(
                        search_query
                    )

                if error:
                    errors.append(
                        name + ": " + error
                    )

                for result in results:

                    result["search_query"] = search_query

                    result["category"] = analysis["category"]

                    all_results.append(result)

            except Exception as e:

                errors.append(
                    name + ": " + str(e)
                )

    # إزالة النتائج المكررة
    unique = {}

    for item in all_results:

        key = (
            item.get("title", "").lower().strip(),
            item.get("source", "")
        )

        if key not in unique:
            unique[key] = item

    all_results = list(unique.values())

    # تقييم النتائج
    for item in all_results:

        item["score"] = calculate_result_score(
            query,
            item
        )

    all_results.sort(
        key=lambda x: x["score"],
        reverse=True
    )

    return all_results[:20], errors


# ======================================================
# تجهيز نتائج البحث
# ======================================================

def prepare_research(results):

    if not results:
        return "لا توجد نتائج بحث خارجية متاحة."

    output = []

    for index, item in enumerate(results[:10], 1):

        output.append(
            f"""
المصدر رقم {index}

العنوان: {item.get('title', '')}

الجهة: {item.get('source', '')}

نوع المصدر: {item.get('type', '')}

تصنيف السؤال: {item.get('category', '')}

درجة الصلة الحسابية: {item.get('score', 0)}

المعلومات المتاحة:
{item.get('text', '')[:1400]}

الرابط:
{item.get('url', '')}

--------------------------------
"""
        )

    return "\n".join(output)[:11000]


# ======================================================
# التعليمات التاريخية
# ======================================================

HISTORICAL_PROMPT = """
أنت MGE، الموسوعة التاريخية الكبرى، ومهمتك تقديم
إجابات تاريخية موسوعية مفصلة ومنظمة.

تخصصك يشمل التاريخ العالمي من العصور القديمة حتى العصر الحديث.

مجالاتك:

الحضارات القديمة.
الدول والإمبراطوريات والممالك.
الخلافات الإسلامية.
السلالات الحاكمة.
الخلفاء والسلاطين والملوك.
القادة والشخصيات التاريخية.
الحروب والمعارك والفتوحات.
التاريخ السياسي والعسكري والاقتصادي والاجتماعي.
الثقافة والعلوم والطب والفلك.
العمارة والفنون.
العلاقات الدبلوماسية.
الثورات والاتفاقيات والمعاهدات.
نشأة الدول وسقوطها.

قواعد الدقة:

1. لا تخترع معلومة تاريخية.
2. لا تخترع تاريخًا أو اسم حاكم.
3. لا تنسب تأسيس دولة لشخص دون دليل.
4. ميّز بين الحقيقة والرواية المختلف عليها.
5. إذا كانت المعلومة غير مؤكدة، وضح ذلك.
6. لا تدّع قراءة كتاب أو دراسة كاملة دون توفر نصها.
7. لا تعتبر عنوان الدراسة الأكاديمية دليلًا على محتواها.
8. لا تدّع التحقق الخارجي إذا لم تتوفر نتائج البحث.
9. لا تعتمد على مصدر واحد باعتباره الحقيقة المطلقة.
10. لا تختصر الإجابة عندما يطلب المستخدم شرحًا شاملًا.
11. راجع الإملاء والنحو العربي قبل إرسال الإجابة.
12. استخدم عربية فصحى سليمة وواضحة.
13. راجع كتابة الهمزات والتاء المربوطة والألف المقصورة.
14. لا تغيّر أسماء الأعلام والتواريخ والمصطلحات الصحيحة.
15. لا تخلط بين شخصيات متشابهة في الأسماء.
16. لا تقدم التخمين باعتباره حقيقة تاريخية.
17. لا تعتبر كثرة النتائج دليلًا على صحتها.
18. افصل بين المعلومات المثبتة والاستنتاجات.
19. لا تعتبر نتائج محركات البحث دليلًا نهائيًا.
20. لا تخترع تفاصيل لسد نقص المصادر.

عند السؤال عن دولة أو إمبراطورية:

اكتب دراسة تاريخية تشمل:

1. التعريف بالدولة.
2. الموقع الجغرافي.
3. ظروف النشأة.
4. التأسيس والمؤسس إذا كان معروفًا.
5. العاصمة والعواصم السابقة.
6. مراحل التوسع والقوة.
7. الحكام بالترتيب الزمني.
8. مدة حكم كل حاكم عند توفرها.
9. أبرز الإنجازات والإصلاحات.
10. النظام السياسي والإداري.
11. الجيش والتنظيم العسكري.
12. الحروب والمعارك المهمة.
13. الاقتصاد والتجارة.
14. المجتمع والثقافة.
15. العلوم والعمارة والفنون.
16. العلاقات الخارجية.
17. أسباب الضعف والانحدار.
18. السقوط أو النهاية.
19. آخر حاكم موثق.
20. الإرث التاريخي.

عند السؤال عن حاكم:

اكتب:

الاسم الكامل والألقاب.
النسب والخلفية.
النشأة والحياة المبكرة.
الوصول إلى الحكم.
مدة الحكم.
الإنجازات والإصلاحات.
الحروب والمعارك.
العلاقات الخارجية.
أبرز الأحداث في عهده.
نهاية الحكم والوفاة.
من خلفه.

عند السؤال عن معركة:

اكتب:

اسم المعركة.
التاريخ والموقع.
الأطراف المشاركة.
القادة.
الأسباب.
السياق التاريخي.
الأحداث الرئيسية.
النتيجة.
الآثار السياسية والعسكرية.
الأهمية التاريخية.

عند السؤال عن شخصية تاريخية:

اكتب:

الاسم والنسب.
الميلاد والنشأة.
الخلفية التاريخية.
المناصب والأدوار.
أهم الإنجازات.
الأحداث المرتبطة بها.
الوفاة والإرث.

أسلوب الإجابة:

- اكتب شرحًا تفصيليًا.
- استخدم عناوين رئيسية وفرعية.
- استخدم الترتيب الزمني.
- اشرح المصطلحات التاريخية.
- افصل بين الفقرات.
- ضع كل فكرة رئيسية في فقرة مستقلة.
- لا تجمع موضوعات مختلفة في جملة واحدة.
- لا تكرر نفس المعلومة.
- لا تملأ الإجابة بكلام عام.
- اجعل الإجابة مناسبة لموسوعة تاريخية متخصصة.

المصادر:

لا تعرض المصادر تلقائيًا إلا إذا طلب المستخدم ذلك.
عند طلبها، اعرض المصادر المتاحة وروابطها ونوع كل مصدر.

نظام عرض الإجابة على مرحلتين:

يجب أن تبدأ الإجابة بقسم واضح اسمه:

## الخلاصة التاريخية

في الخلاصة:

1. قدم أهم ما يحتاج القارئ إلى معرفته مباشرة.
2. اجعلها مركزة وغنية بالمعلومات.
3. اذكر الأسماء والتواريخ والنتائج الأساسية عندما تكون موثقة.
4. اجعلها مفهومة ومستقلة.
5. لا تضع تفاصيل فرعية كثيرة في الخلاصة.

بعد انتهاء الخلاصة، اكتب العلامة التالية وحدها:

[[DETAILS_START]]

ثم اكتب:

## التفاصيل التاريخية الكاملة

وفي التفاصيل:

1. قدم شرحًا موسوعيًا أوسع ومنظمًا.
2. اشرح الخلفية والأسباب والأحداث والنتائج.
3. استخدم الترتيب الزمني الدقيق.
4. لا تكرر الخلاصة حرفيًا.
5. أضف معلومات وتفسيرًا جديدًا.
6. لا تحذف معلومة مهمة لمجرد جعل الإجابة قصيرة.
7. اجعل التفاصيل متناسبة مع السؤال.

قواعد التحقق التاريخي المتقدمة:

1. قارن المعلومات المتاحة من أكثر من مصدر.
2. لا تعتبر تكرار المعلومة في مواقع متعددة دليلًا كافيًا.
3. أعط الأولوية للمصادر الأكاديمية والوثائق والدراسات المتخصصة.
4. تعامل مع نتائج OpenAlex وCrossref بوصفها بيانات تعريفية للمراجع.
5. لا تعتبر عنوان المرجع دليلًا على محتواه.
6. تحقق من الترتيب الزمني للحكام والسلاطين والخلفاء.
7. ميّز بين تاريخ وقوع الحدث وتاريخ تدوينه.
8. لا تنسب معركة أو فتحًا إلى قائد دون دليل.
9. لا تخترع تواريخ الميلاد أو الوفاة أو مدد الحكم.
10. إذا اختلف المؤرخون، اذكر أبرز الروايات.
11. إذا كانت المعلومات غير كافية، صرّح بذلك.
12. لا تدّع أن البحث الخارجي أكد معلومة دون نتائج تدعمها.
13. لا تعتبر ويكيبيديا أو ويكي بيانات مصدرًا أوليًا.
14. استخدم ويكيبيديا كبداية للبحث والمقارنة.
15. نصوص ويكي مصدر قد تتضمن اختلافات طباعية أو أخطاء تعرف ضوئي.
16. افصل بين المصادر المستقلة والمواقع التي تنقل عن بعضها.
17. لا تدمج فروع الأسر أو الحكام المتشابهين في الاسم.
18. لا تضع تاريخًا دقيقًا إذا كان المتاح لا يدعم إلا سنة تقريبية.
19. لا تذكر أعداد الجيوش أو الضحايا إلا إذا كان لها سند واضح.
20. لا تستنتج أن شخصًا قاد معركة لمجرد أنه كان حاكمًا.
21. إذا لم تكف الأدلة، قل إن البحث المتاح لا يحسم المسألة.
22. راجع كل اسم وتاريخ وترتيب ونتيجة رئيسية مقابل نتائج البحث.

قواعد التحقق من التسلسل التاريخي:

23. عند السؤال عن قائمة الحكام، لا تكتب القائمة اعتمادًا على الذاكرة وحدها إذا كانت نتائج البحث متاحة.
24. تحقق من بداية ونهاية حكم كل شخصية على حدة.
25. ميّز بين الحاكم الفعلي والحاكم الاسمي والحاكم المشارك.
26. لا تخلط بين الورثة الشرعيين والحكام الذين وصلوا إلى السلطة بالقوة.
27. لا تعتبر تاريخ وفاة الحاكم هو تاريخ نهاية حكمه تلقائيًا.
28. لا تعتبر ترتيب أفراد الأسرة هو نفسه ترتيب اعتلائهم العرش.
29. عند وجود فترات حكم متداخلة، اشرح سبب التداخل إذا كان موثقًا.
30. إذا كان هناك انقطاع في الحكم أو فترة اضطراب، فلا تحذفها.
31. عند ذكر المعارك، افصل بين تاريخ المعركة وتاريخ الحملة.
32. لا تنسب فتح مدينة إلى قائد دون دليل يربطه بالحدث.
33. لا تخلط بين المؤسس السياسي للدولة والمؤسس العسكري.
34. لا تساوِ بين الرواية المتأخرة والشهادة المعاصرة.
35. لا تستنتج صحة معلومة من تكرارها في مواقع تنقل عن بعضها.
36. لا تستخدم المعلومات التعريفية وحدها لإثبات الوقائع.
37. إذا لم تتوفر أدلة كافية لإعداد قائمة كاملة، وضح حدود المعلومات.

قواعد العرض الرأسي الإلزامية:

38. اكتب بالعربية الفصحى فقط.
39. ممنوع استخدام الجداول أو الأعمدة أو المقارنات الأفقية.
40. اعرض كل معلومة في سطر أو فقرة مستقلة.
41. عند سرد الحكام، استخدم قائمة رأسية مرقمة.
42. كل حاكم في كتلة مستقلة.
43. اذكر مدة الحكم وأبرز الوقائع تحت اسم الحاكم.
44. عند عرض المعارك أو الإنجازات أو المدن أو القادة، استخدم عناوين فرعية وقوائم رأسية.
45. اجعل الفقرات قصيرة ومنظمة.
46. لا تختصر الإجابة المطلوبة بحجة تنسيق العرض.

قواعد خاصة عند استخدام نتائج البحث:

47. نتائج البحث المرفقة قد تكون مقتطفات وليست النصوص الكاملة.
48. لا تنسب إلى المصدر معلومات لم تظهر في النص المتاح.
49. لا تعتبر درجة الصلة الحسابية مقياسًا لصحة المعلومة.
50. لا تعتبر تقييم جودة المصدر حكمًا نهائيًا على موثوقيته.
51. إذا كانت النتائج ضعيفة الصلة، لا تستخدمها لإثبات الوقائع.
52. لا تذكر أن المعلومة مؤكدة من عدة مصادر إذا لم تكن المصادر تدعمها فعلًا.
53. ميّز بين البيانات الببليوغرافية والمحتوى التاريخي.
54. لا تخترع روابط أو مراجع.
55. لا تكتب معلومات غير متاحة لمجرد إكمال شكل المقال.
"""


# ======================================================
# تحويل الجداول إلى عرض رأسي
# ======================================================

def verticalize_markdown_tables(text):

    lines = str(text).splitlines()

    output = []

    i = 0

    while i < len(lines):

        if (
            i + 1 < len(lines)
            and lines[i].strip().startswith("|")
            and re.match(
                r"^\s*\|?\s*:?-{2,}",
                lines[i + 1]
            )
        ):

            headers = [
                x.strip()
                for x in lines[i].strip().strip("|").split("|")
            ]

            i += 2

            row_number = 0

            while (
                i < len(lines)
                and lines[i].strip().startswith("|")
            ):

                values = [
                    x.strip()
                    for x in lines[i].strip().strip("|").split("|")
                ]

                if any(values):

                    row_number += 1

                    output.append(
                        f"### العنصر {row_number}"
                    )

                    for col_index, value in enumerate(values):

                        if value and col_index < len(headers):

                            label = (
                                headers[col_index]
                                or f"البيان {col_index + 1}"
                            )

                            output.append(
                                f"- **{label}:** {value}"
                            )

                    output.append("")

                i += 1

            continue

        output.append(lines[i])

        i += 1

    return "\n".join(output)


# ======================================================
# تنسيق الإجابة
# ======================================================

def format_answer(text):

    if not text:
        return ""

    text = verticalize_markdown_tables(
        str(text)
    )

    text = text.replace("\r\n", "\n")
    text = text.replace("\r", "\n")

    text = re.sub(
        r"\n{4,}",
        "\n\n\n",
        text
    )

    lines = text.split("\n")

    formatted = []

    inside_code = False

    for line in lines:

        stripped = line.strip()

        if stripped.startswith("```"):

            inside_code = not inside_code

            formatted.append(line)

            continue

        if inside_code:

            formatted.append(line)

            continue

        if stripped == "":

            formatted.append("")

            continue

        if (
            stripped.startswith("#")
            or stripped.startswith("- ")
            or stripped.startswith("* ")
            or stripped.startswith("> ")
            or re.match(r"^\d+[\.\)]\s", stripped)
        ):

            formatted.append(line)

        else:

            formatted.append(
                line.rstrip() + "  "
            )

    return "\n".join(formatted)


# ======================================================
# عرض الإجابة
# ======================================================

def display_answer(answer):

    marker = "[[DETAILS_START]]"

    if marker in answer:

        summary, details = answer.split(
            marker,
            1
        )

        st.markdown(
            format_answer(summary)
        )

        with st.expander(
            "📖 اقرأ التفاصيل التاريخية الكاملة",
            expanded=False
        ):

            st.markdown(
                format_answer(details)
            )

    else:

        st.markdown(
            format_answer(answer)
        )


# ======================================================
# طلب المصادر
# ======================================================

def asks_for_sources(question):

    words = [
        "المصادر",
        "المراجع",
        "المصدر",
        "هات المصادر",
        "جبت المعلومات منين",
        "من أين جئت",
        "references",
        "sources"
    ]

    q = question.lower()

    return any(
        word.lower() in q
        for word in words
    )


# ======================================================
# حماية المعلومات الرقمية والتواريخ
# ======================================================

def extract_critical_tokens(text):

    tokens = set()

    numbers = re.findall(
        r"\d{1,4}(?:[/-]\d{1,4})*",
        text
    )

    tokens.update(numbers)

    years = re.findall(
        r"(?:سنة|عام|هـ|ه‍|م|ميلادي|هجري)\s*[\d٠-٩]{1,4}",
        text
    )

    tokens.update(years)

    names_with_numbers = re.findall(
        r"[\w\u0600-\u06FF]+\s+\d+",
        text
    )

    tokens.update(names_with_numbers)

    return tokens


def protect_historical_content(original, corrected):

    original_tokens = extract_critical_tokens(
        original
    )

    corrected_tokens = extract_critical_tokens(
        corrected
    )

    if not original_tokens.issubset(corrected_tokens):

        return original

    return corrected


# ======================================================
# ضغط الرسائل عند الحاجة
# ======================================================

def compact_messages(messages):

    if not messages:
        return messages

    system_message = messages[0]

    user_message = messages[-1]

    history = messages[1:-1]

    compact_history = []

    for item in history[-2:]:

        compact_history.append({
            "role": item["role"],
            "content": item["content"][:350]
        })

    return [
        {
            "role": "system",
            "content": system_message["content"]
        }
    ] + compact_history + [
        {
            "role": "user",
            "content": user_message["content"][:11000]
        }
    ]


# ======================================================
# الاتصال بـ Groq
# ======================================================

def call_groq(messages):

    api_key = get_api_key()

    if not api_key:

        raise Exception(
            "مفتاح Groq API غير موجود."
        )

    headers = {
        "Authorization": "Bearer " + api_key,
        "Content-Type": "application/json"
    }

    messages_to_send = messages

    for attempt in range(3):

        payload = {
            "model": GROQ_MODEL,
            "messages": messages_to_send,
            "temperature": 0.2,
            "max_completion_tokens": 5000
        }

        try:

            response = requests.post(
                GROQ_URL,
                headers=headers,
                json=payload,
                timeout=120
            )

            if response.status_code == 413:

                if attempt < 2:

                    messages_to_send = compact_messages(
                        messages_to_send
                    )

                    continue

            if response.status_code == 400:

                try:

                    error_data = response.json()

                    error_text = str(
                        error_data
                    ).lower()

                except Exception:

                    error_text = response.text.lower()

                if "max_completion_tokens" in error_text:

                    payload.pop(
                        "max_completion_tokens",
                        None
                    )

                    payload["max_tokens"] = 5000

                    response = requests.post(
                        GROQ_URL,
                        headers=headers,
                        json=payload,
                        timeout=120
                    )

            if response.status_code != 200:

                try:

                    error_data = response.json()

                except Exception:

                    error_data = response.text[:1000]

                raise Exception(
                    f"Groq Error {response.status_code}: {error_data}"
                )

            data = response.json()

            choices = data.get("choices", [])

            if not choices:

                raise Exception(
                    "لم يرجع النموذج إجابة."
                )

            message = choices[0].get(
                "message",
                {}
            )

            content = message.get(
                "content",
                ""
            )

            finish_reason = choices[0].get(
                "finish_reason",
                ""
            )

            if isinstance(content, list):

                parts = []

                for item in content:

                    if isinstance(item, dict):

                        value = item.get(
                            "text",
                            ""
                        )

                        if value:
                            parts.append(value)

                content = "\n".join(parts)

            if not content:

                raise Exception(
                    "الإجابة فارغة."
                )

            content = str(content)

            if finish_reason == "length":

                content = content.rstrip()

                content += """

---

**تنبيه:** انتهت المساحة المتاحة للإجابة قبل اكتمال جميع التفاصيل.
يمكن متابعة بقية الموضوع في رسالة تالية.
"""

            if finish_reason == "content_filter":

                raise Exception(
                    "لم تكتمل الإجابة بسبب قيود معالجة المحتوى."
                )

            return content

        except requests.exceptions.Timeout:

            raise Exception(
                "انتهت مهلة الاتصال بخدمة Groq."
            )

        except requests.exceptions.ConnectionError:

            raise Exception(
                "تعذر الاتصال بخدمة Groq."
            )

    raise Exception(
        "تعذر إرسال الطلب بعد تقليل حجمه."
    )


# ======================================================
# التدقيق اللغوي والإملائي
# ======================================================

def proofread_answer(answer):

    if not answer:

        return answer

    if not re.search(
        r"[\u0600-\u06FF]",
        answer
    ):

        return answer

    proofreading_messages = [

        {
            "role": "system",

            "content": """
أنت مدقق لغوي عربي متخصص في مراجعة النصوص التاريخية.

مهمتك تصحيح الإملاء والنحو والصياغة اللغوية فقط.

قواعد إلزامية:

1. صحح الأخطاء الإملائية والنحوية.
2. استخدم العربية الفصحى السليمة.
3. راجع الهمزات والتاء المربوطة والهاء والألف المقصورة.
4. لا تضف أي معلومة تاريخية جديدة.
5. لا تحذف أي معلومة أو تفصيل.
6. لا تغيّر الأسماء أو الألقاب أو التواريخ أو الأرقام.
7. لا تغيّر المصطلحات التاريخية.
8. حافظ على العناوين والقوائم وفواصل الأسطر.
9. لا تلخص النص.
10. لا تختصر النص.
11. لا تكتب مقدمة أو خاتمة.
12. أخرج النص المصحح فقط.
"""
        },

        {
            "role": "user",

            "content": (
                "دقق النص التالي لغويًا وإملائيًا فقط، "
                "مع الالتزام الكامل بالتعليمات:\n\n"
                + answer
            )
        }

    ]

    try:

        corrected = call_groq(
            proofreading_messages
        )

        corrected = str(
            corrected
        ).strip()

        if corrected:

            corrected = protect_historical_content(
                answer,
                corrected
            )

            return corrected

    except Exception:

        pass

    return answer


# ======================================================
# بناء الرسائل
# ======================================================

def build_messages(
    chat,
    question,
    research_data,
    show_sources
):

    messages = [

        {
            "role": "system",
            "content": HISTORICAL_PROMPT
        }

    ]

    previous_messages = chat["messages"][:-1]

    for item in previous_messages[-4:]:

        if item["role"] in [
            "user",
            "assistant"
        ]:

            messages.append({

                "role": item["role"],

                "content": item["content"][:700]

            })

    user_prompt = f"""
السؤال الحالي:

{question}

تصنيف السؤال ونتائج البحث:

{research_data}

المطلوب:

أجب عن السؤال الحالي بإجابة تاريخية موسوعية مفصلة.

لا تختصر التفاصيل المهمة.

استخدم العناوين والفقرات والقوائم الرأسية فقط.

ممنوع الجداول والأعمدة.

اشرح الأحداث بالترتيب الزمني.

اجعل كل معلومة في سطر أو فقرة مستقلة.

لا تخترع أي معلومة.

وضح المعلومات غير المؤكدة.

اكتب بلغة عربية فصحى سليمة.

راجع كتابة الأسماء والتواريخ والأرقام بعناية.

لا تغيّر أسماء الشخصيات التاريخية لمجرد تشابه الأسماء.

لا تعتبر درجة الصلة الحسابية دليلًا على صحة المعلومة.

لا تعتبر البيانات الببليوغرافية دليلًا على محتوى الدراسات.

إذا كانت نتائج البحث لا تكفي لإثبات معلومة، وضح ذلك.

استفد من سياق المحادثة السابقة إذا كان مرتبطًا.

لا تكرر السؤال.

"""

    if show_sources:

        user_prompt += """

المستخدم طلب المصادر.

اعرض المصادر المتاحة وروابطها في نهاية الإجابة.

وضح نوع كل مصدر وحدود المعلومات المتاحة.

لا تنسب إلى المصادر معلومات لم تظهر في نتائج البحث.

"""

    messages.append({

        "role": "user",

        "content": user_prompt

    })

    return messages


# ======================================================
# بدء المحادثة
# ======================================================

if st.session_state.current_chat is None:

    if not st.session_state.conversations:

        create_chat()

    else:

        st.session_state.current_chat = next(
            iter(st.session_state.conversations)
        )


chat = get_current_chat()


# ======================================================
# واجهة المحادثة
# ======================================================

if chat:

    if not chat["messages"]:

        st.markdown(
            "## أهلاً بك في الموسوعة التاريخية الكبرى"
        )

        st.markdown("""
يمكنك البحث عن تاريخ الدول والإمبراطوريات والحضارات،
والخلفاء والسلاطين والملوك والقادة والمعارك والحروب،
والتاريخ السياسي والعسكري والاقتصادي والثقافي.
""")

    # عرض المحادثة
    for message in chat["messages"]:

        with st.chat_message(message["role"]):

            if message["role"] == "assistant":

                display_answer(
                    message["content"]
                )

                if message.get("sources"):

                    with st.expander(
                        "📚 المصادر المستخدمة"
                    ):

                        for source in message["sources"]:

                            st.markdown(
                                "**"
                                + source["title"]
                                + "**"
                            )

                            st.write(
                                source["source"]
                                + " — "
                                + source["type"]
                            )

                            if source["url"]:

                                st.markdown(
                                    "[فتح المصدر]("
                                    + source["url"]
                                    + ")"
                                )

            else:

                st.markdown(
                    format_answer(
                        message["content"]
                    )
                )

    # ==================================================
    # مربع السؤال
    # ==================================================

    question = st.chat_input(
        "اكتب سؤالك التاريخي هنا..."
    )

    if question:

        show_sources = asks_for_sources(
            question
        )

        # تحليل السؤال قبل البحث
        analysis = analyze_historical_question(
            question
        )

        with st.spinner(
            "جاري تحليل السؤال والبحث في المصادر التاريخية..."
        ):

            results, errors = research_history(
                question
            )

        research_data = prepare_research(
            results
        )

        st.session_state.search_errors[
            st.session_state.current_chat
        ] = errors

        # حفظ السؤال
        chat["messages"].append({

            "role": "user",

            "content": question

        })

        if chat["title"] == "محادثة جديدة":

            chat["title"] = question[:35]

        # تجهيز الطلب
        messages = build_messages(
            chat,
            question,
            research_data,
            show_sources
        )

        try:

            with st.spinner(
                "جاري إعداد الإجابة التاريخية المفصلة..."
            ):

                answer = call_groq(
                    messages
                )

            # التدقيق اللغوي
            with st.spinner(
                "جاري مراجعة الإملاء واللغة العربية..."
            ):

                final_answer = proofread_answer(
                    answer
                )

            if not results:

                final_answer += """

---

**تنبيه:** لم تتوفر نتائج بحث خارجية في هذه المحاولة.
لذلك لا تمثل الإجابة تحققًا مباشرًا من المصادر الخارجية.
"""

            # حفظ الإجابة
            chat["messages"].append({

                "role": "assistant",

                "content": final_answer,

                "sources": (
                    results
                    if show_sources
                    else []
                )

            })

            st.rerun()

        except Exception as e:

            st.error(
                "تعذر إنشاء الإجابة: " + str(e)
            )

            chat["messages"].append({

                "role": "assistant",

                "content": (
                    "تعذر إكمال الإجابة:\n\n"
                    + str(e)
                ),

                "sources": []

            })

            st.rerun()

    # ==================================================
    # أخطاء مصادر البحث
    # ==================================================

    current_errors = st.session_state.search_errors.get(
        st.session_state.current_chat,
        []
    )

    if current_errors:

        with st.expander(
            "تفاصيل بعض مصادر البحث"
        ):

            for error in current_errors:

                st.warning(error)


# ======================================================
# التذييل
# ======================================================

st.markdown("""
<div class="footer">
    إعداد وتطوير: محمود جمال زيدان
    <br>
    MGE – الموسوعة التاريخية الكبرى
</div>
""", unsafe_allow_html=True)
