""" "Tumhe kisne banaya?" jaise sawaal ka pakka jawab, bina AI ke (code decide karta hai). """
import re

CREATOR = "Atharva Tiwari"

# Banane wala kaam (made/built/developed...) + "tum/aap/you" dono hone chahiye,
# taaki "Dolo kisne banaya?" (dawai ki company) jaisa sawaal yahan na aaye.
_MAKE = re.compile(
    r"\b(made|make|built|build|created|create|developed|develop|designed|programmed|coded|owns?|owner|"
    r"creator|developer|maker|founder|banaya|banaye|bnaya|banai|banane|develop\s*kiya|malik|maalik)\b"
    r"|बनाया|बनाई|बनाने|डेवलप|मालिक|बनवल|बनवलं|बनवले|तयार\s*केल|निर्माता",
    re.IGNORECASE)
_YOU = re.compile(
    r"\b(you|your|u|ur|tum|tumhe|tumhein|tumko|tumhara|tumhari|aap|aapko|apko|aapka|apka|aapki|tujhe|"
    r"tera|teri|tereko|tula|tumhala)\b"
    r"|तुम|तुम्हें|तुमको|तुम्हारा|आप|आपको|आपका|तुझे|तेरा|तुला|तुम्हाला|तुमचा|तुझा",
    re.IGNORECASE)
_WHO = re.compile(r"\b(who|whose|kisne|kis\s+ne|kaun|kon|koni)\b|किसने|किस\s*ने|कौन|कोणी|कोणी|कुणी",
                  re.IGNORECASE)

REPLY = {
    "Hinglish": f"Mujhe {CREATOR} ne banaya hai 🙂 Main Dawai Darpan hoon, ek AI sahayak jo saasti generic "
                "dawai dhoondhne mein madad karta hai. Kisi dawai ka saasta option chahiye toh batayein.",
    "Hindi": "मुझे अथर्व तिवारी (Atharva Tiwari) ने बनाया है 🙂 मैं दवाई दर्पण हूँ, एक AI सहायक जो सस्ती जेनेरिक "
             "दवाई ढूँढने में मदद करता है। किसी दवाई का सस्ता विकल्प चाहिए तो बताइए।",
    "English": f"I was developed by {CREATOR} 🙂 I'm Dawai Darpan, an AI assistant that helps you find cheaper "
               "generic medicines. Tell me a medicine name to find its cheaper option.",
    "Marathi": "मला अथर्व तिवारी (Atharva Tiwari) यांनी बनवले आहे 🙂 मी दवाई दर्पण आहे, स्वस्त जेनेरिक औषध "
               "शोधायला मदत करणारा AI सहाय्यक. कोणत्या औषधाचा स्वस्त पर्याय हवा आहे ते सांगा.",
}


# "Can you tell me who made Dolo?" / "batao Dolo kisne banaya": yahan "you" sirf request hai, sawaal dawai ka hai
_REQUEST = re.compile(r"\b(can|could|will|would)\s+(you|u)\b|\b(tell|batao|bataiye|bata\s*do|bata\s*sakte|"
                      r"pata\s*hai)\b|बताओ|बताइए|बता\s*सकते|सांगा", re.IGNORECASE)


def is_creator_question(text):
    """ True jab user poochhe ki is app/bot ko kisne banaya. """
    text = text or ""
    if _REQUEST.search(text):                    # sirf seedha "tumhe kisne banaya" jaisa sawaal hi
        return False
    return bool(_MAKE.search(text) and _YOU.search(text) and _WHO.search(text)) or bool(
        re.search(r"\b(your|ur|tumhara|aapka|apka|tera)\s+(creator|developer|maker|founder|malik|maalik)\b",
                  text, re.IGNORECASE))


def creator_reply(language="Hinglish"):
    return REPLY.get(language, REPLY["Hinglish"])
