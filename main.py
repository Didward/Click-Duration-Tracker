import tkinter as tk
from tkinter import ttk
import time
import threading
from pynput import mouse
import sys

class MouseTimerGUI:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Mouse Button Timer")
        self.root.geometry("300x150")
        self.root.attributes('-topmost', True)  # Always on top
        self.root.resizable(False, False)
        
        # Timer variables
        self.start_time = None
        self.is_timing = False
        self.elapsed_time = 0.0
        
        # GUI setup
        self.setup_gui()
        
        # Mouse listener
        self.listener = mouse.Listener(
            on_click=self.on_click
        )
        self.listener.start()
        
        # Update timer display
        self.update_display()
        
    def setup_gui(self):
        # Main frame
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Title label
        title_label = ttk.Label(main_frame, text="Mouse Button Timer", 
                               font=("Arial", 14, "bold"))
        title_label.grid(row=0, column=0, columnspan=2, pady=(0, 10))
        
        # Status label
        self.status_label = ttk.Label(main_frame, text="Ready", 
                                     font=("Arial", 10))
        self.status_label.grid(row=1, column=0, columnspan=2, pady=(0, 5))
        
        # Timer display
        self.timer_label = ttk.Label(main_frame, text="0.000s", 
                                    font=("Courier", 20, "bold"),
                                    foreground="blue")
        self.timer_label.grid(row=2, column=0, columnspan=2, pady=(5, 10))
        
        # Reset button
        self.reset_button = ttk.Button(main_frame, text="Reset", 
                                      command=self.reset_timer)
        self.reset_button.grid(row=3, column=0, padx=(0, 5), sticky=tk.W)
        
        # Exit button
        self.exit_button = ttk.Button(main_frame, text="Exit", 
                                     command=self.exit_app)
        self.exit_button.grid(row=3, column=1, padx=(5, 0), sticky=tk.E)
        
        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        
    def on_click(self, x, y, button, pressed):
        if button == mouse.Button.left:
            if pressed:
                # Mouse button down - start timer
                self.start_timer()
            else:
                # Mouse button up - stop timer
                self.stop_timer()
    
    def start_timer(self):
        if not self.is_timing:
            self.start_time = time.time()
            self.is_timing = True
            self.status_label.config(text="Timing... (Left button held)")
            self.timer_label.config(foreground="red")
    
    def stop_timer(self):
        if self.is_timing:
            end_time = time.time()
            self.elapsed_time = end_time - self.start_time
            self.is_timing = False
            self.status_label.config(text="Stopped")
            self.timer_label.config(foreground="green")
    
    def reset_timer(self):
        self.elapsed_time = 0.0
        self.is_timing = False
        self.start_time = None
        self.status_label.config(text="Ready")
        self.timer_label.config(text="0.000s", foreground="blue")
    
    def update_display(self):
        if self.is_timing and self.start_time:
            current_time = time.time() - self.start_time
            self.timer_label.config(text=f"{current_time:.3f}s")
        elif not self.is_timing and self.elapsed_time > 0:
            self.timer_label.config(text=f"{self.elapsed_time:.3f}s")
        
        # Schedule next update
        self.root.after(10, self.update_display)
    
    def exit_app(self):
        self.listener.stop()
        self.root.quit()
        self.root.destroy()
        sys.exit()
    
    def run(self):
        # Handle window close event
        self.root.protocol("WM_DELETE_WINDOW", self.exit_app)
        self.root.mainloop()

if __name__ == "__main__":
    try:
        app = MouseTimerGUI()
        app.run()
    except KeyboardInterrupt:
        print("\nApplication interrupted by user")
        sys.exit()