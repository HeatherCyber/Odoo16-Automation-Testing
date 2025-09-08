# -*- coding: utf-8 -*-
from odoo.tests.common import TransactionCase
from odoo.exceptions import ValidationError
import logging

_logger = logging.getLogger(__name__)


class TestHospitalDoctor(TransactionCase):
    """Pure unit tests for Doctor model (no relationship testing)"""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.Doctor = cls.env['hospital.doctor']
        _logger.info("Doctor test initialization completed")

    def test_doctor_creation(self):
        """Test basic doctor creation"""
        doctor = self.Doctor.create({
            'doctor_name': 'Dr. Smith',
            'age': 45,
            'gender': 'male'
        })
        self.assertEqual(doctor.doctor_name, 'Dr. Smith')
        self.assertEqual(doctor.active, True)  # Test default value
        _logger.info("Doctor creation test passed: ID=%s", doctor.id)

    def test_copy_doctor(self):
        """Test doctor record copying"""
        original = self.Doctor.create({
            'doctor_name': 'Original',
            'note': 'Original Note'
        })
        copy = original.copy()

        self.assertIn("(Copy)", copy.doctor_name)
        self.assertEqual(copy.note, "Copied Record")  # Test copy method override
        _logger.info("Copy test: Original name=%s, Copied name=%s",
                      original.doctor_name, copy.doctor_name)

    def test_required_fields(self):
        """Test required fields (only fields without default values)"""
        with self.assertRaises(Exception) as context:
            self.Doctor.create({'age': 30})  # Missing doctor_name
        self.assertIn('doctor_name', str(context.exception))
        _logger.info("Required field doctor_name validation passed")

    def test_gender_default(self):
        """Test gender default value"""
        doctor = self.Doctor.create({'doctor_name': 'Test'})
        self.assertEqual(doctor.gender, 'male')
        _logger.info("Gender default value validation passed")