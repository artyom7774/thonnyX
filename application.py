from tkinter import colorchooser, messagebox, ttk
import tkinter as tk

import subprocess
import threading
import tempfile
import queue
import copy
import sys
import ast
import os
import re


try:
    from thonny import get_workbench

    from thonny.languages import tr

except ImportError:
    get_workbench = None

    def tr(text):
        return text


CONTAINER_TYPES = {"Frame", "LabelFrame"}

COMMAND_CAPABLE_WIDGETS = {"Button", "Checkbutton", "Radiobutton", "Scale", "Spinbox"}

WIDGET_EVENT_ITEMS = {
    "Button": [
        ("command", "command — Нажатие кнопки"),
    ],
    "Checkbutton": [
        ("command", "command — Переключение флажка"),
    ],
    "Radiobutton": [
        ("command", "command — Выбор переключателя"),
    ],
    "Scale": [
        ("command", "command — Изменение значения ползунка"),
    ],
    "Spinbox": [
        ("command", "command — Нажатие стрелок вверх/вниз"),
        ("<<Increment>>", "<<Increment>> — Увеличение значения"),
        ("<<Decrement>>", "<<Decrement>> — Уменьшение значения"),
        ("<Return>", "<Return> — Подтверждение ввода клавишей Enter"),
    ],
    "Combobox": [
        ("<<ComboboxSelected>>", "<<ComboboxSelected>> — Выбор элемента из списка"),
        ("<Return>", "<Return> — Подтверждение ввода клавишей Enter"),
    ],
    "Listbox": [
        ("<<ListboxSelect>>", "<<ListboxSelect>> — Выбор элемента в списке"),
        ("<Double-Button-1>", "<Double-Button-1> — Двойной клик по элементу"),
    ],
    "Entry": [
        ("<Return>", "<Return> — Подтверждение ввода"),
        ("<KeyRelease>", "<KeyRelease> — Изменение текста"),
        ("<FocusOut>", "<FocusOut> — Завершение ввода"),
    ],
    "Text": [
        ("<<Modified>>", "<<Modified>> — Изменение текста"),
        ("<<Selection>>", "<<Selection>> — Изменение выделения текста"),
        ("<KeyRelease>", "<KeyRelease> — Ввод с клавиатуры"),
    ],
    "Canvas": [
        ("<Button-1>", "<Button-1> — Клик ЛКМ по холсту"),
        ("<B1-Motion>", "<B1-Motion> — Перемещение с зажатой ЛКМ"),
        ("<ButtonRelease-1>", "<ButtonRelease-1> — Отпускание ЛКМ"),
        ("<Configure>", "<Configure> — Изменение размеров холста"),
    ],
    "Label": [
        ("<Button-1>", "<Button-1> — Клик по надписи"),
        ("<Double-Button-1>", "<Double-Button-1> — Двойной клик по надписи"),
    ],
    "Frame": [
        ("<Configure>", "<Configure> — Изменение размеров контейнера"),
        ("<Button-1>", "<Button-1> — Клик по области контейнера"),
    ],
    "LabelFrame": [
        ("<Configure>", "<Configure> — Изменение размеров рамки"),
        ("<Button-1>", "<Button-1> — Клик по области рамки"),
    ],
    "Progressbar": [
        ("<Button-1>", "<Button-1> — Клик по индикатору"),
        ("<Configure>", "<Configure> — Изменение размеров индикатора"),
    ],
}

COMMON_EVENT_ITEMS = [
    ("<Button-1>", "<Button-1> — Клик левой кнопкой мыши"),
    ("<Double-Button-1>", "<Double-Button-1> — Двойной клик левой кнопкой"),
    ("<ButtonRelease-1>", "<ButtonRelease-1> — Отпускание левой кнопки мыши"),
    ("<Button-3>", "<Button-3> — Клик правой кнопкой мыши"),
    ("<Return>", "<Return> — Нажатие Enter"),
    ("<Key>", "<Key> — Нажатие любой клавиши"),
    ("<KeyRelease>", "<KeyRelease> — Отпускание клавиши"),
    ("<FocusIn>", "<FocusIn> — Получение фокуса"),
    ("<FocusOut>", "<FocusOut> — Потеря фокуса"),
    ("<Enter>", "<Enter> — Наведение курсора"),
    ("<Leave>", "<Leave> — Уход курсора"),
    ("<Motion>", "<Motion> — Движение курсора"),
    ("<Configure>", "<Configure> — Изменение размера или положения"),
]

_ALL_EVENT_ITEMS = [("", "(нет)")] + COMMON_EVENT_ITEMS + [
    item for items in WIDGET_EVENT_ITEMS.values() for item in items
]

_EVENT_TO_DISPLAY = {code: label for code, label in _ALL_EVENT_ITEMS}
_DISPLAY_TO_EVENT = {label: code for code, label in _ALL_EVENT_ITEMS}

RELIEF_OPTIONS = ["flat", "raised", "sunken", "groove", "ridge", "solid"]

FONT_FAMILIES = [
    "Segoe UI",
    "Arial",
    "Tahoma",
    "Verdana",
    "Consolas",
    "Courier New",
    "Times New Roman",
]

WIDGET_SPECS = {
    "Label": {
        "cls": tk.Label,
        "code_cls": "tk.Label",
        "width": 120,
        "height": 28,
        "defaults": {
            "text": "Label",
            "fg": "#000000",
            "bg": "#f0f0f0",
            "family": "Segoe UI",
            "size": 10,
            "bold": False,
            "relief": "flat",
            "borderwidth": 0,
        },
        "props": [
            "text", "fg", "bg", "family", "size", "bold",
            "relief", "borderwidth",
            "event", "function",
        ],
    },
    "Button": {
        "cls": tk.Button,
        "code_cls": "tk.Button",
        "width": 110,
        "height": 32,
        "defaults": {
            "text": "Button",
            "fg": "#000000",
            "bg": "#e1e1e1",
            "family": "Segoe UI",
            "size": 10,
            "bold": False,
            "relief": "raised",
            "borderwidth": 1,
        },
        "props": [
            "text", "fg", "bg", "family", "size", "bold",
            "relief", "borderwidth",
            "event", "function",
        ],
    },
    "Entry": {
        "cls": tk.Entry,
        "code_cls": "tk.Entry",
        "width": 150,
        "height": 28,
        "defaults": {
            "text": "",
            "fg": "#000000",
            "bg": "#ffffff",
            "family": "Segoe UI",
            "size": 10,
            "bold": False,
            "relief": "sunken",
            "borderwidth": 1,
        },
        "props": [
            "text", "fg", "bg", "family", "size", "bold",
            "relief", "borderwidth",
            "event", "function",
        ],
    },
    "Text": {
        "cls": tk.Text,
        "code_cls": "tk.Text",
        "width": 200,
        "height": 100,
        "defaults": {
            "text": "",
            "fg": "#000000",
            "bg": "#ffffff",
            "family": "Consolas",
            "size": 10,
            "bold": False,
            "relief": "sunken",
            "borderwidth": 1,
        },
        "props": [
            "text", "fg", "bg", "family", "size", "bold",
            "relief", "borderwidth",
            "event", "function",
        ],
    },
    "Checkbutton": {
        "cls": tk.Checkbutton,
        "code_cls": "tk.Checkbutton",
        "width": 130,
        "height": 26,
        "defaults": {
            "text": "Checkbutton",
            "fg": "#000000",
            "bg": "#f0f0f0",
            "family": "Segoe UI",
            "size": 10,
            "bold": False,
        },
        "props": [
            "text", "fg", "bg", "family", "size", "bold",
            "event", "function",
        ],
    },
    "Radiobutton": {
        "cls": tk.Frame,
        "code_cls": "tk.Frame",
        "width": 140,
        "height": 80,
        "defaults": {
            "values": "Option 1, Option 2, Option 3",
            "selected": "Option 1",
            "orient": "vertical",
            "fg": "#000000",
            "bg": "#f0f0f0",
            "family": "Segoe UI",
            "size": 10,
            "bold": False,
        },
        "props": [
            "values", "selected", "orient", "fg", "bg", "family", "size", "bold",
            "event", "function",
        ],
    },
    "Listbox": {
        "cls": tk.Listbox,
        "code_cls": "tk.Listbox",
        "width": 150,
        "height": 100,
        "defaults": {
            "fg": "#000000",
            "bg": "#ffffff",
            "family": "Segoe UI",
            "size": 10,
            "bold": False,
            "relief": "sunken",
            "borderwidth": 1,
        },
        "props": [
            "fg", "bg", "family", "size", "bold",
            "relief", "borderwidth",
            "event", "function",
        ],
    },
    "Scale": {
        "cls": tk.Scale,
        "code_cls": "tk.Scale",
        "width": 160,
        "height": 42,
        "defaults": {
            "fg": "#000000",
            "bg": "#f0f0f0",
            "from_": 0,
            "to": 100,
            "orient": "horizontal",
        },
        "props": [
            "fg", "bg", "from_", "to", "orient",
            "event", "function",
        ],
    },
    "Spinbox": {
        "cls": tk.Spinbox,
        "code_cls": "tk.Spinbox",
        "width": 120,
        "height": 28,
        "defaults": {
            "fg": "#000000",
            "bg": "#ffffff",
            "family": "Segoe UI",
            "size": 10,
            "bold": False,
            "from_": 0,
            "to": 100,
            "relief": "sunken",
            "borderwidth": 1,
        },
        "props": [
            "fg", "bg", "family", "size", "bold",
            "from_", "to", "relief", "borderwidth",
            "event", "function",
        ],
    },
    "Frame": {
        "cls": tk.Frame,
        "code_cls": "tk.Frame",
        "width": 220,
        "height": 150,
        "defaults": {
            "bg": "#e8e8e8",
            "relief": "groove",
            "borderwidth": 1,
        },
        "props": [
            "bg", "relief", "borderwidth",
            "event", "function",
        ],
    },
    "LabelFrame": {
        "cls": tk.LabelFrame,
        "code_cls": "tk.LabelFrame",
        "width": 220,
        "height": 150,
        "defaults": {
            "text": "Group",
            "fg": "#000000",
            "bg": "#f0f0f0",
            "family": "Segoe UI",
            "size": 10,
            "bold": False,
            "relief": "groove",
            "borderwidth": 2,
        },
        "props": [
            "text", "fg", "bg", "family", "size", "bold",
            "relief", "borderwidth",
            "event", "function",
        ],
    },
    "Canvas": {
        "cls": tk.Canvas,
        "code_cls": "tk.Canvas",
        "width": 200,
        "height": 140,
        "defaults": {
            "bg": "#ffffff",
            "relief": "sunken",
            "borderwidth": 1,
        },
        "props": [
            "bg", "relief", "borderwidth",
            "event", "function",
        ],
    },
    "Combobox": {
        "cls": ttk.Combobox,
        "code_cls": "ttk.Combobox",
        "width": 150,
        "height": 28,
        "defaults": {
            "values": "Option 1, Option 2, Option 3",
            "state": "readonly",
        },
        "props": ["values", "state", "event", "function"],
    },
    "Progressbar": {
        "cls": ttk.Progressbar,
        "code_cls": "ttk.Progressbar",
        "width": 170,
        "height": 24,
        "defaults": {"orient": "horizontal", "mode": "determinate", "value": 45},
        "props": ["orient", "mode", "value", "event", "function"],
    },
}


class ApplicationEditor(ttk.Frame):
    def __init__(self, master=None):
        super().__init__(master)

        self.root_props = {
            "title": "My Application",
            "width": 400,
            "height": 580,
            "bg": "#f0f0f0",
        }

        self.widgets = {}
        self._widget_order = []

        self._id_counter = 0
        self._selected_id = None

        self._handles = []
        self._handle_map = {}
        self._handles_for_id = None

        self.grid_enabled = tk.BooleanVar(value=True)
        self.grid_size = tk.IntVar(value=10)

        self._updating_tree = False

        self._inspector_vars = {}
        self._inspector_entries = {}

        self._pending_commit = None

        self._last_inspector_width = -1
        self._last_inspector_bbox = None

        self._inspector_scroll_job = None

        self._drag_state = None
        self._palette_drag = None

        self._undo_stack = []
        self._redo_stack = []

        self._restoring_undo = False

        self._is_exporting = False

        self._running_procs = []
        self._poll_job = None

        self._build_ui()

        self._bind_shortcuts()
        self._apply_root_props()
        self._rebuild_tree()
        self._select_widget("root")
        self._auto_export_to_editor()

    def _get_workbench_safe(self):
        if get_workbench is None:
            return None

        try:
            return get_workbench()

        except Exception:
            return None

    def _get_python_executable(self):
        wb = self._get_workbench_safe()

        if wb is not None:
            try:
                from thonny import get_runner

                runner = get_runner()

                if runner is not None:
                    proxy = runner.get_backend_proxy()

                    if proxy is not None and hasattr(proxy, "get_target_executable"):
                        exe = proxy.get_target_executable()

                        if exe and os.path.exists(exe):
                            return exe

            except Exception:
                pass

        exe = sys.executable or "python"

        if os.name == "nt":
            low = exe.lower()

            if low.endswith("pythonw.exe"):
                candidate = exe[:-5] + ".exe"

                if os.path.exists(candidate):
                    return candidate

            elif low.endswith("thonny.exe"):
                cand = os.path.join(os.path.dirname(exe), "python.exe")

                if os.path.exists(cand):
                    return cand

        return exe

    def _build_ui(self):
        self.columnconfigure(0, weight=0)
        self.columnconfigure(1, weight=1)
        self.columnconfigure(2, weight=0)

        self.rowconfigure(1, weight=1)

        toolbar = ttk.Frame(self, padding=(6, 4))
        toolbar.grid(row=0, column=0, columnspan=3, sticky="ew")

        ttk.Checkbutton(
            toolbar,
            text="Сетка",
            variable=self.grid_enabled,
            command=self._draw_grid,
        ).pack(side="left", anchor="center", padx=(0, 4))

        grid_spin = ttk.Spinbox(
            toolbar,
            from_=5,
            to=50,
            increment=5,
            width=4,
            textvariable=self.grid_size,
            command=self._draw_grid,
        )
        grid_spin.pack(side="left", anchor="center", padx=(0, 10), pady=(2, 0), ipady=1)
        grid_spin.bind("<Return>", lambda _e: self._draw_grid())
        grid_spin.bind("<FocusOut>", lambda _e: self._draw_grid())

        ttk.Button(
            toolbar, text="↶ Отмена", width=10, command=self._undo
        ).pack(side="left", anchor="center", padx=2)
        ttk.Button(
            toolbar, text="Дублировать", width=12, command=self._duplicate_selected
        ).pack(side="left", anchor="center", padx=2)
        ttk.Button(
            toolbar, text="Удалить", width=9, command=self._delete_selected
        ).pack(side="left", anchor="center", padx=2)

        ttk.Button(
            toolbar,
            text="Предпросмотр",
            width=16,
            command=self._preview_ui,
        ).pack(side="right", anchor="center", padx=(4, 0))

        ttk.Button(
            toolbar,
            text="▶ Запуск",
            width=13,
            command=self._run_exported_code,
        ).pack(side="right", anchor="center", padx=4)

        self.left_palette = ttk.Frame(self, width=180)
        self.left_palette.grid(row=1, column=0, sticky="ns")
        self.left_palette.grid_propagate(False)

        self._build_palette_panel(self.left_palette)

        self.center_panel = ttk.Frame(self)
        self.center_panel.grid(row=1, column=1, sticky="nsew")

        self._build_center_panel(self.center_panel)

        self.right_panel = ttk.Frame(self, width=320)
        self.right_panel.grid(row=1, column=2, sticky="ns")
        self.right_panel.grid_propagate(False)

        self._build_right_panel(self.right_panel)

        self.bind("<Destroy>", self._on_destroy)

    def _build_right_panel(self, parent):
        parent.rowconfigure(0, weight=1)
        parent.columnconfigure(0, weight=1)

        right_split = tk.PanedWindow(
            parent,
            orient=tk.VERTICAL,
            sashwidth=5,
            sashrelief=tk.FLAT,
            bg="#d0d0d0",
            bd=0,
        )
        right_split.grid(row=0, column=0, sticky="nsew")

        tree_frame = ttk.LabelFrame(right_split, text="Иерархия", padding=4)
        tree_frame.rowconfigure(0, weight=1)
        tree_frame.columnconfigure(0, weight=1)

        self.tree = ttk.Treeview(tree_frame, show="tree", selectmode="browse", height=6)

        tree_ysb = ttk.Scrollbar(
            tree_frame, orient="vertical", command=self.tree.yview
        )

        self.tree.configure(yscrollcommand=tree_ysb.set)
        self.tree.grid(row=0, column=0, sticky="nsew")
        tree_ysb.grid(row=0, column=1, sticky="ns")

        self.tree.bind("<<TreeviewSelect>>", self._on_tree_select)

        insp_outer = ttk.LabelFrame(right_split, text="Свойства", padding=4)
        insp_outer.rowconfigure(0, weight=1)
        insp_outer.columnconfigure(0, weight=1)

        self.inspector_canvas = tk.Canvas(
            insp_outer, highlightthickness=0, bd=0
        )

        insp_ysb = ttk.Scrollbar(
            insp_outer, orient="vertical", command=self.inspector_canvas.yview
        )

        self.inspector_canvas.configure(yscrollcommand=insp_ysb.set)
        self.inspector_canvas.grid(row=0, column=0, sticky="nsew")
        insp_ysb.grid(row=0, column=1, sticky="ns")

        self.inspector_inner = ttk.Frame(self.inspector_canvas, padding=(2, 2))
        self.inspector_win_id = self.inspector_canvas.create_window(
            (0, 0), window=self.inspector_inner, anchor="nw"
        )

        self.inspector_canvas.bind("<Configure>", self._on_inspector_canvas_configure)
        self.inspector_inner.bind("<Configure>", self._on_inspector_inner_configure)

        right_split.add(tree_frame, minsize=120, height=160)
        right_split.add(insp_outer, minsize=220)

    def _build_center_panel(self, parent):
        parent.rowconfigure(0, weight=1)
        parent.columnconfigure(0, weight=1)

        self.workspace_canvas = tk.Canvas(
            parent,
            bg="#d6d9df",
            highlightthickness=0,
            bd=0,
        )

        ws_ysb = ttk.Scrollbar(
            parent, orient="vertical", command=self.workspace_canvas.yview
        )

        ws_xsb = ttk.Scrollbar(
            parent, orient="horizontal", command=self.workspace_canvas.xview
        )

        self.workspace_canvas.configure(
            yscrollcommand=ws_ysb.set, xscrollcommand=ws_xsb.set
        )

        self.workspace_canvas.grid(row=0, column=0, sticky="nsew")

        ws_ysb.grid(row=0, column=1, sticky="ns")
        ws_xsb.grid(row=1, column=0, sticky="ew")

        self.root_form = tk.Frame(
            self.workspace_canvas,
            bg=self.root_props["bg"],
            width=self.root_props["width"],
            height=self.root_props["height"],
            highlightbackground="#808080",
            highlightthickness=1,
        )

        self.root_form.pack_propagate(False)

        self.root_form_win = self.workspace_canvas.create_window(
            (24, 24), window=self.root_form, anchor="nw"
        )

        self.workspace_canvas.bind("<Configure>", self._update_workspace_layout)
        self.workspace_canvas.bind("<Button-1>", self._on_workspace_click)
        self.root_form.bind("<Button-1>", self._on_root_form_click)

    def _build_palette_panel(self, parent):
        parent.rowconfigure(0, weight=1)
        parent.columnconfigure(0, weight=1)

        pal_outer = ttk.LabelFrame(parent, text="Виджеты", padding=4)
        pal_outer.grid(row=0, column=0, sticky="nsew", padx=(4, 2), pady=2)
        pal_outer.rowconfigure(0, weight=1)
        pal_outer.columnconfigure(0, weight=1)

        self.palette_inner = ttk.Frame(pal_outer, padding=2)
        self.palette_inner.grid(row=0, column=0, sticky="nsew")
        self.palette_inner.columnconfigure(0, weight=1)

        for idx, wtype in enumerate(WIDGET_SPECS.keys()):
            btn = ttk.Button(
                self.palette_inner,
                text=wtype,
                command=lambda t=wtype: self._add_widget_quick(t),
            )

            btn.grid(row=idx, column=0, sticky="ew", pady=2)
            btn.bind(
                "<ButtonPress-1>",
                lambda e, t=wtype: self._on_palette_press(e, t),
                add="+",
            )

            btn.bind("<B1-Motion>", self._on_palette_motion, add="+")
            btn.bind("<ButtonRelease-1>", self._on_palette_release, add="+")

    def _bind_shortcuts(self):
        for w in (self.root_form, self.workspace_canvas, self.tree):
            w.bind("<Delete>", lambda e: self._delete_selected())

        self.bind_all("<Control-KeyPress>", self._on_global_ctrl_key, add="+")

    def _is_descendant_of(self, widget, ancestor):
        cur = widget

        while cur is not None:
            if cur is ancestor:
                return True

            cur = getattr(cur, "master", None)

        return False

    def _on_global_ctrl_key(self, event):
        focused = self.focus_get()

        if focused is None or not self._is_descendant_of(focused, self):
            return

        keysym = (event.keysym or "").lower()
        keycode = getattr(event, "keycode", 0)
        shift = bool(event.state & 0x0001)

        if keysym == "z" or keycode == 90:
            if shift:
                self._redo()

            else:
                self._undo()

            return "break"

        if keysym == "y" or keycode == 89:
            self._redo()

            return "break"

        if keysym == "d" or keycode == 68:
            if not isinstance(focused, (tk.Entry, ttk.Entry, ttk.Combobox, ttk.Spinbox)):
                self._duplicate_selected()

                return "break"

    def _on_inspector_canvas_configure(self, event):
        if event.width != self._last_inspector_width and event.width > 10:
            self._last_inspector_width = event.width

            self.inspector_canvas.itemconfigure(
                self.inspector_win_id, width=event.width
            )

        self._schedule_inspector_scroll()

    def _on_inspector_inner_configure(self, _event):
        self._schedule_inspector_scroll()

    def _schedule_inspector_scroll(self):
        if self._inspector_scroll_job is None:
            self._inspector_scroll_job = self.after_idle(
                self._update_inspector_scroll
            )

    def _update_inspector_scroll(self):
        self._inspector_scroll_job = None

        bbox = self.inspector_canvas.bbox("all")

        if bbox != self._last_inspector_bbox:
            self._last_inspector_bbox = bbox

            if bbox:
                self.inspector_canvas.configure(scrollregion=bbox)

    def _clone_widget_data(self, data):
        return {
            "id": data["id"],
            "type": data["type"],
            "name": data.get("name") or data.get("var_name", "widget"),
            "parent": data["parent"],
            "x": int(data["x"]),
            "y": int(data["y"]),
            "width": int(data["width"]),
            "height": int(data["height"]),
            "props": copy.deepcopy(data["props"]),
            "_tk": None,
        }

    def _make_snapshot(self):
        return {
            "root_props": copy.deepcopy(self.root_props),
            "widgets": [
                self._clone_widget_data(self.widgets[wid])
                for wid in self._widget_order
            ],

            "selected_id": self._selected_id,
            "id_counter": self._id_counter,
        }

    def _push_undo_state(self):
        if self._restoring_undo:
            return

        snap = self._make_snapshot()

        if self._undo_stack and self._undo_stack[-1] == snap:
            return

        self._undo_stack.append(snap)

        if len(self._undo_stack) > 60:
            self._undo_stack.pop(0)

        self._redo_stack.clear()

    def _restore_snapshot(self, snap):
        self._restoring_undo = True

        try:
            self._clear_handles()

            for wid in list(self.widgets.keys()):
                tk_w = self.widgets[wid].get("_tk")

                if tk_w is not None:
                    try:
                        tk_w.destroy()

                    except Exception:
                        pass

            self.widgets.clear()
            self._widget_order.clear()

            self.root_props = copy.deepcopy(snap["root_props"])

            self._id_counter = snap["id_counter"]
            self._apply_root_props()

            for wdata in snap["widgets"]:
                data = self._clone_widget_data(wdata)

                self._instantiate_widget_from_data(data)

            self._rebuild_tree()

            sel = snap.get("selected_id")

            if sel != "root" and sel not in self.widgets:
                sel = "root"

            self._select_widget(sel)
            self._auto_export_to_editor()

        finally:
            self._restoring_undo = False

    def _undo(self):
        self._commit_pending_inspector_edit(push_undo=False)

        if not self._undo_stack:
            return

        self._redo_stack.append(self._make_snapshot())

        snap = self._undo_stack.pop()

        self._restore_snapshot(snap)

    def _redo(self):
        self._commit_pending_inspector_edit(push_undo=False)

        if not self._redo_stack:
            return

        self._undo_stack.append(self._make_snapshot())

        snap = self._redo_stack.pop()

        self._restore_snapshot(snap)

    def _update_workspace_layout(self, _event=None):
        if not hasattr(self, "workspace_canvas") or not self.workspace_canvas.winfo_exists():
            return

        fw = max(120, int(self.root_props["width"]))
        fh = max(100, int(self.root_props["height"]))

        cw = self.workspace_canvas.winfo_width()
        ch = self.workspace_canvas.winfo_height()

        pad = 24

        if cw <= 1 or ch <= 1:
            x, y = pad, pad

            sr_w = fw + pad * 2
            sr_h = fh + pad * 2

        else:
            if fw < cw:
                x = (cw - fw) // 2
                sr_w = cw

            else:
                x = pad
                sr_w = fw + pad * 2

            if fh < ch:
                y = (ch - fh) // 2
                sr_h = ch

            else:
                y = pad
                sr_h = fh + pad * 2

        self.workspace_canvas.coords(self.root_form_win, x, y)

        self.workspace_canvas.configure(scrollregion=(0, 0, sr_w, sr_h))

        if cw > 1 and fw < cw:
            self.workspace_canvas.xview_moveto(0)

        if ch > 1 and fh < ch:
            self.workspace_canvas.yview_moveto(0)

    def _apply_root_props(self):
        w = max(120, int(self.root_props["width"]))
        h = max(100, int(self.root_props["height"]))

        self.root_form.configure(width=w, height=h, bg=self.root_props["bg"])

        self._update_workspace_layout()
        self._draw_grid()

    def _get_grid_step(self):
        try:
            val = int(self.grid_size.get())

        except (tk.TclError, ValueError):
            val = 10

        return max(5, val)

    def _draw_grid(self):
        if not hasattr(self, "_grid_canvas") or not self._grid_canvas.winfo_exists():
            self._grid_canvas = tk.Canvas(
                self.root_form, highlightthickness=0, bd=0
            )

            self._grid_canvas.place(x=0, y=0, relwidth=1, relheight=1)

            tk.Misc.lower(self._grid_canvas)

            self._grid_canvas.bind("<Button-1>", self._on_root_form_click)

        self._grid_canvas.configure(bg=self.root_props["bg"])
        self._grid_canvas.delete("gridline")

        if not self.grid_enabled.get():
            return

        step = self._get_grid_step()

        w = int(self.root_props["width"])
        h = int(self.root_props["height"])

        for x in range(step, w, step):
            self._grid_canvas.create_line(
                x, 0, x, h, fill="#dcdcdc", tags="gridline"
            )

        for y in range(step, h, step):
            self._grid_canvas.create_line(
                0, y, w, y, fill="#dcdcdc", tags="gridline"
            )

    def _snap(self, val):
        if not self.grid_enabled.get():
            return int(round(val))

        step = self._get_grid_step()

        return int(round(val / step) * step)

    def _snap_size_to_grid(self, val):
        step = self._get_grid_step()

        return max(step, int(round(val / step) * step))

    def _sanitize_identifier(self, text, fallback="widget"):
        cleaned = re.sub(r"[^0-9a-zA-Z_]", "_", (text or "").strip())

        if not cleaned or cleaned[0].isdigit():
            cleaned = f"{fallback}_{cleaned}" if cleaned else fallback

        if cleaned in {"root", "self", "True", "False", "None"}:
            cleaned = f"{cleaned}_1"

        return cleaned

    def _make_unique_name(self, base_type, exclude_id=None):
        base = base_type.lower().replace(".", "_")

        existing = {
            w["name"]
            for wid, w in self.widgets.items()
            if wid != exclude_id
        }

        idx = 1

        while f"{base}_{idx}" in existing:
            idx += 1

        return f"{base}_{idx}"

    def _parse_list_values(self, raw_vals):
        return [v.strip() for v in (raw_vals or "").split(",") if v.strip()]

    def _add_widget_quick(self, wtype):
        self._commit_pending_inspector_edit()
        self._push_undo_state()

        parent_id = "root"

        if self._selected_id in self.widgets:
            sel = self.widgets[self._selected_id]

            if sel["type"] in CONTAINER_TYPES:
                parent_id = sel["id"]

            else:
                parent_id = sel["parent"]

        offset = (len(self.widgets) % 8) * 15

        x = self._snap(20 + offset)
        y = self._snap(20 + offset)

        wid = self._create_widget(wtype, x, y, parent_id=parent_id)

        self._rebuild_tree()
        self._select_widget(wid)
        self._auto_export_to_editor()
        self.root_form.focus_set()

    def _create_widget(self, wtype, x, y, parent_id="root"):
        spec = WIDGET_SPECS[wtype]

        self._id_counter += 1

        wid = f"w_{self._id_counter}"
        name = self._make_unique_name(wtype)

        props = copy.deepcopy(spec["defaults"])
        props.setdefault("event", "")
        props.setdefault("function", "")

        data = {
            "id": wid,
            "type": wtype,
            "name": name,
            "parent": parent_id,
            "x": int(x),
            "y": int(y),
            "width": self._snap_size_to_grid(spec["width"]),
            "height": self._snap_size_to_grid(spec["height"]),
            "props": props,
            "_tk": None,
        }

        self._instantiate_widget_from_data(data)

        return wid

    def _instantiate_widget_from_data(self, data):
        wtype = data["type"]

        spec = WIDGET_SPECS[wtype]
        parent_id = data["parent"]

        parent_tk = (
            self.root_form
            if parent_id == "root" or parent_id not in self.widgets
            else self.widgets[parent_id]["_tk"]
        )

        tk_w = spec["cls"](parent_tk)

        data["_tk"] = tk_w

        self.widgets[data["id"]] = data

        if data["id"] not in self._widget_order:
            self._widget_order.append(data["id"])

        self._apply_widget_visuals(data, designer_mode=True)

        tk_w.place(
            x=data["x"],
            y=data["y"],
            width=data["width"],
            height=data["height"],
        )

        tk_w.bind("<ButtonPress-1>", lambda e, wid=data["id"]: self._on_widget_press(e, wid))
        tk_w.bind("<B1-Motion>", lambda e, wid=data["id"]: self._on_widget_motion(e, wid))
        tk_w.bind("<ButtonRelease-1>", lambda e, wid=data["id"]: self._on_widget_release(e, wid))
        tk_w.bind("<Key>", lambda e: "break")

        return data["id"]

    def _apply_widget_visuals(self, data, designer_mode=True):
        tk_w = data["_tk"]

        if tk_w is None:
            return

        wtype = data["type"]
        props = data["props"]

        allowed = set(WIDGET_SPECS[wtype]["props"])

        if wtype == "Radiobutton":
            bg = props.get("bg", "#f0f0f0")
            fg = props.get("fg", "#000000")

            fam = props.get("family", "Segoe UI")

            size = int(props.get("size", 10))
            bold = bool(props.get("bold", False))

            font_tuple = (fam, size, "bold") if bold else (fam, size)
            orient = props.get("orient", "vertical")

            items = self._parse_list_values(props.get("values", ""))
            selected = props.get("selected", "")

            try:
                tk_w.configure(bg=bg)

            except tk.TclError:
                pass

            for child in tk_w.winfo_children():
                child.destroy()

            radio_var = tk.StringVar(master=tk_w, value=selected)
            tk_w._radio_var = radio_var

            for item in items:
                rb = tk.Radiobutton(
                    tk_w,
                    text=item,
                    value=item,
                    variable=radio_var,
                    fg=fg,
                    bg=bg,
                    font=font_tuple,
                )

                if orient == "horizontal":
                    rb.pack(side="left", anchor="w", padx=(0, 6))

                else:
                    rb.pack(side="top", anchor="w")

                if designer_mode:
                    rb.bind(
                        "<ButtonPress-1>",
                        lambda e, wid=data["id"]: self._on_widget_press(e, wid),
                    )

                    rb.bind(
                        "<B1-Motion>",
                        lambda e, wid=data["id"]: self._on_widget_motion(e, wid),
                    )

                    rb.bind(
                        "<ButtonRelease-1>",
                        lambda e, wid=data["id"]: self._on_widget_release(e, wid),
                    )

                    rb.bind("<Key>", lambda e: "break")

            return

        cfg = {}

        if "text" in allowed and wtype not in ("Entry", "Text"):
            cfg["text"] = props.get("text", "")

        if "fg" in allowed:
            cfg["fg"] = props.get("fg", "#000000")

        if "bg" in allowed:
            cfg["bg"] = props.get("bg", "#f0f0f0")

        if "relief" in allowed:
            cfg["relief"] = props.get("relief", "flat")

        if "borderwidth" in allowed:
            cfg["borderwidth"] = int(props.get("borderwidth", 0))

        if "from_" in allowed:
            cfg["from_"] = float(props.get("from_", 0))

        if "to" in allowed:
            cfg["to"] = float(props.get("to", 100))

        if "orient" in allowed:
            cfg["orient"] = props.get("orient", "horizontal")

        if "mode" in allowed:
            cfg["mode"] = props.get("mode", "determinate")

        if "value" in allowed:
            cfg["value"] = float(props.get("value", 0))

        if "state" in allowed:
            cfg["state"] = props.get("state", "readonly")

        if "values" in allowed:
            cfg["values"] = self._parse_list_values(props.get("values", ""))

        if "family" in allowed:
            fam = props.get("family", "Segoe UI")

            size = int(props.get("size", 10))
            bold = bool(props.get("bold", False))

            cfg["font"] = (fam, size, "bold") if bold else (fam, size)

        if cfg:
            try:
                tk_w.configure(**cfg)

            except tk.TclError:
                for k, v in cfg.items():
                    try:
                        tk_w.configure(**{k: v})

                    except tk.TclError:
                        pass

        if wtype == "Entry":
            txt = props.get("text", "")

            try:
                prev_state = str(tk_w.cget("state"))

                if prev_state == "readonly":
                    tk_w.configure(state="normal")

                tk_w.delete(0, "end")
                tk_w.insert(0, txt)

                if prev_state == "readonly":
                    tk_w.configure(state="readonly")

            except Exception:
                pass

        elif wtype == "Text":
            txt = props.get("text", "")

            try:
                tk_w.delete("1.0", "end")
                tk_w.insert("1.0", txt)

            except Exception:
                pass

    def _on_palette_press(self, event, wtype):
        self._palette_drag = {
            "type": wtype,
            "start_x": event.x_root,
            "start_y": event.y_root,
            "dragging": False,
        }

    def _on_palette_motion(self, event):
        if not self._palette_drag:
            return

        dx = abs(event.x_root - self._palette_drag["start_x"])
        dy = abs(event.y_root - self._palette_drag["start_y"])

        if dx > 6 or dy > 6:
            self._palette_drag["dragging"] = True

    def _on_palette_release(self, event):
        drag = self._palette_drag

        self._palette_drag = None

        if not drag or not drag["dragging"]:
            return

        rx = event.x_root - self.root_form.winfo_rootx()
        ry = event.y_root - self.root_form.winfo_rooty()

        if 0 <= rx <= self.root_form.winfo_width() and 0 <= ry <= self.root_form.winfo_height():
            self._commit_pending_inspector_edit()
            self._push_undo_state()

            parent_id, px, py = self._find_container_at(rx, ry)

            wid = self._create_widget(
                drag["type"],
                self._snap(px),
                self._snap(py),
                parent_id=parent_id,
            )

            self._rebuild_tree()
            self._select_widget(wid)
            self._auto_export_to_editor()

            self.root_form.focus_set()

    def _on_workspace_click(self, _event):
        self._commit_pending_inspector_edit()
        self._select_widget("root")
        self.workspace_canvas.focus_set()

    def _on_root_form_click(self, _event):
        self._commit_pending_inspector_edit()
        self._select_widget("root")
        self.root_form.focus_set()

    def _select_widget(self, widget_id):
        if widget_id != "root" and widget_id not in self.widgets:
            widget_id = "root"

        self._selected_id = widget_id

        if not self._updating_tree:
            self._updating_tree = True

            try:
                if self.tree.exists(widget_id):
                    if self.tree.selection() != (widget_id,):
                        self.tree.selection_set(widget_id)

                    self.tree.see(widget_id)

            finally:
                self.after_idle(self._reset_updating_tree)

        self._draw_handles()
        self._build_inspector()

    def _reset_updating_tree(self):
        self._updating_tree = False

    def _on_tree_select(self, _event):
        if self._updating_tree:
            return

        sel = self.tree.selection()

        if not sel:
            return

        wid = sel[0]

        if wid != self._selected_id:
            self._commit_pending_inspector_edit()
            self._select_widget(wid)

    def _clear_handles(self):
        for h in self._handles:
            try:
                h.destroy()

            except Exception:
                pass

        self._handles.clear()
        self._handle_map.clear()
        self._handles_for_id = None

    def _get_handle_positions(self, data):
        ax, ay = self._get_abs_pos(data["id"])
        w, h = data["width"], data["height"]

        if os.name == "nt":
            c_nw_se = "size_nw_se"
            c_ne_sw = "size_ne_sw"
            c_ns = "size_ns"
            c_we = "size_we"

        else:
            c_nw_se = "top_left_corner"
            c_ne_sw = "top_right_corner"
            c_ns = "sb_v_double_arrow"
            c_we = "sb_h_double_arrow"

        return [
            ("nw", ax - 4, ay - 4, c_nw_se),
            ("n", ax + w // 2 - 4, ay - 4, c_ns),
            ("ne", ax + w - 4, ay - 4, c_ne_sw),
            ("e", ax + w - 4, ay + h // 2 - 4, c_we),
            ("se", ax + w - 4, ay + h - 4, c_nw_se),
            ("s", ax + w // 2 - 4, ay + h - 4, c_ns),
            ("sw", ax - 4, ay + h - 4, c_ne_sw),
            ("w", ax - 4, ay + h // 2 - 4, c_we),
        ]

    def _draw_handles(self):
        if not self._selected_id or self._selected_id == "root":
            self._clear_handles()

            return

        data = self.widgets.get(self._selected_id)

        if not data:
            self._clear_handles()

            return

        positions = self._get_handle_positions(data)

        if (
            self._handles_for_id == data["id"]
            and len(self._handle_map) == 8
            and all(h.winfo_exists() for h in self._handle_map.values())
        ):
            for direction, hx, hy, _cursor in positions:
                self._handle_map[direction].place(x=hx, y=hy, width=8, height=8)

            return

        self._clear_handles()
        self._handles_for_id = data["id"]

        for direction, hx, hy, cursor in positions:
            hdl = tk.Frame(
                self.root_form,
                width=8,
                height=8,
                bg="#0078d7",
                highlightbackground="#ffffff",
                highlightthickness=1,
                cursor=cursor,
            )

            hdl.place(x=hx, y=hy, width=8, height=8)
            hdl.lift()

            hdl.bind(
                "<ButtonPress-1>",
                lambda e, d=direction: self._on_handle_press(e, d),
            )

            hdl.bind("<B1-Motion>", self._on_handle_motion)
            hdl.bind("<ButtonRelease-1>", self._on_handle_release)

            self._handles.append(hdl)
            self._handle_map[direction] = hdl

    def _get_abs_pos(self, widget_id):
        if widget_id == "root" or widget_id not in self.widgets:
            return 0, 0

        data = self.widgets[widget_id]

        px, py = self._get_abs_pos(data["parent"])

        return px + data["x"], py + data["y"]

    def _find_container_at(self, abs_x, abs_y, exclude_id=None):
        for wid in reversed(self._widget_order):
            if wid == exclude_id or self._is_descendant_widget(wid, exclude_id):
                continue

            wdata = self.widgets[wid]

            if wdata["type"] not in CONTAINER_TYPES:
                continue

            cx, cy = self._get_abs_pos(wid)

            if cx <= abs_x <= cx + wdata["width"] and cy <= abs_y <= cy + wdata["height"]:
                return wid, abs_x - cx, abs_y - cy

        return "root", abs_x, abs_y

    def _is_descendant_widget(self, candidate_id, ancestor_id):
        if not ancestor_id:
            return False

        cur = candidate_id

        while cur and cur != "root" and cur in self.widgets:
            if cur == ancestor_id:
                return True

            cur = self.widgets[cur]["parent"]

        return False

    def _on_widget_press(self, event, wid):
        self._commit_pending_inspector_edit()
        self.root_form.focus_set()

        if wid != self._selected_id:
            self._select_widget(wid)

        data = self.widgets[wid]

        self._drag_state = {
            "mode": "move",
            "id": wid,
            "start_root_x": event.x_root,
            "start_root_y": event.y_root,
            "orig_x": data["x"],
            "orig_y": data["y"],
            "orig_parent": data["parent"],
            "moved": False,
            "pre_snapshot": self._make_snapshot(),
        }

        return "break"

    def _on_widget_motion(self, event, wid):
        st = self._drag_state

        if not st or st["mode"] != "move" or st["id"] != wid:
            return "break"

        dx = event.x_root - st["start_root_x"]
        dy = event.y_root - st["start_root_y"]

        if abs(dx) > 2 or abs(dy) > 2:
            st["moved"] = True

        data = self.widgets[wid]

        nx = max(0, self._snap(st["orig_x"] + dx))
        ny = max(0, self._snap(st["orig_y"] + dy))

        if nx == data["x"] and ny == data["y"]:
            return "break"

        data["x"] = nx
        data["y"] = ny

        data["_tk"].place(x=nx, y=ny, width=data["width"], height=data["height"])

        self._draw_handles()
        self._sync_geometry_inspector()
        self.root_form.update_idletasks()

        return "break"

    def _on_widget_release(self, event, wid):
        st = self._drag_state

        self._drag_state = None

        if not st or st["mode"] != "move" or st["id"] != wid:
            return "break"

        if st["moved"]:
            data = self.widgets[wid]

            ax, ay = self._get_abs_pos(wid)

            cx = ax + data["width"] // 2
            cy = ay + data["height"] // 2

            new_parent, _, _ = self._find_container_at(cx, cy, exclude_id=wid)

            if new_parent != data["parent"]:
                px, py = self._get_abs_pos(new_parent)

                data["parent"] = new_parent

                data["x"] = max(0, self._snap(ax - px))
                data["y"] = max(0, self._snap(ay - py))

                self._recreate_subtree(wid)
                self._rebuild_tree()
                self._select_widget(wid)

            if self._make_snapshot() != st["pre_snapshot"]:
                self._undo_stack.append(st["pre_snapshot"])

                if len(self._undo_stack) > 60:
                    self._undo_stack.pop(0)

                self._redo_stack.clear()

            self._auto_export_to_editor()

        return "break"

    def _recreate_subtree(self, wid):
        sub = []

        def collect(target_id):
            sub.append(self.widgets[target_id])

            for cid in list(self._widget_order):
                if cid in self.widgets and self.widgets[cid]["parent"] == target_id:
                    collect(cid)

        collect(wid)

        for item in reversed(sub):
            if item.get("_tk") is not None:
                try:
                    item["_tk"].destroy()

                except Exception:
                    pass

                item["_tk"] = None

        for item in sub:
            self._instantiate_widget_from_data(item)

    def _on_handle_press(self, event, direction):
        if not self._selected_id or self._selected_id == "root":
            return

        self._commit_pending_inspector_edit()

        data = self.widgets[self._selected_id]

        self._drag_state = {
            "mode": "resize",
            "id": data["id"],
            "dir": direction,
            "start_root_x": event.x_root,
            "start_root_y": event.y_root,
            "orig_x": data["x"],
            "orig_y": data["y"],
            "orig_w": data["width"],
            "orig_h": data["height"],
            "moved": False,
            "pre_snapshot": self._make_snapshot(),
        }

        return "break"

    def _on_handle_motion(self, event):
        st = self._drag_state

        if not st or st["mode"] != "resize":
            return "break"

        st["moved"] = True

        dx = event.x_root - st["start_root_x"]
        dy = event.y_root - st["start_root_y"]

        x, y, w, h = st["orig_x"], st["orig_y"], st["orig_w"], st["orig_h"]
        d = st["dir"]

        min_size = 16

        if "e" in d:
            w = max(min_size, self._snap(st["orig_w"] + dx))

        if "s" in d:
            h = max(min_size, self._snap(st["orig_h"] + dy))

        if "w" in d:
            right = st["orig_x"] + st["orig_w"]
            new_x = max(0, min(right - min_size, self._snap(st["orig_x"] + dx)))

            x = new_x
            w = right - new_x

        if "n" in d:
            bottom = st["orig_y"] + st["orig_h"]
            new_y = max(0, min(bottom - min_size, self._snap(st["orig_y"] + dy)))

            y = new_y
            h = bottom - new_y

        data = self.widgets[st["id"]]

        if (x, y, w, h) == (data["x"], data["y"], data["width"], data["height"]):
            return "break"

        data["x"], data["y"], data["width"], data["height"] = x, y, w, h
        data["_tk"].place(x=x, y=y, width=w, height=h)

        self._draw_handles()
        self._sync_geometry_inspector()

        self.root_form.update_idletasks()

        return "break"

    def _on_handle_release(self, _event):
        st = self._drag_state

        self._drag_state = None

        if not st or st["mode"] != "resize":
            return "break"

        if st["moved"] and self._make_snapshot() != st["pre_snapshot"]:
            self._undo_stack.append(st["pre_snapshot"])

            if len(self._undo_stack) > 60:
                self._undo_stack.pop(0)

            self._redo_stack.clear()
            self._auto_export_to_editor()

        return "break"

    def _duplicate_selected(self):
        self._commit_pending_inspector_edit()

        if not self._selected_id or self._selected_id == "root":
            return

        if self._selected_id not in self.widgets:
            return

        self._push_undo_state()

        src = self.widgets[self._selected_id]

        self._id_counter += 1

        new_id = f"w_{self._id_counter}"

        new_data = {
            "id": new_id,
            "type": src["type"],
            "name": self._make_unique_name(src["type"]),
            "parent": src["parent"],
            "x": src["x"] + 20,
            "y": src["y"] + 20,
            "width": src["width"],
            "height": src["height"],
            "props": copy.deepcopy(src["props"]),
            "_tk": None,
        }

        self._instantiate_widget_from_data(new_data)

        self._rebuild_tree()
        self._select_widget(new_id)

        self._auto_export_to_editor()

    def _delete_selected(self):
        self._commit_pending_inspector_edit()

        if not self._selected_id or self._selected_id == "root":
            return

        if self._selected_id not in self.widgets:
            return

        self._push_undo_state()

        to_delete = []

        def collect(wid):
            to_delete.append(wid)

            for cid in list(self._widget_order):
                if cid in self.widgets and self.widgets[cid]["parent"] == wid:
                    collect(cid)

        collect(self._selected_id)

        for wid in reversed(to_delete):
            tk_w = self.widgets[wid].get("_tk")

            if tk_w is not None:
                try:
                    tk_w.destroy()

                except Exception:
                    pass

            del self.widgets[wid]

            if wid in self._widget_order:
                self._widget_order.remove(wid)

        self._rebuild_tree()
        self._select_widget("root")
        self._auto_export_to_editor()

    def _rebuild_tree(self):
        self._updating_tree = True

        try:
            for item in self.tree.get_children():
                self.tree.delete(item)

            self.tree.insert("", "end", iid="root", text="root (Tk)", open=True)

            def insert_children(parent_id):
                for wid in self._widget_order:
                    w = self.widgets.get(wid)

                    if w and w["parent"] == parent_id:
                        self.tree.insert(
                            parent_id,
                            "end",
                            iid=wid,
                            text=f"{w['name']} ({w['type']})",
                            open=True,
                        )

                        insert_children(wid)

            insert_children("root")

        finally:
            self.after_idle(self._reset_updating_tree)

    def _sync_geometry_inspector(self):
        if not self._selected_id or self._selected_id == "root":
            return

        data = self.widgets.get(self._selected_id)

        if not data:
            return

        for k in ("x", "y", "width", "height"):
            var = self._inspector_vars.get(k)

            if var is not None:
                var.set(str(data[k]))

    def _commit_pending_inspector_edit(self, push_undo=True):
        if self._pending_commit is not None:
            fn = self._pending_commit

            self._pending_commit = None

            fn(push_undo=push_undo)

    def _build_inspector(self):
        self._pending_commit = None

        for child in self.inspector_inner.winfo_children():
            child.destroy()

        self._inspector_vars.clear()
        self._inspector_entries.clear()

        self.inspector_inner.columnconfigure(0, minsize=135)
        self.inspector_inner.columnconfigure(1, weight=1)

        probe_ent = ttk.Entry(self.inspector_inner)
        entry_h = probe_ent.winfo_reqheight()

        probe_ent.destroy()

        if entry_h <= 1:
            entry_h = 22

        row = 0

        def add_section(title):
            nonlocal row
            lbl = ttk.Label(
                self.inspector_inner,
                text=title,
                font=("Segoe UI", 9, "bold"),
            )

            lbl.grid(row=row, column=0, columnspan=2, sticky="w", pady=(6, 2))

            row += 1

        def add_entry(prop_key, label_text, initial_val, on_commit):
            nonlocal row

            ttk.Label(self.inspector_inner, text=label_text).grid(
                row=row, column=0, sticky="w", padx=(2, 6), pady=2
            )

            var = tk.StringVar(value=str(initial_val))
            self._inspector_vars[prop_key] = var

            ent = ttk.Entry(self.inspector_inner, textvariable=var)
            ent.grid(row=row, column=1, sticky="ew", padx=(0, 2), pady=2)

            self._inspector_entries[prop_key] = ent

            def commit(push_undo=True):
                if self._pending_commit is commit:
                    self._pending_commit = None

                on_commit(var.get(), push_undo=push_undo)

            def on_focus_in(_e):
                self._pending_commit = commit

            def on_focus_out(_e):
                commit(push_undo=True)

            def on_return(_e):
                commit(push_undo=True)
                self.root_form.focus_set()

            ent.bind("<FocusIn>", on_focus_in)
            ent.bind("<FocusOut>", on_focus_out)
            ent.bind("<Return>", on_return)

            row += 1

        def add_combo(prop_key, label_text, initial_val, options, on_commit, readonly=True):
            nonlocal row

            ttk.Label(self.inspector_inner, text=label_text).grid(
                row=row, column=0, sticky="w", padx=(2, 6), pady=2
            )

            holder = ttk.Frame(self.inspector_inner, height=entry_h)
            holder.grid(row=row, column=1, sticky="ew", padx=(0, 2), pady=2)
            holder.pack_propagate(False)

            var = tk.StringVar(value=str(initial_val))
            self._inspector_vars[prop_key] = var

            cb = ttk.Combobox(
                holder,
                textvariable=var,
                values=options,
                state="readonly" if readonly else "normal",
            )

            cb.pack(fill="both", expand=True)

            self._inspector_entries[prop_key] = cb

            def commit(push_undo=True):
                if self._pending_commit is commit:
                    self._pending_commit = None

                on_commit(var.get(), push_undo=push_undo)

            cb.bind("<<ComboboxSelected>>", lambda _e: commit(push_undo=True))

            if not readonly:
                cb.bind("<FocusIn>", lambda _e: setattr(self, "_pending_commit", commit))
                cb.bind("<FocusOut>", lambda _e: commit(push_undo=True))
                cb.bind("<Return>", lambda _e: commit(push_undo=True))

            row += 1

        def add_check(prop_key, label_text, initial_val, on_commit):
            nonlocal row

            ttk.Label(self.inspector_inner, text=label_text).grid(
                row=row, column=0, sticky="w", padx=(2, 6), pady=2
            )

            var = tk.BooleanVar(value=bool(initial_val))
            self._inspector_vars[prop_key] = var

            chk = ttk.Checkbutton(
                self.inspector_inner,
                variable=var,
                command=lambda: on_commit(var.get(), push_undo=True),
            )

            chk.grid(row=row, column=1, sticky="w", pady=2)
            row += 1

        def add_color(prop_key, label_text, initial_val, on_commit):
            nonlocal row

            ttk.Label(self.inspector_inner, text=label_text).grid(
                row=row, column=0, sticky="w", padx=(2, 6), pady=2
            )

            holder = ttk.Frame(self.inspector_inner, height=entry_h)

            holder.grid(row=row, column=1, sticky="ew", padx=(0, 2), pady=2)
            holder.grid_propagate(False)

            holder.columnconfigure(0, weight=1)
            holder.rowconfigure(0, weight=1)

            var = tk.StringVar(value=str(initial_val))
            self._inspector_vars[prop_key] = var

            ent = ttk.Entry(holder, textvariable=var)

            ent.grid(row=0, column=0, sticky="nsew")

            def pick():
                chosen = colorchooser.askcolor(color=var.get() or "#ffffff")

                if chosen and chosen[1]:
                    var.set(chosen[1])
                    on_commit(chosen[1], push_undo=True)

            btn = tk.Button(
                holder,
                text="...",
                bd=1,
                relief="raised",
                bg="#e1e1e1",
                fg="#000000",
                activebackground="#d0d0d0",
                highlightthickness=0,
                padx=3,
                pady=0,
                cursor="hand2",
                font=("Segoe UI", 8),
                command=pick,
            )

            btn.grid(row=0, column=1, sticky="ns", padx=(3, 0))

            def commit(push_undo=True):
                if self._pending_commit is commit:
                    self._pending_commit = None

                on_commit(var.get(), push_undo=True)

            ent.bind("<FocusIn>", lambda _e: setattr(self, "_pending_commit", commit))
            ent.bind("<FocusOut>", lambda _e: commit(push_undo=True))
            ent.bind("<Return>", lambda _e: commit(push_undo=True))

            row += 1

        def add_event_picker(prop_key, label_text, initial_val, widget_type, on_commit):
            nonlocal row

            ttk.Label(self.inspector_inner, text=label_text).grid(
                row=row, column=0, sticky="w", padx=(2, 6), pady=2
            )

            holder = ttk.Frame(self.inspector_inner, height=entry_h)

            holder.grid(row=row, column=1, sticky="ew", padx=(0, 2), pady=2)
            holder.grid_propagate(False)
            holder.columnconfigure(0, weight=1)
            holder.rowconfigure(0, weight=1)

            var = tk.StringVar(value=str(initial_val))
            self._inspector_vars[prop_key] = var

            ent = ttk.Entry(holder, textvariable=var)
            ent.grid(row=0, column=0, sticky="nsew")

            self._inspector_entries[prop_key] = ent

            menu = tk.Menu(holder, tearoff=0)

            def choose_event(code):
                var.set(code)

                if self._pending_commit is commit:
                    self._pending_commit = None

                on_commit(code, push_undo=True)

            menu.add_command(label="(нет)", command=lambda: choose_event(""))

            spec_items = WIDGET_EVENT_ITEMS.get(widget_type, [])
            seen = set()

            if spec_items:
                menu.add_separator()

                for code, label in spec_items:
                    seen.add(code)
                    menu.add_command(
                        label=label,
                        command=lambda c=code: choose_event(c),
                    )

            menu.add_separator()

            for code, label in COMMON_EVENT_ITEMS:
                if code in seen:
                    continue

                menu.add_command(
                    label=label,
                    command=lambda c=code: choose_event(c),
                )

            def open_menu():
                x = holder.winfo_rootx()
                y = holder.winfo_rooty() + holder.winfo_height()

                try:
                    menu.tk_popup(x, y)

                finally:
                    menu.grab_release()

            btn = tk.Button(
                holder,
                text="▼",
                bd=1,
                relief="raised",
                bg="#e1e1e1",
                fg="#000000",
                activebackground="#d0d0d0",
                highlightthickness=0,
                padx=3,
                pady=0,
                cursor="hand2",
                font=("Segoe UI", 8),
                command=open_menu,
            )

            btn.grid(row=0, column=1, sticky="ns", padx=(3, 0))

            def commit(push_undo=True):
                if self._pending_commit is commit:
                    self._pending_commit = None

                code = self._display_to_event(var.get())
                var.set(code)

                on_commit(code, push_undo=push_undo)

            ent.bind("<FocusIn>", lambda _e: setattr(self, "_pending_commit", commit))
            ent.bind("<FocusOut>", lambda _e: commit(push_undo=True))
            ent.bind("<Return>", lambda _e: (commit(push_undo=True), self.root_form.focus_set()))

            row += 1

        if not self._selected_id or self._selected_id == "root":
            add_section("Окно (root)")

            add_entry(
                "title",
                "title",
                self.root_props["title"],
                lambda v, push_undo=True: self._set_root_prop("title", v, push_undo),
            )

            add_entry(
                "width",
                "width",
                self.root_props["width"],
                lambda v, push_undo=True: self._set_root_prop("width", v, push_undo),
            )

            add_entry(
                "height",
                "height",
                self.root_props["height"],
                lambda v, push_undo=True: self._set_root_prop("height", v, push_undo),
            )

            add_color(
                "bg",
                "bg",
                self.root_props["bg"],
                lambda v, push_undo=True: self._set_root_prop("bg", v, push_undo),
            )

            self._schedule_inspector_scroll()

            return

        data = self.widgets.get(self._selected_id)

        if not data:
            return

        wid = data["id"]
        spec = WIDGET_SPECS[data["type"]]
        props = data["props"]

        add_section(f"{data['type']}")

        add_entry(
            "name",
            "name",
            data["name"],
            lambda v, push_undo=True: self._set_widget_name(wid, v, push_undo),
        )

        add_section("Geometry")

        for gkey in ("x", "y", "width", "height"):
            add_entry(
                gkey,
                gkey,
                data[gkey],
                lambda v, k=gkey, push_undo=True: self._set_widget_geom(
                    wid, k, v, push_undo
                ),
            )

        special_props = {"event", "function", "family", "size", "bold"}

        general_props = [p for p in spec["props"] if p not in special_props]

        if general_props:
            add_section("Properties")

            for pkey in general_props:
                val = props.get(pkey, "")

                if pkey in ("fg", "bg"):
                    add_color(
                        pkey,
                        pkey,
                        val,
                        lambda v, k=pkey, push_undo=True: self._set_widget_prop(
                            wid, k, v, push_undo
                        ),
                    )

                elif pkey == "selected":
                    opts = self._parse_list_values(props.get("values", ""))

                    add_combo(
                        pkey,
                        pkey,
                        val,
                        opts,
                        lambda v, k=pkey, push_undo=True: self._set_widget_prop(
                            wid, k, v, push_undo
                        ),
                        readonly=False,
                    )

                elif pkey == "relief":
                    add_combo(
                        pkey,
                        pkey,
                        val,
                        RELIEF_OPTIONS,
                        lambda v, k=pkey, push_undo=True: self._set_widget_prop(
                            wid, k, v, push_undo
                        ),
                    )

                elif pkey == "orient":
                    orient_opts = (
                        ["vertical", "horizontal"]
                        if data["type"] == "Radiobutton"
                        else ["horizontal", "vertical"]
                    )

                    add_combo(
                        pkey,
                        pkey,
                        val,
                        orient_opts,
                        lambda v, k=pkey, push_undo=True: self._set_widget_prop(
                            wid, k, v, push_undo
                        ),
                    )

                elif pkey == "mode":
                    add_combo(
                        pkey,
                        pkey,
                        val,
                        ["determinate", "indeterminate"],
                        lambda v, k=pkey, push_undo=True: self._set_widget_prop(
                            wid, k, v, push_undo
                        ),
                    )

                elif pkey == "state":
                    add_combo(
                        pkey,
                        pkey,
                        val,
                        ["normal", "readonly", "disabled"],
                        lambda v, k=pkey, push_undo=True: self._set_widget_prop(
                            wid, k, v, push_undo
                        ),
                    )

                else:
                    add_entry(
                        pkey,
                        pkey,
                        val,
                        lambda v, k=pkey, push_undo=True: self._set_widget_prop(
                            wid, k, v, push_undo
                        ),
                    )

        if any(p in spec["props"] for p in ("family", "size", "bold")):
            add_section("Font")

            if "family" in spec["props"]:
                add_combo(
                    "family",
                    "family",
                    props.get("family", "Segoe UI"),
                    FONT_FAMILIES,
                    lambda v, push_undo=True: self._set_widget_prop(
                        wid, "family", v, push_undo
                    ),
                    readonly=False,
                )

            if "size" in spec["props"]:
                add_entry(
                    "size",
                    "size",
                    props.get("size", 10),
                    lambda v, push_undo=True: self._set_widget_prop(
                        wid, "size", v, push_undo
                    ),
                )

            if "bold" in spec["props"]:
                add_check(
                    "bold",
                    "bold",
                    props.get("bold", False),
                    lambda v, push_undo=True: self._set_widget_prop(
                        wid, "bold", v, push_undo
                    ),
                )

        if any(p in spec["props"] for p in ("event", "function")):
            add_section("Events")

            if "event" in spec["props"]:
                add_event_picker(
                    "event",
                    "event",
                    props.get("event", ""),
                    data["type"],
                    lambda v, push_undo=True: self._set_widget_prop(
                        wid, "event", v, push_undo
                    ),
                )

            if "function" in spec["props"]:
                add_entry(
                    "function",
                    "function",
                    props.get("function", ""),
                    lambda v, push_undo=True: self._set_widget_prop(
                        wid, "function", v, push_undo
                    ),
                )

        self._schedule_inspector_scroll()

    def _display_to_event(self, disp):
        s = (disp or "").strip()

        if s in _DISPLAY_TO_EVENT:
            return _DISPLAY_TO_EVENT[s]

        if " — " in s:
            return s.split(" — ", 1)[0].strip()

        return s

    def _set_root_prop(self, key, value, push_undo=True):
        if key in ("width", "height"):
            try:
                val = max(120 if key == "width" else 100, int(value))

            except ValueError:
                self._inspector_vars[key].set(str(self.root_props[key]))

                return

        else:
            val = value

        if self.root_props.get(key) == val:
            return

        if push_undo:
            self._push_undo_state()

        self.root_props[key] = val

        self._apply_root_props()
        self._auto_export_to_editor()

    def _set_widget_name(self, wid, raw_name, push_undo=True):
        data = self.widgets.get(wid)

        if not data:
            return

        new_name = self._sanitize_identifier(raw_name, fallback="widget")
        existing = {
            w["name"] for other_id, w in self.widgets.items() if other_id != wid
        }

        if new_name in existing:
            base = new_name

            i = 2
            while f"{base}_{i}" in existing:
                i += 1

            new_name = f"{base}_{i}"

        if data["name"] == new_name:
            self._inspector_vars["name"].set(new_name)

            return

        if push_undo:
            self._push_undo_state()

        data["name"] = new_name
        self._inspector_vars["name"].set(new_name)

        if self.tree.exists(wid):
            self.tree.item(wid, text=f"{new_name} ({data['type']})")

        self._auto_export_to_editor()

    def _set_widget_geom(self, wid, key, raw_val, push_undo=True):
        data = self.widgets.get(wid)

        if not data:
            return

        try:
            val = int(raw_val)

        except ValueError:
            self._inspector_vars[key].set(str(data[key]))

            return

        if key in ("width", "height"):
            val = max(16, val)

        else:
            val = max(0, val)

        if data[key] == val:
            return

        if push_undo:
            self._push_undo_state()

        data[key] = val
        data["_tk"].place(
            x=data["x"], y=data["y"], width=data["width"], height=data["height"]
        )

        self._draw_handles()
        self._auto_export_to_editor()

    def _set_widget_prop(self, wid, key, raw_val, push_undo=True):
        data = self.widgets.get(wid)

        if not data:
            return

        props = data["props"]

        if key in ("size", "borderwidth"):
            try:
                val = max(0, int(raw_val))

                if key == "size":
                    val = max(6, val)

            except ValueError:
                self._inspector_vars[key].set(str(props.get(key, 0)))

                return

        elif key in ("from_", "to", "value"):
            try:
                val = float(raw_val)

                if val.is_integer():
                    val = int(val)

            except ValueError:
                self._inspector_vars[key].set(str(props.get(key, 0)))

                return

        elif key == "bold":
            val = bool(raw_val)

        elif key == "function":
            cleaned = (raw_val or "").strip()

            val = self._sanitize_identifier(cleaned, fallback="on_action") if cleaned else ""

            if key in self._inspector_vars:
                self._inspector_vars[key].set(val)

        else:
            val = raw_val

        old_val = props.get(key)

        if old_val == val:
            return

        if push_undo:
            self._push_undo_state()

        renamed_funcs = {}

        if key == "function" and old_val and val and old_val != val:
            renamed_funcs[old_val] = val

        props[key] = val

        if data["type"] == "Radiobutton" and key == "values":
            sel_cb = self._inspector_entries.get("selected")

            if sel_cb is not None:
                sel_cb.configure(values=self._parse_list_values(val))

        self._apply_widget_visuals(data, designer_mode=True)
        self._auto_export_to_editor(renamed_funcs=renamed_funcs or None)

    def _preview_ui(self):
        self._commit_pending_inspector_edit()

        win = tk.Toplevel(self)
        win.title(self.root_props["title"])
        win.geometry(f"{int(self.root_props['width'])}x{int(self.root_props['height'])}")
        win.configure(bg=self.root_props["bg"])

        created = {"root": win}

        for wid in self._widget_order:
            data = self.widgets[wid]
            spec = WIDGET_SPECS[data["type"]]

            parent_tk = created.get(data["parent"], win)

            tk_w = spec["cls"](parent_tk)

            tmp_data = self._clone_widget_data(data)
            tmp_data["_tk"] = tk_w

            self._apply_widget_visuals(tmp_data, designer_mode=False)

            tk_w.place(
                x=data["x"],
                y=data["y"],
                width=data["width"],
                height=data["height"],
            )

            created[wid] = tk_w

    def _collect_handler_specs(self):
        handlers = {}

        for wid in self._widget_order:
            props = self.widgets[wid]["props"]
            bfn = (props.get("function") or "").strip()

            if bfn:
                handlers[bfn] = "bind"

        return handlers

    def _extract_existing_code(self, code_text, renamed_funcs=None):
        extra_imports = []
        extra_top = []

        preserved_methods = {}

        if not (code_text or "").strip():
            return extra_imports, extra_top, preserved_methods, True

        working_code = code_text

        if renamed_funcs:
            for old_fn, new_fn in renamed_funcs.items():
                working_code = re.sub(
                    rf"^(\s*(?:async\s+)?def\s+){re.escape(old_fn)}(\s*\()",
                    rf"\g<1>{new_fn}\2",
                    working_code,
                    flags=re.MULTILINE,
                )

        try:
            tree = ast.parse(working_code)

        except SyntaxError:
            return extra_imports, extra_top, preserved_methods, False

        lines = working_code.splitlines()

        std_imports = {
            "import tkinter as tk",
            "from tkinter import ttk",
        }

        for node in tree.body:
            seg = "\n".join(lines[node.lineno - 1 : node.end_lineno])

            if isinstance(node, (ast.Import, ast.ImportFrom)):
                if seg.strip() not in std_imports:
                    extra_imports.append(seg)

            elif isinstance(node, ast.ClassDef) and node.name == "App":
                for item in node.body:
                    if isinstance(item, (ast.FunctionDef, ast.AsyncFunctionDef)):
                        if item.name in ("__init__", "_create_widgets"):
                            continue

                        m_seg = "\n".join(lines[item.lineno - 1 : item.end_lineno])

                        preserved_methods[item.name] = m_seg

            elif isinstance(node, ast.If):
                src = seg.strip()

                if "__name__" in src and "__main__" in src:
                    continue

                extra_top.append(seg)

            else:
                extra_top.append(seg)

        return extra_imports, extra_top, preserved_methods, True

    def generate_code(self, existing_code="", renamed_funcs=None):
        extra_imports, extra_top, preserved_methods, valid = (
            self._extract_existing_code(existing_code, renamed_funcs=renamed_funcs)
        )

        if not valid and existing_code.strip():
            return None

        lines = [
            "import tkinter as tk",
            "from tkinter import ttk",
        ]

        for imp in extra_imports:
            lines.append(imp)

        lines.append("")

        for top in extra_top:
            lines.append(top)

            lines.append("")

        title = self.root_props["title"]

        geometry = f"{int(self.root_props['width'])}x{int(self.root_props['height'])}"

        bg = self.root_props["bg"]

        lines.extend(
            [
                "class App:",
                "    def __init__(self, root):",
                "        self.root = root",
                f"        self.root.title({title!r})",
                f"        self.root.geometry({geometry!r})",
                f"        self.root.configure(bg={bg!r})",
                "        self._create_widgets()",
                "",
                "    def _create_widgets(self):",
            ]
        )

        if not self._widget_order:
            lines.append("        pass")

        else:
            for idx, wid in enumerate(self._widget_order):
                if idx > 0:
                    lines.append("")

                data = self.widgets[wid]
                wtype = data["type"]

                spec = WIDGET_SPECS[wtype]
                props = data["props"]

                allowed = set(spec["props"])
                name = data["name"]

                if data["parent"] == "root" or data["parent"] not in self.widgets:
                    parent_expr = "self.root"

                else:
                    parent_expr = f"self.{self.widgets[data['parent']]['name']}"

                bev = (props.get("event") or "").strip()
                bfn = (props.get("function") or "").strip()

                if wtype == "Radiobutton":
                    bg_val = props.get("bg", "#f0f0f0")
                    fg_val = props.get("fg", "#000000")

                    fam = props.get("family", "Segoe UI")

                    size = int(props.get("size", 10))
                    bold = bool(props.get("bold", False))

                    ft = (fam, size, "bold") if bold else (fam, size)

                    vals = self._parse_list_values(props.get("values", ""))

                    sel_val = props.get("selected", "")

                    orient = props.get("orient", "vertical")

                    lines.append(
                        f"        self.{name}_var = tk.StringVar(value={sel_val!r})"
                    )

                    lines.append(
                        f"        self.{name} = tk.Frame({parent_expr}, bg={bg_val!r})"
                    )

                    lines.append(f"        self.{name}_items = []")
                    lines.append(f"        for _val in {vals!r}:")

                    rb_cmd = f", command=self.{bfn}" if (bev == "command" and bfn) else ""

                    lines.append(
                        f"            _rb = tk.Radiobutton(self.{name}, text=_val, value=_val, "
                        f"variable=self.{name}_var, fg={fg_val!r}, bg={bg_val!r}, font={ft!r}{rb_cmd})"
                    )

                    if orient == "horizontal":
                        lines.append(
                            "            _rb.pack(side='left', anchor='w', padx=(0, 6))"
                        )

                    else:
                        lines.append("            _rb.pack(side='top', anchor='w')")

                    lines.append(f"            self.{name}_items.append(_rb)")
                    lines.append(
                        f"        self.{name}.place(x={data['x']}, y={data['y']}, width={data['width']}, height={data['height']})"
                    )

                    if bev and bfn and bev != "command":
                        lines.append(f"        for _rb in self.{name}_items:")
                        lines.append(
                            f"            _rb.bind({bev!r}, self.{bfn})"
                        )

                    continue

                kwargs = []

                if "text" in allowed and wtype not in ("Entry", "Text"):
                    kwargs.append(f"text={props.get('text', '')!r}")

                if "fg" in allowed:
                    kwargs.append(f"fg={props.get('fg', '#000000')!r}")

                if "bg" in allowed:
                    kwargs.append(f"bg={props.get('bg', '#f0f0f0')!r}")

                if "family" in allowed:
                    fam = props.get("family", "Segoe UI")

                    size = int(props.get("size", 10))
                    bold = bool(props.get("bold", False))

                    ft = (fam, size, "bold") if bold else (fam, size)

                    kwargs.append(f"font={ft!r}")

                if "relief" in allowed:
                    kwargs.append(f"relief={props.get('relief', 'flat')!r}")

                if "borderwidth" in allowed:
                    kwargs.append(f"borderwidth={int(props.get('borderwidth', 0))!r}")

                if "from_" in allowed:
                    kwargs.append(f"from_={props.get('from_', 0)!r}")

                if "to" in allowed:
                    kwargs.append(f"to={props.get('to', 100)!r}")

                if "orient" in allowed:
                    kwargs.append(f"orient={props.get('orient', 'horizontal')!r}")

                if "mode" in allowed:
                    kwargs.append(f"mode={props.get('mode', 'determinate')!r}")

                if "value" in allowed:
                    kwargs.append(f"value={props.get('value', 0)!r}")

                if "values" in allowed:
                    vals = self._parse_list_values(props.get("values", ""))

                    kwargs.append(f"values={vals!r}")

                if "state" in allowed:
                    kwargs.append(f"state={props.get('state', 'readonly')!r}")

                if bev == "command" and bfn and wtype in COMMAND_CAPABLE_WIDGETS:
                    kwargs.append(f"command=self.{bfn}")

                args_str = ", ".join([parent_expr] + kwargs)
                lines.append(f"        self.{name} = {spec['code_cls']}({args_str})")

                if wtype == "Entry" and props.get("text"):
                    lines.append(
                        f"        self.{name}.insert(0, {props['text']!r})"
                    )

                elif wtype == "Text" and props.get("text"):
                    lines.append(
                        f"        self.{name}.insert('1.0', {props['text']!r})"
                    )

                lines.append(
                    f"        self.{name}.place(x={data['x']}, y={data['y']}, width={data['width']}, height={data['height']})"
                )

                if bev and bfn and bev != "command":
                    lines.append(
                        f"        self.{name}.bind({bev!r}, self.{bfn})"
                    )

        handlers = self._collect_handler_specs()
        obsolete = set(renamed_funcs.keys()) if renamed_funcs else set()

        emitted = set()

        for mname, msrc in preserved_methods.items():
            if mname in obsolete and mname not in handlers:
                continue

            lines.append("")
            lines.append(msrc)

            emitted.add(mname)

        for hname in handlers:
            if hname in emitted:
                continue

            lines.append("")
            lines.append(f"    def {hname}(self, event=None):")

            msg = f"Called {hname}"

            lines.append(f"        print({msg!r})")

        lines.extend(
            [
                "",
                "",
                "if __name__ == '__main__':",
                "    root = tk.Tk()",
                "    app = App(root)",
                "    root.mainloop()",
                "",
            ]
        )

        return "\n".join(lines)

    def _get_thonny_editor(self, create_if_none=False):
        wb = self._get_workbench_safe()

        if wb is None:
            return None

        try:
            nb = wb.get_editor_notebook()
            editor = nb.get_current_editor()

            if editor is None and create_if_none:
                editor = nb.new_file()

            return editor

        except Exception:
            return None

    def _read_active_code(self):
        editor = self._get_thonny_editor(create_if_none=False)

        if editor is not None:
            try:
                return editor.get_text_widget().get("1.0", "end-1c")

            except Exception:
                pass

        return self.generate_code("") or ""

    def _write_text_preserve_view(self, text_widget, new_code):
        try:
            yview = text_widget.yview()

            insert_idx = text_widget.index("insert")

        except Exception:
            yview = None
            insert_idx = "1.0"

        text_widget.delete("1.0", "end")
        text_widget.insert("1.0", new_code)

        try:
            text_widget.mark_set("insert", insert_idx)

            if yview:
                text_widget.yview_moveto(yview[0])

        except Exception:
            pass

    def _auto_export_to_editor(self, renamed_funcs=None):
        if self._is_exporting:
            return

        self._is_exporting = True

        try:
            editor = self._get_thonny_editor(create_if_none=False)

            if editor is not None:
                try:
                    tw = editor.get_text_widget()

                    cur = tw.get("1.0", "end-1c")

                    new_code = self.generate_code(cur, renamed_funcs=renamed_funcs)

                    if new_code is not None and new_code != cur:
                        self._write_text_preserve_view(tw, new_code)

                except Exception:
                    pass

        finally:
            self._is_exporting = False

    def _run_exported_code(self):
        self._commit_pending_inspector_edit()

        code = self._read_active_code()

        if not code.strip():
            editor = self._get_thonny_editor(create_if_none=True)
            code = self.generate_code("") or ""

            if editor is not None:
                try:
                    self._write_text_preserve_view(editor.get_text_widget(), code)

                except Exception:
                    pass

        fd, tmp_path = tempfile.mkstemp(prefix="tkdesigner_", suffix=".py")

        try:
            with os.fdopen(fd, "w", encoding="utf-8") as f:
                f.write(code)

        except Exception as exc:
            messagebox.showerror("Ошибка запуска", str(exc))

            return

        py_exe = self._get_python_executable()

        env = os.environ.copy()

        env["PYTHONUNBUFFERED"] = "1"
        env["PYTHONIOENCODING"] = "utf-8"

        try:
            proc = subprocess.Popen(
                [py_exe, "-u", tmp_path],
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
                encoding="utf-8",
                errors="replace",
                bufsize=1,
                env=env,
            )

        except Exception as exc:
            try:
                os.remove(tmp_path)

            except OSError:
                pass

            messagebox.showerror("Ошибка запуска", str(exc))

            return

        q = queue.Queue()

        stderr_buf = []

        def reader(stream, kind):
            try:
                for line in iter(stream.readline, ""):
                    if kind == "stderr":
                        stderr_buf.append(line)

                    q.put((kind, line))
            except Exception:
                pass

            finally:
                try:
                    stream.close()

                except Exception:
                    pass

                q.put((f"{kind}_eof", None))

        t_out = threading.Thread(
            target=reader, args=(proc.stdout, "stdout"), daemon=True
        )

        t_err = threading.Thread(
            target=reader, args=(proc.stderr, "stderr"), daemon=True
        )

        t_out.start()
        t_err.start()

        self._running_procs.append(
            {
                "proc": proc,
                "tmp_path": tmp_path,
                "queue": q,
                "stderr_buf": stderr_buf,
                "out_eof": False,
                "err_eof": False,
            }
        )

        if self._poll_job is None:
            self._poll_job = self.after(100, self._poll_running_procs)

    def _emit_to_consoles(self, text, is_err=False):
        if not text:
            return

        stream = sys.stderr if is_err else sys.stdout

        if stream is not None:
            try:
                stream.write(text)
                stream.flush()
            except Exception:
                pass

        wb = self._get_workbench_safe()

        if wb is not None:
            try:
                shell = wb.get_view("ShellView", create=False)

                if shell is not None and getattr(shell, "text", None) is not None:
                    stext = shell.text

                    tag = ("stderr",) if is_err else ("stdout",)

                    if hasattr(stext, "direct_insert"):
                        stext.direct_insert("end", text, tag)

                    else:
                        tk.Text.insert(stext, "end", text)

                    stext.see("end")

            except Exception:
                pass

    def _poll_running_procs(self):
        self._poll_job = None

        still_running = []

        for info in self._running_procs:
            q = info["queue"]

            while True:
                try:
                    kind, payload = q.get_nowait()

                except queue.Empty:
                    break

                if kind == "stdout":
                    self._emit_to_consoles(payload, is_err=False)

                elif kind == "stderr":
                    self._emit_to_consoles(payload, is_err=True)

                elif kind == "stdout_eof":
                    info["out_eof"] = True

                elif kind == "stderr_eof":
                    info["err_eof"] = True

            rc = info["proc"].poll()

            if rc is not None and info["out_eof"] and info["err_eof"]:
                try:
                    os.remove(info["tmp_path"])

                except OSError:
                    pass

                if rc != 0:
                    err_text = "".join(info["stderr_buf"]).strip()

                    if err_text:
                        messagebox.showerror("Ошибка выполнения", err_text)

            else:
                still_running.append(info)

        self._running_procs = still_running

        if self._running_procs:
            self._poll_job = self.after(100, self._poll_running_procs)

    def _on_destroy(self, event):
        if event.widget is not self:
            return

        if self._poll_job is not None:
            try:
                self.after_cancel(self._poll_job)

            except Exception:
                pass

            self._poll_job = None

        for info in self._running_procs:
            try:
                if info["proc"].poll() is None:
                    info["proc"].terminate()

            except Exception:
                pass

            try:
                os.remove(info["tmp_path"])

            except OSError:
                pass

        self._running_procs.clear()


def init():
    if get_workbench is None:
        return

    get_workbench().add_view(ApplicationEditor, tr("Designer"), "se", visible_by_default=False)


if __name__ == "__main__":
    root = tk.Tk()

    root.title("Designer")
    root.geometry("1260x760")

    editor = ApplicationEditor(root)
    editor.pack(fill="both", expand=True)

    root.mainloop()
