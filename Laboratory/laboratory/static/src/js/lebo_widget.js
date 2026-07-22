/** @odoo-module **/
import publicWidget from "@web/legacy/js/public/public_widget";
import { rpc } from "@web/core/network/rpc";

publicWidget.registry.laboratoryWidget = publicWidget.Widget.extend({
      selector:'.appointment_container , .test_container',
      events: {
        'click .btn-submit':'_onSubmitAppointment',
        'click .btn-update':'_UpdateAppointment',
        'click .btn-sub':'_updatePatient',
//        'click .js_remove_address' : '_remove_address',

      },
       init:function(){
//        debugger
        var def = this._super.apply(this, arguments);
        return def;
     },
     start:function(){
//        debugger
        var def = this._super.apply(this, arguments);
        const appointment_id = $("#appointment_id").val();

//            if (appointment_id) {
//
//                $("#btn_create").hide();
//                $("#btn_update").show();
//            } else {
//
//                $("#btn_update").hide();
//                $("#btn_create").show();
//            }
     },
      _onSubmitAppointment:async function(ev){
            debugger
                    let name = $('#name').val();
                    let family = $('#family').val();
                    let age = $('#age').val();
                    let doctor_id = $('#doctor_id').val();
                    let date = $('#date').val();

                    await rpc('/appointments/create', {
                        name:name,
                        family:family,
                        age:age,
                        doctor_id:doctor_id,
                        date:date,
                    }).then((res)=>{
                        debugger
                        window.location.href = '/appointments/list';

                    });
      },

      _updatePatient:async function(ev){
//         debugger

                var tr = $(ev.currentTarget).closest('tr');
                var appointment_id = tr.data('id');


            window.location.href = '/appointments/' + appointment_id +'?mode=update';
            },

      _UpdateAppointment: async function(ev){
         debugger

                let name = $('#name').val();
                let family = $('#family').val();
                let age = $('#age').val();
                let doctor_id = $('#doctor_id').val();
                let date = $('#date').val();
                let appointment_id = $('#appointment_id').val();

                await rpc('/appointments/update',{
                     appointment_id,
                     name,
                     family,
                     age,
                     doctor_id,
                     date,
                 }).then((res)=>{
                        debugger
                        window.location.href = '/appointments/list';

                    });
              }


//      _remove_address : async function(ev){
//
//      }



});



















//                    let name = $('#name').val();
//                    let family = $('#family').val();
//                    let age = $('#age').val();
//                    let doctor_id = $('#doctor_id').val();
//                    let date = $('#date').val();
//                    let appointment_id = $('#appointment_id').val();
//
//                    let url = appointment_id ? '/appointments/update' : '/appointments/create';
//                    let data = appointment_id ? {appointment_id, name, family, age, doctor_id, date}
//                                              : {name, family, age, doctor_id, date};
//
//                    await rpc(url, data).then((res)=>{
//                        debugger
//                        window.location.href = '/appointments/list';
//                    });




//In Odoo (legacy JS framework), widgets and actions have lifecycle methods.
//start() is one of those methods and is executed after:
//
//The widget is created
//
//The DOM is ready
//
//The template is rendered
//
//So inside start(), you can safely access elements from the page using jQuery ($("#id")).