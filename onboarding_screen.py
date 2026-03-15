from kivy.app import App
from kivy.uix.screenmanager import Screen, ScreenManager, SlideTransition
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.core.window import Window
from kivy.graphics import Color, Rectangle, RoundedRectangle
from kivy.utils import get_color_from_hex
from kivy.lang import Builder

# KV string for styling
Builder.load_string('''
<OnboardingScreen>:
    canvas.before:
        Color:
            rgba: 0.96, 0.96, 0.98, 1  # F5F6FA
        Rectangle:
            pos: self.pos
            size: self.size
    
    BoxLayout:
        orientation: 'vertical'
        padding: '30dp'
        spacing: '30dp'
        
        Label:
            text: 'Budget.'
            font_size: '56sp'
            bold: True
            color: 0.2, 0.6, 0.8, 1
            size_hint_y: 0.4
            
        Label:
            id: description
            text: 'Bütçenizi akıllıca yönetin'
            font_size: '28sp'
            color: 0.2, 0.2, 0.2, 1
            size_hint_y: 0.3
            text_size: self.width, None
            halign: 'center'
            valign: 'middle'
            
        Widget:
            size_hint_y: 0.1
            
        BoxLayout:
            orientation: 'horizontal'
            size_hint_y: 0.2
            spacing: '15dp'
            padding: '15dp'
            
            Button:
                text: 'Atla'
                font_size: '18sp'
                bold: True
                background_normal: ''
                background_color: 0.9, 0.9, 0.9, 1
                color: 0.2, 0.2, 0.2, 1
                size_hint_x: 0.4
                canvas.before:
                    Color:
                        rgba: 0.9, 0.9, 0.9, 1
                    RoundedRectangle:
                        pos: self.pos
                        size: self.size
                        radius: [10,]
                on_release: root.skip_onboarding()
                
            Button:
                id: next_button
                text: 'İleri'
                font_size: '18sp'
                bold: True
                background_normal: ''
                background_color: 0.2, 0.6, 0.8, 1
                color: 1, 1, 1, 1
                size_hint_x: 0.6
                canvas.before:
                    Color:
                        rgba: 0.2, 0.6, 0.8, 1
                    RoundedRectangle:
                        pos: self.pos
                        size: self.size
                        radius: [10,]
                on_release: root.next_screen()
''')

class OnboardingScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.current_slide = 0
        self.slides = [
            "Bütçenizi akıllıca yönetin",
            "Gelir ve giderlerinizi takip edin",
            "Finansal hedeflerinize ulaşın"
        ]
        self.update_description()
        
    def update_description(self):
        self.ids.description.text = self.slides[self.current_slide]
        if self.current_slide == len(self.slides) - 1:
            self.ids.next_button.text = "Başla"
            
    def next_screen(self):
        if self.current_slide < len(self.slides) - 1:
            self.current_slide += 1
            self.update_description()
        else:
            self.manager.transition = SlideTransition(direction='left')
            self.manager.current = 'kayit_ol'
            
    def skip_onboarding(self):
        self.manager.transition = SlideTransition(direction='left')
        self.manager.current = 'kayit_ol' 