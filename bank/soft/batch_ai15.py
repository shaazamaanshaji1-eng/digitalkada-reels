# soft: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('swd067', 'agency', 'B', 'cafe', 'സോഫ്റ്റ്വെയർ പറഞ്ഞു കൊടുക്കും മുൻപ്\nപ്രോസസ് എഴുതി വെക്കാറുണ്ടോ?', [('A', 'wide', 'റോഷാ, ഒരു സോഫ്റ്റ്വെയർ ചെയ്യണം. പക്ഷെ അത് എങ്ങനെ പറഞ്ഞു തുടങ്ങണം എന്ന് അറിയില്ല.'), ('V', 'V', 'ആൽവിനേ, ആദ്യം നിങ്ങളുടെ ബിസിനസ്സിലെ ഓരോ കാര്യങ്ങളും പേപ്പറിൽ സ്റ്റെപ്പ് ബൈ സ്റ്റെപ്പ് ആയി എഴുതൂ.'), ('A', 'A', 'അത് എന്തിനാണ്? അവർക്ക് അത് കണ്ടാൽ മനസ്സിലാകില്ലേ?'), ('V', 'wide', 'ആരൊക്കെയാണ് ഉപയോഗിക്കുന്നത്, എന്തൊക്കെ റിപ്പോർട്ടുകൾ ഉടമയ്ക്ക് വേണം എന്ന് കൃത്യമായിരിക്കണം.'), ('V', 'V', 'ഇത് നോക്കിയാണ് അവർക്ക് ഇതിന്റെ വർക്ക് എത്രയുണ്ടെന്ന് കണക്കാക്കാൻ പറ്റുക.'), ('A', 'wide', 'അപ്പോൾ ആദ്യം എന്റെ പ്രോസസ് ഒന്ന് കൃത്യമായി എഴുതി നോക്കട്ടെ.')],
 'പ്രോസസ് വ്യക്തമായാൽ\nപണി എളുപ്പമായി', topics.CTAS['soft'][0], theme='crm',
 cap_ml='സോഫ്റ്റ്വെയർ നിർമ്മിക്കുന്നതിന് മുൻപ് നിങ്ങളുടെ ബിസിനസ് പ്രോസസ് കൃത്യമായി എഴുതി വെച്ചിട്ടുണ്ടോ? ഇത് ഡെവലപ്പർമാർക്ക് കാര്യം എളുപ്പത്തിൽ മനസ്സിലാക്കാൻ സഹായിക്കും. കൂടുതൽ വിവരങ്ങൾക്കായി താഴെ മെസ്സേജ് ചെയ്യൂ.',
 cap_en='Have you documented your business process before building software? Clear documentation helps developers understand your needs better. Message below for more details.',
 cap_mg='Software nirminnunnathinu munpu business process ezhuthi vechitundo? Ithu developersinu kaaryam eluppam manassilaakkan sahayikkum. Kooduthal vivarangalkkayi message cheyyu.')

duo('swd068', 'service_business', 'B', 'hotellobby', 'ബിസിനസ്സിന് കസ്റ്റം സോഫ്റ്റ്വെയർ\nനിർബന്ധമാണോ?', [('A', 'wide', 'ജെയ്സൺ, എന്റെ സർവീസ് സെന്ററിന് ഒരു ആപ്പ് വേണം എന്ന് വിചാരിക്കുന്നു. പക്ഷെ ഇത് ആവശ്യമുണ്ടോ?'), ('V', 'V', 'നീതൂ, സാധാരണ ബില്ലിംഗ് ആണെങ്കിൽ മാർക്കറ്റിൽ കിട്ടുന്ന ടൂളുകൾ നോക്കാം. അത് ലാഭകരമായിരിക്കും.'), ('A', 'A', 'പക്ഷെ എനിക്ക് കസ്റ്റമർക്ക് സ്റ്റാറ്റസ് മെസ്സേജ് അയക്കുന്ന ഒരു പ്രത്യേക രീതി വേണം.'), ('V', 'wide', 'ഇങ്ങനെയുള്ള യൂണിക് ആവശ്യങ്ങൾ ഉണ്ടെങ്കിൽ മാത്രം കസ്റ്റം സോഫ്റ്റ്വെയറിലേക്ക് പോയാൽ മതി.'), ('V', 'V', 'ആവശ്യമില്ലാത്ത ഫീച്ചറുകൾ ഒഴിവാക്കി വേണ്ടത് മാത്രം ചെയ്യാൻ ഇത് സഹായിക്കും.'), ('A', 'wide', 'അപ്പോൾ ആദ്യം എന്റെ മെയിൻ ആവശ്യങ്ങൾ എന്താണെന്ന് ലിസ്റ്റ് ചെയ്യാം.')],
 'ആവശ്യം അറിഞ്ഞു മാത്രം\nനിക്ഷേപിക്കുക', topics.CTAS['soft'][0], theme='faq',
 cap_ml='നിങ്ങളുടെ ബിസിനസ്സിന് കസ്റ്റം സോഫ്റ്റ്വെയർ ആവശ്യമുണ്ടോ എന്ന് എങ്ങനെ തീരുമാനിക്കും? നിങ്ങളുടെ ആവശ്യങ്ങൾ യൂണിക് ആണെങ്കിൽ മാത്രം ഇതിലേക്ക് മാറുന്നതാണ് നല്ലത്. കേരളത്തിലെ ബിസിനസ്സുകാർക്ക് വേണ്ടിയുള്ള ടിപ്സ്.',
 cap_en='How do you decide if your business needs custom software? Move to custom solutions only if your requirements are unique. Tech tips for business owners in Kerala.',
 cap_mg='Business-inu custom software aavashyamundo ennu engane theerumanikkum? Ningalude aavashyangal unique aanenkil mathram ithilekku maarunnathaanu nallathu. Kerala business tips.')
