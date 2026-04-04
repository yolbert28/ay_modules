from . import models
from odoo import api, SUPERUSER_ID

def post_init_hook(env):
    env['sound'].sync_audio_files()