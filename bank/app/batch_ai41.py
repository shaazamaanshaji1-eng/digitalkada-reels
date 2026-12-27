# app: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('apd194', 'delivery_business', 'A', 'canteen', 'ആപ്പ് പ്ലാൻ ചെയ്യാൻ ആരുടെ സഹായം വേണം?', [('A', 'wide', 'അമലേ, ഒരു പുതിയ ആപ്പ് പ്ലാൻ ചെയ്യുമ്പോൾ എവിടെ തുടങ്ങണം?'), ('V', 'V', 'ആതിരേ, ആദ്യം കസ്റ്റമറുടെ ആവശ്യങ്ങൾ എന്താണെന്ന് കൃത്യമായി ചോദിച്ചു മനസ്സിലാക്കണം.'), ('A', 'A', 'അത് മാത്രം മതിയോ?'), ('V', 'wide', 'അല്ല, ഡെവലപ്പറെ ഏൽപ്പിക്കുന്നതിന് മുൻപ് ഫീച്ചറുകൾ ലിസ്റ്റ് ചെയ്യണം.'), ('V', 'V', 'ഡോമൈനും അഡ്മിൻ ആക്സസും നിങ്ങളുടെ പേരിൽ തന്നെയാണെന്ന് ഉറപ്പാക്കണം.'), ('A', 'wide', 'ഈ കാര്യങ്ങൾ തീർച്ചയായും ശ്രദ്ധിക്കാം.')],
 'ആപ്പ് പ്ലാനിങ്\nവളരെ ശ്രദ്ധയോടെ ചെയ്യുക', topics.CTAS['app'][0], theme='faq',
 cap_ml='ഒരു ആപ്പ് പ്ലാൻ ചെയ്യുമ്പോൾ ശ്രദ്ധിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ എന്തൊക്കെയാണ്? നിങ്ങളുടെ സംശയങ്ങൾ ചോദിക്കൂ.',
 cap_en='How to properly plan a mobile app project for your business without making mistakes.',
 cap_mg='Oru app plan cheyyumbol shraddhikkenda pradhana karyangal enthenkilum undo? Ningalude sanchayangal chodikku.')

