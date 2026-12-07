"""Hand in the keyframe sheet of video.mp4 (see make_video.py)."""
import os, shutil

out = os.path.join(os.environ.get('MAKEFUN_OUTPUT_DIR', '/output'), 'entry.png')
shutil.copyfile(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'keyframes.jpg'), out)
print(out)
