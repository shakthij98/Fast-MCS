If you use this tool, please cite us:

Janardhanan, Shakthivelu, et al. "Fast-MCS: A Scalable Open-Source Tool to Find Minimal Cut Sets." arXiv preprint arXiv:2602.16686 (2026).

@article{janardhanan2026fast,
  title={Fast-MCS: A Scalable Open-Source Tool to Find Minimal Cut Sets},
  author={Janardhanan, Shakthivelu and Chen, Yaxuan and Kellerer, Wolfgang and Mas-Machuca, Carmen},
  journal={arXiv preprint arXiv:2602.16686},
  year={2026}
}


## Recommended Environment

- WSL2 with Ubuntu 22.04
- Python 3.10 or higher

## System Update

```bash
sudo apt update
```

## Python Environment

```bash
conda create -n pyrbd_faster_mcs python=3.10
conda activate pyrbd_faster_mcs
pip install -r requirements.txt
```

## Run the demo
```bash
conda activate pyrbd_faster_mcs
python demo.py
```

## Topology Reference
**Germany_17**: [SNDlib 1.0-survivable network design library](https://sndlib.put.poznan.pl/home.action)
