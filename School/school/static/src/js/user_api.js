/** @odoo-module **/

import { Component, useState, onWillStart } from "@odoo/owl";
import { registry } from "@web/core/registry";
import { _t } from "@web/core/l10n/translation";
import { useService } from "@web/core/utils/hooks";
import { standardFieldProps } from "@web/views/fields/standard_field_props";
import { rpc } from "@web/core/network/rpc";

export class UserWidget extends Component {
    static props = { ...standardFieldProps };
    setup() {
        debugger    
        this.rpc = rpc;

        this.state = useState({
            users: [],
            selectedUserId: null,
            userDetail: null,
        });

        onWillStart(async () => {
            debugger
            await this.loadUsers();
            const Value = this.props.record.data[this.props.name];
            if (Value) {
                const user = this.state.users.find(u => u.name === Value);
                if (user){
                    this.state.selectedUserId = user.id;
                    this.state.userDetail = user;
                }
            }
        });
    }

    async loadUsers() {
        debugger
        const result = await this.rpc("/api/users/data", {});
        this.state.users = result;
    }

    async onUserChange(ev) {
        debugger
        const userId = parseInt(ev.target.value);
        this.state.selectedUserId = userId;

        const user = this.state.users.find(u => u.id === userId);

        this.props.record.update({
            [this.props.name]: user ? user.name : false,
        });

            this.state.userDetail = user;

        if (!userId) return;

        const res = await this.rpc("/api/user/detail", { user_id: userId });

        if (res.success) {
            this.state.userDetail = res.data;
        }
    }
}

UserWidget.template = "school.UserApiField";
export const UserWidgetComponent = {
    component: UserWidget,
    displayName: _t("Users"),
    supportedTypes: ["char"],
};
registry.category("fields").add("user_widget_action", UserWidgetComponent);


































//        const userId = parseInt(ev.target.value);
//        const user = this.state.users.find(u => u.id === userId);
//        const value = user ? { id: user.id, display_name: user.name } : false;
//        this.props.record.update({ [this.props.name]: value });
//
//        this.state.selectedUserId = userId;
//
//            if (!userId) {
//                this.state.userDetail = null;
//                return;
//            }
//            try {
//                const result = await this.rpc("/api/user/detail", {
//                    user_id: userId,
//                });
//
//                if (result.success) {
//                    this.state.userDetail = result.data;
//                }
//            } catch (error) {
//                console.error("Error user detail:", error);
//                }




//
//
//
//async onUserChange(ev) {
//    const userId = parseInt(ev.target.value);
//    this.state.selectedUserId = userId;
//
//    const user = this.state.users.find(u => u.id === userId);
//
//    // Update field
//    this.props.record.update({
//        [this.props.name]: user ? user.name : false,
//    });
//
//    // Immediate correct display
//    this.state.userDetail = user
//        ? { id: user.id, name: user.name }
//        : null;
//
//    if (!userId) return;
//
//    try {
//        const result = await this.rpc("/api/user/detail", {
//            user_id: userId,
//        });
//
//        console.log("API:", result.data);
//
//        if (result.success) {
//            this.state.userDetail = { ...result.data };
//        }
//    } catch (error) {
//        console.error(error);
//    }
//}
//
//
//
//


//
//
//
//async onUserChange(ev) {
//    const userId = parseInt(ev.target.value);
//    this.state.selectedUserId = userId;
//
//    //  Get user from already loaded list
//    const user = this.state.users.find(u => u.id === userId);
//
//    // Update field value
//    this.props.record.update({
//        [this.props.name]: user ? user.name : false,
//    });
//
//    // Show basic details immediately
//    this.state.userDetail = user ? { ...user } : null;
//
//    //  Optional: Fetch extra details from API
//    if (!userId) return;
//
//    try {
//        const result = await this.rpc("/api/user/detail", {
//            user_id: userId,
//        });
//
//        if (result.success) {
//            //  Replace with fresh data
//            this.state.userDetail = { ...result.data };
//        }
//    } catch (error) {
//        console.error("Error user detail:", error);
//    }
//}
//
//
//
//
//




















//import { Component, useState, onWillStart } from "@odoo/owl";
//import { registry } from "@web/core/registry";
//import { standardFieldProps } from "@web/views/fields/standard_field_props";
//import { integerField } from "@web/views/fields/integer/integer_field";
//import { useService } from "@web/core/utils/hooks";
//
//
//export class UserApiField extends Component {
//
//         setup() {
//            this.rpc = useService("rpc");
//
//            this.state = useState({
//                users: [],
//                selectedUserId: this.props.value || "",
//                userDetail: null,
//            });
//            onWillStart(async () => {
//                await this.loadUsers();
//            });
//        }
//        async loadUsers() {
//            try {
//                const result = await this.rpc("/api/users", {});
//
//                if (result.success) {
//                    this.state.users = result.data;
//                }
//            } catch (error) {
//                console.error("Error users:", error);
//            }
//        }
//        async onUserChange(ev) {
//            const userId = ev.target.value;
//
//            this.state.selectedUserId = userId;
//
//
//            this.props.update(userId ? String(userId) : false);
//
//            if (!userId) {
//                this.state.userDetail = null;
//                return;
//            }
//
//            try {
//                const result = await this.rpc("/api/user/detail", {
//                    user_id: userId,
//                });
//
//                if (result.success) {
//                    this.state.userDetail = result.data;
//                }
//            } catch (error) {
//                console.error("Error user detail:", error);
//            }
//        }
//    }
//
//
//
//
//UserApiField.template = "school.UserApiField";
//
//UserApiField.props = {
//    ...standardFieldProps,
//};
//
//UserApiField.supportedTypes = ["integer"];
//
//registry.category("fields").add("user_api_dropdown", UserApiField);











//    setup() {
//        this.rpc = useService("rpc");
//
//        this.state = useState({
//            users: [],
//            selectedUserId: this.props.value || "",
//            userDetail: null,
//        });
//        onWillStart(async () => {
//            await this.loadUsers();
//        });
//    }
//    async loadUsers() {
//        try {
//            const result = await this.rpc("/api/users", {});
//
//            if (result.success) {
//                this.state.users = result.data;
//            }
//        } catch (error) {
//            console.error("Error users:", error);
//        }
//    }
//
//
//    async onUserChange(ev) {
//        const userId = ev.target.value;
//
//        this.state.selectedUserId = userId;
//
//
//        this.props.update(userId ? parseInt(userId) : false);
//
//        if (!userId) {
//            this.state.userDetail = null;
//            return;
//        }
//
//        try {
//            const result = await this.rpc("/api/user/detail", {
//                user_id: userId,
//            });
//
//            if (result.success) {
//                this.state.userDetail = result.data;
//            }
//        } catch (error) {
//            console.error("Error user detail:", error);
//        }
//    }
//}










//import { registry } from "@web/core/registry";
//import { Component, useState, onWillStart } from "@odoo/owl";
//
//export class UserSelector extends Component {
//    setup() {
//        this.state = useState({
//            users: [],
//            selectedUserId: null,
//        });
//
//        onWillStart(async () => {
//            const response = await fetch('/api/user');
//            const data = await response.json();
//            this.state.users = data;
//        });
//    }
//
//    get selectedUser() {
//        return this.state.users.find(
//            u => u.id === parseInt(this.state.selectedUserId)
//        );
//    }
//}









///** @odoo-module **/
//
//import { Component, useState, onWillStart } from "@odoo/owl";
//import { registry } from "@web/core/registry";
//import { standardFieldProps } from "@web/views/fields/standard_field_props";
//import { integerField } from "@web/views/fields/integer/integer_field";
//
//export class UserApiField extends Component {
//
//    setup() {
//        this.state = useState({
//            users: [],
//        });
//
//        onWillStart(async () => {
//            await this.loadUsers();
//        });
//    }
//
//
//    async loadUsers() {
//        debugger
//        const response = await fetch('/api/users', {
//            method: 'POST',
//
//            headers: { 'Content-Type': 'application/json' },
//            body: JSON.stringify({})
//        });
//
//        const res = await response.json();
//
//        if (res.success) {
//            this.state.users = res.data;
//        }
//    }
//
//
//    async onChange(ev) {
//        debugger
//        const userId = parseInt(ev.target.value);
//        if (!userId) return;
//
//        const response = await fetch('/api/user/detail', {
//            method: 'POST',
//            headers: { 'Content-Type': 'application/json' },
//            body: JSON.stringify({ user_id: userId })
//        });
//
//        const res = await response.json();
//
//        if (res.success) {
//            const u = res.data;
//
//            await this.props.record.update({
//                [this.props.name]: u.id,
//                name: u.name,
//                email: u.email,
//                company: u.company,
//                phone: u.phone,
//                address: u.address,
//                state: u.state,
//                country: u.country,
//                photo: u.photo
//            });
//        }
//    }
//    get value() {
//        return this.props.record.data[this.props.name];
//    }
//}
//
//
//UserApiField.template = "school.UserApiField";
//
//
//UserApiField.props = {
//    ...standardFieldProps,
//};
//
//
//export const userApiField = {
//    ...integerField,
//    component: UserApiField,
//    displayName: "User API Dropdown",
//    supportedTypes: ["integer"],
//};
//
//registry.category("fields").add("user_api_dropdown", userApiField);








//import { Component, useState, onWillStart } from "@odoo/owl";
//import { registry } from "@web/core/registry";
//
//export class UserDropdown extends Component {
//    setup() {
//        this.state = useState({
//            users: [],
//            selectedUser: null,
//        });
//
//        onWillStart(async () => {
//            await this.loadUsers();
//        });
//    }
//
//    async loadUsers() {
//        try {
//            const response = await fetch("https://fake-json-api.mock.beeceptor.com/users");
//            const data = await response.json();
//            this.state.users = data;
//        } catch (error) {
//            console.error("API Error:", error);
//        }
//    }
//
//    onChange(ev) {
//        const userId = parseInt(ev.target.value);
//        this.state.selectedUser = this.state.users.find(
//            (user) => user.id === userId
//        );
//    }
//}
//
//UserDropdown.template = "school.UserApiField";
//
//registry.category("actions").add("user_widget_action", UserDropdown);


