# -*- coding: utf-8 -*-
from odoo.tests.common import TransactionCase
import logging

_logger = logging.getLogger(__name__)


class TestLunchToppingPositive(TransactionCase):
    """Positive test cases for lunch.topping model (optimized version)"""

    @classmethod
    def setUpClass(cls):
        """Initialize test data once for all test methods"""
        super(TestLunchToppingPositive, cls).setUpClass()
        _logger.info("Initializing test environment")

        # Create supplier (shared across tests)
        cls.supplier = cls.env['lunch.supplier'].create({
            'name': 'Pizza Inn',
            'partner_id': cls.env['res.partner'].create({'name': 'Pizza Partner'}).id,
            'moment': 'am',
            'send_by': 'phone',
            'topping_label_1': 'Extras',
            'topping_label_2': 'Beverages',
            'topping_label_3': 'Sauces',
        })
        _logger.info("Created supplier: %s (ID: %s)", cls.supplier.name, cls.supplier.id)

    def test_01_basic_creation(self):
        """Test basic topping creation flow"""
        topping = self.env['lunch.topping'].create({
            'name': 'Extra Cheese',
            'price': 1.50,
            'supplier_id': self.supplier.id,
            'topping_category': 1,
        })

        _logger.info("Created topping: %s", topping.name)
        self.assertEqual(topping.supplier_id, self.supplier)
        self.assertEqual(topping.topping_category, 1)

    def test_02_category_validation(self):
        """Test topping category assignment"""
        # Test category 1 (Extras)
        topping = self.env['lunch.topping'].create({
            'name': 'Pepperoni',
            'price': 2.00,
            'supplier_id': self.supplier.id,
            'topping_category': 1,
        })

        _logger.info("Verified category %d topping: %s",
                     topping.topping_category, topping.name)
        self.assertIn(topping, self.env['lunch.topping'].search([
            ('supplier_id', '=', self.supplier.id),
            ('topping_category', '=', 1)
        ]))

    def test_03_batch_creation(self):
        """Test bulk creation of toppings"""
        topping_data = [
            {
                'name': 'Mushroom',
                'price': 1.20,
                'supplier_id': self.supplier.id,
                'topping_category': 1,
            },
            {
                'name': 'Olives',
                'price': 0.80,
                'supplier_id': self.supplier.id,
                'topping_category': 1,
            },
            {
                'name': 'Soda',
                'price': 3.00,
                'supplier_id': self.supplier.id,
                'topping_category': 2,
            }
        ]

        toppings = self.env['lunch.topping'].create(topping_data)

        _logger.info("Created %d toppings in batch: %s",
                     len(toppings),
                     ', '.join(t.name for t in toppings))

        # Verify all records were created
        self.assertEqual(len(toppings), 3)

        # Verify category distribution
        cat1_toppings = toppings.filtered(lambda t: t.topping_category == 1)
        cat2_toppings = toppings.filtered(lambda t: t.topping_category == 2)
        self.assertEqual(len(cat1_toppings), 2)
        self.assertEqual(len(cat2_toppings), 1)

        # Verify all share the same supplier
        self.assertTrue(all(t.supplier_id == self.supplier for t in toppings))