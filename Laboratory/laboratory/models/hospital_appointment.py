from odoo import models, fields

class Appointment(models.Model):
    _name = "hospital.appointment"
    _description = "Hospital Appointment"

    name = fields.Char("Patient Name", required=True)
    family = fields.Char("Family Name", required=True)
    age = fields.Integer("Age", required=True)
    date = fields.Date("Appointment Date", required=True)


    doctor_id = fields.Many2one("hospital.doctors", string="Doctor")
