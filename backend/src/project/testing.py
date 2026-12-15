from plone.app.testing import applyProfile
from plone.app.testing import FunctionalTesting
from plone.app.testing import IntegrationTesting
from plone.app.testing import PloneSandboxLayer
from plone.testing.zope import WSGI_SERVER_FIXTURE
from portalbrasil.legislativo.testing import FIXTURE as LEGISLATIVO_FIXTURE


class Layer(PloneSandboxLayer):
    """Um site com o portalbrasil.legislativo e o projeto backend instalados."""

    defaultBases = (LEGISLATIVO_FIXTURE,)

    def setUpZope(self, app, configurationContext):
        import project

        self.loadZCML(package=project)

    def setUpPloneSite(self, portal):
        applyProfile(portal, "project:default")


FIXTURE = Layer()

INTEGRATION_TESTING = IntegrationTesting(
    bases=(FIXTURE,),
    name="ProjectLayer:IntegrationTesting",
)


FUNCTIONAL_TESTING = FunctionalTesting(
    bases=(FIXTURE, WSGI_SERVER_FIXTURE),
    name="ProjectLayer:FunctionalTesting",
)
