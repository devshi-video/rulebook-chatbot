"""Word help for the search: common words to ignore, and Hindi/Hinglish or everyday words -> words used in rule books.

Add your own words here when the bot misses a question. This is the easiest way to improve the score.
"""

IGNORE = set("""
a an the is are am was were be been do does did can could may might will would shall should must have has had i me my mine we our us you your
it its this that these those there here of to in on at by for from with without and or not no if when what which who whom whose how why where
much many get got give gives take want need needed about into any some so then than as after before during until up out over
please tell happen happens allowed allow rule rules college student students
क्या है हैं हूँ हूं हो का की के को में मे से पर तक और या तो भी ही मैं मुझे मेरा मेरी मेरे हम आप कब कहाँ कहां कौन कैसे क्यों कितना कितनी कितने कोई
चाहिए सकते सकता सकती सकूँ करना करनी करने कर होगा होगी होता होती लिए अगर वापस जाना आना बजे मिलेगा मिलेगी मिलता एक ले लेना देना जा जाते रख रखना आया आई ja le rakh aaya
kya hai hain ho ka ki ke ko mein me se par tak aur ya toh to bhi hi main mujhe mera meri mere hum aap kab kahan kaun kaise kyun
kitna kitni kitne koi chahiye sakte sakta sakti karna karni karne kar hoga hogi hota hoti liye agar jana aana baje milega milegi hone dena ek
""".split())

# word in the question -> words to search for in the PDF
MEANING = {
    # Hindi (Devanagari)
    "हाज़िरी": "attendance", "हाजिरी": "attendance", "उपस्थिति": "attendance", "अटेंडेंस": "attendance",
    "फीस": "fee fees", "फ़ीस": "fee fees", "पैसा": "fee refund", "पैसे": "fee refund", "जुर्माना": "fine", "फाइन": "fine",
    "छुट्टी": "leave", "बीमार": "medical doctor", "डॉक्टर": "doctor", "परीक्षा": "exam", "एग्जाम": "exam", "पेपर": "exam",
    "किताब": "book", "किताबें": "book", "लाइब्रेरी": "library", "पुस्तकालय": "library", "हॉस्टल": "hostel", "फोन": "phone mobile", "फ़ोन": "phone mobile",
    "मोबाइल": "mobile phone", "रात": "pm return gate", "नकल": "cheating", "रैगिंग": "ragging", "सज़ा": "suspended fine", "सजा": "suspended fine",
    "खाना": "food mess dinner", "कपड़े": "dress", "गाड़ी": "parking vehicle", "बाइक": "two-wheeler parking", "बस": "bus buses", "नौकरी": "placement",
    "पास": "passing", "फेल": "fail supplementary", "खो": "lost", "गुम": "lost", "लेट": "late", "देर": "late",
    # Hinglish (Hindi in English letters)
    "hazri": "attendance", "haziri": "attendance", "paisa": "fee refund", "paise": "fee refund", "jurmana": "fine", "chutti": "leave", "chhutti": "leave",
    "bimar": "medical doctor", "beemar": "medical doctor", "pariksha": "exam", "kitab": "book", "kitaab": "book", "raat": "pm return gate",
    "nakal": "cheating", "saza": "suspended fine", "khana": "food mess dinner", "kapde": "dress", "gaadi": "parking vehicle", "naukri": "placement",
    "kho": "lost", "gum": "lost", "der": "late",
    # everyday English -> rule book English
    "minimum": "least", "money": "fee refund", "refund": "refund refunded", "punishment": "suspended fine", "penalty": "fine", "sick": "medical doctor", "ill": "medical doctor",
    "job": "placement", "jobs": "placement", "bike": "two-wheeler parking", "scooter": "two-wheeler parking", "copying": "cheating", "copy": "cheating",
    "id": "identity card", "clothes": "dress", "timing": "open", "timings": "open", "borrow": "borrow", "revaluation": "rechecking", "recheck": "rechecking",
    "below": "below", "curfew": "return gate", "laptop": "laptop", "marks": "mark", "food": "food mess dinner", "smartwatch": "smart watch",
}
