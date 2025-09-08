import logging
from odoo.tests.common import TransactionCase

_logger = logging.getLogger(__name__)

class TestLunchProduct(TransactionCase):
    def setUp(self):
        super().setUp()

        # Create a contact to be used as the partner for the supplier
        self.partner = self.env['res.partner'].create({
            'name': 'Test Supplier Partner',
        })
        _logger.info("Created test partner with ID: %s", self.partner.id)

        # Create a lunch supplier with required fields
        self.supplier = self.env['lunch.supplier'].create({
            'name': 'Test Supplier',
            'partner_id': self.partner.id,
            'moment': 'am',
            'send_by': 'phone',
            'delivery': 'no_delivery',
            'mon': True,
            'tue': True,
            'wed': True,
            'thu': True,
            'fri': True,
            'automatic_email_time': 12.00,
            'topping_label_1': 'Extras',
            'topping_label_2': 'Beverages',
            'topping_label_3': 'Extra Label 3',
            'topping_quantity_1': '0_more',
            'topping_quantity_2': '0_more',
            'topping_quantity_3': '0_more',
        })
        _logger.info("Created test supplier with ID: %s", self.supplier.id)

        # Create a test product category
        self.category = self.env['lunch.product.category'].create({
            'name': 'Test Category',
        })
        _logger.info("Created test product category with ID: %s", self.category.id)

    def test_create_lunch_product(self):
        # Create a lunch product and verify its fields
        product = self.env['lunch.product'].create({
            'name': 'Test Product',
            'price': 10.00,
            'supplier_id': self.supplier.id,
            'category_id': self.category.id,
            'description': 'Delicious test product.',
        })
        _logger.info("Created lunch product with ID: %s", product.id)

        self.assertEqual(product.name, 'Test Product')
        self.assertEqual(product.price, 10.00)
        self.assertEqual(product.supplier_id, self.supplier)
        self.assertEqual(product.category_id, self.category)
        self.assertEqual(product.description, '<p>Delicious test product.</p>')
        _logger.info("All assertions passed for product ID: %s", product.id)
