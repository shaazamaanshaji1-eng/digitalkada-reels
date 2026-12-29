# dash: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dbd136', 'sales_team', 'A', 'office', 'ഡെയ്\u200cലി ഓണർ നോക്കേണ്ട 5 നമ്പറുകൾ', [('A', 'wide', 'രാഹുലേ, ഡെയ്\u200cലി ഓണർ നോക്കേണ്ട പ്രധാന നമ്പറുകൾ ഏവയാണ്?'), ('V', 'V', 'നേഹേ, സെയിൽസ്, എൻക്വയറി, സ്റ്റോക്ക് എന്നിവയാണ് പ്രധാനപ്പെട്ടത്.'), ('A', 'A', 'ഇവ എവിടെ നിന്ന് കിട്ടും?'), ('V', 'wide', 'ഡാഷ്ബോർഡ് വഴി ഈ കണക്കുകൾ കൃത്യമായി കാണാൻ സാധിക്കും.'), ('V', 'V', 'ഓരോ ദിവസത്തെയും വളർച്ച ഇതിലൂടെ വിലയിരുത്താം.'), ('A', 'wide', 'ഞാൻ ഇത് ഉടൻ നോക്കാം.')],
 'ദിവസവും നോക്കേണ്ട\nപ്രധാന വിവരങ്ങൾ', topics.CTAS['dash'][0], theme='new',
 cap_ml='ഡെയ്\u200cലി ഓണർ നോക്കേണ്ട പ്രധാന വിവരങ്ങൾ ഏതെല്ലാമാണ്? ബിസിനസ് സുഗമമായി നടത്താൻ ഏതൊക്കെ നമ്പറുകൾ ശ്രദ്ധിക്കണം?',
 cap_en='What are the key numbers a daily owner should check? Which details matter to run your business smoothly?',
 cap_mg='Daily owner nokkenda pradhaana vivarangal ethellamanu? Business sugamamaayi nadathaan ethokke numbers shraddhikkanam?')

duo('dbd137', 'restaurant', 'B', 'cafe', 'റസ്റ്റോറന്റിൽ ഏത് ഫുഡ് ആണ് കൂടുതൽ?', [('A', 'wide', 'റോഷാ, റസ്റ്റോറന്റിൽ ഏത് ഫുഡ് ആണ് കൂടുതൽ വിൽക്കുന്നതെന്ന് അറിയാമോ?'), ('V', 'V', 'ആൽവിനേ, ഡാഷ്ബോർഡിൽ ഓരോ ഐറ്റത്തിന്റെയും വിൽപന കൃത്യമായി കാണാം.'), ('A', 'A', 'ഇത് എങ്ങനെയാണ് അറിയാൻ സാധിക്കുക?'), ('V', 'wide', 'ബില്ലിംഗ് സിസ്റ്റത്തിൽ നിന്നും വിവരങ്ങൾ തത്സമയം അപ്ഡേറ്റ് ആകും.'), ('V', 'V', 'ഏത് വിഭവമാണ് ആളുകൾ കൂടുതൽ വാങ്ങുന്നതെന്ന് ഇതിലൂടെ മനസ്സിലാക്കാം.'), ('A', 'wide', 'ഇത് സ്റ്റോക്ക് മാനേജ് ചെയ്യാൻ എളുപ്പമാണ്.')],
 'ഏത് ഫുഡ്\nകൂടുതൽ വിൽക്കുന്നു', topics.CTAS['dash'][0], theme='crm',
 cap_ml='റസ്റ്റോറന്റിൽ ഏത് ഭക്ഷണമാണ് കൂടുതൽ വിൽക്കുന്നതെന്ന് എങ്ങനെ അറിയാം? വിൽപന കണക്കുകൾ പെട്ടെന്ന് പരിശോധിക്കൂ.',
 cap_en='How do you know which food sells more in a restaurant? Check your sales data quickly.',
 cap_mg='Restaurant-il ethu bhakshanamanu kooduthal vilkkunnathennu engane ariyam? Vilpana kanakku pettennu parishodhikkoo.')
