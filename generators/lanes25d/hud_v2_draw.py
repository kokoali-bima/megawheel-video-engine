"""Draw MegaWheel HUD v2 items (hud_v2.py) on a cairo context; the engine module is passed in as se."""
import math

YELLOW = (1, 0.86, 0.12)
WHITE = (1, 1, 1)
GREEN = (0.15, 0.8, 0.3)
RED = (0.95, 0.2, 0.2)
INK = (0.05, 0.05, 0.15)


def draw(ctx, items, se):
    for it in items:
        kind = it["kind"]
        if kind == "text":
            se.draw_text(ctx, it["text"], it["x"], it["y"], it["size"],
                         fill=YELLOW if it["color"] == "yellow" else WHITE, alpha=it["alpha"], max_w=1080 * 0.92)
        elif kind == "row":
            y = it["y"]
            se.rrect(ctx, 30, y - 30, 330, 62, 16)
            ctx.set_source_rgba(0.05, 0.05, 0.15, 0.7)
            ctx.fill()
            se.draw_text(ctx, str(it["rank"]), 70, y + 1, 44, fill=YELLOW)
            ctx.arc(120, y, 14, 0, 2 * math.pi)
            ctx.set_source_rgb(*it["color"])
            ctx.fill()
            se.draw_text(ctx, it["nick"], 235, y + 1, 38, max_w=190)
            if it["mark"] == "ok":
                ctx.set_source_rgb(*GREEN)
                ctx.set_line_width(9)
                ctx.move_to(378, y)
                ctx.line_to(390, y + 12)
                ctx.line_to(412, y - 14)
                ctx.stroke()
            elif it["mark"] == "x":
                ctx.set_source_rgb(*RED)
                ctx.set_line_width(9)
                ctx.move_to(380, y - 13)
                ctx.line_to(406, y + 13)
                ctx.move_to(406, y - 13)
                ctx.line_to(380, y + 13)
                ctx.stroke()
        elif kind == "winner":
            x, y, w, h = it["x"], it["y"], it["w"], it["h"]
            se.rrect(ctx, x - w / 2, y - h / 2, w, h, 24)
            if it["revealed"]:
                ctx.set_source_rgba(*YELLOW, 0.92)
            else:
                ctx.set_source_rgba(*INK, 0.75)
            ctx.fill()
            se.draw_text(ctx, it["text"], x, y + 2, 64,
                         fill=WHITE, max_w=w - 40)   # white text reads on both boxes (preview 2026-12-07)
