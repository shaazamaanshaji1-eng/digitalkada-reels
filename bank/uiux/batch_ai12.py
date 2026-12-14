# uiux: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('uxt050', 'startup_founder', 'B', 'teashop', '3 കാര്യം: നല്ല യുഎക്സ്', [('A', 'wide', 'വിഷ്ണൂ, നല്ല യുഎക്സ് ഡിസൈനിന് 3 കാര്യം വേണം.'), ('V', 'V', 'അനൂ, എന്തൊക്കെ?'), ('A', 'A', 'ക്ലിയർ ബട്ടൺ, കുറച്ച് സ്റ്റേപ്പ്, വായനാക്കാനാകുന്ന ടെക്സ്റ്റ്.'), ('V', 'wide', 'ചെറിയ ഫോണിലും ഇത് പ്രധാനം.')],
 '3 കാര്യം ശ്രദ്ധിക്കൂ\n\nയുഎക്സ് നല്ലാകും', topics.CTAS['uiux'][0], theme='tip',
 cap_ml='സ്റ്റാർട്ട്\u200cഅപ്പ് ഫൗണ്ടർമാർ, നല്ല യുഎക്സ് ഡിസൈനിന് ക്ലിയർ ബട്ടൺ, കുറച്ച് സ്റ്റേപ്പ്, വായനാക്കാനാകുന്ന ടെക്സ്റ്റ് എന്നിവ വേണം. ചെറിയ ഫോണിലും ഇത് പ്രധാനം. നിങ്ങൾ ശ്രദ്ധിക്കുന്നുണ്ടോ?',
 cap_en='Startup founders, for good UX design you need clear buttons, fewer steps, and readable text. This is important on small phones too. Are you paying attention?',
 cap_mg='Startup founders, nalla UX design-ku clear button, kurach step, vayanaakkaanum text ennu veenam. Cheriy phone-ilum ithu pradhanaam. Ningu shradhikkundo?')

