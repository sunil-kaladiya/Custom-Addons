from odoo import fields, models


class HospitalModel(models.Model):
    _name = 'hospital.doctors'
    _description = "Hospital Model"
    _rec_name = "name"


    name = fields.Char("Doctor Name")
    speciality = fields.Char("Speciality")
    dob = fields.Date("Join Date")

    appoi_ids = fields.One2many("hospital.appointment", 'doctor_id', string='Leboratory')



