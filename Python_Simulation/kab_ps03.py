#PROBLEM SET [03] - Pay Slip Application
print()
employee_name = input("Enter Employee Name: ")
rendered_hours = float (input("Enter Rendered Hours: "))
rate_per_hour = float (input("Enter Rate per Hour: "))
sss = float (input("Enter SSS Contribution: "))
philhealth = float (input("Enter PhilHealth Contribution: "))
loans = float(input("Enter Loans: "))
tax = float(input("Enter Tax: "))

print()
gross_salary = rendered_hours * rate_per_hour
total_deductions = sss + philhealth + loans + tax
net_salary = gross_salary - total_deductions

pay_slip_content = f"""=============PAYSLIP==============

======EMPLOYEE INFORMATION=======
Employee Name: {employee_name}
Rendered Hours: {rendered_hours}
Rate per Hour: {rate_per_hour}
Gross Salary: Php {gross_salary}

=============DEDUCTIONS===========
SSS: Php {sss}
PhilHealth: Php {philhealth}
Loans: Php {loans}
Tax: Php {tax}
Total Deductions: Php {total_deductions}

==========NET SALARY===============
Php {net_salary}"""
    
pay_slip = open("pay_slip.txt", "w") 
print(pay_slip_content, file = pay_slip )
pay_slip.close()
