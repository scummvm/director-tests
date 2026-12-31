#!/usr/bin/env python3
"""Plays the movies listed in tests.ini in ScummVM without a window and compares
their pictures or their texts with the folder "reference". See TESTING.md."""

import argparse
import concurrent.futures
import configparser
import fnmatch
import importlib
import os
import re
import shutil
import signal
import struct
import subprocess
import sys
import threading
import zlib

HERE = os.path.dirname(os.path.abspath(__file__))
FOLDER = re.compile(r"D([\d.]+)-(mac|win|unit)$")
VERSIONS = {"0": 20, "1": 100, "2": 200, "3": 300, "4": 400, "5": 500, "6": 600, "7": 700, "8": 800, "8.5": 850, "10": 1000, "11.5": 1150}
# Written by "put" into the Message window
TEXT = re.compile(r"^-- .*$", re.M)
KEYS = {"folders", "pictures", "text", "input", "seconds", "version", "platform", "files", "checked", "differs", "seed", "language", "truecolor", "desktop"}


class Failure(Exception):
	pass


def other_files(entry):
	return [f.strip() for f in entry.get("files", "").split(",") if f.strip()]


def read_tests(patterns):
	config = configparser.ConfigParser(interpolation=None, delimiters=("=",), comment_prefixes=("#",))
	config.optionxform = str
	with open(os.path.join(HERE, "tests.ini"), encoding="utf-8") as f:
		config.read_file(f)
	tests = []
	for section in config.sections():
		entry = config[section]
		unknown = set(entry) - KEYS
		if unknown:
			sys.exit("tests.ini: [%s] has unknown keys: %s" % (section, ", ".join(sorted(unknown))))
		movie = section.split(" : ")[0]
		folders = entry["folders"].split()
		for name in other_files(entry):
			if not any(os.path.exists(os.path.join(HERE, folder, name)) for folder in folders):
				sys.exit("tests.ini: [%s]: no folder has the file %s" % (section, name))
		for folder in folders:
			if not FOLDER.match(folder) or not os.path.isfile(os.path.join(HERE, folder, movie)):
				sys.exit("tests.ini: [%s]: there is no movie %s/%s" % (section, folder, movie))
			name = folder + "/" + section.replace(" : ", "-")
			if not patterns or any(fnmatch.fnmatch(name, p) or p in name for p in patterns):
				tests.append((name, folder, movie, entry))
	return tests


def read_png(path):
	"""Returns width, height and the RGB pixels. For the files of ScummVM: 8 bits, with or without a palette."""
	with open(path, "rb") as f:
		data = f.read()
	pos, packed = 8, b""
	while pos < len(data):
		size, kind = struct.unpack(">I4s", data[pos:pos + 8])
		chunk = data[pos + 8:pos + 8 + size]
		if kind == b"IHDR":
			width, height, depth, color, _, _, interlace = struct.unpack(">2I5B", chunk)
			if depth != 8 or color not in (2, 3, 6) or interlace:
				raise Failure("%s has an unknown kind of PNG" % path)
		elif kind == b"PLTE":
			palette = chunk
		elif kind == b"IDAT":
			packed += chunk
		pos += size + 12
	bpp = {2: 3, 3: 1, 6: 4}[color]
	raw, stride = zlib.decompress(packed), width * bpp
	out, last = bytearray(), bytearray(stride)
	for y in range(height):
		start = y * (stride + 1)
		mode, line = raw[start], bytearray(raw[start + 1:start + 1 + stride])
		if mode == 2:
			line = bytearray((a + b) & 255 for a, b in zip(line, last))
		elif mode:
			for i in range(stride):
				left = line[i - bpp] if i >= bpp else 0
				up = last[i]
				if mode == 1:
					line[i] = (line[i] + left) & 255
				elif mode == 3:
					line[i] = (line[i] + (left + up) // 2) & 255
				else:
					corner = last[i - bpp] if i >= bpp else 0
					p = left + up - corner
					a, b, c = abs(p - left), abs(p - up), abs(p - corner)
					line[i] = (line[i] + (left if a <= b and a <= c else up if b <= c else corner)) & 255
		last = line
		out += line
	if bpp == 4:
		del out[3::4]
	elif bpp == 1:
		out = b"".join(palette[3 * i:3 * i + 3] for i in out)
	return width, height, bytes(out)


def compare_pictures(actual, expected):
	with open(actual, "rb") as a, open(expected, "rb") as b:
		if a.read() == b.read():
			return
	w, h, a = read_png(actual)
	rw, rh, b = read_png(expected)
	if (w, h) != (rw, rh):
		raise Failure("%s is %d x %d, not %d x %d" % (actual, w, h, rw, rh))
	if a == b:
		return
	wrong = [i for i in range(w * h) if a[3 * i:3 * i + 3] != b[3 * i:3 * i + 3]]
	xs, ys = [i % w for i in wrong], [i // w for i in wrong]
	raise Failure("%s: %d pixels differ, from (%d, %d) to (%d, %d)" % (actual, len(wrong), min(xs), min(ys), max(xs), max(ys)))


class Runner:
	def __init__(self, options):
		self.options = options
		sys.path.insert(0, os.path.join(options.source, "devtools"))
		self.tool = importlib.import_module("event_recorder_tool")
		self.returncode = threading.local()
		self.env = dict(os.environ, SDL_VIDEODRIVER="dummy", SDL_AUDIODRIVER="dummy")

	def command(self, work, folder, movie, entry):
		number, platform = FOLDER.match(folder).groups()
		version = entry.getint("version", VERSIONS.get(number))
		os.makedirs(work + "/game")
		for name in ("saves", "shots"):
			os.makedirs(work + "/" + name)
		# A movie in a folder of its own needs all files of it
		for name in [movie.split("/")[0]] + [f for f in other_files(entry) if os.path.exists(os.path.join(HERE, folder, f))]:
			target = os.path.join(work, "game", os.path.basename(name))
			# "cp" keeps resource forks on a Mac
			subprocess.run(["cp", "-RL", os.path.join(HERE, folder, name), target], check=True)
		mac = entry.get("platform", platform) == "mac"
		# This file tells ScummVM the version and the platform of an unknown game
		with open(work + "/game/d%d-%s" % (version // 100, "mac" if mac else "win"), "w") as f:
			f.write("test\ntest\n%s\n%d\n" % ("mac" if mac else "win", version))
		with open(work + "/scummvm.ini", "w") as f:
			# Without the gamma correction, so the pictures have the colors of the original
			f.write("[scummvm]\n\n[test]\nengineid=director\ngameid=director\ngamma_correction=false\nplatform=%s\npath=%s/game\nextrapath=%s\n" % (
				"macintosh" if mac else "windows", work, os.path.join(self.options.source, "dists", "engine-data")))
			if entry.getboolean("truecolor", False):
				f.write("true_color=true\n")
			if "language" in entry:
				f.write("language=%s\n" % entry["language"])
		return [self.options.scummvm, "--config=" + work + "/scummvm.ini", "--savepath=" + work + "/saves",
			"--screenshotpath=" + work + "/shots", "-g", "surfacesdl", "--no-vsync"] + ([] if entry.get("seed") == "movie" else ["--random-seed=1"]) + (["--debugflags=desktop"] if entry.getboolean("desktop", False) else []) + ["--start-movie=" + movie.replace("/", ":")]

	def write_clock(self, work, length):
		"""Writes a record without input whose clock runs regularly, so the pictures do not depend on the speed of the computer"""
		record = self.tool.RecorderFile()
		record.header_chunks = [(b"HEAD", b"HAUT" + struct.pack(">I", 4) + b"testHNAM" + struct.pack(">I", 4) + b"test")]
		with open(work + "/scummvm.ini") as f:
			record.settings = [("lastselectedgame", "test")] + [tuple(line.strip().split("=", 1)) for line in f if "=" in line]
		# What the engine asks for in one round, which takes 10 ms here. The poll comes directly after the update:
		# the loop of a menu does not ask for the time, and everything before the next update would be skipped
		timer, update, poll = self.tool.RT_TIMER, self.tool.RT_SCREENUPDATE, self.tool.RT_POLL
		for t in range(0, length, 10):
			for kind in (timer, timer, timer, timer, timer, update, poll):
				record.items.append(self.tool.Item(record=self.tool.Record(kind, struct.pack(">BI", kind, t), t)))
		record.save(work + "/saves/base.rec")

	def play(self, work, command, entry):
		"""Plays the movie with the input of the test, returns its pictures and what it wrote"""
		log = work + "/log.txt"
		times = entry.get("pictures", "").split()
		steps = [(int(float(t) * 1000), "shot %d" % (i + 1)) for i, t in enumerate(times)]
		for line in filter(None, (l.strip() for l in entry.get("input", "").split("\n"))):
			t, what = line.split(None, 1)
			steps.append((int(float(t) * 1000), what))
		if not steps or "seconds" in entry:
			steps.append((int(entry.getfloat("seconds", 16) * 1000), "move 0 0"))
		steps.sort(key=lambda s: s[0])
		with open(work + "/script", "w") as f:
			f.writelines("%d %s\n" % s for s in steps)
		length = steps[-1][0] + 1000

		with open(log, "wb") as f:
			self.write_clock(work, length)
			splice = subprocess.run([sys.executable, self.tool.__file__, "splice", work + "/saves/base.rec", work + "/script", work + "/saves/test.rec", "--tail", "300"], stdout=f, stderr=subprocess.STDOUT)
			if splice.returncode:
				raise Failure("cannot make the record (wrong input?), see " + log)
			f.truncate(0)
			f.seek(0)
			ended = self.start(command + ["--record-mode=fast_playback", "--record-file-name=test.rec", "test"], f, self.options.timeout)
		self.check_crash(log)
		if not ended:
			raise Failure("the playback did not end, see " + log)
		shots = [work + "/shots/%d.png" % (i + 1) for i in range(len(times))]
		for shot in shots:
			if not os.path.exists(shot):
				raise Failure("no picture %s, see %s" % (os.path.basename(shot), log))
		with open(log, encoding="latin-1", newline="") as f:
			text = TEXT.findall(f.read().replace("\r", "\n"))
		return shots, "".join(line + "\n" for line in text)

	def start(self, command, log, seconds):
		"""Returns whether the program ended by itself"""
		process = subprocess.Popen(command, env=self.env, stdout=log, stderr=subprocess.STDOUT)
		try:
			self.returncode.code = process.wait(seconds)
			return True
		except subprocess.TimeoutExpired:
			self.stop(process)
			self.returncode.code = process.returncode
			return False

	def stop(self, process):
		if process.poll() is None:
			process.send_signal(signal.SIGTERM)
			try:
				process.wait(5)
			except subprocess.TimeoutExpired:
				process.kill()
				process.wait()

	def check_crash(self, log):
		code = self.returncode.code
		if code < 0 and -code not in (signal.SIGTERM, signal.SIGKILL):
			raise Failure("crashed with signal %d, see %s" % (-code, log))

	def run(self, test):
		"""Returns the state of the test and a message"""
		name, folder, movie, entry = test
		work = os.path.join(self.options.out, name)
		reference = os.path.join(self.options.reference, name)
		shutil.rmtree(work, ignore_errors=True)
		try:
			command = self.command(work, folder, movie, entry)
			shots, text = self.play(work, command, entry)
			pairs = [(shot, "%s-%d.png" % (reference, i + 1)) for i, shot in enumerate(shots)]
			if not shots or entry.getboolean("text", False):
				if not text:
					raise Failure("the movie wrote nothing, see " + work + "/log.txt")
				with open(work + "/text.txt", "w", encoding="latin-1") as f:
					f.write(text)
				pairs.append((work + "/text.txt", reference + ".txt"))
			if self.options.update:
				os.makedirs(os.path.dirname(reference), exist_ok=True)
				for actual, expected in pairs:
					shutil.copyfile(actual, expected)
				return "updated", ""
			for actual, expected in pairs:
				if not os.path.exists(expected):
					raise Failure("there is no reference, make it with --update")
				if actual.endswith(".png"):
					compare_pictures(actual, expected)
				elif open(actual, "rb").read() != open(expected, "rb").read():
					raise Failure("diff %s %s" % (expected, actual))
			return "ok", ""
		except (Failure, OSError, subprocess.CalledProcessError) as e:
			return "FAILED", str(e)
		finally:
			shutil.rmtree(work + "/game", ignore_errors=True)


def main():
	parser = argparse.ArgumentParser(description="Regression tests of the Director engine of ScummVM, see TESTING.md")
	parser.add_argument("scummvm", help="the ScummVM program, with the Director engine and the event recorder")
	parser.add_argument("tests", nargs="*", help="only tests with this text in their name, for example D1-mac or field-box")
	parser.add_argument("--source", help="the source code of ScummVM (default: the folder of the program)")
	parser.add_argument("--update", action="store_true", help="write the references instead of comparing")
	parser.add_argument("--reference", default=os.path.join(HERE, "reference"), help="another folder with references")
	parser.add_argument("--out", default=os.path.join(HERE, "out"), help="folder for logs and pictures")
	parser.add_argument("--jobs", type=int, default=max(1, min(8, (os.cpu_count() or 2) // 2)))
	parser.add_argument("--timeout", type=float, default=60, help="seconds for one playback, most need 2 to 5")
	parser.add_argument("--list", action="store_true", help="only list the tests")
	options = parser.parse_intermixed_args()

	tests = read_tests(options.tests)
	if options.list:
		for name, _, _, entry in tests:
			print(name, "(checked: %s)" % entry["checked"] if "checked" in entry else "(differs: %s)" % entry["differs"] if "differs" in entry else "")
		return 0
	if not tests:
		sys.exit("no such test")
	options.scummvm = os.path.abspath(options.scummvm)
	options.source = os.path.abspath(options.source or os.path.dirname(options.scummvm))
	options.out, options.reference = os.path.abspath(options.out), os.path.abspath(options.reference)
	for path in (options.scummvm, options.source + "/devtools/event_recorder_tool.py", options.source + "/dists/engine-data"):
		if not os.path.exists(path):
			sys.exit("%s does not exist (is --source right?)" % path)

	runner, failed = Runner(options), 0
	with concurrent.futures.ThreadPoolExecutor(options.jobs) as executor:
		for test, (state, message) in zip(tests, executor.map(runner.run, tests)):
			failed += state == "FAILED"
			if state == "FAILED":
				print("%s %s: %s" % (state, test[0], message), flush=True)
	print("%d tests, %d failed" % (len(tests), failed))
	return 1 if failed else 0


if __name__ == "__main__":
	sys.exit(main())
