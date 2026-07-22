    /** @odoo-module */

import { registry } from "@web/core/registry";
import { IntegerField, integerField }from "@web/views/fields/integer/integer_field";
import { standardFieldProps }from "@web/views/fields/standard_field_props";

export class IntegerProgressField extends IntegerField {

    // Getter: returns current value
    get formattedValue() {
        return this.props.record.data[this.props.name] || 0;
    }

    // Getter: returns CSS class based on value
    get progressBarClass() {
        const val = this.formattedValue;
        if (val >= 75) return "bg-success";
        if (val >= 40) return "bg-warning";
        return "bg-danger";
    }

    // Getter: returns width style
    get progressBarStyle() {
        const val = Math.min(100, Math.max(0, this.formattedValue));
        return `width: ${val}%`;
    }

    // Handle user input in edit mode
    onInputChange(ev) {
        const val = parseInt(ev.target.value) || 0;
        this.props.record.update({
            [this.props.name]: val,
        });
    }

}

// Set the NEW template (not inheriting)
IntegerProgressField.template ="school.IntegerProgressField";

// Props validation
IntegerProgressField.props = {
    ...standardFieldProps,
};

// Define and register
export const integerProgressField = {
    ...integerField,
    component: IntegerProgressField,
    displayName: "Progress Bar",
    supportedTypes: ["integer"],
};

registry.category("fields").add("int_progress", integerProgressField);
