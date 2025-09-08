from odoo.tests.common import TransactionCase
import logging

_logger = logging.getLogger(__name__)


class TestCreateAppointment(TransactionCase):

    def setUp(self):
        super().setUp()
        _logger.info("Setting up patient and doctor...")

        self.patient = self.env['hospital.patient'].create({
            'name': 'Wizard Test Patient',
            'age': 28,
            'gender': 'female',
        })
        self.doctor = self.env['hospital.doctor'].create({
            'doctor_name': 'Dr. Wizard',
        })

        _logger.info("Setup complete. Patient ID: %s, Doctor ID: %s", self.patient.id, self.doctor.id)

    def test_action_create_appointment(self):
        _logger.info("Starting test_action_create_appointment...")

        wizard = self.env['create.appointment.wizard'].with_context(active_id=self.patient.id).create({
            'patient_id': self.patient.id,
            'date_appointment': '2025-04-22',
        })

        _logger.info("Wizard created: patient_id=%s, date_appointment=%s",
                     wizard.patient_id.id, wizard.date_appointment)

        action = wizard.action_create_appointment()
        self.assertEqual(action['res_model'], 'hospital.appointment')
        self.assertEqual(action['type'], 'ir.actions.act_window')

        appointment = self.env['hospital.appointment'].browse(action['res_id'])

        _logger.info("Appointment created: ID=%s, patient_id=%s, doctor_id=%s",
                     appointment.id, appointment.patient_id.id, appointment.doctor_id.id)

        self.assertEqual(appointment.patient_id.id, self.patient.id)
        self.assertEqual(appointment.doctor_id.id, self.doctor.id)
