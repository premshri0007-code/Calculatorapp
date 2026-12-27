"""
Simple Calculator App - built with Kivy
----------------------------------------
This runs as a normal Python app on your computer while you develop it.
Later, it can be packaged into an Android .apk using Buildozer.

SETUP (run these once in a terminal):
    pip install kivy

RUN:
    python calculator.py
"""

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput


class CalculatorLayout(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation="vertical", **kwargs)

        # Display screen
        self.display = TextInput(
            text="",
            font_size=40,
            halign="right",
            readonly=True,
            multiline=False,
            size_hint=(1, 0.2),
        )
        self.add_widget(self.display)

        # Button grid
        buttons = [
            "7", "8", "9", "/",
            "4", "5", "6", "*",
            "1", "2", "3", "-",
            "C", "0", "=", "+",
        ]

        grid = GridLayout(cols=4, size_hint=(1, 0.8))
        for label in buttons:
            btn = Button(text=label, font_size=32)
            btn.bind(on_press=self.on_button_press)
            grid.add_widget(btn)

        self.add_widget(grid)

    def on_button_press(self, instance):
        value = instance.text

        if value == "C":
            self.display.text = ""
        elif value == "=":
            try:
                # Evaluate the expression safely enough for a simple calculator
                result = str(eval(self.display.text))
                self.display.text = result
            except Exception:
                self.display.text = "Error"
        else:
            self.display.text += value


class CalculatorApp(App):
    def build(self):
        return CalculatorLayout()


if __name__ == "__main__":
    CalculatorApp().run()
