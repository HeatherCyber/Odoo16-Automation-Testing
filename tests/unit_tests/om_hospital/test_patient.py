# -*- coding: utf-8 -*-

import logging
from odoo.tests import tagged, TransactionCase
from odoo.exceptions import ValidationError
from psycopg2 import IntegrityError

_logger = logging.getLogger(__name__)


@tagged('hospital', 'patient')
class TestHospitalPatient(TransactionCase):
    """Hospital Patient Model Tests - Final Fixed Version"""

    def setUp(self):
        super(TestHospitalPatient, self).setUp()
        self.base_data = {
            'name': 'John Doe',
            'age': 30,
            'gender': 'male',
        }
        _logger.info("Test setup completed")

    def test_required_name_field(self):
        """Validate name is required (only truly required field)"""
        test_data = self.base_data.copy()
        test_data.pop('name')

        # Correctly use assertRaises to handle multiple exception types
        with self.assertRaises(Exception) as context:
            patient = self.env['hospital.patient'].with_context(tracking_disable=True).create(test_data)
            self.env.cr.commit()

        # Verify that the caught exception is the expected type
        self.assertTrue(
            isinstance(context.exception, (ValidationError, IntegrityError)),
            f"Got {type(context.exception)} instead of ValidationError/IntegrityError"
        )
        _logger.info("Name required validation passed")

    def test_successful_patient_creation(self):
        """Test core creation workflow with valid data"""
        patient = self.env['hospital.patient'].create(self.base_data)

        self.assertTrue(patient.id, "Patient should be created")
        self.assertEqual(patient.state, 'draft', "Default state should be draft")
        self.assertTrue(patient.reference, "Reference should be generated")
        _logger.info("Patient created successfully - REF: %s", patient.reference)

    def test_age_validation(self):
        """Business logic validation for age"""
        test_data = self.base_data.copy()
        test_data['age'] = 0

        with self.assertRaises(ValidationError) as e:
            self.env['hospital.patient'].create(test_data)
        self.assertIn("Cannot Be Zero", str(e.exception))
        _logger.info("Age validation passed")

    def test_state_workflow(self):
        """Verify essential state transitions"""
        patient = self.env['hospital.patient'].create(self.base_data)

        workflow = [
            ('confirm', 'confirm'),
            ('done', 'done'),
            ('cancel', 'cancel'),
            ('draft', 'draft')
        ]

        for method_name, expected_state in workflow:
            getattr(patient, f'action_{method_name}')()
            self.assertEqual(patient.state, expected_state,
                             f"Failed transition to {expected_state}")

        _logger.info("State workflow validated")

    def test_name_uniqueness(self):
        """Critical business rule validation"""
        self.env['hospital.patient'].create(self.base_data)

        with self.assertRaises(ValidationError) as e:
            self.env['hospital.patient'].create(self.base_data)

        self.assertIn("Already Exists", str(e.exception))
        _logger.info("Name uniqueness validation passed")