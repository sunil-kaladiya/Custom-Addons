from odoo import http , api
from odoo.http import request
import json

class StudentAPI(http.Controller):


    # create new user -------------------------------------------------

    @http.route('/api/create_user', type='json', auth='public', methods=['POST'], csrf=False)
    def create_user(self, **post):

        data = json.loads(request.httprequest.data or "{}")

        name = data.get("name")
        login = data.get("login")
        password = data.get("password")

        if not name or not login or not password:
            return {
                "status": "error",
                "message": "Name, login and password are required"
            }

        user = request.env['res.users'].sudo().create({
            "name": name,
            "login": login,
            "password": password
        })

        return {
            "status": "success",
            "user_id": user.id
        }


    # login user to fetch data  --------------------------------------------------

    @http.route('/api/students', type='json', auth='public', methods=['POST'], csrf=False)
    def get_students(self, **post):

        login = post.get("login")
        password = post.get("password")

        if not login or not password:
            return {
                "status": "error",
                "message": "Login and password required"
            }

        uid = request.session.authenticate(
            request.db,
            {
                "login": login,
                "password": password,
                "type": "password"
            }
        )

        if not uid:
            return {
                "status": "error",
                "message": "Invalid login"
            }

        students = request.env['students.model'].sudo().search([])

        data = []
        for s in students:
            data.append({
                "id": s.id,
                "name": s.name,
                "roll": s.roll,
                "gender": s.gender,
                "year": s.year
            })

        return {
            "status": "success",
            "data": data
        }




    # create student -------------------------------------------------

    @http.route('/api/create_student', type='json', auth='public', methods=['POST'], csrf=False)
    def create_student(self, **post):
        student = request.env['students.model'].sudo().create({
            "name": post.get("name"),
            "roll": post.get("roll"),
            "year": post.get("year"),
            "gender": post.get("gender")
        })

        return {
            "status": "success",
            "student_id": student.id
        }



    #change password--------------------------------------------

    @http.route('/api/change_password', type='json', auth='public', methods=['POST'], csrf=False)
    def change_password(self, **post):

        data = json.loads(request.httprequest.data or "{}")

        login = data.get("login")
        new_password = data.get("new_password")

        if not login or not new_password:
            return {
                "status": "error",
                "message": "Login and new password are required"
            }

        user = request.env['res.users'].sudo().search([('login', '=', login)], limit=1)

        if not user:
            return {
                "status": "error",
                "message": "User not found"
            }

        user.sudo().write({
            "password": new_password
        })

        return {
            "status": "success",
            "message": "Password changed successfully"
        }


