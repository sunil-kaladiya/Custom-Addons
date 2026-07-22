/** @odoo-module */

import { Component } from "@odoo/owl";
import { registry } from "@web/core/registry";
import { standardFieldProps }from "@web/views/fields/standard_field_props";

// Build from scratch using Component
export class ColorPickerField extends Component {

    // Setup runs when component is created
    setup() {
        // You can add onWillStart, onMounted etc. here
    }

    // Getter for current field value
    get value() {
        debugger
        return this.props.record.data[this.props.name]
            || "#ffffff";
    }

    // Handle color change
        onColorChange(ev) {
        this.props.record.update({
            [this.props.name]: ev.target.value,
        });
    }

}

// Template
ColorPickerField.template = "school.ColorPickerField";

// Props - tells Odoo what props this widget expects
ColorPickerField.props = {
    ...standardFieldProps,
};

// Register the widget
export const colorPickerField = {
    component: ColorPickerField,
    displayName: "Color Picker",
    supportedTypes: ["char"],
    extractProps: ({ attrs }) => {
        // Extract any custom attributes from XML here
        return {};
    },
};

registry.category("fields").add("colo_picker", colorPickerField);
