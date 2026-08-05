import os
from ultralytics import YOLO

cam_front_dir = '/workspace/project-netra/data/samples/CAM_FRONT'
out_dir = '/workspace/project-netra/data/yolo_frames'
os.makedirs(out_dir, exist_ok=True)

model = YOLO('yolo11n.pt')

files = sorted(os.listdir(cam_front_dir))
num_frames = 30  # keep it small for a first look

for i, fname in enumerate(files[:num_frames]):
    img_path = os.path.join(cam_front_dir, fname)
    results = model(img_path, verbose=False)
    r = results[0]
    out_path = os.path.join(out_dir, f'{i:04d}.jpg')
    r.save(filename=out_path)
    print(f'{i+1}/{num_frames}  {fname}  ->  {out_path}')

print('Done.')
