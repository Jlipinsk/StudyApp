from abc import ABC, abstractmethod

class SubtitleStyle(ABC):
    @abstractmethod
    def get_style_string(self) -> str:
        pass

class KaraokeStyle(SubtitleStyle):
    def get_style_string(self):
        return "FontSize=28,PrimaryColour=&H00FFFF,Outline=2"

class CinemaStyle(SubtitleStyle):
    def get_style_string(self):
        return "FontSize=22,PrimaryColour=&HFFFFFF,Outline=1,Alignment=2"

class MinimalStyle(SubtitleStyle):
    def get_style_string(self):
        return "FontSize=18,PrimaryColour=&HFFFFFF,Bold=0"