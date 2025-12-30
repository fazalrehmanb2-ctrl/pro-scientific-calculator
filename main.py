from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.core.window import Window
import math

Window.size = (380, 650)
Window.clearcolor = (0.08, 0.08, 0.1, 1)


class Calculator(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation="horizontal", **kwargs)

        # LEFT SIDE (Calculator)
        left = BoxLayout(orientation="vertical", size_hint_x=0.7)

        self.display = TextInput(
            readonly=True,
            halign="right",
            font_size=30,
            size_hint_y=0.18,
            background_color=(0, 0, 0, 1),
            foreground_color=(1, 1, 1, 1)
        )

        left.add_widget(self.display)

        grid = GridLayout(cols=4, spacing=6, padding=6)

        buttons = [
            "sin", "cos", "tan", "√",
            "7", "8", "9", "/",
            "4", "5", "6", "*",
            "1", "2", "3", "-",
            "0", ".", "=", "+"
        ]

        for text in buttons:
            btn = Button(
                text=text,
                font_size=22,
                background_color=(0.18, 0.18, 0.2, 1)
            )
            btn.bind(on_press=self.on_button)
            grid.add_widget(btn)

        left.add_widget(grid)

        # RIGHT SIDE (History Panel)
        right = BoxLayout(orientation="vertical", size_hint_x=0.3, padding=5)

        history_label = TextInput(
            text="History\n",
            readonly=True,
            font_size=14,
            background_color=(0.12, 0.12, 0.12, 1),
            foreground_color=(1, 1, 1, 1)
        )

        self.history = history_label
        right.add_widget(history_label)

        self.add_widget(left)
        self.add_widget(right)

        # Keyboard support
        Window.bind(on_key_down=self.on_key)

    def on_button(self, instance):
        txt = instance.text

        try:
            if txt == "=":
                result = eval(self.display.text)
                self.history.text += f"{self.display.text} = {result}\n"
                self.display.text = str(result)

            elif txt == "√":
                result = math.sqrt(float(self.display.text))
                self.history.text += f"√({self.display.text}) = {result}\n"
                self.display.text = str(result)

            elif txt in ["sin", "cos", "tan"]:
                value = float(self.display.text)
                func = getattr(math, txt)
                result = func(math.radians(value))
                self.history.text += f"{txt}({value}) = {result}\n"
                self.display.text = str(result)

            else:
                self.display.text += txt

        except:
            self.display.text = "Error"

    def on_key(self, window, key, scancode, codepoint, modifiers):
        if codepoint and codepoint in "0123456789.+-*/":
            self.display.text += codepoint
        elif key == 13:  # Enter
            self.on_button(Button(text="="))
        elif key == 8:  # Backspace
            self.display.text = self.display.text[:-1]


class CalculatorApp(App):
    def build(self):
        return Calculator()


if __name__ == "__main__":
    CalculatorApp().run()
