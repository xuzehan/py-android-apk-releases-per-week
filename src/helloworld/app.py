import random
import toga
from toga.style.pack import COLUMN, ROW


class HelloWorld(toga.App):
    def startup(self):
        main_box = toga.Box()

        self.main_window = toga.MainWindow(title=self.formal_name)
        self.main_window.content = main_box
        self.main_window.show()

        # 你的随机逻辑
        week_per = int(random.random()*8)
        releases_day = random.sample(range(1,8),week_per)
        print(f"当周可释放:{week_per}")
        for i in releases_day:
            print(f"释放日为:{i}")

def main():
    return HelloWorld()
