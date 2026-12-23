# insta: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('igd232', 'shop_owner', 'B', 'teashop', 'ഓട്ടോമേഷൻ സമയപരിധി അറിയാമോ?', [('A', 'wide', 'വിഷ്ണൂ, കസ്റ്റമർക്ക് മെസ്സേജ് അയക്കാൻ ലിമിറ്റ് ഉണ്ടോ?'), ('V', 'V', 'അനൂ, അതെ, ഇരുപത്തിനാല് മണിക്കൂർ ആണ് പ്രധാന സമയപരിധി.'), ('A', 'A', 'അതിന് ശേഷം മെസ്സേജ് അയക്കാൻ പറ്റില്ലേ?'), ('V', 'wide', 'അവർ വീണ്ടും മെസ്സേജ് അയച്ചാൽ മാത്രമേ വീണ്ടും അയക്കാനാകൂ.'), ('V', 'V', 'ഈ നിയമം കൃത്യമായി പാലിക്കണം.'), ('A', 'wide', 'ഇനി ഈ കാര്യം ഓർത്തു വെക്കാം.')],
 'നിയമങ്ങൾ അറിഞ്ഞു മാത്രം\nപ്രവർത്തിക്കുക.', topics.CTAS['insta'][0], theme='new',
 cap_ml='മെസ്സേജിംഗ് സമയപരിധിയെക്കുറിച്ച് അറിയാമോ? ഇരുപത്തിനാല് മണിക്കൂർ നിയമം എന്താണെന്ന് മനസ്സിലാക്കൂ.',
 cap_en='Do you know about the messaging time limit? Understand the twenty-four hour rule.',
 cap_mg='Messaging time limit-ne patti ariyamo? Twenty four hour rule manassilakku.')
