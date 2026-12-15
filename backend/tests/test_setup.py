class TestSetup:
    def test_project_installed(self, installer):
        """O perfil do projeto está instalado."""
        assert installer.is_product_installed("project") is True

    def test_addon_installed(self, installer):
        """O perfil do projeto instala o portalbrasil.legislativo."""
        assert installer.is_product_installed("portalbrasil.legislativo") is True
