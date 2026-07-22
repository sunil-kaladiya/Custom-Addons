from odoo import fields, models, api


class ClassRoom(models.Model):
    _name = 'class.model'
    _description = "Class"
    _rec_name = 'name'

    name= fields.Char(string="Class Name")

    lang_id = fields.Many2one('languages.model',string='Languages')
    stud_ids = fields.One2many('students.model', 'class_id', string='Students')

    teacher_id = fields.Many2one('school.employee', string="Teacher", domain=[('role', '=', 'teacher')])

    subject_ids = fields.Many2many('subject.model',string='Subjects')











