from kivymd.app import MDApp
from kivy.uix.screenmanager import Screen, ScreenManager, SlideTransition
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.core.window import Window
from kivy.graphics import Color, Rectangle, RoundedRectangle
from kivy.config import Config
import csv
import os
from custom_popup import CustomPopup
import string
import random

# Klavye ayarlarını en başta yapılandır
Config.set('kivy', 'keyboard_mode', 'managed')
Config.set('kivy', 'keyboard_layout', 'qwerty')
Config.set('kivy', 'keyboard_visible', '1')
Config.set('kivy', 'keyboard_height', '300')

class ModernButton(Button):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.background_normal = ''
        self.background_color = (0.2, 0.6, 0.8, 1)  # Mavi renk
        self.color = (1, 1, 1, 1)
        self.font_size = '16sp'
        self.bold = True
        with self.canvas.before:
            Color(0.2, 0.6, 0.8, 1)
            self.rect = RoundedRectangle(pos=self.pos, size=self.size, radius=[8,])
        self.bind(pos=self._update_rect, size=self._update_rect)

    def _update_rect(self, instance, value):
        self.rect.pos = instance.pos
        self.rect.size = instance.size

class PasswordChangeScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.kisi_rumuz_sifre_dir = 'kisi_rumuz_sifre'
        
        # Ana layout
        main_layout = BoxLayout(orientation='vertical', padding=40, spacing=20)
        
        # Başlık
        title_label = Label(
            text='Şifre Değiştir',
            font_size=32,
            color=(0.2, 0.6, 0.8, 1),  # Mavi renk
            bold=True,
            size_hint_y=None,
            height=50
        )
        main_layout.add_widget(title_label)
        
        # Input alanları için container
        input_container = BoxLayout(
            orientation='vertical',
            spacing=25,  # Inputlar arası boşluk
            size_hint_y=None,
            height=300  # Container yüksekliği
        )
        
        # Rumuz bölümü
        rumuz_label = Label(
            text='Rumuz',
            font_size=16,
            color=(0.2, 0.2, 0.2, 1),
            size_hint_y=None,
            height=30,
            halign='left'
        )
        input_container.add_widget(rumuz_label)
        
        self.rumuz_input = TextInput(
            hint_text='Rumuzunuzu giriniz',
            multiline=False,
            size_hint_y=None,
            height=45,
            font_size=16,
            padding=[10, 10]
        )
        input_container.add_widget(self.rumuz_input)
        
        # Yeni şifre bölümü
        yeni_sifre_label = Label(
            text='Yeni Şifre',
            font_size=16,
            color=(0.2, 0.2, 0.2, 1),
            size_hint_y=None,
            height=30,
            halign='left'
        )
        input_container.add_widget(yeni_sifre_label)
        
        # Yeni şifre input ve görünürlük butonu için container
        yeni_sifre_container = BoxLayout(
            orientation='horizontal',
            spacing=10,
            size_hint_y=None,
            height=45
        )
        
        self.yeni_sifre_input = TextInput(
            hint_text='Yeni şifrenizi giriniz',
            password=True,
            multiline=False,
            size_hint_x=0.85,
            font_size=16,
            padding=[10, 10]
        )
        yeni_sifre_container.add_widget(self.yeni_sifre_input)
        
        yeni_sifre_toggle = ModernButton(
            text='Gör',
            size_hint_x=0.15,
            on_press=lambda x: self.toggle_password_visibility(self.yeni_sifre_input)
        )
        yeni_sifre_container.add_widget(yeni_sifre_toggle)
        input_container.add_widget(yeni_sifre_container)
        
        # Yeni şifre tekrarı bölümü
        yeni_sifre_tekrar_label = Label(
            text='Yeni Şifre Tekrarı',
            font_size=16,
            color=(0.2, 0.2, 0.2, 1),
            size_hint_y=None,
            height=30,
            halign='left'
        )
        input_container.add_widget(yeni_sifre_tekrar_label)
        
        # Yeni şifre tekrarı input ve görünürlük butonu için container
        yeni_sifre_tekrar_container = BoxLayout(
            orientation='horizontal',
            spacing=10,
            size_hint_y=None,
            height=45
        )
        
        self.yeni_sifre_tekrar_input = TextInput(
            hint_text='Yeni şifrenizi tekrar giriniz',
            password=True,
            multiline=False,
            size_hint_x=0.85,
            font_size=16,
            padding=[10, 10]
        )
        yeni_sifre_tekrar_container.add_widget(self.yeni_sifre_tekrar_input)
        
        yeni_sifre_tekrar_toggle = ModernButton(
            text='Gör',
            size_hint_x=0.15,
            on_press=lambda x: self.toggle_password_visibility(self.yeni_sifre_tekrar_input)
        )
        yeni_sifre_tekrar_container.add_widget(yeni_sifre_tekrar_toggle)
        input_container.add_widget(yeni_sifre_tekrar_container)
        
        main_layout.add_widget(input_container)
        
        # Butonlar için container
        button_container = BoxLayout(
            orientation='vertical',
            spacing=15,
            size_hint_y=None,
            height=150  # Yüksekliği artırıldı
        )
        
        # Şifre öner butonu
        suggest_password_button = ModernButton(
            text='Şifre Öner',
            size_hint_y=None,
            height=45
        )
        suggest_password_button.bind(on_press=self.generate_password)
        button_container.add_widget(suggest_password_button)
        
        # Şifre değiştir butonu
        change_password_button = ModernButton(
            text='Şifreyi Değiştir',
            size_hint_y=None,
            height=45
        )
        change_password_button.bind(on_press=self.change_password)
        button_container.add_widget(change_password_button)
        
        # Geri dön butonu
        back_button = Button(
            text='Geri Dön',
            size_hint_y=None,
            height=45,
            background_color=(0.4, 0.4, 0.4, 1),
            color=(1, 1, 1, 1)
        )
        back_button.bind(on_press=self.go_back)
        button_container.add_widget(back_button)
        
        main_layout.add_widget(button_container)
        
        # Ana layout'u ekrana ekle
        self.add_widget(main_layout)
    
    def toggle_password_visibility(self, text_input):
        text_input.password = not text_input.password
    
    def show_error(self, message):
        popup = CustomPopup()
        popup.show_error(message)
    
    def show_success(self, message):
        popup = CustomPopup()
        popup.show_success(message)
    
    def change_password(self, instance):
        rumuz = self.rumuz_input.text.strip()
        yeni_sifre = self.yeni_sifre_input.text
        yeni_sifre_tekrar = self.yeni_sifre_tekrar_input.text
        
        # Boş alan kontrolü
        if not all([rumuz, yeni_sifre, yeni_sifre_tekrar]):
            self.show_error("Lütfen tüm alanları doldurun.")
            return
        
        # Şifre eşleşme kontrolü
        if yeni_sifre != yeni_sifre_tekrar:
            self.show_error("Yeni şifreler eşleşmiyor!")
            return
        
        # Kullanıcı dosyası kontrolü
        user_file = os.path.join(self.kisi_rumuz_sifre_dir, f"{rumuz}.csv")
        if not os.path.exists(user_file):
            self.show_error("Kullanıcı bulunamadı!")
            return
        
        try:
            # Mevcut kullanıcı bilgilerini oku
            with open(user_file, 'r', encoding='utf-8-sig') as f:
                reader = csv.reader(f)
                next(reader)  # Skip header
                stored_data = next(reader)
                ad_soyad = stored_data[0]
            
            # Yeni şifreyi kaydet
            with open(user_file, 'w', newline='', encoding='utf-8-sig') as f:
                writer = csv.writer(f)
                writer.writerow(['Ad Soyad', 'Rumuz', 'Şifre'])
                writer.writerow([ad_soyad, rumuz, yeni_sifre])
            
            # Alanları temizle
            self.rumuz_input.text = ''
            self.yeni_sifre_input.text = ''
            self.yeni_sifre_tekrar_input.text = ''
            
            # Başarılı mesajı göster
            self.show_success("Şifreniz başarıyla güncellendi!")
            
            # Dashboard'a geri dön
            Clock.schedule_once(lambda dt: self.go_back(), 2)
            
        except Exception as e:
            self.show_error(f"Şifre değiştirme sırasında bir hata oluştu: {str(e)}")
    
    def go_back(self, *args):
        self.manager.transition = SlideTransition(direction='right')
        self.manager.current = 'dashboard'
    
    def generate_password(self, instance):
        # Basit şifre oluştur (8 karakter)
        length = 8
        chars = string.ascii_letters + string.digits
        password = ''.join(random.choice(chars) for _ in range(length))
        
        # Şifreleri alanlara yerleştir
        self.yeni_sifre_input.text = password
        self.yeni_sifre_tekrar_input.text = password
        
        # Başarılı mesajı göster
        self.show_success("Şifre oluşturuldu ve alanlara yerleştirildi.") 