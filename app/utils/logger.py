"""
Journalisation unifiée du projet.

Un seul point d'entrée `get_logger` pour que tous les modules partagent
le même format de logs.
"""

from __future__ import annotations

import logging
import sys

_LOG_FORMAT = "%(asctime)s | %(levelname)-8s | %(name)-22s | %(message)s"
_DATE_FORMAT = "%H:%M:%S"

_configured = False


def get_logger(name: str, level: int = logging.INFO) -> logging.Logger:
    """Retourne un logger configuré de façon cohérente.

    Args:
        name: nom du logger (généralement `__name__`).
        level: niveau de log.
    """
    global _configured
    if not _configured:
        handler = logging.StreamHandler(sys.stdout)
        handler.setFormatter(logging.Formatter(_LOG_FORMAT, datefmt=_DATE_FORMAT))
        root = logging.getLogger()
        root.setLevel(level)
        root.addHandler(handler)
        _configured = True

    logger = logging.getLogger(name)
    logger.setLevel(level)
    return logger
