from odoo import fields, models

class IrHttp(models.AbstractModel):
    _inherit = "ir.http"
    
    def session_info(self):
        result = super(IrHttp, self).session_info()
        # Añadimos el path del sonido a la información de la sesión
        result['error_sound_path'] = self.env.user.error_sound_path
        return result