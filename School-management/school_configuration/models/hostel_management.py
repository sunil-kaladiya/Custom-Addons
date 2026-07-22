from odoo import models, fields ,api


class HostelManagement(models.Model):
    _name = 'hostel.management'
    _description = 'Hostel Management'

    student_id = fields.Many2one('students.model', string="Student Name")
    class_id = fields.Many2one('class.model',string="Class")
    rector_id = fields.Many2one('school.employee', string="Hostel Rector", domain=[('role', '=', 'rector')])

    stud_id = fields.Integer(string="Student Id")
    stud_rooms = fields.Integer(string="Room No")
    P_contact = fields.Char(string="Parents No")
    address = fields.Char(string="Address")
    j_date = fields.Date(string="Joining Date")






