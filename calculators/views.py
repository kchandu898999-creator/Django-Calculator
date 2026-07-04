from django.shortcuts import render, Http404
from django.template.exceptions import TemplateDoesNotExist


def basic_calculator(request):
    """
    Render the basic calculator page.
    """
    return render(request, 'calculators/basic.html', {
        'calculator_name': 'Basic Calculator',
        'slug': 'basic',
        'icon': 'bi-calculator',
        'desc': 'Perform standard mathematical operations.'
    })


def calculator_view(request, calc_slug):
    """
    Generic view that renders a specific calculator template based on slug.
    """
    # Dictionary mapping slug to calculator configuration
    calculators_metadata = {
        'scientific': {'name': 'Scientific Calculator', 'icon': 'bi-calculator-fill', 'desc': 'Trigonometric, logarithmic, and advanced math operations.'},
        'percentage': {'name': 'Percentage Calculator', 'icon': 'bi-percent', 'desc': 'Calculate percentage rates, changes, and splits.'},
        'discount': {'name': 'Discount Calculator', 'icon': 'bi-tag', 'desc': 'Compute final sale price with percentage discounts.'},
        'gst': {'name': 'GST Calculator', 'icon': 'bi-receipt', 'desc': 'Goods & Services Tax calculator for addition and subtraction.'},
        'bmi': {'name': 'BMI Calculator', 'icon': 'bi-activity', 'desc': 'Calculate Body Mass Index and check healthy weight classifications.'},
        'age': {'name': 'Age Calculator', 'icon': 'bi-egg-fried', 'desc': 'Calculate exact age in years, months, days, hours, and minutes.'},
        'emi': {'name': 'EMI Calculator', 'icon': 'bi-calendar-event', 'desc': 'Equal Monthly Installment loan payback calculator.'},
        'simple_interest': {'name': 'Simple Interest Calculator', 'icon': 'bi-graph-up', 'desc': 'Calculate flat simple interest yields over time.'},
        'compound_interest': {'name': 'Compound Interest Calculator', 'icon': 'bi-cash', 'desc': 'Compound interest calculator with compounding frequency options.'},
        
        # Finance
        'sip': {'name': 'SIP Calculator', 'icon': 'bi-graph-up-arrow', 'desc': 'Calculate Systematic Investment Plan growth yields.'},
        'loan': {'name': 'Loan Calculator', 'icon': 'bi-bank', 'desc': 'Detailed loan calculation with full amortization tables.'},
        'fd': {'name': 'FD Calculator', 'icon': 'bi-safe2', 'desc': 'Fixed Deposit savings yields maturity calculator.'},
        'rd': {'name': 'RD Calculator', 'icon': 'bi-wallet2', 'desc': 'Recurring Deposit savings yields maturity calculator.'},
        'salary': {'name': 'Salary Calculator', 'icon': 'bi-credit-card-2-front', 'desc': 'Convert salary structures into monthly, weekly, hourly payouts.'},
        'income_tax': {'name': 'Income Tax Calculator', 'icon': 'bi-file-earmark-ruled', 'desc': 'Estimate annual income tax slabs and deductions.'},
        'currency_converter': {'name': 'Currency Converter', 'icon': 'bi-currency-exchange', 'desc': 'Convert values across global currencies in real time.'},
        
        # Converters
        'length': {'name': 'Length Converter', 'icon': 'bi-rulers', 'desc': 'Convert values between common metric and imperial length units.'},
        'weight': {'name': 'Weight Converter', 'icon': 'bi-speedometer', 'desc': 'Convert between kilograms, pounds, ounces, grams.'},
        'temperature': {'name': 'Temperature Converter', 'icon': 'bi-thermometer-half', 'desc': 'Convert between Celsius, Fahrenheit, and Kelvin.'},
        'area': {'name': 'Area Converter', 'icon': 'bi-grid-3x3-gap', 'desc': 'Convert square meters, acres, hectares, square miles.'},
        'volume': {'name': 'Volume Converter', 'icon': 'bi-droplet', 'desc': 'Convert liters, gallons, cups, milliliters, cubic meters.'},
        'speed': {'name': 'Speed Converter', 'icon': 'bi-lightning', 'desc': 'Convert speeds between m/s, km/h, mph, knots.'},
        'time': {'name': 'Time Converter', 'icon': 'bi-clock', 'desc': 'Convert hours, days, weeks, years, and seconds.'},
        'data_storage': {'name': 'Data Storage Converter', 'icon': 'bi-database', 'desc': 'Convert digital data formats between Bytes, KB, MB, GB, TB.'},
        
        # Student
        'cgpa': {'name': 'CGPA Calculator', 'icon': 'bi-award', 'desc': 'Calculate Cumulative GPA across university terms.'},
        'gpa': {'name': 'GPA Calculator', 'icon': 'bi-journal-bookmark', 'desc': 'Calculate SGPA using grades and course credit weightings.'},
        'attendance': {'name': 'Attendance Calculator', 'icon': 'bi-calendar-check', 'desc': 'Track and estimate classes needed to hit target percentage.'},
        'marks_percentage': {'name': 'Marks Percentage Calculator', 'icon': 'bi-percent', 'desc': 'Calculate obtained marks percentages easily.'},
        
        # Developer
        'password_generator': {'name': 'Password Generator', 'icon': 'bi-shield-lock', 'desc': 'Generate cryptographically strong secure passwords.'},
        'uuid_generator': {'name': 'UUID Generator', 'icon': 'bi-fingerprint', 'desc': 'Generate Version 1 and Version 4 UUIDs in bulk.'},
        'hash_generator': {'name': 'Hash Generator', 'icon': 'bi-hash', 'desc': 'Generate MD5, SHA-1, SHA-256 cryptographic hashes.'},
        'json_formatter': {'name': 'JSON Formatter', 'icon': 'bi-braces', 'desc': 'Prettify, minify, validate, and format JSON strings.'},
        'base64': {'name': 'Base64 Encoder / Decoder', 'icon': 'bi-shuffle', 'desc': 'Encode normal text to base64, or decode base64 back to text.'},
        
        # Date & Time
        'date_difference': {'name': 'Date Difference Calculator', 'icon': 'bi-calendar-range', 'desc': 'Measure exact years, months, and days difference between two dates.'},
        'countdown': {'name': 'Countdown Calculator', 'icon': 'bi-hourglass-split', 'desc': 'Launch a live countdown widget to any scheduled target date.'},
        'working_days': {'name': 'Working Days Calculator', 'icon': 'bi-briefcase', 'desc': 'Calculate business days excluding custom weekends and holidays.'},
    }

    if calc_slug not in calculators_metadata:
        raise Http404("Calculator page does not exist.")

    meta = calculators_metadata[calc_slug]
    template_name = f'calculators/{calc_slug}.html'

    context = {
        'calculator_name': meta['name'],
        'slug': calc_slug,
        'icon': meta['icon'],
        'desc': meta['desc']
    }

    try:
        return render(request, template_name, context)
    except TemplateDoesNotExist:
        raise Http404(f"Calculator template '{template_name}' was not found.")
