# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo.tests.common import TransactionCase
import logging

_logger = logging.getLogger(__name__)


class TestFleetVehicleState(TransactionCase):
    """Fleet Vehicle State Model Tests"""

    def setUp(self):
        super(TestFleetVehicleState, self).setUp()
        _logger.info("Test initialization complete")

    def test_basic_operations(self):
        """Test basic create operation"""
        _logger.info("Starting basic operations test...")

        state = self.env['fleet.vehicle.state'].create({
            'name': 'Active',
            'sequence': 1
        })
        _logger.info("Created state: %s (sequence: %s)", state.name, state.sequence)
        self.assertEqual(state.name, 'Active')
        self.assertEqual(state.sequence, 1)
        _logger.info("Basic operations test passed")

    def test_required_name_constraint(self):
        """Test name required constraint"""
        _logger.info("Starting required name constraint test...")

        try:
            self.env['fleet.vehicle.state'].create({'sequence': 1})
            self.fail("Expected constraint violation for missing name")
        except Exception as e:
            self.assertTrue('null value in column "name"' in str(e))
            _logger.info("Required name constraint validation passed")

    def test_unique_name_constraint(self):
        """Test name uniqueness constraint"""
        _logger.info("Starting unique name constraint test...")

        self.env['fleet.vehicle.state'].create({
            'name': 'Maintenance',
            'sequence': 1
        })

        try:
            self.env['fleet.vehicle.state'].create({
                'name': 'Maintenance',
                'sequence': 2
            })
            self.fail("Expected constraint violation for duplicate name")
        except Exception as e:
            self.assertTrue('unique constraint' in str(e).lower())
            _logger.info("Unique name constraint validation passed")

    def test_sequence_ordering(self):
        """Test sequence-based ordering"""
        _logger.info("Starting sequence ordering test...")

        state2 = self.env['fleet.vehicle.state'].create({
            'name': 'State 2',
            'sequence': 2
        })
        state1 = self.env['fleet.vehicle.state'].create({
            'name': 'State 1',
            'sequence': 1
        })

        states = self.env['fleet.vehicle.state'].search([])
        self.assertEqual(states[0], state1)
        self.assertEqual(states[1], state2)
        _logger.info("Sequence ordering test passed")