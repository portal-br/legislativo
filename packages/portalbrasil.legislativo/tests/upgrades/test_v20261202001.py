"""Upgrade to 20261202001: the large-file versioning guard is disabled on existing sites."""

from portalbrasil.legislativo.setuphandlers import LARGE_FILE_MODIFIER
from portalbrasil.legislativo.upgrades.v20261202001 import disable_large_file_guard
from Products.GenericSetup.tool import SetupTool

import pytest


PROFILE = "portalbrasil.legislativo:base"
SOURCE = "20261113001"
DESTINATION = "20261202001"


class TestUpgrade:
    """The step from ``20261113001`` to ``20261202001``."""

    @pytest.fixture(autouse=True)
    def _setup(self, portal) -> None:
        """Bind the setup tool, put the site back at the source version, and re-enable the guard."""
        self.setup_tool: SetupTool = portal.portal_setup
        self.setup_tool.setLastVersionForProfile(PROFILE, SOURCE)
        self.modifier = portal.portal_modifier.get(LARGE_FILE_MODIFIER)
        self.modifier.edit(enabled=True, title=self.modifier.title)

    def _steps(self) -> list[dict]:
        """Return the upgrade steps available from the source version.

        ``listUpgrades`` gives the steps of an ``upgradeSteps`` group as one
        list, and a lone ``upgradeStep`` as a bare info.
        """
        steps: list[dict] = []
        for entry in self.setup_tool.listUpgrades(PROFILE):
            steps.extend(entry if isinstance(entry, list) else [entry])
        return steps

    def test_available(self):
        """The site at the source version is offered exactly this step."""
        steps = self._steps()

        assert (SOURCE, DESTINATION) in [(s["ssource"], s["sdest"]) for s in steps]

    def test_reaches_destination(self):
        """Running the step records the destination version of the base profile."""
        self.setup_tool.upgradeProfile(PROFILE, dest=DESTINATION)

        assert self.setup_tool.getLastVersionForProfile(PROFILE) == (DESTINATION,)
        assert [(s["ssource"], s["sdest"]) for s in self._steps()] == [
            (DESTINATION, "20261215001"),
        ]

    def test_disables_modifier(self):
        """The upgrade disables the large-file versioning guard of an existing site."""
        assert self.modifier.isEnabled() is True

        self.setup_tool.upgradeProfile(PROFILE)

        assert self.modifier.isEnabled() is False

    def test_keeps_modifier_title(self):
        """Disabling the guard keeps the title the modifier had."""
        title = self.modifier.title

        disable_large_file_guard(self.setup_tool)

        assert self.modifier.isEnabled() is False
        assert self.modifier.title == title
