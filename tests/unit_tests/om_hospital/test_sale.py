# -*- coding: utf-8 -*-

import logging
from odoo.tests import tagged, TransactionCase

_logger = logging.getLogger(__name__)


@tagged('sale', 'custom_fields')
class TestSaleOrderExtension(TransactionCase):
    """Tests for sale.order extension with sale_description field"""

    def setUp(self):
        super(TestSaleOrderExtension, self).setUp()
        _logger.info("Setting up test data...")

        self.SaleOrder = self.env['sale.order']

        # Create test products and partners
        self.product = self.env['product.product'].create({
            'name': 'Test Product',
            'list_price': 100.0,
        })
        self.partner = self.env['res.partner'].create({
            'name': 'Test Customer',
        })
        _logger.info("Created test product (ID: %s) and partner (ID: %s)",
                      self.product.id, self.partner.id)

    def test_sale_description_field(self):
        """Test basic operations of sale_description field"""
        _logger.info("Starting sale_description field tests...")

        # Test field creation
        test_description = "Test order description"
        order = self.SaleOrder.create({
            'partner_id': self.partner.id,
            'order_line': [(0, 0, {
                'product_id': self.product.id,
                'product_uom_qty': 1,
            })],
            'sale_description': test_description,
        })
        _logger.info("Created sale order (ID: %s) with description: %s",
                      order.id, test_description)

        # Verify field persistence
        self.assertEqual(order.sale_description, test_description,
                         "Field value not properly saved")
        _logger.info("Field creation and persistence verified")

        # Test field update
        updated_description = "Updated description"
        order.write({'sale_description': updated_description})
        self.assertEqual(order.sale_description, updated_description,
                         "Field update failed")
        _logger.info("Field updated to: %s", updated_description)

        # Test empty value
        order.write({'sale_description': False})
        self.assertFalse(order.sale_description,
                         "Field should allow empty values")
        _logger.info("Empty value test passed")

        _logger.info("All sale_description field tests completed successfully")