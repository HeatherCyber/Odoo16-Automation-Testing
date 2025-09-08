# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo.tests.common import TransactionCase
from datetime import date
import logging

_logger = logging.getLogger(__name__)


class TestFleetVehicleOdometer(TransactionCase):

    def setUp(self):
        super(TestFleetVehicleOdometer, self).setUp()
        _logger.info("Setting up test data...")

        # First create a vehicle model
        self.vehicle_model = self.env['fleet.vehicle.model'].create({
            'name': 'Test Model',
            'brand_id': self.env['fleet.vehicle.model.brand'].create({'name': 'Test Brand'}).id,
        })
        _logger.info("Created vehicle model: %s", self.vehicle_model.name)

        # Create test vehicle with required model_id
        self.vehicle = self.env['fleet.vehicle'].create({
            'name': 'Test Car',
            'model_id': self.vehicle_model.id,
            'odometer_unit': 'kilometers',
            'driver_id': self.env['res.partner'].create({'name': 'Test Driver'}).id,
        })
        _logger.info("Created test vehicle: %s", self.vehicle.name)

        # Create odometer record
        self.odometer = self.env['fleet.vehicle.odometer'].create({
            'date': date(2023, 1, 15),
            'value': 1000,
            'vehicle_id': self.vehicle.id,
        })
        _logger.info("Created odometer record with value: %s", self.odometer.value)

    def test_odometer_creation_and_computation(self):
        """Test basic functionality"""
        _logger.info("Running test_odometer_creation_and_computation...")

        # Verify basic fields
        self.assertEqual(self.odometer.value, 1000)
        self.assertEqual(self.odometer.vehicle_id, self.vehicle)
        _logger.info("Basic fields verified successfully")

        # Verify computed name
        expected_name = f"{self.vehicle.name} / {str(date(2023, 1, 15))}"
        self.assertEqual(self.odometer.name, expected_name)
        _logger.info("Computed name verified: %s", self.odometer.name)

        # Verify unit is properly set from vehicle
        self.assertEqual(self.odometer.unit, 'kilometers')
        _logger.info("Unit field verified: %s", self.odometer.unit)

    def test_vehicle_change_effect(self):
        """Test changing vehicle updates related fields"""
        _logger.info("Running test_vehicle_change_effect...")

        # Create a different vehicle
        new_vehicle = self.env['fleet.vehicle'].create({
            'name': 'Test Truck',
            'model_id': self.vehicle_model.id,
            'odometer_unit': 'miles',
            'driver_id': self.env['res.partner'].create({'name': 'Other Driver'}).id,
        })

        # Change vehicle on odometer
        self.odometer.vehicle_id = new_vehicle

        # Verify unit updated
        self.assertEqual(self.odometer.unit, 'miles')
        _logger.info("Unit updated after vehicle change: %s", self.odometer.unit)

        # Verify name recomputed
        expected_name = f"{new_vehicle.name} / {str(date(2023, 1, 15))}"
        self.assertEqual(self.odometer.name, expected_name)
        _logger.info("Name recomputed after vehicle change: %s", self.odometer.name)