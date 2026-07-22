/** @odoo-module */

import { CharField } from "@web/views/fields/char/char_field";
import { registry } from "@web/core/registry";
import { useService } from "@web/core/utils/hooks";

export class MyWidget extends CharField {
    setup() {
        super.setup();
        this.orm = useService("orm");
        this.notification = useService("notification");
    }

    async onButtonClick() {
        try {
            await this.orm.call(
                this.props.record.resModel,
                "my_python_method",
                [this.props.record.resId],
            );

            this.notification.add("Done!", { type: "success" });

        } catch (error) {
            this.notification.add("Error occurred", { type: "danger" });
            console.error(error);
        }
    }
}

MyWidget.template = "school.MyWidget";

registry.category("fields").add("my_widget", {
    component: MyWidget,
    displayName: "My Widget",
    supportedTypes: ["char"],
});