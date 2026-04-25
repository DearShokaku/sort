import tkinter as tk
from typing import List, Tuple, Optional

class SortVisualizer:
    def __init__(self, canvas: tk.Canvas, width: int = 800, height: int = 400):
        self.canvas = canvas
        self.width = width
        self.height = height
        self.data: List[int] = []
        self.bar_width = 0
        self.max_value = 1
        self.colors = []
        self.highlight_indices = set()
        self.swap_indices = set()
        
    def set_data(self, data: List[int]):
        self.data = data.copy()
        if self.data:
            self.max_value = max(self.data)
            self.bar_width = max(2, (self.width - 20) // len(self.data))
        self._generate_colors()
        self.highlight_indices.clear()
        self.swap_indices.clear()
        
    def _generate_colors(self):
        n = len(self.data)
        self.colors = []
        for i in range(n):
            hue = (i / n) * 0.85
            r = int(255 * (1 - hue))
            g = int(255 * (hue * 2 if hue < 0.5 else 2 - hue * 2))
            b = int(255 * hue)
            self.colors.append(f'#{r:02x}{g:02x}{b:02x}')
            
    def set_highlight(self, indices: List[int]):
        self.highlight_indices = set(indices)
        
    def set_swap(self, indices: List[int]):
        self.swap_indices = set(indices)
        
    def clear_highlights(self):
        self.highlight_indices.clear()
        self.swap_indices.clear()
        
    def draw(self):
        self.canvas.delete('all')
        
        if not self.data:
            return
            
        padding = 10
        available_height = self.height - 2 * padding
        
        for i, value in enumerate(self.data):
            x1 = padding + i * self.bar_width
            x2 = x1 + self.bar_width - 1
            
            normalized_value = value / self.max_value if self.max_value > 0 else 0
            bar_height = int(normalized_value * (available_height - 20))
            
            y1 = self.height - padding - bar_height
            y2 = self.height - padding
            
            if i in self.swap_indices:
                color = '#FF6B6B'
            elif i in self.highlight_indices:
                color = '#FFD93D'
            else:
                color = self.colors[i] if i < len(self.colors) else '#4ECDC4'
                
            self.canvas.create_rectangle(
                x1, y1, x2, y2,
                fill=color,
                outline=color,
                tags='bar'
            )
            
            if self.bar_width > 20:
                self.canvas.create_text(
                    x1 + (self.bar_width - 1) // 2,
                    y1 - 10,
                    text=str(value),
                    font=('Arial', 8),
                    fill='#333333'
                )
            
        self.canvas.update()
        
    def update_step(self, step_info: Optional[dict]):
        self.clear_highlights()
        if step_info:
            if 'compare' in step_info:
                self.set_highlight(step_info['compare'])
            if 'swap' in step_info:
                self.set_swap(step_info['swap'])
        self.draw()
