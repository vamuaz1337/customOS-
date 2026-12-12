#Pydroid run kivy

import os
from datetime import datetime
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.scrollview import ScrollView
from kivy.uix.popup import Popup
from kivy.core.window import Window
from kivy.metrics import dp
from kivy.clock import Clock
from kivy.graphics import Color, RoundedRectangle

Window.clearcolor = (0.1, 0.1, 0.11, 1)

def fake_android_action(action_name):
    p = Popup(title="Тест", content=Label(text=f"В APK это откроет:\n{action_name}"), size_hint=(0.8, 0.3))
    p.open()
    Clock.schedule_once(lambda dt: p.dismiss(), 2)

class SettingCard(BoxLayout):
    def __init__(self, title, desc, icon, **kw):
        super().__init__(orientation='horizontal', size_hint_y=None, height=dp(70), padding=dp(10), spacing=dp(10), **kw)
        with self.canvas.before:
            Color(0.16, 0.16, 0.18, 1)
            self.rect = RoundedRectangle(pos=self.pos, size=self.size, radius=[dp(12)])
        self.bind(pos=self.update_rect, size=self.update_rect)
        
        self.add_widget(Label(text=icon, size_hint=(None, 1), width=dp(40), font_size=dp(20), color=(0.66,0.78,0.98,1)))
        text_box = BoxLayout(orientation='vertical', spacing=dp(2))
        text_box.add_widget(Label(text=title, bold=True, halign="left", valign="bottom", text_size=(dp(200), None)))
        text_box.add_widget(Label(text=desc, color=(0.6,0.6,0.6,1), font_size=dp(12), halign="left", valign="top", text_size=(dp(200), None)))
        self.add_widget(text_box)
        self.add_widget(Label(text="[b]ON[/b]", markup=True, color=(0.66,0.78,0.98,1), size_hint=(None, 1), width=dp(30)))

    def update_rect(self, *args):
        self.rect.pos = self.pos
        self.rect.size = self.size

class WallpaperScreen(Screen):
    def __init__(self, **kw):
        super().__init__(**kw)
        l = BoxLayout(orientation='vertical', padding=dp(15), spacing=dp(15))
        l.add_widget(Label(text="🖼️ Обои", size_hint_y=None, height=dp(40), font_size=dp(24), bold=True))
        l.add_widget(Label(text="Базовые обои", color=(0.5,0.5,0.5,1), size_hint_y=None, height=dp(30)))
        scroll = ScrollView(size_hint=(1, None), height=dp(150), do_scroll_x=True, do_scroll_y=False)
        box = BoxLayout(orientation='horizontal', spacing=dp(10), size_hint_x=None)
        box.bind(minimum_width=box.setter('width'))
        for name, color in [("Лес", (0.2, 0.4, 0.2, 1)), ("Море", (0.2, 0.4, 0.6, 1)), ("Горы", (0.3, 0.3, 0.3, 1)), ("Космос", (0.1, 0.1, 0.2, 1)), ("Закат", (0.6, 0.3, 0.2, 1))]:
            btn = Button(text=name, size_hint=(None, 1), width=dp(100), background_normal='', background_color=color)
            btn.bind(on_release=lambda x, n=name: fake_android_action(f"Установка обоев: {n}"))
            box.add_widget(btn)
        scroll.add_widget(box)
        l.add_widget(scroll)
        l.add_widget(Button(text="+ Загрузить свои обои", size_hint_y=None, height=dp(50), background_color=(0.66,0.78,0.98,1), color=(0,0,0,1), on_release=lambda x: fake_android_action("Выбор файлов из галереи")))
        l.add_widget(BoxLayout())
        self.add_widget(l)

class KeyboardScreen(Screen):
    def __init__(self, **kw):
        super().__init__(**kw)
        scroll = ScrollView()
        l = BoxLayout(orientation='vertical', padding=dp(15), spacing=dp(10), size_hint_y=None)
        l.bind(minimum_height=l.setter('height'))
        l.add_widget(Label(text="⌨️ Настройки клавиатуры", size_hint_y=None, height=dp(50), font_size=dp(24), bold=True))
        l.add_widget(SettingCard("Клавиши и кнопки", "Ряд цифр, символы при удержании", "⌨️"))
        l.add_widget(SettingCard("Размер и положение", "Высота, ширина, режим одной руки", "📏"))
        l.add_widget(SettingCard("Вибрация", "Сила отклика при нажатии", "📳"))
        l.add_widget(SettingCard("Звук нажатия", "Громкость кликов", "🔊"))
        l.add_widget(SettingCard("Автоисправление", "Исправлять опечатки по пробелу", "✨"))
        l.add_widget(SettingCard("Подсказки эмодзи", "Подбор эмодзи по слову", "😊"))
        l.add_widget(SettingCard("Буфер обмена", "История копирований", "📋"))
        scroll.add_widget(l)
        self.add_widget(scroll)

class ClockScreen(Screen):
    def __init__(self, **kw):
        super().__init__(**kw)
        l = BoxLayout(orientation='vertical', padding=dp(20), spacing=dp(20))
        l.add_widget(Label(text="🕒 Кастомные часы", size_hint_y=None, height=dp(40), font_size=dp(24), bold=True))
        self.clock_lbl = Label(text="", font_size=dp(70), markup=True, size_hint_y=None, height=dp(120))
        l.add_widget(self.clock_lbl)
        l.add_widget(Button(text="🎨 Сменить цвета цифр", size_hint_y=None, height=dp(50), background_color=(0.66,0.78,0.98,1), color=(0,0,0,1), on_release=lambda x: fake_android_action("Открытие палитры цветов")))
        l.add_widget(BoxLayout())
        self.add_widget(l)
        self.update_clock()
        Clock.schedule_interval(self.update_clock, 1)

    def update_clock(self, *a):
        now = datetime.now()
        h = str(now.hour).zfill(2)
        m = str(now.minute).zfill(2)
        self.clock_lbl.text = f"[color=#3a86ff]{h[0]}[/color][color=#ff006e]{h[1]}[/color]:[color=#ffffff]{m[0]}[/color][color=#3a86ff]{m[1]}[/color]"

class IconsScreen(Screen):
    def __init__(self, **kw):
        super().__init__(**kw)
        l = BoxLayout(orientation='vertical', padding=dp(20), spacing=dp(20))
        l.add_widget(Label(text="📱 Настройки иконок", size_hint_y=None, height=dp(40), font_size=dp(24), bold=True))
        l.add_widget(SettingCard("Размер иконок", "Маленькие, средние, большие", "📐"))
        l.add_widget(SettingCard("Форма иконок", "Круглые, квадратные, скругленные", "🔲"))
        l.add_widget(SettingCard("Прозрачность", "Эффект стекла", "👁️"))
        l.add_widget(Button(text="Применить тему", size_hint_y=None, height=dp(50), background_color=(0.66,0.78,0.98,1), color=(0,0,0,1), on_release=lambda x: fake_android_action("Смена иконок на рабочем столе")))
        l.add_widget(BoxLayout())
        self.add_widget(l)

class MainScreen(Screen):
    def __init__(self, **kw):
        super().__init__(**kw)
        l = BoxLayout(orientation='vertical')
        self.sm = ScreenManager()
        self.sm.add_widget(WallpaperScreen(name="wall"))
        self.sm.add_widget(KeyboardScreen(name="kb"))
        self.sm.add_widget(ClockScreen(name="clock"))
        self.sm.add_widget(IconsScreen(name="icons"))
        l.add_widget(self.sm)
        nav = BoxLayout(size_hint_y=None, height=dp(60), spacing=dp(5), padding=dp(5))
        btns = []
        for txt, name in [("⌨️ Клава", "kb"), ("🖼️ Обои", "wall"), ("🕒 Часы", "clock"), ("📱 Иконки", "icons")]:
            b = Button(text=txt, background_normal='', background_color=(0.16,0.16,0.18,1), color=(0.6,0.6,0.6,1))
            b.bind(on_release=lambda x, n=name: self.switch(n))
            nav.add_widget(b)
            btns.append(b)
        l.add_widget(nav)
        self.add_widget(l)
        self.nav_btns = btns
        self.switch("kb")

    def switch(self, name):
        self.sm.current = name
        for b in self.nav_btns:
            b.background_color = (0.16,0.16,0.18,1)
            b.color = (0.6,0.6,0.6,1)
        idx = ["kb", "wall", "clock", "icons"].index(name)
        self.nav_btns[idx].background_color = (0.2,0.2,0.25,1)
        self.nav_btns[idx].color = (0.66,0.78,0.98,1)

class CustomOSApp(App):
    def build(self):
        return MainScreen()

if __name__ == "__main__":
    CustomOSApp().run()
