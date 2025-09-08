import logging

from odoo.tests.common import TransactionCase

_logger = logging.getLogger(__name__)


class TestLunchProductNegative(TransactionCase):
    def setUp(self):
        super().setUp()
        _logger.info("Setting up test partner and supplier for negative test case.")

        # Create a test partner
        self.partner = self.env['res.partner'].create({
            'name': 'Negative Test Supplier Partner',
        })
        _logger.info("Created partner with ID: %s", self.partner.id)

        # Create a test supplier with the partner
        self.supplier = self.env['lunch.supplier'].create({
            'name': 'Negative Test Supplier',
            'partner_id': self.partner.id,
            'moment': 'am',
            'send_by': 'phone',
            'delivery': 'no_delivery',
            'mon': True, 'tue': True, 'wed': True, 'thu': True, 'fri': True,
            'automatic_email_time': 12.00,
        })
        _logger.info("Created supplier with ID: %s", self.supplier.id)

        # Create a test product category
        self.category = self.env['lunch.product.category'].create({
            'name': 'Negative Test Category',
        })
        _logger.info("Created product category with ID: %s", self.category.id)

    def test_create_lunch_product_with_zero_price(self):
        # Attempt to create a product with zero price
        _logger.info("Starting negative test: create lunch product with price = 0")
        with self.assertRaises(ValueError):  # ❌ Expecting a ValueError to be raised due to invalid price
            product = self.env['lunch.product'].create({
                'name': 'Invalid Product',
                'price': 0,
                'supplier_id': self.supplier.id,
                'category_id': self.category.id,
                'description': 'This product should not be created.',
            })
            _logger.error(f"❌ Bug: Product with ID {product.id} was created with zero price!")
        _logger.info("ValueError successfully raised as expected for product with price = 0.")