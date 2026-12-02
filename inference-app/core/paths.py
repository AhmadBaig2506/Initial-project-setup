"""
Every project path in one place. Scripts in any folder add
inference-app/core to sys.path and import from here, so moving a folder
only requires changing this file.

Layout:
    inference-app/          app.py, agent.py; core/ = retrieval + prompts + this file
    models/                 models.json registry, gguf/<name>/*.gguf, llama.cpp/{cpu,cuda,src}
    train/                  data-generation/, data/, scripts/, runs/
    eval/                   scripts/, data/, judge/, frontier/, results/
    docs/                   writeups/, project_flow.html, PROGRESS.md
"""

from pathlib import Path

REPO = Path(__file__).resolve().parents[2]

# inference app
APP = REPO / "inference-app"
CORE = APP / "core"
APP_LOGS = APP / "logs"

# models and runtime
MODELS = REPO / "models"
REGISTRY = MODELS / "models.json"
GGUF = MODELS / "gguf"                      # gguf/<model name>/<file>.gguf
LLAMA_CPU = MODELS / "llama.cpp" / "cpu"
LLAMA_CUDA = MODELS / "llama.cpp" / "cuda"
LLAMA_SRC = MODELS / "llama.cpp" / "src"

# training
TRAIN = REPO / "train"
DATAGEN = TRAIN / "data-generation"
TRAIN_DATA = TRAIN / "data"
RUNS = TRAIN / "runs"

# evaluation
EVAL = REPO / "eval"
EVAL_SCRIPTS = EVAL / "scripts"
EVAL_DATA = EVAL / "data"
RESULTS = EVAL / "results"
JUDGE = EVAL / "judge"
FRONTIER = EVAL / "frontier"

# docs
DOCS = REPO / "docs"
PROGRESS = DOCS / "PROGRESS.md"


def rel(path):
    """Path relative to the repo root, for printing."""
    try:
        return Path(path).resolve().relative_to(REPO)
    except ValueError:
        return Path(path)


def gguf_path(name, entry):
    """Location of a registered model's GGUF file."""
    return GGUF / name / entry["file"]
