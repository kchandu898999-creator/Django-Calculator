from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from history.models import CalculationHistory

@login_required(login_url='accounts:login')
def dashboard_home(request):
    """
    Render user dashboard dashboard with statistics, calculator grid search, and recent activities.
    """
    # Fetch user calculations count
    total_calculations = CalculationHistory.objects.filter(user=request.user).count()
    favorite_calculations = CalculationHistory.objects.filter(user=request.user, is_favorite=True).count()
    recent_history = CalculationHistory.objects.filter(user=request.user)[:5]

    # Structure calculator categories metadata
    calculator_groups = [
        {
            'name': 'Finance',
            'icon': 'bi-cash-coin',
            'color': 'primary',
            'calculators': [
                {'name': 'SIP Calculator', 'slug': 'sip', 'icon': 'bi-graph-up-arrow', 'desc': 'Estimate Systematic Investment Plan returns.'},
                {'name': 'Loan Calculator', 'slug': 'loan', 'icon': 'bi-bank', 'desc': 'Calculate EMI and amortization schedules.'},
                {'name': 'FD Calculator', 'slug': 'fd', 'icon': 'bi-safe2', 'desc': 'Compute Fixed Deposit maturity amounts.'},
                {'name': 'RD Calculator', 'slug': 'rd', 'icon': 'bi-wallet2', 'desc': 'Calculate Recurring Deposit interest yield.'},
                {'name': 'Salary Calculator', 'slug': 'salary', 'icon': 'bi-credit-card-2-front', 'desc': 'Calculate monthly or hourly net take-home pay.'},
                {'name': 'Income Tax Calculator', 'slug': 'income_tax', 'icon': 'bi-file-earmark-ruled', 'desc': 'Calculate progressive income tax deductions.'},
                {'name': 'Currency Converter', 'slug': 'currency_converter', 'icon': 'bi-currency-exchange', 'desc': 'Convert global currency rates in real time.'},
            ]
        },
        {
            'name': 'Converters',
            'icon': 'bi-arrow-left-right',
            'color': 'indigo',
            'calculators': [
                {'name': 'Length Converter', 'slug': 'length', 'icon': 'bi-rulers', 'desc': 'Convert between meters, km, miles, feet, etc.'},
                {'name': 'Weight Converter', 'slug': 'weight', 'icon': 'bi-speedometer', 'desc': 'Convert kg, grams, pounds, ounces.'},
                {'name': 'Temperature Converter', 'slug': 'temperature', 'icon': 'bi-thermometer-half', 'desc': 'Convert between Celsius, Fahrenheit, Kelvin.'},
                {'name': 'Area Converter', 'slug': 'area', 'icon': 'bi-grid-3x3-gap', 'desc': 'Convert square meters, acres, hectares, etc.'},
                {'name': 'Volume Converter', 'slug': 'volume', 'icon': 'bi-droplet', 'desc': 'Convert liters, gallons, cubic feet, etc.'},
                {'name': 'Speed Converter', 'slug': 'speed', 'icon': 'bi-lightning', 'desc': 'Convert m/s, km/h, mph, knots.'},
                {'name': 'Time Converter', 'slug': 'time', 'icon': 'bi-clock', 'desc': 'Convert seconds, hours, days, weeks.'},
                {'name': 'Data Storage Converter', 'slug': 'data_storage', 'icon': 'bi-database', 'desc': 'Convert Bytes, KB, MB, GB, TB.'},
            ]
        },
        {
            'name': 'Student tools',
            'icon': 'bi-mortarboard',
            'color': 'success',
            'calculators': [
                {'name': 'CGPA Calculator', 'slug': 'cgpa', 'icon': 'bi-award', 'desc': 'Calculate Cumulative GPA across semesters.'},
                {'name': 'GPA Calculator', 'slug': 'gpa', 'icon': 'bi-journal-bookmark', 'desc': 'Calculate semester GPA using credits & grades.'},
                {'name': 'Attendance Calculator', 'slug': 'attendance', 'icon': 'bi-calendar-check', 'desc': 'Check how many classes to attend for target %.'},
                {'name': 'Marks Percentage Calculator', 'slug': 'marks_percentage', 'icon': 'bi-percent', 'desc': 'Calculate percentage score out of maximum marks.'},
            ]
        },
        {
            'name': 'Developer Tools',
            'icon': 'bi-code-slash',
            'color': 'dark',
            'calculators': [
                {'name': 'Password Generator', 'slug': 'password_generator', 'icon': 'bi-shield-lock', 'desc': 'Generate strong passwords with custom rules.'},
                {'name': 'UUID Generator', 'slug': 'uuid_generator', 'icon': 'bi-fingerprint', 'desc': 'Bulk generate unique standard UUIDs.'},
                {'name': 'Hash Generator', 'slug': 'hash_generator', 'icon': 'bi-hash', 'desc': 'Generate MD5, SHA-1, SHA-256 strings.'},
                {'name': 'JSON Formatter', 'slug': 'json_formatter', 'icon': 'bi-braces', 'desc': 'Prettify, minify, and validate JSON data.'},
                {'name': 'Base64 Encoder / Decoder', 'slug': 'base64', 'icon': 'bi-shuffle', 'desc': 'Encode plain text or decode base64 strings.'},
            ]
        },
        {
            'name': 'Date & Time',
            'icon': 'bi-calendar3',
            'color': 'danger',
            'calculators': [
                {'name': 'Date Difference Calculator', 'slug': 'date_difference', 'icon': 'bi-calendar-range', 'desc': 'Calculate years, months, days between dates.'},
                {'name': 'Countdown Calculator', 'slug': 'countdown', 'icon': 'bi-hourglass-split', 'desc': 'Real time visual countdown timer to any target date.'},
                {'name': 'Working Days Calculator', 'slug': 'working_days', 'icon': 'bi-briefcase', 'desc': 'Calculate working days excluding weekends & holidays.'},
            ]
        },
        {
            'name': 'General & Health',
            'icon': 'bi-heart-pulse',
            'color': 'teal',
            'calculators': [
                {'name': 'Basic Calculator', 'slug': 'basic', 'icon': 'bi-calculator', 'desc': 'Perform simple mathematics operations.'},
                {'name': 'Scientific Calculator', 'slug': 'scientific', 'icon': 'bi-calculator-fill', 'desc': 'Perform complex formulas & scientific calculations.'},
                {'name': 'Percentage Calculator', 'slug': 'percentage', 'icon': 'bi-percent', 'desc': 'Calculate percentage rates, changes, and ratios.'},
                {'name': 'Discount Calculator', 'slug': 'discount', 'icon': 'bi-tag', 'desc': 'Calculate sale price discounts & savings.'},
                {'name': 'GST Calculator', 'slug': 'gst', 'icon': 'bi-receipt', 'desc': 'Calculate Goods & Services tax rates.'},
                {'name': 'BMI Calculator', 'slug': 'bmi', 'icon': 'bi-activity', 'desc': 'Calculate Body Mass Index and healthy range.'},
                {'name': 'Age Calculator', 'slug': 'age', 'icon': 'bi-egg-fried', 'desc': 'Calculate exact age details in years, days, hours.'},
                {'name': 'EMI Calculator', 'slug': 'emi', 'icon': 'bi-calendar-event', 'desc': 'Calculate monthly loan EMI payments.'},
                {'name': 'Simple Interest Calculator', 'slug': 'simple_interest', 'icon': 'bi-graph-up', 'desc': 'Compute basic simple interest returns.'},
                {'name': 'Compound Interest Calculator', 'slug': 'compound_interest', 'icon': 'bi-cash', 'desc': 'Compute compound interest with varying frequency.'},
            ]
        }
    ]

    context = {
        'total_calculations': total_calculations,
        'favorite_calculations': favorite_calculations,
        'recent_history': recent_history,
        'calculator_groups': calculator_groups,
    }
    return render(request, 'dashboard/dashboard.html', context)
