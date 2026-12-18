# aic: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd137', 'busy_owner', 'B', 'office', 'എഐ എഴുതിയ കണ്ടന്റിൽ ഇത് ശ്രദ്ധിച്ചോ?', [('A', 'wide', 'രാഹുലേ, ബിസിനസ് പോസ്റ്റുകൾ എഐ വെച്ച് മാത്രം ചെയ്താൽ മതിയോ?'), ('V', 'V', 'നേഹേ, പോസ്റ്റുകൾ വേഗത്തിൽ ഉണ്ടാക്കാം, പക്ഷെ ചില കാര്യങ്ങൾ ശ്രദ്ധിക്കണം.'), ('A', 'A', 'എന്തൊക്കെയാണ് പ്രധാനമായും നോക്കേണ്ടത്?'), ('V', 'wide', 'ബ്രാൻഡിന്റെ വ്യക്തമായ റൂൾസ് എഐക്ക് നൽകണം.'), ('V', 'V', 'ചെക്ക് ചെയ്യാതെ ഓട്ടോമേറ്റ് ചെയ്താൽ തെറ്റായ വിവരങ്ങൾ വരാം.'), ('A', 'wide', 'എന്നാൽ അത് മനസ്സിലാക്കി സിസ്റ്റം മാറ്റാം.')],
 'റൂൾസ് കൊടുത്ത് മാത്രം\nഎഐ പോസ്റ്റുകൾ ചെയ്യൂ', topics.CTAS['aic'][0], theme='crm',
 cap_ml='എഐ കണ്ടന്റ് ഓട്ടോമേഷൻ ചെയ്യുമ്പോൾ ബിസിനസ് റൂൾസ് വ്യക്തമായി നൽകണം. ക്വാളിറ്റി ചെക്ക് ഉറപ്പാക്കി മാത്രം പോസ്റ്റുകൾ ചെയ്യുക. പോസ്റ്റുകൾ ഇടാൻ ബുദ്ധിമുട്ട് അനുഭവപ്പെടുന്നുണ്ടോ?',
 cap_en='When using AI for business content, set clear rules and ensure quality checks before publishing. Are you struggling to keep up with daily social media posts?',
 cap_mg='AI content automation cheyyumpol business rules vyakthamayi nalkanam. Quality check urappaakki mathram post cheyyaam. Post idan budhimuttu undo?')

duo('acd138', 'shop_owner', 'B', 'shop', 'എഐ കൊണ്ട് ദിവസവും പോസ്റ്റ് സാധ്യമാണോ?', [('A', 'wide', 'സുരേഷേ, എല്ലാ ദിവസവും സോഷ്യൽ മീഡിയ പോസ്റ്റുകൾ എങ്ങനെ ചെയ്യാം?'), ('V', 'V', 'ബിനൂ, എഐ ഉപയോഗിച്ച് ക്യാപ്ഷനും പോസ്റ്റ് ഐഡിയകളും റെഡിയാക്കാം.'), ('A', 'A', 'ഇത് തനിയെ പോസ്റ്റ് ചെയ്യാൻ പറ്റുമോ?'), ('V', 'wide', 'ഓട്ടോമേറ്റഡ് സിസ്റ്റം വഴി പോസ്റ്റുകൾ ഷെഡ്യൂൾ ചെയ്യാം.'), ('V', 'V', 'എന്നാലും മനുഷ്യരുടെ ഒരു ഫൈനൽ ചെക്കിംഗ് നിർബന്ധമാണ്.'), ('A', 'wide', 'ഞാൻ ഈ രീതി ഉടൻ ട്രൈ ചെയ്യാം.')],
 'എഐ ഓട്ടോമേഷൻ വഴി\nദിവസവും പോസ്റ്റ് ചെയ്യാം', topics.CTAS['aic'][0], theme='faq',
 cap_ml='ഐഡിയകളും ക്യാപ്ഷനുകളും എഐ വഴി വേഗത്തിൽ ഉണ്ടാക്കി ഓട്ടോമേറ്റ് ചെയ്യാം. കൃത്യമായ റിവ്യൂ നടത്തിയാൽ സമയം ഒരുപാട് ലാഭിക്കാം. ഇതിനെക്കുറിച്ച് കൂടുതൽ അറിയേണ്ടതുണ്ടോ?',
 cap_en='Draft captions and post ideas faster with AI automation systems. Save time while keeping total quality control. Do you want to know more about this?',
 cap_mg='Ideakalum captionsum AI vazhi vegathil undakki automate cheyyam. Krithyamaya review nadathiyal samayam labhikkam. Ithinekkurichu kooduthal ariyanmo?')
