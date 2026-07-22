from odoo import http
from odoo.http import request
from odoo.tools import config
import json

class WkhtmlCheckController(http.Controller):

    @http.route('/wkhtml/check', type='http', auth='none', methods=['GET'], csrf=False)
    def wkhtml_check(self):

        wkhtml_path = config.get('wkhtmltopdf')
        return json.dumps({'wkhtmltopdf': wkhtml_path or 'Not Found'})




class hospital(http.Controller):


    # @http.route('/doctors', auth="public" , website=True)
    # def doctor_list(self):
    #     doctors = request.env['hospital.model']
    #     Doctors = doctors.search([])
    #     return request.render("hospital.doctor_list_page", {
    #         'doctors': Doctors,
    #     })

    @http.route('/book/appointment',type="json",auth="public", website=True)
    def book_appointment(self,params,**kw):

        return {
            'error':'sdasdad asdasd',
            'status':True}

    @http.route('/doctors', auth="public" , website=True)
    def doctor_list(self):
        doctors = request.env['appointment_book']
        Doctors = doctors.search([])
        return request.render("hospital.appointment_book_page",{
            'doctors': Doctors,
        })









    # @http.route('/doctors/<int:doc_id>',auth="user",website=True)
    # def doctors_appo(self,doc_id):
    #     doctors = request.env['hospital.model']
    #     Doctors = doctors.search([])
    #     return request.render("hospital.hospital_labo_custom", {
    #         'doctors': Doctors,
    #     })



    # @http.route('/doctors/appointment/submit',type='http', auth='public', website=True)
    # def appointment_submit(self,**post):
    #     patient=request.env['peasants.model']
    #     patients = patient.create({
    #         'report' : post.get('report'),
    #         'sex': post.get('sex'),
    #
    #     })
    #     return request.redirect('/doctors/patient/%s' % patients.id)



    # @http.route('/doctors/appointment/patient/<int:patient_id>', type='http', auth='public', website=True)
    # def patient_details(self, patient_id):
    #     patient = request.env['peasants.model']
    #     patients =patient.browse(patient_id)
    #     return request.render('hospital.patient_detail_page', {
    #         'patient': patients
    #     })




    # @http.route('/patient', auth='public', website=True)
    # def patient_details(self):
    #     patient = request.env['peasants.model']
    #     patients =patient.search([])
    #     return request.render('hospital.patient_detail_page', {
    #         'patient': patients,
    #     })


    

    # @http.route('/my/api', type='json', auth='user')
    # def my_api(self):
    #     return {"success": True}


