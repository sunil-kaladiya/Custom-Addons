from odoo import models, fields

class Attendance(models.Model):
    _name = 'school.attendance'
    _description = "School Attendance"

    # student_id = fields.Many2one('students.model')
    # date = fields.Date()
    # status = fields.Selection([
    #     ('present', 'Present'),
    #     ('absent', 'Absent')
    # ])