from odoo import fields, models,api


class Result(models.Model):
    _name = 'class.model'
    _description = "class Model"
    _rec_name = "std"


    std = fields.Selection(([("9","9"), ( "10",'10'), ("11", '11'),("12", '12')]),string="Class")

    student_ids = fields.One2many('students.model','class_id',string="Student")
    teachers_ids = fields.One2many('teachers.model', 'class_id', string="Teachers")
    result_ids=fields.One2many('result.model','class_id',string="Result")