"""MegaWheel HUD v2 (STANDAR_SHORTS_MEGAWHEEL.md M2-M5): question + PICK YOUR CAR!, roster marks, WINNER box."""

QUESTIONS = {"race": "WHO WILL WIN?", "challenge": "WHO SURVIVES?", "smash": "LAST CAR STANDING?"}
OPEN_S = 3.4
PICK = "PICK YOUR CAR!"


def mark(trig, dodge_t, t):
    if trig is not None and t >= trig:
        return "x"
    if dodge_t is not None and t >= dodge_t:
        return "ok"
    return ""


def fade(t):
    return round(max(0.0, min(1.0, t / 0.25, (OPEN_S - t) / 0.4)), 3)


def opening(kind, t):
    if t >= OPEN_S:
        return []
    a = fade(t)
    return [
        dict(kind="text", text=QUESTIONS[kind], x=540, y=120, size=96, color="yellow", alpha=a),
        dict(kind="text", text=PICK, x=540, y=215, size=64, color="white", alpha=a),
    ]


def roster(cars, t):
    return [
        dict(kind="row", rank=i + 1, y=260 + i * 74, color=c["color"], nick=c["nick"].upper(),
             mark=mark(c.get("trig"), c.get("dodge_t"), t))
        for i, c in enumerate(cars)
    ]


def winner_box(nick, t, finish):
    revealed = bool(finish is not None and t >= finish)
    return dict(kind="winner", x=540, y=1480, w=560, h=120,
                text=("WINNER: " + nick.upper()) if revealed else "WINNER: ?", revealed=revealed)


def hud_items(kind, cars, t, winner_nick, finish):
    return opening(kind, t) + roster(cars, t) + [winner_box(winner_nick, t, finish)]
