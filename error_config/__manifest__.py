{
    "name": "(AY) - Error Config",
    "version": "17.0.1.1.0",
    "category": "Error config",
    "summary": """Configurations for those damn problems.""",
    "author": "Alvin Angulo, Yolbert Torrealba",
    "depends": ["base"],
    "data": [
        "views/res_config_setting_views.xml"
    ],
    "assets": {
        "web.assets_backend": [
            "error_config/static/src/**/*",
        ],
    },
    "license": "AGPL-3",
    "installable": True,
    "auto_install": False,
    "application": False,
}
