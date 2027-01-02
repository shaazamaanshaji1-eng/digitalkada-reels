# bill: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('bld223', 'shop_owner', 'A', 'shop', 'ഡിജിറ്റൽ ഇൻവോയ്സ് നൽകുന്നത് എന്തിന്?', [('A', 'wide', 'സുരേഷേ, ഡിജിറ്റൽ ഇൻവോയ്സ് നൽകുന്നത് എന്തിന്?'), ('V', 'V', 'ബിനൂ, ബില്ലുകൾ സൂക്ഷിക്കാനും കണക്കുകൾ കൃത്യമാക്കാനും ഇത് വേണം.'), ('A', 'A', 'കസ്റ്റമേഴ്സിന് ഇത് അയച്ചു കൊടുക്കാൻ പറ്റുമോ?'), ('V', 'wide', 'തീർച്ചയായും, വാട്സാപ്പിൽ നേരിട്ട് അയച്ചു കൊടുക്കാം.'), ('V', 'V', 'ഇതിന്റെ കോസ്റ്റും ടൈംലൈനും പ്രോജക്ടിന് അനുസരിച്ച് മാറും.'), ('A', 'wide', 'ഞാൻ ഇത് ഉടൻ നടപ്പിലാക്കാം.')],
 'ഡിജിറ്റൽ ബില്ലുകൾ നൽകൂ\nസമയം ലാഭിക്കൂ', topics.CTAS['bill'][0], theme='new',
 cap_ml='ഡിജിറ്റൽ ഇൻവോയ്സ് നൽകുന്നത് കൊണ്ടുള്ള ഗുണങ്ങൾ എന്തൊക്കെയാണെന്ന് നോക്കാം. പേപ്പർ ബില്ലുകൾ ഒഴിവാക്കി സമയം ലാഭിക്കൂ. ഇത് പരീക്ഷിച്ചു നോക്കൂ.',
 cap_en='See the benefits of providing digital invoices. Save time by ditching paper bills. Try this out.',
 cap_mg='Digital invoice nalkunnathu konduulla gunangal enthanennu nokku. Paper bills ഒഴിവാക്കി time save cheyyuka. Ithu try cheyyuka.')

