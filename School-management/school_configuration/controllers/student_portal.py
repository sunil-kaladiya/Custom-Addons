from odoo import http
from odoo.http import request
from odoo.addons.portal.controllers.portal import CustomerPortal


class StudentPortal(CustomerPortal):

    def _prepare_home_portal_values(self, counters):
        values = super()._prepare_home_portal_values(counters)

        values['portal_student_category_enable'] = True

        values['student_count'] = request.env['students.model'].sudo().search_count([])

        return values

    @http.route(['/my/students'],type='http',auth='user',website=True)
    def portal_students(self, **kw):

        students = request.env['students.model'].sudo().search([])

        return request.render(
            'school_configuration.portal_student_list',
            {
                'students': students
            }
        )

