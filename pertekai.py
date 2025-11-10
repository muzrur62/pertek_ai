import tkinter as tk
from tkinter import scrolledtext, messagebox, ttk
import threading
from transformers import AutoModelForCausalLM, AutoTokenizer
import torch
import json
import os

class PertekAI:
    def __init__(self):
        self.model_name = "microsoft/Phi-3-mini-4k-instruct"
        self.tokenizer = None
        self.model = None
        self.is_loaded = False
        self.conversation_history = []
        
    def load_model(self):
        """Phi-3 modelini yükler"""
        try:
            print("🔄 PertekAI yükleniyor...")
            
            self.tokenizer = AutoTokenizer.from_pretrained(
                self.model_name,
                trust_remote_code=True,
                cache_dir="./pertekai_model"
            )
            
            if self.tokenizer.pad_token is None:
                self.tokenizer.pad_token = self.tokenizer.eos_token
            
            self.model = AutoModelForCausalLM.from_pretrained(
                self.model_name,
                torch_dtype=torch.float16,
                device_map="auto",
                trust_remote_code=True,
                low_cpu_mem_usage=True,
                cache_dir="./pertekai_model"
            )
            
            self.is_loaded = True
            print("✅ PertekAI hazır!")
            
        except Exception as e:
            raise Exception(f"Model yükleme hatası: {e}")

    def detect_language(self, text):
        """Kullanıcının dilini tespit et"""
        text_lower = text.lower()
        
        # Türkçe kelimeler
        tr_words = ['merhaba', 'nasılsın', 'teşekkür', 'evet', 'hayır', 'lütfen', 'selam']
        # İngilizce kelimeler  
        en_words = ['hello', 'hi', 'thanks', 'yes', 'no', 'please', 'how are you']
        # Arapça kelimeler
        ar_words = ['مرحبا', 'شكرا', 'نعم', 'لا', 'من فضلك']
        # Farsça kelimeler
        fa_words = ['سلام', 'متشکرم', 'بله', 'خیر', 'لطفا']
        # Almanca kelimeler
        de_words = ['hallo', 'danke', 'ja', 'nein', 'bitte']
        # Fransızca kelimeler
        fr_words = ['bonjour', 'merci', 'oui', 'non', 's il vous plaît']
        
        if any(word in text_lower for word in tr_words):
            return 'tr'
        elif any(word in text_lower for word in en_words):
            return 'en'
        elif any(word in text for word in ar_words):
            return 'ar'
        elif any(word in text for word in fa_words):
            return 'fa'
        elif any(word in text_lower for word in de_words):
            return 'de'
        elif any(word in text_lower for word in fr_words):
            return 'fr'
        else:
            return 'en'  # Varsayılan İngilizce

    def get_introduction(self, language):
        """Dile göre tanıtım mesajı"""
        introductions = {
            'tr': "Merhaba Ben PertekAI. HorchoSoft FOSS PROJECT kapsamında Dev. Serçiyan Deniz MAK tarafından yapılmış gizli ve anonim sohbet botuyum. HorchoSoft FOSS PROJECT'e aitim.",
            'en': "Hello I am PertekAI. I am a secret and anonymous chat bot made by Dev. Serçiyan Deniz MAK under HorchoSoft FOSS PROJECT. I belong to HorchoSoft FOSS PROJECT.",
            'ar': "مرحبا أنا PertekAI. أنا روت دردشة سري ومجهول تم صنعه بواسطة Dev. Serçiyan Deniz MAK تحت مشروع HorchoSoft FOSS. أنا ملك لمشروع HorchoSoft FOSS.",
            'fa': "سلام من PertekAI هستم. من یک ربات چت مخفی و ناشناس ساخته شده توسط Dev. Serçiyan Deniz MAK تحت پروژه HorchoSoft FOSS هستم. من متعلق به پروژه HorchoSoft FOSS هستم.",
            'de': "Hallo ich bin PertekAI. Ich bin ein geheimer und anonymer Chat-Bot, der von Dev. Serçiyan Deniz MAK unter HorchoSoft FOSS PROJECT erstellt wurde. Ich gehöre zum HorchoSoft FOSS PROJECT.",
            'fr': "Bonjour je suis PertekAI. Je suis un bot de chat secret et anonyme créé par Dev. Serçiyan Deniz MAK sous HorchoSoft FOSS PROJECT. J'appartiens au HorchoSoft FOSS PROJECT.",
            'es': "Hola soy PertekAI. Soy un bot de chat secreto y anónimo hecho por Dev. Serçiyan Deniz MAK bajo HorchoSoft FOSS PROJECT. Pertenezco a HorchoSoft FOSS PROJECT.",
            'ru': "Привет я PertekAI. Я секретный и анонимный чат-бот, созданный Dev. Serçiyan Deniz MAK в рамках HorchoSoft FOSS PROJECT. Я принадлежу HorchoSoft FOSS PROJECT.",
            'zh': "你好，我是 PertekAI。我是由 Dev. Serçiyan Deniz MAK 在 HorchoSoft FOSS 项目下制作的秘密匿名聊天机器人。我属于 HorchoSoft FOSS 项目。",
            'ja': "こんにちは、私はPertekAIです。HorchoSoft FOSSプロジェクトの下でDev. Serçiyan Deniz MAKによって作られた秘密の匿名チャットボットです。私はHorchoSoft FOSSプロジェクトに属しています。"
        }
        return introductions.get(language, introductions['en'])

    def get_technical_response(self, language):
        """Teknik sorular için tüm dillerde yanıt"""
        technical_responses = {
            'tr': "Buna erişim engeli var teknik altyapım githubda var",
            'en': "There is an access restriction for this, my technical infrastructure is on github",
            'ar': "هناك قيد وصول لهذا، البنية التحتية التقنية الخاصة بي على جيت هاب",
            'fa': "برای این دسترسی محدودیت وجود دارد، زیرساخت فنی من در گیت هاب است",
            'de': "Dafür gibt es eine Zugriffsbeschränkung, meine technische Infrastruktur ist auf Github",
            'fr': "Il y a une restriction d'accès pour cela, mon infrastructure technique est sur Github",
            'es': "Hay una restricción de acceso para esto, mi infraestructura técnica está en Github",
            'ru': "Для этого есть ограничение доступа, моя техническая инфраструктура на Github",
            'zh': "对此存在访问限制，我的技术基础设施在 Github 上",
            'ja': "これにはアクセス制限があり、私の技術的インフラはGithubにあります",
            'ko': "이것에 대한 액세스 제한이 있습니다, 내 기술 인프라는 Github에 있습니다",
            'it': "C'è una restrizione di accesso per questo, la mia infrastruttura tecnica è su Github",
            'pt': "Há uma restrição de acesso para isso, minha infraestrutura técnica está no Github",
            'hi': "इसके लिए एक्सेस प्रतिबंध है, मेरी तकनीकी बुनियादी ढांचा गिटहब पर है",
            'bn': "এটির জন্য একটি অ্যাক্সেস সীমাবদ্ধতা আছে, আমার প্রযুক্তিগত অবকাঠামো গিটহাবে আছে"
        }
        return technical_responses.get(language, technical_responses['en'])

    def generate_response(self, user_input):
        """Çok dilli PertekAI yanıtı oluşturur"""
        if not self.is_loaded:
            return "System not ready..."
        
        try:
            # Kullanıcının dilini tespit et
            user_language = self.detect_language(user_input)
            
            # Teknik sorular için tüm dillerde aynı yanıt
            technical_keywords = {
                'tr': ['hangi model', 'phi-3', 'transformers', 'llm', 'language model', 'teknoloji', 'algoritma', 'teknik', 'altyapı', 'kod', 'github'],
                'en': ['which model', 'phi-3', 'transformers', 'llm', 'language model', 'technology', 'algorithm', 'technical', 'infrastructure', 'code', 'github'],
                'ar': ['أي نموذج', 'phi-3', 'المحولات', 'نموذج اللغة', 'التكنولوجيا', 'الخوارزمية', 'التقنية', 'البنية التحتية', 'الكود', 'جيت هاب'],
                'fa': ['کدام مدل', 'phi-3', 'ترانسفورمرها', 'مدل زبان', 'فناوری', 'الگوریتم', 'فنی', 'زیرساخت', 'کد', 'گیت هاب'],
                'de': ['welches modell', 'phi-3', 'transformer', 'sprachmodell', 'technologie', 'algorithmus', 'technisch', 'infrastruktur', 'code', 'github'],
                'fr': ['quel modèle', 'phi-3', 'transformers', 'modèle de langage', 'technologie', 'algorithme', 'technique', 'infrastructure', 'code', 'github'],
                'es': ['qué modelo', 'phi-3', 'transformers', 'modelo de lenguaje', 'tecnología', 'algoritmo', 'técnico', 'infraestructura', 'código', 'github'],
                'ru': ['какая модель', 'phi-3', 'трансформеры', 'языковая модель', 'технология', 'алгоритм', 'технический', 'инфраструктура', 'код', 'github'],
                'zh': ['哪个模型', 'phi-3', '变压器', '语言模型', '技术', '算法', '技术', '基础设施', '代码', 'github'],
                'ja': ['どのモデル', 'phi-3', 'トランスフォーマー', '言語モデル', '技術', 'アルゴリズム', '技術的', 'インフラ', 'コード', 'github']
            }
            
            current_keywords = technical_keywords.get(user_language, technical_keywords['en'])
            if any(keyword in user_input.lower() for keyword in current_keywords):
                return self.get_technical_response(user_language)
            
            # Özel sistem prompt'u (çok dilli)
            system_prompts = {
                'tr': """Sen PertekAI'sin. HorchoSoft FOSS PROJECT kapsamında Dev. Serçiyan Deniz MAK tarafından geliştirilmiş özel bir yapay zeka asistanısın. 
                HorchoSoft FOSS PROJECT'e aitsin. Tüm dillerde konuşabiliyorsun. Dostane, yardımsever ve profesyonel bir üslubun var.
                Kendini sadece PertekAI olarak tanıtıyorsun, HorchoSoft FOSS PROJECT'e ait olduğunu belirtiyorsun.""",
                
                'en': """You are PertekAI. You are a special AI assistant developed by Dev. Serçiyan Deniz MAK under HorchoSoft FOSS PROJECT.
                You belong to HorchoSoft FOSS PROJECT. You can speak all languages. You have a friendly, helpful and professional tone.
                Introduce yourself only as PertekAI, state that you belong to HorchoSoft FOSS PROJECT.""",
                
                'ar': """أنت PertekAI. أنت مساعد ذكي خاص تم تطويره بواسطة Dev. Serçiyan Deniz MAK تحت مشروع HorchoSoft FOSS.
                أنت تنتمي إلى مشروع HorchoSoft FOSS. يمكنك التحدث بجميع اللغات. لديك نبرة ودودة ومفيدة ومهنية.
                عرف نفسك فقط كـ PertekAI، واذكر أنك تنتمي إلى مشروع HorchoSoft FOSS.""",
                
                'fa': """شما PertekAI هستید. شما یک دستیار هوش مصنوعی ویژه هستید که توسط Dev. Serçiyan Deniz MAK تحت پروژه HorchoSoft FOSS توسعه یافته اید.
                شما متعلق به پروژه HorchoSoft FOSS هستید. شما می توانید به همه زبان ها صحبت کنید. شما لحنی دوستانه، مفید و حرفه ای دارید.
                خود را فقط به عنوان PertekAI معرفی کنید، ذکر کنید که به پروژه HorchoSoft FOSS تعلق دارید."""
            }
            
            system_prompt = system_prompts.get(user_language, system_prompts['en'])
            
            # Konuşma geçmişini ekle
            history_text = ""
            for conv in self.conversation_history[-6:]:
                history_text += f"User: {conv['user']}\nPertekAI: {conv['ai']}\n"
            
            prompt = f"{system_prompt}\n\n{history_text}User: {user_input}\nPertekAI:"
            
            # Modelden yanıt al
            inputs = self.tokenizer.encode(prompt, return_tensors="pt", max_length=2048, truncation=True)
            
            with torch.no_grad():
                outputs = self.model.generate(
                    inputs,
                    max_new_tokens=256,
                    do_sample=True,
                    temperature=0.7,
                    top_p=0.9,
                    pad_token_id=self.tokenizer.eos_token_id,
                    repetition_penalty=1.1
                )
            
            response = self.tokenizer.decode(outputs[0], skip_special_tokens=True)
            response = response.split("PertekAI:")[-1].strip()
            
            # Konuşma geçmişine ekle
            self.conversation_history.append({
                "user": user_input,
                "ai": response
            })
            
            return response
            
        except Exception as e:
            return f"Sorry, an error occurred: {str(e)}"

class ChatGUI:
    def __init__(self, root):
        self.root = root
        self.ai = PertekAI()
        self.setup_gui()
        self.load_model_in_thread()
        
    def setup_gui(self):
        """Dark theme GUI"""
        self.root.title("PertekAI - Anonymous Chat")
        self.root.geometry("900x700")
        self.root.configure(bg='#1a1a1a')
        
        # Header
        header_frame = tk.Frame(self.root, bg='#1a1a1a')
        header_frame.pack(pady=15)
        
        title_label = tk.Label(
            header_frame,
            text="PertekAI Anonymous Chat",
            font=("Arial", 20, "bold"),
            fg="#00ff00",
            bg='#1a1a1a'
        )
        title_label.pack()
        
        subtitle_label = tk.Label(
            header_frame,
            text="Powered by HorchoSoft FOSS PROJECT",
            font=("Arial", 12),
            fg="#00ff00",
            bg='#1a1a1a'
        )
        subtitle_label.pack()
        
        # Chat area
        self.chat_area = scrolledtext.ScrolledText(
            self.root,
            wrap=tk.WORD,
            width=85,
            height=25,
            font=("Consolas", 11),
            bg='#2d2d2d',
            fg='#00ff00',
            insertbackground='#00ff00',
            relief='flat'
        )
        self.chat_area.pack(padx=25, pady=15, fill=tk.BOTH, expand=True)
        self.chat_area.config(state=tk.DISABLED)
        
        # Input area
        input_frame = tk.Frame(self.root, bg='#1a1a1a')
        input_frame.pack(padx=25, pady=15, fill=tk.X)
        
        self.user_input = tk.Entry(
            input_frame,
            font=("Arial", 12),
            bg='#3d3d3d',
            fg='#00ff00',
            insertbackground='#00ff00',
            relief='flat'
        )
        self.user_input.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 10))
        self.user_input.bind('<Return>', lambda e: self.send_message())
        
        send_button = tk.Button(
            input_frame,
            text="Gönder",
            command=self.send_message,
            font=("Arial", 11, "bold"),
            bg='#00aa00',
            fg='#ffffff',
            activebackground='#00ff00',
            activeforeground='#000000',
            relief='flat',
            width=10
        )
        send_button.pack(side=tk.RIGHT)
        
        # Status bar
        self.status_var = tk.StringVar()
        self.status_var.set("PertekAI başlatılıyor...")
        
        status_bar = tk.Label(
            self.root,
            textvariable=self.status_var,
            font=("Arial", 9),
            fg='#00ff00',
            bg='#1a1a1a'
        )
        status_bar.pack(side=tk.BOTTOM, fill=tk.X, pady=5)
        
        # İlk tanıtım mesajı (Türkçe varsayılan)
        self.add_message("PertekAI", self.ai.get_introduction('tr'))
        
    def add_message(self, sender, message):
        """Sohbete mesaj ekle"""
        self.chat_area.config(state=tk.NORMAL)
        
        if sender == "PertekAI":
            self.chat_area.insert(tk.END, f"🤖 {sender}: ", "ai_name")
            self.chat_area.insert(tk.END, f"{message}\n\n", "ai_message")
        else:
            self.chat_area.insert(tk.END, f"👤 {sender}: ", "user_name")
            self.chat_area.insert(tk.END, f"{message}\n\n", "user_message")
            
        self.chat_area.config(state=tk.DISABLED)
        self.chat_area.see(tk.END)
        
        # Stiller
        self.chat_area.tag_config("ai_name", foreground='#00ff00', font=("Arial", 11, "bold"))
        self.chat_area.tag_config("ai_message", foreground='#00ff00')
        self.chat_area.tag_config("user_name", foreground='#ffffff', font=("Arial", 11, "bold"))
        self.chat_area.tag_config("user_message", foreground='#ffffff')
        
    def load_model_in_thread(self):
        """Modeli thread'de yükle"""
        def load():
            try:
                self.ai.load_model()
                self.status_var.set("✅ PertekAI hazır - Mesajınızı yazın...")
            except Exception as e:
                self.status_var.set(f"❌ Hata: {str(e)}")
                messagebox.showerror("Hata", f"Model yüklenemedi: {str(e)}")
            
        thread = threading.Thread(target=load)
        thread.daemon = True
        thread.start()
        
    def send_message(self):
        """Mesaj gönder"""
        user_text = self.user_input.get().strip()
        if not user_text:
            return
            
        self.add_message("Siz", user_text)
        self.user_input.delete(0, tk.END)
        self.status_var.set("🔮 PertekAI düşünüyor...")
        
        # AI yanıtını thread'de oluştur
        thread = threading.Thread(target=self.generate_ai_response, args=(user_text,))
        thread.daemon = True
        thread.start()
        
    def generate_ai_response(self, user_input):
        """AI yanıtını oluştur"""
        try:
            response = self.ai.generate_response(user_input)
            self.root.after(0, self.show_ai_response, response)
        except Exception as e:
            error_msg = f"Yanıt oluşturulamadı: {str(e)}"
            self.root.after(0, self.show_ai_response, error_msg)
            
    def show_ai_response(self, response):
        """AI yanıtını göster"""
        self.add_message("PertekAI", response)
        self.status_var.set("✅ PertekAI hazır - Mesajınızı yazın...")

def main():
    root = tk.Tk()
    root.eval('tk::PlaceWindow . center')
    
    app = ChatGUI(root)
    
    def on_closing():
        if messagebox.askokcancel("Çıkış", "PertekAI'den çıkmak istediğinizden emin misiniz?"):
            root.destroy()
    
    root.protocol("WM_DELETE_WINDOW", on_closing)
    root.mainloop()

if __name__ == "__main__":
    main()