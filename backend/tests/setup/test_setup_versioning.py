"""Large files and images can be versioned: the CMFEditions guard is disabled."""

from plone import api
from plone.app.versioningbehavior.behaviors import IVersioningSupport
from plone.namedfile.file import NamedBlobFile
from portalbrasil.legislativo.setuphandlers import LARGE_FILE_MODIFIER
from Products.CMFEditions.ModifierRegistryTool import ModifierRegistryTool
from zope.event import notify
from zope.lifecycleevent import ObjectModifiedEvent

import pytest


#: One byte above the CMFEditions default limit (26214400).
LARGE_SIZE = 26214401


class TestLargeFileVersioning:
    @pytest.fixture(autouse=True)
    def _setup(self, portal) -> None:
        """Bind the site and its versioning tools, and version File automatically.

        The test site's File type has neither the versioning behavior nor an
        automatic versioning policy; production has both, which is what this
        mirrors.
        """
        self.portal = portal
        self.portal_modifier: ModifierRegistryTool = portal.portal_modifier
        self.repository = portal.portal_repository
        fti = portal.portal_types["File"]
        if "plone.versioning" not in fti.behaviors:
            fti.behaviors = (*fti.behaviors, "plone.versioning")
        types = list(self.repository.getVersionableContentTypes())
        self.repository.setVersionableContentTypes([*types, "File"])
        self.repository.addPolicyForContentType("File", "at_edit_autoversion")

    def _create_large_file(self):
        """Create a File over the limit, replacing one left by an earlier test."""
        with api.env.adopt_roles(["Manager"]):
            if "large-file" in self.portal:
                api.content.delete(obj=self.portal["large-file"])
            content = api.content.create(
                container=self.portal,
                type="File",
                id="large-file",
                title="Large file",
                file=NamedBlobFile(
                    data=b"0" * LARGE_SIZE,
                    contentType="application/pdf",
                    filename="large.pdf",
                ),
            )
        return content

    def test_modifier_disabled(self):
        """The large-file versioning guard is disabled after install."""
        modifier = self.portal_modifier.get(LARGE_FILE_MODIFIER)
        assert modifier is not None
        assert modifier.isEnabled() is False

    def test_file_is_versionable(self):
        """File is a versioned type, so the edit below creates a version."""
        content = self._create_large_file()
        assert IVersioningSupport.providedBy(content) is True
        assert self.repository.isVersionable(content) is True

    def test_edit_large_file(self):
        """Editing a file over 25 MiB creates a version instead of failing."""
        content = self._create_large_file()
        versions = len(self.repository.getHistoryMetadata(content))
        content.title = "Large file renamed"
        content.setModificationDate(content.modified() + 1)
        content.reindexObject()
        notify(ObjectModifiedEvent(content))
        assert len(self.repository.getHistoryMetadata(content)) == versions + 1
