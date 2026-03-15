from kivymd.app import MDApp
from kivy.uix.screenmanager import Screen, ScreenManager, SlideTransition
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.core.window import Window
from kivy.graphics import Color, Rectangle, RoundedRectangle
from kivy.utils import get_color_from_hex
from kivy.lang import Builder
from kivy.config import Config
import csv
import os
import re
import random
import string
import unicodedata
from kivy.uix.popup import Popup
from custom_popup import CustomPopup
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.gridlayout import GridLayout

# Klavye ayarlarını en başta yapılandır
Config.set('kivy', 'keyboard_mode', 'managed')
Config.set('kivy', 'keyboard_layout', 'qwerty')
Config.set('kivy', 'keyboard_visible', '1')
Config.set('kivy', 'keyboard_height', '300')



class ModernButton(Button):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.background_normal = ''
        self.background_color = (0.2, 0.6, 0.8, 1)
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

class KayitOlScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.kisi_rumuz_sifre_dir = 'kisi_rumuz_sifre'
        if not os.path.exists(self.kisi_rumuz_sifre_dir):
            os.makedirs(self.kisi_rumuz_sifre_dir)
            
        # Ana layout
        main_layout = BoxLayout(orientation='vertical', padding=40, spacing=20)
        
        # Başlık
        title_label = Label(
            text='Kayıt Ol',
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
            height=400  # Container yüksekliği
        )
        
        # Ad Soyad bölümü
        ad_soyad_label = Label(
            # text='Ad Soyad',
            font_size=16,
            color=(0.2, 0.2, 0.2, 1),
            size_hint_y=None,
            height=30,
            halign='left'
        )
        input_container.add_widget(ad_soyad_label)
        
        self.ad_soyad_input = TextInput(
            hint_text='Ad Soyad giriniz',
            multiline=False,
            size_hint_y=None,
            height=45,
            font_size=16,
            padding=[10, 10]
        )
        input_container.add_widget(self.ad_soyad_input)
        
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
            hint_text='Rumuz(Nickname) giriniz',
            multiline=False,
            size_hint_y=None,
            height=45,
            font_size=16,
            padding=[10, 10]
        )
        input_container.add_widget(self.rumuz_input)
        
        # Şifre bölümü
        sifre_label = Label(
            text='Şifre',
            font_size=16,
            color=(0.2, 0.2, 0.2, 1),
            size_hint_y=None,
            height=30,
            halign='left'
        )
        input_container.add_widget(sifre_label)
        
        # Şifre input ve görünürlük butonu için container
        sifre_container = BoxLayout(
            orientation='horizontal',
            spacing=10,
            size_hint_y=None,
            height=45
        )
        
        self.sifre_input = TextInput(
            hint_text='Şifre giriniz',
            password=True,
            multiline=False,
            size_hint_x=0.85,
            font_size=16,
            padding=[10, 10]
        )
        sifre_container.add_widget(self.sifre_input)
        
        sifre_toggle = ModernButton(
            text='Gör',
            size_hint_x=0.15,
            on_press=lambda x: self.toggle_password_visibility(self.sifre_input)
        )
        sifre_container.add_widget(sifre_toggle)
        input_container.add_widget(sifre_container)
        
        # Şifre tekrarı bölümü
        sifre_tekrar_label = Label(
            text='Şifre Tekrarı',
            font_size=16,
            color=(0.2, 0.2, 0.2, 1),
            size_hint_y=None,
            height=30,
            halign='left'
        )
        input_container.add_widget(sifre_tekrar_label)
        
        # Şifre tekrarı input ve görünürlük butonu için container
        sifre_tekrar_container = BoxLayout(
            orientation='horizontal',
            spacing=10,
            size_hint_y=None,
            height=45
        )
        
        self.sifre_tekrar_input = TextInput(
            hint_text='Şifreyi tekrar giriniz',
            password=True,
            multiline=False,
            size_hint_x=0.85,
            font_size=16,
            padding=[10, 10]
        )
        sifre_tekrar_container.add_widget(self.sifre_tekrar_input)
        
        sifre_tekrar_toggle = ModernButton(
            text='Gör',
            size_hint_x=0.15,
            on_press=lambda x: self.toggle_password_visibility(self.sifre_tekrar_input)
        )
        sifre_tekrar_container.add_widget(sifre_tekrar_toggle)
        input_container.add_widget(sifre_tekrar_container)
        
        main_layout.add_widget(input_container)
        
        # Butonlar için container
        button_container = BoxLayout(
            orientation='vertical',
            spacing=15,
            size_hint_y=None,
            height=150
        )
        
        # Şifre öner butonu
        suggest_password_button = ModernButton(
            text='Şifre Öner',
            size_hint_y=None,
            height=45
        )
        suggest_password_button.bind(on_press=self.generate_password)
        button_container.add_widget(suggest_password_button)
        
        # Kayıt ol butonu
        register_button = ModernButton(
            text='Kayıt Ol',
            size_hint_y=None,
            height=45
        )
        register_button.bind(on_press=self.kayit_ol)
        button_container.add_widget(register_button)
        
        # Giriş yap butonu
        login_button = Button(
            text='Hesabım var, giriş yapmak istiyorum',
            size_hint_y=None,
            height=45,
            background_color=(0.4, 0.4, 0.4, 1),
            color=(1, 1, 1, 1)
        )
        login_button.bind(on_press=self.go_to_login)
        button_container.add_widget(login_button)
        
        main_layout.add_widget(button_container)
        
        # Mesaj etiketi
        self.message_label = Label(
            text='',
            color=(1, 0, 0, 1),
            size_hint_y=None,
            height=30
        )
        main_layout.add_widget(self.message_label)
        
        # Ana layout'u ekrana ekle
        self.add_widget(main_layout)
        
    def toggle_password_visibility(self, text_input):
        text_input.password = not text_input.password
        
    def go_to_login(self, instance):
        # Login ekranına yönlendir
        self.manager.transition = SlideTransition(direction='right')
        self.manager.current = 'login'
        
    def generate_password(self, instance):
        # Basit şifre oluştur (8 karakter)
        length = 8
        chars = string.ascii_letters + string.digits
        password = ''.join(random.choice(chars) for _ in range(length))
        
        self.sifre_input.text = password
        self.sifre_tekrar_input.text = password
        
        self.message_label.text = "Şifre oluşturuldu ve alanlara yerleştirildi."
        self.message_label.color = (0, 0, 1, 1)  # Mavi renk
        
    def kayit_ol(self, instance):
        ad_soyad = self.ad_soyad_input.text.strip()
        rumuz = self.rumuz_input.text.strip()
        sifre = self.sifre_input.text
        sifre_tekrar = self.sifre_tekrar_input.text
        
        # Boş alan kontrolü
        if not all([ad_soyad, rumuz, sifre, sifre_tekrar]):
            self.message_label.text = "Lütfen tüm alanları doldurun."
            return
            
        # Şifre eşleşme kontrolü
        if sifre != sifre_tekrar:
            self.message_label.text = "Şifreler eşleşmiyor!"
            return
            
        # Rumuz kullanımda mı kontrolü
        user_file = os.path.join(self.kisi_rumuz_sifre_dir, f"{rumuz}.csv")
        if os.path.exists(user_file):
            self.message_label.text = "Bu rumuz zaten kullanılıyor!"
            return
            
        try:
            # CSV'ye kaydet
            with open(user_file, 'w', newline='', encoding='utf-8-sig') as f:
                writer = csv.writer(f)
                writer.writerow(['Ad Soyad', 'Rumuz', 'Şifre'])
                writer.writerow([ad_soyad, rumuz, sifre])
                
            # Alanları temizle
            self.ad_soyad_input.text = ''
            self.rumuz_input.text = ''
            self.sifre_input.text = ''
            self.sifre_tekrar_input.text = ''
            
            # Başarılı mesajı
            self.message_label.text = "Kayıt başarılı! Giriş ekranına yönlendiriliyorsunuz..."
            self.message_label.color = (0, 1, 0, 1)  # Yeşil renk
            
            # Giriş ekranına yönlendir
            self.manager.transition = SlideTransition(direction='right')
            self.manager.current = 'login'
            
        except Exception as e:
            self.message_label.text = f"Kayıt sırasında bir hata oluştu: {str(e)}"
            self.message_label.color = (1, 0, 0, 1) 