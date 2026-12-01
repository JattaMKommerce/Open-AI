"""
Builds the Kaggle notebook that makes Hannah's NEW talking clips (Kokoro voice af_bella + Ditto video).
Only sentences without a clip in hannah/video/manifest.json.

  python3 scripts/make_clip_list.py      # every sentence she can say → scripts/clips.json
  python3 scripts/make_notebook.py       # → notebooks/hannah_clips_kaggle.ipynb
Template: notebooks/hannah_clips_kaggle_template.ipynb (her picture is embedded in it)
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
TEMPLATE = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', 'notebooks', 'hannah_clips_kaggle_template.ipynb')
OUT = os.path.join(HERE, '..', 'notebooks', 'hannah_clips_kaggle.ipynb')

clips = [c for c in json.load(open(os.path.join(HERE, 'clips.json'))) if not c.get('have')]
jobs = [{'id': c['id'], 'say': c['say'], 'lang': 'a', 'file': 'tg/%s.mp4' % c['id']} for c in clips]
nb = json.load(open(TEMPLATE))
cells = nb['cells']

def src(i): return ''.join(cells[i]['source'])
def put(i, text): cells[i]['source'] = text.splitlines(keepends=True)

mins = max(15, round(len(jobs) * 1.2))
put(0, f"""# Hannah — her new talking clips (Kaggle, free GPU)

Makes **{len(jobs)} new sentences** for Hannah (about {mins} minutes), with her picture, voice
(Kokoro **af_bella**) and video model (Ditto). Her picture is already inside this notebook.
Visitors' names and her idle loop already exist, so they are not made again.

**How to run (it works in the background, you can close the tab):**
1. On the right, **Session options**: **Accelerator → GPU T4 x2**, and **Internet → On**
2. Top right **Save Version** → choose **Save & Run All (Commit)** → **Save**
3. When it has finished, open **kaggle.com → Your Work → this notebook** → **Output** →
   download **hannah_clips.zip**, then run `python3 scripts/install_clips.py ~/Downloads/hannah_clips.zip`.
""")
# folders: add web/tg
put(2, src(2).replace("for d in ['wav', 'web', 'web/names']:", "for d in ['wav', 'web', 'web/names', 'web/tg']:"))
# what she says
i_jobs = next(i for i, c in enumerate(cells) if 'JOBS = json.loads' in ''.join(c['source']))
put(i_jobs, "# 4. What she will say (TripGalileo sentences; made by scripts/hannah/make_clip_list.py)\nimport json, os\n"
    "JOBS = json.loads(r'''" + json.dumps(jobs, ensure_ascii=False) + "''')\n"
    "json.dump(JOBS, open('/content/jobs.json', 'w'), ensure_ascii=False)\n"
    "print(len(JOBS), 'clips to make,', sum(os.path.exists(W + '/web/' + j['file']) for j in JOBS), 'already done')\n")
# output zip
i_zip = len(cells) - 1
z = src(i_zip)
assert 'zipfile' in z
z = z.replace("for zname, lst in [('hannah_short_clips.zip', s), ('hannah_names.zip', n)]:", "for zname, lst in [('hannah_clips.zip', s)]:").replace("for zname, lst in [('tripgalileo_hannah_clips.zip', s)]:", "for zname, lst in [('hannah_clips.zip', s)]:")
put(i_zip, z)
for c in cells:
    if c['cell_type'] == 'code': c['outputs'] = []; c['execution_count'] = None
json.dump(nb, open(OUT, 'w'), ensure_ascii=False, indent=1)
print(len(jobs), 'new sentences ->', OUT, '(%.1f MB)' % (os.path.getsize(OUT) / 1e6))
