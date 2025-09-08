# -*- coding: utf-8 -*-

from odoo.tests.common import TransactionCase
from odoo import _
import logging




_logger = logging.getLogger(__name__)  # Get logger for current module


class TestFleetVehicleCreation(TransactionCase):
    def test_default_naming(self):
        """Test vehicle auto-naming rules"""
        # Create test data
        brand = self.env['fleet.vehicle.model.brand'].create({'name': 'Test Brand'})
        model = self.env['fleet.vehicle.model'].create({
            'name': 'Test Model',
            'brand_id': brand.id
        })
        vehicle = self.env['fleet.vehicle'].create({
            'license_plate': 'TEST123',
            'model_id': model.id,
        })

        # Log key data (won't commit to database)
        _logger.info("\n\n===== Test Vehicle Data =====\n"
                     "Brand: %s\n"
                     "Model: %s\n"
                     "License Plate: %s\n"
                     "Generated Name: %s\n"
                     "=======================",
                     brand.name, model.name, vehicle.license_plate, vehicle.name)

        # Assertion
        self.assertEqual(vehicle.name, f"{brand.name}/{model.name}/{vehicle.license_plate}")

    def test_empty_license_plate(self):
        """Test empty license plate scenario"""
        vehicle = self.env['fleet.vehicle'].create({
            'license_plate': False,
            'model_id': self.env['fleet.vehicle.model'].create({
                'name': 'Test',
                'brand_id': self.env['fleet.vehicle.model.brand'].create({'name': 'Brand'}).id
            }).id
        })

        _logger.info("\n===== Empty License Plate Test =====\n"
                     "Vehicle Name: %s\n"
                     "====================",
                     vehicle.name)

        self.assertIn(_('No Plate'), vehicle.name)
