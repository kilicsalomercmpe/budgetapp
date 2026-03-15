from kivymd.app import MDApp
from kivy.uix.screenmanager import Screen, ScreenManager, SlideTransition
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.spinner import Spinner
from kivy.core.window import Window
from kivy.graphics import Color, Rectangle, RoundedRectangle
from kivy.utils import get_color_from_hex
from kivy.lang import Builder
from kivy.uix.popup import Popup
import csv
import os
from datetime import datetime
from custom_popup import CustomPopup, show_parite_window, show_currency_converter, show_feedback_window
from kivy.clock import Clock
from data_export import DataExporter
from goals_screen import GoalsScreen

# KV string for styling
Builder.load_string('''
<DashboardScreen>:
    canvas.before:
        Color:
            rgba: 0.96, 0.96, 0.98, 1  # F5F6FA
        Rectangle:
            pos: self.pos
            size: self.size
    
    # Kullanıcı adı gösterimi - En üstte, sağda
    BoxLayout:
        orientation: 'vertical'
        size_hint: None, None
        size: '150dp', '30dp'
        pos_hint: {'right': 1, 'top': 0.98}
        padding: ['5dp', '5dp', '5dp', '5dp']
        canvas.before:
            Color:
                rgba: 0.2, 0.6, 0.8, 0.1  # Ana tema rengi, hafif transparan
            RoundedRectangle:
                pos: self.pos
                size: self.size
                radius: [8,]
        
        Label:
            id: full_name_display
            text: ''
            font_size: '14sp'
            color: 0.2, 0.6, 0.8, 1
            size_hint_y: None
            height: '30dp'
            text_size: self.size
            halign: 'right'
            valign: 'top'
            bold: True
            padding: ['0dp', '0dp', '0dp', '0dp']
    
    BoxLayout:
        orientation: 'horizontal'
        
        # Slider Menu
        BoxLayout:
            id: slider_menu
            orientation: 'vertical'
            size_hint_x: None
            width: '0dp'
            canvas.before:
                Color:
                    rgba: 0.96, 0.96, 0.98, 0.98
                Rectangle:
                    pos: self.pos
                    size: self.size
            
            ScrollView:
                do_scroll_x: False
                do_scroll_y: True
                
                GridLayout:
                    cols: 1
                    size_hint_y: None
                    height: self.minimum_height
                    padding: '10dp'
                    spacing: '10dp'
                    
                    # Hoş geldin mesajı
                    BoxLayout:
                        orientation: 'vertical'
                        size_hint_y: None
                        height: '80dp'
                        padding: ['10dp', '10dp', '10dp', '20dp']
                        canvas.before:
                            Color:
                                rgba: 0.2, 0.6, 0.8, 0.1
                            RoundedRectangle:
                                pos: self.pos
                                size: self.size
                                radius: [8,]
                        
                        Label:
                            text: "Budget'a Hoş Geldin"
                            font_size: '16sp'
                            color: 0.2, 0.6, 0.8, 1
                            size_hint_y: None
                            height: '30dp'
                        
                        Label:
                            id: welcome_nickname
                            text: ''
                            font_size: '18sp'
                            bold: True
                            color: 0.2, 0.6, 0.8, 1
                            size_hint_y: None
                            height: '30dp'
                    
                    # Menü butonları
                    Button:
                        text: 'Kur Çevirici'
                        background_normal: ''
                        background_color: 0.2, 0.6, 0.8, 1
                        color: 1, 1, 1, 1
                        size_hint_y: None
                        height: '40dp'
                        on_release: root.show_currency_converter()
                    
                    Button:
                        text: 'Pariteler'
                        background_normal: ''
                        background_color: 0.2, 0.6, 0.8, 1
                        color: 1, 1, 1, 1
                        size_hint_y: None
                        height: '40dp'
                        on_release: root.show_parities()
                    
                    Button:
                        text: 'Finansal Tavsiyeler'
                        background_normal: ''
                        background_color: 0.2, 0.6, 0.8, 1
                        color: 1, 1, 1, 1
                        size_hint_y: None
                        height: '40dp'
                        on_release: root.show_financial_tips()
                    
                    Button:
                        text: 'Küçük Öneriler'
                        background_normal: ''
                        background_color: 0.2, 0.6, 0.8, 1
                        color: 1, 1, 1, 1
                        size_hint_y: None
                        height: '40dp'
                        on_release: root.show_saving_tips()
                    
                    Button:
                        text: 'Geri Bildirim'
                        background_normal: ''
                        background_color: 0.2, 0.6, 0.8, 1
                        color: 1, 1, 1, 1
                        size_hint_y: None
                        height: '40dp'
                        on_release: root.show_feedback()
                    
                    Button:
                        text: 'Şifre Değiştir'
                        background_normal: ''
                        background_color: 0.2, 0.6, 0.8, 1
                        color: 1, 1, 1, 1
                        size_hint_y: None
                        height: '40dp'
                        on_release: root.change_password()
                    
                    Button:
                        text: 'Verileri Dışa Aktar'
                        background_normal: ''
                        background_color: 0.2, 0.6, 0.8, 1
                        color: 1, 1, 1, 1
                        size_hint_y: None
                        height: '40dp'
                        on_release: root.show_export_popup()
                    
                    Button:
                        text: 'Hedefler'
                        background_normal: ''
                        background_color: 0.2, 0.6, 0.8, 1
                        color: 1, 1, 1, 1
                        size_hint_y: None
                        height: '40dp'
                        on_release: root.show_goals()
                    
                    Button:
                        text: 'Hakkında'
                        background_normal: ''
                        background_color: 0.2, 0.6, 0.8, 1
                        color: 1, 1, 1, 1
                        size_hint_y: None
                        height: '40dp'
                        on_release: root.show_about()
                    
                    Button:
                        text: 'Uygulamayı Kapat'
                        background_normal: ''
                        background_color: 0.8, 0.2, 0.2, 1
                        color: 1, 1, 1, 1
                        size_hint_y: None
                        height: '40dp'
                        on_release: root.show_exit_popup()
                    
                    # Alt boşluk
                    Widget:
                        size_hint_y: None
                        height: '20dp'
        
        # Ana içerik
        BoxLayout:
            orientation: 'vertical'
            padding: '30dp'
            spacing: '20dp'
            
            BoxLayout:
                orientation: 'horizontal'
                size_hint_y: 0.15
                
                Button:
                    id: menu_button
                    text: 'iii'
                    font_size: '18sp'
                    size_hint_x: None
                    width: '40dp'
                    background_normal: ''
                    background_color: 0.2, 0.6, 0.8, 1
                    color: 1, 1, 1, 1
                    on_release: root.toggle_menu()
                
                Label:
                    text: 'Dashboard'
                    font_size: '36sp'
                    bold: True
                    color: 0.2, 0.6, 0.8, 1
                    size_hint_x: 1
            
            BoxLayout:
                orientation: 'vertical'
                spacing: '15dp'
                size_hint_y: 0.7
                
                BoxLayout:
                    orientation: 'horizontal'
                    spacing: '10dp'
                    size_hint_y: None
                    height: '100dp'
                    
                    BoxLayout:
                        orientation: 'vertical'
                        spacing: '5dp'
                        canvas.before:
                            Color:
                                rgba: 0.2, 0.8, 0.2, 0.1
                            RoundedRectangle:
                                pos: self.pos
                                size: self.size
                                radius: [10,]
                        
                        Label:
                            text: 'Toplam Gelir'
                            font_size: '14sp'
                            color: 0.2, 0.8, 0.2, 1
                            size_hint_y: None
                            height: '30dp'
                            
                        Label:
                            id: total_income
                            text: '0 TL'
                            font_size: '24sp'
                            bold: True
                            color: 0.2, 0.8, 0.2, 1
                            size_hint_y: None
                            height: '40dp'
                    
                    BoxLayout:
                        orientation: 'vertical'
                        spacing: '5dp'
                        canvas.before:
                            Color:
                                rgba: 0.8, 0.2, 0.2, 0.1
                            RoundedRectangle:
                                pos: self.pos
                                size: self.size
                                radius: [10,]
                        
                        Label:
                            text: 'Toplam Gider'
                            font_size: '14sp'
                            color: 0.8, 0.2, 0.2, 1
                            size_hint_y: None
                            height: '30dp'
                            
                        Label:
                            id: total_expense
                            text: '0 TL'
                            font_size: '24sp'
                            bold: True
                            color: 0.8, 0.2, 0.2, 1
                            size_hint_y: None
                            height: '40dp'
                    
                    BoxLayout:
                        orientation: 'vertical'
                        spacing: '5dp'
                        canvas.before:
                            Color:
                                rgba: 0.2, 0.6, 0.8, 0.1
                            RoundedRectangle:
                                pos: self.pos
                                size: self.size
                                radius: [10,]
                        
                        Label:
                            text: 'Kalan'
                            font_size: '14sp'
                            color: 0.2, 0.6, 0.8, 1
                            size_hint_y: None
                            height: '30dp'
                            
                        Label:
                            id: remaining
                            text: '0 TL'
                            font_size: '24sp'
                            bold: True
                            color: 0.2, 0.6, 0.8, 1
                            size_hint_y: None
                            height: '40dp'
                
                BoxLayout:
                    orientation: 'vertical'
                    spacing: '15dp'
                    size_hint_y: None
                    height: '200dp'
                    canvas.before:
                        Color:
                            rgba: 1, 1, 1, 1
                        RoundedRectangle:
                            pos: self.pos
                            size: self.size
                            radius: [10,]
                    
                    Label:
                        text: 'Yeni İşlem'
                        font_size: '18sp'
                        bold: True
                        color: 0.2, 0.2, 0.2, 1
                        size_hint_y: None
                        height: '30dp'
                    
                    BoxLayout:
                        orientation: 'horizontal'
                        spacing: '10dp'
                        size_hint_y: None
                        height: '45dp'
                        
                        Spinner:
                            id: islem_tipi
                            text: 'Gelir'
                            values: ['Gelir', 'Gider']
                            font_size: '16sp'
                            background_normal: ''
                            background_color: 1, 1, 1, 1
                            color: 0.2, 0.2, 0.2, 1
                            canvas.before:
                                Color:
                                    rgba: 0.9, 0.9, 0.9, 1
                                RoundedRectangle:
                                    pos: self.pos
                                    size: self.size
                                    radius: [8,]
                            on_text: root.on_transaction_type_selected(self, self.text)
                        
                        Spinner:
                            id: kategori
                            text: 'Seçiniz'
                            values: ['Seçiniz']
                            font_size: '16sp'
                            background_normal: ''
                            background_color: 1, 1, 1, 1
                            color: 0.2, 0.2, 0.2, 1
                            canvas.before:
                                Color:
                                    rgba: 0.9, 0.9, 0.9, 1
                                RoundedRectangle:
                                    pos: self.pos
                                    size: self.size
                                    radius: [8,]
                        
                        BoxLayout:
                            orientation: 'horizontal'
                            size_hint_x: 0.4
                            spacing: '5dp'
                            canvas.before:
                                Color:
                                    rgba: 0.9, 0.9, 0.9, 1
                                RoundedRectangle:
                                    pos: self.pos
                                    size: self.size
                                    radius: [8,]
                            
                            TextInput:
                                id: miktar
                                multiline: False
                                input_filter: 'float'
                                font_size: '16sp'
                                hint_text: '0.00'
                                padding: [15, 10]
                                background_normal: ''
                                background_active: ''
                                background_color: 1, 1, 1, 0
                                foreground_color: 0.2, 0.2, 0.2, 1
                                cursor_color: 0.2, 0.6, 0.8, 1
                                disabled: True
                                size_hint_x: 0.7
                            
                            Label:
                                text: 'TL'
                                font_size: '16sp'
                                color: 0.2, 0.2, 0.2, 1
                                size_hint_x: 0.3
                                halign: 'left'
                                valign: 'middle'
                                text_size: self.size
                        
                        Button:
                            text: 'Ekle'
                            font_size: '16sp'
                            bold: True
                            background_normal: ''
                            background_color: 0.2, 0.6, 0.8, 1
                            color: 1, 1, 1, 1
                            size_hint_x: 0.2
                            canvas.before:
                                Color:
                                    rgba: 0.2, 0.6, 0.8, 1
                                RoundedRectangle:
                                    pos: self.pos
                                    size: self.size
                                    radius: [8,]
                            on_release: root.add_transaction()
                
                BoxLayout:
                    orientation: 'vertical'
                    spacing: '15dp'
                    size_hint_y: None
                    height: '200dp'
                    canvas.before:
                        Color:
                            rgba: 1, 1, 1, 1
                        RoundedRectangle:
                            pos: self.pos
                            size: self.size
                            radius: [10,]
                    
                    Label:
                        text: 'Son İşlemler'
                        font_size: '18sp'
                        bold: True
                        color: 0.2, 0.2, 0.2, 1
                        size_hint_y: None
                        height: '30dp'
                    
                    GridLayout:
                        id: transactions_grid
                        cols: 4
                        spacing: '10dp'
                        size_hint_y: None
                        height: self.minimum_height
                        padding: '10dp'
                        
            Button:
                text: 'Tercihler'
                font_size: '16sp'
                bold: True
                background_normal: ''
                background_color: 0.9, 0.9, 0.9, 1
                color: 0.2, 0.2, 0.2, 1
                size_hint_y: 0.15
                canvas.before:
                    Color:
                        rgba: 0.9, 0.9, 0.9, 1
                    RoundedRectangle:
                        pos: self.pos
                        size: self.size
                        radius: [10,]
                on_release: root.go_to_preferences()
''')

class ExportPopup(Popup):
    def __init__(self, **kwargs):
        super(ExportPopup, self).__init__(**kwargs)
        self.title = "Veri Dışa Aktarma"
        self.size_hint = (0.8, 0.5)
        self.auto_dismiss = False
        
        # Ana layout
        layout = BoxLayout(orientation='vertical', padding=10, spacing=10)
        
        # Bilgilendirme metni
        info_text = "Verileriniz 'saved' klasörüne kaydettiğiniz formatta kaydedilecektir."
        info_label = Label(
            text=info_text,
            size_hint_y=0.4,
            text_size=(self.width * 0.9, None),
            halign='left',
            valign='middle',
            color=(1, 1, 1, 1),  # Beyaz renk
            size_hint_x=1
        )
        info_label.bind(size=info_label.setter('text_size'))
        layout.add_widget(info_label)
        
        # Butonlar için layout
        button_layout = BoxLayout(orientation='vertical', spacing=10, size_hint_y=0.6)
        
        # CSV butonu
        btn_csv = Button(
            text="CSV Olarak Kaydet",
            size_hint_y=0.4,
            background_color=(0.2, 0.6, 0.2, 1),
            font_size='16sp',
            color=(1, 1, 1, 1)  # Beyaz renk
        )
        btn_csv.bind(on_release=self.export_csv)
        button_layout.add_widget(btn_csv)
        
        # TXT butonu
        btn_txt = Button(
            text="TXT Olarak Kaydet",
            size_hint_y=0.4,
            background_color=(0.2, 0.6, 0.2, 1),
            font_size='16sp',
            color=(1, 1, 1, 1)  # Beyaz renk
        )
        btn_txt.bind(on_release=self.export_txt)
        button_layout.add_widget(btn_txt)
        
        # Kapat butonu
        btn_close = Button(
            text="Kapat",
            size_hint_y=0.2,
            background_color=(0.6, 0.2, 0.2, 1),
            font_size='16sp',
            color=(1, 1, 1, 1)  # Beyaz renk
        )
        btn_close.bind(on_release=self.dismiss)
        button_layout.add_widget(btn_close)
        
        layout.add_widget(button_layout)
        self.content = layout
        
        # DataExporter örneği
        self.exporter = DataExporter()
    
    def export_csv(self, instance):
        success, message = self.exporter.export_to_csv()
        self.show_result(success, message)
    
    def export_txt(self, instance):
        success, message = self.exporter.export_to_txt()
        self.show_result(success, message)
    
    def show_result(self, success, message):
        # Sonuç popup'ı
        content = BoxLayout(orientation='vertical', padding=10, spacing=10)
        
        # Mesaj rengi
        color = (0.2, 0.6, 0.2, 1) if success else (0.6, 0.2, 0.2, 1)
        
        # Mesaj label'ı
        label = Label(
            text=message,
            color=(1, 1, 1, 1),  # Beyaz renk
            size_hint_y=0.7,
            text_size=(self.width * 0.9, None),
            halign='center',
            valign='middle',
            font_size='16sp'
        )
        content.add_widget(label)
        
        # Kapat butonu
        btn = Button(
            text="Tamam",
            size_hint_y=0.3,
            background_color=color,
            font_size='16sp',
            color=(1, 1, 1, 1)  # Beyaz renk
        )
        content.add_widget(btn)
        
        # Popup oluştur
        popup = Popup(
            title="İşlem Sonucu",
            content=content,
            size_hint=(0.8, 0.4),
            auto_dismiss=False
        )
        
        btn.bind(on_release=popup.dismiss)
        popup.open()

class SavingTipsPopup(Popup):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.title = 'Küçük Öneriler'
        self.size_hint = (0.8, 0.5)  # Boyut küçültüldü
        self.auto_dismiss = True
        
        # Motivasyon sözleri listesi
        self.tips = [
            "Her gün bir fincan kahve yerine evde yapılan kahve, yılda binlerce TL tasarruf sağlar!",
            "Küçük tasarruflar büyük birikimlere dönüşür. Bugün başlayın!",
            "Alışverişe çıkmadan önce liste yapmak, gereksiz harcamaları önler.",
            "Aylık bütçenizin %20'sini biriktirmeyi hedefleyin.",
            "Her ay maaşınızın bir kısmını otomatik olarak birikim hesabına aktarın.",
            "Gereksiz abonelikleri iptal ederek aylık tasarruf edebilirsiniz.",
            "İkinci el eşyalar bazen yeni ürünlerden daha kaliteli olabilir.",
            "Toplu alışveriş yaparak indirimlerden faydalanın.",
            "Enerji tasarruflu ürünler kullanarak faturalarınızı düşürün.",
            "Kendi yemeğinizi hazırlayarak hem sağlıklı beslenin hem de tasarruf edin.",
            "Her ay bir hedef belirleyin ve ona ulaşmak için çalışın.",
            "Tasarruf etmek, geleceğinize yatırım yapmaktır.",
            "Küçük değişiklikler büyük farklar yaratır.",
            "Birikim yapmak, finansal özgürlüğün anahtarıdır.",
            "Alışverişlerinizde indirim kuponlarını kullanmayı unutmayın.",
            "Düzenli bir bütçe tutmak, finansal başarının temelidir.",
            "Tasarruf etmek, harcamaktan daha tatmin edicidir.",
            "Geleceğiniz için bugünden birikim yapmaya başlayın.",
            "Her başarılı birikim, küçük adımlarla başlar."
        ]
        
        # Ana layout
        layout = BoxLayout(orientation='vertical', padding=30, spacing=20)  # Padding ve spacing azaltıldı
        
        # Rastgele bir öneri seç
        import random
        tip = random.choice(self.tips)
        
        # Öneri metni için container
        tip_container = BoxLayout(
            orientation='vertical',
            size_hint_y=0.7,
            padding=[15, 15, 15, 15]  # İç padding azaltıldı
        )
        
        # Öneri metni
        tip_label = Label(
            text=tip,
            font_size='20sp',  # Font boyutu küçültüldü
            color=(1, 1, 1, 1),
            text_size=(Window.width * 0.7, None),  # Genişlik azaltıldı
            halign='center',
            valign='middle',
            size_hint_y=None,
            height=120  # Yükseklik azaltıldı
        )
        tip_label.bind(size=tip_label.setter('text_size'))
        tip_container.add_widget(tip_label)
        layout.add_widget(tip_container)
        
        # Kapat butonu
        close_button = Button(
            text='Kapat',
            size_hint_y=0.3,
            background_color=(0.2, 0.6, 0.8, 1),
            color=(1, 1, 1, 1),
            font_size='18sp',  # Font boyutu küçültüldü
            on_press=self.dismiss
        )
        layout.add_widget(close_button)
        
        self.content = layout

class ExitPopup(Popup):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.title = "Çıkış Onayı"
        self.size_hint = (0.8, 0.4)
        self.auto_dismiss = False
        
        # Ana layout
        layout = BoxLayout(orientation='vertical', padding=20, spacing=20)
        
        # Mesaj - rengi beyaz yapıldı
        message = Label(
            text="Uygulamadan çıkmak istediğinizden emin misiniz?",
            font_size='18sp',
            color=(1, 1, 1, 1),  # Beyaz renk
            size_hint_y=0.6
        )
        layout.add_widget(message)
        
        # Butonlar için container
        button_layout = BoxLayout(
            orientation='horizontal',
            spacing=10,
            size_hint_y=0.4
        )
        
        # Evet butonu
        yes_button = Button(
            text='Evet',
            background_color=(0.2, 0.6, 0.8, 1),
            color=(1, 1, 1, 1),
            font_size='16sp',
            bold=True
        )
        yes_button.bind(on_press=self.confirm_exit)
        button_layout.add_widget(yes_button)
        
        # Hayır butonu
        no_button = Button(
            text='Hayır',
            background_color=(0.7, 0.7, 0.7, 1),
            color=(1, 1, 1, 1),
            font_size='16sp',
            bold=True
        )
        no_button.bind(on_press=self.dismiss)
        button_layout.add_widget(no_button)
        
        layout.add_widget(button_layout)
        self.content = layout
        
        # Popup arka plan rengini ayarla
        self.background = ''  # Varsayılan arka planı kaldır
        self.background_color = (0.2, 0.2, 0.2, 1)  # Koyu gri arka plan
    
    def confirm_exit(self, instance):
        """Uygulamadan çıkışı onayla ve verileri kaydet"""
        try:
            # Mevcut kullanıcı bilgilerini al
            current_user = MDApp.get_running_app().current_user
            if current_user:
                # Son işlemleri kaydet
                self.save_current_state(current_user)
            
            # Önce popup'ı kapat
            self.dismiss()
            
            # Güvenli çıkış için Clock kullan
            from kivy.clock import Clock
            Clock.schedule_once(self._safe_exit, 0.1)
            
        except Exception as e:
            print(f"Çıkış sırasında hata oluştu: {str(e)}")
            self.dismiss()
    
    def _safe_exit(self, dt):
        """Güvenli çıkış işlemi"""
        try:
            # Uygulamayı al
            app = MDApp.get_running_app()
            if app:
                # Ana pencereyi kapat
                if hasattr(app, 'root_window'):
                    app.root_window.close()
                
                # Uygulamayı durdur
                app.stop()
                
                # Python'u sonlandır
                import os
                os._exit(0)  # sys.exit yerine os._exit kullan
                
        except Exception as e:
            print(f"Güvenli çıkış sırasında hata: {str(e)}")
            # Son çare olarak os._exit kullan
            import os
            os._exit(1)
    
    def save_current_state(self, username):
        """Mevcut durumu kaydet"""
        try:
            # Preferences dosyasını güncelle
            preferences_file = os.path.join('veriler_csv', f"{username}_preferences.csv")
            if os.path.exists(preferences_file):
                try:
                    # Dosyayı okuma modunda aç ve içeriği al
                    with open(preferences_file, 'r', encoding='utf-8-sig') as f:
                        reader = csv.DictReader(f)
                        rows = list(reader)
                    
                    # Dosyayı yazma modunda aç ve güncelle
                    with open(preferences_file, 'w', newline='', encoding='utf-8-sig') as f:
                        if rows:  # Eğer satır varsa
                            writer = csv.DictWriter(f, fieldnames=rows[0].keys())
                            writer.writeheader()
                            writer.writerows(rows)
                except PermissionError:
                    print("Dosya başka bir işlem tarafından kullanılıyor. Lütfen tekrar deneyin.")
                    return
                except Exception as e:
                    print(f"Dosya işleme hatası: {str(e)}")
                    return
            
            # Son giriş bilgisini güncelle
            try:
                with open('current_acc.txt', 'w', encoding='utf-8') as f:
                    f.write(f"Username:{username}\n")
                    f.write(f"LastLogin:{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            except PermissionError:
                print("Son giriş bilgisi dosyası başka bir işlem tarafından kullanılıyor.")
                return
                
        except Exception as e:
            print(f"Durum kaydedilirken hata oluştu: {str(e)}")
            return

class AboutPopup(Popup):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.title = "Hakkında"
        self.size_hint = (0.8, 0.7)
        self.auto_dismiss = True
        
        # Ana layout
        layout = BoxLayout(orientation='vertical', padding=20, spacing=20)
        
        # Logo veya başlık
        title_label = Label(
            text="Budget 2025",
            font_size='28sp',
            bold=True,
            color=(1, 1, 1, 1),
            size_hint_y=None,
            height='60dp'
        )
        layout.add_widget(title_label)
        
        # Versiyon bilgisi
        version_label = Label(
            text="Versiyon 1.0",
            font_size='18sp',
            color=(0.8, 0.8, 0.8, 1),
            size_hint_y=None,
            height='30dp'
        )
        layout.add_widget(version_label)
        
        # Açıklama metni - telif hakkı bilgisi eklendi
        description = (
            "Budget 2025, kişisel finans yönetiminizi kolaylaştırmak için "
            "tasarlanmış modern bir bütçe takip uygulamasıdır.\n\n"
            "Özellikler:\n"
            "• Gelir ve gider takibi\n"
            "• Kategori bazlı harcama analizi\n"
            "• Finansal hedef belirleme\n"
            "• Döviz kuru takibi\n"
            "• Veri dışa aktarma\n"
            "• Detaylı raporlama\n\n"
            "Geliştirici: Ömer Sabri Kılıçsal\n"
            "İletişim: omrklc3321@gmail.com\n\n"
            "© 2025 Budget\n"
            "Tüm Hakları Saklıdır"
        )
        
        desc_label = Label(
            text=description,
            font_size='16sp',
            color=(1, 1, 1, 1),
            text_size=(self.width * 0.9, None),
            halign='left',
            valign='top',
            size_hint_y=None,
            height='350dp'
        )
        desc_label.bind(size=desc_label.setter('text_size'))
        layout.add_widget(desc_label)
        
        # Kapat butonu
        close_button = Button(
            text='Kapat',
            size_hint_y=None,
            height='40dp',
            background_color=(0.2, 0.6, 0.8, 1),
            color=(1, 1, 1, 1),
            font_size='16sp'
        )
        close_button.bind(on_press=self.dismiss)
        layout.add_widget(close_button)
        
        self.content = layout
        self.background = ''
        self.background_color = (0.2, 0.2, 0.2, 1)

class DashboardScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.veriler_csv_dir = 'veriler_csv'
        self.preferences_dir = 'preferences'
        self.menu_open = False
        self.income_categories = []
        self.expense_categories = []
        # İşlem tipi spinner'ına event binding ekle
        Clock.schedule_once(lambda dt: self.ids.islem_tipi.bind(text=self.on_transaction_type_selected))
        # Son işlemleri yükle
        Clock.schedule_once(self.load_recent_transactions)
    
    def on_enter(self):
        """Ekran her açıldığında çalışır"""
        # Hoş geldin mesajını göster
        Clock.schedule_once(self.show_welcome_message)
        # Kullanıcı adını slider menüsüne ekle
        Clock.schedule_once(self.update_welcome_nickname)
        # Tam adı sağ üste ekle
        Clock.schedule_once(self.update_full_name)
        # Toplam tutarları güncelle
        Clock.schedule_once(self.update_total_amounts)
        # Kategorileri yükle
        Clock.schedule_once(self.load_categories)
        # Son işlemleri yükle
        Clock.schedule_once(self.load_recent_transactions)
    
    def toggle_menu(self):
        slider_menu = self.ids.slider_menu
        if self.menu_open:
            # Menüyü kapat
            slider_menu.width = 0
            self.menu_open = False
        else:
            # Menüyü aç
            slider_menu.width = 200
            self.menu_open = True
    
    def show_currency_converter(self):
        show_currency_converter(self.manager)
        self.toggle_menu()
    
    def show_parities(self):
        show_parite_window(self.manager)
        self.toggle_menu()
    
    def show_financial_tips(self):
        import random
        tips = [
            "Altın son 5 yılda yükselme eğiliminde, uzun vadeli yatırımcılar için portföyün %10-15'ini altına ayırmak mantıklı olabilir.",
            "Döviz kurlarındaki dalgalanmalar, düzenli döviz alımı yapanlar için fırsat yaratabilir.",
            "Borsa İstanbul'da işlem gören şirketlerin %40'ı son çeyrekte kârlarını artırdı.",
            "Konut fiyatları son 3 yılda ortalama %120 artış gösterdi, yatırım için alternatif değerlendirilebilir.",
            "Kripto para piyasası yüksek volatilite gösteriyor, yatırım yaparken risk yönetimi önemli.",
            "Merkez Bankası'nın politika faizi kararları, mevduat ve kredi faizlerini doğrudan etkiliyor.",
            "Enflasyon hedeflemesi politikası, uzun vadeli yatırım stratejilerini şekillendiriyor.",
            "Türkiye'de bireysel emeklilik sistemi katılımcı sayısı son 2 yılda %25 arttı.",
            "Dijital bankacılık kullanımı %60 artış gösterdi, bu da tasarruf ve yatırım alışkanlıklarını değiştiriyor.",
            "Yerli üretim otomobil yatırımı, otomotiv sektöründe yeni fırsatlar yaratabilir.",
            "Enerji fiyatlarındaki artış, yenilenebilir enerji yatırımlarını cazip hale getiriyor.",
            "E-ticaret hacmi son 3 yılda 3 kat arttı, bu da yeni yatırım alanları açıyor.",
            "Türkiye'nin genç nüfusu, teknoloji yatırımları için potansiyel bir pazar oluşturuyor.",
            "Merkez Bankası'nın rezerv politikası, döviz kurlarını etkileyebilir.",
            "Yapay zeka ve blockchain teknolojileri, finans sektöründe yeni iş modelleri yaratıyor.",
            "Sürdürülebilir yatırım fonları, çevresel ve sosyal sorumluluk projelerine yöneliyor.",
            "Türkiye'nin turizm gelirleri, ekonomik büyümeye katkı sağlıyor.",
            "Dijital para birimleri, geleneksel finans sistemine alternatif olarak gelişiyor.",
            "Yerli üretim teşvikleri, sanayi yatırımlarını artırıyor.",
            "Fintech şirketleri, geleneksel bankacılık hizmetlerini dönüştürüyor."
        ]
        tip = random.choice(tips)
        
        # Popup içeriği
        content = BoxLayout(orientation='vertical', padding=25, spacing=15)  # Padding ve spacing azaltıldı
        
        # Başlık
        title_label = Label(
            text='Finansal Tavsiye',
            font_size='22sp',  # Font boyutu küçültüldü
            bold=True,
            color=(1, 1, 1, 1),
            size_hint_y=None,
            height=40  # Yükseklik azaltıldı
        )
        content.add_widget(title_label)
        
        # Tavsiye metni
        tip_label = Label(
            text=tip,
            font_size='18sp',  # Font boyutu küçültüldü
            color=(1, 1, 1, 1),
            text_size=(Window.width * 0.7, None),
            halign='center',
            valign='middle',
            size_hint_y=None,
            height=80  # Yükseklik azaltıldı
        )
        tip_label.bind(size=tip_label.setter('text_size'))
        content.add_widget(tip_label)
        
        # Kapat butonu
        close_button = Button(
            text='Kapat',
            size_hint_y=None,
            height=40,  # Yükseklik azaltıldı
            background_color=(0.2, 0.6, 0.8, 1),
            color=(1, 1, 1, 1),
            font_size='16sp'  # Font boyutu küçültüldü
        )
        content.add_widget(close_button)
        
        # Popup oluştur
        popup = Popup(
            title='',
            content=content,
            size_hint=(0.75, 0.4),  # Boyut küçültüldü
            auto_dismiss=True
        )
        
        # Buton işlevi
        close_button.bind(on_press=popup.dismiss)
        
        # Popup'ı göster
        popup.open()
        self.toggle_menu()
    
    def show_feedback(self):
        """Geri bildirim penceresini göster"""
        show_feedback_window(self.manager)
        self.toggle_menu()  # Menüyü kapat
    
    def change_password(self):
        self.manager.transition = SlideTransition(direction='left')
        self.manager.current = 'password_change'
        self.toggle_menu()
    
    def show_goals(self):
        """Hedefler ekranına geç"""
        self.manager.transition = SlideTransition(direction='left')
        self.manager.current = 'goals'
        self.toggle_menu()
    
    def show_welcome_message(self, dt):
        current_user = MDApp.get_running_app().current_user
        if current_user:
            popup = CustomPopup()
            popup.show_success(f"Hoş Geldiniz, {current_user}!\nDashboard'a başarıyla giriş yaptınız.")
        
    def show_error(self, message):
        popup = CustomPopup()
        popup.show_error(message)
        
    def show_success(self, message):
        popup = CustomPopup()
        popup.show_success(message)
    
    def show_export_popup(self, instance=None):
        """Veri dışa aktarma popup'ını göster"""
        popup = ExportPopup()
        popup.open()
        if instance:  # Eğer buton tıklamasından geldiyse menüyü kapat
            self.toggle_menu()
    
    def show_saving_tips(self):
        """Küçük öneriler popup'ını göster"""
        popup = SavingTipsPopup()
        popup.open()
        self.toggle_menu()  # Menüyü kapat
    
    def update_welcome_nickname(self, dt):
        """Slider menüsündeki kullanıcı adını current_acc.txt'den güncelle"""
        try:
            with open('current_acc.txt', 'r', encoding='utf-8') as file:
                for line in file:
                    if line.startswith('Username:'):
                        username = line.split('Username:')[1].strip()
                        self.ids.welcome_nickname.text = username
                        break
        except Exception as e:
            print(f"Kullanıcı adı okuma hatası: {str(e)}")
            self.ids.welcome_nickname.text = "Misafir"
    
    def update_full_name(self, dt):
        """Sağ üst köşedeki tam adı current_acc.txt'den güncelle"""
        try:
            with open('current_acc.txt', 'r', encoding='utf-8') as file:
                for line in file:
                    if line.startswith('FullName:'):
                        fullname = line.split('FullName:')[1].strip()
                        self.ids.full_name_display.text = fullname
                        break
        except Exception as e:
            print(f"Tam ad okuma hatası: {str(e)}")
            self.ids.full_name_display.text = "Misafir Kullanıcı"
    
    def update_total_amounts(self, dt):
        try:
            # Önce current_acc.txt'den kullanıcı adını al
            username = None
            with open('current_acc.txt', 'r', encoding='utf-8') as file:
                for line in file:
                    if line.startswith('Username:'):
                        username = line.split('Username:')[1].strip()
                        break
            
            if not username:
                raise Exception("Kullanıcı adı bulunamadı")
            
            # Preferences CSV dosya yolunu oluştur
            csv_file = os.path.join(self.veriler_csv_dir, f"{username}_preferences.csv")
            
            if not os.path.exists(csv_file):
                self.ids.total_income.text = "0 TL"
                self.ids.total_expense.text = "0 TL"
                self.ids.remaining.text = "0 TL"
                return
            
            # CSV dosyasını utf-8-sig encoding ile oku
            with open(csv_file, 'r', encoding='utf-8-sig') as file:
                reader = csv.DictReader(file)
                # İlk satırı al (tüm satırlarda aynı toplam değerler var)
                for row in reader:
                    try:
                        # Toplam değerleri al
                        total_income = float(row['Toplam Gelir'].replace(',', '.'))
                        total_expense = float(row['Toplam Gider'].replace(',', '.'))
                        remaining = float(row['Arta Kalan'].replace(',', '.'))
                        
                        # Tutarları formatla ve göster
                        self.ids.total_income.text = f"{total_income:,.2f} TL"
                        self.ids.total_expense.text = f"{total_expense:,.2f} TL"
                        self.ids.remaining.text = f"{remaining:,.2f} TL"
                        break  # İlk satırdan sonra döngüden çık
                    except (ValueError, KeyError) as e:
                        print(f"Satır okuma hatası: {str(e)}")
                        continue
        
        except Exception as e:
            print(f"Toplam tutarları güncelleme hatası: {str(e)}")
            self.ids.total_income.text = "0 TL"
            self.ids.total_expense.text = "0 TL"
            self.ids.remaining.text = "0 TL"
    
    def load_categories(self, dt):
        """Preferences dosyasından kategorileri yükle"""
        try:
            # Önce current_acc.txt'den kullanıcı adını al
            username = None
            with open('current_acc.txt', 'r', encoding='utf-8') as file:
                for line in file:
                    if line.startswith('Username:'):
                        username = line.split('Username:')[1].strip()
                        break
            
            if not username:
                raise Exception("Kullanıcı adı bulunamadı")
            
            # Preferences CSV dosya yolunu oluştur
            csv_file = os.path.join(self.veriler_csv_dir, f"{username}_preferences.csv")
            
            if not os.path.exists(csv_file):
                return
            
            # Kategori listelerini temizle
            self.income_categories = []
            self.expense_categories = []
            
            # CSV dosyasını oku
            with open(csv_file, 'r', encoding='utf-8-sig') as file:
                reader = csv.DictReader(file)
                for row in reader:
                    category = row['Kategori']
                    category_type = row['Tür']
                    
                    if category_type == 'Gelir':
                        if category not in self.income_categories:
                            self.income_categories.append(category)
                    elif category_type == 'Gider':
                        if category not in self.expense_categories:
                            self.expense_categories.append(category)
            
            # İlk kategori listesini göster
            self.update_categories(None, self.ids.islem_tipi.text)
            
        except Exception as e:
            print(f"Kategori yükleme hatası: {str(e)}")
    
    def on_transaction_type_selected(self, instance, value):
        """İşlem tipi seçildiğinde miktar girişini aktif/pasif yap ve kategorileri güncelle"""
        try:
            # Önce kategorileri güncelle
            self.update_categories(instance, value)
            
            if value in ['Gelir', 'Gider']:
                # İşlem tipi seçildiğinde miktar girişini aktif et
                self.ids.miktar.disabled = False
                self.ids.miktar.background_color = (1, 1, 1, 1)
                self.ids.miktar.foreground_color = (0.2, 0.2, 0.2, 1)
            else:
                # İşlem tipi seçimi sıfırlandığında miktar girişini devre dışı bırak
                self.ids.miktar.text = ''
                self.ids.miktar.disabled = True
                self.ids.miktar.background_color = (0.9, 0.9, 0.9, 0.5)
                self.ids.miktar.foreground_color = (0.2, 0.2, 0.2, 0.5)
        except Exception as e:
            print(f"İşlem tipi seçim hatası: {str(e)}")
    
    def update_categories(self, instance, value):
        """İşlem tipine göre kategorileri güncelle"""
        try:
            # Kategori listesini temizle
            if value == 'Gelir':
                self.ids.kategori.values = ['Seçiniz'] + self.income_categories
            elif value == 'Gider':
                self.ids.kategori.values = ['Seçiniz'] + self.expense_categories
            else:
                self.ids.kategori.values = ['Seçiniz']
            
            # Kategori seçimini sıfırla
            self.ids.kategori.text = 'Seçiniz'
            
        except Exception as e:
            print(f"Kategori güncelleme hatası: {str(e)}")
    
    def load_recent_transactions(self, dt=None):
        """Son işlemleri yükle ve grid'e ekle"""
        try:
            current_user = MDApp.get_running_app().current_user
            if not current_user:
                return

            transactions_file = os.path.join(self.veriler_csv_dir, f"{current_user}_transactions.csv")
            if not os.path.exists(transactions_file):
                return

            # Grid'i temizle
            self.ids.transactions_grid.clear_widgets()

            # Başlık satırını ekle
            headers = ['Tarih', 'İşlem', 'Kategori', 'Miktar']
            for header in headers:
                label = Label(
                    text=header,
                    font_size='14sp',
                    bold=True,
                    color=(0.2, 0.2, 0.2, 1),
                    size_hint_y=None,
                    height='30dp'
                )
                self.ids.transactions_grid.add_widget(label)

            # Son 5 işlemi oku ve göster
            with open(transactions_file, 'r', encoding='utf-8-sig') as f:
                reader = csv.DictReader(f)
                transactions = list(reader)
                # Son 5 işlemi al
                recent_transactions = transactions[-5:][::-1]  # En son işlem en üstte olacak

                for transaction in recent_transactions:
                    # Tarih
                    date_label = Label(
                        text=transaction['Tarih'].split()[0],  # Sadece tarih kısmını göster
                        font_size='14sp',
                        color=(0.2, 0.2, 0.2, 1),
                        size_hint_y=None,
                        height='30dp'
                    )
                    self.ids.transactions_grid.add_widget(date_label)

                    # İşlem tipi
                    islem_tipi = transaction['İşlem Tipi']
                    islem_color = (0.2, 0.8, 0.2, 1) if islem_tipi == 'Gelir' else (0.8, 0.2, 0.2, 1)
                    islem_label = Label(
                        text=islem_tipi,
                        font_size='14sp',
                        color=islem_color,
                        size_hint_y=None,
                        height='30dp'
                    )
                    self.ids.transactions_grid.add_widget(islem_label)

                    # Kategori
                    kategori_label = Label(
                        text=transaction['Kategori'],
                        font_size='14sp',
                        color=(0.2, 0.2, 0.2, 1),
                        size_hint_y=None,
                        height='30dp'
                    )
                    self.ids.transactions_grid.add_widget(kategori_label)

                    # Miktar
                    miktar = float(transaction['Miktar'].replace(',', '.'))
                    miktar_label = Label(
                        text=f"{miktar:,.2f} TL",
                        font_size='14sp',
                        color=islem_color,
                        size_hint_y=None,
                        height='30dp'
                    )
                    self.ids.transactions_grid.add_widget(miktar_label)

        except Exception as e:
            print(f"Son işlemler yüklenirken hata oluştu: {str(e)}")
    
    def add_transaction(self):
        """Yeni işlem ekle"""
        try:
            current_user = MDApp.get_running_app().current_user
            if not current_user:
                self.show_error("Kullanıcı bilgisi bulunamadı!")
                return

            # İşlem tipi kontrolü
            islem_tipi = self.ids.islem_tipi.text
            if islem_tipi not in ['Gelir', 'Gider']:
                self.show_error("Lütfen işlem tipini seçiniz!")
                return

            # Miktar kontrolü
            try:
                miktar = float(self.ids.miktar.text or 0)
                if miktar <= 0:
                    self.show_error("Lütfen geçerli bir miktar giriniz!")
                    return
            except ValueError:
                self.show_error("Lütfen geçerli bir miktar giriniz!")
                return

            # Kategori kontrolü
            kategori = self.ids.kategori.text
            if kategori == 'Seçiniz':
                self.show_error("Lütfen bir kategori seçiniz!")
                return

            # CSV dosya yolları
            preferences_file = os.path.join(self.veriler_csv_dir, f"{current_user}_preferences.csv")
            transactions_file = os.path.join(self.veriler_csv_dir, f"{current_user}_transactions.csv")
            toplam_tutarlar_file = os.path.join('toplam_tutarlar', f"{current_user}_toplam_tutarlar.csv")

            # Mevcut toplam tutarları oku
            current_total_income = 0
            current_total_expense = 0
            current_remaining = 0

            if os.path.exists(preferences_file):
                with open(preferences_file, 'r', encoding='utf-8-sig') as f:
                    reader = csv.DictReader(f)
                    for row in reader:
                        try:
                            current_total_income = float(row['Toplam Gelir'].replace(',', '.'))
                            current_total_expense = float(row['Toplam Gider'].replace(',', '.'))
                            current_remaining = float(row['Arta Kalan'].replace(',', '.'))
                            break
                        except (ValueError, KeyError):
                            continue

            # Yeni toplam tutarları hesapla
            if islem_tipi == 'Gelir':
                new_total_income = current_total_income + miktar
                new_total_expense = current_total_expense
            else:  # Gider
                new_total_income = current_total_income
                new_total_expense = current_total_expense + miktar

            new_remaining = new_total_income - new_total_expense

            # İşlemleri CSV'ye kaydet
            transaction_data = {
                'Tarih': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                'İşlem Tipi': islem_tipi,
                'Kategori': kategori,
                'Miktar': f"{miktar:.2f}",
                'Toplam Gelir': f"{new_total_income:.2f}",
                'Toplam Gider': f"{new_total_expense:.2f}",
                'Arta Kalan': f"{new_remaining:.2f}"
            }

            # Transactions CSV'sini güncelle
            file_exists = os.path.exists(transactions_file)
            with open(transactions_file, 'a', newline='', encoding='utf-8-sig') as f:
                writer = csv.DictWriter(f, fieldnames=transaction_data.keys())
                if not file_exists:
                    writer.writeheader()
                writer.writerow(transaction_data)

            # Preferences CSV'sini güncelle
            preferences_data = []
            if os.path.exists(preferences_file):
                with open(preferences_file, 'r', encoding='utf-8-sig') as f:
                    reader = csv.DictReader(f)
                    for row in reader:
                        if row['Kategori'] == kategori and row['Tür'] == islem_tipi:
                            # Seçilen kategoriyi güncelle
                            row['Miktar'] = f"{float(row['Miktar'].replace(',', '.')) + miktar:.2f}"
                        row['Toplam Gelir'] = f"{new_total_income:.2f}"
                        row['Toplam Gider'] = f"{new_total_expense:.2f}"
                        row['Arta Kalan'] = f"{new_remaining:.2f}"
                        preferences_data.append(row)

            with open(preferences_file, 'w', newline='', encoding='utf-8-sig') as f:
                writer = csv.DictWriter(f, fieldnames=['Kategori', 'Tür', 'Miktar', 'Toplam Gelir', 'Toplam Gider', 'Arta Kalan'])
                writer.writeheader()
                writer.writerows(preferences_data)

            # Toplam tutarları CSV'sini güncelle
            toplam_tutarlar_data = {
                'Kullanıcı': current_user,
                'Toplam Gelir': f"{new_total_income:.2f}",
                'Toplam Gider': f"{new_total_expense:.2f}",
                'Arta Kalan': f"{new_remaining:.2f}",
                'Tarih': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            }

            with open(toplam_tutarlar_file, 'w', newline='', encoding='utf-8-sig') as f:
                writer = csv.DictWriter(f, fieldnames=toplam_tutarlar_data.keys())
                writer.writeheader()
                writer.writerow(toplam_tutarlar_data)

            # Dashboard görüntüsünü güncelle
            self.ids.total_income.text = f"{new_total_income:,.2f} TL"
            self.ids.total_expense.text = f"{new_total_expense:,.2f} TL"
            self.ids.remaining.text = f"{new_remaining:,.2f} TL"

            # Son işlemleri güncelle
            self.load_recent_transactions()

            # Formu temizle
            self.ids.miktar.text = ''
            self.ids.kategori.text = 'Seçiniz'
            
            self.show_success("İşlem başarıyla eklendi!")
            
        except Exception as e:
            self.show_error(f"İşlem eklenirken bir hata oluştu: {str(e)}")
    
    def go_to_preferences(self):
        """Tercihler ekranına geç"""
        try:
            # Tercihler ekranına geçiş yap
            self.manager.transition = SlideTransition(direction='left')
            self.manager.current = 'preferences'
        except Exception as e:
            self.show_error(f"Tercihler ekranına geçiş yapılırken bir hata oluştu: {str(e)}")
    
    def show_exit_popup(self):
        """Çıkış popup'ını göster"""
        popup = ExitPopup()
        popup.open()
        self.toggle_menu()  # Menüyü kapat
    
    def show_about(self):
        """Hakkında popup'ını göster"""
        popup = AboutPopup()
        popup.open()
        self.toggle_menu()  # Menüyü kapat
    
    # ... rest of the code remains the same ... 