FROM nvcr.io/nvidia/pytorch:25.09-py3

WORKDIR /workspace/project-netra

# ultralytics imports cv2.imshow at load time even though we never call it
# (headless server, no display). opencv-python-headless lacks imshow entirely
# and crashes on import, so we keep full opencv-python and instead install
# the system-level display libraries it links against.
RUN apt-get update && apt-get install -y --no-install-recommends \
    libgl1 \
    libglib2.0-0 \
    libsm6 \
    libxext6 \
    libxrender1 \
    && rm -rf /var/lib/apt/lists/*

# nuscenes-devkit requires numpy<2.0.0; ultralytics tolerates it fine.
# Installing devkit first lets it pin numpy down, then ultralytics installs
# against whatever numpy is already there instead of fighting over it.
RUN pip install nuscenes-devkit

RUN pip install ultralytics