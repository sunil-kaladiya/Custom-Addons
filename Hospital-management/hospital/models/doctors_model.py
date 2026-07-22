from odoo import fields, models


class HospitalModel(models.Model):
    _name = 'hospital.model'
    _description = "Hospital Model"



    name = fields.Char(string="Name", required=True)
    doctor_id = fields.Integer(string="Id",default=1)
    specialties = fields.Char(string="specialties", required=True)


    def check_orm(self):
        create_id = self.env['hospital.model'].create({
            "name" : "Dr.kanak",
            "doctor_id" : "106",
            "specialties" : "Pathology"
        })
        print("create_id-----",create_id.id)

