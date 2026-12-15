"""Projeto backend do Portal Modelo: site de desenvolvimento e constraints."""

from zope.i18nmessageid import MessageFactory

import logging


__version__ = "1.0.0"

PACKAGE_NAME = "project"

_ = MessageFactory(PACKAGE_NAME)

logger = logging.getLogger(PACKAGE_NAME)
