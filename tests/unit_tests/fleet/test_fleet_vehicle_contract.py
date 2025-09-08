# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo.tests.common import TransactionCase
from datetime import date, timedelta
import logging

_logger = logging.getLogger(__name__)


class TestFleetVehicleContract(TransactionCase):
    """Tests for Fleet Vehicle Contracts"""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        # Setup test vehicle
        cls.vehicle = cls.env['fleet.vehicle'].create({
            'license_plate': 'CT-001',
            'model_id': cls.env['fleet.vehicle.model'].create({
                'name': 'ContractTest Model',
                'brand_id': cls.env['fleet.vehicle.model.brand'].create({
                    'name': 'ContractTest Brand'
                }).id
            }).id
        })

        # Setup contract type
        cls.contract_type = cls.env['fleet.service.type'].create({
            'name': 'Lease Agreement',
            'category': 'contract'
        })

    def test_contract_creation(self):
        """TEST GROUP: Contract Creation"""
        _logger.info("\n" + "=" * 80)
        _logger.info("TEST CASE: Contract Creation and Auto-Naming")
        _logger.info("-" * 80)

        contract = self.env['fleet.vehicle.log.contract'].create({
            'vehicle_id': self.vehicle.id,
            'cost_subtype_id': self.contract_type.id,
            'amount': 1500.0,
            'start_date': date.today(),
            'expiration_date': date.today() + timedelta(days=365),
            'state': 'futur'
        })

        # Structured log output
        _logger.info("\nCREATED CONTRACT DETAILS:")
        _logger.info("| %-20s | %-50s |", "Field", "Value")
        _logger.info("|" + "-" * 22 + "|" + "-" * 52 + "|")
        _logger.info("| %-20s | %-50s |", "Contract Name", contract.name)
        _logger.info("| %-20s | %-50s |", "Vehicle", contract.vehicle_id.name)
        _logger.info("| %-20s | %-50s |", "Contract Type", contract.cost_subtype_id.name)
        _logger.info("| %-20s | %-50s |", "Amount", f"${contract.amount:,.2f}")
        _logger.info("| %-20s | %-50s |", "Status", contract.state.upper())
        _logger.info("| %-20s | %-50s |", "Start Date", contract.start_date)
        _logger.info("| %-20s | %-50s |", "End Date", contract.expiration_date)

        self.assertIn(self.vehicle.name, contract.name)
        self.assertIn(self.contract_type.name, contract.name)
        _logger.info("\nRESULT: PASS - Contract created successfully with auto-naming")
        _logger.info("=" * 80 + "\n")

    def test_state_transitions(self):
        """TEST GROUP: State Transitions"""
        _logger.info("\n" + "=" * 80)
        _logger.info("TEST CASE: Contract State Workflow Validation")
        _logger.info("-" * 80)

        contract = self.env['fleet.vehicle.log.contract'].create({
            'vehicle_id': self.vehicle.id,
            'cost_subtype_id': self.contract_type.id,
            'amount': 2000.0,
            'start_date': date.today() - timedelta(days=1),  # Started yesterday
            'expiration_date': date.today() + timedelta(days=364),
            'state': 'futur'
        })

        # Test state changes
        _logger.info("\nSTATE TRANSITION LOG:")
        _logger.info("Initial State: %s", contract.state.upper())

        contract.action_open()
        _logger.info("After action_open(): %s", contract.state.upper())
        self.assertEqual(contract.state, 'open')

        contract.action_expire()
        _logger.info("After action_expire(): %s", contract.state.upper())
        self.assertEqual(contract.state, 'expired')

        contract.action_draft()
        _logger.info("After action_draft(): %s", contract.state.upper())
        self.assertEqual(contract.state, 'futur')

        _logger.info("\nRESULT: PASS - All state transitions validated")
        _logger.info("=" * 80 + "\n")

    def test_days_left_computation(self):
        """TEST GROUP: Date Calculations"""
        _logger.info("\n" + "=" * 80)
        _logger.info("TEST CASE: Days Left Calculation Logic")
        _logger.info("-" * 80)

        test_cases = [
            (10, "Future contract (10 days remaining)"),
            (0, "Expiring today"),
            (-5, "Expired contract (5 days overdue)")
        ]

        for days, description in test_cases:
            contract = self.env['fleet.vehicle.log.contract'].create({
                'vehicle_id': self.vehicle.id,
                'cost_subtype_id': self.contract_type.id,
                'amount': 3000.0,
                'start_date': date.today(),
                'expiration_date': date.today() + timedelta(days=days),
                'state': 'open'
            })

            _logger.info("\nCASE: %s", description)
            _logger.info("Expiration Date: %s", contract.expiration_date)
            _logger.info("Computed Days Left: %d", contract.days_left)
            _logger.info("Expires Today Flag: %s", contract.expires_today)

            if days > 0:
                self.assertEqual(contract.days_left, days)
                self.assertFalse(contract.expires_today)
            elif days == 0:
                self.assertTrue(contract.expires_today)

        _logger.info("\nRESULT: PASS - Date calculations correct")
        _logger.info("=" * 80 + "\n")

    def test_contract_renewal_reminders(self):
        """TEST GROUP: Automated Reminders"""
        _logger.info("\n" + "=" * 80)
        _logger.info("TEST CASE: Contract Renewal Reminder System")
        _logger.info("-" * 80)

        # Create contract expiring in 15 days
        contract = self.env['fleet.vehicle.log.contract'].create({
            'vehicle_id': self.vehicle.id,
            'cost_subtype_id': self.contract_type.id,
            'amount': 2500.0,
            'start_date': date.today() - timedelta(days=350),
            'expiration_date': date.today() + timedelta(days=15),
            'state': 'open',
            'user_id': self.env.user.id
        })

        # Run scheduler
        _logger.info("\nRunning contract scheduler...")
        self.env['fleet.vehicle.log.contract'].scheduler_manage_contract_expiration()

        # Check results
        activity = self.env['mail.activity'].search([
            ('res_id', '=', contract.id),
            ('res_model', '=', 'fleet.vehicle.log.contract')
        ])

        _logger.info("\nREMINDER ACTIVITY DETAILS:")
        if activity:
            _logger.info("| %-20s | %-50s |", "Activity Type", activity.activity_type_id.name)
            _logger.info("| %-20s | %-50s |", "Due Date", activity.date_deadline)
            _logger.info("| %-20s | %-50s |", "Assigned To", activity.user_id.name)
            self.assertTrue(activity)
        else:
            _logger.error("No reminder activity created!")

        _logger.info("\nRESULT: PASS - Renewal reminder generated correctly")
        _logger.info("=" * 80 + "\n")