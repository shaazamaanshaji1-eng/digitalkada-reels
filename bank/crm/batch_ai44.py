# crm: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('crd196', 'education_agent', 'B', 'classroom', 'എക്സലിൽ ലീഡ്സ് വെച്ചാൽ\nഎന്താണ് കുഴപ്പം?', [('A', 'wide', 'ആദർശേ, ഞാൻ കുട്ടികളുടെ ഡീറ്റെയിൽസ് എല്ലാം എക്സലിൽ ആണ് വെക്കുന്നത്, അതിൽ എന്തെങ്കിലും കുഴപ്പമുണ്ടോ?'), ('V', 'V', 'നിമ്മീ, ലിസ്റ്റ് മാത്രം വെക്കാൻ എക്സൽ നല്ലതാണ്, പക്ഷെ ഫോളോ അപ്പ് ചെയ്യാൻ പ്രയാസമാണ്.'), ('A', 'A', 'അതായത് കുട്ടി ഇപ്പോൾ ഏത് സ്റ്റേജിൽ ആണെന്ന് പെട്ടെന്ന് അറിയില്ല എന്നാണോ?'), ('V', 'wide', 'അതെ, അഡ്മിഷൻ എടുത്തവർക്കും എടുക്കാത്തവർക്കും കൃത്യമായ നോട്ട്സ് വെക്കാൻ സിആർഎം ആണ് നല്ലത്.'), ('V', 'V', 'ഒരേ നമ്പറിൽ നിന്ന് വീണ്ടും എൻക്വയറി വരുമ്പോൾ ഡ്യൂപ്ലിക്കേറ്റ് വരുന്നത് ഒഴിവാക്കാനും ഇത് സഹായിക്കും.'), ('A', 'wide', 'ശരിയാണ്, എക്സലിൽ പലപ്പോഴും ഡാറ്റ മിസ്സാവുന്നുണ്ട്, സിആർഎം നോക്കാം.')],
 'സിആർഎം\nകൃത്യത നൽകുന്നു', topics.CTAS['crm'][0], theme='faq',
 cap_ml='എക്സൽ ഷീറ്റുകളിൽ ലീഡ്സ് സൂക്ഷിക്കുന്നത് പിന്നീട് ഡാറ്റ മാനേജ്മെന്റ് ബുദ്ധിമുട്ടാക്കും. അഡ്മിഷൻ പ്രോസസ്സുകൾ കൃത്യമായി ട്രാക്ക് ചെയ്യാൻ സിആർഎം ഉപയോഗിക്കൂ. നിങ്ങൾ ഇപ്പോഴും എക്സൽ ആണോ ഉപയോഗിക്കുന്നത്?',
 cap_en='Excel is great for lists, but CRM is better for tracking student admissions. Avoid duplicate leads and keep clear notes on every enquiry. Are you still using spreadsheets for leads?',
 cap_mg='Excel-il leads vechal ulla kuzhappam enthanu? Follow-up cheyyan CRM aanu nallathu. Ningalude business-il ethaanu upayogikkunnathu? Parayoo.')

duo('crt199', 'sales_team', 'B', 'office', '3 കാര്യം: നല്ലൊരു\nസിആർഎം തിരഞ്ഞെടുക്കാൻ', [('A', 'wide', 'രാഹുലേ, സെയിൽസ് ടീമിന് ഒരു സിആർഎം സെറ്റ് ചെയ്യുമ്പോൾ പ്രധാനമായും എന്തൊക്കെ നോക്കണം?'), ('V', 'V', 'നേഹേ, ഒന്ന്, ടീമിന് ഉപയോഗിക്കാൻ എളുപ്പമുള്ള സിമ്പിൾ ഡിസൈൻ ആയിരിക്കണം.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'ഫോണിലും സിസ്റ്റത്തിലും ഒരേപോലെ ഡാറ്റ കാണാൻ പറ്റുന്ന ക്ലൗഡ് സിസ്റ്റം ആയിരിക്കണം.'), ('V', 'V', 'മൂന്ന്, ഓരോ ലീഡിനും ഫോളോ അപ്പ് നോട്ടിഫിക്കേഷൻ കൃത്യമായി വരുന്നുണ്ടെന്ന് ഉറപ്പാക്കണം.'), ('A', 'wide', 'ഈ മൂന്ന് കാര്യങ്ങൾ ഉണ്ടെങ്കിൽ സെയിൽസ് വർദ്ധിപ്പിക്കാൻ ടീമിന് എളുപ്പമാകും.')],
 'ടീമിനായി\nശരിയായി പ്ലാൻ ചെയ്യൂ', topics.CTAS['crm'][0], theme='tip',
 cap_ml='സെയിൽസ് ടീമിനായി ഒരു സിആർഎം തിരഞ്ഞെടുക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട 3 പ്രധാന കാര്യങ്ങൾ ഇവയാണ്. ലളിതമായ ഉപയോഗവും കൃത്യമായ നോട്ടിഫിക്കേഷനും വളരെ പ്രധാനമാണ്. നിങ്ങളുടെ ടീമിന് ഇത് ആവശ്യമുണ്ടോ?',
 cap_en='3 things to look for in a Sales CRM: ease of use, cloud access, and timely follow-up notifications. These ensure your team never misses a lead. Does your team need a CRM?',
 cap_mg='3 karyam: nalloru CRM thiranjedukkan. Ease of use, cloud access, notifications ennivayaanu pradhana karyangal. Ningalude team-inu ithu upakarapedumo?')

