"""python tests/test_mw_autoclean.py : tools/mw_autoclean.py deletes a MegaWheel lab render folder
(/root/lab/chk3d_render/<batch>/<series>_s<n>_seed<seed>[.suffix]) only when its video has been moved to the Google
Drive archive (registry entry with youtube_url and drive_path under archive/S..) and no variant waits in the upload
queue (QUEUED) or for approval (APPROVED / RENDERED_PENDING_APPROVAL). Owner 2026-12-15/16. Pure Python."""
import io, os, sys, json, shutil, tempfile, unittest, contextlib
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tools"))
import mw_autoclean as M

L = "/root/lab/chk3d_render"
ARCH = "me/ai-develop/ipandu-video/archive/S08/E231_MW_SMASH_3D_S9111.mp4"


def reg(*entries):
    return {"videos": list(entries)}


def e(vid, status="UPLOADED_SCHEDULED 2026-12-16T01:00:00Z", url="https://www.youtube.com/shorts/x", drive=ARCH):
    return {"video_id": vid, "status": status, "youtube_url": url, "drive_path": drive}


def q(*items):
    return {"items": [{"video_id": v, "status": s} for v, s in items]}


AIRED = reg(e("MW_SMASH_3D_S9111"))


class Names(unittest.TestCase):
    def test_video_id(self):
        self.assertEqual(M.video_id("smash_s5_seed8797"), "MW_SMASH_3D_S8797")
        self.assertEqual(M.video_id("smash_s5_seed8797.v1_1209"), "MW_SMASH_3D_S8797")
        self.assertEqual(M.video_id("race_s1_seed2693.oom"), "MW_RACE_3D_S2693")
        self.assertEqual(M.video_id("smash_s3_seed8838.rejected"), "MW_SMASH_3D_S8838")
        self.assertEqual(M.video_id("challenge_s1_seed2520"), "MW_CHALLENGE_3D_S2520")
        self.assertEqual(M.video_id("lava_potholes_s25_seed31"), "MW_LAVA_POTHOLES_3D_S31")
        self.assertIsNone(M.video_id("ep"))
        self.assertIsNone(M.video_id("smash_seed12"))
        self.assertIsNone(M.video_id("smash_s1_seed12x"))
        self.assertEqual(M.LAB, "/root/lab/chk3d_render")

    def test_related(self):
        items = [{"video_id": "MW_RACE_3D_S2693"}, {"video_id": "MW_RACE_3D_S2693_R2"}, {"video_id": "MW_RACE_3D_S26930"},
                 {"video_id": "MW_SMASH_3D_S2693"}, {"x": 1}, "junk"]
        self.assertEqual([i["video_id"] for i in M.related(items, "MW_RACE_3D_S2693")], ["MW_RACE_3D_S2693", "MW_RACE_3D_S2693_R2"])


class Decide(unittest.TestCase):
    def test_aired_and_archived(self):
        self.assertEqual(M.decide("smash_s1_seed9111", AIRED, q()), (True, ""))
        self.assertEqual(M.decide("smash_s1_seed9111.v1_1209", AIRED, q(("MW_SMASH_3D_S9111", "SCHEDULED"))), (True, ""))

    def test_no_series_seed(self):
        self.assertEqual(M.decide("c104lab", AIRED, q()), (False, "no series/seed"))

    def test_not_in_registry(self):
        self.assertEqual(M.decide("smash_s1_seed5", AIRED, q()), (False, "not in registry"))

    def test_queued_variant_blocks(self):
        r = reg(e("MW_RACE_3D_S2693", "REJECTED", None, "me/ai-develop/ipandu-video/archive/rejected/MW_RACE_3D_S2693.mp4"),
                e("MW_RACE_3D_S2693_R2"))
        self.assertEqual(M.decide("race_s1_seed2693", r, q()), (True, ""))
        self.assertEqual(M.decide("race_s1_seed2693", r, q(("MW_RACE_3D_S2693_R3", "QUEUED"))), (False, "in upload queue"))
        self.assertEqual(M.decide("race_s1_seed2693", r, q(("MW_RACE_3D_S2693", "DELETED"), ("MW_RACE_3D_S2693_R2", "SCHEDULED"))),
                         (True, ""))

    def test_waiting_status_blocks(self):
        r = reg(e("MW_SMASH_3D_S8650"), e("MW_SMASH_3D_S8650_R2", "APPROVED", None, "me/ai-develop/ipandu-video/review/approved/x.mp4"))
        self.assertEqual(M.decide("smash_s8_seed8650", r, q()), (False, "waiting: APPROVED"))
        r = reg(e("MW_SMASH_3D_S1", "RENDERED_PENDING_APPROVAL", None, None), e("MW_SMASH_3D_S1_R2"))
        self.assertEqual(M.decide("smash_s1_seed1", r, q()), (False, "waiting: RENDERED_PENDING_APPROVAL"))

    def test_queue_checked_before_waiting(self):
        r = reg(e("MW_SMASH_3D_S8650", "APPROVED", None, "me/ai-develop/ipandu-video/review/approved/x.mp4"))
        self.assertEqual(M.decide("smash_s8_seed8650", r, q(("MW_SMASH_3D_S8650", "QUEUED"))), (False, "in upload queue"))

    def test_not_archived(self):
        self.assertEqual(M.decide("smash_s3_seed8838", reg(e("MW_SMASH_3D_S8838", "REJECTED", None,
                         "me/ai-develop/ipandu-video/archive/rejected/MW_SMASH_3D_S8838.mp4")), q()), (False, "not in Drive archive"))
        self.assertEqual(M.decide("smash_s1_seed7", reg(e("MW_SMASH_3D_S7", url=None)), q()), (False, "not in Drive archive"))
        self.assertEqual(M.decide("smash_s1_seed7", reg(e("MW_SMASH_3D_S7", drive="me/ai-develop/ipandu-video/archive/rejected/b.mp4")),
                                  q()), (False, "not in Drive archive"))
        self.assertEqual(M.decide("smash_s1_seed7", reg(e("MW_SMASH_3D_S7", drive=None)), q()), (False, "not in Drive archive"))
        self.assertEqual(M.decide("smash_s1_seed7", reg(e("MW_SMASH_3D_S7", drive="me/ai-develop/ipandu-video/review/approved/a.mp4")),
                                  q()), (False, "not in Drive archive"))

    def test_bad_inputs(self):
        self.assertEqual(M.decide("smash_s1_seed9111", {"videos": ["junk", {"x": 1}, e("MW_SMASH_3D_S9111")]}, {"items": ["junk"]}),
                         (True, ""))


class Plan(unittest.TestCase):
    def test_plan(self):
        dirs = [L + "/r1215/smash_s1_seed9111.v1_1209", L + "/r1215/smash_s1_seed9111", L + "/rny/smash_s7_seed10153", L + "/c104lab/lab"]
        self.assertEqual(M.plan(dirs, AIRED, q()),
                         ([L + "/r1215/smash_s1_seed9111", L + "/r1215/smash_s1_seed9111.v1_1209"],
                          [(L + "/rny/smash_s7_seed10153", "not in registry"), (L + "/c104lab/lab", "no series/seed")]))


class Disk(unittest.TestCase):
    def setUp(self):
        self.root = tempfile.mkdtemp()
        self.lab = os.path.join(self.root, "lab")
        for d in ("r1/smash_s1_seed9111/out", "r1/smash_s1_seed9111.v1", "r1/race_s1_seed5", "r2/smash_s2_seed6"):
            os.makedirs(os.path.join(self.lab, d))
        open(os.path.join(self.lab, "r1", "smash_s1_seed9111", "out", "full.mp4"), "wb").write(b"x" * 5)
        open(os.path.join(self.lab, "r1", "note.txt"), "w").write("x")
        open(os.path.join(self.lab, "top.sh"), "w").write("x")
        self.reg = os.path.join(self.root, "reg.json")
        self.que = os.path.join(self.root, "que.json")
        json.dump(reg(e("MW_SMASH_3D_S9111"), e("MW_SMASH_3D_S6", "APPROVED", None, None)), open(self.reg, "w"))
        json.dump(q(("MW_RACE_3D_S5", "QUEUED")), open(self.que, "w"))

    def tearDown(self):
        shutil.rmtree(self.root, ignore_errors=True)

    def p(self, *parts):
        return os.path.join(self.lab, *parts)

    def test_scan(self):
        self.assertEqual(M.scan(self.lab), [self.p("r1", "race_s1_seed5"), self.p("r1", "smash_s1_seed9111"),
                                            self.p("r1", "smash_s1_seed9111.v1"), self.p("r2", "smash_s2_seed6")])
        self.assertEqual(M.scan(os.path.join(self.root, "nope")), [])

    def test_apply_checks_every_path_first(self):
        good = self.p("r1", "smash_s1_seed9111")
        for bad in (self.p("r1"), self.lab, self.p("r1", "smash_s1_seed9111", "out"), os.path.join(self.root, "x", "y"),
                    self.lab + "x" + os.sep + "a" + os.sep + "b"):
            with self.assertRaises(ValueError):
                M.apply([good, bad], False, root=self.lab)
        self.assertTrue(os.path.isdir(good))

    def test_apply(self):
        todo = [self.p("r1", "smash_s1_seed9111"), self.p("r1", "gone_s1_seed1")]
        self.assertEqual(M.apply(todo, True, root=self.lab), ["would delete " + todo[0], "would delete " + todo[1]])
        self.assertTrue(os.path.isdir(todo[0]))
        self.assertEqual(M.apply(todo, False, root=self.lab), ["deleted " + todo[0], "gone " + todo[1]])
        self.assertFalse(os.path.exists(todo[0]))

    def run_main(self, *extra):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            rc = M.main(["--lab", self.lab, "--registry", self.reg, "--queue", self.que] + list(extra))
        return rc, out.getvalue().splitlines()

    def test_main_dry_run(self):
        rc, lines = self.run_main()
        self.assertEqual(rc, 0)
        self.assertEqual(lines, ["KEEP r1/race_s1_seed5: in upload queue", "KEEP r2/smash_s2_seed6: waiting: APPROVED",
                                 "would delete " + self.p("r1", "smash_s1_seed9111"),
                                 "would delete " + self.p("r1", "smash_s1_seed9111.v1"),
                                 "mw_autoclean: 2 to delete, 2 kept (dry run)"])
        self.assertTrue(os.path.isdir(self.p("r1", "smash_s1_seed9111")))

    def test_main_apply(self):
        rc, lines = self.run_main("--apply")
        self.assertEqual(rc, 0)
        self.assertEqual(lines[-3:], ["deleted " + self.p("r1", "smash_s1_seed9111"), "deleted " + self.p("r1", "smash_s1_seed9111.v1"),
                                      "mw_autoclean: 2 to delete, 2 kept"])
        self.assertFalse(os.path.exists(self.p("r1", "smash_s1_seed9111")))
        self.assertTrue(os.path.isdir(self.p("r1", "race_s1_seed5")))


if __name__ == "__main__":
    unittest.main()
