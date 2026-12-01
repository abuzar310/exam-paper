"""1080p re-render of lessons whose voices are already cached (see the backup/media branch for restoring them).

    HD_OUT=/path/to/hd python3 tools/hindi-course/rerender_hd.py do_kalakar:OUTDIR essay_bank:OUTDIR ...

Each finished video is copied into HD_OUT (default: the current folder); its frames are deleted afterwards to save disk.
RESUME_AFTER=<unix time> keeps frames captured after that moment (a render cut short by a machine restart)."""
import glob, importlib, os, shutil, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
HD = os.path.abspath(os.environ.get("HD_OUT", "."))     # before the chdir below
sys.path.insert(0, HERE)
os.chdir(HERE)
import animate
for item in sys.argv[1:]:
    mod, out = item.split(":")
    for L in importlib.import_module(f"plays.{mod}").LESSONS:
        frames = lambda: glob.glob(os.path.join(out, "work", L["id"], "f[0-9][0-9]"))
        if not os.environ.get("RESUME_AFTER"):
            for p in frames(): shutil.rmtree(p)                   # old 720p frames
        t = time.time(); print(f"== {L['id']} start {time.strftime('%H:%M')}", flush=True)
        try:
            p = animate.build_lesson(L, out)
        except Exception as e:
            print(f"FAILED {L['id']}: {e}", flush=True); continue
        w = subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", p]).decode().strip()
        shutil.copy(p, HD)
        for f in frames(): shutil.rmtree(f)
        print(f"DONE {os.path.basename(p)} {w} {os.path.getsize(p)/1e6:.0f} MB in {(time.time()-t)/60:.0f} min", flush=True)
print("QUEUE FINISHED", flush=True)
