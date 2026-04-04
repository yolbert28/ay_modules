from odoo import fields, models

class ResUsers(models.Model):
    _inherit = "res.users"
    
    error_sound_path = fields.Char(related="company_id.sound.file_path", readonly=True)