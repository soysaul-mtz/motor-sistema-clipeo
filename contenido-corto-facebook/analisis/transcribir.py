import json, sys, whisper
from pathlib import Path
G = Path(__file__).parent.parent/'ganchos'
m = whisper.load_model('medium')
for d in sorted(G.iterdir()):
    if not (d/'audio.wav').exists() or (d/'texto.json').exists(): continue
    r = m.transcribe(str(d/'audio.wav'), language='es', fp16=False, initial_prompt='Podcast de Jorge Serratos.')
    segs = [dict(ini=round(s['start'], 1), fin=round(s['end'], 1), texto=s['text'].strip()) for s in r['segments']]
    json.dump(segs, open(d/'texto.json', 'w'), ensure_ascii=False, indent=1)
    print(d.name, ' '.join(s['texto'] for s in segs)[:90], flush=True)
print('TRANSCRIPCION LISTA', flush=True)
