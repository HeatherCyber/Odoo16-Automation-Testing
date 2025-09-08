*** Settings ***
Library    SeleniumLibrary
Library    tests.robot.lunch.keywords.lunch_keywords.LunchKeywords



*** Test Cases ***
Test Complete Order Workflow
    [Documentation]    Test Complete Order Workflow

    [Setup]      Login To Odoo
    Open Lunch Page

    ${product}=    Choose Product  product_index=${6}
    Select Topping Option    topping_category=${1}    option_index=${1}
    Select Topping Option    topping_category=${3}    option_index=${2}
    Add Product To Cart
    Log    Added products: ${product}    console=True

    Place Order
    Open Today Orders
    Send Orders
    Confirm Orders
    Send Notification
    Go To Lunch Page

    [Teardown]    Close Browser