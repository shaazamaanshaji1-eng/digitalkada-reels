# crm: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('crd146', 'sales_team', 'A', 'hotellobby', 'റെഡിമേഡ് സിആർഎം ആണോ നല്ലത്?', [('A', 'wide', 'ജെയ്സൺ, റെഡിമേഡ് സിആർഎം ആണോ നല്ലത്?'), ('V', 'V', 'നീതൂ, ആവശ്യത്തിന് അനുസരിച്ച് വേണം.'), ('A', 'A', 'എന്താണ് നോക്കേണ്ടത്?'), ('V', 'wide', 'ഫീച്ചേഴ്സ് പരിശോധിക്കുക.'), ('V', 'V', 'ചിലത് കസ്റ്റം ആയി ചെയ്യാം.'), ('A', 'wide', 'ഞാൻ ചോദിച്ചു മനസ്സിലാക്കാം.')],
 'ആവശ്യം അറിഞ്ഞു മാത്രം\nതെരഞ്ഞെടുക്കൂ', topics.CTAS['crm'][0], theme='new',
 cap_ml='നിങ്ങളുടെ ബിസിനസിന് ഇണങ്ങിയ സിസ്റ്റം ഏതെന്ന് നോക്കി എടുക്കുക.',
 cap_en='Choose the right system based on your business needs.',
 cap_mg='Business-nu ethu system aanu nallathu ennu nokku.')
