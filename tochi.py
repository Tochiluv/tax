def calculate_tax(status, income):
    """
    Calculate federal income tax for 2009 based on filing status and taxable income.
    
    Args:
        status: 0 for Single, 1 for Married Filing Jointly, 
                2 for Married Filing Separately, 3 for Head of Household
        income: Taxable income in dollars
    
    Returns:
        Total tax amount
    """
    
    # Define tax brackets for each filing status (for 2009)
    # Each bracket contains: [upper_limit, rate]
    brackets = {
        0: [  # Single
            (8350, 0.10),
            (33950, 0.15),
            (82250, 0.25),
            (171550, 0.28),
            (372950, 0.33),
            (float('inf'), 0.35)
        ],
        1: [  # Married Filing Jointly
            (16700, 0.10),
            (67900, 0.15),
            (137050, 0.25),
            (208850, 0.28),
            (372950, 0.33),
            (float('inf'), 0.35)
        ],
        2: [  # Married Filing Separately
            (8350, 0.10),
            (33950, 0.15),
            (68525, 0.25),
            (104425, 0.28),
            (186475, 0.33),
            (float('inf'), 0.35)
        ],
        3: [  # Head of Household
            (11950, 0.10),
            (45500, 0.15),
            (117450, 0.25),
            (190200, 0.28),
            (372950, 0.33),
            (float('inf'), 0.35)
        ]
    }
    
    # Check if status is valid
    if status not in brackets:
        print("Invalid filing status. Please enter 0, 1, 2, or 3.")
        return 0
    
    tax = 0.0
    previous_limit = 0
    
    # Calculate tax using marginal rates
    for upper_limit, rate in brackets[status]:
        if income > previous_limit:
            # Income in this bracket = min(income, upper_limit) - previous_limit
            taxable_in_bracket = min(income, upper_limit) - previous_limit
            if taxable_in_bracket > 0:
                tax += taxable_in_bracket * rate
        else:
            break
        
        previous_limit = upper_limit
    
    return tax


def get_filing_status():
    """Prompt user for filing status with validation."""
    while True:
        try:
            status = int(input("\nEnter filing status:\n"
                             "0 - Single\n"
                             "1 - Married Filing Jointly or Qualifying Widow(er)\n"
                             "2 - Married Filing Separately\n"
                             "3 - Head of Household\n"
                             "Your choice: "))
            
            if status in [0, 1, 2, 3]:
                return status
            else:
                print("Please enter 0, 1, 2, or 3.")
        except ValueError:
            print("Invalid input. Please enter a number (0-3).")


def get_income():
    """Prompt user for taxable income with validation."""
    while True:
        try:
            income_input = input("Enter taxable income: $").strip()
            
            # Remove commas and dollar signs if user entered them
            income_input = income_input.replace(',', '').replace('$', '')
            
            income = float(income_input)
            
            if income < 0:
                print("Income cannot be negative. Please enter a positive amount.")
            else:
                return income
        except ValueError:
            print("Invalid input. Please enter a valid number (e.g., 50000 or 50,000).")


def main():
    """Main program to run the tax calculator."""
    print("=== Federal Income Tax Calculator (2009 Rates) ===")
    print("Calculate your tax based on 2009 tax brackets.\n")
    
    # Get user inputs
    status = get_filing_status()
    income = get_income()
    
    # Calculate tax
    tax = calculate_tax(status, income)
    
    # Display result
    print(f"\nFor taxable income of ${income:,.2f}:")
    print(f"Total tax due: ${tax:,.2f}")
    
    # Show example from the problem for single filers
    if status == 0 and income == 10000:
        print("\n(Example from assignment: Single with $10,000 income → $1,082.50 tax ✓)")


# Run the program
if __name__ == "__main__":
    main()