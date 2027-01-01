from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
import subprocess

class Root(BoxLayout):
    def __init__(self, **kw):
        super().__init__(**kw)
        self.orientation = "vertical"

        btn = Button(text="Kiểm tra root (su -c id)")
        btn.bind(on_press=self.test_root)
        self.add_widget(btn)

        self.out = Button(text="Chưa kiểm tra")
        self.add_widget(self.out)

    def test_root(self, *args):
        try:
            res = subprocess.check_output(
                ["su", "-c", "id"],
                text=True,
                stderr=subprocess.STDOUT,
                timeout=5
            )
            self.out.text = res.strip()
        except Exception as e:
            self.out.text = str(e)

class MyApp(App):
    def build(self):
        return Root()

MyApp().run()
