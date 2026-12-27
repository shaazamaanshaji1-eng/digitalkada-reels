# shop: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('spd276', 'boutique', 'B', 'shop', 'ഓൺലൈൻ വിൽപനയ്ക്ക് പേയ്മെന്റ്\nഗേറ്റ്\u200cവേ നിർബന്ധമാണോ?', [('A', 'wide', 'സുരേഷേ, ബൂട്ടീക് സാധനങ്ങൾ ഓൺലൈനായി വിൽക്കാൻ പേയ്മെന്റ് ഗേറ്റ്\u200cവേ വേണോ?'), ('V', 'V', 'ബിനൂ, യൂണിക് ഐഡി വഴി പണം നേരിട്ട് അക്കൗണ്ടിൽ വരാൻ ഇത് സഹായിക്കും.'), ('A', 'A', 'ഇതിന് എന്തെങ്കിലും രേഖകൾ വേണോ?'), ('V', 'wide', 'കെവൈസി നിർബന്ധമാണ്, അത് ഓരോ പ്ലാറ്റ്ഫോമിനും അനുസരിച്ച് മാറും.'), ('V', 'V', 'ഓരോ ഇടപാടിനും ചെറിയൊരു തുക സർവീസ് ആയി അവർ മാറ്റിവെക്കും.'), ('A', 'wide', 'ഓർഡർ കിട്ടുമ്പോൾ തന്നെ പണം ഉറപ്പാക്കാൻ ഇത് നല്ലതാണല്ലേ.')],
 'സുരക്ഷിതമായ പണമിടപാടിന്\nപേയ്മെന്റ് ഗേറ്റ്\u200cവേ', topics.CTAS['shop'][0], theme='crm',
 cap_ml='നിങ്ങളുടെ ഓൺലൈൻ ഷോപ്പിൽ പേയ്മെന്റ് ഗേറ്റ്\u200cവേ സെറ്റ് ചെയ്യുന്നത് എങ്ങനെ? ഇതിന് കെവൈസി രേഖകൾ ആവശ്യമാണ്. നിങ്ങളുടെ ബിസിനസ് സ്വഭാവം അനുസരിച്ചാണ് ഇത് തീരുമാനിക്കുക.',
 cap_en='How to set up a payment gateway for your boutique? It ensures secure transactions using UPI or cards. Do you have questions about KYC?',
 cap_mg='Online shop-il payment gateway enthinaanu? KYC documents venam ennu mathramalla, oro transaction-num service charge undakum. Send this to a boutique owner.')

duo('spd280', 'home_baker', 'A', 'cafe', 'വെബ്സൈറ്റ് തുടങ്ങാൻ എന്തൊക്കെ\nതയ്യാറാക്കി വെക്കണം?', [('A', 'wide', 'റോഷാ, ഒരു ഓൺലൈൻ ഷോപ്പ് തുടങ്ങാൻ ആദ്യം എന്താണ് വേണ്ടത്?'), ('V', 'V', 'ആൽവിനേ, ഉൽപ്പന്നങ്ങളുടെ നല്ല ഫോട്ടോകളും കൃത്യമായ വിലയും ആദ്യം റെഡിയാക്കണം.'), ('A', 'A', 'പിന്നെന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'wide', 'സ്റ്റോക്ക് മാനേജ് ചെയ്യാനും ഓർഡർ എടുക്കാനും ആരെങ്കിലും ഉണ്ടാവണം.'), ('V', 'V', 'ഓരോ ദിവസവും സൈറ്റ് നോക്കി കാര്യങ്ങൾ അപ്ഡേറ്റ് ചെയ്യാൻ മറക്കരുത്.'), ('A', 'wide', 'ഇതെല്ലാം ഉണ്ടെങ്കിൽ പണി വേഗത്തിൽ തീരുമെന്ന് ഉറപ്പായി.')],
 'മുൻകൂട്ടി പ്ലാൻ ചെയ്യൂ\nഓൺലൈൻ ഷോപ്പ് തുടങ്ങൂ', topics.CTAS['shop'][0], theme='crm',
 cap_ml='ഒരു വെബ്സൈറ്റ് തുടങ്ങുന്നതിന് മുൻപ് ഈ കാര്യങ്ങൾ ശ്രദ്ധിക്കുക. ഫോട്ടോകളും സ്റ്റോക്ക് വിവരങ്ങളും കയ്യിൽ ഉണ്ടെങ്കിൽ പണി വേഗത്തിൽ തീരും. സെൻഡ് ദിസ് ടു എ ബിസിനസ് ഫ്രണ്ട്.',
 cap_en='Ready to start an online shop? Keep your product photos and pricing ready first. Send this to a friend who is starting a shop.',
 cap_mg='Online shop thudangan enthokke venam? Product photos-um rate-um mumpu kutti ready aaki vekkuka. Send this to a friend starting a shop.')

