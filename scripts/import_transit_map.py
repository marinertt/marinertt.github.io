"""Import only public, aggregated transit map artifacts from the research project."""
import argparse, gzip, hashlib, json, shutil
from pathlib import Path
parser=argparse.ArgumentParser();parser.add_argument('project',type=Path);args=parser.parse_args()
source=args.project/'transit/transit_connectivity'; target=Path(__file__).resolve().parents[1]/'dc-transit/transit';target.mkdir(parents=True,exist_ok=True)
payload=source/'output/heatmap_data.json.gz'
text=gzip.decompress(payload.read_bytes()).decode();data=json.loads(text)
# Check for accidentally embedded authentication/configuration values without logging them.
for forbidden in ['twilio_auth_token','twilio_account_sid','guardian_phone','install_key','api_key=','api-key:']:
    if forbidden in text.lower():raise ValueError('Unexpected private configuration in payload')
env=args.project/'.env'
if env.exists():
    for line in env.read_text().splitlines():
        if '=' in line and not line.lstrip().startswith('#'):
            secret=line.split('=',1)[1].strip().strip('\"\'')
            if len(secret)>=16 and secret in text:raise ValueError('Private configuration value found in public payload')
shutil.copy(payload,target/'data.json.gz')
html=(source/'heatmap_template.html').read_text()
html=html.replace('<style>__LEAFLET_CSS__</style>','<link rel="stylesheet" href="leaflet.css">').replace('__LEAFLET_JS__',(source/'assets/leaflet.js').read_text())
html=html.replace("const encoded='__PAYLOAD__';",'')
html=html.replace("const bytes=Uint8Array.from(atob(encoded),c=>c.charCodeAt(0));", "const response=await fetch('data.json.gz');if(!response.ok)throw new Error('Map data could not load. Please reload the page.');const bytes=new Uint8Array(await response.arrayBuffer());")
html=html.replace('<title>DC · Transit connectivity by blockface</title>','<title>DC Transit Map | SPARKTACUS</title><meta name="description" content="Explore Washington DC population and scheduled bus and rail accessibility by street face.">')
html=html.replace('<div class="eyebrow">Washington, DC / WMATA</div>','<a href="/dc-transit/" style="color:var(--teal)">← SPARKTACUS · Map guide</a><div class="eyebrow">Washington, DC / WMATA</div><p class="muted" style="font-size:11px">Saved December 2026 service · <a href="DATA-SOURCES.md">Data sources</a> · Walking links © OpenStreetMap contributors, ODbL.</p>')
html=html.replace('__WATER_GEOMETRY__',(source/'assets/water.geojson').read_text())
assert '__WATER_GEOMETRY__' not in html
assert '__PAYLOAD__' not in html and '__LEAFLET' not in html
(target/'map.html').write_text(html)
for name in ['leaflet.css','LEAFLET-LICENSE.txt']:shutil.copy(source/'assets'/name,target/name)
(target/'snapshot.json').write_text(json.dumps({'payload_sha256':hashlib.sha256(payload.read_bytes()).hexdigest(),'scenarios':data['meta']['scenarios'],'population':data['meta']['population'],'land_use':data['meta']['land_use']},indent=2))
print('Imported public map artifacts:',len(data['features']),'faces;',payload.stat().st_size,'compressed bytes')

# Maintain the old aggregate download URLs; canonical assets live in transit/.
for filename in ['data.json.gz','snapshot.json','leaflet.css','LEAFLET-LICENSE.txt','DATA-SOURCES.md']:
    candidate=target/filename
    if candidate.exists():shutil.copy2(candidate,target.parent/filename)
