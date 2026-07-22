from odoo import models,fields ,api


class StudentAttendanceWizard(models.TransientModel):
    _name = 'student.attendance.wizard'
    _description = 'Student Attendance Wizard'

    student_id = fields.Many2one('students.model',string='Student')

    attendance_date = fields.Date(string='Attendance Date',default=fields.Date.today,required=True)

    status = fields.Selection([
        ('present', 'Present'),
        ('absent', 'Absent'),
        ('leave', 'Leave')
    ], string='Status', default='present')

    attend_ids = fields.One2many('school.attendance','stud_id',string='Attendance',related='student_id.attend_ids',readonly=True)

    total_present = fields.Integer(string='Total Present',compute='_compute_attendance')
    total_absent = fields.Integer(string='Total Absent',compute='_compute_attendance')
    total_leave = fields.Integer(string='Total Leave',compute='_compute_attendance')
    monthly_present = fields.Integer(string='Monthly Present', compute='_compute_attendance')
    yearly_present = fields.Integer( string='Yearly Present', compute='_compute_attendance')
    attendance_percentage = fields.Float( string='Attendance %', compute='_compute_attendance')

    def save_attendance(self):
        self.env['school.attendance'].create({
            'stud_id': self.student_id.id,
            'attendance_date': self.attendance_date,
            'status': self.status,
        })

        return {
            'type': 'ir.actions.act_window',
            'res_model': 'student.attendance.wizard',
            'view_mode': 'form',
            'res_id': self.id,
            'target': 'new',
        }

    @api.depends('attend_ids.status', 'attend_ids.attendance_date')
    def _compute_attendance(self):
        today = fields.Date.today()
        for rec in self:
            present = 0
            absent = 0
            leave = 0
            monthly = 0
            yearly = 0

            for att in rec.attend_ids:
                if att.status == 'present':
                    present += 1

                elif att.status == 'absent':
                    absent += 1

                elif att.status == 'leave':
                    leave += 1

                if (
                        att.status == 'present'
                        and att.attendance_date
                        and att.attendance_date.month == today.month
                ):
                    monthly += 1

                if (
                        att.status == 'present'
                        and att.attendance_date
                        and att.attendance_date.year == today.year
                ):
                    yearly += 1

            total_days = present + absent + leave

            rec.total_present = present
            rec.total_absent = absent
            rec.total_leave = leave
            rec.monthly_present = monthly
            rec.yearly_present = yearly

            rec.attendance_percentage = (
                (present / total_days) * 100
                if total_days > 0 else 0
            )

