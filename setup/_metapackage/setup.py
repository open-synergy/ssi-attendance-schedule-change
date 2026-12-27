import setuptools

with open('VERSION.txt', 'r') as f:
    version = f.read().strip()

setuptools.setup(
    name="odoo14-addons-open-synergy-ssi-attendance-schedule-change",
    description="Meta package for open-synergy-ssi-attendance-schedule-change Odoo addons",
    version=version,
    install_requires=[
        'odoo14-addon-ssi_attendance_schedule_change',
    ],
    classifiers=[
        'Programming Language :: Python',
        'Framework :: Odoo',
        'Framework :: Odoo :: 14.0',
    ]
)
