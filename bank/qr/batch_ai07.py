# qr: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('qrt034', 'boutique', 'A', 'shop', '3 കാര്യം: ക്യൂആർ കോഡ് വെക്കും മുൻപ്', [('A', 'wide', 'സുരേഷേ, ക്യൂആർ കോഡ് വെക്കുമ്പോൾ ശ്രദ്ധിക്കണം.'), ('V', 'V', 'ബിനൂ, എന്തൊക്കെയാണ് നോക്കേണ്ടത്?'), ('A', 'A', 'ലിങ്ക് കൃത്യമായി പ്രവർത്തിക്കണം.'), ('V', 'wide', 'ഫോണിൽ വ്യക്തമായി കാണണം.')],
 'ശരിയായ രീതിയിൽ ചെയ്താൽ,\nഉപഭോക്താക്കൾക്ക് എളുപ്പം.', topics.CTAS['qr'][0], theme='tip',
 cap_ml='ക്യൂആർ കോഡ് ഉപയോഗിക്കും മുൻപ് ചില കാര്യങ്ങൾ ശ്രദ്ധിക്കണം. ലിങ്കും കാഴ്ചയും കൃത്യമാണെന്ന് ഉറപ്പുവരുത്തുക. ഇത് ശ്രദ്ധിക്കാറുണ്ടോ?',
 cap_en='Keep a few things in mind before setting up a QR code. Make sure the link and display are clear. Do you pay attention to this?',
 cap_mg='QR code upayogikkum munpu sila karyangal shraddhikkanam. Linkum kazhchayum krithyamanennu urappuvaruthuka. Ithu shraddhikkarundo?')

duo('qrd036', 'restaurant', 'B', 'cafe', 'മേശപ്പുറത്തെ ആ ചെറിയ കോഡിന്റെ ഗുണം', [('A', 'wide', 'റോഷാ, എന്തിനാണ് ഈ കോഡ് മേശപ്പുറത്ത്?'), ('V', 'V', 'ആൽവിനേ, മെനു നോക്കാൻ വേണ്ടി.'), ('A', 'A', 'ആളുകൾക്ക് വേഗത്തിൽ കാണാം.'), ('V', 'wide', 'സമയം വളരെ ലാഭിക്കാം.')],
 'ചെറിയൊരു കോഡ്,\nവലിയ മാറ്റം.', topics.CTAS['qr'][0], theme='new',
 cap_ml='മേശപ്പുറത്ത് വെക്കുന്ന ചെറിയൊരു കോഡ് വലിയ മാറ്റങ്ങൾ ഉണ്ടാക്കും. ഉപഭോക്താക്കൾക്ക് കാത്തിരിക്കാതെ വിവരങ്ങൾ അറിയാം. ഇത് ഉപയോഗപ്രദമാണോ?',
 cap_en='A small code on the table makes a big difference. Customers can check details without waiting. Is this useful for you?',
 cap_mg='Meshappurath vekkuna cheriya oru code valiya matangal undakkum. Upabhokthakkalukal kathirikkathe விவரங்கள் ariyam. Ithu upayogapradamanō?')

