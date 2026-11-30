from about import is_creator_question, creator_reply

ASK = ["who made you?", "Who developed you", "who is your creator", "your developer kaun hai",
       "tumhe kisne banaya?", "aapko kisne banaya hai", "tujhe kisne bnaya", "Kisne banaya aapko?",
       "तुम्हें किसने बनाया?", "आपको किसने बनाया है", "तुला कोणी बनवले?", "तुम्हाला कोणी तयार केले",
       "who built u", "aapka malik kaun hai"]
NOT = ["Dolo 650 kisne banaya?", "who makes Dolo 650", "Dolo 650 ka generic batao", "can you find Pan-D for me",
       "kya main acidity mein Eno le sakta hoon", "मुझे बुखार है", "aap kaise ho", "what is your name",
       "Crocin kis company ne banayi", "who manufactures Augmentin", "can you tell me who made Dolo 650",
       "batao Dolo kisne banaya", "aap bata sakte ho Crocin kisne banayi"]


def test_creator_questions_are_caught():
    for q in ASK:
        assert is_creator_question(q), q


def test_medicine_questions_are_not_caught():
    for q in NOT:
        assert not is_creator_question(q), q


def test_reply_names_atharva_in_every_language():
    for lang in ("Hinglish", "Hindi", "English", "Marathi"):
        assert "Atharva" in creator_reply(lang)
