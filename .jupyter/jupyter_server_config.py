c = get_config()

# Permite executar JupyterLab em ambientes de desenvolvimento que usam root (ex.: container).
c.ServerApp.allow_root = True

# Evita falhas do gerenciador de extensoes online em ambientes restritos.
c.LabApp.extension_manager = "readonly"
