"""Installable standalone LAM LAPA DINO policy plugin for LeRobot."""

try:
    import lerobot  # noqa: F401
except ImportError as exc:
    raise ImportError("lerobot must be installed before importing lerobot_policy_lam_lapa_dino.") from exc

from lerobot_policy_lam_lapa_dino.configuration_lam import LAMConfig
from lerobot_policy_lam_lapa_dino.modeling_lam import LAMPolicy
from lerobot_policy_lam_lapa_dino.processor_lam import make_lam_lapa_dino_pre_post_processors

__all__ = [
    "LAMConfig",
    "LAMPolicy",
    "make_lam_lapa_dino_pre_post_processors",
]
