# shop: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('spd128', 'boutique', 'A', 'shop', 'ഇൻസ്റ്റഗ്രാം പോരാ, ഓൺലൈൻ ഷോപ്പ് വേണോ?', [('A', 'wide', 'സുരേഷേ, ഇൻസ്റ്റഗ്രാമിൽ ലിങ്ക് ക്ലിക്ക് ചെയ്താൽ എട്\u200cസ്റ്റോർ വേണം എന്ന് പറയുന്നു. ശരിയാണോ?'), ('V', 'V', 'ബിനൂ, ഇൻസ്റ്റഗ്രാം ട്രാഫിക് നൽകും. പക്ഷേ ഓർഡർ എടുക്കാനും പേയ്മെന്റ് എടുക്കാനും വെബ്സൈറ്റ് തന്നെ വേണം.'), ('A', 'A', 'എപ്പോഴാണ് വെബ്സൈറ്റ് മുൻഗണനാ വിഷയമാകുന്നത്?'), ('V', 'wide', 'സ്വന്തം ബ്രാൻഡ് നിലനിർത്താനും കസ്റ്റമേഴ്സിനെ നേരിട്ട് ഇതിലേക്ക് നയിക്കാനും വേണമെങ്കിൽ സ്വന്തം വെബ്സൈറ്റ് ആണ് നല്ലത്.'), ('V', 'V', 'മാർക്കറ്റ് പ്ലേസുകളിൽ അവരുടെ നിയമങ്ങളും കമ്മീഷനും ഉണ്ട്. സ്വന്തം സൈറ്റിൽ തന്നെ കൺട്രോൾ ഉണ്ട്.'), ('A', 'wide', 'അച്യുതൻ, ഞാൻ ഓൺലൈൻ ഷോപ്പ് തുടങ്ങാം, പ്രധാനമായും സ്വന്തം ബ്രാൻഡിംഗിന്.')],
 'സ്വന്തം വെബ്സൈറ്റ്,\nസ്വന്തം ബ്രാൻഡ്.', topics.CTAS['shop'][0], theme='faq',
 cap_ml='ഇൻസ്റ്റഗ്രാം പേജ് മാത്രം മതിയോ? ഓൺലൈൻ ഷോപ്പ് തുടങ്ങുമ്പോൾ ഈ വ്യത്യാസം അറിയണം. കസ്റ്റമേഴ്സിനെ നേരിട്ട് കിട്ടാൻ വെബ്സൈറ്റ് വേണം. നിങ്ങളുടെ ബിസിനസിന് ഏതാണ് കൂടുതൽ അനുയോജ്യം?',
 cap_en='Is an Instagram page enough? You need to understand this difference when starting an online shop. A website is needed to get customers directly. Which one is more suitable for your business?',
 cap_mg='Instagram page matrom mityayo? Online shop thudangunpodol e vyyaasam ariyanum. Customers nerichch kittak website venam. Ningale business kuttukku more anuyojyam?')
