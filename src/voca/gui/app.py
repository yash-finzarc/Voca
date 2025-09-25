from __future__ import annotations

import threading
import tkinter as tk
from tkinter import ttk

from src.voca.config import Config
from src.voca.orchestrator import VocaOrchestrator


class VocaApp:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Voca")
        self.root.geometry("820x600")

        self.log_text = None

        self.orchestrator = VocaOrchestrator(on_log=self.append_log)

        self._build_ui()

    def _build_ui(self):
        frm = ttk.Frame(self.root)
        frm.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        # Controls
        ctrl_row = ttk.Frame(frm)
        ctrl_row.pack(fill=tk.X, pady=5)
        ttk.Button(ctrl_row, text="Start Continuous Call", command=self.start_continuous_call).pack(side=tk.LEFT, padx=6)
        ttk.Button(ctrl_row, text="Stop", command=self.stop_continuous_call).pack(side=tk.LEFT)

        # Logs
        log_lbl = ttk.Label(frm, text="Logs")
        log_lbl.pack(anchor=tk.W)
        self.log_text = tk.Text(frm, height=24)
        self.log_text.pack(fill=tk.BOTH, expand=True)

    def append_log(self, msg: str):
        self.log_text.insert(tk.END, msg + "\n")
        self.log_text.see(tk.END)

    def start_one_minute_call(self):
        def _worker():
            try:
                self.orchestrator.run_one_minute_interaction(duration_sec=30)
            except Exception as e:
                self.append_log(f"Call failed: {e}")
        threading.Thread(target=_worker, daemon=True).start()

    def start_continuous_call(self):
        def _worker():
            try:
                self.orchestrator.run_continuous_vad_loop()
            except Exception as e:
                self.append_log(f"Call failed: {e}")
        threading.Thread(target=_worker, daemon=True).start()

    def stop_continuous_call(self):
        setattr(self.orchestrator, "_vad_stop", True)

    def run(self):
        self.root.mainloop()


