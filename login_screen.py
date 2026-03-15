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
from kivy.clock import Clock
from data_export import DataExporter
from datetime import datetime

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

class LoginScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.kisi_rumuz_sifre_dir = 'kisi_rumuz_sifre'
        self.veriler_csv_dir = 'veriler_csv'
        self.data_exporter = DataExporter()
        self.current_acc_file = 'current_acc.txt'
        
        # Ana layout
        main_layout = BoxLayout(orientation='vertical', padding=40, spacing=20)
        
        # Ana başlık
        title_label = Label(
            text='Budget.',
            font_size=56,
            color=(0.2, 0.6, 0.8, 1),  # Mavi renk
            bold=True,
            size_hint_y=None,
            height=80
        )
        main_layout.add_widget(title_label)
        
        # Alt başlık
        subtitle_label = Label(
            text='Giriş Yap',
            font_size=32,
            color=(0.2, 0.6, 0.8, 1),  # Mavi renk
            bold=True,
            size_hint_y=None,
            height=50
        )
        main_layout.add_widget(subtitle_label)
        
        # Input alanları için container
        input_container = BoxLayout(
            orientation='vertical',
            spacing=25,  # Inputlar arası boşluk
            size_hint_y=None,
            height=200  # Container yüksekliği
        )
        
        # Rumuz bölümü
        rumuz_label = Label(
            text='Rumuz(Kullanıcı Adı)',
            font_size=16,
            color=(0.2, 0.2, 0.2, 1),
            size_hint_y=None,
            height=30,
            halign='left'
        )
        input_container.add_widget(rumuz_label)
        
        self.rumuz_input = TextInput(
            hint_text='Rumuz giriniz',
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
        
        main_layout.add_widget(input_container)
        
        # Butonlar için container
        button_container = BoxLayout(
            orientation='vertical',
            spacing=15,
            size_hint_y=None,
            height=120
        )
        
        # Giriş yap butonu
        login_button = ModernButton(
            text='Giriş Yap',
            size_hint_y=None,
            height=45
        )
        login_button.bind(on_press=self.login)
        button_container.add_widget(login_button)
        
        # Kayıt ol butonu
        register_button = Button(
            text='Kayıt Ol',
            size_hint_y=None,
            height=45,
            background_color=(0.4, 0.4, 0.4, 1),
            color=(1, 1, 1, 1)
        )
        register_button.bind(on_press=self.go_to_register)
        button_container.add_widget(register_button)
        
        main_layout.add_widget(button_container)
        
        # Ana layout'u ekrana ekle
        self.add_widget(main_layout)
    
    def toggle_password_visibility(self, text_input):
        text_input.password = not text_input.password
        
    def show_error(self, message):
        popup = CustomPopup()
        popup.show_error(message)
        
    def save_current_user_info(self, rumuz, ad_soyad):
        """Giriş yapan kullanıcının bilgilerini current_acc.txt'ye kaydet"""
        try:
            with open(self.current_acc_file, 'w', encoding='utf-8') as f:
                f.write(f"Username: {rumuz}\n")
                f.write(f"FullName: {ad_soyad}\n")
                f.write(f"LoginTime: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            return True
        except Exception as e:
            print(f"Kullanıcı bilgisi kaydetme hatası: {str(e)}")
            return False
    
    def login(self, instance):
        rumuz = self.rumuz_input.text.strip()
        sifre = self.sifre_input.text
        
        if not rumuz or not sifre:
            self.show_error("Lütfen rumuz ve şifrenizi girin.")
            return
            
        user_file = os.path.join(self.kisi_rumuz_sifre_dir, f"{rumuz}.csv")
        if not os.path.exists(user_file):
            self.show_error("Kullanıcı bulunamadı.")
            return
            
        try:
            with open(user_file, 'r', encoding='utf-8') as f:
                reader = csv.reader(f)
                next(reader)  # Skip header
                stored_data = next(reader)
                ad_soyad = stored_data[0]
                stored_password = stored_data[2]
                
                if sifre == stored_password:
                    # Clear inputs
                    self.rumuz_input.text = ''
                    self.sifre_input.text = ''
                    
                    # Store current user in app
                    MDApp.get_running_app().current_user = rumuz
                    
                    # Save user info to current_acc.txt
                    if not self.save_current_user_info(rumuz, ad_soyad):
                        self.show_error("Kullanıcı bilgileri kaydedilemedi.")
                        return
                    
                    # Kullanıcının tercihleri var mı kontrol et
                    user_preferences_file = os.path.join(self.veriler_csv_dir, f"{rumuz}_preferences.csv")
                    if os.path.exists(user_preferences_file):
                        # Tercihler varsa dashboard'a yönlendir
                        Clock.schedule_once(lambda dt: self.go_to_dashboard())
                    else:
                        # User has no preferences, go to preferences screen
                        self.manager.transition = SlideTransition(direction='left')
                        self.manager.current = 'preferences'
                else:
                    self.show_error("Şifre yanlış.")
                    
        except Exception as e:
            self.show_error(f"Giriş sırasında bir hata oluştu: {str(e)}")
            
    def go_to_register(self, instance):
        self.manager.transition = SlideTransition(direction='right')
        self.manager.current = 'kayit_ol'

    def go_to_dashboard(self):
        self.manager.transition = SlideTransition(direction='left')
        self.manager.current = 'dashboard' 