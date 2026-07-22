from odoo import models, fields


class StudentCourse(models.Model):
    _name = 'student.course'
    _description = 'Student Course'
    _rec_name = 'name'

    name = fields.Char(string="Course Name",required=True)
    code = fields.Char(string="Course Code")
    duration = fields.Integer(string="Duration (Years)")
    active = fields.Boolean(default=True)

    stud_ids = fields.One2many('students.model','course_id',string='Student')
