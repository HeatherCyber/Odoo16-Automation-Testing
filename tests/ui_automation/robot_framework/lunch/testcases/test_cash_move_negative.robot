*** Settings ***
Library    SeleniumLibrary
Library    OperatingSystem
Library    tests.robot.lunch.keywords.lunch_keywords.LunchKeywords


*** Variables ***
${test_amount}      100.00

*** Test Cases ***

Test Negative Cash Move Balance Bug
    [Documentation]    Test Negative Cash Move Balance Bug

    [Setup]      Login To Odoo

    Open Lunch Page

    Navigate To Cash Moves

    ${description}=    Create Cash Move    ${test_amount}
    Log    Created record: ${description}

    ${record_number}=   Verify Cash Move Records
    Log   ${record_number} created successfully

    Go To Lunch Page
    Verify Account Balance   ${test_amount}
    sleep   3s

    [Teardown]    Close Browser