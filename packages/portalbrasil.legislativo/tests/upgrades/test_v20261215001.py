"""Upgrade to 20261215001: Plone 6.2.4, with the pending steps of its core profile."""

from portalbrasil.legislativo.upgrades.v20261215001 import upgrade_core
from Products.GenericSetup.tool import SetupTool

import pytest


PROFILE = "portalbrasil.legislativo:base"
CORE_PROFILE = "Products.CMFPlone:plone"
SOURCE = "20261202001"
DESTINATION = "20261215001"


class TestUpgrade:
    """The step from ``20261202001`` to ``20261215001``."""

    @pytest.fixture(autouse=True)
    def _setup(self, portal) -> None:
        """Bind the setup tool and put the site back at the source version."""
        self.setup_tool: SetupTool = portal.portal_setup
        self.setup_tool.setLastVersionForProfile(PROFILE, SOURCE)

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

        assert [(s["ssource"], s["sdest"]) for s in steps] == [(SOURCE, DESTINATION)]

    def test_reaches_destination(self):
        """Running the step records the destination version of the base profile."""
        self.setup_tool.upgradeProfile(PROFILE)

        assert self.setup_tool.getLastVersionForProfile(PROFILE) == (DESTINATION,)
        assert self.setup_tool.listUpgrades(PROFILE) == []

    def test_runs_core_steps_when_recorded(self):
        """A site that records the core profile gets its pending 6.2.4 steps."""
        self.setup_tool.setLastVersionForProfile(CORE_PROFILE, "6206")

        upgrade_core(self.setup_tool)

        assert self.setup_tool.getLastVersionForProfile(CORE_PROFILE) == ("6207",)
