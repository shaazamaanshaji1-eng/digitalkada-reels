# shop: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('spd262', 'boutique', 'B', 'shop', 'ബൂട്ടീക്കിന് സ്വന്തം വെബ്സൈറ്റ് വേണോ?', [('A', 'wide', 'സുരേഷേ, ബൂട്ടീക്കിന് സ്വന്തം വെബ്സൈറ്റ് വേണോ?'), ('V', 'V', 'ബിനൂ, ഓൺലൈൻ വിൽപ്പനയ്ക്ക് സ്വന്തം സൈറ്റ് നല്ലതാണ്.'), ('A', 'A', 'എന്തൊക്കെയാണ് ഇതിൽ ശ്രദ്ധിക്കേണ്ടത്?'), ('V', 'wide', 'സ്റ്റോക്ക് വിവരങ്ങളും ഫോട്ടോകളും കൃത്യമായി ഇടണം.'), ('V', 'V', 'ആ ദിവസത്തെ ഓർഡർ ആര് നോക്കുമെന്ന് തീരുമാനിക്കണം.'), ('A', 'wide', 'ഇത് ബിസിനസ് വളർത്താൻ സഹായിക്കും.')],
 'ബൂട്ടീക്ക് ഓൺലൈനിലേക്ക് മാറ്റാം\nസ്വന്തം സൈറ്റ് തുടങ്ങാം', topics.CTAS['shop'][0], theme='new',
 cap_ml='ബൂട്ടീക്കിന് സ്വന്തം വെബ്സൈറ്റ് വേണോ? ഫോട്ടോകളും സ്റ്റോക്കും കൃത്യമായി നൽകി ഓൺലൈൻ വിൽപ്പന തുടങ്ങാം. നിങ്ങളുടെ അഭിപ്രായം എന്താണ്?',
 cap_en='Does a boutique need its own website? Start online sales with clear photos and stock. What is your opinion?',
 cap_mg='Boutique-nu swantham website venam? Photosum stockum kramamaayi nalki online vilpana thudangaam. Ningalude abhipraayam enthaanu?')
