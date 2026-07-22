from odoo import http
from odoo.http import request

class SchoolDashboard(http.Controller):

    @http.route('/school/dashboard/by_gender', type='json', auth='user')
    def dashboard_by_gender(self, gender=None):

        Students = request.env['students.model']

        domain = []
        if gender:
            domain.append(('gender', '=', gender))

        students = Students.search(domain, limit=20)

        male_count = Students.search_count([('gender', '=', 'male')])
        female_count = Students.search_count([('gender', '=', 'female')])

        return {
            "students": [
                {
                    "id": s.id,
                    "name": s.name,
                    "roll": s.roll,
                    "year": s.year,
                    "gender": s.gender,
                }
                for s in students
            ],
            "male": male_count,
            "female": female_count,
        }











