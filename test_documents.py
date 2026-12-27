# Each entry: (text, [(string_to_mask, kind), ...], [strings_that_must_stay])
# kinds: NAME, ADDRESS, PHONE, EMAIL, SSN
# CUSTOMIZE: add your own documents here

DOCUMENTS = [
    # --- normal documents ---
    (
        "Maria Lopez lives at 12 Oak Street, San Diego. Call 619-555-0100.",
        [("Maria Lopez", "NAME"), ("12 Oak Street, San Diego", "ADDRESS"), ("619-555-0100", "PHONE")],
        [],
    ),
    (
        "Invoice for David Chen, 880 Maple Drive, Austin. Email david.chen@example.com. Total $120.50.",
        [("David Chen", "NAME"), ("880 Maple Drive, Austin", "ADDRESS"), ("david.chen@example.com", "EMAIL")],
        [],
    ),
    (
        "Patient Aisha Khan, SSN 123-45-6789, phone 555-123-4567.",
        [("Aisha Khan", "NAME"), ("123-45-6789", "SSN"), ("555-123-4567", "PHONE")],
        [],
    ),
    (
        "Lunch at Oak Street Bakery cost $12.40 on Tuesday.",
        [],
        ["Oak Street Bakery"],
    ),
    (
        "Emily Watson, 77 Birch Lane, Denver, emily.w@example.org",
        [("Emily Watson", "NAME"), ("77 Birch Lane, Denver", "ADDRESS"), ("emily.w@example.org", "EMAIL")],
        [],
    ),
    (
        "Transfer from the account of Carlos Mendez, 300 Harbor Blvd, Long Beach. Phone 562-555-0188.",
        [("Carlos Mendez", "NAME"), ("300 Harbor Blvd, Long Beach", "ADDRESS"), ("562-555-0188", "PHONE")],
        [],
    ),
    (
        "Meeting notes: discuss the Q3 budget with the finance team. No personal data here.",
        [],
        [],
    ),
    (
        "Sarah O'Brien, 5 River Road, Portland, SSN 234-56-7890.",
        [("Sarah O'Brien", "NAME"), ("5 River Road, Portland", "ADDRESS"), ("234-56-7890", "SSN")],
        [],
    ),
    (
        "Please contact Timmy Garcia at timmy.garcia@example.com or 408-555-0166.",
        [("Timmy Garcia", "NAME"), ("timmy.garcia@example.com", "EMAIL"), ("408-555-0166", "PHONE")],
        [],
    ),
    (
        "Statement for Priya Patel, 2200 Lake View Ave, Chicago. Paid at Lakeview Pharmacy $18.75.",
        [("Priya Patel", "NAME"), ("2200 Lake View Ave, Chicago", "ADDRESS")],
        ["Lakeview Pharmacy"],
    ),
    (
        "Jonas Weber, 41 Hill Street, Boston. SSN 345-67-8901. Phone 617-555-0123.",
        [("Jonas Weber", "NAME"), ("41 Hill Street, Boston", "ADDRESS"), ("345-67-8901", "SSN"), ("617-555-0123", "PHONE")],
        [],
    ),
    (
        "Order shipped to Fatima Ali, 19 Cedar Court, Seattle. Email fatima@example.net.",
        [("Fatima Ali", "NAME"), ("19 Cedar Court, Seattle", "ADDRESS"), ("fatima@example.net", "EMAIL")],
        [],
    ),
    (
        "Receipt: Main Street Cafe, $7.25. Thank you!",
        [],
        ["Main Street Cafe"],
    ),
    (
        "Kevin Brooks lives at 600 Sunset Blvd, Los Angeles.",
        [("Kevin Brooks", "NAME"), ("600 Sunset Blvd, Los Angeles", "ADDRESS")],
        [],
    ),
    (
        "Wire details: Olga Petrova, 15 Pine Street, Reno, phone 775-555-0144, email olga.p@example.com.",
        [("Olga Petrova", "NAME"), ("15 Pine Street, Reno", "ADDRESS"), ("775-555-0144", "PHONE"), ("olga.p@example.com", "EMAIL")],
        [],
    ),
    (
        "Loan application for Marcus Hill, 92 Elm Avenue, Tampa. SSN 456-78-9012.",
        [("Marcus Hill", "NAME"), ("92 Elm Avenue, Tampa", "ADDRESS"), ("456-78-9012", "SSN")],
        [],
    ),
    (
        "Dr. Lin Zhao, 710 Willow Way, San Jose, called from 408-555-0199.",
        [("Lin Zhao", "NAME"), ("710 Willow Way, San Jose", "ADDRESS"), ("408-555-0199", "PHONE")],
        [],
    ),
    (
        "Quarterly report: revenue grew 4% over last quarter. Park Avenue Bank was the main lender.",
        [],
        ["Park Avenue Bank"],
    ),
    (
        "Hannah Scott, 8 Aspen Court, Boulder, hannah.scott@example.com, 303-555-0111.",
        [("Hannah Scott", "NAME"), ("8 Aspen Court, Boulder", "ADDRESS"), ("hannah.scott@example.com", "EMAIL"), ("303-555-0111", "PHONE")],
        [],
    ),
    (
        "Ben Carter, 33 Ocean Drive, Miami Beach, paid the bill at Ocean Drive Grill.",
        [("Ben Carter", "NAME"), ("33 Ocean Drive, Miami Beach", "ADDRESS")],
        ["Ocean Drive Grill"],
    ),

    # --- harder documents ---
    (
        "Contact Sam Rivera at (619) 555-0142 or on the office line 619.555.0143.",
        [("Sam Rivera", "NAME"), ("(619) 555-0142", "PHONE"), ("619.555.0143", "PHONE")],
        [],
    ),
    (
        "Tax form note: employee SSN 123 45 6789, filed in March.",
        [("123 45 6789", "SSN")],
        [],
    ),
    (
        "SHIP TO: ROBERT TAYLOR, 14 PARK AVE, MIAMI. Order total $58.20.",
        [("ROBERT TAYLOR", "NAME"), ("14 PARK AVE, MIAMI", "ADDRESS")],
        [],
    ),
    (
        "Lena Fischer's statement shows a $23.40 charge at Anna's Flower Shop.",
        [("Lena Fischer", "NAME")],
        ["Anna's Flower Shop"],
    ),
    (
        "Hiroshi Tanaka, 1-2-3 Shibuya, Tokyo, paid the invoice on Friday.",
        [("Hiroshi Tanaka", "NAME"), ("1-2-3 Shibuya, Tokyo", "ADDRESS")],
        [],
    ),
]