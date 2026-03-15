from kivy.uix.popup import Popup
from kivy.uix.label import Label
from kivy.graphics import Color, RoundedRectangle
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.label import MDLabel
from kivymd.uix.button import MDFlatButton
from kivymd.uix.dialog import MDDialog
from kivymd.uix.scrollview import MDScrollView
from kivymd.uix.card import MDCard
from kivy.metrics import dp
from kivy.core.window import Window
from kivy.uix.screenmanager import Screen
from currency_data import CurrencyData
from kivymd.uix.screen import MDScreen
from kivymd.uix.spinner import MDSpinner
from kivymd.uix.textfield import MDTextField
from kivymd.uix.dropdownitem import MDDropDownItem
from kivymd.uix.menu import MDDropdownMenu
from kivy.uix.scrollview import ScrollView
from kivy.uix.screenmanager import ScreenManager
from kivy.uix.spinner import Spinner
from kivy.uix.textinput import TextInput
from kivy.clock import Clock
import os
import csv
from datetime import datetime
from kivy.uix.slider import Slider

class CustomPopup:
    def __init__(self):
        self.popup = None
        
    def show_error(self, message):
        content = BoxLayout(orientation='vertical', padding=10, spacing=10)
        content.add_widget(Label(text=message, color=(1, 1, 1, 1), font_size='16sp'))
        button = Button(text='Tamam', size_hint=(1, None), height=40)
        content.add_widget(button)
        
        self.popup = Popup(title='Hata', content=content, size_hint=(None, None), size=(400, 200))
        button.bind(on_release=self.popup.dismiss)
        self.popup.open()
        
    def show_success(self, message):
        content = BoxLayout(orientation='vertical', padding=10, spacing=10)
        content.add_widget(Label(text=message, color=(1, 1, 1, 1), font_size='16sp'))
        button = Button(text='Tamam', size_hint=(1, None), height=40)
        content.add_widget(button)
        
        self.popup = Popup(title='Başarılı', content=content, size_hint=(None, None), size=(400, 200))
        button.bind(on_release=self.popup.dismiss)
        self.popup.open()
        
    def show_info(self, title, message):
        content = BoxLayout(orientation='vertical', padding=10, spacing=10)
        content.add_widget(Label(text=message, color=(1, 1, 1, 1), font_size='16sp'))
        button = Button(text='Tamam', size_hint=(1, None), height=40)
        content.add_widget(button)
        
        self.popup = Popup(title=title, content=content, size_hint=(None, None), size=(400, 200))
        button.bind(on_release=self.popup.dismiss)
        self.popup.open()

class PariteWindow(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.name = 'parite_window'
        
        # Ana layout
        main_layout = MDBoxLayout(
            orientation='vertical',
            spacing='15dp',
            padding='20dp'
        )
        
        # Başlık
        main_layout.add_widget(MDLabel(
            text="Güncel Parite Kurları",
            halign="center",
            font_style="H5",
            size_hint_y=None,
            height=dp(50),
            theme_text_color="Primary"  # Ana tema rengi
        ))
        
        # Son güncelleme bilgisi
        currency_data = CurrencyData()
        parite_verileri = currency_data.get_parite_verileri()
        main_layout.add_widget(MDLabel(
            text=f"Son Güncelleme: {parite_verileri[0]['tarih'] if parite_verileri else 'Veri yok'}",
            halign="center",
            font_style="Caption",
            size_hint_y=None,
            height=dp(30),
            theme_text_color="Secondary"  # İkincil tema rengi
        ))
        
        # Parite listesi için scroll view
        scroll = MDScrollView(
            do_scroll_x=False,  # Yatay scroll'u devre dışı bırak
            bar_width=10,  # Scroll bar kalınlığı
            bar_color=(0.2, 0.6, 0.8, 1),  # Scroll bar rengi
            bar_inactive_color=(0.2, 0.6, 0.8, 0.3),  # Pasif scroll bar rengi
            effect_cls="ScrollEffect"  # Smooth scroll efekti
        )
        
        # Scroll view için container
        scroll_container = MDBoxLayout(
            orientation='vertical',
            size_hint_y=None,
            height='400dp',
            padding=['15dp', '30dp', '15dp', '10dp']  # [sol, üst, sağ, alt] padding - üst padding'i artırdık
        )
        
        # Parite verilerini göster
        for parite in parite_verileri:
            try:
                # Her parite için bir satır oluştur
                parite_satiri = MDBoxLayout(
                    orientation='horizontal',
                    size_hint_y=None,
                    height=dp(45),  # Satır yüksekliğini azalttık
                    padding=['15dp', '8dp'],  # [yatay, dikey] padding
                    md_bg_color=(0.96, 0.96, 0.98, 1),  # Arka plan rengi
                    radius=[8,],  # Köşe yuvarlaklığı
                    spacing='10dp'  # Satır içi boşluk
                )
                
                # Parite adı
                parite_adi = currency_data.parite_adi_formatla(parite['parite'])
                parite_satiri.add_widget(MDLabel(
                    text=parite_adi,
                    halign="left",
                    font_style="Subtitle1",  # Font stilini değiştirdik
                    size_hint_x=0.6,
                    theme_text_color="Primary"  # Ana tema rengi
                ))
                
                # Parite değeri
                parite_satiri.add_widget(MDLabel(
                    text=f"{parite['son_deger']:.4f}",
                    halign="right",
                    font_style="Subtitle1",  # Font stilini değiştirdik
                    size_hint_x=0.4,
                    theme_text_color="Primary"  # Ana tema rengi
                ))
                
                scroll_container.add_widget(parite_satiri)
                
            except Exception as e:
                print(f"Parite satırı oluşturma hatası: {str(e)}")
                continue
        
        scroll.add_widget(scroll_container)
        main_layout.add_widget(scroll)
        
        # Kapat butonu
        main_layout.add_widget(MDFlatButton(
            text="Kapat",
            on_release=self.kapat_pencere,
            size_hint_y=None,
            height=dp(50),
            theme_text_color="Primary",  # Ana tema rengi
            font_style="Button"  # Buton font stili
        ))
        
        self.add_widget(main_layout)
    
    def kapat_pencere(self, *args):
        # Ana pencereye geri dön
        self.manager.current = 'dashboard'

def show_parite_window(screen_manager):
    # Eğer parite penceresi zaten varsa, onu göster
    if 'parite_window' in screen_manager.screen_names:
        screen_manager.current = 'parite_window'
    else:
        # Yeni parite penceresi oluştur ve ekle
        parite_window = PariteWindow()
        screen_manager.add_widget(parite_window)
        screen_manager.current = 'parite_window'
    
    # Pencere boyutunu ayarla
    Window.size = (400, 600)
    Window.top = 100
    Window.left = 100

class CurrencyConverterWindow(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.name = 'currency_converter'
        
        # Önce currency_data'yı başlat
        self.currency_data = CurrencyData()
        
        # Para birimi menüleri için değişkenler
        self.from_menu = None
        self.to_menu = None
        self.currencies = self.get_available_currencies()
        
        # Döviz kurlarını başlat
        self.exchange_rates = {}
        
        # UI bileşenlerini oluştur
        self._create_ui()
        
        # Kurları güncelle ve zamanlayıcıyı başlat
        self.update_exchange_rates()
        Clock.schedule_interval(self.update_exchange_rates, 300)
    
    def _create_ui(self):
        """UI bileşenlerini oluştur"""
        # Ana layout
        self.layout = BoxLayout(
            orientation='vertical',
            padding=20,
            spacing=15
        )
        
        # Başlık
        title = Label(
            text="Kur Çevirici",
            font_size='24sp',
            size_hint_y=None,
            height=50,
            color=(0.2, 0.2, 0.2, 1)
        )
        self.layout.add_widget(title)
        
        # Ana içerik container
        content = BoxLayout(
            orientation='vertical',
            padding=20,
            spacing=20,
            size_hint=(0.9, 0.8),
            pos_hint={'center_x': 0.5, 'center_y': 0.5}
        )
        
        # Miktar girişi
        self.amount_input = TextInput(
            hint_text="Miktar giriniz",
            multiline=False,
            input_filter='float',
            size_hint_y=None,
            height=50,
            font_size='16sp',
            padding=[15, 10],
            background_color=(0.95, 0.95, 0.95, 1),
            foreground_color=(0.2, 0.2, 0.2, 1),
            cursor_color=(0.2, 0.2, 0.2, 1)
        )
        self.amount_input.bind(text=self.on_amount_change)
        content.add_widget(self.amount_input)
        
        # Kaynak para birimi
        from_layout = BoxLayout(
            size_hint_y=None,
            height=50,
            spacing=10
        )
        from_label = Label(
            text="Kaynak Para Birimi:",
            size_hint_x=0.4,
            color=(0.2, 0.2, 0.2, 1)
        )
        self.from_spinner = Spinner(
            text='TRY',
            values=self.currencies,
            size_hint_x=0.6,
            background_color=(0.98, 0.98, 0.98, 1),  # Daha açık gri
            background_normal='',
            color=(0.2, 0.2, 0.2, 1)
        )
        self.from_spinner.bind(text=self.on_currency_change)
        from_layout.add_widget(from_label)
        from_layout.add_widget(self.from_spinner)
        content.add_widget(from_layout)
        
        # Hedef para birimi
        to_layout = BoxLayout(
            size_hint_y=None,
            height=50,
            spacing=10
        )
        to_label = Label(
            text="Hedef Para Birimi:",
            size_hint_x=0.4,
            color=(0.2, 0.2, 0.2, 1)
        )
        self.to_spinner = Spinner(
            text='USD',
            values=self.currencies,
            size_hint_x=0.6,
            background_color=(0.98, 0.98, 0.98, 1),  # Daha açık gri
            background_normal='',
            color=(0.2, 0.2, 0.2, 1)
        )
        self.to_spinner.bind(text=self.on_currency_change)
        to_layout.add_widget(to_label)
        to_layout.add_widget(self.to_spinner)
        content.add_widget(to_layout)
        
        # Çevir butonu
        convert_button = Button(
            text="Çevir",
            size_hint_y=None,
            height=50,
            background_color=(0.2, 0.6, 0.8, 1),  # Mavi renk
            background_normal='',
            color=(1, 1, 1, 1)  # Beyaz yazı
        )
        convert_button.bind(on_release=self.calculate_conversion)
        content.add_widget(convert_button)
        
        # Sonuç alanı
        self.result_label = Label(
            text="",
            size_hint_y=None,
            height=50,
            font_size='18sp',
            color=(0.2, 0.2, 0.2, 1)
        )
        content.add_widget(self.result_label)
        
        # Son güncelleme bilgisi
        self.update_label = Label(
            text="Son güncelleme: -",
            size_hint_y=None,
            height=30,
            font_size='12sp',
            color=(0.5, 0.5, 0.5, 1)
        )
        content.add_widget(self.update_label)
        
        self.layout.add_widget(content)
        
        # Geri dön butonu
        back_button = MDFlatButton(
            text="Geri Dön",
            size_hint=(None, None),
            size=(dp(150), dp(50)),
            pos_hint={'x': 0.05, 'y': 0.05},
            theme_text_color="Custom",
            text_color=(0.2, 0.6, 0.8, 1),  # Mavi renk
            md_bg_color=(0.98, 0.98, 0.98, 1)  # Açık gri arka plan
        )
        back_button.bind(on_release=self.go_back)
        self.layout.add_widget(back_button)
        
        self.add_widget(self.layout)
    
    def get_available_currencies(self):
        """Mevcut paritelerden kullanılabilir para birimlerini çıkar"""
        parite_verileri = self.currency_data.get_parite_verileri()
        currencies = set()
        
        for parite in parite_verileri:
            parite_name = parite['parite']
            if len(parite_name) == 6:
                curr1 = parite_name[:3]
                curr2 = parite_name[3:]
                currencies.add(curr1)
                currencies.add(curr2)
        
        return ['TRY'] + sorted([c for c in currencies if c != 'TRY'])
    
    def update_exchange_rates(self, *args):
        """Döviz kurlarını güncelle"""
        try:
            rates = {}
            latest_date = None
            
            parite_verileri = self.currency_data.get_parite_verileri()
            for parite in parite_verileri:
                parite_name = parite['parite']
                if len(parite_name) == 6:
                    from_curr = parite_name[:3]
                    to_curr = parite_name[3:]
                    rate = parite['son_deger']
                    
                    # Doğrudan ve ters kurları kaydet
                    rates[f"{from_curr}_{to_curr}"] = rate
                    rates[f"{to_curr}_{from_curr}"] = 1/rate
                    
                    if latest_date is None or parite['tarih'] > latest_date:
                        latest_date = parite['tarih']
            
            if rates:
                self.exchange_rates = rates
                self.update_label.text = f"Son güncelleme: {latest_date}"
            else:
                self.update_label.text = "Döviz kurları yüklenemedi"
                
        except Exception as e:
            print(f"Kur güncelleme hatası: {e}")
            self.update_label.text = "Döviz kurları güncellenirken hata oluştu"
    
    def on_currency_change(self, instance, value):
        """Para birimi değiştiğinde çağrılır"""
        self.calculate_conversion()
    
    def on_amount_change(self, instance, value):
        self.calculate_conversion()
    
    def calculate_conversion(self, *args):
        try:
            if not self.amount_input.text:
                self.result_label.text = ""
                return
                
            amount = float(self.amount_input.text)
            from_curr = self.from_spinner.text
            to_curr = self.to_spinner.text
            
            if from_curr == to_curr:
                self.result_label.text = f"{amount:.2f} {from_curr} = {amount:.2f} {to_curr}"
                return
            
            if not self.exchange_rates:
                self.result_label.text = "Döviz kurları yüklenemedi. Lütfen tekrar deneyin."
                return
            
            # Önce doğrudan çevrimi dene
            direct_key = f"{from_curr}_{to_curr}"
            if direct_key in self.exchange_rates:
                rate = self.exchange_rates[direct_key]
                result = amount * rate
                self.result_label.text = f"{amount:.2f} {from_curr} = {result:.2f} {to_curr}"
                return
            
            # USD üzerinden çapraz kur hesaplama
            usd_key1 = f"{from_curr}_USD"
            usd_key2 = f"USD_{to_curr}"
            
            if usd_key1 in self.exchange_rates and usd_key2 in self.exchange_rates:
                # Önce USD'ye çevir, sonra hedef para birimine
                amount_in_usd = amount * self.exchange_rates[usd_key1]
                result = amount_in_usd * self.exchange_rates[usd_key2]
                self.result_label.text = f"{amount:.2f} {from_curr} = {result:.2f} {to_curr} (USD üzerinden)"
                return
            
            # TL üzerinden çapraz kur hesaplama
            try_key1 = f"{from_curr}_TRY"
            try_key2 = f"TRY_{to_curr}"
            
            if try_key1 in self.exchange_rates and try_key2 in self.exchange_rates:
                # Önce TL'ye çevir, sonra hedef para birimine
                amount_in_try = amount * self.exchange_rates[try_key1]
                result = amount_in_try * self.exchange_rates[try_key2]
                self.result_label.text = f"{amount:.2f} {from_curr} = {result:.2f} {to_curr} (TL üzerinden)"
                return
            
            self.result_label.text = "Bu para birimleri arasında dönüşüm yapılamıyor"
            
        except ValueError:
            self.result_label.text = "Lütfen geçerli bir miktar girin"
        except Exception as e:
            self.result_label.text = f"Hata oluştu: {str(e)}"
    
    def go_back(self, *args):
        # Zamanlayıcıyı durdur
        Clock.unschedule(self.update_exchange_rates)
        self.manager.current = 'dashboard'

def show_currency_converter(manager):
    """Kur çevirici penceresini göster"""
    if 'currency_converter' not in manager.screen_names:
        manager.add_widget(CurrencyConverterWindow())
    manager.current = 'currency_converter'
    # Pencere boyutunu ayarla
    Window.size = (400, 600)
    Window.top = 100
    Window.left = 100

class FeedbackWindow(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.name = 'feedback_window'
        
        # Geri bildirim soruları
        self.questions = [
            "Uygulamanın arayüzü kullanıcı dostu mu?",
            "Para birimi çevirme işlemleri kolay ve anlaşılır mı?",
            "Döviz kurları güncel ve doğru mu?",
            "Uygulama hızı yeterli mi?",
            "Grafikler ve istatistikler anlaşılır mı?",
            "Uygulama tasarımı modern ve çekici mi?",
            "Bildirimler ve uyarılar yeterli mi?",
            "Uygulama kararlı çalışıyor mu?",
            "Menü yapısı ve navigasyon kolay mı?",
            "Genel olarak uygulamadan memnun musunuz?"
        ]
        
        # Kullanıcı yanıtları için sözlük
        self.answers = {}
        
        # Ana layout
        self.layout = BoxLayout(
            orientation='vertical',
            padding=20,
            spacing=15
        )
        
        # Başlık
        title = Label(
            text="Geri Bildirim Formu",
            font_size='24sp',
            size_hint_y=None,
            height=50,
            color=(0.2, 0.2, 0.2, 1)
        )
        self.layout.add_widget(title)
        
        # İsim girişi
        name_layout = BoxLayout(
            size_hint_y=None,
            height=50,
            spacing=10
        )
        name_label = Label(
            text="Adınız:",
            size_hint_x=0.3,
            color=(0.2, 0.2, 0.2, 1)
        )
        self.name_input = TextInput(
            multiline=False,
            size_hint_x=0.7,
            background_color=(0.98, 0.98, 0.98, 1),
            foreground_color=(0.2, 0.2, 0.2, 1),
            cursor_color=(0.2, 0.2, 0.2, 1)
        )
        name_layout.add_widget(name_label)
        name_layout.add_widget(self.name_input)
        self.layout.add_widget(name_layout)
        
        # Sorular için scroll view
        scroll = ScrollView(
            do_scroll_x=False,
            bar_width=10,
            bar_color=(0.2, 0.6, 0.8, 1),
            bar_inactive_color=(0.2, 0.6, 0.8, 0.3),
            size_hint=(1, 0.7)  # Ekranın %70'ini kaplasın
        )
        
        # Scroll view için container
        scroll_container = BoxLayout(
            orientation='vertical',
            size_hint_y=None,
            spacing=20,
            padding=[0, 10, 0, 10]
        )
        scroll_container.bind(minimum_height=scroll_container.setter('height'))
        
        # Her soru için bir kart oluştur
        for i, question in enumerate(self.questions):
            # Soru kartı
            card = BoxLayout(
                orientation='vertical',
                size_hint_y=None,
                height=120,
                padding=10,
                spacing=5
            )
            
            # Kart arka planı
            with card.canvas.before:
                Color(0.98, 0.98, 0.98, 1)  # Açık gri arka plan
                RoundedRectangle(
                    pos=card.pos,
                    size=card.size,
                    radius=[10,]
                )
            
            # Soru numarası ve metni
            question_header = BoxLayout(
                size_hint_y=None,
                height=40,
                spacing=5
            )
            question_number = Label(
                text=f"Soru {i+1}:",
                size_hint_x=0.2,
                color=(0.2, 0.6, 0.8, 1),
                bold=True
            )
            question_text = Label(
                text=question,
                size_hint_x=0.8,
                color=(0.2, 0.2, 0.2, 1),
                text_size=(Window.width - 100, None),
                halign='left',
                valign='middle'
            )
            question_text.bind(size=question_text.setter('text_size'))
            question_header.add_widget(question_number)
            question_header.add_widget(question_text)
            card.add_widget(question_header)
            
            # Slider container
            slider_container = BoxLayout(
                size_hint_y=None,
                height=40,
                spacing=10
            )
            
            # Slider
            slider = Slider(
                min=1,
                max=5,
                step=1,
                value=3,
                size_hint_x=0.8
            )
            slider.bind(value=lambda instance, value, q=question: self.update_answer(q, value))
            
            # Slider değer etiketi
            value_label = Label(
                text="3",
                size_hint_x=0.2,
                color=(0.2, 0.2, 0.2, 1)
            )
            slider.bind(value=lambda instance, value, label=value_label: setattr(label, 'text', str(int(value))))
            
            slider_container.add_widget(slider)
            slider_container.add_widget(value_label)
            card.add_widget(slider_container)
            
            # Değer açıklaması
            explanation = Label(
                text="1: Kesinlikle Katılmıyorum - 5: Kesinlikle Katılıyorum",
                size_hint_y=None,
                height=20,
                color=(0.5, 0.5, 0.5, 1),
                font_size='12sp'
            )
            card.add_widget(explanation)
            
            scroll_container.add_widget(card)
            self.answers[question] = 3  # Varsayılan değer
        
        scroll.add_widget(scroll_container)
        self.layout.add_widget(scroll)
        
        # Butonlar için container
        button_container = BoxLayout(
            orientation='horizontal',
            size_hint_y=None,
            height=50,
            spacing=20,
            padding=[0, 10, 0, 0]
        )
        
        # Geri dön butonu
        back_button = MDFlatButton(
            text="Geri Dön",
            size_hint_x=0.4,
            theme_text_color="Custom",
            text_color=(0.2, 0.6, 0.8, 1),
            md_bg_color=(0.98, 0.98, 0.98, 1)
        )
        back_button.bind(on_release=self.go_back)
        
        # Gönder butonu
        submit_button = Button(
            text="Geri Bildirimi Gönder",
            size_hint_x=0.6,
            background_color=(0.2, 0.6, 0.8, 1),
            background_normal='',
            color=(1, 1, 1, 1)
        )
        submit_button.bind(on_release=self.submit_feedback)
        
        button_container.add_widget(back_button)
        button_container.add_widget(submit_button)
        self.layout.add_widget(button_container)
        
        self.add_widget(self.layout)
    
    def update_answer(self, question, value):
        """Slider değeri değiştiğinde cevabı güncelle"""
        self.answers[question] = int(value)
    
    def submit_feedback(self, *args):
        """Geri bildirimi kaydet"""
        if not self.name_input.text.strip():
            self.show_error("Lütfen adınızı giriniz")
            return
        
        # feedback_csv klasörünü oluştur
        if not os.path.exists('feedback_csv'):
            os.makedirs('feedback_csv')
        
        # CSV dosya adını oluştur (Türkçe karakterleri temizle)
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        safe_name = ''.join(c for c in self.name_input.text if c.isalnum() or c in ' -_')
        filename = f"feedback_csv/{safe_name}_{timestamp}.csv"
        
        try:
            # UTF-8-SIG (BOM ile) encoding kullanarak yaz
            with open(filename, 'w', newline='', encoding='utf-8-sig') as file:
                writer = csv.writer(file)
                # Başlık satırı
                writer.writerow(['Tarih', 'İsim', 'Soru', 'Puan'])
                # Cevapları yaz
                current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                for question, answer in self.answers.items():
                    writer.writerow([current_time, self.name_input.text, question, answer])
            
            self.show_success("Geri bildiriminiz başarıyla kaydedildi")
            self.go_back()
            
        except Exception as e:
            self.show_error(f"Geri bildirim kaydedilirken hata oluştu: {str(e)}")
    
    def show_error(self, message):
        """Hata mesajı göster"""
        popup = Popup(
            title='Hata',
            content=Label(text=message, color=(1, 1, 1, 1), font_size='16sp'),
            size_hint=(None, None),
            size=(400, 200)
        )
        popup.open()
    
    def show_success(self, message):
        """Başarı mesajı göster"""
        popup = Popup(
            title='Başarılı',
            content=Label(text=message, color=(1, 1, 1, 1), font_size='16sp'),
            size_hint=(None, None),
            size=(400, 200)
        )
        popup.open()
    
    def go_back(self, *args):
        """Ana ekrana dön"""
        self.manager.current = 'dashboard'

def show_feedback_window(manager):
    """Geri bildirim penceresini göster"""
    if 'feedback_window' not in manager.screen_names:
        manager.add_widget(FeedbackWindow())
    manager.current = 'feedback_window'
    # Pencere boyutunu ayarla
    Window.size = (500, 700)
    Window.top = 100
    Window.left = 100 