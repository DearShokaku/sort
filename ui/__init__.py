import tkinter as tk
from tkinter import ttk, messagebox
import random
from typing import List, Type

from algorithms import (
    SortAlgorithm,
    BubbleSort,
    SelectionSort,
    InsertionSort,
    QuickSort,
    MergeSort
)
from visualizer import SortVisualizer
from animation import AnimationController

class SortVisualizerApp:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("排序算法可视化演示")
        self.root.geometry("1000x700")
        self.root.resizable(True, True)
        self.root.configure(bg='#f0f0f0')
        
        self.current_algorithm: Type[SortAlgorithm] = BubbleSort
        self.algorithm_instance: SortAlgorithm = None
        self.data: List[int] = []
        self.array_size = 30
        self.min_value = 10
        self.max_value = 100
        
        self._setup_ui()
        self._generate_random_data()
        self._init_algorithm()
        
    def _setup_ui(self):
        self._create_menu_bar()
        self._create_control_panel()
        self._create_canvas()
        self._create_info_panel()
        
    def _create_menu_bar(self):
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        
        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="文件", menu=file_menu)
        file_menu.add_command(label="重置", command=self._reset)
        file_menu.add_separator()
        file_menu.add_command(label="退出", command=self.root.quit)
        
        help_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="帮助", menu=help_menu)
        help_menu.add_command(label="关于", command=self._show_about)
        
    def _create_control_panel(self):
        control_frame = ttk.LabelFrame(self.root, text="控制面板", padding="10")
        control_frame.pack(fill=tk.X, padx=10, pady=5)
        
        row1 = ttk.Frame(control_frame)
        row1.pack(fill=tk.X, pady=5)
        
        ttk.Label(row1, text="排序算法:").pack(side=tk.LEFT, padx=5)
        self.algorithm_var = tk.StringVar(value="冒泡排序")
        algorithm_combo = ttk.Combobox(
            row1, 
            textvariable=self.algorithm_var,
            values=["冒泡排序", "选择排序", "插入排序", "快速排序", "归并排序"],
            state="readonly",
            width=12
        )
        algorithm_combo.pack(side=tk.LEFT, padx=5)
        algorithm_combo.bind('<<ComboboxSelected>>', self._on_algorithm_change)
        
        ttk.Label(row1, text="数组大小:").pack(side=tk.LEFT, padx=5)
        self.size_var = tk.IntVar(value=30)
        size_spinbox = ttk.Spinbox(
            row1,
            from_=5,
            to=100,
            textvariable=self.size_var,
            width=8,
            command=self._on_size_change
        )
        size_spinbox.pack(side=tk.LEFT, padx=5)
        
        ttk.Label(row1, text="动画速度:").pack(side=tk.LEFT, padx=5)
        self.speed_var = tk.IntVar(value=100)
        speed_scale = ttk.Scale(
            row1,
            from_=10,
            to=1000,
            variable=self.speed_var,
            orient=tk.HORIZONTAL,
            length=150,
            command=self._on_speed_change
        )
        speed_scale.pack(side=tk.LEFT, padx=5)
        
        self.speed_label = ttk.Label(row1, text="100ms")
        self.speed_label.pack(side=tk.LEFT, padx=5)
        
        row2 = ttk.Frame(control_frame)
        row2.pack(fill=tk.X, pady=5)
        
        ttk.Button(row2, text="生成随机数组", command=self._generate_random_data).pack(side=tk.LEFT, padx=5)
        ttk.Button(row2, text="生成逆序数组", command=self._generate_reverse_data).pack(side=tk.LEFT, padx=5)
        ttk.Button(row2, text="生成几乎有序数组", command=self._generate_nearly_sorted_data).pack(side=tk.LEFT, padx=5)
        
        row3 = ttk.Frame(control_frame)
        row3.pack(fill=tk.X, pady=5)
        
        self.play_button = ttk.Button(row3, text="播放", command=self._play)
        self.play_button.pack(side=tk.LEFT, padx=5)
        
        self.pause_button = ttk.Button(row3, text="暂停", command=self._pause, state=tk.DISABLED)
        self.pause_button.pack(side=tk.LEFT, padx=5)
        
        self.step_button = ttk.Button(row3, text="单步", command=self._step)
        self.step_button.pack(side=tk.LEFT, padx=5)
        
        self.reset_button = ttk.Button(row3, text="重置", command=self._reset)
        self.reset_button.pack(side=tk.LEFT, padx=5)
        
    def _create_canvas(self):
        canvas_frame = ttk.LabelFrame(self.root, text="可视化区域", padding="10")
        canvas_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        self.canvas = tk.Canvas(
            canvas_frame,
            bg='white',
            highlightthickness=0
        )
        self.canvas.pack(fill=tk.BOTH, expand=True)
        
        self.visualizer = SortVisualizer(self.canvas, width=800, height=400)
        self.controller = AnimationController(self.root, self.visualizer)
        self.controller.set_callbacks(
            step_callback=self._on_step_update,
            complete_callback=self._on_complete
        )
        
    def _create_info_panel(self):
        info_frame = ttk.LabelFrame(self.root, text="算法信息", padding="10")
        info_frame.pack(fill=tk.X, padx=10, pady=5)
        
        row1 = ttk.Frame(info_frame)
        row1.pack(fill=tk.X, pady=2)
        
        ttk.Label(row1, text="当前算法:").pack(side=tk.LEFT, padx=5)
        self.algorithm_name_label = ttk.Label(row1, text="冒泡排序", font=('Arial', 10, 'bold'))
        self.algorithm_name_label.pack(side=tk.LEFT, padx=5)
        
        ttk.Label(row1, text="时间复杂度:").pack(side=tk.LEFT, padx=5)
        self.time_complexity_label = ttk.Label(row1, text="O(n²)", font=('Arial', 10, 'bold'))
        self.time_complexity_label.pack(side=tk.LEFT, padx=5)
        
        ttk.Label(row1, text="空间复杂度:").pack(side=tk.LEFT, padx=5)
        self.space_complexity_label = ttk.Label(row1, text="O(1)", font=('Arial', 10, 'bold'))
        self.space_complexity_label.pack(side=tk.LEFT, padx=5)
        
        row2 = ttk.Frame(info_frame)
        row2.pack(fill=tk.X, pady=2)
        
        ttk.Label(row2, text="比较次数:").pack(side=tk.LEFT, padx=5)
        self.comparisons_label = ttk.Label(row2, text="0", font=('Arial', 12, 'bold'), foreground='#2196F3')
        self.comparisons_label.pack(side=tk.LEFT, padx=5)
        
        ttk.Label(row2, text="交换次数:").pack(side=tk.LEFT, padx=5)
        self.swaps_label = ttk.Label(row2, text="0", font=('Arial', 12, 'bold'), foreground='#F44336')
        self.swaps_label.pack(side=tk.LEFT, padx=5)
        
        ttk.Label(row2, text="状态:").pack(side=tk.LEFT, padx=5)
        self.status_label = ttk.Label(row2, text="就绪", font=('Arial', 10, 'bold'), foreground='#4CAF50')
        self.status_label.pack(side=tk.LEFT, padx=5)
        
    def _generate_random_data(self):
        self.array_size = self.size_var.get()
        self.data = [random.randint(self.min_value, self.max_value) for _ in range(self.array_size)]
        self._reset_visualization()
        
    def _generate_reverse_data(self):
        self.array_size = self.size_var.get()
        self.data = list(range(self.max_value, self.max_value - self.array_size, -1))
        self._reset_visualization()
        
    def _generate_nearly_sorted_data(self):
        self.array_size = self.size_var.get()
        self.data = list(range(self.min_value, self.min_value + self.array_size))
        num_swaps = max(1, self.array_size // 10)
        for _ in range(num_swaps):
            i = random.randint(0, self.array_size - 1)
            j = random.randint(0, self.array_size - 1)
            self.data[i], self.data[j] = self.data[j], self.data[i]
        self._reset_visualization()
        
    def _reset_visualization(self):
        self._init_algorithm()
        self.visualizer.set_data(self.data)
        self.visualizer.clear_highlights()
        self.visualizer.draw()
        self._update_info_labels()
        
    def _init_algorithm(self):
        if self.algorithm_instance:
            self.controller.stop()
        self.algorithm_instance = self.current_algorithm(self.data.copy())
        self.controller.set_algorithm(self.algorithm_instance)
        self._update_info_labels()
        
    def _on_algorithm_change(self, event=None):
        algorithm_map = {
            "冒泡排序": BubbleSort,
            "选择排序": SelectionSort,
            "插入排序": InsertionSort,
            "快速排序": QuickSort,
            "归并排序": MergeSort
        }
        self.current_algorithm = algorithm_map.get(self.algorithm_var.get(), BubbleSort)
        self._reset_visualization()
        
    def _on_size_change(self):
        pass
        
    def _on_speed_change(self, value):
        speed = int(float(value))
        self.speed_label.config(text=f"{speed}ms")
        self.controller.set_speed(speed)
        
    def _play(self):
        if self.controller.is_paused_status():
            self.controller.resume()
            self._update_ui_state("playing")
        elif not self.controller.is_running():
            self.controller.set_speed(self.speed_var.get())
            self.controller.start()
            self._update_ui_state("playing")
            
    def _pause(self):
        if self.controller.is_running():
            self.controller.pause()
            self._update_ui_state("paused")
            
    def _step(self):
        if not self.controller.is_complete():
            self.controller.step()
            self._update_ui_state("stepping")
            
    def _reset(self):
        self.controller.reset()
        self._init_algorithm()
        self.visualizer.set_data(self.data)
        self.visualizer.clear_highlights()
        self.visualizer.draw()
        self._update_ui_state("ready")
        self._update_info_labels()
        
    def _on_step_update(self, info):
        self._update_info_labels(info)
        
    def _on_complete(self, info):
        self._update_info_labels(info)
        self._update_ui_state("complete")
        
    def _update_info_labels(self, info=None):
        if info is None and self.algorithm_instance:
            info = self.algorithm_instance.get_info()
            
        if info:
            self.algorithm_name_label.config(text=info.get('name', '未知'))
            self.time_complexity_label.config(text=info.get('time_complexity', '未知'))
            self.space_complexity_label.config(text=info.get('space_complexity', '未知'))
            self.comparisons_label.config(text=str(info.get('comparisons', 0)))
            self.swaps_label.config(text=str(info.get('swaps', 0)))
            
    def _update_ui_state(self, state):
        if state == "playing":
            self.play_button.config(state=tk.DISABLED)
            self.pause_button.config(state=tk.NORMAL)
            self.step_button.config(state=tk.DISABLED)
            self.status_label.config(text="运行中", foreground='#FF9800')
        elif state == "paused":
            self.play_button.config(state=tk.NORMAL, text="继续")
            self.pause_button.config(state=tk.DISABLED)
            self.step_button.config(state=tk.NORMAL)
            self.status_label.config(text="已暂停", foreground='#9C27B0')
        elif state == "stepping":
            self.play_button.config(state=tk.NORMAL)
            self.pause_button.config(state=tk.DISABLED)
            self.step_button.config(state=tk.NORMAL)
            self.status_label.config(text="单步模式", foreground='#3F51B5')
        elif state == "complete":
            self.play_button.config(state=tk.DISABLED)
            self.pause_button.config(state=tk.DISABLED)
            self.step_button.config(state=tk.DISABLED)
            self.status_label.config(text="排序完成!", foreground='#4CAF50')
        else:
            self.play_button.config(state=tk.NORMAL, text="播放")
            self.pause_button.config(state=tk.DISABLED)
            self.step_button.config(state=tk.NORMAL)
            self.status_label.config(text="就绪", foreground='#4CAF50')
            
    def _show_about(self):
        messagebox.showinfo(
            "关于",
            "排序算法可视化演示 v1.0\n\n"
            "支持算法:\n"
            "• 冒泡排序 (已优化: 提前终止)\n"
            "• 选择排序\n"
            "• 插入排序\n"
            "• 快速排序\n"
            "• 归并排序\n\n"
            "功能:\n"
            "• 动画播放/暂停/单步\n"
            "• 实时显示比较次数和交换次数\n"
            "• 显示时间复杂度和空间复杂度"
        )
        
    def run(self):
        self.root.mainloop()
