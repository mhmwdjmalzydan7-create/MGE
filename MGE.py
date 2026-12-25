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
    layout="wide"
)

GROQ_URL = "https://api.groq.com/openai/v1/chat/completions"
GROQ_MODEL = "openai/gpt-oss-120b"

HEADERS = {
    "User-Agent": "MGE-Historical-Research/2.0",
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
    max-width: 1250px;
    padding-top: 2rem;
    padding-bottom: 3rem;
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

/* مربع السؤال */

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

/* صندوق المحادثة */

div[data-testid="stChatMessage"] {
    background-color: #151515 !important;
    border: 1px solid #51451f;
    border-radius: 15px;
    padding: 20px;
    margin-bottom: 18px;
}

/* النص */

div[data-testid="stChatMessage"] p,
div[data-testid="stChatMessage"] li,
div[data-testid="stChatMessage"] span {
    color: #FFFFFF !important;
    font-size: 23px !important;
    line-height: 2 !important;
}

/* العناوين */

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

/* الجداول */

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

/* الروابط */

div[data-testid="stChatMessage"] a {
    color: #E7C65B !important;
    font-size: 19px !important;
}

/* القوائم */

div[data-testid="stChatMessage"] ul,
div[data-testid="stChatMessage"] ol {
    padding-right: 30px !important;
}

/* الشريط الجانبي */

[data-testid="stSidebar"] {
    background-color: #111111;
    border-left: 1px solid #5C4A1B;
}

[data-testid="stSidebar"] * {
    color: #FFFFFF;
}

/* الأزرار */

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

/* التذييل */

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

/* ======================================================
   تحسين تجربة الهاتف - واجهة قريبة من ChatGPT
   ====================================================== */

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
        overflow-x: auto !important;
        white-space: nowrap !important;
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

        col1, col2 = st.columns([4, 1])

        with col1:

            if st.button(
                data["title"][:30],
                key="open_" + chat_id,
                use_container_width=True
            ):

                st.session_state.current_chat = chat_id
                st.rerun()

        with col2:

            if st.button(
                "🗑️",
                key="delete_" + chat_id
            ):

                st.session_state.delete_target = chat_id

    if st.session_state.delete_target:

        st.warning("هل تريد حذف المحادثة؟")

        col1, col2 = st.columns(2)

        with col1:

            if st.button("نعم، احذف"):

                delete_chat(
                    st.session_state.delete_target
                )

                st.rerun()

        with col2:

            if st.button("إلغاء"):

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
        "srlimit": 5,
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
            "exintro": 1,
            "explaintext": 1,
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
# ترتيب النتائج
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
# البحث التاريخي
# ======================================================

def research_history(query):

    all_results = []
    errors = []

    engines = [
        ("ويكيبيديا العربية", search_wikipedia, "ar"),
        ("ويكيبيديا الإنجليزية", search_wikipedia, "en"),
        ("Wikidata", search_wikidata, None),
        ("OpenAlex", search_openalex, None),
        ("Crossref", search_crossref, None)
    ]

    for name, function, language in engines:

        try:

            if language:
                results, error = function(query, language)
            else:
                results, error = function(query)

            if error:
                errors.append(name + ": " + error)

            all_results.extend(results)

        except Exception as e:
            errors.append(name + ": " + str(e))

    unique = {}

    for item in all_results:

        key = (
            item.get("title", "").lower().strip(),
            item.get("source", "")
        )

        if key not in unique:
            unique[key] = item

    all_results = list(unique.values())

    for item in all_results:

        item["score"] = relevance_score(
            query,
            item
        )

    all_results.sort(
        key=lambda x: x["score"],
        reverse=True
    )

    return all_results[:12], errors

# ======================================================
# تجهيز نتائج البحث
# ======================================================

def prepare_research(results):

    if not results:
        return "لا توجد نتائج بحث خارجية متاحة."

    output = []

    for index, item in enumerate(results[:8], 1):

        output.append(
            f"""
المصدر رقم {index}

العنوان: {item.get('title', '')}

الجهة: {item.get('source', '')}

نوع المصدر: {item.get('type', '')}

المعلومات المتاحة:
{item.get('text', '')[:1400]}

الرابط:
{item.get('url', '')}

--------------------------------
"""
        )

    return "\n".join(output)[:8500]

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
12. استخدم عربية فصحى سليمة وواضحة، وتجنب الكلمات المشوهة أو العامية غير المطلوبة.
13. راجع كتابة الهمزات والتاء المربوطة والألف المقصورة وعلامات الترقيم.
14. لا تغيّر أسماء الأعلام والتواريخ والمصطلحات التاريخية الصحيحة لمجرد اختلاف كتابتها.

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

- اكتب شرحًا تفصيليًا لا إجابة مختصرة.
- استخدم عناوين رئيسية وفرعية.
- استخدم الترتيب الزمني.
- استخدم جداول عندما تكون مناسبة.
- اشرح المصطلحات التاريخية.
- افصل بين الفقرات.
- ضع كل فكرة رئيسية في فقرة مستقلة.
- لا تجمع عدة موضوعات مختلفة في جملة واحدة.
- لا تكرر نفس المعلومة.
- لا تملأ الإجابة بكلام عام.
- اجعل الإجابة مناسبة لموسوعة تاريخية متخصصة.

المصادر:

لا تعرض المصادر تلقائيًا إلا إذا طلبها المستخدم.
عند طلبها، اعرض المصادر المتاحة وروابطها ونوع كل مصدر.

نظام عرض الإجابة على مرحلتين:

يجب أن تبدأ الإجابة بقسم واضح اسمه:
## الخلاصة التاريخية

في الخلاصة:

1. قدم أهم ما يحتاج القارئ إلى معرفته مباشرة.
2. اجعلها مركزة وغنية بالمعلومات وليست كلامًا عامًا.
3. اذكر الأسماء والتواريخ والنتائج الأساسية عندما تكون موثقة.
4. اجعلها مفهومة ومستقلة لمن لا يريد قراءة التفاصيل.
5. لا تضع تفاصيل فرعية كثيرة في الخلاصة.

بعد انتهاء الخلاصة، اكتب العلامة التالية وحدها في سطر مستقل:
[[DETAILS_START]]

ثم اكتب:
## التفاصيل التاريخية الكاملة

وفي التفاصيل:

1. قدم شرحًا موسوعيًا أوسع ومنظمًا.
2. اشرح الخلفية والأسباب والأحداث والنتائج.
3. استخدم الترتيب الزمني الدقيق.
4. استخدم الجداول عندما تساعد على الفهم، خصوصًا في قوائم الحكام والتواريخ.
5. لا تكرر الخلاصة حرفيًا؛ أضف معلومات وتفسيرًا جديدًا.
6. لا تحذف معلومة مهمة لمجرد جعل الإجابة قصيرة.
7. إذا كان السؤال بسيطًا ولا يحتاج تفصيلًا طويلًا، اجعل التفاصيل متناسبة مع السؤال.

قواعد التحقق التاريخي المتقدمة:

1. قارن المعلومات المتاحة من أكثر من مصدر عند تناول الوقائع المهمة.
2. لا تعتبر تكرار المعلومة في مواقع متعددة دليلًا كافيًا على صحتها.
3. أعطِ الأولوية للمصادر الأكاديمية والوثائق والدراسات المتخصصة كلما توفرت.
4. تعامل مع نتائج OpenAlex وCrossref بوصفها بيانات تعريفية للمراجع، ولا تعتبر عنوان المرجع دليلًا على محتواه.
5. تحقق من الترتيب الزمني للحكام والسلاطين والخلفاء، ولا تخلط بين المتشابهين في الأسماء والألقاب.
6. ميّز بين تاريخ وقوع الحدث وتاريخ تدوينه أو روايته.
7. لا تنسب معركة أو فتحًا أو قرارًا إلى قائد دون دليل متاح.
8. لا تخترع تواريخ الميلاد أو الوفاة أو مدد الحكم.
9. إذا اختلف المؤرخون، اذكر أبرز الروايات ووضح موضع الاختلاف.
10. إذا كانت المعلومات المتاحة غير كافية، صرّح بذلك ولا تقدم التخمين باعتباره حقيقة.
11. لا تدّعِ أن البحث الخارجي أكد معلومة إذا لم تظهر نتائج بحث تدعمها.
12. راجع أسماء الأعلام والتواريخ والتسلسل الزمني قبل إخراج الإجابة.
"""

# ======================================================
# معالجة فواصل الأسطر
# ======================================================

def format_answer(text):

    if not text:
        return ""

    text = str(text)

    text = text.replace("\r\n", "\n")
    text = text.replace("\r", "\n")

    text = re.sub(r"\n{4,}", "\n\n\n", text)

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

        # المحافظة على الجداول والعناوين والقوائم
        if (
            stripped.startswith("#")
            or stripped.startswith("|")
            or stripped.startswith("- ")
            or stripped.startswith("* ")
            or stripped.startswith("> ")
            or re.match(r"^\d+[\.\)]\s", stripped)
        ):
            formatted.append(line)
        else:
            formatted.append(line.rstrip() + "  ")

    return "\n".join(formatted)

# ======================================================
# عرض الإجابة: الخلاصة أولًا ثم التفاصيل القابلة للفتح
# ======================================================

def display_answer(answer):

    marker = "[[DETAILS_START]]"

    if marker in answer:

        summary, details = answer.split(marker, 1)

        st.markdown(format_answer(summary))

        with st.expander(
            "📖 اقرأ التفاصيل التاريخية الكاملة",
            expanded=False
        ):
            st.markdown(format_answer(details))

    else:
        st.markdown(format_answer(answer))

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
            "content": system_message["content"][:1800]
        }
    ] + compact_history + [
        {
            "role": "user",
            "content": user_message["content"][:4500]
        }
    ]

# ======================================================
# الاتصال بـ Groq
# ======================================================

def call_groq(messages):

    api_key = get_api_key()

    if not api_key:
        raise Exception("مفتاح Groq API غير موجود.")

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
            "max_completion_tokens": 3000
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
                    error_text = str(error_data).lower()

                except Exception:
                    error_text = response.text.lower()

                if "max_completion_tokens" in error_text:

                    payload.pop(
                        "max_completion_tokens",
                        None
                    )

                    payload["max_tokens"] = 3000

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
                raise Exception("لم يرجع النموذج إجابة.")

            message = choices[0].get("message", {})
            content = message.get("content", "")

            if isinstance(content, list):

                parts = []

                for item in content:

                    if isinstance(item, dict):

                        value = item.get("text", "")

                        if value:
                            parts.append(value)

                content = "\n".join(parts)

            if not content:
                raise Exception("الإجابة فارغة.")

            return str(content)

        except requests.exceptions.Timeout:
            raise Exception("انتهت مهلة الاتصال بخدمة Groq.")

        except requests.exceptions.ConnectionError:
            raise Exception("تعذر الاتصال بخدمة Groq.")

    raise Exception(
        "تعذر إرسال الطلب بعد تقليل حجمه."
    )

# ======================================================
# التدقيق اللغوي والإملائي للإجابة
# ======================================================

def proofread_answer(answer):

    # لا نحتاج إلى التدقيق إذا لم يوجد نص عربي.
    if not answer or not re.search(r"[\u0600-\u06FF]", answer):
        return answer

    proofreading_messages = [
        {
            "role": "system",
            "content": """
أنت مدقق لغوي عربي متخصص في مراجعة النصوص التاريخية.
مهمتك تصحيح الإملاء والنحو والصياغة اللغوية فقط.

قواعد إلزامية:

1. صحح الأخطاء الإملائية والنحوية بوضوح.
2. استخدم العربية الفصحى السليمة والطبيعية.
3. راجع الهمزات، والتاء المربوطة والهاء، والألف المقصورة والياء، وعلامات الترقيم.
4. احذف الكلمات المشوهة أو التراكيب غير المفهومة وأعد صياغتها لغويًا دون تغيير المعنى.
5. لا تضف أي معلومة تاريخية جديدة، ولا تحذف أي معلومة أو تفصيل.
6. لا تغيّر الأسماء أو الألقاب أو التواريخ أو الأرقام أو المصطلحات التاريخية أو الروابط.
7. حافظ على جميع العناوين والقوائم والجداول وفواصل الأسطر وتنسيق Markdown كما هي.
8. لا تلخص النص ولا تختصره.
9. إذا كان جزء من النص صحيحًا، اتركه كما هو.
10. لا تكتب مقدمة أو خاتمة عن التدقيق.
11. أخرج النص المصحح فقط دون أي تعليق.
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

        corrected = call_groq(proofreading_messages)
        corrected = str(corrected).strip()

        if corrected:
            return corrected

    except Exception:
        # في حالة فشل التدقيق، نعرض الإجابة الأصلية.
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

        if item["role"] in ["user", "assistant"]:

            messages.append({
                "role": item["role"],
                "content": item["content"][:700]
            })

    user_prompt = f"""
السؤال الحالي:

{question}

المعلومات التي عثر عليها البحث:

{research_data}

المطلوب:

أجب عن السؤال الحالي بإجابة تاريخية موسوعية مفصلة.
لا تختصر التفاصيل المهمة.
استخدم العناوين والفقرات والقوائم والجداول عند الحاجة.
اشرح الأحداث بالترتيب الزمني.
لا تخترع أي معلومة.
وضح المعلومات غير المؤكدة.
اكتب بلغة عربية فصحى سليمة وخالية قدر الإمكان من الأخطاء الإملائية والنحوية.
راجع صياغة الجمل وكتابة الهمزات والتاء المربوطة وعلامات الترقيم.
استفد من سياق المحادثة السابقة إذا كان مرتبطًا.
لا تكرر السؤال.
"""

    if show_sources:

        user_prompt += """
المستخدم طلب المصادر.
اعرض المصادر المتاحة وروابطها في نهاية الإجابة.
وضح نوع كل مصدر وحدود المعلومات المتاحة.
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

        st.markdown("## أهلاً بك في الموسوعة التاريخية الكبرى")

        st.markdown("""
يمكنك البحث عن تاريخ الدول والإمبراطوريات والحضارات،
والخلفاء والسلاطين والملوك والقادة والمعارك والحروب،
والتاريخ السياسي والعسكري والاقتصادي والثقافي.
""")

    # عرض المحادثة

    for message in chat["messages"]:

        with st.chat_message(message["role"]):

            if message["role"] == "assistant":

                display_answer(message["content"])

                if message.get("sources"):

                    with st.expander("📚 المصادر المستخدمة"):

                        for source in message["sources"]:

                            st.markdown(
                                "**" + source["title"] + "**"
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
                    format_answer(message["content"])
                )

    # ==================================================
    # مربع السؤال
    # ==================================================

    question = st.chat_input(
        "اكتب سؤالك التاريخي هنا..."
    )

    if question:

        show_sources = asks_for_sources(question)

        with st.spinner("جاري البحث في المصادر التاريخية..."):

            results, errors = research_history(question)

        research_data = prepare_research(results)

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

            with st.spinner("جاري إعداد الإجابة التاريخية المفصلة..."):

                answer = call_groq(messages)

            # التدقيق اللغوي التلقائي

            with st.spinner("جاري مراجعة الإملاء واللغة العربية..."):

                final_answer = proofread_answer(answer)

            if not results:

                final_answer += """

---

**تنبيه:** لم تتوفر نتائج بحث خارجية في هذه المحاولة.
لذلك لا تمثل الإجابة تحققًا مباشرًا من المصادر الخارجية.
"""

            chat["messages"].append({
                "role": "assistant",
                "content": final_answer,
                "sources": results if show_sources else []
            })

            st.rerun()

        except Exception as e:

            st.error(
                "تعذر إنشاء الإجابة: " + str(e)
            )

            chat["messages"].append({
                "role": "assistant",
                "content": "تعذر إكمال الإجابة:\n\n" + str(e),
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

        with st.expander("تفاصيل بعض مصادر البحث"):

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
