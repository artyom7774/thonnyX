# -*- coding: utf-8 -*-
"""
TrackedTk — наследник tk.Tk с автоматической отправкой метрик в Amplitude.

Быстрый старт:
    from tracked_tk import TrackedTk
    root = TrackedTk(api_key="ВАШ_КЛЮЧ")
    root.title("Demo")
    root.mainloop()

Наследование:
    class MyApp(TrackedTk):
        AMPLITUDE_API_KEY = "ВАШ_КЛЮЧ"
        APP_VERSION = "1.0"

    app = MyApp(user_id="ivan")
    app.mainloop()

Произвольные события:
    self.track("button_clicked", {"button": "save"})
"""
import time
import tkinter as tk
from typing import Optional

try:
    from amplitude import Amplitude, BaseEvent
except ImportError as e:
    raise ImportError(
        "Не установлен SDK. Выполните: pip install amplitude-analytics"
    ) from e


class TrackedTk(tk.Tk):
    """tk.Tk с метрикой сессий пользователя через Amplitude."""

    # Можно переопределить в наследнике, чтобы не передавать параметры
    AMPLITUDE_API_KEY: Optional[str] = None
    APP_VERSION: str = "1.0"

    def __init__(
        self,
        api_key: Optional[str] = None,
        user_id: Optional[str] = None,
        app_version: Optional[str] = None,
        **kwargs,
    ):
        super().__init__(**kwargs)
        self._init_metrics(api_key, user_id, app_version)
        # По умолчанию: при закрытии окна финализировать метрику и destroy.
        # Наследник может переопределить on_close() — хук вызывается до отправки событий.
        self.protocol("WM_DELETE_WINDOW", self._on_close_internal)

    # ── Публичный API ────────────────────────────────────────────────
    @property
    def user_id(self) -> str:
        return self._user_id

    @property
    def session_id(self) -> int:
        return self._session_id

    @property
    def metrics_client(self) -> Optional[Amplitude]:
        return self._metrics_client

    def track(self, event_name: str, properties: Optional[dict] = None) -> None:
        """Отправить произвольное событие в Amplitude."""
        self._emit(event_name, properties)

    # ── Хук для наследника ───────────────────────────────────────────
    def on_close(self) -> None:
        """
        Переопределите, если нужно сделать что-то при закрытии окна
        (сохранить файлы, спросить подтверждение и т.п.).
        Вызывается ДО отправки app_closed и shutdown SDK.
        Не вызывайте self.destroy() сами — база сделает это после метрик.
        """
        pass

    # ── Внутреннее ───────────────────────────────────────────────────
    def _init_metrics(self, api_key, user_id, app_version):
        self._api_key = api_key or self.AMPLITUDE_API_KEY
        self._app_version = app_version or self.APP_VERSION
        self._user_id = user_id or f"user_{int(time.time() * 1000)}"
        self._session_start_ms = int(time.time() * 1000)
        self._session_id = self._session_start_ms
        self._tracking_closed = False
        self._metrics_client = Amplitude(self._api_key) if self._api_key else None
        self._track_app_start()

    def _emit(self, event_type: str, properties: Optional[dict] = None) -> None:
        if not self._metrics_client:
            return
        self._metrics_client.track(
            BaseEvent(
                event_type=event_type,
                user_id=self._user_id,
                session_id=self._session_id,
                event_properties=properties or {},
            )
        )

    def _track_app_start(self) -> None:
        self._emit(
            "app_started",
            {"platform": "tkinter", "app_version": self._app_version},
        )
        if self._metrics_client:
            self._metrics_client.flush()

    def _finalize_metrics(self) -> None:
        """Отправить app_closed и остановить клиент Amplitude. Идемпотентно."""
        if self._tracking_closed:
            return
        self._tracking_closed = True
        duration_sec = (int(time.time() * 1000) - self._session_start_ms) / 1000.0
        self._emit(
            "app_closed",
            {
                "session_duration_sec": round(duration_sec, 1),
                "platform": "tkinter",
                "app_version": self._app_version,
            },
        )
        if self._metrics_client:
            # Блокирующий вызов: ждёт отправки всех накопленных событий.
            # Вызывать только на выходе из приложения.
            self._metrics_client.shutdown()

    def _on_close_internal(self) -> None:
        """Обработчик WM_DELETE_WINDOW по умолчанию (если наследник не переопределил protocol)."""
        if self._tracking_closed:
            return
        try:
            self.on_close()
        finally:
            self._finalize_metrics()
            try:
                self.destroy()
            except Exception:
                pass
