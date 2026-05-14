import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="CateringOS Pro",
    page_icon="🍽️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

st.markdown('''
<style>
@import url('https://fonts.googleapis.com/css2?family=Heebo:wght@300;400;500;600;700;800;900&display=swap');

html, body, [class*="css"] {
    direction: rtl;
    text-align: right;
    font-family: 'Heebo', sans-serif;
}

.stApp {
    background:
        radial-gradient(circle at top right, rgba(183,134,45,0.12), transparent 30%),
        radial-gradient(circle at bottom left, rgba(93,59,177,0.12), transparent 30%),
        #070b10;
    color: #f5f5f5;
}

section[data-testid="stSidebar"] {
    background: #080d13;
    border-left: 1px solid rgba(255,255,255,0.08);
}

.main-title {
    font-size: 42px;
    font-weight: 900;
    margin-bottom: 4px;
    color: #f5f5f5;
}

.sub-title {
    color: #9aa4b2;
    font-size: 18px;
    margin-bottom: 24px;
}

.logo {
    font-size: clamp(22px, 6vw, 30px);
    font-weight: 500;
    letter-spacing: 3px;
    text-align: center;
    margin-bottom: 2px;
    white-space: nowrap;
    line-height: 1.1;
}

.logo span {
    color: #d9a441;
}

.logo-pro {
    text-align: center;
    color: #d9a441;
    letter-spacing: 7px;
    font-size: 14px;
    margin-bottom: 28px;
    white-space: nowrap;
}

.card {
    background: rgba(14, 20, 29, 0.88);
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 22px;
    padding: 22px;
    box-shadow: 0 18px 40px rgba(0,0,0,0.22);
    margin-bottom: 18px;
}

.card-soft {
    background: rgba(14, 20, 29, 0.62);
    border: 1px solid rgba(255,255,255,0.07);
    border-radius: 18px;
    padding: 18px;
    margin-bottom: 14px;
}

.metric-card {
    background: rgba(14, 20, 29, 0.88);
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 20px;
    padding: 20px;
    min-height: 145px;
}

.metric-label {
    color: #d8dde6;
    font-size: 18px;
    font-weight: 700;
}

.metric-number {
    font-size: 44px;
    font-weight: 900;
    margin-top: 8px;
}

.metric-note {
    color: #8d98a8;
    font-size: 15px;
}

.green { color: #4ed06f; }
.gold { color: #d9a441; }
.purple { color: #a56cff; }
.blue { color: #5b8cff; }
.red { color: #ff5d66; }
.gray { color: #9aa4b2; }

.badge {
    display: inline-block;
    padding: 5px 12px;
    border-radius: 999px;
    font-size: 13px;
    font-weight: 700;
    border: 1px solid rgba(255,255,255,0.12);
    margin-left: 6px;
}

.badge-green {
    color: #4ed06f;
    background: rgba(78,208,111,0.12);
    border-color: rgba(78,208,111,0.3);
}

.badge-gold {
    color: #d9a441;
    background: rgba(217,164,65,0.12);
    border-color: rgba(217,164,65,0.3);
}

.badge-purple {
    color: #a56cff;
    background: rgba(165,108,255,0.12);
    border-color: rgba(165,108,255,0.3);
}

.badge-red {
    color: #ff5d66;
    background: rgba(255,93,102,0.12);
    border-color: rgba(255,93,102,0.3);
}

.lead-card {
    background: rgba(14,20,29,0.9);
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 24px;
    padding: 22px;
    margin-bottom: 18px;
}

.ai-box {
    background: rgba(78,208,111,0.08);
    border: 1px solid rgba(78,208,111,0.32);
    border-radius: 18px;
    padding: 16px;
    color: #dfffe7;
    margin-top: 14px;
}

.warning-box {
    background: rgba(217,164,65,0.08);
    border: 1px solid rgba(217,164,65,0.32);
    border-radius: 18px;
    padding: 16px;
    color: #ffe6aa;
    margin-top: 14px;
}

.danger-box {
    background: rgba(255,93,102,0.08);
    border: 1px solid rgba(255,93,102,0.32);
    border-radius: 18px;
    padding: 16px;
    color: #ffb6bc;
    margin-top: 14px;
}

.chat-client {
    background: rgba(255,255,255,0.07);
    border-radius: 18px;
    padding: 14px;
    margin: 12px 0;
    width: 78%;
    margin-left: auto;
}

.chat-ai {
    background: rgba(25,130,65,0.35);
    border-radius: 18px;
    padding: 14px;
    margin: 12px 0;
    width: 78%;
    margin-right: auto;
}

.small {
    font-size: 13px;
    color: #9aa4b2;
}

.stButton > button {
    border-radius: 14px;
    height: 46px;
    font-weight: 700;
}

@media (max-width: 768px) {
    .block-container {
        padding-top: 1rem !important;
        padding-left: 1rem !important;
        padding-right: 1rem !important;
        max-width: 100% !important;
    }

    .main-title {
        font-size: 34px !important;
        line-height: 1.15 !important;
        word-break: keep-all;
    }

    .sub-title {
        font-size: 16px !important;
        line-height: 1.5 !important;
    }

    .card, .lead-card, .metric-card, .card-soft {
        padding: 16px !important;
        border-radius: 18px !important;
        overflow-wrap: break-word;
    }

    .metric-number {
        font-size: 34px !important;
    }

    .chat-client, .chat-ai {
        width: 100% !important;
        margin-left: 0 !important;
        margin-right: 0 !important;
    }

    [data-testid="column"] {
        width: 100% !important;
        flex: 1 1 100% !important;
    }

    .stDataFrame {
        overflow-x: auto !important;
    }

    h1, h2, h3, p, div, span {
        word-break: keep-all;
    }
}
</style>
''', unsafe_allow_html=True)

leads = [
    {"id": 1248, "name": "מור ביטון", "status": "חדש", "event_type": "חינה", "date": "31.05.24", "guests": 150, "budget": "₪45,000", "score": 92, "recommendation": "מומלץ לשלוח הצעה עכשיו", "last": "לפני 15 דקות"},
    {"id": 1249, "name": "דניאל כהן", "status": "חם", "event_type": "מצווה", "date": "22.06.24", "guests": 220, "budget": "₪58,000", "score": 84, "recommendation": "הלקוח שאל על מחיר וקינוחים", "last": "לפני 47 דקות"},
    {"id": 1250, "name": "רועי לוי", "status": "ממתין", "event_type": "חתונה", "date": "14.07.24", "guests": 300, "budget": "₪92,000", "score": 68, "recommendation": "לחזור ללקוח, לא נענה להודעה", "last": "לפני 2 שעות"},
    {"id": 1251, "name": "יעל שטיינר", "status": "חדש", "event_type": "אירוע חברה", "date": "05.06.24", "guests": 80, "budget": "₪18,000", "score": 74, "recommendation": "לקוח חדש, לשלוח הצעה ראשונית", "last": "לפני 3 שעות"},
]

shopping_items = [
    ["אורז פרסי", "מזון יבש", "12 ק״ג", "₪8.90", "₪106.80", "חסר"],
    ["עגבניות", "ירקות", "18 ק״ג", "₪7.50", "₪135.00", "הוזמן"],
    ["בקבוקי שתייה 1.5L", "שתייה", "30 יח׳", "₪5.90", "₪177.00", "נקנה"],
    ["בצל יבש", "ירקות", "10 ק״ג", "₪8.90", "₪89.10", "לבדיקה"],
    ["פרגית עוף", "בשר", "4 ק״ג", "₪53.00", "₪212.00", "חסר"],
    ["מלפפונים", "ירקות", "5 ק״ג", "₪15.00", "₪75.00", "הוזמן"],
]

menus = [
    ["חינה פרימיום", "חינה", "100-300", "₪240", "₪98", "59%", "פעיל"],
    ["שבת חתן", "שבת חתן", "50-200", "₪160", "₪65", "54%", "פעיל"],
    ["חינה בסיס", "חינה", "80-200", "₪180", "₪75", "58%", "פעיל"],
    ["אירוע חברה", "אירוע חברה", "30-150", "₪130", "₪55", "48%", "טיוטה"],
    ["בר מתוקים", "תוספת", "30-300", "₪80", "₪28", "65%", "פעיל"],
]

def logo():
    st.markdown('<div class="logo">CATERING<span>OS</span></div><div class="logo-pro">PRO</div>', unsafe_allow_html=True)

def card(title, body="", cls="card"):
    st.markdown(f'<div class="{cls}"><h3>{title}</h3>{body}</div>', unsafe_allow_html=True)

def page_home():
    logo()
    st.markdown('<div class="main-title">בוקר טוב, דני</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-title">יש 3 דברים שדורשים טיפול היום</div>', unsafe_allow_html=True)
    card("היום בעסק", '''
    <div class="card-soft">🔴 ליד חדש מחכה לתשובה — התקבל לפני 18 דקות</div>
    <div class="card-soft">🟡 הצעת מחיר פתוחה — נשלחה לפני יומיים</div>
    <div class="card-soft">🟢 אירוע קרוב דורש קניות — חינה משפחתית 31.05.24</div>
    ''')
    c1, c2, c3, c4 = st.columns(4)
    with c1: st.markdown('<div class="metric-card"><div class="metric-label">לידים</div><div class="metric-number green">24</div><div class="metric-note">8 חדשים היום</div></div>', unsafe_allow_html=True)
    with c2: st.markdown('<div class="metric-card"><div class="metric-label">אירועים</div><div class="metric-number blue">7</div><div class="metric-note">3 השבוע</div></div>', unsafe_allow_html=True)
    with c3: st.markdown('<div class="metric-card"><div class="metric-label">הצעות מחיר</div><div class="metric-number gold">12</div><div class="metric-note">5 פתוחות</div></div>', unsafe_allow_html=True)
    with c4: st.markdown('<div class="metric-card"><div class="metric-label">קניות וספקים</div><div class="metric-number purple">6</div><div class="metric-note">3 רשימות פתוחות</div></div>', unsafe_allow_html=True)
    card("AI WhatsApp", '<span class="badge badge-green">2 שיחות צריכות אישור</span><br><br>ה־AI מנהל שיחות, אוסף פרטים ומכין תשובות לאישור.')
    card("הזדמנות חמה", "לקוח שחזר אחרי 30 יום. כדאי לשלוח הצעה מותאמת.")

def page_leads():
    logo()
    st.markdown('<div class="main-title">לידים</div><div class="sub-title">כל הפניות החדשות, החמות והממתינות לתשובה.</div>', unsafe_allow_html=True)
    st.radio("סינון", ["חדשים", "חמים", "ממתינים", "נסגרו"], horizontal=True)
    for lead in leads:
        st.markdown(f'''
        <div class="lead-card">
            <span class="badge badge-green">{lead["status"]}</span>
            <h2>{lead["name"]}</h2>
            <p class="gray">{lead["event_type"]} • {lead["date"]} • {lead["guests"]} אורחים</p>
            <div class="ai-box">✨ AI המלצה: {lead["recommendation"]}</div>
            <p class="small">{lead["last"]}</p>
        </div>
        ''', unsafe_allow_html=True)
        st.button(f"פתח ליד — {lead['name']}", key=f"open_{lead['id']}")

def page_single_lead():
    logo()
    lead = leads[0]
    st.markdown(f'<div class="main-title">{lead["name"]}</div><div class="sub-title">נפתח לפני 15 דקות • ליד #{lead["id"]}</div>', unsafe_allow_html=True)
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("ציון ליד", lead["score"])
    c2.metric("תקציב משוער", lead["budget"])
    c3.metric("כמות אורחים", lead["guests"])
    c4.metric("סוג אירוע", lead["event_type"])
    card("AI המלצה עכשיו", "הלקוחה פנתה לגבי תפריט פרימיום. מומלץ לא לשלוח מחיר מיד, אלא לאבחן עוד: שעה, אופי אירוע, רמת שירות וציפיות.")
    c1, c2, c3, c4 = st.columns(4)
    c1.button("צור הצעת מחיר")
    c2.button("שלח WhatsApp")
    c3.button("קבע תזכורת")
    c4.button("סמן כנסגר")
    card("סטטוס נוכחי", "הלקוחה מתעניינת ברצינות ומחכה להצעה. מצב: חם 🔥")
    card("ציר זמן", '''
    <div class="card-soft">10:45 התקבלה פנייה חדשה</div>
    <div class="card-soft">10:46 נשלחה הודעת WhatsApp אוטומטית</div>
    <div class="card-soft">10:58 הלקוחה ענתה</div>
    <div class="card-soft">11:02 נשלחה הצעת מחיר ראשונה</div>
    ''')

def page_ai_whatsapp():
    logo()
    st.markdown('<div class="main-title">AI WhatsApp</div><div class="sub-title">שיחה חכמה עם אבחון מכירה לפני הצעה.</div>', unsafe_allow_html=True)
    left, right = st.columns([1.3, 1])
    with left:
        card("שיחת WhatsApp", '''
        <div class="chat-client">שלום, אני מתכננת חינה ל־150 איש. אפשר לקבל הצעה?</div>
        <div class="chat-ai">בשמחה 🙏 כדי להתאים לך הצעה מדויקת, אשאל כמה פרטים: איפה האירוע, באיזו שעה, ומה הכי חשוב לך שיהיה?</div>
        <div class="chat-client">האירוע בגן אירועים בפתח תקווה, מתחיל ב־19:00 בערב.</div>
        <div class="chat-ai">מעולה. חשוב לי להבין אם את מחפשת יותר סגנון מכובד ושפע, או משהו קליל ומדויק?</div>
        ''')
        st.text_area("תשובה מוצעת", "תודה מור 🙏 אנחנו דואגים שהכיבוד יגיע מסודר, פרוס בזמן, בשפע, עם כתובת וליווי מלא — כדי שאת תגיעי לאירוע כאורחת. אשמח להבין עוד כמה פרטים כדי לבנות לך הצעה מדויקת.", height=140)
        c1, c2, c3, c4 = st.columns(4)
        c1.button("שלח ללקוח")
        c2.button("שאל שאלה")
        c3.button("שאל עוד")
        c4.button("העבר אליי")
        st.button("עצור AI לשיחה זו")
    with right:
        card("אבחון מכירה", '''
        <div class="card-soft">מה חשוב ללקוח: שפע, סדר, מינימום התעסקות</div>
        <div class="card-soft">הכאב המרכזי: פחד מחוסר אוכל והתעסקות ביום האירוע</div>
        <div class="card-soft">הצעה מתחרה: עדיין לא ידוע</div>
        <div class="card-soft">רמת דחיפות: בינונית־גבוהה</div>
        ''')
        card("פרטים שנאספו", "סוג אירוע: חינה<br>מיקום: פתח תקווה<br>כמות: 150 אורחים<br>שעה: 19:00")
        card("פרטים חסרים", "סגנון הגשה, צבעים ונראות, רגישויות למזון, תקציב יעד", "warning-box")
        card("גבולות AI לשיחה זו", "מותר לענות אוטומטית, מותר לשאול שאלות, אסור לשלוח מחיר בלי אישור.")

def page_quote():
    logo()
    st.markdown('<div class="main-title">הצעת מחיר</div><div class="sub-title">טיוטת הצעה לאישור לפני שליחה.</div>', unsafe_allow_html=True)
    c1, c2, c3 = st.columns(3)
    c1.metric("מחיר ללקוח", "₪8,400")
    c2.metric("רווח משוער", "₪4,700")
    c3.metric("עלות משוערת", "₪2,450")
    left, right = st.columns([1.2, 1])
    with left:
        card("אבחון הלקוח", "<b>מה חשוב ללקוח:</b> שקט ביום האירוע, שפע, נראות מכובדת<br><b>הכאב המרכזי:</b> פחד מחוסר אוכל והתעסקות<br><b>מה להדגיש:</b> אחריות מלאה, פריסה בזמן, ליווי עד סיום")
        card("רכיבי ההצעה", '''
        <div class="card-soft">כיבוד / תפריט — ₪5,550</div>
        <div class="card-soft">פריסה והקמה — ₪950</div>
        <div class="card-soft">ציוד וכלים — ₪450</div>
        <div class="card-soft">הובלה — ₪400</div>
        <div class="card-soft">שירות וליווי — ₪1,200</div>
        ''')
        card("ניסוח ללקוח", "מור יקרה, הכנתי לך הצעה שמותאמת בדיוק לאירוע שלך. המטרה היא שתגיעי רגועה, כשהכול מגיע מסודר, פרוס בזמן ובשפע, עם ליווי מלא עד שהכול מושלם.")
    with right:
        card("תבנית הצעה מומלצת", "חינה פרימיום — כיבוד עשיר, הגשה מכובדת, שירות מלא.")
        card("סיכום הצעה", "סה״כ לפני הנחה: ₪9,200<br>הנחה: ₪800<br><h2>סה״כ לתשלום: ₪8,400</h2>")
        card("גבולות AI להצעה זו", "מותר להכין טיוטה. אסור לשלוח מחיר לבד. אסור לבנות תפריט לבד. שליחה רק באישור.", "warning-box")
    c1, c2, c3, c4, c5 = st.columns(5)
    c1.button("שלח PDF")
    c2.button("שלח לוואטסאפ")
    c3.button("שמור טיוטה")
    c4.button("ערוך מחיר")
    c5.button("בקש אישור ממני")

def page_events():
    logo()
    st.markdown('<div class="main-title">אירועים</div><div class="sub-title">מבט חודשי על כל האירועים שלך.</div>', unsafe_allow_html=True)
    st.markdown('<div class="card"><h2>מאי 2026</h2></div>', unsafe_allow_html=True)
    days = list(range(1, 32))
    cols = st.columns(7)
    for i, d in enumerate(days):
        with cols[i % 7]:
            marker = ""
            if d in [3, 12, 17, 26]: marker = "🟡"
            if d in [6, 13, 19, 31]: marker = "🟢"
            if d in [10, 20, 30]: marker = "🔴"
            st.markdown(f'<div class="card-soft"><b>{d}</b><br>{marker}</div>', unsafe_allow_html=True)
    left, right = st.columns(2)
    with left:
        card("אירועים ב־12 במאי", '<div class="card-soft">משפחת ביטון — חינה — 150 אורחים — קניות לא סגורות</div><div class="card-soft">משפחת כהן — שבת חתן — 80 אורחים — מוכן</div>')
    with right:
        card("זיהוי החודש", "2 אירועים בלי רשימת קניות, אירוע אחד בלי צוות, 3 אירועים עם יתרה פתוחה.")

def page_shopping():
    logo()
    st.markdown('<div class="main-title">קניות</div><div class="sub-title">רשימת קניות לפי אירועים, כמויות ותפריטים.</div>', unsafe_allow_html=True)
    st.selectbox("בחר אירוע", ["חינה משפחת ביטון — 31.05.2026", "שבת חתן משפחת כהן", "אירוע חברה"])
    c1, c2, c3 = st.columns(3)
    c1.metric("מחיר הצעה ללקוח", "₪8,400")
    c2.metric("רווח משוער", "₪4,700")
    c3.metric("עלות קניות משוערת", "₪2,450")
    df = pd.DataFrame(shopping_items, columns=["מוצר", "קטגוריה", "כמות נדרשת", "מחיר ליחידה", "סה״כ", "סטטוס"])
    st.dataframe(df, use_container_width=True, hide_index=True)
    card("סיכום עלויות", "עלות קניות: ₪2,450<br>הובלה: ₪350<br>צוות: ₪900<br><h3>סה״כ עלות: ₪3,700</h3><h3 class='green'>רווח משוער: ₪4,700</h3>")
    card("תובנות AI", "מחיר העגבניות עלה ב־18%. ניתן לחסוך אם מחליפים ספק. 3 מוצרים חסרים ויש להשלים לפני סגירה.", "warning-box")

def page_menus():
    logo()
    st.markdown('<div class="main-title">תפריטים</div><div class="sub-title">ניהול תפריטים, רכיבים ומחירים.</div>', unsafe_allow_html=True)
    df = pd.DataFrame(menus, columns=["שם תפריט", "סוג", "טווח אורחים", "מחיר לאורח", "עלות משוערת", "רווח משוער", "סטטוס"])
    st.dataframe(df, use_container_width=True, hide_index=True)
    card("חינה פרימיום", "מתאים לחינה 100-300 אורחים<br>מחיר לאורח: ₪240<br>מינימום הזמנה: ₪8,000<br>תיאור קצר ל־AI: תפריט עשיר ויוקרתי לחינה, עם שפע, נראות מכובדת וליווי מלא.")
    card("גבולות AI עבור תפריט זה", "מותר להמליץ על התפריט ללקוח. אסור לשנות מחיר. אסור להוסיף או להסיר מנות. שליחה ללקוח רק אחרי אישור.", "warning-box")

def page_ai_settings():
    logo()
    st.markdown('<div class="main-title">הגדרות AI</div><div class="sub-title">כאן מגדירים מה ה־AI עושה לבד ומה דורש אישור.</div>', unsafe_allow_html=True)
    c1, c2, c3 = st.columns(3)
    with c1:
        card("אוטומטי", "✅ נהל שיחות עם לקוחות<br>✅ שאל שאלות אבחון<br>✅ פתח ועדכן לידים<br>✅ שלח פולואפים ותזכורות<br>✅ פתח אירועים אחרי סגירה<br>✅ צור רשימות קניות")
    with c2:
        card("דורש אישור", "⚠️ תפריטים<br>⚠️ הצעות מחיר<br>⚠️ בקשות מיוחדות", "warning-box")
    with c3:
        card("אסור", "❌ להמציא תפריט<br>❌ לשנות מחיר בלי אישור<br>❌ להתחייב לזמינות בלי אישור<br>❌ למחוק מידע<br>❌ לסגור עסקה בלי אישור", "danger-box")
    card("שיטת המכירה של העסק", "לא מוכרים אוכל או תפריט. מוכרים שקט, ודאות ואפס התעסקות. לפני מחיר או תפריט — מאבחנים: איפה האירוע, כמה אנשים, שעה, אופי האירוע, מה חשוב ללקוח, הצעות אחרות ומה כלול בהן.")

def page_profile():
    logo()
    st.markdown('<div class="main-title">פרופיל עסק</div><div class="sub-title">מקור האמת של העסק — מה שה־AI יודע ומשתמש בו.</div>', unsafe_allow_html=True)
    left, right = st.columns([1.4, 1])
    with left:
        card("פרטי עסק", "שם עסק: קייטרינג OS - קולינריה לאירועים<br>טלפון ראשי: 050-123-4567<br>WhatsApp עסקי: 050-123-4567<br>אימייל: info@cateringos.co.il<br>אתר: www.cateringos.co.il<br>אינסטגרם: @cateringos_official<br>כתובת: הנגר 6, אשדוד")
        card("זהות העסק", "יוקרתי • מקצועי • אמין • אישי • מסודר • שפע וטרי • שקט תעשייתי")
        card("הבטחת שירות", "מגיעים בזמן, שפע אמיתי, פריסה יפה ומסודרת, אוכל איכותי וטרי, ליווי מלא מאיתנו עד האירוע, אפס התעסקות בשבילך.")
    with right:
        card("לוגו / תמונת פרופיל", "כאן תעלה תמונת פרופיל או לוגו של העסק.")
        card("מה ה־AI יודע על העסק", "יודע איך לדבר בשם העסק<br>יודע את השירותים, הטון והאזורים<br>יודע תנאי תשלום ומדיניות ביטול<br>יודע סוגי אירועים שמתאימים לעסק<br>יודע גבולות ומה אסור להתחייב עליו")
        st.button("עדכן ידע AI")

with st.sidebar:
    logo()
    page = st.radio(
        "ניווט",
        ["בית", "לידים", "ליד בודד", "AI WhatsApp", "הצעת מחיר", "אירועים", "קניות", "תפריטים", "הגדרות AI", "פרופיל עסק"],
        index=0
    )
    st.markdown("---")
    st.caption("CateringOS AI")
    st.button("שאל את ה־AI")

if page == "בית":
    page_home()
elif page == "לידים":
    page_leads()
elif page == "ליד בודד":
    page_single_lead()
elif page == "AI WhatsApp":
    page_ai_whatsapp()
elif page == "הצעת מחיר":
    page_quote()
elif page == "אירועים":
    page_events()
elif page == "קניות":
    page_shopping()
elif page == "תפריטים":
    page_menus()
elif page == "הגדרות AI":
    page_ai_settings()
elif page == "פרופיל עסק":
    page_profile()
