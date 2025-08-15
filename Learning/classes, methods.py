from logging import raiseExceptions


class Employee:

    employees = 0
    pay_rise = 1.05     # class variable

    def __init__(self, first, last, number, rank, salary):
        self.first = first      # instance variable
        self.last = last        # instance variable
        self.number = number
        self.rank = rank
        self.salary = salary
        self.email = (str.lower(first) + '.' + str.lower(last) + '@mod.gov.uk')

        Employee.employees += 1

    def rank_name(self):
        return '{} {} {}'.format(self.rank, self.first, self.last)

    def full_details(self):
        return '{} {} {} {} Salary: {} Email: {}'.format(self.number, self.rank, self.first, self.last, self.salary, self.email)

    def apply_pay_rise(self):
        self.salary = int(self.salary * self.pay_rise)



sqn_oc = Employee('Geoff', 'Dongson', 30034004, 'Maj', 70000)
sqn_ssm = Employee('Arold', 'Cradflop', 40043003, 'WO2', 55000)

print(sqn_oc.full_details())
print(sqn_oc.rank_name())
print(sqn_ssm.full_details())
print(sqn_ssm.rank_name())

print(sqn_oc.salary)
sqn_oc.apply_pay_rise()
print(sqn_oc.salary)

print(Employee.employees)