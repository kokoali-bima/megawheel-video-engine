"""venv/bin/python generators/publishing/test_slot_overrides.py : one-off slot roles (owner 2026-12-04)."""
import datetime as dt
import publish_queue as q
T = lambda d, h: dt.datetime(2026, 12, d, h, 0, tzinfo=q.NY)
q.SLOT_OVERRIDES = {"2026-12-08 11": "race", "2026-12-08 15": "short", "2026-12-09 19": "short"}
for d, h, want in ((7, 11, "short"), (7, 15, "race"), (7, 19, "smash"), (8, 11, "race"), (8, 15, "short"), (8, 19, "smash"),
                   (9, 11, "short"), (9, 15, "race"), (9, 19, "short"), (6, 13, "long"), (8, 13, None)):
    got = q.slot_role(T(d, h).astimezone(dt.timezone.utc))
    assert got == want, (d, h, got, want)
now = dt.datetime(2026, 12, 8, 0, 0, tzinfo=dt.timezone.utc)
g = q.next_slots(dt.date(2026, 12, 8), set(), now, {"short"})
assert [next(g).astimezone(q.NY).strftime("%d %H") for _ in range(4)] == ["08 15", "09 11", "09 19", "10 11"]
g = q.next_slots(dt.date(2026, 12, 8), set(), now, {"smash"})
assert [next(g).astimezone(q.NY).strftime("%d %H") for _ in range(2)] == ["08 19", "10 19"]
q.SLOT_OVERRIDES = {}
assert q.slot_role(T(8, 11)) == "short" and q.slot_role(T(8, 15)) == "race"
print("ALL PASS")
