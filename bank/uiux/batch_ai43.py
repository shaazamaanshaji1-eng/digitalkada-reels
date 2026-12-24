# uiux: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('uxd214', 'app_owner', 'B', 'teashop', 'ഡിസൈൻ മാറ്റാൻ\nഇത്ര താമസമോ?', [('A', 'wide', 'വിഷ്ണൂ, എന്റെ ആപ്പിൽ ഒരു ചെറിയ മാറ്റം വരുത്താൻ ഡെവലപ്പർ ഒരുപാട് സമയം ചോദിക്കുന്നു.'), ('V', 'V', 'അനൂ, ഡിസൈൻ മാറ്റങ്ങൾ കോഡിംഗിൽ വരുത്തുന്നത് അത്ര എളുപ്പമല്ല. അത് പല കാര്യങ്ങളെ ബാധിക്കും.'), ('A', 'A', 'ഒരു ബട്ടൺ മാറ്റുന്നത് അത്ര വലിയ കാര്യമാണോ?'), ('V', 'wide', 'ബട്ടൺ മാറ്റുമ്പോൾ അതിന്റെ പ്രവർത്തനം എല്ലാ സ്ക്രീനിലും ശരിയാണോ എന്ന് നോക്കേണ്ടി വരും.'), ('V', 'V', 'അതുകൊണ്ടാണ് കോഡിംഗ് തുടങ്ങുന്നതിന് മുൻപ് ഡിസൈൻ ഫൈനൽ ആക്കാൻ പറയുന്നത്.'), ('A', 'wide', 'ഇനി മുതൽ ആദ്യം തന്നെ ഡിസൈൻ കൃത്യമായി പ്ലാൻ ചെയ്യാം.')],
 'ആദ്യം പ്ലാൻ ചെയ്യൂ\nസമയം ലാഭിക്കൂ', topics.CTAS['uiux'][0], theme='faq',
 cap_ml='ആപ്പ് ഡിസൈൻ മാറ്റങ്ങൾ വരുത്താൻ എന്തുകൊണ്ടാണ് സമയം എടുക്കുന്നത്? കോഡിംഗിലേക്ക് കടക്കുന്നതിന് മുൻപ് ഡിസൈൻ ഉറപ്പിക്കേണ്ടതിന്റെ പ്രാധാന്യം മനസ്സിലാക്കൂ. നിങ്ങളുടെ ഡിസൈൻ പ്രോസസ്സ് എങ്ങനെയുള്ളതാണ്?',
 cap_en='Why do design changes take time during development? Understand the importance of finalizing your design before starting to code. How do you handle your design process?',
 cap_mg='App design maattangal varuthan enthukondaanu samayam edukkunnath? Codingilekku kadakkunnathinu munpu design urappikkendathinte pradhanyam manassilaakku. Ningalude design process enganeyullathaanu?')

