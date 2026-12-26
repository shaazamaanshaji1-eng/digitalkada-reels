# bill: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('bld151', 'service_business', 'A', 'hotellobby', 'ആര് പേ ചെയ്തു ആരുടേത് പെൻഡിങ്?', [('A', 'wide', 'ജെയ്സൺ, ആര് പണം തന്നു, ആര് തന്നില്ല എന്ന് എങ്ങനെ കൃത്യമായി അറിയും?'), ('V', 'V', 'നീതൂ, ഡിജിറ്റൽ പേയ്മെന്റ് ട്രാക്കിംഗ് സംവിധാനം ഉപയോഗിച്ചാൽ ഇത് എളുപ്പമാണ്.'), ('A', 'A', 'ഓട്ടോമാറ്റിക് ആയി അറിയാൻ പറ്റുമോ?'), ('V', 'wide', 'പണം ലഭിച്ച ഉടൻ സിസ്റ്റം വഴി ഓട്ടോമാറ്റിക് റസീപ്റ്റ് ജനറേറ്റ് ചെയ്യാം.'), ('V', 'V', 'ആരാണ് പണം നൽകിയത് എന്നതിന്റെ കൃത്യമായ റെക്കോർഡ് ലഭിക്കും.'), ('A', 'A', 'ഇടപാടുകൾ പരിശോധിക്കാൻ എളുപ്പമാണോ?'), ('V', 'wide', 'സ്റ്റാറ്റസ് പെട്ടെന്ന് പരിശോധിക്കാൻ സാധിക്കും.'), ('A', 'wide', 'ഈ സംവിധാനം ഉടൻ പരീക്ഷിക്കണം.')],
 'ഇടപാടുകൾ കൃത്യമായി\nട്രാക്ക് ചെയ്യാം', topics.CTAS['bill'][0], theme='new',
 cap_ml='ആര് പണം തന്നു, ആര് തന്നില്ല എന്ന് എങ്ങനെ കൃത്യമായി അറിയാം?',
 cap_en="How to track who paid and who hasn't paid easily.",
 cap_mg='Aaru panam thannu, aaru thannilla ennu engane krithyamayi aariyam?')

duo('bld153', 'nri_business', 'A', 'gulfoffice', 'ബില്ലിംഗ് സംവിധാനം ഓൺലൈൻ ആക്കണോ?', [('A', 'wide', 'ആസിഫേ, വിദേശത്തുനിന്നും നടത്തുന്ന ബിസിനസ്സിൽ ബില്ലിംഗ് ഓൺലൈൻ ആക്കുന്നത് എങ്ങനെ?'), ('V', 'V', 'ഷഹാനേ, ഡിജിറ്റൽ ഇൻവോയ്സ് സിസ്റ്റം വഴി എവിടെയാണെങ്കിലും ബില്ലുകൾ കൈകാര്യം ചെയ്യാം.'), ('A', 'A', 'കസ്റ്റമർക്ക് ബില്ലുകൾ എങ്ങനെ അയക്കും?'), ('V', 'wide', 'ഇമെയിൽ വഴിയോ ഡിജിറ്റൽ ലിങ്ക് വഴിയോ തൽക്ഷണം അയക്കാം.'), ('V', 'V', 'ഇടപാടുകളുടെ കൃത്യമായ കണക്കുകൾ എപ്പോഴും ലഭ്യമാകും.'), ('A', 'A', 'ഇത് ഉപയോഗിക്കാൻ ബുദ്ധിമുട്ടാണോ?'), ('V', 'wide', 'വളരെ ലളിതമായി ചെയ്യാൻ കഴിയും.'), ('A', 'wide', 'ഈ സൗകര്യം ഉടൻ ഉപയോഗിക്കണം.')],
 'എവിടെനിന്നും ചെയ്യാം\nഡിജിറ്റൽ ബില്ലിംഗ്', topics.CTAS['bill'][0], theme='crm',
 cap_ml='വിദേശത്തുനിന്നും നടത്തുന്ന ബിസിനസ്സിൽ ബില്ലിംഗ് ഓൺലൈൻ ആക്കുന്നത് എങ്ങനെ?',
 cap_en='How to make billing online for businesses managed from abroad.',
 cap_mg='Videshathuninnu nadathunna business-il billing online aakkunnathu engane?')
