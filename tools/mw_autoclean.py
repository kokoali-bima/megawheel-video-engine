"""MegaWheel lab auto-clean (owner 2026-12-15/16): a render folder /root/lab/chk3d_render/<batch>/<series>_s<n>_seed<seed>[.x]
is deleted only when its video was moved to the Google Drive archive (PRODUCTION_REGISTRY entry with youtube_url and
drive_path under archive/S..) and no variant is QUEUED in PUBLISH_QUEUE.json or waiting for approval.
  venv/bin/python tools/mw_autoclean.py            # dry run
  venv/bin/python tools/mw_autoclean.py --apply"""
import argparse
import json
import os
import re
import shutil
import sys

LAB = "/root/lab/chk3d_render"
REGISTRY = "/root/video-engine/PRODUCTION_REGISTRY.json"
QUEUE = "/root/video-engine/renders/megawheel_arena/PUBLISH_QUEUE.json"
WAITING = ("APPROVED", "RENDERED_PENDING_APPROVAL")

_DIR_RE = re.compile(r"^([a-z]+(?:_[a-z]+)*)_s(\d+)_seed(\d+)(?:[._].*)?$")


def video_id(name):
    m = _DIR_RE.match(name)
    if not m:
        return None
    series, _season, seed = m.groups()
    return f"MW_{series.upper()}_3D_S{seed}"


def related(items, vid):
    prefix = vid + "_"
    out = []
    for item in items:
        if not isinstance(item, dict):
            continue
        ivid = item.get("video_id", "")
        if ivid == vid or (isinstance(ivid, str) and ivid.startswith(prefix)):
            out.append(item)
    return out


def decide(name, registry, queue):
    vid = video_id(name)
    if vid is None:
        return False, "no series/seed"
    q_items = related(queue.get("items", []), vid)
    if any(item.get("status") == "QUEUED" for item in q_items):
        return False, "in upload queue"
    reg_items = related(registry.get("videos", []), vid)
    if not reg_items:
        return False, "not in registry"
    for item in reg_items:
        status = item.get("status")
        if status in WAITING:
            return False, f"waiting: {status}"
    archived = any(
        item.get("youtube_url") and "/archive/S" in (item.get("drive_path") or "")
        for item in reg_items
    )
    if not archived:
        return False, "not in Drive archive"
    return True, ""


def plan(dirs, registry, queue):
    delete = []
    keep = []
    for p in dirs:
        ok, reason = decide(os.path.basename(p), registry, queue)
        if ok:
            delete.append(p)
        else:
            keep.append((p, reason))
    return sorted(delete), keep


def scan(lab=LAB):
    if not os.path.isdir(lab):
        return []
    out = []
    for batch in os.listdir(lab):
        bpath = os.path.join(lab, batch)
        if not os.path.isdir(bpath):
            continue
        for name in os.listdir(bpath):
            fpath = os.path.join(bpath, name)
            if os.path.isdir(fpath):
                out.append(fpath)
    return sorted(out)


def apply(delete, dry, root=LAB):
    for p in delete:
        if os.path.dirname(os.path.dirname(p)) != root:
            raise ValueError(f"path not two levels below root: {p}")
    out = []
    for p in delete:
        if dry:
            out.append("would delete " + p)
        elif not os.path.exists(p):
            out.append("gone " + p)
        else:
            shutil.rmtree(p)
            out.append("deleted " + p)
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--lab", default=LAB)
    ap.add_argument("--registry", default=REGISTRY)
    ap.add_argument("--queue", default=QUEUE)
    args = ap.parse_args(argv)

    with open(args.registry, encoding="utf-8") as rf:
        registry = json.load(rf)
    with open(args.queue, encoding="utf-8") as qf:
        queue = json.load(qf)

    dirs = scan(args.lab)
    delete, keep = plan(dirs, registry, queue)
    for path, reason in keep:
        rel = os.path.relpath(path, args.lab).replace(os.sep, "/")
        print(f"KEEP {rel}: {reason}")
    for line in apply(delete, not args.apply, root=args.lab):
        print(line)
    suffix = "" if args.apply else " (dry run)"
    print(f"mw_autoclean: {len(delete)} to delete, {len(keep)} kept{suffix}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
