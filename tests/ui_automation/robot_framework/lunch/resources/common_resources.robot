*** Settings ***
Library    BuiltIn
Library    SeleniumLibrary

*** Variables ***
${ODOO_URL}         http://localhost:8069
${CHROMEDRIVER_PATH}     drivers/chromedriver
${BROWSER}          Chrome
${WAIT_TIMEOUT}     10
${CASH_AMOUNT}      100
