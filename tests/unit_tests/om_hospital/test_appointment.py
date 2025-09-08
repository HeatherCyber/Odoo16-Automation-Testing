import logging
from odoo.tests.common import TransactionCase
from odoo.exceptions import ValidationError

_logger = logging.getLogger(__name__)

class TestHospitalAppointment(TransactionCase):

    def setUp(self):
        super().setUp()
        # Create test patient and doctor records
        self.patient = self.env['hospital.patient'].create({
            'name': 'Test Patient',
            'age': 30,
            'gender': 'male',
            'note': 'Test note',
        })
        self.doctor = self.env['hospital.doctor'].create({
            'doctor_name': 'Dr. Strange',
        })
        _logger.info("Test setup complete. Patient ID: %s, Doctor ID: %s", self.patient.id, self.doctor.id)

    def test_create_appointment_auto_name(self):
        """Test that appointment name is auto-generated if not set"""
        appointment = self.env['hospital.appointment'].create({
            'patient_id': self.patient.id,
            'doctor_id': self.doctor.id,
        })
        _logger.info("Created appointment with name: %s", appointment.name)
        self.assertNotEqual(appointment.name, 'New', "Appointment name should be auto-generated")

    def test_onchange_patient_id_sets_gender_and_note(self):
        """Test onchange behavior: gender and note should be set from patient"""
        appointment = self.env['hospital.appointment'].new({
            'patient_id': self.patient.id,
        })
        appointment.onchange_patient_id()
        _logger.info("Onchange set gender: %s, note: %s", appointment.gender, appointment.note)
        self.assertEqual(appointment.gender, 'male')
        self.assertEqual(appointment.note, 'Test note')

    def test_state_transitions(self):
        """Test status transitions"""
        appointment = self.env['hospital.appointment'].create({
            'patient_id': self.patient.id,
            'doctor_id': self.doctor.id,
        })
        appointment.action_confirm()
        _logger.info("Appointment confirmed: state=%s", appointment.state)
        self.assertEqual(appointment.state, 'confirm')

        appointment.action_done()
        _logger.info("Appointment marked done: state=%s", appointment.state)
        self.assertEqual(appointment.state, 'done')

        appointment.action_draft()
        _logger.info("Appointment reset to draft: state=%s", appointment.state)
        self.assertEqual(appointment.state, 'draft')

        appointment.action_cancel()
        _logger.info("Appointment cancelled: state=%s", appointment.state)
        self.assertEqual(appointment.state, 'cancel')

    def test_unlink_done_state_should_fail(self):
        """Test that deleting a 'done' appointment raises an error"""
        appointment = self.env['hospital.appointment'].create({
            'patient_id': self.patient.id,
            'doctor_id': self.doctor.id,
        })
        appointment.action_done()
        _logger.info("Attempting to delete a 'done' appointment (should fail): ID=%s", appointment.id)
        with self.assertRaises(ValidationError):
            appointment.unlink()

    def test_action_url_format(self):
        """Test that action_url returns a valid dict structure"""
        appointment = self.env['hospital.appointment'].create({
            'patient_id': self.patient.id,
            'doctor_id': self.doctor.id,
            'prescription': 'aspirin'
        })
        url_action = appointment.action_url()
        _logger.info("Generated URL action: %s", url_action)
        self.assertEqual(url_action['type'], 'ir.actions.act_url')
        self.assertTrue(url_action['url'].endswith('/aspirin/'))

    def test_doctor_appointment_count(self):
        """Test that appointment_count is correctly updated for the doctor"""
        # Ensure initial count is 0
        self.assertEqual(self.doctor.appointment_count, 0)
        _logger.info("Initial appointment count for doctor ID %s: %s", self.doctor.id, self.doctor.appointment_count)

        # Create two appointments
        self.env['hospital.appointment'].create({
            'patient_id': self.patient.id,
            'doctor_id': self.doctor.id,
        })
        self.env['hospital.appointment'].create({
            'patient_id': self.patient.id,
            'doctor_id': self.doctor.id,
        })

        # Invalidate cache to trigger compute
        self.doctor.invalidate_cache()
        _logger.info("Updated appointment count for doctor ID %s: %s", self.doctor.id, self.doctor.appointment_count)
        self.assertEqual(self.doctor.appointment_count, 2)
