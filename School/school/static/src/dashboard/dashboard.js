/** @odoo-module **/

import { Component, onWillStart, useState } from "@odoo/owl";
import { registry } from "@web/core/registry";
import { rpc } from "@web/core/network/rpc";
import { useService } from "@web/core/utils/hooks";

class CustomDashboard extends Component {
    static template = "school.StudentDashboard";

    setup() {

        this.action = useService("action");

        this.state = useState({
            selectedGender: null,
            students: [],
            male: 0,
            female: 0,
        });

        this.onClickGender = (gender) => {
            this.loadData(gender);
        };

        onWillStart(async () => {
            await this.loadData();
        });
        this.openStudents = this.openStudents.bind(this);
        this.openStudentForm = this.openStudentForm.bind(this);

    }

    async loadData(gender = null) {
        const result = await rpc("/school/dashboard/by_gender", {
            gender: gender,
        });

        this.state.students = result.students || [];
        this.state.male = result.male;
        this.state.female = result.female;
        this.state.selectedGender = gender;
    }
    openStudents(gender) {
        const domain = [['gender', '=', gender]];

        this.action.doAction({
            type: 'ir.actions.act_window',
            name: 'Students',
            res_model: 'students.model',
            views: [
            [false, 'list'],
            [false, 'form']
            ],
            domain: domain,
            target: 'current',
        });
    }
    openStudentForm(studentId) {

        this.action.doAction({
            type: 'ir.actions.act_window',
            res_model: 'students.model',
            res_id: studentId,
            views: [[false, 'form']],
            target: 'current',
        });
    }
}

registry.category("actions").add("custom_dashboard", CustomDashboard);































///** @odoo-module **/
//
//import { Component, onWillStart, useState } from "@odoo/owl";
//import { registry } from "@web/core/registry";
//import { rpc } from "@web/core/network/rpc";
//
//class CustomDashboard extends Component {
//    static template = "school.StudentDashboard";
//    setup() {
//
//         this.state = useState({
//            students: [],
////            now: new Date().toLocaleString(),
//        });
//        onWillStart(async () => {
//            const result = await rpc("/school/students");
//            this.state.students = result.students || [];
//        });
//
////        mounted() {
////            console.log("mounted");
////            this.timer = setInterval(() => {
////                this.state.now = new Date().toLocaleString();
////            }, 1000);
////        }
////        updated() {
////            console.log("updated at", this.state.now);
////        }
////        willUnmount() {
////            clearInterval(this.timer);
////            console.log("timer cleared");
////        }
//
//    }
//}
//
//registry.category("actions").add("custom_dashboard", CustomDashboard);
