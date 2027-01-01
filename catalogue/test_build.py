import json, sys, tempfile, unittest, zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build

SOURCES = [{"id": i, "name": i, "url": "u", "licence": "MIT"} for i in ("a", "b", "c")]


def compose(name, image="nginx:1", category="Media", extra=""):
    return f"name: {name}\nservices:\n  {name}:\n    image: {image}\n{extra}x-casaos:\n  main: {name}\n  category: {category}\n".encode()


def src(*apps, categories=None, recommend=None):
    out = {"apps": {n: compose(n, **kw) for n, kw in apps}}
    if categories is not None:
        out["category-list.json"] = categories
    if recommend is not None:
        out["recommend-list.json"] = recommend
    return out


ok = lambda ref: "ok"


class Merge(unittest.TestCase):
    def run_merge(self, loaded, previous=None, check=ok, **kw):
        return build.merge(SOURCES, loaded, previous, check, min_apps=kw.pop("min_apps", 1), **kw)

    def test_priority_wins_and_losers_are_recorded(self):
        files, rep = self.run_merge({"a": src(("x", {})), "b": src(("x", {"image": "other:1"}), ("y", {}))})
        self.assertIn(b"nginx:1", files["Apps/x/docker-compose.yml"])
        self.assertEqual(rep["overridden"], {"x": ["b"]})
        self.assertEqual({a["id"]: a["source"] for a in rep["apps"]}, {"x": "a", "y": "b"})

    def test_invalid_compose_and_missing_image_are_dropped_and_a_lower_source_fills_in(self):
        broken = {"apps": {"x": b"name: [", "z": b"name: Z\nservices: {}\n"}}
        check = lambda ref: "missing" if ref == "gone:1" else "ok"
        _, rep = self.run_merge({"a": broken, "b": src(("x", {"image": "gone:1"})), "c": src(("x", {}))}, check=check)
        self.assertEqual([a["source"] for a in rep["apps"]], ["c"])
        self.assertEqual({d["reason"].split(":")[0].split(" ")[0] for d in rep["dropped"]}, {"yaml", "bad", "image"})

    def test_network_mode_with_networks_is_dropped(self):
        both = compose("x", extra="    network_mode: host\n    networks: [n]\n")
        _, rep = self.run_merge({"a": {"apps": {"x": both}}, "b": src(("y", {}))})
        self.assertEqual([a["id"] for a in rep["apps"]], ["y"])

    def test_generated_values_are_dropped_and_a_lower_source_fills_in(self):
        gen = compose("x").replace(b"x-casaos:", b"x-roqueos:\n  gerar:\n    APP_KEY: {}\nx-casaos:")
        files, rep = self.run_merge({"a": {"apps": {"x": gen}}, "b": src(("x", {"image": "nginx:2"}))})
        self.assertEqual(rep["dropped"][0]["reason"], "needs values generated at install (x-roqueos.gerar)")
        self.assertEqual([a["source"] for a in rep["apps"]], ["b"])
        self.assertIn(b"nginx:2", files["Apps/x/docker-compose.yml"])

    def test_unknown_image_verdict_keeps_the_app(self):
        _, rep = self.run_merge({"a": src(("x", {}))}, check=lambda ref: "unknown")
        self.assertEqual(len(rep["apps"]), 1)

    def test_dead_source_is_carried_over_from_the_previous_build(self):
        files, _ = self.run_merge({"a": src(("x", {})), "b": src(("y", {}))})
        prev = {"manifest": json.loads(build.dump({"apps": [{"id": "x", "source": "a"}, {"id": "y", "source": "b"}]})), "files": files}
        files2, rep = self.run_merge({"a": src(("x", {})), "b": None}, prev)
        self.assertEqual([a["id"] for a in rep["apps"]], ["x", "y"])
        self.assertEqual(rep["sources"][1]["status"], "carried over from the previous build")
        self.assertEqual(files2["Apps/y/docker-compose.yml"], files["Apps/y/docker-compose.yml"])

    def test_sharp_drop_is_refused(self):
        prev = {"manifest": {"apps": [{"id": f"p{i}", "source": "a"} for i in range(10)]}, "files": {}}
        with self.assertRaises(build.Refused):
            self.run_merge({"a": src(*[(f"p{i}", {}) for i in range(8)])}, prev)  # 8 < 90% of 10, and `a` is fetched
        self.run_merge({"a": src(*[(f"p{i}", {}) for i in range(9)])}, prev)  # 9 is fine

    def test_duplicate_under_another_id_is_dropped_while_its_twin_is_there(self):
        sources = [SOURCES[0], {**SOURCES[1], "duplicates": {"old-x": "x"}}]
        _, rep = build.merge(sources, {"a": src(("x", {})), "b": src(("old-x", {}), ("y", {}))}, None, ok, min_apps=1)
        self.assertEqual([a["id"] for a in rep["apps"]], ["x", "y"])
        self.assertEqual(rep["dropped"][0]["reason"], "same software as x")
        _, rep = build.merge(sources, {"a": src(("z", {})), "b": src(("old-x", {}))}, None, ok, min_apps=1)
        self.assertEqual([a["id"] for a in rep["apps"]], ["old-x", "z"])

    def test_tagline_of_a_source_no_longer_updated_says_so_once(self):
        raw = (b"name: x # kept\nservices:\n  x:\n    image: nginx:1\nx-casaos:\n  tagline:\n"
               b"    en_us: A thing\n    fr_fr: >-\n      Un\n      truc\n    zh_cn: |\n      block\n  main: x\n")
        once = build.mark_tagline(raw, "[Old] ")
        doc = build.yaml.safe_load(once)
        self.assertEqual(doc["x-casaos"]["tagline"], {"en_us": "[Old] A thing", "fr_fr": "[Old] Un truc", "zh_cn": "[Old] block\n"})
        self.assertEqual(doc["x-casaos"]["main"], "x")
        self.assertIn(b"name: x # kept", once)
        self.assertEqual(build.mark_tagline(once, "[Old] "), once)
        sources = [{**SOURCES[0], "tagline_prefix": "[Old] "}]
        files, _ = build.merge(sources, {"a": {"apps": {"x": raw}}}, None, ok, min_apps=1)
        self.assertEqual(files["Apps/x/docker-compose.yml"], once)

    def test_a_tagline_that_cannot_be_marked_safely_is_left_alone(self):
        head = "name: x\nservices:\n  x:\n    image: nginx:1\nx-casaos:\n"
        for body in ("  tagline:\n    en_us: &t Hello\n  title:\n    en_us: *t\n",
                     "  title:\n    en_us: &t Hello\n  tagline:\n    en_us: *t\n"):
            raw = (head + body).encode()
            self.assertEqual(build.mark_tagline(raw, "[Old] "), raw)
        loop = (head + "  tagline:\n    en_us: Hello\nx-loop: &l {self: *l}\n").encode()
        self.assertEqual(build.mark_tagline(loop, "[Old] "), loop)
        utf16 = (head + "  tagline:\n    en_us: Hello\n").encode("utf-16")
        self.assertEqual(build.mark_tagline(utf16, "[Old] "), utf16)

    def test_qbittorrent_webui_listens_on_the_published_port(self):
        raw = (b'name: qbittorrent\nservices:\n  qbittorrent:\n    environment:\n      PGID: $PGID\n'
               b'    image: ghcr.io/hotio/qbittorrent:release-5.3.2\n    ports:\n      - target: 8080\n        published: "8181"\n'
               b'    x-casaos:\n      ports:\n        - container: "8080"\nx-casaos:\n  main: qbittorrent\n  port_map: "8181"\n')
        files, rep = self.run_merge({"a": {"apps": {"qBittorrent": raw}}})
        doc = build.yaml.safe_load(files["Apps/qbittorrent/docker-compose.yml"])
        svc = doc["services"]["qbittorrent"]
        self.assertEqual(svc["ports"], [{"target": 8181, "published": "8181"}])
        self.assertEqual(svc["environment"], {"PGID": "$PGID", "WEBUI_PORTS": "8181/tcp"})
        self.assertEqual(svc["x-casaos"]["ports"], [{"container": "8181"}])
        self.assertEqual(doc["x-casaos"]["port_map"], "8181")
        self.assertEqual(rep["patched"], ["qbittorrent"])
        fixed = files["Apps/qbittorrent/docker-compose.yml"]
        prev = {"manifest": {"apps": [{"id": "qbittorrent", "source": "a"}]}, "files": files}
        self.assertEqual(self.run_merge({"a": None}, prev)[1]["patched"], ["qbittorrent"])
        for other in (fixed, raw.replace(b"hotio", b"linuxserver"), raw.replace(b'"8181"', b'"8080"'),
                      raw.replace(b"PGID: $PGID", b"- PGID=$PGID")):
            self.assertEqual(build.fix_qbittorrent_port(other), other)

    def test_floor_is_refused(self):
        with self.assertRaises(build.Refused):
            self.run_merge({"a": src(("x", {}))}, min_apps=2)

    def test_categories_extended_and_recommend_filtered(self):
        base = [{"name": "Media", "font": "m", "description": ""}]
        files, _ = self.run_merge({"a": src(("x", {}), ("y", {"category": "Storage"}), categories=base, recommend=[{"appid": "x"}, {"appid": "nope"}])})
        cats = json.loads(files["category-list.json"])
        self.assertEqual([c["name"] for c in cats], ["Media", "Storage"])
        self.assertEqual(cats[1]["font"], "harddisk")
        self.assertEqual(json.loads(files["recommend-list.json"]), [{"appid": "x"}])


class Pieces(unittest.TestCase):
    def test_our_own_apps_are_valid(self):  # the merge would only drop a broken one
        for name, raw in build.find_apps(build.HERE / "recasaos")["apps"].items():
            doc, err = build.check_compose(raw)
            self.assertIsNone(err, name)
            self.assertEqual(doc["name"], name)

    def test_parse_image(self):
        self.assertEqual(build.parse_image("nginx"), ("registry-1.docker.io", "library/nginx", "latest"))
        self.assertEqual(build.parse_image("ghcr.io/o/r:1.2"), ("ghcr.io", "o/r", "1.2"))
        self.assertEqual(build.parse_image("lscr.io:443/a/b@sha256:abc")[2], "sha256:abc")
        self.assertIsNone(build.parse_image("${IMG}:1"))
        with self.assertRaises(ValueError):
            build.parse_image("Bad Image:1")

    def test_pack_is_deterministic_and_find_apps_reads_nested_layouts(self):
        files = {"b": b"2", "a": b"1"}
        with tempfile.TemporaryDirectory() as t:
            build.pack(files, Path(t) / "1.zip")
            build.pack(dict(reversed(files.items())), Path(t) / "2.zip")
            self.assertEqual((Path(t) / "1.zip").read_bytes(), (Path(t) / "2.zip").read_bytes())
            d = Path(t) / "x" / "deep" / "Apps" / "app"
            d.mkdir(parents=True)
            (d / "docker-compose.yml").write_bytes(b"k")
            self.assertEqual(build.find_apps(Path(t) / "x")["apps"], {"app": b"k"})
            self.assertIsNone(build.find_apps(Path(t) / "missing"))


if __name__ == "__main__":
    unittest.main()
