import tkinter as tk
from typing import Optional, Callable, Any
from algorithms import SortAlgorithm
from visualizer import SortVisualizer

class AnimationController:
    def __init__(self, root: tk.Tk, visualizer: SortVisualizer):
        self.root = root
        self.visualizer = visualizer
        self.algorithm: Optional[SortAlgorithm] = None
        self.is_playing = False
        self.is_paused = False
        self.is_sorted = False
        self.speed = 100
        self._after_id: Optional[str] = None
        self._step_callback: Optional[Callable] = None
        self._complete_callback: Optional[Callable] = None
        
    def set_algorithm(self, algorithm: SortAlgorithm):
        self.algorithm = algorithm
        self.is_sorted = False
        self.is_playing = False
        self.is_paused = False
        if self._after_id:
            self.root.after_cancel(self._after_id)
            self._after_id = None
            
    def set_speed(self, speed: int):
        self.speed = max(10, min(2000, speed))
        
    def set_callbacks(self, step_callback: Optional[Callable] = None, 
                       complete_callback: Optional[Callable] = None):
        self._step_callback = step_callback
        self._complete_callback = complete_callback
        
    def start(self):
        if not self.algorithm:
            return
        if self.is_sorted:
            return
            
        self.is_playing = True
        self.is_paused = False
        self._schedule_next_step()
        
    def pause(self):
        self.is_paused = True
        
    def resume(self):
        if not self.is_playing:
            return
        self.is_paused = False
        self._schedule_next_step()
        
    def stop(self):
        self.is_playing = False
        self.is_paused = False
        if self._after_id:
            self.root.after_cancel(self._after_id)
            self._after_id = None
            
    def step(self):
        if not self.algorithm or self.is_sorted:
            return
            
        step_info = self.algorithm.step()
        self.visualizer.set_data(self.algorithm.data)
        self.visualizer.update_step(step_info)
        
        if self._step_callback:
            self._step_callback(self.algorithm.get_info())
            
        if step_info is None or self.algorithm.is_sorted:
            self.is_sorted = True
            self.is_playing = False
            self.visualizer.clear_highlights()
            self.visualizer.draw()
            if self._complete_callback:
                self._complete_callback(self.algorithm.get_info())
                
    def _schedule_next_step(self):
        if not self.is_playing or self.is_paused or self.is_sorted:
            return
            
        if self._after_id:
            self.root.after_cancel(self._after_id)
            
        self._after_id = self.root.after(self.speed, self._execute_step)
        
    def _execute_step(self):
        if not self.is_playing or self.is_paused or self.is_sorted:
            return
            
        self.step()
        
        if self.is_playing and not self.is_paused and not self.is_sorted:
            self._schedule_next_step()
            
    def reset(self):
        self.stop()
        self.is_sorted = False
        if self.algorithm:
            self.visualizer.set_data(self.algorithm.data)
            self.visualizer.clear_highlights()
            self.visualizer.draw()
            
    def is_running(self):
        return self.is_playing
    
    def is_paused_status(self):
        return self.is_paused
    
    def is_complete(self):
        return self.is_sorted
