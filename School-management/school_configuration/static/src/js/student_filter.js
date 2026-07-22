/** @odoo-module **/

import publicWidget from "@web/legacy/js/public/public_widget";
import { rpc } from "@web/core/network/rpc";

publicWidget.registry.StudentFilter = publicWidget.Widget.extend({

    selector: '.student_filter_section',

    events: {
        'change #class_filter': '_onFilterChange',
        'change #course_filter': '_onFilterChange',
        'click #reset_filter': '_onResetFilter',
    },

    start() {
        debugger
        console.log("Student Filter Widget Loaded");
        return this._super(...arguments);

    },

    _onFilterChange() {
        debugger
        console.log("Filter Changed");
        this.loadStudents();

    },

    _onResetFilter() {
        debugger
        this.$('#class_filter').val('');
        this.$('#course_filter').val('');

        this.loadStudents();

    },

    async loadStudents() {
        debugger
        const class_id = this.$('#class_filter').val();
        const course_id = this.$('#course_filter').val();

        const result = await rpc('/student/filter',
            {
                class_id,
                course_id,
            }
        );

        console.log(result);

        let rows = '';

        result.forEach((stu, index) => {

            rows += `

                <tr>

                    <td>
                        <span class="badge bg-secondary">
                            ${index + 1}
                        </span>
                    </td>

                    <td>

                        <strong>${stu.name}</strong>

                        <br>

                        <small class="text-muted">
                            Student ID : ${stu.id}
                        </small>

                    </td>

                    <td>${stu.parent_name}</td>

                    <td>
                        <span class="badge bg-info text-dark">
                            ${stu.class_name}
                        </span>
                    </td>

                    <td>
                        <span class="badge bg-success">
                            ${stu.course_name}
                        </span>
                    </td>

                    <td class="text-center">

                        <a href="/student/${stu.id}"
                           class="btn btn-primary btn-sm rounded-pill">

                            View Profile

                        </a>

                    </td>

                </tr>

            `;

        });

        this.$('#student_table_body').html(rows);

    },

});