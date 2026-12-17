# app: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('apd084', 'delivery_business', 'A', 'teashop', 'ആപ്പ് ഉണ്ടാക്കിയാൽ മാത്രം പോരാ', [('A', 'wide', 'വിഷ്ണൂ, ആപ്പ് ഉണ്ടാക്കിയാൽ മാത്രം പോരായോ?'), ('V', 'V', 'അനൂ, ആപ്പ് മാത്രം ഉണ്ടാക്കിയാൽ ആരും വരില്ല.'), ('A', 'A', 'പിന്നെ വേറെ എന്തൊക്കെ വേണം?'), ('V', 'wide', 'ആളുകളിലേക്ക് എത്തിക്കണം.'), ('V', 'V', 'തുടർച്ചയായി സേവനം നൽകണം.'), ('A', 'wide', 'അതശരി, മനസ്സിലായി.')],
 'ആപ്പ് മാത്രം ഉണ്ടാക്കിയാൽ\nവ്യാപാരം നടക്കില്ല', topics.CTAS['app'][0], theme='crm',
 cap_ml='ആപ്പ് ഉണ്ടാക്കിയാൽ മാത്രം ആളുകൾ വരില്ല. ആളുകളിലേക്ക് എത്തിക്കണം. പുതിയ ബിസിനസ് തുടങ്ങുന്ന ആ സുഹൃത്തിന് ഈ വീഡിയോ അയച്ചു കൊടുക്കൂ.',
 cap_en='Just making an app will not bring people. You need to reach out to them. Send this video to that friend who is starting a new business.',
 cap_mg='App undakkiyal mathram alukal varilla. Alukarkkilekku ettikanam. Puthiya business thudangunna aa suhrttinu ee video ayachu kodukku.')

