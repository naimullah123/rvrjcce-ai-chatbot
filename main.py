from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import json
import re

app = FastAPI()

# ---------------- CORS ----------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# ---------------- LOAD DATA ----------------
with open("college_data.json", "r", encoding="utf-8") as f:
    DATA = json.load(f)

class Query(BaseModel):
    message: str

# ---------------- GREETINGS ----------------
GREETINGS = [
    "hi", "hello", "hey", "hlo","yeah"," ",
    "good morning", "good afternoon", "good evening"
]

# ---------------- INTENT MAP ----------------
INTENT_KEYWORDS = {
    "home": ["home","RVRJC"],
    "about":["about rvr","about college"],
    "history":["history"],
    "vision": ["vision"],
    "mission": ["mission"],
    "principal": ["principal"],
    "directors": ["director","directors"],
    "founders": ["founder", "promoter"],
    "autonomous": ["ranking", "recognition"],
    "placements": ["placement", "job", "company", "recruitment","training","placement cell"],
    "placement_statistics": ["placement statistics", "placement details"],
    "results": ["result", "marks"],
    "examinations": ["exam", "exam cell"],
    "fee_structure": ["fee structure" ,"fees for"],
    "bus_fee": ["bus fees", "fees"],
    "hostal_fee": ["hostal fees", "fees"],
    "fee_payments": ["fee payment", "pay fees"],
    "academic_calendar": ["academic calendar", "calendar"],
    "academic_regulations": ["regulation", "rules"],
    "scholarships": ["scholarship"],
    "academics": ["academics", "courses"],
    "departments": ["departments", "branches",],
    "ncc": ["ncc","national cadet corps"],
    "nss": ["nss","national service scheme"],
    "sports": ["sports"],
    "cultural_club":["culturals","clubs", "sico","extracurricular"],
    "student_organizations": ["student organization", "clubs"],
    "eapcet": ["eapcet","eapcet rank","eapcet cutoff"],
    "helpline": ["helpline","phone number","helpline number"],
    "research_and_development": ["research", "r&d"],
    "campus_map": ["campus map", "location"]
}

DEPARTMENT_MAP = {
    "chemical": "chemical_engineering",
    "chemical engineering":"chemical_engineering",
    "chemaical department":"chemical_department",
    "civil engineering": "civil",
    "civil department": "civil",
    "civil": "civil",
    "cse": "cse",
    "computer science of engineering": "cse",
    "computer science" : "cse",
    "csbs": "csbs",
    "business system department" : "csbs",
    "data science department": "csd",
    "csd": "csd",
    "data science": "csd",
    "ai & ml": "csm",
    "Machine Learning" : "csm",
    "artificial intelligence": "csm",
    "internet of things": "cso",
    "iot": "cso",
    "ece": "ece",
    "electronics": "ece",
    "IT": "it",
    "information technology": "it",
    "mechanical": "mechanical_engineering",
    "mba": "management_sciences",
    "management": "management_sciences",
    "mca": "computer_applications",
    "maths": "mathematics_humanities",
    "humanities": "mathematics_humanities",
    "chemistry": "chemistry_department"
}

# ---------------- HELPERS ----------------
def clean_text(text: str):
    return re.sub(r"[^a-zA-Z0-9 ]", "", text.lower())

def is_greeting(q):
    return q.strip() in GREETINGS

def detect_department(q):
    for key, value in DEPARTMENT_MAP.items():
        if key in q:
            return value
    return None

def detect_intent(q):
    for intent, keywords in INTENT_KEYWORDS.items():
        for kw in keywords:
            if kw in q:
                return intent
    return None

def format_reply(title, content, link=None, button_text=" 👈 to know more Visit this page"):
    if link:
        return f"""{title} {content} "{link}" {button_text}"""
    else:
        return f"""{title} {content}"""

# ---------------- API ----------------
@app.post("/chat")
def chat(query: Query):
    q = clean_text(query.message)

    # 0️⃣ Greeting detection
    if is_greeting(q):
        return {
            "reply": format_reply(
                "Hello 👋",
                "I am the AI assistant for RVR & JC College of Engineering. "
                "You can ask me about departments, academics, results, "
                "placements, campus facilities, and more."
            )
        }

    # 1️⃣ Department detection
    dept = detect_department(q)
    if dept and dept in DATA:
        d = DATA[dept]
        title = dept.replace("_", " ").title()
        return {
            "reply": format_reply(
                title,
                d["content"],
                d["link"],
                "Visit official department page"
            )
        }

    # 2️⃣ General intent detection
    intent = detect_intent(q)
    if intent and intent in DATA:
        d = DATA[intent]
        title = intent.replace("_", " ").title()
        return {
            "reply": format_reply(
                title,
                d["content"],
                d["link"]
            )
        }

    # 3️⃣ Fallback
    return {
        "reply": "Sorry 😔, I can help only with official information related to RVR & JC College of Engineering."
    }
