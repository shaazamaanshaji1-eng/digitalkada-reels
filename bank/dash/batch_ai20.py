# dash: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dbd105', 'trader', 'B', 'shop', 'ഡാഷ്ബോർഡ് ചെയ്യാൻ\nഎത്ര പണം ചിലവാകും?', [('A', 'wide', 'സുരേഷേ, എന്റെ കടയിൽ ഒരു ഡാഷ്ബോർഡ് വെക്കണം, ഇതിന് ഒരുപാട് പണം ചിലവാകുമോ?'), ('V', 'V', 'ബിനൂ, ചിലവ് തീരുമാനിക്കുന്നത് നിങ്ങൾക്ക് എത്ര സ്ക്രീനുകൾ വേണം എന്നതിനെ ആശ്രയിച്ചാണ്.'), ('A', 'A', 'വേറെ എന്തൊക്കെ കാര്യങ്ങളാണ് ശ്രദ്ധിക്കേണ്ടത്?'), ('V', 'wide', 'നിലവിൽ നിങ്ങൾ ഉപയോഗിക്കുന്ന സോഫ്റ്റ്\u200cവെയറുമായി ഇത് കണക്ട് ചെയ്യാൻ പറ്റുമോ എന്ന് നോക്കണം.'), ('V', 'V', 'ഓരോ ബിസിനസ്സിന്റെയും ആവശ്യങ്ങൾ വ്യത്യസ്തമായതുകൊണ്ട് ഫീച്ചറുകൾക്കനുസരിച്ചേ കൃത്യമായി പറയാനാകൂ.'), ('A', 'wide', 'മനസ്സിലായി, എന്റെ ആവശ്യങ്ങൾ ആദ്യം കൃത്യമായി പ്ലാൻ ചെയ്യണം.')],
 'ആവശ്യങ്ങൾക്കനുസരിച്ച്\nഡാഷ്ബോർഡ് ഒരുക്കാം', topics.CTAS['dash'][0], theme='faq',
 cap_ml='ഡാഷ്ബോർഡ് നിർമ്മിക്കുന്നതിന് മുൻപ് നിങ്ങളുടെ ബിസിനസ്സിന് എന്തൊക്കെ വിവരങ്ങളാണ് ആവശ്യമെന്ന് പ്ലാൻ ചെയ്യുക. ഇത് പണം ലാഭിക്കാൻ സഹായിക്കും.',
 cap_en='Plan your requirements before building a dashboard. Features and integrations determine the overall effort. Message us to discuss.',
 cap_mg='Dashboard nirmikkunnathinu munpu business-inu enthu vivarangalanu avashyamennu plan cheyyuka. DM for details.')
