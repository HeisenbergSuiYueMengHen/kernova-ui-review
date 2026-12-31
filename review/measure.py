"""Fixed-fixture instrument for Convert 2.0.0. Reads pixels, never edits the evidence."""
import json
import subprocess as sp
from pathlib import Path
from PIL import Image
import numpy as np

BASE = Path(__file__).resolve().parent / "evidence"
DENSITY = 420 / 160


def png(name):
    with Image.open(BASE / (name + '.png')) as original:
        assert original.size == (1080, 2400)
        return np.array(original.convert('RGB'), dtype=np.int16)


def bounds(mask):
    y, x = np.where(mask)
    if not len(y):
        raise ValueError("Missing fixture or theme changed")
    return [int(x.min()), int(y.min()+2169), int(x.max()+1), int(y.max()+2170)]


def track():
    # Device timestamps, not the UI animation clock. Decode only for analysis.
    clip = str(BASE / 'dock.mp4')
    pts = json.loads(sp.check_output(['ffprobe','-v','error','-select_streams','v:0',
        '-show_frames','-show_entries','frame=best_effort_timestamp_time','-of','json',clip]))
    cmd = ['ffmpeg','-v','error','-i',clip,'-map','0:v:0','-vf','crop=1080:64:0:2178',
        '-pix_fmt','rgb24','-enc_time_base','1:90000','-fps_mode','passthrough','-f','rawvideo','-']
    raw = sp.check_output(cmd)
    frames = np.frombuffer(raw, dtype=np.uint8).reshape((-1,64,1080,3))
    assert len(frames) == len(pts['frames'])
    data=[]
    for info, frame in zip(pts['frames'],frames):
        r,g,b = np.moveaxis(frame.astype(np.int16),-1,0)
        blue = ((b-r > 19) & (g-r > 4) & (r>158) & (r<242))
        xs = np.flatnonzero(blue.sum(axis=0) >= 13)
        clusters = np.split(xs, np.flatnonzero(np.diff(xs) > 9)+1)
        xs = max(clusters,key=len)
        # Reject ambiguous detections. Width changes when the capsule stretches.
        good = len(xs)>75 and 130 <= np.ptp(xs) <= 240
        data.append([round(1000*float(info['best_effort_timestamp_time'])),
                     round(float((xs[0]+xs[-1])/2),1) if good else None])
    return data


if __name__ == '__main__':
    pressed = png('pressed')
    rest = png('rest')
    roi = rest[2169:2316]
    selection = bounds((roi==[223,235,255]).all(axis=2))
    shade = pressed[2169:2316].copy()
    shade[:,:367]=255
    shade[:,713:]=255
    press = bounds((shade.max(axis=2)<243)&(shade.min(axis=2)>225)&(np.ptp(shade,axis=2)<=5))
    trace=track()
    summary={"density":DENSITY,"bluePx":selection,"pressPx":press,
        "slotPx":[367,2169,713,2316],
        "pressSampleRgb":pressed[2280,410].tolist(),"restSampleRgb":rest[2280,410].tolist(),
        "trace":trace}
    (BASE/'metrics.json').write_text(json.dumps(summary,separators=(',',':'))+'\n')
    print({**summary,"trace":trace[::9]})
