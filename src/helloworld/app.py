import random
from datetime import datetime
import toga
from toga.style.pack import COLUMN, ROW, Pack


class HelloWorld(toga.App):
    def startup(self):
        main_box = toga.Box(
            style=Pack(
                direction=COLUMN,
                padding=30,
                flex=1
            )
        )

        # 当前结果展示标签
        self.result_label = toga.Label(
            "点击下方按钮生成释放日",
            style=Pack(font_size=18, padding_bottom=20)
        )

        # 生成按钮
        gen_btn = toga.Button(
            "重新生成释放日",
            on_press=self.on_generate,
            style=Pack(padding_bottom=20, font_size=16)
        )

        # 历史记录标题
        history_title = toga.Label(
            "===== 历史记录 =====",
            style=Pack(font_size=16, padding_bottom=10)
        )

        # 历史记录容器
        self.history_label = toga.Label(
            "",
            style=Pack(font_size=14)
        )

        main_box.add(self.result_label)
        main_box.add(gen_btn)
        main_box.add(history_title)
        main_box.add(self.history_label)

        self.main_window = toga.MainWindow(title="释放日计算器")
        self.main_window.content = main_box
        self.main_window.show()

        # 内存保存历史文本
        self.history_text = ""

    def on_generate(self, widget):
        week_per = int(random.random() * 8)
        week_per = min(week_per, 7)
        releases_day = random.sample(range(1, 8), week_per)

        now_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        current_text = f"【{now_str}】\n当周可释放:{week_per}\n释放日:{releases_day}\n"

        # 更新当前显示
        self.result_label.text = current_text

        # 追加到历史，最多保留最近8条，避免内容过多
        self.history_text = current_text + "\n" + self.history_text
        lines = self.history_text.split("\n")
        if len(lines) > 40:
            self.history_text = "\n".join(lines[:40])

        self.history_label.text = self.history_text


def main():
    return HelloWorld()
