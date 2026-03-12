from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.slider import Slider
from kivy.uix.label import Label
from kivy.uix.filechooser import FileChooserListView
from kivy.core.audio import SoundLoader

class MusicPlayer(BoxLayout):

    def __init__(self, **kwargs):
        super().__init__(orientation="vertical", **kwargs)

        self.sound = None

        self.title = Label(
            text="Kannada Music Player",
            size_hint=(1,0.1)
        )
        self.add_widget(self.title)

        self.filechooser = FileChooserListView(
            filters=["*.mp3"],
            size_hint=(1,0.5)
        )
        self.add_widget(self.filechooser)

        controls = BoxLayout(size_hint=(1,0.2))

        play_btn = Button(text="Play")
        play_btn.bind(on_press=self.play_song)

        pause_btn = Button(text="Pause")
        pause_btn.bind(on_press=self.pause_song)

        controls.add_widget(play_btn)
        controls.add_widget(pause_btn)

        self.add_widget(controls)

        self.slider = Slider(
            min=0,
            max=100,
            value=0,
            size_hint=(1,0.1)
        )

        self.add_widget(self.slider)


    def play_song(self, instance):

        if self.filechooser.selection:

            path = self.filechooser.selection[0]

            self.sound = SoundLoader.load(path)

            if self.sound:
                self.sound.play()


    def pause_song(self, instance):

        if self.sound:
            self.sound.stop()


class PlayerApp(App):
    def build(self):
        return MusicPlayer()


PlayerApp().run()