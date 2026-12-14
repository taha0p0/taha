# main.py
from kivy.app import App
from kivy.uix.button import Button

class HelloApp(App):
    def build(self):
        # صفحه اصلی یک دکمه است که Hello را نمایش می‌دهد
        return Button(text='Hello Termux!')

if __name__ == '__main__':
    HelloApp().run()
