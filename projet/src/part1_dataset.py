from __future__ import annotations

from collections import Counter
from pathlib import Path
import random
from typing import Iterable

import numpy as np
import matplotlib.pyplot as plt

try:
    import torch
    from torchvision.datasets import GTSRB
    from torchvision.transforms import ToTensor
    _TORCHVISION_IMPORT_ERROR = None
except Exception as exc:  # pragma: no cover - dépend de l'environnement local
    torch = None
    GTSRB = None
    ToTensor = None
    _TORCHVISION_IMPORT_ERROR = exc


DEFAULT_DATA_ROOT = Path(__file__).resolve().parents[1] / "data"
N_CLASSES = 43


def ensure_torchvision_available() -> None:
    global torch, GTSRB, ToTensor, _TORCHVISION_IMPORT_ERROR

    # Réessaie l'import au moment de l'appel. Utile si les paquets ont été
    # installés après le démarrage du kernel Jupyter.
    if GTSRB is None or ToTensor is None:
        try:
            import torch as _torch
            from torchvision.datasets import GTSRB as _GTSRB
            from torchvision.transforms import ToTensor as _ToTensor

            torch = _torch
            GTSRB = _GTSRB
            ToTensor = _ToTensor
            _TORCHVISION_IMPORT_ERROR = None
        except Exception as exc:
            _TORCHVISION_IMPORT_ERROR = exc

    if GTSRB is None or ToTensor is None:
        detail = ""
        if _TORCHVISION_IMPORT_ERROR is not None:
            detail = f" Cause détectée: {type(_TORCHVISION_IMPORT_ERROR).__name__}: {_TORCHVISION_IMPORT_ERROR}"
        raise RuntimeError(
            "torchvision n'est pas disponible. Installe les dépendances de "
            "`projet/requirements_part1.txt` avant d'utiliser ce module."
            f"{detail}"
        )


def load_gtsrb(split: str, root: str | Path = DEFAULT_DATA_ROOT, download: bool = False):
    ensure_torchvision_available()
    root = Path(root)
    return GTSRB(root=str(root), split=split, download=download, transform=ToTensor())


def train_val_split_indices(dataset, val_ratio: float = 0.2, seed: int = 42):
    n = len(dataset)
    indices = list(range(n))
    rng = random.Random(seed)
    rng.shuffle(indices)
    val_size = int(n * val_ratio)
    val_indices = indices[:val_size]
    train_indices = indices[val_size:]
    return train_indices, val_indices


def _labels_from_dataset(dataset) -> list[int]:
    # Fast path for torchvision.GTSRB: labels are stored in _samples as
    # (path, class_id). This avoids loading every image only to count classes.
    samples = getattr(dataset, "_samples", None)
    if isinstance(samples, list) and len(samples) > 0:
        try:
            return [int(sample[1]) for sample in samples]
        except Exception:
            pass

    labels = []
    for i in range(len(dataset)):
        _image, label = dataset[i]
        labels.append(int(label))
    return labels


def class_distribution(dataset) -> Counter:
    return Counter(_labels_from_dataset(dataset))


def summarize_dataset(train_dataset, test_dataset, val_ratio: float = 0.2) -> dict:
    train_indices, val_indices = train_val_split_indices(train_dataset, val_ratio=val_ratio)
    return {
        "n_train_total": len(train_dataset),
        "n_train_after_split": len(train_indices),
        "n_val": len(val_indices),
        "n_test": len(test_dataset),
        "n_classes_expected": N_CLASSES,
        "n_classes_train_observed": len(class_distribution(train_dataset)),
        "n_classes_test_observed": len(class_distribution(test_dataset)),
    }


def inspect_image_shapes(dataset, max_items: int | None = None) -> dict:
    heights = []
    widths = []
    channels = []
    n = len(dataset) if max_items is None else min(len(dataset), max_items)

    for i in range(n):
        image, _label = dataset[i]
        if hasattr(image, "shape"):
            shape = tuple(image.shape)
        else:
            arr = np.asarray(image)
            shape = tuple(arr.shape)

        if len(shape) == 3:
            channels.append(shape[0] if shape[0] <= 4 else shape[2])
            if shape[0] <= 4:
                heights.append(shape[1])
                widths.append(shape[2])
            else:
                heights.append(shape[0])
                widths.append(shape[1])
        elif len(shape) == 2:
            channels.append(1)
            heights.append(shape[0])
            widths.append(shape[1])

    return {
        "height_min": int(np.min(heights)),
        "height_max": int(np.max(heights)),
        "width_min": int(np.min(widths)),
        "width_max": int(np.max(widths)),
        "channels_observed": sorted(set(channels)),
    }


def normalize_for_display(image) -> np.ndarray:
    if torch is not None and isinstance(image, torch.Tensor):
        image = image.detach().cpu().numpy()
        image = np.moveaxis(image, 0, -1)
    image = np.asarray(image)
    if image.ndim == 2:
        return image
    if image.shape[-1] == 1:
        return image[..., 0]
    return image


def plot_samples(dataset, n: int = 12, seed: int = 42, title: str = "Exemples GTSRB"):
    rng = random.Random(seed)
    indices = rng.sample(range(len(dataset)), k=min(n, len(dataset)))
    cols = 4
    rows = int(np.ceil(len(indices) / cols))
    fig, axes = plt.subplots(rows, cols, figsize=(12, 3 * rows))
    axes = np.atleast_1d(axes).ravel()

    for ax, idx in zip(axes, indices):
        image, label = dataset[idx]
        ax.imshow(normalize_for_display(image))
        ax.set_title(f"label={label}")
        ax.axis("off")

    for ax in axes[len(indices):]:
        ax.axis("off")

    fig.suptitle(title)
    fig.tight_layout()
    return fig


def plot_class_histogram(distribution: Counter, title: str):
    labels = sorted(distribution.keys())
    values = [distribution[k] for k in labels]
    fig, ax = plt.subplots(figsize=(12, 4))
    ax.bar(labels, values)
    ax.set_title(title)
    ax.set_xlabel("Classe")
    ax.set_ylabel("Nombre d'images")
    ax.set_xticks(labels)
    ax.set_xticklabels(labels, rotation=90)
    fig.tight_layout()
    return fig


def part1_observations_template(summary: dict, shape_stats: dict) -> str:
    return f"""
Observations de base sur GTSRB

- Nombre total d'images d'entraînement : {summary['n_train_total']}
- Nombre d'images de test : {summary['n_test']}
- Nombre de classes attendu : {summary['n_classes_expected']}
- Nombre de classes observé dans le train : {summary['n_classes_train_observed']}
- Nombre de classes observé dans le test : {summary['n_classes_test_observed']}
- Split interne proposé : train={summary['n_train_after_split']} / val={summary['n_val']}
- Tailles observées : hauteur {shape_stats['height_min']}..{shape_stats['height_max']}, largeur {shape_stats['width_min']}..{shape_stats['width_max']}
- Canaux observés : {shape_stats['channels_observed']}

Commentaires à compléter dans le rapport

- Le dataset n'est pas équilibré : vérifier l'histogramme par classe.
- Les tailles d'image varient : un redimensionnement sera nécessaire avant entraînement.
- Les variations de contraste, cadrage et luminosité justifient l'usage d'augmentations de données.
- Un split train/validation doit être fixé explicitement pour suivre la généralisation.
""".strip()


def save_text_report(text: str, output_path: str | Path) -> Path:
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(text + "\n", encoding="utf-8")
    return output_path


def run_basic_part1(root: str | Path = DEFAULT_DATA_ROOT, download: bool = False, val_ratio: float = 0.2):
    train_dataset = load_gtsrb("train", root=root, download=download)
    test_dataset = load_gtsrb("test", root=root, download=download)
    summary = summarize_dataset(train_dataset, test_dataset, val_ratio=val_ratio)
    shape_stats = inspect_image_shapes(train_dataset, max_items=min(2000, len(train_dataset)))
    train_dist = class_distribution(train_dataset)
    test_dist = class_distribution(test_dataset)
    observations = part1_observations_template(summary, shape_stats)
    return {
        "train_dataset": train_dataset,
        "test_dataset": test_dataset,
        "summary": summary,
        "shape_stats": shape_stats,
        "train_distribution": train_dist,
        "test_distribution": test_dist,
        "observations": observations,
    }
