/** @odoo-module **/
import { ErrorDialog } from "@web/core/errors/error_dialogs";
import { patch } from "@web/core/utils/patch";

patch(ErrorDialog.prototype, {
    setup() {
        super.setup();

        const audio = new Audio("/faah_error_sound/static/src/audio/faaah.mp3");
        
        // Lo reproducimos inmediatamente al abrirse la ventana
        audio.play().catch(e => {
            console.log("El navegador bloqueó el autoplay hasta que interactúes con la página.");
        });

    }
});