from kivymd.app import MDApp
from kivy.uix.screenmanager import ScreenManager, SlideTransition
from kivy.core.window import Window
from kivy.utils import get_color_from_hex
from kivy.config import Config
import os

# Tüm dokunmatik girişleri devre dışı bırak
Config.set('input', 'wm_touch', 'disable')
Config.set('input', 'wm_pen', 'disable')
Config.set('input', 'touchpad', 'enable')
Config.set('input','keyboard','enable')

# Sadece klavye girişi için ayarlar
Config.set('kivy', 'keyboard_mode', 'system')
Config.set('kivy', 'keyboard_layout', 'qwerty')

# Pencere boyutu ayarları - minimum değerleri ayarla
Config.set('graphics', 'minimum_width', '750')
Config.set('graphics', 'minimum_height', '850')
Config.set('graphics', 'width', '750')
Config.set('graphics', 'height', '850')
Config.set('graphics', 'resizable', '1')  # Yeniden boyutlandırılabilir yap
Config.set('graphics', 'borderless', '0')  # Kenarlıklı pencere
Config.set('graphics', 'fullscreen', '0')  # Tam ekran değil

# Import screens
from onboarding_screen import OnboardingScreen
from kayit_ol import KayitOlScreen
from login_screen import LoginScreen
from tercih_preferences import TercihPreferencesScreen
from dashboard_screen import DashboardScreen
from password_change_screen import PasswordChangeScreen
from custom_popup import CustomPopup
from goals_screen import GoalsScreen

class BudgetApp(MDApp):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.current_user = None
        self.title = "Budget App"
        
        # Pencere rengini ayarla
        Window.clearcolor = get_color_from_hex('#F5F6FA')  # Modern light gray background
        
        # ESC tuşu için event binding
        Window.bind(on_keyboard=self._on_keyboard)
        
    def _on_keyboard(self, window, key, *args):
        if key == 27:  # ESC tuşu
            self.stop()
            return True
        return False
        
    def build(self):
        # Pencere boyutunu ayarla
        Window.size = (400, 700)
        Window.minimum_width = 750
        Window.minimum_height = 750
        
        # Create screen manager
        sm = ScreenManager()
        
        # Add screens
        sm.add_widget(OnboardingScreen(name='onboarding'))
        sm.add_widget(KayitOlScreen(name='kayit_ol'))
        sm.add_widget(LoginScreen(name='login'))
        sm.add_widget(TercihPreferencesScreen(name='preferences'))
        sm.add_widget(DashboardScreen(name='dashboard'))
        sm.add_widget(PasswordChangeScreen(name='password_change'))
        sm.add_widget(GoalsScreen(name='goals'))
        
        return sm
        
    def on_start(self):
        # Uygulama başladığında klavye modunu ayarla
        Window.softinput_mode = 'below_target'
        
        # Pencereyi merkeze al
        Window.top = 50
        Window.left = 50
        
    def on_stop(self):
        try:
            # Uygulama kapandığında klavyeyi kapat
            Window.softinput_mode = 'pan'
            
            # Event binding'i kaldır
            Window.unbind(on_keyboard=self._on_keyboard)
            
            # Tüm widget'ları temizle
            if self.root:
                self.root.clear_widgets()
                
        except Exception as e:
            print(f"Kapatma sırasında hata: {str(e)}")
            
    def on_pause(self):
        # Uygulama duraklatıldığında
        return True
        
    def on_resume(self):
        # Uygulama devam ettirildiğinde
        pass

if __name__ == '__main__':
    try:
        # Başlangıçta koyu tema yüklenecek
        Window.clearcolor = (0.1, 0.1, 0.1, 1)  # Koyu tema başlangıcı
        BudgetApp().run()
    except Exception as e:
        print(f"Uygulama hatası: {str(e)}")
    # finally:
        # Uygulama kapandığında pencereyi temizle
        # Window.close() 