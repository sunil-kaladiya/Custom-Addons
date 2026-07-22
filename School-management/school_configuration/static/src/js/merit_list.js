/** @odoo-module **/

import publicWidget from "@web/legacy/js/public/public_widget";
import { rpc } from "@web/core/network/rpc";

publicWidget.registry.MeritList = publicWidget.Widget.extend({

    selector: '.merit_container',

    events: {
        'click .merit_btn': '_onClickMerit',
        'change #course_id': '_onChangeCourse',
    },

    start() {

        this.current_round = 'round1';

        this.loadMerit(this.current_round);

        return this._super(...arguments);
    },

    _onClickMerit(ev) {
        debugger
        this.current_round = ev.currentTarget.dataset.type;

        this.loadMerit(this.current_round);

    },

    _onChangeCourse() {
        debugger
        this.loadMerit(this.current_round);

    },

    async loadMerit(merit_type) {
        debugger
        const course_id = this.$('#course_id').val();

        const result = await rpc(
            '/merit/json',
            {
                merit_type: merit_type,
                course_id: course_id,
            }
        );

        let rows = '';

        result.forEach((m) => {

            rows += `

                <tr>
                    <td>${m.reg_code}</td>
                    <td>${m.name}</td>
                    <td>${m.course}</td>
                    <td>${m.merit_type}</td>
                    <td>${m.merit_date}</td>
                    <td>${m.status}</td>
                </tr>

            `;

        });

        this.$('#result').html(rows);

    },

});



















///** @odoo-module **/
//
//import publicWidget from "@web/legacy/js/public/public_widget";
//import { rpc } from "@web/core/network/rpc";
//
//publicWidget.registry.MeritList = publicWidget.Widget.extend({
//
//    selector: '.merit_container',
//
//    events: {
//        'click .merit_btn': '_onClickMerit',
//    },
//     init:function(){
//        var def = this._super.apply(this, arguments);
//        return def;
//    },
//    start:function(){
//
//           this.loadMerit('round1');
//
//          return this._super(...arguments);
//    },
//
//    async _onClickMerit(ev) {
//
//        const merit_type =ev.currentTarget.dataset.type;
//
////        const course_id = this.$('#course_id').val();
//
//        this.loadMerit(merit_type);
//
//    },
//
//    async loadMerit(merit_type) {
//
//        const result = await rpc(
//            '/merit/' + merit_type,
//            {
////                course_id: course_id
//            }
//        );
//
//        let rows = '';
//
//        result.forEach((m) => {
//
//            rows += `
//
//                <tr>
//
//                    <td>${m.merit_no}</td>
//
//                    <td>${m.name}</td>
//
//                    <td>${m.course}</td>
//
//                    <td>${m.merit_type}</td>
//
//                    <td>${m.merit_date}</td>
//
//                    <td>${m.status}</td>
//
//                </tr>
//            `;
//
//        });
//
//        this.$('#result').html(rows);
//
//    },
//
//});








//        let last_round = localStorage.getItem('merit_round');
//
//                if (last_round) {
//                    this.loadMerit(last_round);
//                }
//        localStorage.setItem('merit_round',merit_type);





































///** @odoo-module **/
//
//import publicWidget from "@web/legacy/js/public/public_widget";
//
//publicWidget.registry.MeritList = publicWidget.Widget.extend({
//
//    selector: '.merit_container',
//
//    events: {
//        'click .merit_btn': '_onClickMerit',
//    },
//
//    async _onClickMerit(ev) {
//        debugger
//        const merit_type = ev.currentTarget.dataset.type;
//
//        const response = await fetch(
//            '/merit/' + merit_type,
//            {
//                method: "POST",
//                headers: {
//                    "Content-Type": "application/json",
//                },
//                body: JSON.stringify({})
//            }
//        );
//
//        const result = await response.json();
//
//        let rows = '';
//
//        result.result.forEach((m) => {
//
//            rows += `
//                <tr>
//                    <td>${m.merit_no}</td>
//
//                    <td>${m.name}</td>
//
//                    <td>${m.course}</td>
//
//                    <td>${m.merit_type}</td>
//
//                    <td>${m.merit_date}</td>
//
//                    <td>${m.status}</td>
//                </tr>
//            `;
//
//        });
//
//        this.$('#result').html(rows);
//
//    },
//
//});
//
//
//





























//import publicWidget from "@web/legacy/js/public/public_widget";
//import ajax from "@web/legacy/js/core/ajax";
//
//publicWidget.registry.MeritList = publicWidget.Widget.extend({
//
//    selector: '.container',
//
//    events:
//        'click .merit_btn': '_onClickMerit',
//    },
//
//
//    async _onClickMerit(ev) {
//        debugger
//        let merit_type =
//            ev.currentTarget.dataset.type;
//
//        const result = await ajax.jsonRpc(
//            '/merit/' + merit_type,
//        );
//
//        let rows = '';
//
//        result.forEach((m) => {
//
//            rows += `
//
//                <tr>
//
//                    <td>${m.merit_no}</td>
//
//                    <td>${m.name}</td>
//
//                    <td>${m.course}</td>
//
//                    <td>${m.merit_type}</td>
//
//                    <td>${m.merit_date}</td>
//
//                    <td>
//
//                        <span class="badge bg-success">
//                            ${m.status}
//                        </span>
//
//                    </td>
//
//                </tr>
//
//            `;
//
//        });
//
//        this.$('#result').html(rows);
//
//    },
//
//});
//












//
///** @odoo-module **/
//
//import { Component, useState, mount } from "@odoo/owl";
//import { rpc } from "@web/core/network/rpc";
//
//class MeritList extends Component {
//
//    static template = "school_configuration.MeritList";
//
//    setup() {
//
//        this.state = useState({
//            merits: [],
//        });
//
//    }
//
//    async loadMerit(type) {
//
//        const result = await rpc(
//            '/merit/' + type
//        );
//
//        this.state.merits = result;
//
//    }
//}
//
//document.addEventListener("DOMContentLoaded", () => {
//
//    const target =
//        document.getElementById("merit_list");
//
//    if (target) {
//
//        mount(MeritList, target);
//
//    }
//
//});





//
///** @odoo-module **/
//
//import { Component, useState }from "@odoo/owl";
//import { jsonrpc }from "@web/core/network/rpc";
//import { mount }from "@odoo/owl";
//
//
//class MeritComponent extends Component {
//
//    static template ="school_configuration.MeritComponent";
//
//    setup() {
//
//        this.state = useState({
//
//            merits: [],
//
//        });
//
//    }
//
//    async loadMerit(type) {
//
//        const result = await jsonrpc(
//
//            '/merit/' + type
//
//        );
//
//        this.state.merits = result;
//
//    }
//
//}
//
//
//mount(
//
//    MeritComponent,
//
//    document.getElementById("merit_component")
//
//)