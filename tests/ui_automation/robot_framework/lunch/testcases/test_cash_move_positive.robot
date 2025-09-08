*** Settings ***
Library    SeleniumLibrary
Library    OperatingSystem
Library    tests.robot.lunch.keywords.lunch_keywords.LunchKeywords

*** Test Cases ***

Test Positive Cash Move
    [Documentation]    Test Positive Cash Move

    [Setup]      Login To Odoo

    Open Lunch Page

    Navigate To Cash Moves

    ${description}=    Create Cash Move    99.00
    Log    Created record: ${description}

    ${record_number}=   Verify Cash Move Records
    Log   ${record_number} created successfully

    Go To Lunch Page

    [Teardown]    Close Browser