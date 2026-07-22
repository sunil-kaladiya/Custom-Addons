/** @odoo-module **/
import { publicWidget } from "@web/legacy/js/public/public_widget";

publicWidget.registry.SchoolPortalFix = publicWidget.Widget.extend({
    selector: '.o_portal_wrap',

    start() {
        this._super.apply(this, arguments);

        const targetElement = this.el.querySelector('.your-element-class');
        if (targetElement) {
            targetElement.textContent = "Your New Text";
        }
    },
});




























//import publicWidget from "@web/legacy/js/public/public_widget";
//
//publicWidget.registry.StudentPortal = publicWidget.Widget.extend({
//
//    selector:".o_student_portal",
//    events:
//       {
//         "click .student_row":"_onStudentClick",
//       },
//
//    start() {
//
//        return this._super(...arguments);
//
//    },
//
//
//
//    _onStudentClick(ev) {
//        debugger
//
//        const row = ev.currentTarget;
//
//        console.log("Student Selected",row);
//
//    },
//
//});
//
//export default publicWidget.registry.StudentPortal;