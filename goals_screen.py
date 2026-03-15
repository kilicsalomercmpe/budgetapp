from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.scrollview import ScrollView
from kivy.uix.gridlayout import GridLayout
from kivy.uix.spinner import Spinner
from kivy.core.window import Window
from kivy.graphics import Color, Rectangle, RoundedRectangle
from kivy.uix.popup import Popup
from datetime import datetime
import csv
import os
import codecs
from kivy.clock import Clock

# Önceden tanımlanmış hedef önerileri
GOAL_SUGGESTIONS = [
    "Acil Durum Fonu",
    "Ev Kredisi Ödemesi",
    "Araba Alımı",
    "Eğitim Fonu",
    "Tatil Birikimi",
    "Yatırım Fonu",
    "Ev Eşyası Alımı",
    "Düğün Birikimi",
    "Emeklilik Fonu",
    "Sağlık Sigortası",
    "Kira Birikimi",
    "Vergi Ödemesi",
    "Kurs/Workshop",
    "Hobi Birikimi",
    "Bağış Fonu",
    "Diğer"
]

class GoalButton(Button):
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

class AddGoalPopup(Popup):
    def __init__(self, callback, remaining_balance, **kwargs):
        super().__init__(**kwargs)
        self.title = 'Yeni Hedef Ekle'
        self.size_hint = (0.8, 0.6)
        self.callback = callback
        self.remaining_balance = remaining_balance

        layout = BoxLayout(orientation='vertical', padding=10, spacing=10)

        # Kalan bakiye bilgisi
        balance_label = Label(
            text=f'Mevcut Arta Kalan: {remaining_balance:,.2f} TL',
            font_size='16sp',
            color=(0.2, 0.2, 0.2, 1)
        )
        layout.add_widget(balance_label)

        # Hedef adı için spinner
        self.goal_name = Spinner(
            text='Hedef Seçiniz',
            values=GOAL_SUGGESTIONS,
            size_hint_y=None,
            height=40,
            font_size='16sp',
            background_normal='',
            background_color=(1, 1, 1, 1),
            color=(0.2, 0.2, 0.2, 1)
        )
        layout.add_widget(self.goal_name)

        # Özel hedef girişi
        self.custom_goal = TextInput(
            hint_text='Veya Özel Hedef Adı Giriniz',
            multiline=False,
            size_hint_y=None,
            height=40,
            font_size='16sp'
        )
        layout.add_widget(self.custom_goal)

        # Hedef miktarı
        self.goal_amount = TextInput(
            hint_text='Hedef Miktarı (TL)',
            multiline=False,
            size_hint_y=None,
            height=40,
            font_size='16sp',
            input_filter='float'
        )
        layout.add_widget(self.goal_amount)

        # Butonlar
        button_layout = BoxLayout(size_hint_y=None, height=50, spacing=10)
        
        save_button = GoalButton(
            text='Kaydet',
            on_press=self.save_goal
        )
        button_layout.add_widget(save_button)

        cancel_button = Button(
            text='İptal',
            background_color=(0.7, 0.7, 0.7, 1),
            on_press=self.dismiss
        )
        button_layout.add_widget(cancel_button)

        layout.add_widget(button_layout)
        self.content = layout

    def save_goal(self, instance):
        try:
            # Önce özel hedefi kontrol et, boşsa spinner'dan seçilen hedefi al
            name = self.custom_goal.text.strip()
            if not name:
                name = self.goal_name.text
                if name == 'Hedef Seçiniz':
                    self.show_error("Lütfen bir hedef seçin veya özel hedef girin.")
                    return

            amount = float(self.goal_amount.text.strip()) if self.goal_amount.text.strip() else 0

            if amount <= 0:
                self.show_error("Lütfen geçerli bir hedef miktarı girin.")
                return

            if amount > self.remaining_balance:
                self.show_error("Hedef miktarı arta kalan miktardan fazla olamaz.")
                return

            self.callback(name, amount)
            self.dismiss()

        except ValueError:
            self.show_error("Lütfen geçerli bir miktar girin.")

    def show_error(self, message):
        popup = Popup(
            title='Hata',
            content=Label(text=message),
            size_hint=(0.8, 0.4)
        )
        popup.open()

class DeleteGoalPopup(Popup):
    def __init__(self, goal_name, callback, **kwargs):
        super().__init__(**kwargs)
        self.title = 'Hedef Silme'
        self.size_hint = (0.8, 0.4)
        self.callback = callback
        self.goal_name = goal_name

        layout = BoxLayout(orientation='vertical', padding=20, spacing=20)

        # Onay mesajı
        message = Label(
            text=f'"{goal_name}" hedefini ve ilgili notlarını silmek istediğinizden emin misiniz?',
            font_size='16sp',
            color=(0.2, 0.2, 0.2, 1)
        )
        layout.add_widget(message)

        # Butonlar
        button_layout = BoxLayout(
            size_hint_y=None,
            height=50,
            spacing=10
        )

        # Silme butonu
        delete_button = Button(
            text='Evet, Sil',
            background_color=(0.8, 0.2, 0.2, 1),
            on_press=self.confirm_delete
        )
        button_layout.add_widget(delete_button)

        # İptal butonu
        cancel_button = Button(
            text='İptal',
            background_color=(0.7, 0.7, 0.7, 1),
            on_press=self.dismiss
        )
        button_layout.add_widget(cancel_button)

        layout.add_widget(button_layout)
        self.content = layout

    def confirm_delete(self, instance):
        # Önce popup'ı kapat
        self.dismiss()
        # Sonra silme işlemini başlat
        Clock.schedule_once(lambda dt: self.callback(self.goal_name), 0.1)

class SuccessPopup(Popup):
    def __init__(self, message, **kwargs):
        super().__init__(**kwargs)
        self.title = 'Başarılı'
        self.size_hint = (0.8, 0.3)
        self.auto_dismiss = True  # Otomatik kapanma özelliği

        layout = BoxLayout(orientation='vertical', padding=20)
        
        # Mesaj
        message_label = Label(
            text=message,
            font_size='16sp',
            color=(0.2, 0.8, 0.2, 1)
        )
        layout.add_widget(message_label)
        
        self.content = layout
        
        # 1.5 saniye sonra otomatik kapan
        Clock.schedule_once(self.dismiss, 1.5)

class GoalsScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.current_user = None
        self.remaining_balance = 0
        self.goals_file = None
        self.notes_file = None  # Notlar için yeni dosya
        self.setup_ui()

    def setup_ui(self):
        # Ana layout
        main_layout = BoxLayout(orientation='vertical', padding=20, spacing=20)

        # Başlık
        title_label = Label(
            text='Bütçe Hedeflerim',
            font_size=24,
            color=(0.2, 0.6, 0.8, 1),
            size_hint_y=None,
            height=50
        )
        main_layout.add_widget(title_label)

        # Kalan bakiye gösterimi
        self.balance_label = Label(
            text='Mevcut Arta Kalan: 0.00 TL',
            font_size=18,
            color=(0.2, 0.2, 0.2, 1),
            size_hint_y=None,
            height=40
        )
        main_layout.add_widget(self.balance_label)

        # Hedefler ve Notlar için yatay layout
        content_layout = BoxLayout(orientation='horizontal', spacing=20)

        # Hedefler bölümü
        goals_container = BoxLayout(orientation='vertical', size_hint_x=0.5)
        goals_title = Label(
            text='Hedeflerim',
            font_size=20,
            color=(0.2, 0.6, 0.8, 1),
            size_hint_y=None,
            height=40
        )
        goals_container.add_widget(goals_title)

        # Hedefler listesi için scroll view
        scroll = ScrollView(size_hint=(1, 1))
        self.goals_layout = GridLayout(
            cols=1,
            spacing=10,
            size_hint_y=None,
            padding=10
        )
        self.goals_layout.bind(minimum_height=self.goals_layout.setter('height'))
        scroll.add_widget(self.goals_layout)
        goals_container.add_widget(scroll)
        content_layout.add_widget(goals_container)

        # Notlar bölümü
        notes_container = BoxLayout(orientation='vertical', size_hint_x=0.5)
        notes_title = Label(
            text='Hedef Notları',
            font_size=20,
            color=(0.2, 0.6, 0.8, 1),
            size_hint_y=None,
            height=40
        )
        notes_container.add_widget(notes_title)

        # Notlar için scroll view
        notes_scroll = ScrollView(size_hint=(1, 1))
        self.notes_layout = GridLayout(
            cols=1,
            spacing=10,
            size_hint_y=None,
            padding=10
        )
        self.notes_layout.bind(minimum_height=self.notes_layout.setter('height'))
        notes_scroll.add_widget(self.notes_layout)
        notes_container.add_widget(notes_scroll)
        content_layout.add_widget(notes_container)

        main_layout.add_widget(content_layout)

        # Butonlar
        button_layout = BoxLayout(
            size_hint_y=None,
            height=50,
            spacing=10
        )

        add_goal_button = GoalButton(
            text='Yeni Hedef Ekle',
            on_press=self.show_add_goal_popup
        )
        button_layout.add_widget(add_goal_button)

        back_button = Button(
            text='Geri Dön',
            background_color=(0.7, 0.7, 0.7, 1),
            on_press=self.go_back
        )
        button_layout.add_widget(back_button)

        main_layout.add_widget(button_layout)
        self.add_widget(main_layout)

    def on_enter(self):
        """Ekran açıldığında çağrılır"""
        self.load_user_data()
        self.load_goals()
        self.load_notes()

    def load_user_data(self):
        """Kullanıcı bilgilerini ve arta kalan miktarı yükle"""
        try:
            # current_acc.txt'den kullanıcı bilgilerini oku
            if not os.path.exists('current_acc.txt'):
                return

            with open('current_acc.txt', 'r', encoding='utf-8') as f:
                for line in f:
                    if line.startswith('Username:'):
                        self.current_user = line.split(':', 1)[1].strip()
                        break

            if not self.current_user:
                return

            # Hedefler ve notlar dosyası yollarını belirle
            self.goals_file = os.path.join('veriler_csv', f'{self.current_user}_goals.csv')
            self.notes_file = os.path.join('veriler_csv', f'{self.current_user}_goal_notes.csv')
            
            # Arta kalan miktarı toplam_tutarlar dosyasından oku
            toplam_tutarlar_file = os.path.join('toplam_tutarlar', f'{self.current_user}_toplam_tutarlar.csv')
            if os.path.exists(toplam_tutarlar_file):
                with codecs.open(toplam_tutarlar_file, 'r', encoding='utf-8-sig') as f:
                    reader = csv.reader(f)
                    next(reader)  # Başlık satırını atla
                    for row in reader:
                        if row and len(row) >= 4:
                            try:
                                self.remaining_balance = float(row[3].strip())
                                self.balance_label.text = f'Mevcut Arta Kalan: {self.remaining_balance:,.2f} TL'
                                break
                            except (ValueError, IndexError):
                                pass

        except Exception as e:
            print(f"Kullanıcı verisi yükleme hatası: {str(e)}")
            print(f"Hata detayı: {str(e.__class__.__name__)}")
            import traceback
            print(traceback.format_exc())

    def load_goals(self):
        """Kaydedilmiş hedefleri yükle"""
        self.goals_layout.clear_widgets()
        
        if not self.goals_file or not os.path.exists(self.goals_file):
            return

        try:
            with codecs.open(self.goals_file, 'r', encoding='utf-8-sig') as f:
                reader = csv.reader(f)
                next(reader)  # Başlık satırını atla
                for row in reader:
                    if len(row) >= 3:
                        self.add_goal_to_layout(row[0], float(row[1]), row[2])
        except Exception as e:
            print(f"Hedefler yükleme hatası: {str(e)}")

    def add_goal_to_layout(self, name, amount, date):
        """Hedefi layout'a ekle"""
        goal_layout = BoxLayout(
            size_hint_y=None,
            height=80,  # Yüksekliği artırdık
            padding=5
        )

        # Hedef bilgileri
        info_layout = BoxLayout(orientation='vertical', size_hint_x=0.7)
        
        # Hedef adı için özel label
        name_label = Label(
            text=name,
            font_size='16sp',
            color=(0.2, 0.2, 0.2, 1),
            halign='left',
            valign='middle',
            text_size=(self.goals_layout.width * 0.6, None),  # Genişliği sınırla
            size_hint_y=None,
            height=30,  # Sabit yükseklik
            shorten=True,  # Uzun metinleri kısalt
            shorten_from='right',  # Sağdan kısalt
            markup=True  # Markup desteği
        )
        name_label.bind(size=name_label.setter('text_size'))  # Boyut değiştiğinde text_size'ı güncelle
        
        amount_label = Label(
            text=f'{amount:,.2f} TL',
            font_size='14sp',
            color=(0.4, 0.4, 0.4, 1),
            size_hint_y=None,
            height=25
        )
        
        date_label = Label(
            text=f'Oluşturulma: {date}',
            font_size='12sp',
            color=(0.6, 0.6, 0.6, 1),
            size_hint_y=None,
            height=25
        )
        
        info_layout.add_widget(name_label)
        info_layout.add_widget(amount_label)
        info_layout.add_widget(date_label)
        goal_layout.add_widget(info_layout)

        # Silme butonu
        delete_button = Button(
            text='Sil',
            size_hint_x=0.3,
            background_color=(0.8, 0.2, 0.2, 1),
            on_press=lambda x: self.delete_goal(name)
        )
        goal_layout.add_widget(delete_button)

        self.goals_layout.add_widget(goal_layout)

    def show_add_goal_popup(self, instance):
        """Yeni hedef ekleme popup'ını göster"""
        popup = AddGoalPopup(
            callback=self.save_goal,
            remaining_balance=self.remaining_balance
        )
        popup.open()

    def load_notes(self):
        """Notları yükle"""
        self.notes_layout.clear_widgets()
        
        if not self.notes_file or not os.path.exists(self.notes_file):
            return

        try:
            notes = []
            with codecs.open(self.notes_file, 'r', encoding='utf-8-sig') as f:
                reader = csv.reader(f)
                next(reader)  # Başlık satırını atla
                for row in reader:
                    if len(row) >= 3:
                        notes.append((row[0], row[1], row[2]))  # (tarih, not, kalan_para)
            
            # Tarihe göre sırala (en yeni en üstte)
            notes.sort(key=lambda x: x[0], reverse=True)
            
            for date, note, remaining in notes:
                note_layout = BoxLayout(
                    orientation='vertical',
                    size_hint_y=None,
                    height=120,  # Yüksekliği artırdık
                    padding=10
                )
                
                # Not içeriği için container
                note_container = BoxLayout(
                    orientation='vertical',
                    size_hint_y=None,
                    height=80
                )
                
                # Not içeriği
                note_label = Label(
                    text=note,
                    font_size='14sp',
                    color=(0.2, 0.2, 0.2, 1),
                    halign='left',
                    valign='top',
                    text_size=(self.notes_layout.width - 20, None),  # Genişliği sınırla
                    size_hint_y=None,
                    height=80,
                    shorten=True,  # Uzun metinleri kısalt
                    shorten_from='right',  # Sağdan kısalt
                    markup=True  # Markup desteği
                )
                note_label.bind(size=note_label.setter('text_size'))  # Boyut değiştiğinde text_size'ı güncelle
                
                # Tarih ve kalan para bilgisi
                info_label = Label(
                    text=f'Tarih: {date} | Kalan Para: {remaining} TL',
                    font_size='12sp',
                    color=(0.4, 0.4, 0.4, 1),
                    size_hint_y=None,
                    height=30
                )
                
                note_container.add_widget(note_label)
                note_layout.add_widget(note_container)
                note_layout.add_widget(info_label)
                
                # Not arkaplanı
                with note_layout.canvas.before:
                    Color(0.95, 0.95, 0.95, 1)
                    RoundedRectangle(pos=note_layout.pos, size=note_layout.size, radius=[8,])
                
                self.notes_layout.add_widget(note_layout)
                
        except Exception as e:
            print(f"Notlar yükleme hatası: {str(e)}")

    def save_goal(self, name, amount):
        """Yeni hedefi kaydet ve not ekle"""
        try:
            current_time = datetime.now().strftime('%Y-%m-%d %H:%M')
            
            # Hedefler dosyasını güncelle
            file_exists = os.path.exists(self.goals_file)
            with codecs.open(self.goals_file, 'a', encoding='utf-8-sig') as f:
                writer = csv.writer(f)
                if not file_exists:
                    writer.writerow(['Hedef Adı', 'Miktar', 'Tarih'])
                writer.writerow([name, amount, current_time])
            
            # Hedefi layout'a ekle
            self.add_goal_to_layout(name, amount, current_time)
            
            # Not ekle
            note = f"Yeni hedef eklendi: {name} - {amount:,.2f} TL"
            self.add_note(note, current_time)
            
        except Exception as e:
            print(f"Hedef kaydetme hatası: {str(e)}")

    def add_note(self, note, date):
        """Yeni not ekle"""
        try:
            file_exists = os.path.exists(self.notes_file)
            with codecs.open(self.notes_file, 'a', encoding='utf-8-sig') as f:
                writer = csv.writer(f)
                if not file_exists:
                    writer.writerow(['Tarih', 'Not', 'Kalan Para'])
                writer.writerow([date, note, f"{self.remaining_balance:,.2f}"])
            
            # Notları yeniden yükle
            self.load_notes()
            
        except Exception as e:
            print(f"Not ekleme hatası: {str(e)}")

    def delete_goal(self, goal_name):
        """Hedef silme popup'ını göster"""
        popup = DeleteGoalPopup(
            goal_name=goal_name,
            callback=self._perform_delete
        )
        popup.open()

    def _perform_delete(self, goal_name):
        """Hedefi ve ilgili notları aynı anda sil"""
        try:
            # Önce hedefi bul ve miktarını al
            goal_amount = None
            goals_to_keep = []
            notes_to_keep = []
            
            # Hedefleri ve notları aynı anda işle
            if os.path.exists(self.goals_file):
                with codecs.open(self.goals_file, 'r', encoding='utf-8-sig') as f:
                    reader = csv.reader(f)
                    goals_to_keep.append(next(reader))  # Başlık satırını al
                    for row in reader:
                        if row and row[0] == goal_name:
                            goal_amount = float(row[1])
                        else:
                            goals_to_keep.append(row)

            if os.path.exists(self.notes_file):
                with codecs.open(self.notes_file, 'r', encoding='utf-8-sig') as f:
                    reader = csv.reader(f)
                    notes_to_keep.append(next(reader))  # Başlık satırını al
                    for row in reader:
                        if row and len(row) >= 2:
                            note_text = row[1]
                            if not (goal_name in note_text and ("hedef eklendi" in note_text or "hedef silindi" in note_text)):
                                notes_to_keep.append(row)

            # Tüm değişiklikleri aynı anda uygula
            if os.path.exists(self.goals_file):
                with codecs.open(self.goals_file, 'w', encoding='utf-8-sig') as f:
                    writer = csv.writer(f)
                    writer.writerows(goals_to_keep)

            if os.path.exists(self.notes_file):
                with codecs.open(self.notes_file, 'w', encoding='utf-8-sig') as f:
                    writer = csv.writer(f)
                    writer.writerows(notes_to_keep)

            # Arayüzü güncelle
            def update_ui(dt):
                self.load_goals()
                self.load_notes()
                amount_text = f" ({goal_amount:,.2f} TL)" if goal_amount is not None else ""
                success_popup = SuccessPopup(f'"{goal_name}{amount_text}" hedefi ve ilgili notlar başarıyla silindi.')
                success_popup.open()

            Clock.schedule_once(update_ui, 0.1)

        except Exception as e:
            print(f"Silme hatası: {str(e)}")
            error_popup = Popup(
                title='Hata',
                content=Label(text='Silme işlemi sırasında bir hata oluştu.'),
                size_hint=(0.8, 0.3)
            )
            error_popup.open()
            Clock.schedule_once(error_popup.dismiss, 1.5)

    def go_back(self, instance):
        """Dashboard'a geri dön"""
        self.manager.transition.direction = 'right'
        self.manager.current = 'dashboard' 