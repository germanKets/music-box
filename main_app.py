# напиши здесь свое приложение
from kivy.app import App
from kivy.uix.button import Button # кнопка
from kivy.uix.label import Label # надпись
from kivy.uix.boxlayout import BoxLayout # макет (это тоже виджет!)
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.textinput import TextInput
from kivy.core.audio import SoundLoader
from kivy.uix.slider import Slider
from kivy.core.window import Window
from kivy.uix.scrollview import ScrollView
from kivy.uix.gridlayout import GridLayout


Window.clearcolor = (.48, .02, .56, 1)
SOUND_VIEW = 'button'

class Sound():
    def __init__(self, name, filename):
        self.name = name
        self.filename = filename #путь до файла
        self.sound = SoundLoader.load(filename)

    def change_volume(self, instance, value):
        self.sound.volume = float(value)


sounds = []

sounds.append(
    Sound(
        name='Снайпнули в полете',
        filename='somethingstrange.mp3'
    )
)

sounds.append(
    Sound(
        name='Мелодиядеф',
        filename='quiet.mp3'
    )
)

sounds.append(
    Sound(
        name='boom',
        filename='boom.mp3'
    )
)

sounds.append(
    Sound(
        name='mystic',
        filename='mystic.mp3'
    )
)

sounds.append(
    Sound(
        name='ahahah',
        filename='drama.mp3'
    )
)

sounds.append(
    Sound(
        name='tuntun',
        filename='tun.mp3'
    )
)

sounds.append(
    Sound(
        name='smart sound',
        filename='funny.mp3'
    )
)

class ScrButton(Button):
    def __init__(self, screen, goal, direction, **kwargs):
        super().__init__(**kwargs)
        self.screen = screen # текущий экран
        self.direction = direction # направление
        self.goal_screen = goal # целевой экран

    def on_press(self):
        self.screen.manager.transition.direction = self.direction
        self.screen.manager.current = self.goal_screen

class MainScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        txt = Label(text="SoundPad")
        btn1 = ScrButton(screen=self, goal="first", direction="down", text="settings")
        btn2 = ScrButton(screen=self, goal="second", direction="left", text="preferences")
        btn3 = ScrButton(screen=self, goal="third", direction="up", text='sounds')
        btn4 = ScrButton(screen=self, goal="fourth", direction="right", text='4')

        vl = BoxLayout(orientation="vertical", padding=8, spacing=8)
        hl = BoxLayout()

        vl.add_widget(btn1)
        vl.add_widget(btn2)
        vl.add_widget(btn3)
        vl.add_widget(btn4)
        hl.add_widget(txt)
        hl.add_widget(vl)
        self.add_widget(hl)

class FirstScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        vl = BoxLayout(orientation='vertical', size_hint=(0.5, .5), pos_hint={'center_x':0.5, 'center_y':0.5})
        btn =Button(text='кнопка1', size_hint=(0.5, .2), pos_hint={'left':0})
        btn_back = ScrButton(screen=self, goal="main", direction="up", text='back', size_hint=(0.5, .5), pos_hint={'right':1})

        vl.add_widget(btn)
        vl.add_widget(btn_back)
        self.add_widget(vl)

class SecondScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        ti = TextInput(text='Enter your fav music genre', halign='right', multiline=False, size_hint=(1, 0.2))
        vl = BoxLayout(orientation='vertical', size_hint=(0.5, .5), pos_hint={'center_x':0.5, 'center_y':0.5})
        btn =Button(
            background_normal = 'images.jfif', 
            border = (0, 0, 0, 0),
            size_hint=(0.5, 0.2), 
            pos_hint={'left':0}
            )
        btn_back = ScrButton(screen=self, goal="main", direction="up", text='back', size_hint=(0.5, 0.2), pos_hint={'right':1})
        hl = BoxLayout()
        hl.add_widget(ti)
        hl.add_widget(btn)
        hl.add_widget(btn_back)
        vl.add_widget(hl)
        self.add_widget(vl)


class ThirdScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        ti = TextInput(text='Add any other music file', halign='right', multiline=False, size_hint=(1, 0.2))
        vl = BoxLayout(orientation='vertical', pos_hint={'center_x':0.5, 'center_y':0.5})
        btn_back = ScrButton(screen=self, goal="main", direction="up", text='back', size_hint=(0.5, 0.2), pos_hint={'right':1})
        hl = BoxLayout( size_hint=(0.5, .5), pos_hint={'center_x':0.5, 'center_y':0.5})
        root = ScrollView(size_hint=(1, 1))
        sounds_layout = GridLayout(cols=4, rows = len(sounds), size_hint=(1, None), spacing=20, padding=(50, 20))


        for elem in sounds:
            sound_name = Label(text=elem.name)
            btn_play = Button(
                background_normal = 'btnplay.png',
                border = (0, 0, 0, 0),
                size_hint = (None, None)
            )
            btn_stop = Button(
                background_normal = 'btnstop.jpg',
                border = (0, 0, 0, 0),
                size_hint = (None, None)
            )

            slider = Slider(
                min=0,
                max=1,
                value=elem.sound.volume,
                step=0.05,
                size_hint=(.5, .7),
                cursor_image = 'сердечко.png',
            )

            sounds_layout.add_widget(sound_name)
            sounds_layout.add_widget(btn_play)
            sounds_layout.add_widget(btn_stop)
            sounds_layout.add_widget(slider)
            btn_play.on_press = elem.sound.play
            btn_stop.on_press = elem.sound.stop
            slider.bind(value=elem.change_volume)
        sounds_layout.bind(minimum_height=sounds_layout.setter('height'))
        root.add_widget(sounds_layout)

        vl.add_widget(root)

        hl.add_widget(btn_back)
        hl.add_widget(ti)
        vl.add_widget(hl)
        self.add_widget(vl)





class FourthScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        btn_back = ScrButton(screen=self, goal="main", direction="up", text='back', size_hint=(0.5, 0.2), pos_hint={'right':1})
        hl = BoxLayout( size_hint=(0.5, .5), pos_hint={'center_x':0.5, 'center_y':0.5})
        vl = BoxLayout(orientation='vertical', pos_hint={'center_x':0.5, 'center_y':0.5})
        hl.add_widget(btn_back)
        vl.add_widget(hl)
        self.add_widget(vl)


class MyApp(App):
    def build(self):
        sm = ScreenManager()
        sm.add_widget(MainScreen(name="main"))
        sm.add_widget(FirstScreen(name="first"))
        sm.add_widget(SecondScreen(name="second"))
        sm.add_widget(ThirdScreen(name="third"))
        sm.add_widget(FourthScreen(name="fourth"))
        self.title='musicbox'

        return sm

MyApp().run()
