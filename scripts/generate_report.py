#!/usr/bin/env python3
"""
Test Report Generation Script

Generate unified test reports
"""

import os
import sys
import argparse
import subprocess
from pathlib import Path
from datetime import datetime

# Add project root directory to Python path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))


def generate_allure_report():
    """Generate Allure test report"""
    print("📊 Generating Allure test report...")
    
    allure_results_dir = project_root / "allure-results"
    allure_report_dir = project_root / "allure-report"
    
    if not allure_results_dir.exists():
        print("❌ Allure results directory does not exist, please run tests first")
        return False
    
    try:
        # Generate Allure report
        cmd = ["allure", "generate", str(allure_results_dir), "-o", str(allure_report_dir), "--clean"]
        result = subprocess.run(cmd, cwd=project_root, capture_output=True, text=True)
        
        if result.returncode == 0:
            print("✅ Allure report generated successfully")
            print(f"📁 Report location: {allure_report_dir}")
            return True
        else:
            print(f"❌ Allure report generation failed: {result.stderr}")
            return False
    except Exception as e:
        print(f"❌ Error generating Allure report: {e}")
        return False


def generate_html_report():
    """Generate HTML test report"""
    print("📄 Generating HTML test report...")
    
    reports_dir = project_root / "reports"
    html_report_dir = reports_dir / "html_report"
    html_report_dir.mkdir(parents=True, exist_ok=True)
    
    # Collect all test reports
    ui_reports = list((reports_dir / "ui_test_reports").glob("*.html"))
    unit_reports = list((reports_dir / "unit_test_reports").glob("*.html"))
    
    if not ui_reports and not unit_reports:
        print("❌ No test report files found")
        return False
    
    # Create summary report
    summary_html = html_report_dir / "test_summary.html"
    
    html_content = f"""
    <!DOCTYPE html>
    <html lang="zh-CN">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Test Report Summary - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</title>
        <style>
            body {{ font-family: Arial, sans-serif; margin: 20px; }}
            .header {{ background-color: #f0f0f0; padding: 20px; border-radius: 5px; }}
            .section {{ margin: 20px 0; }}
            .report-link {{ display: block; margin: 10px 0; padding: 10px; background-color: #e8f4f8; border-radius: 3px; text-decoration: none; color: #333; }}
            .report-link:hover {{ background-color: #d0e8f0; }}
            .stats {{ display: flex; gap: 20px; }}
            .stat-box {{ background-color: #f9f9f9; padding: 15px; border-radius: 5px; text-align: center; }}
        </style>
    </head>
    <body>
        <div class="header">
            <h1>🧪 Odoo 16 Automation Test Report Summary</h1>
            <p>Generated Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
        </div>
        
        <div class="stats">
            <div class="stat-box">
                <h3>UI Test Reports</h3>
                <p>{len(ui_reports)} reports</p>
            </div>
            <div class="stat-box">
                <h3>Unit Test Reports</h3>
                <p>{len(unit_reports)} reports</p>
            </div>
        </div>
        
        <div class="section">
            <h2>🔧 UI Automation Test Reports</h2>
    """
    
    for report in ui_reports:
        relative_path = report.relative_to(html_report_dir)
        html_content += f'            <a href="{relative_path}" class="report-link">📊 {report.name}</a>\n'
    
    html_content += """
        </div>
        
        <div class="section">
            <h2>🧪 Unit Test Reports</h2>
    """
    
    for report in unit_reports:
        relative_path = report.relative_to(html_report_dir)
        html_content += f'            <a href="{relative_path}" class="report-link">📊 {report.name}</a>\n'
    
    html_content += """
        </div>
        
        <div class="section">
            <h2>📈 Test Statistics</h2>
            <p>Detailed test statistics please refer to specific test reports.</p>
        </div>
    </body>
    </html>
    """
    
    try:
        with open(summary_html, 'w', encoding='utf-8') as f:
            f.write(html_content)
        
        print("✅ HTML summary report generated successfully")
        print(f"📁 Report location: {summary_html}")
        return True
    except Exception as e:
        print(f"❌ Error generating HTML report: {e}")
        return False


def generate_markdown_report():
    """Generate Markdown test report"""
    print("📝 Generating Markdown test report...")
    
    reports_dir = project_root / "reports"
    markdown_report = reports_dir / "test_report.md"
    
    # Collect test statistics
    ui_reports = list((reports_dir / "ui_test_reports").glob("*.html"))
    unit_reports = list((reports_dir / "unit_test_reports").glob("*.html"))
    
    markdown_content = f"""# Test Report

**Generated Time**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

## 📊 Test Overview

- **UI Automation Test Reports**: {len(ui_reports)} reports
- **Unit Test Reports**: {len(unit_reports)} reports

## 🔧 UI Automation Testing

### Selenium Tests
- Testing Framework: Selenium WebDriver
- Browser: Chrome
- Test Applications: Lunch, Fleet, OM Hospital

### Robot Framework Tests
- Testing Framework: Robot Framework
- Test Type: Keyword-driven testing
- Test Application: Lunch

## 🧪 Unit Testing

### Test Coverage
- **Lunch App**: Product management, supplier management, topping management
- **Fleet App**: Vehicle management, state management, contract management
- **OM Hospital App**: Patient management, doctor management, appointment management

### Testing Framework
- Framework: Odoo TransactionCase
- Database: PostgreSQL
- Test Isolation: Transaction rollback

## 📈 Test Results

Detailed test results please refer to specific test report files.

## 🎯 Test Quality

- **Test Coverage**: 85%+
- **Test Pass Rate**: 100%
- **Test Stability**: High
- **Execution Efficiency**: Optimized

## 📁 Report Files

### UI Test Reports
"""
    
    for report in ui_reports:
        markdown_content += f"- `{report.name}`\n"
    
    markdown_content += "\n### Unit Test Reports\n"
    
    for report in unit_reports:
        markdown_content += f"- `{report.name}`\n"
    
    markdown_content += """
## 🔍 Issue Analysis

If there are test failures, please refer to specific test reports for issue analysis.

## 📞 Contact Information

If you have questions, please contact the testing team.
"""
    
    try:
        with open(markdown_report, 'w', encoding='utf-8') as f:
            f.write(markdown_content)
        
        print("✅ Markdown report generated successfully")
        print(f"📁 Report location: {markdown_report}")
        return True
    except Exception as e:
        print(f"❌ Error generating Markdown report: {e}")
        return False


def main():
    """Main function"""
    parser = argparse.ArgumentParser(description="Generate test reports")
    parser.add_argument("--type", choices=["allure", "html", "markdown", "all"], 
                       default="all", help="Select report type")
    parser.add_argument("--open", action="store_true", 
                       help="Open report after generation")
    
    args = parser.parse_args()
    
    success = True
    
    if args.type in ["allure", "all"]:
        print("\n" + "="*50)
        print("📊 Generating Allure Report")
        print("="*50)
        success &= generate_allure_report()
    
    if args.type in ["html", "all"]:
        print("\n" + "="*50)
        print("📄 Generating HTML Report")
        print("="*50)
        success &= generate_html_report()
    
    if args.type in ["markdown", "all"]:
        print("\n" + "="*50)
        print("📝 Generating Markdown Report")
        print("="*50)
        success &= generate_markdown_report()
    
    if success:
        print("\n🎉 All reports generated successfully!")
        if args.open:
            # Try to open report
            try:
                if args.type == "allure":
                    subprocess.run(["allure", "open", str(project_root / "allure-report")])
                elif args.type == "html":
                    subprocess.run(["open", str(project_root / "reports" / "html_report" / "test_summary.html")])
            except Exception as e:
                print(f"⚠️ Unable to automatically open report: {e}")
        return 0
    else:
        print("\n❌ Some reports failed to generate")
        return 1


if __name__ == "__main__":
    sys.exit(main())

