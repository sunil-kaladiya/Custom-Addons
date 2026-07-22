from odoo import http
from odoo.http import request
from odoo.tools import config
import json

class school(http.Controller):

    @http.route('/student',type="http",auth="public" , website=True)
    def students_list(self, **kw):
        student = request.env['students.model']
        students = student.search([])
        return request.render("school.students_custom", {
            'students': students,
        })

    @http.route('/student/<int:stud_id>', type="http", auth="public", website=True)
    def students_details(self,stud_id ,**kw):
        student = request.env['students.model']
        students = student.browse(stud_id)
        return request.render("school.students_details",{
            'students': students,
        })

    # @http.route('/student/<int:id>', auth='user')
    # def get_customer(self, id):
    #     return f"Customer ID is {id}"

