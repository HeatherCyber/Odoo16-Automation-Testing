#!/usr/bin/env python3
"""
Unit Test Execution Script

Supports running Odoo unit tests
"""

import os
import sys
import argparse
import subprocess
from pathlib import Path

# Add project root directory to Python path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from config.config import validate_config


def run_unit_tests(app=None, test_file=None):
    """Run unit tests"""
    print("🧪 Starting unit tests...")
    
    unit_tests_dir = project_root / "tests" / "unit_tests"
    
    if test_file:
        # Run specific test file
        test_path = unit_tests_dir / test_file
        if test_path.exists():
            cmd = [sys.executable, "-m", "pytest", str(test_path), "-v"]
        else:
            print(f"❌ Test file does not exist: {test_path}")
            return False
    elif app:
        # Run specific app tests
        app_dir = unit_tests_dir / app
        if app_dir.exists():
            cmd = [sys.executable, "-m", "pytest", str(app_dir), "-v", 
                   "--html=reports/unit_test_reports/unit_test_report.html",
                   "--cov=.", "--cov-report=html:reports/unit_test_reports/coverage"]
        else:
            print(f"❌ App directory does not exist: {app_dir}")
            return False
    else:
        # Run all unit tests
        cmd = [sys.executable, "-m", "pytest", str(unit_tests_dir), "-v",
               "--html=reports/unit_test_reports/unit_test_report.html",
               "--cov=.", "--cov-report=html:reports/unit_test_reports/coverage"]
    
    try:
        result = subprocess.run(cmd, cwd=project_root, capture_output=True, text=True)
        print(result.stdout)
        if result.stderr:
            print("Error output:", result.stderr)
        return result.returncode == 0
    except Exception as e:
        print(f"❌ Error running unit tests: {e}")
        return False


def run_odoo_tests(app=None):
    """Run Odoo native tests (requires Odoo environment)"""
    print("🏢 Starting Odoo native tests...")
    
    if not app:
        print("❌ Please specify the application to test")
        return False
    
    # This requires Odoo environment, need to configure Odoo path for actual use
    odoo_path = os.getenv("ODOO_PATH", "/path/to/odoo")
    if not os.path.exists(odoo_path):
        print(f"❌ Odoo path does not exist: {odoo_path}")
        print("Please set ODOO_PATH environment variable")
        return False
    
    cmd = [sys.executable, f"{odoo_path}/odoo-bin", 
           "--test-enable", "--stop-after-init", 
           "--log-level=test", f"--test-tags={app}"]
    
    try:
        result = subprocess.run(cmd, cwd=project_root, capture_output=True, text=True)
        print(result.stdout)
        if result.stderr:
            print("Error output:", result.stderr)
        return result.returncode == 0
    except Exception as e:
        print(f"❌ Error running Odoo tests: {e}")
        return False


def main():
    """Main function"""
    parser = argparse.ArgumentParser(description="Run unit tests")
    parser.add_argument("--app", choices=["lunch", "fleet", "om_hospital"], 
                       help="Select application to test")
    parser.add_argument("--test-file", help="Run specific test file")
    parser.add_argument("--odoo", action="store_true", 
                       help="Run Odoo native tests (requires Odoo environment)")
    parser.add_argument("--validate-config", action="store_true", 
                       help="Validate configuration file")
    
    args = parser.parse_args()
    
    # Validate configuration
    if args.validate_config:
        try:
            validate_config()
            print("✅ Configuration validation passed")
        except Exception as e:
            print(f"❌ Configuration validation failed: {e}")
            return 1
    
    # Create report directory
    report_dir = project_root / "reports" / "unit_test_reports"
    report_dir.mkdir(parents=True, exist_ok=True)
    
    success = True
    
    if args.odoo:
        print("\n" + "="*50)
        print("🏢 Running Odoo Native Tests")
        print("="*50)
        success &= run_odoo_tests(args.app)
    else:
        print("\n" + "="*50)
        print("🧪 Running Unit Tests")
        print("="*50)
        success &= run_unit_tests(args.app, args.test_file)
    
    if success:
        print("\n🎉 All tests completed successfully!")
        print(f"📊 Test report location: {report_dir}")
        return 0
    else:
        print("\n❌ Some tests failed, please check reports")
        return 1


if __name__ == "__main__":
    sys.exit(main())

