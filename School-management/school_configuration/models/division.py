from odoo import fields, models, api


class Division(models.Model):
    _name = 'division.model'
    _description = "Division"

    name= fields.Char(string="Division")

    stud_ids = fields.One2many('students.model','division_id', string='Student')

