from odoo import fields, models

class ResConfigSettings(models.TransientModel):
    _inherit = "res.config.settings"
    
    sound = fields.Many2one("sound", related="company_id.sound", readonly=False)
    
    def sync_audio_files(self):
        self.env['sound'].sync_audio_files()
        return True