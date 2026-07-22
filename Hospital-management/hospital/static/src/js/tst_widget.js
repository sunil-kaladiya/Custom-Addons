/** @odoo-module **/
import publicWidget from "@web/legacy/js/public/public_widget";
import { rpc } from "@web/core/network/rpc";

publicWidget.registry.TestWidget = publicWidget.Widget.extend({
    selector:'.test_container',
    events: {
        'click .btn-submit':'onclickSubmit',
    },
    init:function(){
//        debugger
        var def = this._super.apply(this, arguments);
        return def;
    },
    start:function(){
//        debugger
        var def = this._super.apply(this, arguments);
        return def;
    },
    onclickSubmit:async function(ev){
        debugger
        let vals = {
            'patient_name':'yest',
            'sex':'male',
            'doc':'asdasdasd',
        }
        await rpc("/book/appointment", {
            params:vals
        }).then((res)=>{
            debugger
        });
     }
});