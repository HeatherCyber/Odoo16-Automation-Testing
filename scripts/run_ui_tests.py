#!/usr/bin/env python3
"""
UI Automation Test Execution Script

Supports running Selenium and Robot Framework tests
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


def run_selenium_tests(app=None, test_file=None):
    """Run Selenium tests"""
    print("🚀 Starting Selenium tests...")
    
    selenium_dir = project_root / "tests" / "ui_automation" / "selenium"
    
    if test_file:
        # Run specific test file
        test_path = selenium_dir / test_file
        if test_path.exists():
            cmd = [sys.executable, str(test_path)]
        else:
            print(f"❌ Test file does not exist: {test_path}")
            return False
    elif app:
        # Run specific app tests
        app_dir = selenium_dir / app
        if app_dir.exists():
            cmd = [sys.executable, "-m", "pytest", str(app_dir), "-v", "--html=reports/ui_test_reports/selenium_report.html"]
        else:
            print(f"❌ App directory does not exist: {app_dir}")
            return False
    else:
        # Run all Selenium tests
        cmd = [sys.executable, "-m", "pytest", str(selenium_dir), "-v", "--html=reports/ui_test_reports/selenium_report.html"]
    
    try:
        result = subprocess.run(cmd, cwd=project_root, capture_output=True, text=True)
        print(result.stdout)
        if result.stderr:
            print("Error output:", result.stderr)
        return result.returncode == 0
    except Exception as e:
        print(f"❌ Error running Selenium tests: {e}")
        return False


def run_robot_tests(app=None, test_file=None):
    """Run Robot Framework tests"""
    print("🤖 Starting Robot Framework tests...")
    
    robot_dir = project_root / "tests" / "ui_automation" / "robot_framework"
    
    if test_file:
        # Run specific test file
        test_path = robot_dir / test_file
        if test_path.exists():
            cmd = ["robot", str(test_path)]
        else:
            print(f"❌ Test file does not exist: {test_path}")
            return False
    elif app:
        # Run specific app tests
        app_dir = robot_dir / app
        if app_dir.exists():
            cmd = ["robot", "-d", "reports/ui_test_reports", str(app_dir)]
        else:
            print(f"❌ App directory does not exist: {app_dir}")
            return False
    else:
        # Run all Robot Framework tests
        cmd = ["robot", "-d", "reports/ui_test_reports", str(robot_dir)]
    
    try:
        result = subprocess.run(cmd, cwd=project_root, capture_output=True, text=True)
        print(result.stdout)
        if result.stderr:
            print("Error output:", result.stderr)
        return result.returncode == 0
    except Exception as e:
        print(f"❌ Error running Robot Framework tests: {e}")
        return False


def main():
    """Main function"""
    parser = argparse.ArgumentParser(description="Run UI automation tests")
    parser.add_argument("--framework", choices=["selenium", "robot", "all"], 
                       default="all", help="Select testing framework")
    parser.add_argument("--app", choices=["lunch", "fleet", "om_hospital"], 
                       help="Select application to test")
    parser.add_argument("--test-file", help="Run specific test file")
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
    report_dir = project_root / "reports" / "ui_test_reports"
    report_dir.mkdir(parents=True, exist_ok=True)
    
    success = True
    
    if args.framework in ["selenium", "all"]:
        print("\n" + "="*50)
        print("🔧 Running Selenium Tests")
        print("="*50)
        success &= run_selenium_tests(args.app, args.test_file)
    
    if args.framework in ["robot", "all"]:
        print("\n" + "="*50)
        print("🤖 Running Robot Framework Tests")
        print("="*50)
        success &= run_robot_tests(args.app, args.test_file)
    
    if success:
        print("\n🎉 All tests completed successfully!")
        print(f"📊 Test report location: {report_dir}")
        return 0
    else:
        print("\n❌ Some tests failed, please check reports")
        return 1


if __name__ == "__main__":
    sys.exit(main())

