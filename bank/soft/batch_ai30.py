# soft: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('swd140', 'trader', 'A', 'shop', 'ബിസിനസ് വളർത്താൻ ഈ വഴി നോക്കൂ', [('A', 'wide', 'സുരേഷേ, കടയിലെ കണക്കുകൾ നോക്കാൻ നല്ല വഴി ഏതാണ്?'), ('V', 'V', 'ബിനൂ, എക്സലിൽ നിന്ന് സ്വന്തം സോഫ്റ്റ്വെയറിലേക്ക് മാറാം.'), ('A', 'A', 'അത് എങ്ങനെയാണ് സഹായിക്കുന്നത്?'), ('V', 'wide', 'സമയം ലാഭിക്കാനും തെറ്റുകൾ കുറയ്ക്കാനും പറ്റും.'), ('V', 'V', 'കട തുടങ്ങുന്ന നിങ്ങളുടെ സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.'), ('A', 'wide', 'ഞാൻ ഇപ്പോൾ തന്നെ ഒന്നുറപ്പിക്കാം.')],
 'ഈ വിവരം നിങ്ങളുടെ\nകൂട്ടുകാരന് അയക്കൂ', topics.CTAS['soft'][0], theme='crm',
 cap_ml='ബിസിനസ് കണക്കുകൾ എളുപ്പമാക്കാൻ ഈ വിവരങ്ങൾ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Share this useful business tip with your friend who is starting a shop.',
 cap_mg='Puthiya shop thudangunna koottukaran ee reels anachu kodukku.')

