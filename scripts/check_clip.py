"""Report observable clip properties without modifying the source."""
import argparse, json, subprocess
from decimal import Decimal
from pathlib import Path

p = argparse.ArgumentParser()
p.add_argument('video', type=Path)
p.add_argument('--min-seconds', type=Decimal)
p.add_argument('--max-seconds', type=Decimal)
p.add_argument('--views', type=int)
p.add_argument('--likes', type=int)
p.add_argument('--min-like-percent', type=Decimal)
a = p.parse_args()
if any(v is not None and v < 0 for k,v in vars(a).items() if k!='video'):
    p.error('Use nonnegative metrics')
data=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_format','-show_streams','-of','json',str(a.video.resolve())]))
v=next(s for s in data['streams'] if s['codec_type']=='video' and not s.get('disposition',{}).get('attached_pic'))
w,h=v['width'],v['height']
rotation=next((x['rotation'] for x in v.get('side_data_list',[]) if 'rotation' in x),0)
if rotation%180==90: w,h=h,w
duration=Decimal(data['format']['duration'])
out=dict(seconds=str(duration),display_pixels=[w,h],fps=v['avg_frame_rate'],video=v['codec_name'],audio=[s['codec_name'] for s in data['streams'] if s['codec_type']=='audio'])
if a.min_seconds is not None: out['meets_min_duration']=duration>=a.min_seconds
if a.max_seconds is not None: out['meets_max_duration']=duration<=a.max_seconds
if a.views and a.likes is not None:
    pct=Decimal(a.likes)*100/a.views
    out['like_percent']=str(pct)
    if a.min_like_percent is not None: out['meets_like_rate']=pct>=a.min_like_percent
print(json.dumps(out,ensure_ascii=False))
