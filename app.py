
from fastapi import FastAPI, Request
from pydantic import BaseModel
from typing import Optional, Dict
import re

app = FastAPI(title="Marathi Chatbot (Simple Rule-based)")

# --- Simple intent patterns (Marathi + Hinglish) ---
INTENTS = {
    "greet": [
        r"^namaskar$",
        r"^namaste$",
        r"^hello$",
        r"^hi$",
        r"^hii$",
        r"^hey$",
        r"^kaay chalta$",
        r"^kasa ahes?$",
        r"^kashi ahes?$",
        r"^shubham$"
    ],
    "help": [
        r"madat",
        r"help",
        r"kashi? (madat|sahayya)",
        r"tu kay karu shakto",
        r"tula kay jamte"
    ],
    "timepass": [
        r"joke",
        r"vinod",
        r"hasavn",
        r"majja",
    ],
    "about": [
        r"tu kon",
        r"tujh(e|i) naav kai",
        r"kon banवल(e|i)(s)?",
        r"who are you",
        r"about you"
    ],
    "farewell": [
        r"bye",
        r"good ?night",
        r"good ?morning",
        r"thanks?",
        r"dhanyavad",
        r"thank you"
    ],
    "weather": [
        r"hava", r"mosam", r"weather"
    ],
    "resume": [
        r"resume", r"cv", r"biodata"
    ],
    "welding": [
        r"mig", r"tig", r"er70s", r"welding", r"robotic", r"yaskawa"
    ]
}

RESPONSES: Dict[str, str] = {
    "greet": "नमस्कार! मी तुमचा साधा मराठी चॅटबॉट आहे. कशात मदत करू?",
    "help": "मी साध्या प्रश्नांची उत्तरे देतो—हवामान (माहितीची ढोबळ चर्चा), विनोद, रिझ्युमे टिप्स, वेल्डिंगची बेसिक माहिती इ. तुमचा प्रश्न लिहा.",
    "timepass": "हा एक छोटा विनोद: शिक्षक: सांग, ‘परीक्षा’ कधी होते? विद्यार्थी: जेव्हा प्रश्नपत्रिका येते! 😄",
    "about": "मी एक सोपा नियमाधारित (rule-based) मराठी बॉट आहे. तुम्ही जे लिहिता त्यानुसार मी patterns मॅच करून उत्तर देतो.",
    "farewell": "धन्यवाद! पुन्हा भेटूया 👋",
    "weather": "मी लाईव्ह हवामान पाहू शकत नाही, पण तुमच्या ठिकाणासाठी ‘Mausam’ किंवा ‘Weather’ अॅप वापरू शकता. मला शहराचं नाव दिलंत तर सामान्य सल्ला देईन.",
    "resume": "OEM/ऑटो कंपन्यांसाठी रिझ्युमे टिप: उपलब्धी आकड्यांमध्ये लिहा (उदा. ‘OEE +8%’, ‘scrap -12%’), TPM/Kaizen, 5S, SOP, PPAP नमूद करा.",
    "welding": "ER70S-6 सारख्या वायरचे वापर Mild Steel MIG साठी होतात; क्लीनलीनेस, शिल्डिंग गॅस 80/20 Ar/CO2, योग्य वोल्टेज-वायरफीड महत्त्वाचे."
}

DEFAULT_RESPONSE = "माफ करा, मला हे नीट समजले नाही. थोडं वेगळ्या शब्दांत विचाराल का?"

class Message(BaseModel):
    sender_id: Optional[str] = "user"
    text: str

def detect_intent(text: str) -> Optional[str]:
    t = text.lower().strip()
    for intent, patterns in INTENTS.items():
        for pat in patterns:
            if re.search(pat, t):
                return intent
    return None

@app.get("/")
def root():
    return {"ok": True, "bot": "Marathi Simple Bot"}

@app.post("/message")
async def message(msg: Message):
    intent = detect_intent(msg.text or "")
    reply = RESPONSES.get(intent, DEFAULT_RESPONSE)
    return {"reply": reply, "intent": intent or "unknown"}
