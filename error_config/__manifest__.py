{
    "name": "(AY) - Error Config",
    'post_init_hook': 'post_init_hook',
    "version": "17.0.1.1.0",
    "category": "Error config",
    "summary": """Configurations for those damn problems.""",
    "author": "Alvin Angulo, Yolbert Torrealba",
    "contributor": [
        "https://github.com/yolbert28",
        "https://github.com/Alvix11",
    ],
    "depends": ["base", "base_setup"],
    "data": [
        "security/ir.model.access.csv",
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
