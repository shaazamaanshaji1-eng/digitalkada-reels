# book: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('bkd086', 'salon', 'A', 'teashop', 'പുതിയ ബിസിനസ് തുടങ്ങുന്ന സുഹൃത്തിന്\nബുക്കിംഗ് സിസ്റ്റം വേണോ?', [('A', 'wide', 'വിഷ്ണൂ, സുഹൃത്ത് ഒരു പുതിയ സലൂൺ തുടങ്ങുന്നുണ്ട്, ഓൺലൈൻ ബുക്കിംഗ് നൽകേണ്ടതുണ്ടോ?'), ('V', 'V', 'അനൂ, തുടക്കത്തിൽ തന്നെ ഓൺലൈൻ അപ്പോയിന്റ്മെന്റ് വെക്കുന്നത് കസ്റ്റമർക്ക് എളുപ്പമാകും.'), ('A', 'A', 'അതിന് വലിയ ചെലവുകൾ വരുമോ?'), ('V', 'wide', 'ആവശ്യമുള്ള ഫീച്ചറുകളും സ്ക്രീനുകളും അനുസരിച്ചാണ് അതിന്റെ നിർമ്മാണം മാറുന്നത്.'), ('V', 'V', 'ചെറിയ രീതിയിൽ തുടങ്ങി പിന്നീട് ഫീച്ചറുകൾ കൂട്ടാവുന്നതാണ്.'), ('A', 'wide', 'ഞാൻ ഈ കാര്യം അവനോട് തീർച്ചയായും പറയാം.')],
 'സലൂൺ തുടങ്ങുന്ന സുഹൃത്തിന്\nഈ വിവരങ്ങൾ അയച്ചുകൊടുക്കൂ', topics.CTAS['book'][0], theme='crm',
 cap_ml='പുതിയ സലൂൺ അല്ലെങ്കിൽ ക്ലിനിക്ക് തുടങ്ങാൻ ആഗ്രഹിക്കുന്നവർ തുടക്കത്തിൽ തന്നെ ഓൺലൈൻ ബുക്കിംഗ് സൗകര്യം നൽകുന്നത് നല്ലതാണ്. നിങ്ങളുടെ ആവശ്യത്തിന് അനുസരിച്ച് ഫീച്ചറുകൾ ക്രമീകരിക്കാം. സലൂൺ തുടങ്ങാൻ പോകുന്ന നിങ്ങളുടെ സുഹൃത്തിന് ഈ വീഡിയോ അയച്ചുകൊടുക്കൂ.',
 cap_en='Starting a new salon or shop? Setting up an online booking system early helps organize your customer appointments efficiently. Send this video to a friend starting a shop.',
 cap_mg='Puthiya salon allenkil clinic thudangaan aagrahikkunnavar thudakkathil thanne online booking saukaryam nalkunnathu nallathaane. Ningalude aavashyathinu anusarichu features krameekarikkam. Salon thudangaan pogunna ningalude suhruthinu ee video ayachukodukkoo.')
