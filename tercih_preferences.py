from kivymd.app import MDApp
from kivy.uix.screenmanager import Screen, ScreenManager, SlideTransition
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.spinner import Spinner
from kivy.uix.scrollview import ScrollView
from kivy.uix.gridlayout import GridLayout
from kivy.core.window import Window
from kivy.graphics import Color, Rectangle, RoundedRectangle
from kivy.config import Config
import csv
import os
from kivy.metrics import dp
from custom_popup import CustomPopup
from kivy.clock import Clock

# Klavye ayarlarını en başta yapılandır
Config.set('kivy', 'keyboard_mode', 'managed')
Config.set('kivy', 'keyboard_layout', 'qwerty')
Config.set('kivy', 'keyboard_visible', '1')
Config.set('kivy', 'keyboard_height', '300')

class TercihPreferencesScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        # Dizinleri oluştur
        self.veriler_csv_dir = 'veriler_csv'
        self.arta_kalan_dir = 'arta_kalan_para'
        self.toplam_tutarlar_dir = 'toplam_tutarlar'
        self.came_from_dashboard = False  # Yeni değişken ekle
        if not os.path.exists(self.veriler_csv_dir):
            os.makedirs(self.veriler_csv_dir)
        if not os.path.exists(self.arta_kalan_dir):
            os.makedirs(self.arta_kalan_dir)
        if not os.path.exists(self.toplam_tutarlar_dir):
            os.makedirs(self.toplam_tutarlar_dir)
            
        # Ekranı direkt oluştur
        self.create_screen()
        
    def create_screen(self):
        # Meslek grupları ve kategorileri
        self.profession_categories = {
            'Öğrenci': {
                'income': [
                    "Aylık Burs",
                    "Aile Desteği",
                    "Part-time İş",
                    "Staj Geliri",
                    "Eğitim Kredisi"
                ],
                'expense': [
                    "Kira/KYK",
                    "Okul Harçları",
                    "Kitap/Kırtasiye",
                    "Ulaşım (Toplu Taşıma)",
                    "Yemek Kartı",
                    "İnternet ve Telefon",
                    "Gıda ve Market",
                    "Kıyafet",
                    "Eğlence",
                    "Sağlık Sigortası"
                ]
            },
            'Çalışan': {
                'income': [
                    "Aylık Maaş",
                    "Prim/İkramiye",
                    "Ek İş Geliri",
                    "Yatırım Geliri",
                    "Kira Geliri"
                ],
                'expense': [
                    "Kira/Konut Kredisi",
                    "Faturalar",
                    "İnternet ve Telefon",
                    "Gıda ve Market",
                    "Ulaşım (Araç/Yakıt)",
                    "Sağlık Sigortası",
                    "Giyim",
                    "Eğlence",
                    "Tatil",
                    "Tasarruf"
                ]
            },
            'Serbest Meslek': {
                'income': [
                    "Serbest Meslek Geliri",
                    "Danışmanlık",
                    "Proje Gelirleri",
                    "Yatırım Geliri",
                    "Kira Geliri"
                ],
                'expense': [
                    "Ofis Kirası",
                    "Malzeme/Teknik Giderler",
                    "Vergiler",
                    "Sigorta",
                    "Reklam/Pazarlama",
                    "Ulaşım",
                    "İnternet ve Telefon",
                    "Gıda ve Market",
                    "Sağlık Sigortası",
                    "Tasarruf"
                ]
            },
            'Emekli': {
                'income': [
                    "Emekli Maaşı",
                    "Ek Gelir",
                    "Yatırım Geliri",
                    "Kira Geliri",
                    "Part-time İş"
                ],
                'expense': [
                    "Kira/Konut Kredisi",
                    "Faturalar",
                    "Sağlık Giderleri",
                    "İlaç",
                    "Gıda ve Market",
                    "Ulaşım",
                    "Hobi",
                    "Tatil",
                    "Bakım Onarım",
                    "Tasarruf"
                ]
            },
            'Sağlık Çalışanı': {
                'income': [
                    "Aylık Maaş",
                    "Nöbet Ücreti",
                    "Prim/İkramiye",
                    "Ek Mesai",
                    "Danışmanlık"
                ],
                'expense': [
                    "Kira/Konut Kredisi",
                    "Faturalar",
                    "İş Kıyafetleri",
                    "Mesleki Eğitim",
                    "Sağlık Sigortası",
                    "Ulaşım",
                    "Gıda ve Market",
                    "Eğlence",
                    "Tatil",
                    "Tasarruf"
                ]
            },
            'Öğretmen': {
                'income': [
                    "Aylık Maaş",
                    "Ek Ders Ücreti",
                    "Özel Ders",
                    "Yayın Geliri",
                    "Kurs Geliri"
                ],
                'expense': [
                    "Kira/Konut Kredisi",
                    "Faturalar",
                    "Eğitim Materyalleri",
                    "Mesleki Gelişim",
                    "Sağlık Sigortası",
                    "Ulaşım",
                    "Gıda ve Market",
                    "Eğlence",
                    "Tatil",
                    "Tasarruf"
                ]
            },
            'Polis': {
                'income': [
                    "Aylık Maaş",
                    "Ek Görev Ücreti",
                    "Prim/İkramiye",
                    "Fazla Mesai",
                    "Ek İş Geliri"
                ],
                'expense': [
                    "Kira/Konut Kredisi",
                    "Faturalar",
                    "İş Kıyafetleri",
                    "Silah Bakımı",
                    "Sağlık Sigortası",
                    "Ulaşım",
                    "Gıda ve Market",
                    "Eğlence",
                    "Tatil",
                    "Tasarruf"
                ]
            },
            'Mühendis': {
                'income': [
                    "Aylık Maaş",
                    "Proje Geliri",
                    "Danışmanlık",
                    "Yatırım Geliri",
                    "Ek İş"
                ],
                'expense': [
                    "Kira/Konut Kredisi",
                    "Faturalar",
                    "Teknik Ekipman",
                    "Mesleki Eğitim",
                    "Sağlık Sigortası",
                    "Ulaşım",
                    "Gıda ve Market",
                    "Eğlence",
                    "Tatil",
                    "Tasarruf"
                ]
            },
            'Avukat': {
                'income': [
                    "Dava Ücretleri",
                    "Danışmanlık",
                    "Sözleşme Gelirleri",
                    "Yatırım Geliri",
                    "Eğitim Geliri"
                ],
                'expense': [
                    "Ofis Kirası",
                    "Baro Aidatı",
                    "Mesleki Sigorta",
                    "Kırtasiye/Ofis",
                    "Sağlık Sigortası",
                    "Ulaşım",
                    "Gıda ve Market",
                    "Eğlence",
                    "Tatil",
                    "Tasarruf"
                ]
            },
            'Diğer': {
                'income': [
                    "Aylık Gelir",
                    "Ek Gelir",
                    "Yatırım Geliri",
                    "Kira Geliri",
                    "Diğer Gelirler"
                ],
                'expense': [
                    "Kira/Konut Kredisi",
                    "Faturalar",
                    "İnternet ve Telefon",
                    "Gıda ve Market",
                    "Ulaşım",
                    "Sağlık Giderleri",
                    "Giyim",
                    "Eğlence",
                    "Tatil",
                    "Tasarruf"
                ]
            },
            'Akademisyen': {
                'income': [
                    "Aylık Maaş",
                    "Proje Gelirleri",
                    "Danışmanlık",
                    "Yayın Telif Gelirleri",
                    "Konferans/Seminer Gelirleri",
                    "Ek Ders Ücreti",
                    "TÜBİTAK/ARDEB Proje Gelirleri",
                    "Patent Gelirleri",
                    "Yatırım Geliri",
                    "Kira Geliri"
                ],
                'expense': [
                    "Kira/Konut Kredisi",
                    "Faturalar",
                    "Akademik Yayın Ücretleri",
                    "Konferans/Seminer Giderleri",
                    "Araştırma Malzemeleri",
                    "Kitap/Dergi Abonelikleri",
                    "Mesleki Eğitim/Sertifikasyon",
                    "Sağlık Sigortası",
                    "Ulaşım",
                    "Gıda ve Market",
                    "Eğlence",
                    "Tatil",
                    "Tasarruf"
                ]
            }
        }
        
        # Varsayılan olarak öğrenci kategorilerini kullan
        self.income_categories = self.profession_categories['Öğrenci']['income']
        self.expense_categories = self.profession_categories['Öğrenci']['expense']
        
        # Ana layout
        main_layout = BoxLayout(orientation='vertical', padding=30, spacing=20)
        
        # Başlık
        title_label = Label(
            text='Tercihler',
            font_size=36,
            color=(0.2, 0.6, 0.8, 1),
            bold=True,
            size_hint_y=None,
            height=50
        )
        main_layout.add_widget(title_label)
        
        # Meslek seçimi için container
        profession_container = BoxLayout(
            orientation='vertical',
            spacing=10,
            size_hint_y=None,
            height=80
        )
        
        profession_label = Label(
            text='Meslek Grubu',
            font_size=16,
            color=(0.2, 0.6, 0.8, 1),
            size_hint_y=None,
            height=30,
            halign='left'
        )
        profession_container.add_widget(profession_label)
        
        # Meslek seçim spinner'ı
        self.profession_spinner = Spinner(
            text='Öğrenci',
            values=list(self.profession_categories.keys()),
            size_hint_y=None,
            height=40,
            background_color=(0.2, 0.6, 0.8, 1),
            color=(1, 1, 1, 1)
        )
        self.profession_spinner.bind(text=self.on_profession_selected)
        profession_container.add_widget(self.profession_spinner)
        
        main_layout.add_widget(profession_container)
        
        # Scroll view ve grid için container
        scroll_container = BoxLayout(
            orientation='vertical',
            size_hint_y=0.7
        )
        
        # Scroll view
        scroll_view = ScrollView(
            do_scroll_x=False,
            do_scroll_y=True,
            size_hint=(1, 1)
        )
        
        # Grid layout
        self.preferences_grid = GridLayout(
            cols=1,
            spacing=10,
            padding=10,
            size_hint_y=None
        )
        self.preferences_grid.bind(minimum_height=self.preferences_grid.setter('height'))
        
        scroll_view.add_widget(self.preferences_grid)
        scroll_container.add_widget(scroll_view)
        main_layout.add_widget(scroll_container)
        
        # Toplam bilgileri için container
        totals_container = BoxLayout(
            orientation='vertical',
            spacing=15,
            size_hint_y=None,
            height=120
        )
        
        # Toplam gelir
        self.total_income_label = Label(
            text='Toplam Gelir: 0.00 TL',
            font_size=16,
            color=(0.2, 0.8, 0.2, 1),
            size_hint_y=None,
            height=30
        )
        totals_container.add_widget(self.total_income_label)
        
        # Toplam gider
        self.total_expense_label = Label(
            text='Toplam Gider: 0.00 TL',
            font_size=16,
            color=(0.8, 0.2, 0.2, 1),
            size_hint_y=None,
            height=30
        )
        totals_container.add_widget(self.total_expense_label)
        
        # Arta kalan
        self.remaining_label = Label(
            text='Arta Kalan: 0.00 TL',
            font_size=16,
            color=(0.2, 0.6, 0.8, 1),
            size_hint_y=None,
            height=30
        )
        totals_container.add_widget(self.remaining_label)
        
        main_layout.add_widget(totals_container)
        
        # Butonlar için container
        button_container = BoxLayout(
            orientation='horizontal',
            spacing=10,
            size_hint_y=None,
            height=50
        )

        # Geri dön butonu
        self.back_button = Button(
            text='Geri Dön',
            font_size=18,
            bold=True,
            background_color=(0.7, 0.7, 0.7, 1),
            color=(1, 1, 1, 1),
            size_hint_x=0.3
        )
        self.back_button.bind(on_press=self.go_back)
        button_container.add_widget(self.back_button)

        # Kaydet butonu
        save_button = Button(
            text='Kaydet',
            font_size=18,
            bold=True,
            background_color=(0.2, 0.6, 0.8, 1),
            color=(1, 1, 1, 1),
            size_hint_x=0.7
        )
        save_button.bind(on_press=self.save_preferences)
        button_container.add_widget(save_button)

        main_layout.add_widget(button_container)
        
        # Ana layout'u ekrana ekle
        self.add_widget(main_layout)
        
        # Grid'i doldur
        Clock.schedule_once(lambda dt: self.setup_preferences_grid())
        
    def on_profession_selected(self, instance, value):
        # Seçilen mesleğe göre kategorileri güncelle
        self.income_categories = self.profession_categories[value]['income']
        self.expense_categories = self.profession_categories[value]['expense']
        # Grid'i yeniden oluştur
        self.setup_preferences_grid()
        
    def setup_preferences_grid(self):
        self.preferences_grid.clear_widgets()
        
        # Gelir bölümü
        income_label = Label(
            text='Gelir Kaynakları',
            font_size=24,
            color=(0.2, 0.8, 0.2, 1),
            size_hint_y=None,
            height=40,
            bold=True
        )
        self.preferences_grid.add_widget(income_label)
        
        # Gelir kategorilerini alfabetik sırala
        sorted_income_categories = sorted(self.income_categories, key=str.lower)
        for category in sorted_income_categories:
            self.add_category_input(category, True)
            
        # Gider bölümü
        expense_label = Label(
            text='Gider Kaynakları',
            font_size=24,
            color=(0.8, 0.2, 0.2, 1),
            size_hint_y=None,
            height=40,
            bold=True
        )
        self.preferences_grid.add_widget(expense_label)
        
        # Gider kategorilerini alfabetik sırala
        sorted_expense_categories = sorted(self.expense_categories, key=str.lower)
        for category in sorted_expense_categories:
            self.add_category_input(category, False)
            
    def add_category_input(self, category, is_income):
        box = BoxLayout(
            orientation='horizontal',
            size_hint_y=None,
            height=50,
            spacing=10,
            padding=[0, 5]  # Üst ve alt padding ekle
        )
        
        label = Label(
            text=category,
            font_size=16,
            size_hint_x=0.7,
            halign='left',
            valign='middle',
            text_size=(None, None),  # Text size'ı sıfırla
            color=(0.2, 0.6, 0.8, 1)  # Mavi renk ekle
        )
        label.bind(size=label.setter('text_size'))
        
        text_input = TextInput(
            multiline=False,
            font_size=16,
            size_hint_x=0.3,
            input_filter='float',
            hint_text='0.00',
            padding=[10, 10]
        )
        text_input.bind(text=lambda instance, value: self.update_totals())
        
        box.add_widget(label)
        box.add_widget(text_input)
        self.preferences_grid.add_widget(box)
        
    def update_totals(self):
        total_income = 0
        total_expense = 0
        
        # Tüm inputları kontrol et
        for child in self.preferences_grid.children:
            if isinstance(child, BoxLayout):
                for widget in child.children:
                    if isinstance(widget, TextInput):
                        try:
                            value = float(widget.text or 0)
                            # Kategoriyi bul
                            category_label = child.children[-1]
                            if category_label.text in self.income_categories:
                                total_income += value
                            else:
                                total_expense += value
                        except ValueError:
                            pass
                            
        remaining = total_income - total_expense
        
        self.total_income_label.text = f'Toplam Gelir: {total_income:.2f} TL'
        self.total_expense_label.text = f'Toplam Gider: {total_expense:.2f} TL'
        self.remaining_label.text = f'Arta Kalan: {remaining:.2f} TL'
        
    def show_error(self, message):
        popup = CustomPopup()
        popup.show_error(message)
        
    def show_success(self, message):
        popup = CustomPopup()
        popup.show_success(message)
        
    def go_to_dashboard(self):
        self.manager.transition = SlideTransition(direction='left')
        self.manager.current = 'dashboard'
        
    def go_to_login(self):
        self.manager.transition = SlideTransition(direction='right')
        self.manager.current = 'login'
        
    def go_back(self, instance):
        """Geri dönüş işlemi"""
        if self.came_from_dashboard:
            self.go_to_dashboard()
        else:
            self.go_to_login()
        
    def save_preferences(self, instance):
        current_user = MDApp.get_running_app().current_user
        if not current_user:
            self.show_error("Kullanıcı bilgisi bulunamadı.")
            return
            
        user_file = os.path.join(self.veriler_csv_dir, f"{current_user}_preferences.csv")
        
        try:
            # Toplam değerleri hesapla
            total_income = 0
            total_expense = 0
            
            # Tüm inputları kontrol et ve toplamları hesapla
            for child in self.preferences_grid.children:
                if isinstance(child, BoxLayout):
                    for widget in child.children:
                        if isinstance(widget, TextInput):
                            try:
                                value = float(widget.text or 0)
                                category_label = child.children[-1]
                                if category_label.text in self.income_categories:
                                    total_income += value
                                else:
                                    total_expense += value
                            except ValueError:
                                pass
                                
            remaining_balance = total_income - total_expense
            
            # Tercihleri kaydet
            with open(user_file, 'w', newline='', encoding='utf-8-sig') as f:
                writer = csv.writer(f)
                writer.writerow(['Kategori', 'Tür', 'Miktar', 'Toplam Gelir', 'Toplam Gider', 'Arta Kalan'])
                
                # Tüm inputları kaydet
                for child in self.preferences_grid.children:
                    if isinstance(child, BoxLayout):
                        category_label = child.children[-1]
                        text_input = child.children[0]
                        category = category_label.text
                        value = text_input.text or '0'
                        category_type = 'Gelir' if category in self.income_categories else 'Gider'
                        writer.writerow([
                            category, 
                            category_type, 
                            value,
                            f"{total_income:.2f}",
                            f"{total_expense:.2f}",
                            f"{remaining_balance:.2f}"
                        ])
            
            # Arta kalan parayı ayrı dosyaya kaydet
            arta_kalan_file = os.path.join(self.arta_kalan_dir, f"{current_user}_arta_kalan.csv")
            with open(arta_kalan_file, 'w', newline='', encoding='utf-8-sig') as f:
                writer = csv.writer(f)
                writer.writerow(['Kullanıcı', 'Arta Kalan Para', 'Tarih'])
                from datetime import datetime
                current_date = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                writer.writerow([current_user, f"{remaining_balance:.2f}", current_date])
            
            # Toplam tutarları ayrı dosyaya kaydet
            toplam_tutarlar_file = os.path.join(self.toplam_tutarlar_dir, f"{current_user}_toplam_tutarlar.csv")
            with open(toplam_tutarlar_file, 'w', newline='', encoding='utf-8-sig') as f:
                writer = csv.writer(f)
                writer.writerow(['Kullanıcı', 'Toplam Gelir', 'Toplam Gider', 'Arta Kalan', 'Tarih'])
                from datetime import datetime
                current_date = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                writer.writerow([
                    current_user,
                    f"{total_income:.2f}",
                    f"{total_expense:.2f}",
                    f"{remaining_balance:.2f}",
                    current_date
                ])
            
            # Dashboard'a yönlendir
            self.manager.transition = SlideTransition(direction='left')
            self.manager.current = 'dashboard'
            
            self.show_success("Tercihler başarıyla kaydedildi.")
            
        except Exception as e:
            self.show_error(f"Kayıt sırasında bir hata oluştu: {str(e)}")
        
    def on_enter(self):
        # Ekran her açıldığında çalışır
        current_user = MDApp.get_running_app().current_user
        if current_user:
            # Kullanıcının tercihleri var mı kontrol et
            user_preferences_file = os.path.join(self.veriler_csv_dir, f"{current_user}_preferences.csv")
            if os.path.exists(user_preferences_file):
                # Tercihleri yükle
                self.load_preferences()
                # Dashboard'dan geldiğini işaretle
                self.came_from_dashboard = True
                self.back_button.text = 'Dashboard\'a Dön'
            else:
                # Tercihler yoksa varsayılan kategorileri kullan
                self.setup_preferences_grid()
                # Login'den geldiğini işaretle
                self.came_from_dashboard = False
                self.back_button.text = 'Geri Dön'

    def load_preferences(self):
        """Mevcut tercihleri yükle"""
        try:
            current_user = MDApp.get_running_app().current_user
            if not current_user:
                return

            user_preferences_file = os.path.join(self.veriler_csv_dir, f"{current_user}_preferences.csv")
            if not os.path.exists(user_preferences_file):
                return

            # Grid'i temizle
            self.preferences_grid.clear_widgets()

            # CSV'den tercihleri oku
            with open(user_preferences_file, 'r', encoding='utf-8-sig') as f:
                reader = csv.DictReader(f)
                preferences = list(reader)

            # Gelir ve gider kategorilerini ayır
            income_categories = []
            expense_categories = []
            for row in preferences:
                category = row['Kategori']
                category_type = row['Tür']
                if category_type == 'Gelir':
                    income_categories.append(category)
                else:
                    expense_categories.append(category)

            # Kategorileri güncelle
            self.income_categories = income_categories
            self.expense_categories = expense_categories

            # Grid'i yeniden oluştur
            self.setup_preferences_grid()

            # Mevcut değerleri input alanlarına yerleştir
            for child in self.preferences_grid.children:
                if isinstance(child, BoxLayout):
                    category_label = child.children[-1]
                    text_input = child.children[0]
                    for row in preferences:
                        if row['Kategori'] == category_label.text:
                            text_input.text = row['Miktar']
                            break

        except Exception as e:
            print(f"Tercihler yüklenirken hata oluştu: {str(e)}") 