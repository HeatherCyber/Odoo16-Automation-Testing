# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo.tests.common import TransactionCase
from odoo.exceptions import ValidationError
import logging

_logger = logging.getLogger(__name__)


class TestFleetVehicleTag(TransactionCase):
    """Vehicle Tag Model Tests"""

    def setUp(self):
        super(TestFleetVehicleTag, self).setUp()
        _logger.info("Test initialization complete")

    def test_tag_creation(self):
        """Test basic tag creation"""
        _logger.info("Running tag creation test...")

        tag = self.env['fleet.vehicle.tag'].create({
            'name': 'Test Tag',
            'color': 1
        })
        _logger.info("Created tag: %s (color: %s)", tag.name, tag.color)
        self.assertEqual(tag.name, 'Test Tag')
        self.assertEqual(tag.color, 1)

    def test_unique_constraint(self):
        """Test name uniqueness constraint"""
        _logger.info("Running uniqueness constraint test...")

        # Create first tag
        tag1 = self.env['fleet.vehicle.tag'].create({
            'name': 'Unique Tag',
            'color': 1
        })
        _logger.info("Created first tag: %s", tag1.name)

        # Verify we cannot create duplicate
        with self.assertRaises(Exception) as context:
            self.env['fleet.vehicle.tag'].create({
                'name': 'Unique Tag',
                'color': 2
            })

        # Check that the error is the expected unique constraint violation
        self.assertTrue('unique constraint' in str(context.exception).lower())
        _logger.info("Successfully prevented duplicate tag creation")