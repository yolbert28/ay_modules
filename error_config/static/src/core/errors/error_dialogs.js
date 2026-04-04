/** @odoo-module **/
import { ErrorDialog } from "@web/core/errors/error_dialogs";
import { patch } from "@web/core/utils/patch";
import { session } from "@web/session"

patch(ErrorDialog.prototype, {
    setup() {
        super.setup();

        const soundPath = session.error_sound_path || "/error_config/static/src/audio/faaah.mp3"

        const audio = new Audio(soundPath);
        
        // Lo reproducimos inmediatamente al abrirse la ventana
        audio.play().catch(e => {
            console.log("El navegador bloqueó el autoplay hasta que interactúes con la página.");
        });

    }
});