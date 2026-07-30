# project-netra

Real-time camera-radar fusion perception pipeline (CUDA / TensorRT / ROS 2).

Netra takes a driving scene, detects objects in the camera image with a neural
network running on the GPU, checks those detections against radar (which
measures distance and speed), fuses the two into a single estimate, tracks each
object over time, and visualises the result. It is a compact version of the
perception stack an autonomous-driving team builds.

**Status:** early development. Environment verified; detection pipeline in progress.

## Architecture (target)

​```
Camera image ──► GPU detect (TensorRT) ──┐
                                         ├──► fusion + tracking (EKF) ──► visualisation
Radar returns ──► cluster + filter ──────┘
​```

Wired together as ROS 2 nodes.

## Repository layout

| Directory     | Contents                                             |
|---------------|------------------------------------------------------|
| `perception/` | Detection: PyTorch → ONNX → TensorRT                  |
| `cuda/`       | Custom CUDA kernels                                   |
| `fusion/`     | Radar processing, Kalman/EKF, multi-object tracking  |
| `ros2_ws/`    | ROS 2 nodes wrapping the pipeline stages             |
| `viz/`        | Visualisation (Qt6 / RViz2)                          |
| `docker/`     | Container and dev-container configuration            |
| `data/`       | nuScenes dataset (not committed — see data/README)   |
| `scripts/`    | Utilities and benchmarks                             |
| `docs/`       | Architecture notes                                   |

## Development environment

Developed and run on a single machine:

- **Host:** Windows 11, NVIDIA RTX 3070 Ti (8 GB, Ampere)
- **Dev environment:** Ubuntu 24.04 under WSL2
- **NVIDIA driver (Windows):** 610.62
- **Container:** `nvcr.io/nvidia/pytorch:25.09-py3`
- **CUDA (in container):** 13.0
- **PyTorch (in container):** 2.9.0

The GPU stack (CUDA, cuDNN, TensorRT, PyTorch) is provided by the NGC container,
not installed on the host.

## Dataset

nuScenes-mini. See [`data/README.md`](data/README.md) for download instructions.

## License

MIT — see [LICENSE](LICENSE).
