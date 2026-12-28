from flask import Blueprint, request, jsonify

from collections import defaultdict

import threading
import time


class ThonnyServer:
    def __init__(self, app=None, prefix="/thonny/server", limit=12 * 60 * 60, interval=60 * 60, name="thonny"):
        self.limit = limit
        self.interval = interval

        self.prefix = prefix

        self.storage = defaultdict(dict)
        self.lock = threading.Lock()

        self._cleanup_started = False

        self.blueprint = Blueprint(name, __name__, url_prefix=self.prefix)
        self._register_routes()

        if app is not None:
            self.init_app(app)

    def init_app(self, app):
        app.register_blueprint(self.blueprint)

        self._start_cleanup()

    def _start_cleanup(self):
        if not self._cleanup_started:
            self._cleanup_started = True

            threading.Thread(target=self._cleanup_loop, daemon=True).start()

    def _cleanup_loop(self):
        while True:
            time.sleep(self.interval)
            now = time.time()

            with self.lock:
                for code in list(self.storage.keys()):
                    fresh = {
                        key: item
                        for key, item in self.storage[code].items()
                        if item["expires"] > now
                    }

                    if fresh:
                        self.storage[code] = fresh

                    else:
                        del self.storage[code]

    def _register_routes(self):
        self.blueprint.add_url_rule("/post", view_func=self.post, methods=["POST"])
        self.blueprint.add_url_rule("/get", view_func=self.get, methods=["GET"])
        self.blueprint.add_url_rule("/delete", view_func=self.delete, methods=["DELETE"])

    @staticmethod
    def _extract_code():
        code = request.args.get("code")

        if code is None and request.is_json:
            data = request.get_json(silent=True) or {}

            if "code" in data:
                code = str(data["code"])

        return str(code) if code else None

    def post(self):
        data = request.get_json(silent=True)

        if not data:
            return jsonify({"status": "error"}), 400

        missing = [field for field in ("code", "id", "task", "status") if field not in data]

        if missing:
            return jsonify({"status": "error"}), 400

        code = str(data["code"])
        key = (str(data["id"]), str(data["task"]))

        now = time.time()

        with self.lock:
            current_status = self.storage.get(code, {}).get(key, {}).get("status", 0)

            self.storage[code][key] = {
                "expires": now + self.limit,
                "status": current_status | data["status"],
            }

        return jsonify({"status": "ok"}), 201

    def get(self):
        code = self._extract_code()

        if not code:
            return jsonify({"status": "error"}), 400

        now = time.time()

        with self.lock:
            fresh = {
                key: item
                for key, item in self.storage.get(code, {}).items()
                if item["expires"] > now
            }

            if fresh:
                self.storage[code] = fresh

            else:
                self.storage.pop(code, None)

            tasks = {}

            for (user_id, task), item in fresh.items():
                tasks.setdefault(user_id, {})[task] = item["status"]

        return jsonify(tasks), 200

    def delete(self):
        code = self._extract_code()

        if not code:
            return jsonify({"status": "error"}), 400

        with self.lock:
            self.storage.pop(code, None)

        return jsonify({"status": "ok"}), 200


if __name__ == "__main__":
    from flask import Flask

    app = Flask(__name__)

    thonny = ThonnyServer(app)

    app.run(host="127.0.0.1", port=5000)
