from odoo import models, fields

class SchoolEmployee(models.Model):
    _name = 'school.employee'
    _description = 'School Employee'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    name = fields.Char(string="Employee Name", required=True, tracking=True)

    employee_code = fields.Char(string="Employee Code")

    role = fields.Selection([
        ('teacher', 'Teacher'),
        ('principal', 'Principal'),
        ('rector', 'Hostel Rector'),
        ('clerk', 'Clerk'),
        ('accountant', 'Accountant'),
        ('peon', 'Peon'),
    ], string="Role", tracking=True)

    gender = fields.Selection([
        ('male', 'Male'),
        ('female', 'Female'),
        ('other', 'Other')
    ], string="Gender")

    mobile = fields.Char(string="Mobile")

    email = fields.Char(string="Email")

    address = fields.Text(string="Address")

    joining_date = fields.Date(string="Joining Date")

    salary = fields.Float(string="Salary")

    active = fields.Boolean(default=True)

    def action_create_leave(self):
        return {
            'type': 'ir.actions.act_window',
            'name': 'Leave Request',
            'res_model': 'leave.request',
            'view_mode': 'form',
            'target': 'current',

            'context': {
                'default_employee_id': self.id,
            }
        }
