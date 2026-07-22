{
    'name': 'Laboratory',
    'version': '18.0.0.0',
    'summary': '',
    'description': "",
    'depends': ['base','website'],
    'data': [
        'security/groups.xml',
        'security/ir.model.access.csv',
        'views/hospital_doctors.xml',
        'views/hospital_appointment.xml',
        'views/appointment_template.xml',
        'views/book_appointment_temp.xml',
        'views/doctors_template.xml',
        'views/e-commerce.xml',

    ],
    'assets': {
        'web.assets_frontend': [
            "laboratory/static/src/js/lebo_widget.js",
        ]
    },
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
}