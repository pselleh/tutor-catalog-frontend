from tutor import hooks

hooks.Filters.CONFIG_DEFAULTS.add_items([
    ("CATALOG_FRONTEND_HOST", "catalog.centerforbusinessacceleration.com"),
    ("CATALOG_FRONTEND_ROOT", "/var/www/catalog"),
])

hooks.Filters.ENV_PATCHES.add_item((
    "caddyfile",
    """
catalog.centerforbusinessacceleration.com {
    root * /var/www/catalog

    try_files {path} /index.html

    file_server
}
"""
))

hooks.Filters.ENV_PATCHES.add_item((
    "local-docker-compose-services",
    """
caddy:
  volumes:
    - /var/www/catalog:/var/www/catalog:ro
"""
))
