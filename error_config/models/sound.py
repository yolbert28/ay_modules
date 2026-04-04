import os
from odoo import api, fields, models, modules

class Sound(models.Model):
    _name = "sound"
    _rec_name = "name"
    
    name = fields.Char(string="Name of the sound")
    duration = fields.Integer(string="Duration (sec)")
    file_path = fields.Char('Ruta del Archivo')

    @api.model
    def sync_audio_files(self):
        # 1. Obtener la ruta física del módulo
        module_path = modules.get_module_path('error_config')
        audio_dir = os.path.join(module_path, 'static/src/audio')

        if not os.path.exists(audio_dir):
            return

        # 2. Listar archivos .mp3 o .wav
        audio_files = [f for f in os.listdir(audio_dir) if f.endswith(('.mp3', '.wav'))]

        for file_name in audio_files:
            # Evitar duplicados basados en el nombre
            existing = self.search([('name', '=', file_name)], limit=1)
            if not existing:
                self.create({
                    'name': file_name,
                    'file_path': f'/error_config/static/src/audio/{file_name}'
                })