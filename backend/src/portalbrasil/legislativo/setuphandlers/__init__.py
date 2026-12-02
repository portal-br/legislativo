from plone import api
from portalbrasil.legislativo import logger
from portalbrasil.legislativo.setuphandlers.content import create_base_content
from Products.GenericSetup.tool import SetupTool


LARGE_FILE_MODIFIER = "AbortVersioningOfLargeFilesAndImages"


def disable_large_file_versioning_guard() -> None:
    """Disable the CMFEditions modifier that refuses to version large files.

    The modifier raises ``FileTooLargeToVersionError`` for any File or Image over
    25 MiB, which makes every edit of such an item fail, a rename included.
    Blob fields are versioned by reference (``CloneNamedFileBlobs``), so a new
    version does not copy the file data.

    Does nothing when the modifier is missing or already disabled.
    """
    portal_modifier = api.portal.get_tool("portal_modifier")
    modifier = portal_modifier.get(LARGE_FILE_MODIFIER)
    if modifier is None or not modifier.isEnabled():
        return
    # ``edit`` always assigns the title, so pass the current one along
    modifier.edit(enabled=False, title=modifier.title)
    logger.info("Disabled the %s versioning modifier.", LARGE_FILE_MODIFIER)


def post_install(context: SetupTool) -> None:
    """Post install script for the default profile.

    Disables the large-file versioning guard, then creates the base content.

    :param context: The ``portal_setup`` tool.
    """
    disable_large_file_versioning_guard()
    create_base_content(context)
