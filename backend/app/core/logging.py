"""
Configuration centralisée du système de journalisation (logging) pour le projet Kasa.

Définit le format standard des messages de log : Date | Heure | Niveau | Message.
"""

import logging
import sys


def setup_logging() -> logging.Logger:
    """
    Initialise et configure le logger principal de l'application.

    Returns:
        logging.Logger: Instance du logger configurée.
    """
    # Format personnalisé : Date | Heure | Niveau | Message
    log_format = "%(asctime)s | %(levelname)-8s | %(message)s"
    date_format = "%Y-%m-%d | %H:%M:%S"

    # Handler pour la sortie standard (console)
    stream_handler = logging.StreamHandler(sys.stdout)
    stream_handler.setFormatter(logging.Formatter(fmt=log_format, datefmt=date_format))

    # Configuration du logger racine
    logger = logging.getLogger("kasa")
    logger.setLevel(logging.INFO)

    # Éviter la duplication des handlers
    if not logger.handlers:
        logger.addHandler(stream_handler)

    return logger


# Instance globale du logger
logger = setup_logging()
