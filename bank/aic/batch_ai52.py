# aic: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd238', 'shop_owner', 'A', 'shop', 'എഐ എഴുതുന്ന പോസ്റ്റിൽ തെറ്റ് വരുമോ?', [('A', 'wide', 'സുരേഷേ, എഐ ഉപയോഗിച്ച് ഡെയ്\u200cലി പോസ്റ്റ് ഇടുമ്പോൾ വിവരങ്ങളിൽ തെറ്റ് വരാൻ സാധ്യതയുണ്ടോ?'), ('V', 'V', 'ബിനൂ, നിയമങ്ങൾ കൃത്യമായി നൽകിയില്ലെങ്കിൽ എഐ പോസ്റ്റുകളിൽ തെറ്റായ കാര്യങ്ങൾ വന്നേക്കാം.'), ('A', 'A', 'അത് മാറ്റാൻ നമ്മൾ എന്താണ് ശ്രദ്ധിക്കേണ്ടത്?'), ('V', 'wide', 'എന്ത് പറയാം, എന്ത് പറയാൻ പാടില്ല എന്ന് വ്യക്തമായ റൂൾസ് സെറ്റ് ചെയ്യണം.'), ('V', 'V', 'ഓട്ടോമേറ്റ് ചെയ്യുന്നതിന് മുൻപ് എഴുതിയ കാര്യങ്ങൾ ഒരാൾ വായിച്ചു ഉറപ്പാക്കുന്നത് നല്ലതാണ്.'), ('A', 'wide', 'എന്നാൽ അത് മനസ്സിലാക്കി ഒരു ഗൈഡ്\u200cലൈൻ ആദ്യം തയ്യാറാക്കാം.')],
 'കൃത്യമായ വിവരങ്ങൾ കൊടുത്താൽ\nഎഐ പോസ്റ്റുകൾ സുരക്ഷിതമാക്കാം.', topics.CTAS['aic'][0], theme='crm',
 cap_ml='നിങ്ങളുടെ ബിസിനസ് പേജിൽ എഐ കണ്ടന്റ് ഉപയോഗിക്കുമ്പോൾ റൂൾസ് കൊടുക്കാറുണ്ടോ? തെറ്റായ വിവരങ്ങൾ പോസ്റ്റ് ചെയ്യപ്പെടാതിരിക്കാൻ കൃത്യമായ നിർദ്ദേശങ്ങൾ അത്യാവശ്യമാണ്. കൂടുതൽ അറിയാൻ ആഗ്രഹമുണ്ടോ?',
 cap_en='Are you setting proper rules before using AI for your business posts? Having a clear guidelines checklist stops factual errors. Want to know more about setting it up?',
 cap_mg='Ningale business pagil AI content use cheyyumpol rules kodukkaarundo? Cheyyaan paadillaatha kaaryangal munpe set cheyyaam. Kooduthal ariyan aagrahamundo?')

duo('acd240', 'agency', 'B', 'cafe', 'എഐ കണ്ടന്റ് ഓട്ടോമേഷൻ പ്ലാൻ ചെയ്യാം', [('A', 'wide', 'റോഷാ, സോഷ്യൽ മീഡിയയിൽ എഐ കണ്ടന്റ് സിസ്റ്റം എങ്ങനെ ശരിയായി പ്ലാൻ ചെയ്യാം?'), ('V', 'V', 'ആൽവിനേ, ക്യാപ്ഷനും പോസ്റ്റ് ആശയങ്ങളും ഡ്രാഫ്റ്റ് ചെയ്യാൻ എഐ ടൂളുകൾ ഉപയോഗിക്കാം.'), ('A', 'A', 'എന്നാൽ അത് നേരിട്ട് പോസ്റ്റ് ചെയ്യാമോ?'), ('V', 'wide', 'ചെയ്യാം, പക്ഷെ ഒരു ഹ്യൂമൻ ക്വാളിറ്റി ചെക്ക് നടത്തുന്നത് എപ്പോഴും സുരക്ഷിതമാണ്.'), ('V', 'V', 'കണ്ടന്റ് ഓട്ടോമേറ്റ് ചെയ്യുമ്പോൾ ബിസിനസിന് അനുയോജ്യമായ ടൂളുകൾ തിരഞ്ഞെടുക്കണം.'), ('A', 'wide', 'സമ്പ്രദായം മനസ്സിലാക്കി പ്ലാൻ തയ്യാറാക്കാം.')],
 'എഐ സഹായിക്കും പക്ഷെ\nക്വാളിറ്റി ചെക്ക് അത്യാവശ്യമാണ്.', topics.CTAS['aic'][0], theme='new',
 cap_ml='ഇൻസ്റ്റഗ്രാം പേജുകൾക്ക് എഐ വഴി കണ്ടന്റ് പ്ലാൻ ചെയ്യുന്നതിനെക്കുറിച്ച് ചിന്തിച്ചിട്ടുണ്ടോ? ആശയങ്ങൾ ഉണ്ടാക്കാനും ഷെഡ്യൂൾ ചെയ്യാനും ഓട്ടോമേഷൻ വഴി സാധിക്കും. നിങ്ങളുടെ ചിന്തകൾ പങ്കുവെക്കൂ?',
 cap_en='Thinking about setting up an AI content system for your Instagram? AI helps draft ideas while you keep complete control of quality. What is your workflow currently?',
 cap_mg='Instagram pagukalkku AI vazhi content plan cheyyunna karyam aalochichitto? Quality check urappakki automate cheyyaam. Ningalude abhiprayam enthaannu?')
