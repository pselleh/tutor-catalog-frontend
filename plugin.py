from tutor import hooks

hooks.Filters.CONFIG_DEFAULTS.add_items([
    ("CATALOG_FRONTEND_HOST", "catalog.eadvantage.com"),
    ("CATALOG_FRONTEND_ROOT", "/var/www/catalog"),
])

hooks.Filters.ENV_PATCHES.add_item((
    "caddyfile",
    """
{{ CATALOG_FRONTEND_HOST }} {
    root * {{ CATALOG_FRONTEND_ROOT }}
    try_files {path} /index.html
    file_server
}
"""
))
