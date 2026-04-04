from odoo import fields, models

class ResCompany(models.Model):
    _inherit = "res.company"
    
    sound = fields.Many2one("sound", string="Sound")
    