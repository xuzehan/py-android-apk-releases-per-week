import random
from datetime import datetime
import json
from pathlib import Path
import toga
from toga.style.pack import COLUMN, ROW, Pack


class HistoryItem(toga.Box):
    def __init__(self, record_text, on_delete):
        super().__init__(style=Pack(direction=ROW, margin_bottom=14))
        self.record_text = record_text
        self.on_delete = on_delete

        text_box = toga.Box(style=Pack(direction=COLUMN, flex=1))
        label = toga.Label(
            record_text,
            style=Pack(font_size=14, color="#333333")
        )
        text_box.add(label)

        del_btn = toga.Button(
            "🗑️",
            on_press=self._on_click,
            style=Pack(width=42, font_size=14)
        )

        self.add(text_box)
        self.add(del_btn)

    def _on_click(self, widget):
        self.on_delete(self)


class HelloWorld(toga.App):
    def startup(self):
        # app实例已就绪，在这里获取数据文件路径
        self.data_file = Path(self.paths.data) / "history.json"

        main_box = toga.Box(
            style=Pack(
                direction=COLUMN,
                margin=30,
                flex=1
            )
        )

        page_title = toga.Label(
            "释放日计算器",
            style=Pack(font_size=24, margin_bottom=20)
        )

        # 结果卡片，全部改用margin，移除废弃padding
        self.result_box = toga.Box(
            style=Pack(
                background_color="#f0f4ff",
                margin_bottom=20,
                margin_left=5,
                margin_right=5,
                margin=20
            )
        )
        self.result_label = toga.Label(
            "点击下方按钮生成释放日",
            style=Pack(font_size=18, color="#222222")
        )
        self.result_box.add(self.result_label)

        # 生成按钮
        btn_box = toga.Box(
            style=Pack(direction=ROW, margin_bottom=25)
        )
        gen_btn = toga.Button(
            "🔄 重新生成",
            on_press=self.on_generate,
            style=Pack(flex=1, font_size=16, height=48)
        )
        btn_box.add(gen_btn)

        history_title = toga.Label(
            "—————— 历史记录 ——————",
            style=Pack(font_size=16, margin_bottom=10)
        )

        self.history_container = toga.Box(
            style=Pack(
                background_color="#fff4f8",
                margin_left=5,
                margin_right=5,
                margin=18,
                direction=COLUMN
            )
        )
        scroll_history = toga.ScrollContainer(
            content=self.history_container,
            style=Pack(flex=1, margin_bottom=10)
        )

        main_box.add(page_title)
        main_box.add(self.result_box)
        main_box.add(btn_box)
        main_box.add(history_title)
        main_box.add(scroll_history)

        self.main_window = toga.MainWindow(title="释放日计算器")
        self.main_window.content = main_box
        self.main_window.show()

        self.history_items = []
        self.load_history()

    def load_history(self):
        if not self.data_file.exists():
            return
        try:
            with open(self.data_file, "r", encoding="utf-8") as f:
                record_list = json.load(f)
        except Exception:
            return
        for text in record_list:
            item = HistoryItem(text, on_delete=self.remove_history_item)
            self.history_items.append(item)
            self.history_container.add(item)

    def save_history(self):
        text_list = [item.record_text for item in self.history_items]
        with open(self.data_file, "w", encoding="utf-8") as f:
            json.dump(text_list, f, ensure_ascii=False, indent=2)

    def on_generate(self, widget):
        week_per = int(random.random() * 8)
        week_per = min(week_per, 7)
        releases_day = random.sample(range(1, 8), week_per)
        releases_day_sorted = sorted(releases_day)
        day_str = ", ".join(str(d) for d in releases_day_sorted)

        now_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        current_text = f"【{now_str}】\n当周可释放:{week_per}\n释放日:{day_str}"

        self.result_label.text = current_text

        item = HistoryItem(current_text, on_delete=self.remove_history_item)
        self.history_items.insert(0, item)
        self.history_container.insert(0, item)

        if len(self.history_items) > 20:
            old_item = self.history_items.pop()
            self.history_container.remove(old_item)

        self.save_history()

    def remove_history_item(self, item):
        if item in self.history_items:
            self.history_items.remove(item)
            self.history_container.remove(item)
            self.save_history()


def main():
    return HelloWorld()
