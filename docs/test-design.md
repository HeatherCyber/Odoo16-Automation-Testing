# Test Design Documentation

## 1. Project Overview

Automation testing project based on Odoo 16 ERP system, covering testing practices for three business modules: Lunch, Fleet, and OM Hospital.

## 2. Testing Strategy

### 2.1 Testing Levels

- **UI Automation Testing** (20%) - End-to-end business process validation
- **Unit Testing** (80%) - Business logic and data validation

### 2.2 Testing Frameworks

- **Selenium WebDriver** - Web UI automation testing
- **Robot Framework** - Keyword-driven testing
- **Odoo TransactionCase** - Unit testing framework
- **pytest** - Test runner

## 3. Test Coverage

### 3.1 Lunch App

**UI Tests**:
- Order creation process
- Cash management process
- Order history query

**Unit Tests**:
- Product management (creation, price validation, supplier association)
- Supplier management (creation, delivery configuration)
- Topping management (creation, categorization, pricing)

### 3.2 Fleet App

**UI Tests**:
- Vehicle management (creation, editing, state management)
- Service management (creation, configuration, history records)

**Unit Tests**:
- Vehicle model testing (creation rules, license plate validation, state transitions)
- Vehicle state management (state creation, uniqueness validation)
- Vehicle contract management (contract creation, term validation)

### 3.3 OM Hospital App

> **Note**: OM Hospital is not a built-in Odoo platform application and needs to be downloaded from [Odoo Apps](https://apps.odoo.com/apps/modules/16.0/base_hospital_management).

**UI Tests**:
- Patient management (information creation, editing, state management)
- Doctor management (information creation, batch import)
- Appointment management (appointment creation, state management)

**Unit Tests**:
- Patient model testing (creation rules, age validation, state workflow)
- Doctor model testing (creation rules, information validation)
- Appointment model testing (creation rules, time conflict checking)

## 4. Test Data Management

- **Independent Test Data**: Each test case uses independent data
- **Data Cleanup**: Automatic cleanup after test completion
- **Data Isolation**: Test cases are isolated from each other

## 5. Test Execution

### 5.1 Execution Order

1. **Unit Tests** → Quick feedback, validate core logic
2. **UI Automation Tests** → Validate complete business processes

### 5.2 Execution Methods

```bash
# Run UI tests
python scripts/run_ui_tests.py --framework selenium
python scripts/run_ui_tests.py --framework robot

# Run unit tests
python scripts/run_unit_tests.py --app lunch
```

## 6. Test Reports

### 6.1 Report Types

- **HTML Reports**: Detailed test execution reports
- **Console Output**: Real-time test progress display
- **Markdown Reports**: Test overview and statistical information

### 6.2 Report Content

- Test execution statistics
- Test case details
- Failed test analysis
- Performance metrics

## 7. Quality Requirements

- **Test Coverage**: 80% or higher
- **Test Pass Rate**: 100% pass
- **Performance Metrics**: Response time within acceptable range

## 8. Environment Requirements

- **Odoo 16** instance running
- **Python 3.8+** environment
- **Chrome browser** for UI testing
- **PostgreSQL** database

### 8.1 Odoo Configuration

```ini
[options]
admin_passwd = admin
db_host = localhost
db_port = 5432
db_user = odoo
db_password = odoo
addons_path = /pathtoyour/odoo-16/addons
```

**Configuration Description**:
- `admin_passwd`: Database management password
- `db_host/db_port`: Database connection information
- `db_user/db_password`: Database user credentials
- `addons_path`: Odoo addon path, ensure web module is included

**Application Installation**:
- Lunch and Fleet apps are built-in Odoo platform applications
- OM Hospital app needs to be downloaded from [Odoo Apps](https://apps.odoo.com/apps/modules/16.0/base_hospital_management)
- Install dependencies first: `pip install python-barcode`
- Ensure all test applications are properly installed and activated

---

This test design documentation provides a complete testing strategy and implementation plan, ensuring the quality and stability of the Odoo 16 system through multi-level test coverage.