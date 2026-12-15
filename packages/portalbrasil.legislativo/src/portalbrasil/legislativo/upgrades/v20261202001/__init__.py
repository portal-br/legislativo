"""Upgrade to 20261202001: allow versioning of files and images larger than 25 MiB."""

from portalbrasil.legislativo.setuphandlers import disable_large_file_versioning_guard
from Products.GenericSetup.tool import SetupTool


def disable_large_file_guard(setup_tool: SetupTool) -> None:
    """Disable the CMFEditions guard that refuses to version large files.

    :param setup_tool: The ``portal_setup`` tool.
    """
    disable_large_file_versioning_guard()
