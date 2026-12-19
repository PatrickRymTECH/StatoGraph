"""StatoGraph: a small GUI that turns a CSV file into a bar or pie chart."""
from __future__ import annotations

import tkinter as tk
from pathlib import Path
from tkinter import filedialog, messagebox, ttk

import pandas as pd
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg, NavigationToolbar2Tk
from matplotlib.figure import Figure
from pandas.api.types import is_numeric_dtype

COUNT = "(count rows)"


def load_dataframe(path: Path) -> pd.DataFrame:
    """Load the CSV file at ``path`` into a DataFrame."""
    df = pd.read_csv(path)
    if df.empty:
        raise ValueError("The selected CSV file is empty and cannot be graphed.")
    return df


def draw_chart(ax, df: pd.DataFrame, kind: str, category: str, value: str) -> None:
    """Draw a bar or pie chart of ``category`` (counted, or summing ``value``) on ``ax``."""
    if value == COUNT:
        data = df[category].value_counts()
        ylabel = "Count"
    else:
        data = df.groupby(category)[value].sum()
        ylabel = f"Sum of {value}"

    if data.empty:
        raise ValueError("No data available for the selected columns.")

    if kind == "bar":
        data.sort_values(ascending=False).plot(kind="bar", ax=ax)
        ax.set_xlabel(category)
        ax.set_ylabel(ylabel)
    else:
        data.plot(kind="pie", ax=ax, autopct="%1.1f%%")
        ax.set_ylabel("")
    ax.set_title(f"{kind.title()} chart")


class App(tk.Tk):
    def __init__(self) -> None:
        super().__init__()
        self.title("StatoGraph")
        self.df: pd.DataFrame | None = None
        self.kind = tk.StringVar(value="bar")
        self.category = tk.StringVar()
        self.value = tk.StringVar()

        controls = ttk.Frame(self, padding=8)
        controls.pack(fill="x")
        ttk.Button(controls, text="Open CSV…", command=self.open_csv).pack(side="left")
        ttk.Radiobutton(controls, text="Bar", variable=self.kind, value="bar").pack(side="left", padx=(12, 0))
        ttk.Radiobutton(controls, text="Pie", variable=self.kind, value="pie").pack(side="left")
        ttk.Label(controls, text="Categories:").pack(side="left", padx=(12, 4))
        self.category_box = ttk.Combobox(controls, textvariable=self.category, state="readonly", width=15)
        self.category_box.pack(side="left")
        ttk.Label(controls, text="Values:").pack(side="left", padx=(12, 4))
        self.value_box = ttk.Combobox(controls, textvariable=self.value, state="readonly", width=15)
        self.value_box.pack(side="left")
        ttk.Button(controls, text="Draw", command=self.draw).pack(side="left", padx=(12, 0))

        self.status = ttk.Label(self, text="Open a CSV file to start.", padding=(8, 0))
        self.status.pack(fill="x")

        self.figure = Figure(figsize=(8, 5))
        self.canvas = FigureCanvasTkAgg(self.figure, master=self)
        NavigationToolbar2Tk(self.canvas, self)  # zoom and save-to-PNG buttons
        self.canvas.get_tk_widget().pack(fill="both", expand=True)

    def open_csv(self) -> None:
        filename = filedialog.askopenfilename(
            title="Select a CSV file",
            filetypes=[("CSV files", "*.csv"), ("All files", "*.*")],
        )
        if not filename:
            return
        try:
            self.df = load_dataframe(Path(filename))
        except Exception as exc:  # noqa: BLE001 - show any load error to the user
            messagebox.showerror("Cannot load file", str(exc))
            return

        columns = list(self.df.columns)
        numeric = [col for col in columns if is_numeric_dtype(self.df[col])]
        self.category_box["values"] = columns
        self.value_box["values"] = [COUNT, *numeric]
        self.category.set(columns[0])
        self.value.set(numeric[0] if numeric else COUNT)
        self.status["text"] = f"Loaded {len(self.df)} rows from '{Path(filename).name}'."

    def draw(self) -> None:
        if self.df is None:
            messagebox.showinfo("No data", "Open a CSV file first.")
            return
        self.figure.clear()
        try:
            draw_chart(self.figure.add_subplot(), self.df, self.kind.get(), self.category.get(), self.value.get())
            self.figure.tight_layout()
        except Exception as exc:  # noqa: BLE001 - show any plotting error to the user
            messagebox.showerror("Cannot draw chart", str(exc))
        self.canvas.draw()


if __name__ == "__main__":
    App().mainloop()
