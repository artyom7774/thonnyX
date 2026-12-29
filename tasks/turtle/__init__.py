def color(color):
    color = list(color)

    color[0] = (color[0] + 2 * 255) // 3
    color[1] = (color[1] + 2 * 255) // 3
    color[2] = (color[2] + 2 * 255) // 3

    return color


def as_template(env):
    try:
        import turtle as _t

        screen = _t.Screen()

        orig = {name: env.get(name) or getattr(_t, name) for name in ("color", "pencolor", "fillcolor")}

        def pale(value):
            mode = screen.colormode()

            if isinstance(value, str):
                rgb = [v // 256 for v in screen.getcanvas().winfo_rgb(value)]

            else:
                rgb = [v * 255 / mode for v in value]

            r, g, b = color(rgb)

            if mode == 255:
                return (int(r), int(g), int(b))

            return (r / 255, g / 255, b / 255)

        def is_color(x):
            return isinstance(x, str) or (isinstance(x, (tuple, list)) and len(x) == 3)

        def make(name):
            def wrapper(*args):
                if not args:
                    return orig[name]()

                if len(args) == 2 and is_color(args[0]) and is_color(args[1]):
                    return orig[name](pale(args[0]), pale(args[1]))

                value = args[0] if len(args) == 1 else args

                return orig[name](pale(value))

            return wrapper

        for name in orig:
            env[name] = make(name)

        env["color"](0, 0, 0)

    except Exception:
        pass
