from odoo import http
from odoo.http import request
from odoo.tools import config
import json


class laboratory(http.Controller):

    @http.route(['/doctor'], auth="public", website=True)
    def doctor_list(self):
        doctors = request.env['hospital.doctors']
        Doctors = doctors.search([])
        return request.render("laboratory.doctors_template_custom", {
            'doctors': Doctors,
        })

    @http.route(['/appointments'],type='http',auth="user",website=True)
    def appointment_form(self,**kwargs):
        # mode = request.httprequest.args.get('mode')
        doctors = request.env['hospital.doctors']
        Doctors = doctors.search([])
        return request.render("laboratory.appointment_template_custom", {
            'doctors': Doctors,
            'appointment': False,
            # 'mode': mode,
        })

    @http.route(['/appointments/list'], type='http', auth="public", website=True,csrf=False)
    def appointment_list(self, **kwargs):
        appointment = request.env["hospital.appointment"]
        appointments = appointment.search([])
        return request.render("laboratory.book_appointment_temp", {
            "appointments": appointments,
        })

    @http.route('/appointments/create', type="json", auth="public", website=True)
    def book_appointments(self,name,family,age,date, **post):
        doctor_id = post.get('doctor_id')
        request.env['hospital.appointment'].sudo().create({
            'name' : name,
            'family' : family,
            'doctor_id':int(doctor_id),
            'age': age,
            'date': date,
        })
        return {"status": "success"}


    @http.route('/appointments/<int:appointment_id>', type='http', auth="user", website=True)
    def edit_appointment(self, appointment_id, **kwargs):
        # mode = request.httprequest.args.get('mode')
        appointment = request.env['hospital.appointment'].sudo().browse(appointment_id)
        doctors = request.env['hospital.doctors'].search([])
        return request.render("laboratory.appointment_template_custom", {
            'appointment': appointment,
            'doctors': doctors,
            # 'mode': mode,
        })



    @http.route('/appointments/update', type="json", auth="user", website=True)
    def update_appointment(self,name, family, age, date, doctor_id, **post):
        appointment_id = int(post.get('appointment_id'))
        appointments = request.env['hospital.appointment'].sudo().browse(appointment_id)
        appointments.write({
            'name': name,
            'family': family,
            'age': age,
            'date': date,
            'doctor_id': int(doctor_id),
        })
        return {"status": "success"}

    @http.route('/appointments/delete', type='http', auth='public', website=True)
    def delete_record(self, **kw):
        rec_id = kw.get('id')

        if rec_id:
            record = request.env['hospital.appointment'].sudo().browse(int(rec_id))
            if record.exists():
                record.unlink()

        return request.redirect('/appointments/list')



    # @http.route('/shop/address/remove', type='json', auth='user', website=True)
    # def remove_address(self, address_id):
    #     partner = request.env['res.partner'].sudo().browse(address_id)
    #
    #     if partner.exists():
    #         partner.unlink()
    #
    #     return True









    # @http.route('/appointments/update', type="json", auth="public", website=True)
    # def _update_patient(self, name, family, age, date, **post):
    #      patient = request.env['hospital.appointment'].sudo().search()
    #      doctor_id = post.get('doctor_id')
    #      patients=patient.write({
    #         'name': name,
    #         'family': family,
    #         'doctor_id': int(doctor_id),
    #         'age': age,
    #         'date': date,
    #      })
    #      return {"status": "success"}











    # @http.route('/appointments/create', type="json", auth="public" , website=True)
    # def book_appointments(self,**post):
    #     new_record = request.env['hospital.appointment'].sudo()
    #     customer = new_record.create({
    #         'name': post.get('name'),
    #         'family': post.get('family'),
    #         'age': post.get('age'),
    #         'doctor_id': post.get('doctor_id'),
    #         'date': post.get('date'),
    #       })
    #     return {"id": customer.id}












    # @http.route('/appointments', type="http", auth="public", website=True, methods=['POST'])
    # def create_appointment(self, **post):
    #     request.env['hospital.appointment'].sudo().create({
    #         'name': post.get('name'),
    #         'family': post.get('family'),
    #         'age': post.get('age'),
    #         'date': post.get('date'),
    #         'doctor_id': int(post.get('doctor_id')),
    #     })
    #
    #     return request.redirect('/appointments/list')








    # @http.route(['/appointments/submit'], type='json', auth="public")
    # def submit_appointment(self, **post):
    #     try:
    #         request.env["hospital.appointment"].sudo().create({
    #             "name": post.get("name"),
    #             "family": post.get("family"),
    #             "age": post.get("age"),
    #             "date": post.get("date"),
    #             "doctor_id": int(post.get("doctor_id")),
    #         })
    #         return {"status": "success"}
    #     except Exception as e:
    #         return {"status": "error", "message": str(e)}



    #
    # @http.route('/book',type='http', auth="user", website=True)
    # def book_appo(self, **kwargs):
    #     doctors = request.env['hospital.appointment']
    #     Doctors = doctors.search([])
    #     appointment = request.env['hospital.appointment']
    #     appointments = appointment.search([])
    #     return request.render("laboratory.book_appointment_temp", {
    #         'appointments': appointments,
    #         'doctors': Doctors,
    #     })

    # @http.route('/book', auth='public', website=True, methods=["POST"])
    # def appointment_submit(self, **post):
    #     request.env['hospital.appointment'].create({
    #         'name': post.get('name'),
    #         'family': post.get('f_name'),
    #         'age': post.get('age'),
    #         'doctor_id': int(post.get('doctor_id')),
    #         'date': post.get('date'),
    #
    #     })
    #     return request.redirect('/book')

    # @http.route('/appointment/js_submit', type='json', auth='public', website=True)
    # def appointment_js_submit(self, name,family,age, doctor_id, date):
    #     request.env['hospital.appointment'].sudo().create({
    #         'name': name,
    #         'family': family,
    #         'age': age,
    #         'doctor_id': int(doctor_id),
    #         'date': date,
    #     })
    #
    #     return {"status": "success"}

    # @http.route('/appointment/delete', type='http', auth='public', website=True)
    # def delete_record(self, **kw):
    #     rec_id = request.httprequest.args.get('id')
    #
    #     if rec_id:
    #         record = request.env['your.model'].sudo().browse(int(rec_id))
    #         if record.exists():
    #             record.unlink()  # DELETE RECORD
    #
    #     # After delete, redirect back to list page
    #     return request.redirect('/appointment/list')
