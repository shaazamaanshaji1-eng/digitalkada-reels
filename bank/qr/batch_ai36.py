# qr: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('qrd173', 'restaurant', 'A', 'shop', 'മെനു കാർഡ് വീണ്ടും\nപ്രിന്റ് ചെയ്യുന്നത് ഒഴിവാക്കാമോ?', [('A', 'wide', 'സുരേഷേ, റെസ്റ്റോറന്റിൽ ഐറ്റംസ് മാറുമ്പോഴൊക്കെ മെനു കാർഡ് വീണ്ടും അടിക്കുന്നത് വലിയ പണിയാണ്.'), ('V', 'V', 'ബിനൂ, അതിന് ഒരു ക്യൂആർ മെനു സെറ്റ് ചെയ്താൽ മതിയല്ലോ. ഫോണിൽ തന്നെ എല്ലാം കാണാം.'), ('A', 'A', 'അപ്പോൾ വിലയോ മറ്റോ മാറ്റണമെങ്കിൽ പുതിയ പ്രിന്റ് വേണ്ടിവരില്ലേ?'), ('V', 'wide', 'ഒരിക്കലുമില്ല. ബാക്ക് എൻഡിൽ മാറ്റം വരുത്തിയാൽ കസ്റ്റമർ സ്കാൻ ചെയ്യുമ്പോൾ പുതിയത് വരും.'), ('V', 'V', 'എത്ര പേജുകൾ ഉണ്ടെന്നതും ഫീച്ചറുകളും നോക്കിയാണ് ഇത് ചെയ്തു തീർക്കാനുള്ള സമയം മാറുന്നത്.'), ('A', 'wide', 'എന്നാൽ ഇത് ലാഭമാണല്ലോ, എനിക്ക് ഇതിനെക്കുറിച്ച് കൂടുതൽ അറിയണം.')],
 'മെനു മാറ്റാൻ\nക്യൂആർ മതി', topics.CTAS['qr'][0], theme='faq',
 cap_ml='നിങ്ങളുടെ റെസ്റ്റോറന്റിൽ മെനു കാർഡ് അടിച്ചു മടുത്തോ? ക്യൂആർ മെനുവിലേക്ക് മാറുന്നതിനെക്കുറിച്ച് അറിയേണ്ടതെല്ലാം. കൂടുതൽ വിവരങ്ങൾക്ക് മെസേജ് ചെയ്യൂ.',
 cap_en='Tired of reprinting menu cards for your restaurant? Learn how QR menus can simplify your business updates. Message us to know more.',
 cap_mg='Ningalude restaurant-il menu card adichu madutho? QR menu-vilekk marunnathine kurich ariyanam. Kooduthal vivarangalkk message cheyyoo.')
