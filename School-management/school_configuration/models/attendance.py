from odoo import models, fields ,api


class StudentAttendance(models.Model):
    _name = 'school.attendance'
    _description = 'Student Attendance'
    _rec_name = 'status'

    status = fields.Selection([
        ('present', 'Present'),
        ('absent', 'Absent'),
        ('leave', 'Leave')
    ], string='Status', default='present')

    attendance_date = fields.Date(string='Attendance Date',required=True)

    stud_id = fields.Many2one('students.model',string='Student',ondelete='cascade')

